"""Hostile-cost regressions (round 327, first response-time round).

Response time is quality: a verifier must never pay for data an
untrusted object merely DECLARES, only for data actually supplied.
Measured before the fix (2026-12-18): a proof object declaring
160M leaves with a single group root supplied cost ~3s of CPU
materialising the group partition just to count it, and 10**12
declared leaves got the process OOM-killed. A 5,000-digit integer
literal crashed the CLI with a traceback instead of the documented
input error. Synthetic data only.
"""
import json
import time

from bankproof.cli import main as cli_main
from bankproof.merkle import (DEFAULT_SNAPSHOT_SALT, MerkleSumTree,
                              _group_count, _group_root,
                              _partition_groups)
from bankproof.verify import canonical_snapshot_hash, verify_snapshot


def _balances(n):
    return {f"acct-{i:05d}": (i * 7919) % 500_000_00 + 100
            for i in range(n)}


def _object(tree, leaf_count):
    obj = {
        "bank": "Synthetic Bank (EXAMPLE)", "snapshot_id": "hostile-1",
        "timestamp": "2026-12-06T23:00:00-03:00", "currency": "USD",
        "assets_total": tree.total + 80_000_000,
        "liabilities_total": tree.total, "equity_total": 80_000_000,
        "liabilities_merkle_root": tree.root_hex,
        "liabilities_total_committed": tree.total,
        "liabilities_leaf_count": leaf_count,
        "tree_depth": tree.tree_depth, "hash_function": "SHA-256",
        "encoding_version": 1, "key_id": "test-key-1",
        "snapshot_salt": DEFAULT_SNAPSHOT_SALT.hex(),
        "k_anonymity": min(leaf_count, 16),
        "privacy_floor_met": leaf_count >= 16,
        "coverage": {"coverage_count": 0, "coverage_value": 0},
        "previous_snapshot_hash": "00" * 32,
        "bank_signature": "ab" * 64,
        "anchor": {"method": "opentimestamps",
                   "anchored_at": "2026-12-06T23:05:00-03:00"},
    }
    obj["archivist_receipt"] = {
        "snapshot_hash": canonical_snapshot_hash(obj),
        "observed_at": "2026-12-06T23:01:00-03:00"}
    obj["anchor"]["snapshot_hash"] = canonical_snapshot_hash(obj)
    return obj


def test_group_count_equals_partition_length():
    # Equivalence oracle: the O(1) count is the partition length,
    # at every boundary (sub-floor, exact groups, merged remainder).
    for size in (2, 3, 16, 17):
        for n in range(0, 2000):
            assert _group_count(n, size) == len(_partition_groups(n, size)), \
                (n, size)


def test_declared_leaf_count_costs_nothing():
    tree = MerkleSumTree(_balances(32))
    for declared in (160_000_000, 10 ** 12, 10 ** 100):
        obj = _object(tree, declared)
        cpu0 = time.process_time()
        result = verify_snapshot(obj, group_roots=[("00" * 32, 0)])
        # CPU, not wall: a shared CI box must not flake this. Before
        # the fix the first case alone burned ~3s of CPU and the
        # second was OOM-killed; counting is now arithmetic.
        assert time.process_time() - cpu0 < 0.5, declared
        assert result["verdict"] == "FAILED"
        assert "group_roots count !=" in \
            result["checks"]["root_recomputation"]["detail"]


def test_group_roots_boundaries_still_recompute():
    # Same acceptances as before at the partition boundaries:
    # 31 = one merged group, 32/47 = two, 48 = three.
    for n in (16, 31, 32, 47, 48, 100):
        balances = _balances(n)
        tree = MerkleSumTree(balances)
        roots = []
        for group in tree._group_list:
            group_sum = sum(b for _, _, b, _ in group)
            roots.append((_group_root([h for _, _, _, h in group],
                                       group_sum).hex(), group_sum))
        result = verify_snapshot(_object(tree, n), group_roots=roots)
        assert result["checks"]["root_recomputation"]["status"] == "pass", n
        short = verify_snapshot(_object(tree, n),
                                group_roots=roots[:-1])
        assert short["verdict"] == "FAILED", n


def test_cli_huge_integer_is_input_error_not_traceback(tmp_path, capsys):
    path = tmp_path / "huge.json"
    path.write_text('{"snapshot_id": "x", "liabilities_total": '
                    + "9" * 5000 + "}")
    assert cli_main(["verify", str(path)]) == 2
    assert "integer too large" in capsys.readouterr().err


def test_cli_valid_object_unchanged(tmp_path):
    tree = MerkleSumTree(_balances(32))
    path = tmp_path / "ok.json"
    path.write_text(json.dumps(_object(tree, 32)))
    # Bare object: root not recomputed, signature unchecked.
    assert cli_main(["verify", str(path)]) == 1
