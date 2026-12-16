#!/usr/bin/env python3
"""Generate impl-go/vectors.json from the Python reference.

Round 285: the Go implementation (impl-go/) is cross-checked
against the same cases and tampers as the C implementation
(impl-c/generate_c_vectors.py CASES/TAMPERS, imported here so the
two vector sets cannot drift apart), produced by
src/bankproof/merkle.py + verify.py. Deterministic: re-running
produces a byte-identical file (no timestamps).

    python3 impl-go/generate_go_vectors.py

Synthetic data only. The 1/2/3/5-account cases reproduce
tests/vectors/merkle-vectors.json (asserted via _check_golden).
"""
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from bankproof.merkle import MerkleSumTree, derive_account_id  # noqa: E402
from bankproof.verify import verify_inclusion  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "generate_c_vectors", ROOT / "impl-c" / "generate_c_vectors.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

CASES = _c.CASES
TAMPERS = _c.TAMPERS


def _proof_json(proof):
    group_hashes, group_sum, main = proof
    return {
        "group_leaf_hashes": group_hashes,
        "group_sum": group_sum,
        "main_proof": [
            None if entry is None else {
                "direction": entry[0],
                "sibling_hex": entry[1],
                "sibling_sum": entry[2],
            } for entry in main
        ],
    }


def render_vectors_json():
    """Return the full vectors.json text (deterministic)."""
    _c._check_golden()
    cases = []
    for case in CASES:
        tree = MerkleSumTree(case["balances"],
                             snapshot_salt=case["salt"])
        proofs = []
        for ref in case["proof_refs"]:
            proof = tree.inclusion_proof(ref)
            assert verify_inclusion(
                tree.root_hex, tree.total,
                derive_account_id(ref, case["salt"]),
                case["balances"][ref], proof), (case["name"], ref)
            proofs.append({"ref": ref, "proof": _proof_json(proof)})
        cases.append({
            "name": case["name"],
            "salt_hex": case["salt"].hex(),
            "accounts": [{"ref": ref, "balance": bal}
                         for ref, bal in case["balances"].items()],
            "root_hex": tree.root_hex,
            "total": tree.total,
            "grouped": tree.grouped,
            "k_anonymity": tree.k_anonymity,
            "privacy_floor_met": tree.privacy_floor_met,
            "proofs": proofs,
        })
    by_name = {c["name"]: c for c in CASES}
    tampers = []
    for case_name, ref, kind, label in TAMPERS:
        case = by_name[case_name]
        root_hex, total, account_id, balance, proof = _c._mutated(
            case, ref, kind)
        assert not verify_inclusion(root_hex, total, account_id,
                                    balance, proof), label
        tampers.append({
            "label": label,
            "root_hex": root_hex,
            "total": total,
            "account_id_hex": account_id.hex(),
            "balance": balance,
            "proof": _proof_json(proof),
        })
    doc = {
        "_generated_by": "impl-go/generate_go_vectors.py from the "
                         "Python reference (src/bankproof/merkle.py "
                         "+ verify.py); do not edit by hand, "
                         "regenerate instead. Synthetic data only.",
        "cases": cases,
        "tampers": tampers,
    }
    return json.dumps(doc, indent=2, sort_keys=True) + "\n"


def main():
    out = Path(__file__).resolve().parent / "vectors.json"
    out.write_text(render_vectors_json(), encoding="utf-8")
    print(f"wrote {out} ({len(CASES)} cases, {len(TAMPERS)} tampers)")


if __name__ == "__main__":
    main()
