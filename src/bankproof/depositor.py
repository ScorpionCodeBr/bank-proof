"""Emulated depositor inclusion-proof flow + dispute path (v0.3).

ROADMAP v0.3 wants the depositor inclusion-proof flow tested with
volunteer depositors in the pilot bank's app. Real volunteers and a
real app are external actors, so under the "só nós e código" rule
(2026-12-15) the flow is emulated here and labelled as such:

1. The bank issues a per-depositor receipt
   (``bankproof-depositor-receipt-v1``) for one published day: the
   account's balance, the snapshot identity (id, hash, Merkle-sum
   root, committed total, leaf count, salt) and the JSON inclusion
   proof. The receipt is private to the depositor — it carries their
   own account reference and balance, nothing about anyone else
   (group leaf hashes carry no balances).
2. The depositor verifies standalone: proof recomputes the published
   root/total for exactly their balance; optionally the receipt is
   bound to the exported bundle (root/hash must match the published
   day) and to the auditor attestation (must stranger-verify and the
   day must not be DISPUTED), and the balance is compared with what
   the depositor expects from their own records.
3. If the balance is wrong or the account is missing, the depositor
   files a dispute (``bankproof-depositor-dispute-v1``). The public
   dispute record carries only a hash of the account reference, the
   claimed vs receipt balance and an evidence fingerprint — never
   the reference itself. ``adjudicate_dispute`` re-checks the claim
   against the published bundle leaves: discrepancy confirmed,
   balance matches (dispute rejected), account absent from the tree,
   or snapshot never published. A bank cannot silently drop an
   account: absence is itself the adjudicated finding.

Honest limits: same codebase in-process, synthetic accounts, no real
app, no identity/KYC binding between a person and an account
reference, and adjudication reads the bundle leaf list (a real
deployment needs a privacy-preserving adjudicator who sees the leaf
without publishing it). Those are deployment limits, not v1.0 gates.
"""
import hashlib
import json

from .auditor import verify_attestation
from .merkle import MerkleSumTree, derive_account_id
from .verify import verify_inclusion

RECEIPT_FORMAT = "bankproof-depositor-receipt-v1"
DISPUTE_FORMAT = "bankproof-depositor-dispute-v1"


def _publication(bundle: dict, snapshot_id: str) -> dict | None:
    for pub in bundle.get("publications", []):
        if pub["object"].get("snapshot_id") == snapshot_id:
            return pub
    return None


def _proof_json(proof) -> dict:
    group_hashes, group_sum, main = proof
    return {
        "group_leaf_hashes": group_hashes,
        "group_sum": group_sum,
        "main_proof": [
            None if e is None else {"direction": e[0],
                                    "sibling_hash": e[1],
                                    "sibling_sum": e[2]}
            for e in main],
    }


def _checked_tree(pub: dict) -> MerkleSumTree:
    """The day's tree, refused unless it recomputes the published root."""
    obj = pub["object"]
    tree = MerkleSumTree(pub["leaves"],
                         snapshot_salt=bytes.fromhex(obj["snapshot_salt"]))
    if tree.root_hex != obj["liabilities_merkle_root"]:
        raise ValueError("bundle leaves do not recompute published root")
    return tree


def _receipt(pub: dict, snapshot_id: str, account_ref: str,
             tree: MerkleSumTree) -> dict:
    obj = pub["object"]
    leaves = pub["leaves"]
    return {
        "format": RECEIPT_FORMAT,
        "emulated": True,
        "snapshot_id": snapshot_id,
        "date": obj["timestamp"][:10],
        "snapshot_hash": pub["snapshot_hash"],
        "liabilities_merkle_root": obj["liabilities_merkle_root"],
        "liabilities_total_committed":
            obj["liabilities_total_committed"],
        "liabilities_leaf_count": obj["liabilities_leaf_count"],
        "snapshot_salt": obj["snapshot_salt"],
        "account_ref": account_ref,
        "balance_minor": leaves[account_ref],
        "proof": _proof_json(tree.inclusion_proof(account_ref)),
    }


def issue_receipt(bundle: dict, snapshot_id: str,
                  account_ref: str) -> dict:
    """Bank side: receipt for one depositor on one published day.

    Raises KeyError if the snapshot was never published or the
    account is not in that day's tree — the two cases the dispute
    path exists for, so issuance must not fabricate a receipt.
    Rebuilding the day's tree here is the honest cost of a single
    receipt (the leaves must recompute the published root before
    anything is issued); a batch over one day shares that one
    checked tree instead — see ``volunteer_run``.
    """
    pub = _publication(bundle, snapshot_id)
    if pub is None:
        raise KeyError(f"snapshot {snapshot_id!r} not published")
    if account_ref not in pub["leaves"]:
        raise KeyError(f"account not in tree for {snapshot_id!r}")
    return _receipt(pub, snapshot_id, account_ref, _checked_tree(pub))


