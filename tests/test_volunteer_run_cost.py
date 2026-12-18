"""volunteer_run: quadratic batch fixed, output pinned (round 328).

Round 327 measured and queued this: the emulated ``volunteer_run``
called ``issue_receipt`` + ``verify_receipt`` per volunteer, so it
rebuilt the whole day's Merkle-sum tree and re-verified the auditor
attestation (pure-Python Ed25519) for every single ref. Cost per
volunteer therefore grew with the leaf count — measured 2026-12-18
on a shared VM, CPU time, 8 volunteers: 83 ms per volunteer at
8,002 leaves, 389 ms at 32,002 — and a run over most depositors
was quadratic (500 leaves / 500 volunteers: 7.18 s of CPU).

The fix shares only day-level inputs (publication, root-checked
tree, attestation stranger check), lazily, and keeps every
volunteer's own inclusion proof recomputed. Speed is never bought
by cutting verification, so this file pins both halves:

- Equivalence oracle: the old per-volunteer loop, rebuilt here from
  the unchanged public ``issue_receipt`` / ``verify_receipt``, must
  agree with ``volunteer_run`` exactly — dict for dict, and
  exception type and arguments where it raises — over seeded random
  ref lists (empty, duplicates, shuffled, non-account leaves) on
  sub-floor / at-floor / grouped bundles, plus named adversarial
  cases (missing account first and late, leaves that do not
  recompute the root, tampered attestation signature, attestation
  bound to another bundle, DISPUTED day, duplicated snapshot id
  where the first publication wins, malformed attestation, no
  attestation at all).
- Structural cost, not wall time (no flaky clock assertions): a run
  builds the tree once and checks the attestation once however many
  volunteers there are, while still recomputing one inclusion proof
  per volunteer; an empty run and a missing-first-account run build
  nothing.

Synthetic data only.
"""
import copy
import random

import pytest

from bankproof import depositor
from bankproof.auditor import audit_bundle
from bankproof.depositor import issue_receipt, verify_receipt, volunteer_run
from bankproof.pilot import run_and_export


def _old_volunteer_run(bundle, attestation, account_refs):
    """The pre-round-328 loop, verbatim, as the independent oracle."""
    snapshot_id = bundle["publications"][-1]["object"]["snapshot_id"]
    results = []
    for ref in account_refs:
        receipt = issue_receipt(bundle, snapshot_id, ref)
        results.append(verify_receipt(
            receipt, bundle=bundle, attestation=attestation,
            expected_balance=receipt["balance_minor"]))
    return {
        "snapshot_id": snapshot_id,
        "volunteers": len(results),
        "verified": sum(1 for r in results
                        if r["verdict"] == "VERIFIED"),
        "failed": [r["failures"] for r in results
                   if r["verdict"] != "VERIFIED"],
    }


def _outcome(fn, bundle, attestation, refs):
    try:
        return ("returned", fn(bundle, attestation, refs))
    except Exception as exc:  # the oracle defines which ones are right
        return ("raised", type(exc).__name__, exc.args)


def _assert_same(bundle, attestation, refs):
    assert _outcome(volunteer_run, bundle, attestation, refs) == \
        _outcome(_old_volunteer_run, bundle, attestation, refs)


def _bundle(days, n_accounts, seed=20261215):
    bundle = run_and_export(days=days, n_accounts=n_accounts, seed=seed,
                            break_day=99, resolve_day=98, gap_day=97)
    return bundle, audit_bundle(bundle)


@pytest.fixture(scope="module")
def bundles():
    # 7 leaves (sub-floor plain tree), 16 (exactly the k-anonymity
    # floor), 32 over three days, 62 with another seed.
    return [_bundle(1, 5), _bundle(2, 14), _bundle(3, 30),
            _bundle(2, 60, seed=7)]


def _leaves(bundle):
    return sorted(bundle["publications"][-1]["leaves"])


def test_seeded_random_ref_lists_match_old_loop(bundles):
    cases = 0
    for index, (bundle, attestation) in enumerate(bundles):
        leaves = _leaves(bundle)
        rng = random.Random(328_000 + index)
        for _ in range(20):
            # With replacement: duplicates and any order are in scope,
            # as are the non-account liability leaves.
            refs = [rng.choice(leaves)
                    for _ in range(rng.randrange(0, 7))]
            _assert_same(bundle, attestation, refs)
            cases += 1
        _assert_same(bundle, attestation, [])
        _assert_same(bundle, attestation, leaves)            # everyone
        _assert_same(bundle, attestation, leaves[::-1][:9])  # reversed
        _assert_same(bundle, attestation, [leaves[0]] * 5)   # duplicates
        cases += 4
    assert cases == 96


