"""Property tests for the Merkle sum tree — the executable replacement
for the retired Lean challenge (formal/BankProofChallenge.lean, removed
2026-12-10; see "Why Lean was removed" in README.md).

The Lean challenge stated 7 theorems about the abstract construction
with a toy hash, all left with `sorry`. The properties below check the
SAME claims against the real implementation (SHA-256, canonical
encoding v1) with randomised trees, stdlib `random` only, fixed seeds
— no new dependency. What a randomised test cannot do is also stated
explicitly in each test's docstring, so a passing suite is never
oversold as a proof.

Mapping (Lean theorem -> test):
- Thm 1 inclusion soundness      -> test_inclusion_soundness_random
- Thm 2 inclusion completeness  -> test_inclusion_completeness_random
- Thm 3 root sum = leaf sum     -> test_root_sum_equals_leaf_sum_random
- Thm 4 no double counting      -> test_no_double_counting_random
- Thm 5 omission changes sum   -> test_omission_changes_sum_and_root
- Thm 6 root hash determines sum -> test_root_determined_by_leaf_set
  (testable form: same leaf set, any insertion order, gives the same
  root and total; changing one balance changes the root. "Same root
  implies same sum" for two *different* leaf sets cannot be tested
  without a SHA-256 collision, so it is checked in this indirect
  form and stated as such.)
- Thm 7 omission changes root   -> test_omission_changes_sum_and_root
- Paper Statement 5 (no cancellation; had no Lean counterpart)
                                  -> test_no_cancellation_random
"""
import json
import random
from pathlib import Path

from bankproof.merkle import MerkleSumTree

SEEDS = (20261210, 7, 42, 1234, 999)


def test_golden_vectors_file():
    """tests/vectors/merkle-vectors.json is the shared golden-vector
    file: any other implementation of canonical encoding v1 must
    reproduce these roots."""
    vectors = json.loads(
        (Path(__file__).parent / "vectors" / "merkle-vectors.json")
        .read_text(encoding="utf-8"))
    assert vectors["encoding"] == "canonical-v1"
    assert vectors["hash"] == "SHA-256"
    empty = MerkleSumTree(vectors["empty_tree"]["balances"])
    assert empty.root_hex == vectors["empty_tree"]["root_hex"]
    assert empty.total == vectors["empty_tree"]["total"] == 0
    for case in vectors["roots"]:
        tree = MerkleSumTree({k: int(v) for k, v in case["balances"].items()})
        assert tree.root_hex == case["root_hex"]


def _random_balances(rng, n, max_balance=10_000):
    return {f"a{i:03d}": rng.randint(0, max_balance) for i in range(n)}


def _random_tree(rng, n):
    return MerkleSumTree(_random_balances(rng, n)), _random_balances


def test_root_sum_equals_leaf_sum_random():
    """Lean Thm 3: the sum committed at the root is exactly the sum of
    all leaf balances (Invariant 8)."""
    for seed in SEEDS:
        rng = random.Random(seed)
        for n in (0, 1, 2, 3, 5, 15, 16, 17, 20, 31, 32, 33, 40):
            balances = _random_balances(rng, n)
            tree = MerkleSumTree(balances)
            assert tree.total == sum(balances.values())


def test_inclusion_completeness_random():
    """Lean Thm 2: every leaf has an inclusion proof that verifies
    against the root — sub-floor plain mode and grouped mode alike."""
    for seed in SEEDS:
        rng = random.Random(seed)
        for n in (1, 2, 3, 5, 15, 16, 20, 32, 40):
            balances = _random_balances(rng, n)
            tree = MerkleSumTree(balances)
            for ref, balance in tree.leaves:
                proof = tree.inclusion_proof(ref)
                assert proof is not None
                assert tree.verify_inclusion(ref, balance, proof) is True


def test_inclusion_soundness_random():
    """Lean Thm 1: a verifying proof implies the exact (id, balance)
    leaf is in the tree. Checked negatively: no tampered proof
    verifies. A positive proof of soundness (no forgery exists) is
    impossible to test — that would require enumerating all forgeries
    — so this test checks the forgeries an attacker can actually
    construct from a real proof: wrong balance, wrong account,
    proof from another tree, proof for a non-member."""
    for seed in SEEDS:
        rng = random.Random(seed)
        for n in (2, 3, 5, 16, 20, 32):
            balances = _random_balances(rng, n)
            tree = MerkleSumTree(balances)
            other = MerkleSumTree(
                {k: v + 1 for k, v in balances.items()})
            for ref, balance in tree.leaves:
                proof = tree.inclusion_proof(ref)
                assert proof is not None
                # Wrong balance for the same account.
                assert tree.verify_inclusion(
                    ref, balance + 1, proof) is False
                # Right balance, wrong account.
                wrong_ref = next(r for r, _ in tree.leaves if r != ref)
                assert tree.verify_inclusion(
                    wrong_ref, balance, proof) is False
                # Proof from a different tree (same accounts, other root).
                assert tree.verify_inclusion(
                    ref, balance, other.inclusion_proof(ref)) is False
            # Non-member: no proof exists, and a fabricated one fails.
            assert tree.inclusion_proof("not-a-member") is None
            any_ref, any_bal = tree.leaves[0]
            assert tree.verify_inclusion(
                "not-a-member", any_bal,
                tree.inclusion_proof(any_ref)) is False


