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
2. **Total is binding — only in the fixed construction.** The bank
   cannot publish a root whose sum differs from the sum of the
   leaves *if* each node's hash binds its children's values as
   well as their hashes (`h = H(vl ‖ vr ‖ hl ‖ hr)`, the
   **Maxwell+** construction). The naive Maxwell construction —
   node hash over child hashes only, sums carried alongside,
   unprotected — is formally **insecure**: Hu, Zhang & Guo
   (2018, ePrint 2018/1139) show an exchange with `n` accounts
   can present valid proofs covering only **one** account's
   balance, proving liabilities far below the real ones. Chalkias,
   Chatzigiannis & Ji (2022, ePrint 2022/043) add that production
   implementations broke in further ways: SHA-1 hashing, hash
   outputs truncated to 8 bytes, wrong tree inputs, non-unique
   user IDs. **Correction recorded in round 39:** the v0.1
   prototype (`src/bankproof/merkle.py`) does **not** implement
   the binding construction — its root is a plain hash over the
   ordered leaf hashes, the `_node_hash` helper that would bind
   the sums is never called, `total` is a separate attribute not
   bound to the root, and inclusion proofs carry sibling hashes
   only, no sibling sums, so a verifier cannot re-sum the path.
   Property 2 above therefore did **not** hold for the prototype
   as built; it held for the Maxwell+ construction the spec must
   mandate. **Fixed 09/12/2026 (code round, outside the hourly
   research):** `src/bankproof/merkle.py` now builds the tree with
   (hash, sum) per node via `_node_hash`, inclusion proofs carry
   sibling sums (with a `None` entry per promoted level), and
   `verify_inclusion` recomputes both the root hash and the total
   along the path — a tampered balance, sibling sum, or published
   total fails verification. 10 tests pass, including 4 new ones for
   the fix, and proofs verify for 1–1,000 leaves. The demo root
   changed accordingly (new root `bd4d9170…`, total still
   US$ 920,000,000). See `docs/13 §13.2` and `docs/13 §13.5`,
   ponto 8.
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
- **Node hashes must bind the children's sums (Maxwell+).**
  Fixed 09/12/2026: the v0.1 prototype now does this (see property
  2 above). No future version may ship a tree whose root does not
  cryptographically bind the total.
- The prototype implements this in `src/bankproof/merkle.py`
  with SHA-256, on synthetic data.

## The proving systems behind this

The tree alone does not prove non-negativity of the leaves or the
correctness of the sums — that needs a zero-knowledge proof
constraining the tree inside a circuit. The state of the art of
those systems (Groth16, Plonk, STARKs, Bulletproofs, recursion,
zkVMs, small fields) is surveyed in
`docs/13-zero-knowledge-proofs-for-liabilities.md`.