# Sentinel for "not supplied by a batch caller": a supplied value may
# legitimately be None (no such publication), so None cannot serve.
_UNSET = object()


def _attestation_state(attestation: dict, bundle: dict | None,
                       snapshot_id) -> tuple[dict, dict | None]:
    """(stranger check, attested day) — depends on the day, not the leaf."""
    check = verify_attestation(attestation, bundle)
    day = next((d for d in attestation.get("days", [])
                if d["snapshot_id"] == snapshot_id), None)
    return check, day


def verify_receipt(receipt: dict, *, bundle: dict | None = None,
                   attestation: dict | None = None,
                   expected_balance: int | None = None) -> dict:
    """Depositor side: standalone check. Fail-closed, never raises."""
    return _verify_receipt(receipt, bundle=bundle,
                           attestation=attestation,
                           expected_balance=expected_balance)


def _verify_receipt(receipt: dict, *, bundle, attestation,
                    expected_balance, pub=_UNSET,
                    attestation_state=_UNSET) -> dict:
    """``verify_receipt``, with day-level inputs optionally precomputed.

    ``pub`` and ``attestation_state`` (a zero-argument callable) are
    for a batch over one published day, where both are the same for
    every receipt; when unset they are derived here exactly as the
    standalone path derives them. The receipt's own inclusion proof
    is recomputed on every call, batch or not.
    """
    failures = []
    if receipt.get("format") != RECEIPT_FORMAT:
        failures.append("unknown receipt format")
    try:
        account_id = derive_account_id(
            receipt["account_ref"],
            bytes.fromhex(receipt["snapshot_salt"]))
        ok = verify_inclusion(
            receipt["liabilities_merkle_root"],
            receipt["liabilities_total_committed"], account_id,
            receipt["balance_minor"], receipt["proof"],
            leaf_count=receipt["liabilities_leaf_count"])
        if not ok:
            failures.append(
                "inclusion proof does not recompute published "
                "root/total for this balance")
    except (KeyError, TypeError, ValueError):
        failures.append("malformed receipt")
    if expected_balance is not None \
            and receipt.get("balance_minor") != expected_balance:
        failures.append(
            f"receipt balance {receipt.get('balance_minor')} != "
            f"expected {expected_balance} minor units")
    if bundle is not None:
        if pub is _UNSET:
            pub = _publication(bundle, receipt.get("snapshot_id", ""))
        if pub is None:
            failures.append("snapshot not in published bundle")
        elif pub["snapshot_hash"] != receipt.get("snapshot_hash") or \
                pub["object"]["liabilities_merkle_root"] != \
                receipt.get("liabilities_merkle_root"):
            failures.append(
                "receipt root/hash does not match published day")
    if attestation is not None:
        check, day = (_attestation_state(attestation, bundle,
                                         receipt.get("snapshot_id"))
                      if attestation_state is _UNSET
                      else attestation_state())
        if check["verdict"] != "PASS":
            failures.append("auditor attestation does not verify: "
                            + "; ".join(check["failures"]))
        if day is None:
            failures.append("auditor did not attest this day")
        elif day["status"] == "DISPUTED":
            failures.append("auditor DISPUTED this day")
    return {"verdict": "FAILED" if failures else "VERIFIED",
            "failures": failures}


def file_dispute(*, account_ref: str, snapshot_id: str,
                 claimed_balance: int,
                 receipt: dict | None = None) -> dict:
    """Public dispute record: hashed reference, never the reference."""
    evidence = json.dumps(receipt, sort_keys=True) if receipt else ""
    return {
        "format": DISPUTE_FORMAT,
        "emulated": True,
        "snapshot_id": snapshot_id,
        "account_ref_hash": hashlib.sha256(
            f"bankproof-dispute:{account_ref}".encode()).hexdigest(),
        "claimed_balance_minor": claimed_balance,
        "receipt_balance_minor":
            receipt["balance_minor"] if receipt else None,
        "evidence_fingerprint": hashlib.sha256(
            evidence.encode()).hexdigest() if receipt else None,
    }


