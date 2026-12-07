# Formal Conjectures — submission checklist (BankProof Merkle theorems)

Target repository: **https://github.com/google-deepmind/formal-conjectures**
Status: **DRAFT — nothing has been submitted.** No issue opened, no
PR opened, no CLA signed for this contribution yet. This package is
preparation only.

## Files in this folder

| File | What it is | Intended destination in `formal-conjectures` |
|---|---|---|
| `BankProofMerkle.lean` | The theorem statements (Formal Conjectures file format) | `FormalConjectures/Other/BankProofMerkle.lean` |
| `BankProofMerkleDefs.lean` | The definitions the statements need | `FormalConjecturesForMathlib/BankProof/MerkleSumTree.lean` (+ add to the index in `FormalConjecturesForMathlib.lean`) |
| `README.md` | This checklist | — |

## Step-by-step submission checklist

Derived from `google-deepmind/formal-conjectures/CONTRIBUTING.md`
(read 2026-12-06; re-check it before submitting — the guide is the
authority, not this file).

1. **Sign the Google CLA** — https://cla.developers.google.com/
   (once per contributor; check first whether one is already on file).
   Without it, no PR can be accepted.
2. **Open a GitHub issue first** describing the planned contribution,
   *before* the PR. Draft issue text is in
   `submissions/outreach/formal-conjectures-issue.md`. The issue must
   ask the maintainers the open question in §"Fit assessment" below
   (folder choice), rather than assuming it.
3. **Wait for / incorporate maintainer feedback on the issue**, in
   particular: is `FormalConjectures/Other/` the right home, or do
   they want a new top-level directory, or do they consider the
   statements out of scope?
4. **Fork the repo, create a branch**, clone with `elan`/`lake`
   installed:
   ```bash
   git clone https://github.com/google-deepmind/formal-conjectures
   cd formal-conjectures
   lake exe cache get   # download prebuilt Mathlib oleans
   lake build
   ```