def test_missing_account_and_root_mismatch_precedence(bundles):
    bundle, attestation = bundles[2]
    leaves = _leaves(bundle)
    _assert_same(bundle, attestation, ["acct-99999"])
    _assert_same(bundle, attestation, leaves[:3] + ["acct-99999"])
    _assert_same(bundle, attestation, ["acct-99999"] + leaves[:3])

    broken = copy.deepcopy(bundle)
    broken["publications"][-1]["leaves"][leaves[0]] += 1
    # Leaves no longer recompute the root: a real ref is refused, but
    # a missing ref still raises KeyError first and an empty run
    # still returns — laziness is what keeps those three apart.
    _assert_same(broken, attestation, leaves[:2])
    _assert_same(broken, attestation, ["acct-99999"])
    _assert_same(broken, attestation, [])
    with pytest.raises(ValueError):
        volunteer_run(broken, attestation, leaves[:1])
    with pytest.raises(KeyError):
        volunteer_run(broken, attestation, ["acct-99999"])
    assert volunteer_run(broken, attestation, [])["volunteers"] == 0


def test_failed_and_disputed_attestations_match_old_loop(bundles):
    bundle, attestation = bundles[2]
    _other_bundle, other_attestation = bundles[3]
    refs = _leaves(bundle)[:4]

    forged = copy.deepcopy(attestation)
    forged["auditor_signature"] = "00" * 64
    _assert_same(bundle, forged, refs)
    assert volunteer_run(bundle, forged, refs)["verified"] == 0

    _assert_same(bundle, other_attestation, refs)  # bound elsewhere
    _assert_same(bundle, None, refs)               # no attestation

    disputed = copy.deepcopy(attestation)
    disputed["days"][-1]["status"] = "DISPUTED"
    _assert_same(bundle, disputed, refs)
    assert all("DISPUTED" in " ".join(f)
               for f in volunteer_run(bundle, disputed, refs)["failed"])

    unattested = copy.deepcopy(attestation)
    unattested["days"] = unattested["days"][:-1]
    _assert_same(bundle, unattested, refs)

    malformed = copy.deepcopy(attestation)
    malformed["days"] = [{}]
    _assert_same(bundle, malformed, refs)  # same raise, same place


def test_duplicated_snapshot_id_first_publication_wins(bundles):
    bundle, attestation = bundles[2]
    doubled = copy.deepcopy(bundle)
    latest = doubled["publications"][-1]["object"]["snapshot_id"]
    # An earlier day now claims the latest day's id. The publication
    # lookup returns the FIRST match, so receipts come from that day
    # — the batch must not quietly "fix" this to the last one.
    doubled["publications"][0]["object"]["snapshot_id"] = latest
    refs = sorted(doubled["publications"][0]["leaves"])[:5]
    _assert_same(doubled, attestation, refs)
    _assert_same(doubled, attestation, [])


def test_day_level_work_once_proof_per_volunteer(bundles, monkeypatch):
    bundle, attestation = bundles[3]
    refs = _leaves(bundle)
    counts = {"trees": 0, "attestations": 0, "proofs": 0}
    real_tree = depositor.MerkleSumTree
    real_attestation = depositor.verify_attestation
    real_inclusion = depositor.verify_inclusion

    def counting_tree(*args, **kwargs):
        counts["trees"] += 1
        return real_tree(*args, **kwargs)

    def counting_attestation(*args, **kwargs):
        counts["attestations"] += 1
        return real_attestation(*args, **kwargs)

    def counting_inclusion(*args, **kwargs):
        counts["proofs"] += 1
        return real_inclusion(*args, **kwargs)

    monkeypatch.setattr(depositor, "MerkleSumTree", counting_tree)
    monkeypatch.setattr(depositor, "verify_attestation",
                        counting_attestation)
    monkeypatch.setattr(depositor, "verify_inclusion", counting_inclusion)

    run = volunteer_run(bundle, attestation, refs)
    assert run["verified"] == run["volunteers"] == len(refs)
    # The whole point, both halves: day-level work does not scale
    # with the volunteers, and no volunteer's proof is skipped.
    assert counts == {"trees": 1, "attestations": 1,
                      "proofs": len(refs)}

    counts.update(trees=0, attestations=0, proofs=0)
    assert volunteer_run(bundle, attestation, [])["volunteers"] == 0
    assert counts == {"trees": 0, "attestations": 0, "proofs": 0}

    with pytest.raises(KeyError):
        volunteer_run(bundle, attestation, ["acct-99999"] + refs)
    assert counts == {"trees": 0, "attestations": 0, "proofs": 0}