def adjudicate_dispute(dispute: dict, bundle: dict,
                       *, account_ref: str) -> dict:
    """Re-check a dispute against the published bundle.

    ``account_ref`` is supplied privately to the adjudicator and
    must hash to the dispute's public reference hash.
    """
    if hashlib.sha256(
            f"bankproof-dispute:{account_ref}".encode()).hexdigest() \
            != dispute.get("account_ref_hash"):
        return {"outcome": "REJECTED_REFERENCE_MISMATCH",
                "detail": "supplied reference does not match dispute"}
    pub = _publication(bundle, dispute.get("snapshot_id", ""))
    if pub is None:
        return {"outcome": "UPHELD_SNAPSHOT_NOT_PUBLISHED",
                "detail": "no publication for the disputed day"}
    leaves = pub["leaves"]
    if account_ref not in leaves:
        return {"outcome": "UPHELD_ACCOUNT_NOT_IN_TREE",
                "detail": "account absent from committed liabilities "
                          "tree; absence is the finding"}
    published = leaves[account_ref]
    if published != dispute["claimed_balance_minor"]:
        return {"outcome": "UPHELD_BALANCE_DISCREPANCY",
                "detail": f"published leaf {published} != claimed "
                          f"{dispute['claimed_balance_minor']} minor "
                          f"units"}
    return {"outcome": "REJECTED_BALANCE_MATCHES",
            "detail": "published leaf equals claimed balance"}


def volunteer_run(bundle: dict, attestation: dict,
                  account_refs: list[str]) -> dict:
    """Emulated volunteers: every ref verifies on the latest day.

    One published day, so the day-level work is done once, lazily:
    the publication lookup, the tree rebuild that must recompute
    the published root before any receipt is issued, and the
    auditor attestation's stranger check (pure-Python Ed25519 plus
    the bundle binding). What stays per volunteer is what is
    actually theirs: their inclusion proof, recomputed against the
    published root and total for exactly their balance, the bundle
    binding of their receipt and the attested status of the day.

    Until round 328 this called ``issue_receipt`` + ``verify_receipt``
    per volunteer, rebuilding the whole tree and re-verifying the
    attestation signature every time: cost per volunteer grew with
    the leaf count (measured 83 ms of CPU at 8,002 leaves, 389 ms
    at 32,002), so a run over most of the depositors was quadratic.
    Sharing day-level inputs changes no output — same receipts,
    verdicts, failures and exceptions, in the same order, pinned
    against the per-volunteer loop in
    ``tests/test_volunteer_run_cost.py`` — and it is also the shape
    of a real deployment, where the bank holds the day's tree and
    each depositor checks only their own receipt on their own
    machine. It does NOT make a lone depositor's standalone check
    cheaper; that path is ``verify_receipt``, unchanged.

    Laziness is semantic, not decorative: an empty run touches
    nothing, and a missing account raises KeyError before the tree
    is built, exactly as single issuance does.
    """
    snapshot_id = bundle["publications"][-1]["object"]["snapshot_id"]
    pub = tree = state = None

    def attestation_state():
        nonlocal state
        if state is None:
            state = _attestation_state(attestation, bundle, snapshot_id)
        return state

    results = []
    for ref in account_refs:
        if pub is None:
            pub = _publication(bundle, snapshot_id)
            if pub is None:
                raise KeyError(f"snapshot {snapshot_id!r} not published")
        if ref not in pub["leaves"]:
            raise KeyError(f"account not in tree for {snapshot_id!r}")
        if tree is None:
            tree = _checked_tree(pub)
        receipt = _receipt(pub, snapshot_id, ref, tree)
        results.append(_verify_receipt(
            receipt, bundle=bundle, attestation=attestation,
            expected_balance=receipt["balance_minor"], pub=pub,
            attestation_state=attestation_state))
    return {
        "snapshot_id": snapshot_id,
        "volunteers": len(results),
        "verified": sum(1 for r in results
                        if r["verdict"] == "VERIFIED"),
        "failed": [r["failures"] for r in results
                   if r["verdict"] != "VERIFIED"],
    }


def main() -> None:
    from .auditor import audit_bundle
    from .pilot import run_and_export
    bundle = run_and_export()
    attestation = audit_bundle(bundle)
    refs = sorted(k for k in bundle["publications"][-1]["leaves"]
                  if k.startswith("acct-"))[:25]
    run = volunteer_run(bundle, attestation, refs)
    print("BankProof depositor flow (EMULATED volunteers, synthetic)\n")
    print(f"Day {run['snapshot_id']}: {run['verified']}/"
          f"{run['volunteers']} receipts VERIFIED standalone against "
          f"published root + auditor attestation")
    # Dispute demo: wrong claimed balance, then a missing account.
    receipt = issue_receipt(bundle, run["snapshot_id"], refs[0])
    wrong = file_dispute(account_ref=refs[0],
                         snapshot_id=run["snapshot_id"],
                         claimed_balance=receipt["balance_minor"] + 100,
                         receipt=receipt)
    print("Wrong-balance dispute:",
          adjudicate_dispute(wrong, bundle, account_ref=refs[0]))
    missing = file_dispute(account_ref="acct-99999",
                           snapshot_id=run["snapshot_id"],
                           claimed_balance=50_000)
    print("Missing-account dispute:",
          adjudicate_dispute(missing, bundle, account_ref="acct-99999"))


if __name__ == "__main__":
    main()
