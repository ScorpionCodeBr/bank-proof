# 04 — Proof of liabilities: Merkle sum trees

## The problem

A bank can make its balance sheet look solvent by *omitting*
liabilities: deposits it does not list do not appear in `L`, so
`A = L + E` still "adds up" with an inflated `E`. The public needs
a proof that the published total is the sum of *all* accounts —
without seeing any individual account.

## The tool: Merkle sum tree

The same construction crypto exchanges use for proof-of-reserves:

- Each liability account is a **leaf**: `hash(account_id, balance)`,
  where `account_id` is a pseudonymous identifier (e.g. a salted
  hash of the real account number, salt known only to the depositor
  and the bank).
- Each internal node stores the **sum** of its children's balances
  plus the hash of its children.
- The **root** commits to two things at once: the set of accounts
  (via hashes) and their total (via the sum).

Properties:

1. **Inclusion proof.** Any depositor, given her leaf and the
   sibling nodes on the path to the root, can verify her balance
   is included in the total — in `O(log n)` steps, without seeing
   other accounts.
2. **Total is binding.** The bank cannot publish a root whose sum
   differs from the sum of the leaves: the root *is* computed from
   them, and anyone re-computing from a published leaf set gets
   the same root.
3. **Privacy.** Balances of others are never revealed; only sums
   on the path are shown, and those are sums of subtrees, not
   individuals.

## What it does not prove — and the fix

A Merkle sum tree proves the published liabilities are *internally
consistent and complete relative to the leaf set the bank supplied*.
It does not prove the bank supplied *every* account. That gap is
closed by independent checks, not by the tree alone:

- **Depositor self-checks:** every depositor can verify inclusion;
  a missing account is discovered by its owner. The more depositors
  check, the stronger the guarantee — this is the Bitcoin-like
  property: verification is distributed.
- **Reconciliation:** total liabilities must reconcile with payment
  systems, central-bank reserve accounts, deposit-insurance records,
  and tax reporting — each an independent source that sees a
  different slice of the same money.
- **Auditor attestation:** an independent auditor signs the leaf
  set's completeness, on a sample plus controls, and is liable
  for a false signature.
- **Negative-balance check:** the tree must reject negative leaves
  (a classic trick: a fake negative balance cancels a real one).

## Design rules for v0.1

- Leaves are sorted deterministically; the root is recomputed by
  the verifier, never trusted from the bank's word.
- Each snapshot publishes: root hash, total, leaf count, timestamp,
  tree depth, and the hash function used.
- Inclusion proofs are available to each depositor through a
  private channel (the bank's app), and the *format* is public.
- The prototype implements this in `src/bankproof/merkle.py`
  with SHA-256, on synthetic data.

## The proving systems behind this

The tree alone does not prove non-negativity of the leaves or the
correctness of the sums — that needs a zero-knowledge proof
constraining the tree inside a circuit. The state of the art of
those systems (Groth16, Plonk, STARKs, Bulletproofs, recursion,
zkVMs, small fields) is surveyed in
`docs/13-zero-knowledge-proofs-for-liabilities.md`.