def test_no_double_counting_random():
    """Lean Thm 4: each account occurs exactly once in the leaf list,
    and the total attributed to it is exactly its balance. The leaf
    list is built from a dict, so a duplicate ref is impossible by
    construction; the test pins the consequence — every leaf counted
    once, group sums equal to the sum of their group balances."""
    for seed in SEEDS:
        rng = random.Random(seed)
        for n in (1, 3, 16, 20, 32, 40):
            balances = _random_balances(rng, n)
            tree = MerkleSumTree(balances)
            refs = [ref for ref, _ in tree.leaves]
            assert len(refs) == len(set(refs)) == n
            assert sum(bal for _, bal in tree.leaves) == tree.total
            for ref, balance in tree.leaves:
                assert sum(b for r, b in tree.leaves if r == ref) == balance
            if tree.grouped:
                for group in tree._group_list:
                    assert sum(bal for _, _, bal, _ in group) >= 0
                    assert (sum(bal for _, _, bal, _ in group)
                            == sum(balances[ref] for _, ref, _, _ in group))


def test_omission_changes_sum_and_root():
    """Lean Thm 5 (omission changes the sum) and Thm 7 (omission
    changes the root): removing one positive-balance leaf strictly
    decreases the committed total and changes the root hash. A bank
    therefore cannot omit a liability and keep the same published
    total or root."""
    for seed in SEEDS:
        rng = random.Random(seed)
        for n in (2, 3, 5, 16, 20, 32):
            balances = _random_balances(rng, n, max_balance=10_000)
            # Force at least one positive balance to remove, and one
            # zero balance (randint(0, 10000) almost never yields 0).
            balances["a000"] = 100
            balances[f"a{n - 1:03d}"] = 0
            positive = [r for r, b in balances.items() if b > 0]
            tree = MerkleSumTree(balances)
            victim = positive[0]
            reduced = {r: b for r, b in balances.items() if r != victim}
            smaller = MerkleSumTree(reduced)
            assert smaller.total < tree.total
            assert smaller.root != tree.root
            # The omitted account's old proof no longer verifies
            # against the new root.
            old_proof = tree.inclusion_proof(victim)
            assert smaller.verify_inclusion(
                victim, balances[victim], old_proof) is False
            # Zero-balance omission: the total is unchanged, but the
            # root still changes — the leaf set, not just the sum, is
            # committed. (This closes the gap the retired Lean
            # challenge called Theorem 8, `omission_zero_changes_root`,
            # which no Lean theorem covered.)
            zero_refs = [r for r, b in balances.items() if b == 0]
            if zero_refs:
                zero_victim = zero_refs[0]
                reduced_zero = {r: b for r, b in balances.items()
                                if r != zero_victim}
                smaller_zero = MerkleSumTree(reduced_zero)
                assert smaller_zero.total == tree.total
                assert smaller_zero.root != tree.root


def test_root_determined_by_leaf_set():
    """Lean Thm 6, testable form: the root (hash and sum) is a
    function of the leaf set alone. The same leaf set in any
    insertion order gives the same root and total; changing a single
    balance changes the root."""
    for seed in SEEDS:
        rng = random.Random(seed)
        for n in (2, 3, 5, 16, 20, 32):
            balances = _random_balances(rng, n)
            tree = MerkleSumTree(balances)
            shuffled = dict(rng.sample(list(balances.items()), len(balances)))
            assert MerkleSumTree(shuffled).root == tree.root
            assert MerkleSumTree(shuffled).total == tree.total
            # One balance changed: different root, and the old proof
            # for that account fails against the new tree.
            victim = next(iter(balances))
            changed = dict(balances)
            changed[victim] = changed[victim] + 1
            other = MerkleSumTree(changed)
            assert other.root != tree.root
            assert other.total == tree.total + 1
            assert other.verify_inclusion(
                victim, balances[victim],
                tree.inclusion_proof(victim)) is False


def test_no_cancellation_random():
    """Paper Statement 5 (no cancellation; never formalised in Lean):
    with non-negative leaves, every subtree sum is at least as large
    as any single leaf balance in it, and the root sum is at least
    the largest single balance. A fake negative balance cannot
    offset a real liability — negative leaves are rejected at
    construction."""
    for seed in SEEDS:
        rng = random.Random(seed)
        for n in (1, 3, 16, 20, 32):
            balances = _random_balances(rng, n)
            tree = MerkleSumTree(balances)
            assert tree.total >= max(balances.values(), default=0)
            if tree.grouped:
                for group in tree._group_list:
                    group_sum = sum(bal for _, _, bal, _ in group)
                    assert group_sum >= max(bal for _, _, bal, _ in group)