5. **Place the files** as in the table above. Definitions go in
   `FormalConjecturesForMathlib/` (per the guide: "Definitions and
   results which are needed to formulate the conjecture should be
   added in a separate file in `FormalConjecturesForMathlib`"), and
   the file must be added to the index in
   `FormalConjecturesForMathlib.lean`.
6. **Remove the DRAFT header notes** (or adapt them) and fill in the
   arXiv reference: the BankProof preprint must exist on arXiv first
   (see the blocker in §"Blockers"). Replace "arXiv ID TBD" with the
   real ID and the real arXiv URL, and verify the embedded links are
   not broken (guide step 7).
7. **Build check**: `lake build` must pass on the whole project.
   ⚠️ This has **not** been done: no Lean toolchain is installed on
   the machine where these files were drafted, so the `.lean` files
   have not been type-checked at all. Expect errors on first build
   (imports, `List.sum`/`Nodup` API names, `Rat` division lemmas,
   the `Decidable` instance for `isValidProof`). Budget a full
   fix-up round before opening the PR.
8. **Submit the PR** and link it to the issue from step 2. All
   submissions require review; PRs fixing incorrect statements are
   also welcome, so a correction round should be expected.

## Attributes used, and why

Every statement has exactly one category tag and at least one AMS
tag, as the guide requires.

| Statement | Category | AMS | Why |
|---|---|---|---|
| `total_eq_sum_leaf_balances` | `API` | 05, 68 | Basic theory around the new `MerkleSumTree` definition. |
| `no_double_count` | `API` | 05, 68 | Same: theory around the definition. |
| `leaf_balance_le_total` | `API` | 05, 68 | Same. |
| `inclusion_verifier_sound` | `API` | 05, 68 | Same. |
| `inclusion_verifier_complete` | `API` | 05, 68 | Same. |
| `no_negative_leaf` | `test` | 05, 68 | Unit-test-style check on the definition. |
| `snapshot_valid_isDecidable` | `test` | 68, 91 | Unit-test-style check on `Snapshot`/`isValidProof`. |

AMS numbers (MSC2020): **05** Combinatorics, **68** Computer science,
**91** Game theory, economics, social and behavioral sciences.

## Deliberate decisions (do not change silently)

- **`research open` was NOT used.** The Merkle theorems are provable
  by induction on the tree; `research open` means "an unsolved open
  mathematical problem or conjecture for which no solution or proof
  is currently accepted". Using it would mislabel the contribution
  and would be caught in review.
- **`research solved` was NOT used.** No Lean proof exists yet, and
  the `Arxiv` folder accepts **only open problems** from arXiv
  ("do not add solved problems from arXiv"). A `research solved`
  file in `FormalConjectures/Arxiv/` would violate the guide twice over.
- **Folder is `Other`, not `Arxiv`.** The source is an arXiv preprint,
  but the `Arxiv` folder is for *open problems* from arXiv. Our
  statements are provable API/test statements whose source happens
  to be an arXiv preprint, so `Other` ("anything that doesn't fit
  above") is the honest folder. The guide also says: if the source
  genuinely doesn't fit any folder, open an issue to discuss adding
  a new top-level directory before doing so — that is exactly what
  the draft issue asks.
- **The hash function is abstracted away, on purpose.** The binding
  property of a Merkle tree rests on collision-resistance, a
  cryptographic assumption, not a Lean theorem. The statements prove
  the arithmetic (sums, counting, inclusion paths), and the file
  says so in its header. Do not "strengthen" the statements to claim
  hash-binding in Lean.
- **`sorry` in the statements is correct here.** In Formal Conjectures
  the *statements* are the contribution; proofs, when supplied, live
  in the contributor's own repository and are linked with
  `@[formal_proof]`. (This is the opposite of Formal Papers, where
  `sorry` is forbidden — see `submissions/formal-papers/NOTES.md`.)

## Fit assessment — what the maintainers are likely to accept vs. push back on

**Likely to accept:**
- The file format, header, `module`, `@[expose] public section`,
  namespace, and attribute usage follow the guide's template exactly.
- API/test statements with full definitions in
  `FormalConjecturesForMathlib/` are a supported contribution shape.
- The honest category choice and the explicit note about why
  `research open` does not apply should read well in review.

**Likely pushback (be ready for it):**
- **Scope.** Formal Conjectures targets research-level problems; it
  says textbook problems should only be contributed if directly
  related to a research-level problem. The maintainers may judge
  Merkle-tree arithmetic as too elementary / too applied (it is
  computer-science infrastructure, not open mathematics) and decline
  or ask for it to live elsewhere (e.g. Mathlib, or the BankProof
  repo itself). The honest answer is that the challenge's real home
  is the BankProof repository; Formal Conjectures is a bonus venue,
  not the only one. Do not argue scope — ask what they would accept.
- **Folder.** They may prefer a new top-level directory, or
  `FormalConjectures/Other/` with a different filename, or reject
  `Other` for an arXiv-sourced item. The draft issue asks this
  explicitly; follow their answer.
- **The `Snapshot`/`isValidProof` test statement.** It is the least
  "conjecture-like" item (a decidability check on a banking
  snapshot). If reviewers object, drop that one statement and keep
  the Merkle file focused — the Merkle theorems stand on their own.
- **Missing proofs.** API/test statements do not require proofs in
  this repo, but reviewers may still ask whether the statements are
  even true as written (e.g. `inclusion_verifier_sound` as stated
  relies on the path-folding definition; a wrong fold would make it
  false). The first `lake build` + a careful re-read is the answer,
  not an argument.

## Blockers (before step 2 can start)

1. **The BankProof arXiv preprint does not exist yet.** The reference
   in both `.lean` files says "arXiv ID TBD" — no ID has been
   invented. The paper manuscript is being written separately in
   `~/workspace/bank-proof/paper/` (by another agent). Do not open
   the issue until the preprint is posted and the ID/URL are real.
2. **No Lean toolchain on the drafting machine.** `lake build` has
   never been run on these files. A machine with `elan`/`lake` and a
   `formal-conjectures` checkout is required before step 4.
3. **Google CLA** must be signed by the contributor (human-only step).
4. **Maintainer agreement on folder/scope** via the issue (step 2–3).

## Sources checked

- `google-deepmind/formal-conjectures/CONTRIBUTING.md` (fetched
  2026-12-06): contribution process, folder/category rules, file
  structure template, `@[category]` / `@[AMS]` / `@[question]` /
  `@[formal_proof]` semantics, style guidelines.
- BankProof `docs/02-formal-model.md` (Invariants 1, 2, 5, 6, 7, 8, 9),
  `docs/04-proof-of-liabilities.md`, `formal/BankProof.lean`.
