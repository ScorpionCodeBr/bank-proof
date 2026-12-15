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
   any other account's balance (see property 3 and "Stage 1
   k-anonymity" below for exactly what a proof does reveal).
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
   the fix, and proofs verify for 1–1,000 leaves. **Fixed
   09/12/2026 (council phase 2, R10/R11):** canonical encoding v1
   (length-prefix binary, `src/bankproof/merkle.py`) and Stage 1
   k-anonymity grouping (K=16) replaced the f-string encoding and
   the leaf-level proofs. Inclusion proofs are now two-part — group
   membership (the group's leaf hashes, no balances, + `group_sum`)
   plus a direction-bit Merkle-sum proof of the group to the root —
   and the standalone verifier (`src/bankproof/verify.py`) checks
   them without the bank's leaf list. The demo root changed
   accordingly (new root `7c65ce54…`, total still
   US$ 920,000,000). 70 tests pass, and proofs verify for 1–12,400
   leaves. See `docs/13 §13.2` and `docs/13 §13.5`,
   ponto 8.
3. **Privacy — what inclusion proofs actually reveal.** Inclusion proofs
   reveal sibling subtree sums along the path, **including single-account
   balances at the leaf level**: the first sibling of a leaf is itself a leaf,
   so its "sum" is that account's exact balance, in plaintext
   (`src/bankproof/merkle.py: inclusion_proof` returns `(sibling_hash,
   sibling_sum)` per level; `verify_inclusion` adds `sib_sum` to the running
   total). Higher siblings reveal subtree sums from which further balances can
   be narrowed down, especially in small subtrees. The sibling's identity is
   pseudonymous, but its balance is not hidden. This is a known property of
   Merkle sum trees (Buterin, "Having a safe CEX: proof of solvency and
   beyond", 19 Nov 2022). Mitigations, in two stages: **Stage 1 (now)** —
   k-anonymity floor K=16 with per-snapshot leaf permutation (see "Stage 1
   k-anonymity" below); a bank with fewer than 16 accounts cannot reach the
   floor without zero-balance dummy leaves, and dummy leaves hide nothing.
   **Stage 2 (v0.3)** — Pedersen commitments + range proofs (Bulletproofs) or
   a STARK over the tree, so that no plaintext sum is revealed at all (see
   `docs/13 §13.5`, points 1–3). "Per-proof blinding" of a plaintext sum alone
   is **not** a mitigation: blinding a sum breaks the verifier's re-summation,
   and is only a mitigation if it is a homomorphic commitment — in which case
   it already is Stage 2.

   *Implementation note (09/12/2026): the paragraph above states what
   the pre-group construction revealed, and is kept verbatim as the
   correction of the previous false claim. The code now implements
   Stage 1: `inclusion_proof` returns a two-part proof
   `(group_leaf_hashes, group_sum, main_proof)` whose main-proof
   entries carry a direction bit, so the leaf-level leak it describes
   no longer occurs for snapshots with 16 or more accounts — the leak
   is bounded as specified in "Stage 1 k-anonymity" below. For
   snapshots with fewer than 16 accounts the leak persists exactly as
   described, and the snapshot publishes `K_FLOOR_NOT_REACHED`.*

## Stage 1 k-anonymity (K=16) + per-snapshot permutation

Let `n` be the number of accounts in the snapshot, `salt` a public
32-byte salt generated per snapshot and published in the proof
object, and `K = 16`.

1. **Permutation.** Leaves are ordered by `H(snapshot_salt ‖
   account_id)`, with `H = SHA-256` and `account_id` the canonical
   16-byte id. The salt is new every snapshot; the order — and
   therefore the groups — is remade every snapshot, destroying the
   longitudinal difference attack (comparing subtree sums across
   snapshots to isolate one account).
2. **Groups.** The ordered list is partitioned into consecutive
   groups of exactly 16 leaves; the last group has 16–31 leaves
   (if `n` is not a multiple of 16, the remainder merges with the
   previous group). If `n < 16`, the whole snapshot is a single
   group and the floor is **not** reached: the snapshot publishes
   `k_anonymity = n` and the flag `K_FLOOR_NOT_REACHED`, and the
   tree is built as a plain leaf-level tree. Zero-balance dummy
   leaves **do not** count towards the floor.
3. **Group commitment (flat, not Merkle).** For each group `G` with
   leaves `(h_1, b_1), …, (h_m, b_m)` (canonical leaf hashes, in
   order): `group_root = SHA-256(be32(2) ‖ be32(m) ‖ h_1 ‖ … ‖ h_m
   ‖ be64(Σb_i))`, `group_sum = Σb_i`. The label `2` is domain
   separation (leaf `0`, node `1`, group `2`).
4. **Main tree.** The Merkle-sum tree is built over the groups as
   leaves: a main-tree "leaf" is `(group_root, group_sum)`. The
   main tree's root and total are the snapshot's root and total.
   The total stays bound (the soundness theorem applies to the
   groups).
5. **Inclusion proof for one account.** Two parts: (a) *group
   membership*: the list of the group's `m` leaf hashes (hashes
   only, no balances) + `group_sum`; the depositor checks that her
   leaf is in the list and that `SHA-256(be32(2) ‖ be32(m) ‖ h_1 ‖
   … ‖ h_m ‖ be64(group_sum))` equals the corresponding leaf of
   the main tree; (b) *group inclusion*: the standard Merkle-sum
   proof of the group up to the root, with direction bits, where
   each sibling is a whole group (≥16 accounts) or a subtree of
   groups.
6. **Precise guarantee.** The depositor learns: the pseudonymous
   hashes of the other 15 accounts in her group, and the sum of
   the other 15 balances (`group_sum − her balance`). She does not
   learn any other single account's balance. Honest limit: if 15
   members of a group collude (or their balances are known by
   another route), the 16th balance is revealed by subtraction;
   and the bank still knows everything — Stage 1 protects
   depositors from each other, not from the bank.

**Why not truncation (rejected).** The earlier proposal — "the
proof truncates at the lowest level whose sibling subtree has ≥16
leaves" — is not an implementable specification as written.
Truncating the proof means the verifier no longer receives the
siblings below the truncation level; but then it cannot recompute
the root from the leaf — a truncated proof proves only that *some*
subtree of ≥16 leaves is in the tree, not that the depositor's leaf
is in that subtree. Membership of the leaf in the subtree would
have to be established by another mechanism, which was never
defined. If, on the contrary, the proof keeps carrying the siblings
down to the leaf, the leaf-level leak persists in full and the
"K=16" is fiction. The group construction above is what replaces
it: it proves what it promises.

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
- **Independent counterparty (Invariant 8c).** The tree binds the
  list the bank delivered — and nothing else. Every liability
  entry that has no independent counterparty record is
  `UNVERIFIED_ENTRY`: it is only as trustworthy as the bank's word
  that it entered the list at all. The general principle is that
  every entry without an independent counterparty gains one; the
  mechanism for the entry channel with no prior electronic record
  — cash deposits, which create a second entry at another bank —
  is specified in `docs/07` (cross-reference; the mechanism itself
  is documented there, not here).

## Design rules for v0.1

- Leaves are ordered deterministically per snapshot (permutation
  by `H(snapshot_salt ‖ account_id)`, salt published in the proof
  object); the root is recomputed by the verifier, never trusted
  from the bank's word.
- Each snapshot publishes: root hash, total, leaf count, timestamp,
  tree depth, the hash function used, `snapshot_id`,
  `encoding_version`, `key_id`, `snapshot_salt`, `k_anonymity`,
  `privacy_floor_met`, and coverage (`coverage_count`,
  `coverage_value`) — see `spec/proof-object.example.json`.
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
