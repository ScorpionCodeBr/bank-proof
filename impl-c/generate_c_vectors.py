#!/usr/bin/env python3
"""Generate impl-c/vectors.h from the Python reference implementation.

Round 284: the C implementation (impl-c/) is cross-checked against
vectors produced here by src/bankproof/merkle.py + verify.py, the
same discipline as impl-js/generate_vectors.py. Deterministic:
re-running produces a byte-identical header (no timestamps).

    python3 impl-c/generate_c_vectors.py

Synthetic data only. The 1/2/3/5-account cases reproduce
tests/vectors/merkle-vectors.json exactly and are asserted here,
so the C vectors stay pinned to the golden vectors.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from bankproof.merkle import MerkleSumTree, derive_account_id  # noqa: E402
from bankproof.verify import verify_inclusion  # noqa: E402

ZERO_SALT = bytes(32)
NONZERO_SALT = bytes(range(1, 33))


def _accts(n, balance_fn=lambda i: 100 + 37 * i):
    return {f"acct-{i + 1:04d}": balance_fn(i) for i in range(n)}


# Each case: name, balances (ref -> balance), salt, proof_refs.
# Coverage: empty, golden 1/2/3/5, sub-floor 15, floor 16, group
# boundaries 17/31/32/33, last-group merge 47 (16 + 31), multi-group
# 100, a non-zero salt, balances near the u64 limit (total < 2**64),
# and zero balances in grouped mode.
CASES = [
    {"name": "empty", "balances": {}, "salt": ZERO_SALT,
     "proof_refs": []},
    {"name": "one", "balances": {"a1": 100}, "salt": ZERO_SALT,
     "proof_refs": ["a1"]},
    {"name": "two", "balances": {"a1": 100, "a2": 200},
     "salt": ZERO_SALT, "proof_refs": ["a1", "a2"]},
    {"name": "three", "balances": {"a1": 100, "a2": 200, "a3": 300},
     "salt": ZERO_SALT, "proof_refs": ["a2"]},
    {"name": "five",
     "balances": {"a1": 100, "a2": 200, "a3": 300, "a4": 400, "a5": 50},
     "salt": ZERO_SALT, "proof_refs": ["a1", "a5"]},
    {"name": "sub-floor-15", "balances": _accts(15), "salt": ZERO_SALT,
     "proof_refs": ["acct-0001", "acct-0015"]},
    {"name": "floor-16", "balances": _accts(16), "salt": ZERO_SALT,
     "proof_refs": ["acct-0001"]},
    {"name": "grouped-17", "balances": _accts(17), "salt": ZERO_SALT,
     "proof_refs": ["acct-0017"]},
    {"name": "grouped-31", "balances": _accts(31), "salt": ZERO_SALT,
     "proof_refs": ["acct-0001"]},
    {"name": "grouped-32", "balances": _accts(32), "salt": ZERO_SALT,
     "proof_refs": ["acct-0032"]},
    {"name": "grouped-33", "balances": _accts(33), "salt": ZERO_SALT,
     "proof_refs": ["acct-0001", "acct-0033"]},
    {"name": "grouped-47-last-merge", "balances": _accts(47),
     "salt": ZERO_SALT, "proof_refs": ["acct-0047"]},
    {"name": "grouped-100", "balances": _accts(100), "salt": ZERO_SALT,
     "proof_refs": ["acct-0001", "acct-0100"]},
    {"name": "nonzero-salt-20", "balances": _accts(20),
     "salt": NONZERO_SALT, "proof_refs": ["acct-0007"]},
    {"name": "large-balances",
     "balances": {"big-1": 2**64 - 3, "big-2": 1, "big-3": 1},
     "salt": ZERO_SALT, "proof_refs": ["big-1"]},
    {"name": "zero-balances-20",
     "balances": _accts(20, balance_fn=lambda i: 0),
     "salt": ZERO_SALT, "proof_refs": ["acct-0001"]},
]

# Tamper kinds, interpreted identically by test_bankproof.c.
# Each entry: (case name, proof ref, kind, label). Every tamper is
# asserted to FAIL in Python here before it is emitted.
TAMPER_WRONG_BALANCE = 0
TAMPER_WRONG_ROOT = 1
TAMPER_FLIPPED_DIRECTION = 2
TAMPER_ALTERED_SIBLING_SUM = 3
TAMPER_ALTERED_GROUP_SUM = 4

TAMPERS = [
    ("grouped-100", "acct-0001", TAMPER_WRONG_BALANCE,
     "grouped wrong balance"),
    ("grouped-100", "acct-0001", TAMPER_WRONG_ROOT,
     "grouped wrong root"),
    ("grouped-100", "acct-0001", TAMPER_FLIPPED_DIRECTION,
     "grouped flipped direction"),
    ("grouped-100", "acct-0001", TAMPER_ALTERED_SIBLING_SUM,
     "grouped altered sibling sum"),
    ("grouped-100", "acct-0001", TAMPER_ALTERED_GROUP_SUM,
     "grouped altered group sum"),
    ("five", "a1", TAMPER_WRONG_BALANCE, "plain wrong balance"),
    ("five", "a1", TAMPER_FLIPPED_DIRECTION,
     "plain flipped direction"),
    ("five", "a1", TAMPER_ALTERED_SIBLING_SUM,
     "plain altered sibling sum"),
]


def _check_golden():
    golden = json.loads(
        (ROOT / "tests/vectors/merkle-vectors.json").read_text())
    by_balances = {json.dumps(c["balances"], sort_keys=True): c
                   for c in CASES}
    empty = MerkleSumTree({})
    assert empty.root_hex == golden["empty_tree"]["root_hex"]
    assert empty.total == golden["empty_tree"]["total"]
    for entry in golden["roots"]:
        key = json.dumps(entry["balances"], sort_keys=True)
        assert key in by_balances, f"golden case missing: {key}"
        tree = MerkleSumTree(entry["balances"])
        assert tree.root_hex == entry["root_hex"], key


def _mutated(case, ref, kind):
    """(root_hex, total, account_id, balance, proof) after tampering."""
    tree = MerkleSumTree(case["balances"], snapshot_salt=case["salt"])
    group_hashes, group_sum, main = tree.inclusion_proof(ref)
    root_hex, balance = tree.root_hex, case["balances"][ref]
    main = list(main)
    if kind == TAMPER_WRONG_BALANCE:
        balance += 1
    elif kind == TAMPER_WRONG_ROOT:
        root_hex = ("0" if root_hex[0] != "0" else "1") + root_hex[1:]
    elif kind == TAMPER_FLIPPED_DIRECTION:
        for i, entry in enumerate(main):
            if entry is not None:
                direction, sib, sib_sum = entry
                main[i] = ("L" if direction == "R" else "R", sib, sib_sum)
                break
        else:
            raise AssertionError("no direction to flip")
    elif kind == TAMPER_ALTERED_SIBLING_SUM:
        for i, entry in enumerate(main):
            if entry is not None:
                direction, sib, sib_sum = entry
                main[i] = (direction, sib, sib_sum + 1)
                break
        else:
            raise AssertionError("no sibling to alter")
    elif kind == TAMPER_ALTERED_GROUP_SUM:
        assert group_sum is not None
        group_sum += 1
    else:
        raise AssertionError(f"unknown tamper kind {kind}")
    return (root_hex, tree.total,
            derive_account_id(ref, case["salt"]), balance,
            (group_hashes, group_sum, main))


def _c_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render_vectors_h():
    """Return the full vectors.h text (deterministic)."""
    _check_golden()
    lines = [
        "/* Generated by impl-c/generate_c_vectors.py from the Python",
        " * reference implementation (src/bankproof/merkle.py +",
        " * verify.py). Do not edit by hand; regenerate instead:",
        " *   python3 impl-c/generate_c_vectors.py",
        " * Synthetic data only. */",
        "#ifndef BANKPROOF_VECTORS_H",
        "#define BANKPROOF_VECTORS_H",
        "",
        "#include <stddef.h>",
        "#include <stdint.h>",
        "",
        "typedef struct {",
        "    const char *ref;",
        "    uint64_t balance;",
        "} bp_vec_account;",
        "",
        "typedef struct {",
        "    int promoted;  /* 1: no sibling at this level */",
        "    int direction; /* 'L' / 'R', or 0 when promoted */",
        "    const char *sibling_hash_hex; /* NULL when promoted */",
        "    uint64_t sibling_sum;",
        "} bp_vec_entry;",
        "",
        "typedef struct {",
        "    const char *ref;",
        "    const char *id_hex;",
        "    uint64_t balance;",
        "    int has_group;",
        "    const char *const *group_hashes_hex;",
        "    size_t group_count;",
        "    uint64_t group_sum;",
        "    const bp_vec_entry *main_proof;",
        "    size_t main_proof_len;",
        "} bp_vec_proof;",
        "",
        "typedef struct {",
        "    const char *name;",
        "    const bp_vec_account *accounts;",
        "    size_t account_count;",
        "    const char *salt_hex;",
        "    const char *root_hex;",
        "    uint64_t total;",
        "    int grouped;",
        "    size_t k_anonymity;",
        "    const bp_vec_proof *proofs;",
        "    size_t proof_count;",
        "} bp_vec_case;",
        "",
        "typedef struct {",
        "    size_t case_index;",
        "    size_t proof_index;",
        "    int kind; /* see generate_c_vectors.py TAMPER_* */",
        "    const char *label;",
        "} bp_vec_tamper;",
        "",
    ]

    case_rows = []
    for ci, case in enumerate(CASES):
        tree = MerkleSumTree(case["balances"], snapshot_salt=case["salt"])
        accounts = sorted(case["balances"].items())
        if accounts:
            lines.append(
                f"static const bp_vec_account bp_vec_case_{ci}_accounts[] = {{")
            for ref, balance in accounts:
                lines.append(
                    f"    {{ {_c_str(ref)}, UINT64_C({balance}) }},")
            lines.append("};")
            accounts_ref = f"bp_vec_case_{ci}_accounts"
        else:
            accounts_ref = "NULL"

        proof_rows = []
        for pi, ref in enumerate(case["proof_refs"]):
            group_hashes, group_sum, main = tree.inclusion_proof(ref)
            account_id = derive_account_id(ref, case["salt"])
            assert verify_inclusion(
                tree.root_hex, tree.total, account_id,
                case["balances"][ref], (group_hashes, group_sum, main)), \
                (case["name"], ref)
            if group_hashes:
                lines.append(
                    f"static const char *const "
                    f"bp_vec_case_{ci}_proof_{pi}_group[] = {{")
                for h in group_hashes:
                    lines.append(f"    {_c_str(h)},")
                lines.append("};")
                group_ref = f"bp_vec_case_{ci}_proof_{pi}_group"
                group_count = len(group_hashes)
                has_group = 1
            else:
                group_ref, group_count, has_group = "NULL", 0, 0
                group_sum = 0
            if main:
                lines.append(
                    f"static const bp_vec_entry "
                    f"bp_vec_case_{ci}_proof_{pi}_main[] = {{")
                for entry in main:
                    if entry is None:
                        lines.append(
                            "    { 1, 0, NULL, UINT64_C(0) },")
                    else:
                        direction, sib, sib_sum = entry
                        lines.append(
                            f"    {{ 0, '{direction}', {_c_str(sib)}, "
                            f"UINT64_C({sib_sum}) }},")
                lines.append("};")
                main_ref = f"bp_vec_case_{ci}_proof_{pi}_main"
            else:
                main_ref = "NULL"
            proof_rows.append(
                f"    {{ {_c_str(ref)}, {_c_str(account_id.hex())}, "
                f"UINT64_C({case['balances'][ref]}), {has_group}, "
                f"{group_ref}, {group_count}, UINT64_C({group_sum}), "
                f"{main_ref}, {len(main)} }},")
        if proof_rows:
            lines.append(
                f"static const bp_vec_proof bp_vec_case_{ci}_proofs[] = {{")
            lines.extend(proof_rows)
            lines.append("};")
            proofs_ref = f"bp_vec_case_{ci}_proofs"
        else:
            proofs_ref = "NULL"
        lines.append("")
        case_rows.append(
            f"    {{ {_c_str(case['name'])}, {accounts_ref}, "
            f"{len(accounts)}, {_c_str(case['salt'].hex())}, "
            f"{_c_str(tree.root_hex)}, UINT64_C({tree.total}), "
            f"{1 if tree.grouped else 0}, {tree.k_anonymity}, "
            f"{proofs_ref}, {len(case['proof_refs'])} }},")

    lines.append("static const bp_vec_case bp_vec_cases[] = {")
    lines.extend(case_rows)
    lines.append("};")
    lines.append("")
    lines.append("#define BP_VEC_CASE_COUNT "
                 "(sizeof bp_vec_cases / sizeof bp_vec_cases[0])")
    lines.append("")

    case_index = {c["name"]: i for i, c in enumerate(CASES)}
    lines.append("static const bp_vec_tamper bp_vec_tampers[] = {")
    for case_name, ref, kind, label in TAMPERS:
        ci = case_index[case_name]
        pi = CASES[ci]["proof_refs"].index(ref)
        root_hex, total, account_id, balance, proof = _mutated(
            CASES[ci], ref, kind)
        assert not verify_inclusion(root_hex, total, account_id,
                                    balance, proof), label
        lines.append(
            f"    {{ {ci}, {pi}, {kind}, {_c_str(label)} }},")
    lines.append("};")
    lines.append("")
    lines.append("#define BP_VEC_TAMPER_COUNT "
                 "(sizeof bp_vec_tampers / sizeof bp_vec_tampers[0])")
    lines.append("")
    lines.append("#endif /* BANKPROOF_VECTORS_H */")
    lines.append("")
    return "\n".join(lines)


def main():
    out = Path(__file__).resolve().parent / "vectors.h"
    out.write_text(render_vectors_h(), encoding="utf-8")
    print(f"wrote {out} ({len(CASES)} cases, {len(TAMPERS)} tampers)")


if __name__ == "__main__":
    main()
