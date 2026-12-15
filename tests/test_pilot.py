"""Tests for the emulated v0.3 pilot loop (src/bankproof/pilot.py).

Synthetic data only; SPI/M1/anchor are emulated in-process.
"""
import copy

from bankproof.pilot import SUSPENSE_LEAF, run_pilot
from bankproof.verify import canonical_snapshot_hash, verify_snapshot
from bankproof.pilot import EmulatedPilot


def _report():
    return run_pilot(days=15, n_accounts=200, break_day=5,
                     resolve_day=7, gap_day=10)


def test_daily_publication_all_pass_and_chain_links():
    rep = _report()
    assert rep["days_published"] == 14  # one gap day skipped
    assert rep["verdicts"] == {"PASS": 14, "FAILED": 0, "INCOMPLETE": 0}
    rows = rep["rows"]
    assert rows[0]["object"]["previous_snapshot_hash"] == "00" * 32
    for prev, cur in zip(rows, rows[1:]):
        assert cur["object"]["previous_snapshot_hash"] == prev["snapshot_hash"]
        assert cur["snapshot_hash"] == canonical_snapshot_hash(cur["object"])


def test_reconciliation_break_is_published_not_absorbed():
    rep = _report()
    assert len(rep["reconciliation_breaks"]) == 1
    brk = rep["reconciliation_breaks"][0]
    assert brk["unreconciled"] == 1_234_567
    row = next(r for r in rep["rows"] if r["date"] == brk["date"])
    # Parked in a named suspense leaf inside the committed tree.
    assert row["leaves"][SUSPENSE_LEAF] == 1_234_567
    assert row["object"]["liabilities_total_committed"] == sum(row["leaves"].values())
    # Every other day reconciles exactly.
    for r in rep["rows"]:
        if r["date"] != brk["date"]:
            assert r["unreconciled"] == 0
            assert r["spi_net_settlement"] - r["demand_deposits_delta"] \
                + r["suspense_resolved"] == 0


def test_suspense_resolution_is_published():
    rep = _report()
    assert rep["suspense_resolutions"][0]["resolved"] == 1_234_567
    after = [r for r in rep["rows"]
             if r["date"] > rep["suspense_resolutions"][0]["date"]]
    assert all(r["suspense_balance"] == 0 for r in after)
    assert all(SUSPENSE_LEAF not in r["leaves"] for r in after)


def test_publication_gap_is_flagged():
    rep = _report()
    assert len(rep["publication_gaps"]) == 1
    assert rep["publication_gaps"][0]["gap_days"] == 1


def test_balance_identity_and_m1_share_bounds_daily():
    for r in _report()["rows"]:
        o = r["object"]
        assert o["assets_total"] == o["liabilities_total"] + o["equity_total"]
        assert 0 <= r["m1_share_bps"] <= 10000
        assert r["demand_deposits_total"] <= r["system_m1_emulated"]
        assert r["coverage_count"] == 25


def test_deterministic_same_seed_same_hashes():
    a = [r["snapshot_hash"] for r in _report()["rows"]]
    b = [r["snapshot_hash"] for r in _report()["rows"]]
    assert a == b


def test_tampered_publication_fails_stranger_verification():
    pilot = EmulatedPilot(n_accounts=200)
    from datetime import date
    row = pilot.publish_day(date(2026, 12, 1))
    forged = copy.deepcopy(row["object"])
    forged["liabilities_total"] -= 1
    verdict = verify_snapshot(forged, leaves=row["leaves"],
                              key_log=pilot.key_log)
    assert verdict["verdict"] == "FAILED"


def test_tampered_reconciliation_breaks_signature_and_chain():
    # Round 275: reconciliation is inside CANONICAL_HASH_FIELDS, so
    # hiding the break after publication must FAIL stranger
    # verification (signature + archivist receipt), in Python too.
    rep = _report()
    row = next(r for r in rep["rows"] if r["unreconciled"] != 0)
    key_log = EmulatedPilot(n_accounts=1).key_log
    for mutate in (
            lambda o: o["reconciliation"].update(unreconciled=0),
            lambda o: o["reconciliation"].update(suspense_balance=0),
            lambda o: o["reconciliation"].update(m1_share_bps=0),
            lambda o: o.pop("reconciliation")):
        forged = copy.deepcopy(row["object"])
        mutate(forged)
        assert canonical_snapshot_hash(forged) != row["snapshot_hash"]
        verdict = verify_snapshot(forged, leaves=row["leaves"],
                                  key_log=key_log)
        assert verdict["verdict"] == "FAILED", verdict["failures"]


def test_export_bundle_is_json_and_schema_valid():
    import importlib.util
    import json
    from pathlib import Path

    from bankproof.pilot import run_and_export
    bundle = run_and_export()
    assert bundle["format"] == "bankproof-pilot-bundle-v1"
    assert len(bundle["publications"]) == 11
    json.dumps(bundle)  # serialisable as exported
    spec_dir = Path(__file__).resolve().parent.parent / "spec"
    spec = importlib.util.spec_from_file_location(
        "spec_validate_pilot", spec_dir / "validate.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    schema = json.loads((spec_dir / "proof-object.schema.json").read_text())
    for pub in bundle["publications"]:
        assert mod.validate(pub["object"], schema) == []
        assert pub["snapshot_hash"] == canonical_snapshot_hash(pub["object"])
    bad = copy.deepcopy(bundle["publications"][0]["object"])
    bad["reconciliation"]["unreconciled"] = 0.5
    assert mod.validate(bad, schema) != []
    bad2 = copy.deepcopy(bundle["publications"][0]["object"])
    del bad2["reconciliation"]["emulated"]
    assert mod.validate(bad2, schema) != []
