# Adversarial review — BankProof (2026-12-09)

Reviewer role: adversarial. Method: read the README, the paper (`paper/paper.md`,
`paper/SUBMISSION.md`), the Lean files (`formal/BankProof.lean`,
`formal/BankProofChallenge.lean`), `docs/02`–`docs/07`, `docs/09`, `docs/12`,
`src/bankproof/` and `tests/`; ran the Python test suite (10/10 pass — see
§8); spot-checked external figures against primary sources (BCB SGS API,
FDIC failure lists, BCB Pix report coverage). Lean was **not** installed in
this environment (`lean: command not found`), so the Lean compilation claims
could not be re-verified here — see Finding C3.

## Verdict

BankProof is an honest proposal wrapped in dishonest packaging. Its own
threat model (`docs/07`) states the central limit correctly — it proves that
*reported* numbers satisfy *stated* rules, nothing more — but the title,
the tagline ("real-time proof of bank solvency"), the abstract, and the
paper's Section 5 repeatedly claim more than the artefacts deliver. The one
mechanism with real binding force against an adversarial reporter is the
Merkle sum tree over liabilities (Invariant 8), and even that binds only the
leaf list the bank chose to supply; the asset side is attestation, i.e.
trust, not proof; six of the seven ratio invariants are arithmetic
restatements of numbers the bank supplies itself; the "history cannot be
rewritten" property depends on an independent archiver that the design never
specifies; and the flagship formal claim — "we prove the core theorems" — is
false as of this review: all seven challenge theorems are still `sorry` in
Lean, and the paper's own text contradicts itself about whether the
formalisation uses Mathlib. The project is worth continuing, but only after
the claims are cut down to what is actually built: a daily, public,
machine-checkable *consistency* check on reported numbers, plus a sound
liability-commitment construction. That is a real contribution. "Proof of
solvency" is not, yet.

---

## Critical findings

### C1. The paper claims the core theorems are proved. They are not — all seven are `sorry`.

- **Evidence.** `paper/paper.md` Abstract: "we prove the core theorems about
  the Merkle sum tree on which the completeness invariants rest". §1: "it
  proves the core theorems about Merkle sum trees". §5.2 presents Theorems
  1–5 with "Proof sketch" paragraphs.
- `formal/BankProofChallenge.lean` contains 9 `sorry` terms: 2 helper lemmas
  (`foldPath_append`, `foldPath_snoc`) + 7 challenge theorems
  (`inclusion_soundness`, `inclusion_completeness`, `root_sum_eq_leaf_sum`,
  `no_double_counting`, `omission_changes_sum`, `root_hash_determines_sum`,
  `omission_changes_root`). The file's own header is honest about this; the
  paper is not. A proof sketch is not a proof, and an arXiv referee will
  notice in the first minute.
- **Consequence.** The abstract's central contribution claim is false as
  written. Until the sorries are removed, the correct sentence is: "we state
  the core theorems precisely and leave them as an open challenge" — which
  the README, to its credit, does say.
- **Fix.** Rewrite the abstract, §1, and §5.4 before any submission: no
  "we prove" anywhere; "we state and pose as a challenge". Do not submit to
  arXiv with the current wording.

### C2. The formal theorems need global injectivity, but the paper claims "collision resistance" — and global injectivity is unsatisfiable for a real hash.

- **Evidence.** `paper/paper.md` §5.1, Assumption 1: "The hash function H is
  collision-resistant… All theorems below are conditional on this
  assumption." §5.2 repeats "under the standard collision-resistance
  assumption".
- `formal/BankProofChallenge.lean`, `HashAssumptions`: `leaf_inj` and
  `node_inj` demand injectivity **over all of `Nat`** — every pair of
  distinct inputs must hash differently. A fixed-output hash (SHA-256:
  256 bits of output, infinite input domain) cannot be injective by the
  pigeonhole principle. The Lean hypotheses are therefore unsatisfiable for
  any real hash function; the theorems are vacuously conditional on an
  impossible hypothesis.
- The file's header comment is aware of this ("satisfies these only
  computationally"), but the paper is not: collision resistance (no
  *efficient* adversary finds a collision) is strictly weaker than global
  injectivity, and the formalisation needs the stronger one. What the
  theorems actually need is injectivity **restricted to the values that
  occur in the tree** — a finite set, where injectivity is achievable and
  is implied by "no collision was found on these inputs". As written, the
  formal statement and the paper's stated assumption do not match.
- **Fix.** Restate `HashAssumptions` with injectivity quantified over the
  tree's occurring values (or over a finite bound), and align the paper's
  Assumption 1 with it. Until then, "proved under collision resistance" is
  an inaccurate description of what the Lean file would prove even if the
  sorries were filled.

### C3. The paper contradicts itself on Mathlib — and the Lean claim could not be re-verified here.

- **Evidence.** `paper/paper.md` §5.4: "written to be formalised in Lean 4,
  building on Mathlib, with no `sorry` and no axioms beyond the standard
  ones". `formal/BankProofChallenge.lean` header: "no Mathlib, no imports
  beyond Lean core — this file has no `import` lines". Both cannot describe
  the same file. The Lean file is self-contained core Lean; the paper
  describes a Mathlib formalisation that does not exist.
- Lean is not installed in this environment, so the header's claim ("exit
  code 0, exactly 9 warnings", run 2026-12-06) could not be re-checked.
  `docs/09` (lines ~2218–2270) records that the file at one point gave
  "exit 1, typeclass instance problem" under Lean 4.15.0 in some
  configuration — which suggests the compile claim is version- and
  environment-sensitive and should be pinned with a reproducible check
  (CI), not a dated note in a comment.
- **Fix.** Correct §5.4 to "self-contained Lean 4 core, no Mathlib"; add CI
  that runs `lean formal/BankProofChallenge.lean` and fails on any `sorry`
  warning count change; do not claim compilation results that are not
  reproducible from the repo.

### C4. "Real-time" is false, and the project's own research proves it.

- **Evidence.** README title/tagline: "Formally verifiable, **real-time**
  proof of bank solvency." `paper/paper.md` §3.2: snapshots "published at
  least daily". §7.3: the BCB publishes monetary aggregates with "a lag of
  about four weeks". `docs/research/2026-12-09-round-65.md`: the deposit
  insurer's own publications have been stalled since August 2026 — a
  three-and-a-half-month lag, confirmed live four times in a row, *during
  the largest governance crisis in the fund's history*.
- A daily snapshot is not real-time, and the institutions whose numbers the
  system would verify demonstrably do not publish in real time — the
  project's own rounds document this. "Real-time" also has no defined
  meaning in the spec: no latency bound, no freshness rule for inputs, no
  staleness threshold that turns a snapshot from PASS to STALE.
- **Fix.** Drop "real-time" from the title and tagline. The honest claim is
  "daily, public, machine-checkable". Add a freshness rule: a snapshot
  older than X, or inputs older than Y, is STALE, not PASS.

### C5. History rewriting is "caught" only if someone else keeps the history — and nobody is specified to do so.

- **Evidence.** `docs/07` and `paper/paper.md` §9 claim "silently rewriting
  history" is caught by "hash-chained snapshots; a rewrite breaks the
  chain". `paper/paper.md` §3.2: "No blockchain is required. A hash-chained,
  signed log is enough; anchoring the chain's head in a public ledger is an
  optional extra."
- A hash chain detects rewriting only for a verifier who already holds an
  old link in the chain. If the bank publishes the snapshots and runs the
  dashboard, it can rewrite the whole chain and republish it; a new
  verifier sees a perfectly consistent, perfectly false history. There is
  no specified independent archiver, mirror, monitor, or transparency log,
  and no rule that a snapshot is valid only if it was observed by a third
  party. This is the same "the server is its own witness" problem the
  project's sibling work identifies for email — here it is unacknowledged
  and the mitigation (public anchoring) is explicitly optional.
- **Fix.** Make external anchoring (or an independent public mirror with a
  signed receipt) mandatory for the history-integrity claim, or downgrade
  the claim to "rewriting is detectable *by anyone who archived an earlier
  snapshot*". Name the archiver role in `docs/06`.

---

## Major findings

### M1. Six of the seven ratio invariants are tautologies against a lying bank.

- `src/bankproof/ratios.py:check_snapshot` checks Invariants 1–7 by
  dividing bank-supplied numerators by bank-supplied denominators. CET1,
  Tier 1, total capital, RWA, exposure, HQLA, outflows, ASF, RSF are all
  inputs. A bank that inflates HQLA or deflates outflows passes the LCR
  check; a bank that understates RWA passes the CET1 check. The verifier
  recomputes arithmetic, nothing more.
- Even Invariant 1 (`A = L + E`) is vacuous against fraud: a bank that
  understates `L` can keep the identity by overstating `E` (or `A`). It
  catches arithmetic slips, not lies.
- The only invariant with binding force against an adversarial reporter is
  Invariant 8 (tree sum = `L`), and only against a reporter that lists the
  accounts it chooses to list. The paper is honest about this in §9; the
  README's "proof of solvency" framing is not.
- **Fix.** Say so in one sentence in the README: "Of the ten invariants,
  only Invariant 8 binds an adversarial reporter; the rest check
  consistency of the reporter's own numbers."

### M2. The asset side is attestation, not proof — so "solvency" is half-proved by construction.

- Solvency is `Assets ≥ Liabilities`. The liability side has a
  cryptographic commitment; the asset side has signed statements from
  custodians and auditors (`paper/paper.md` §6). A signature is a claim by
  a trusted party, not a proof. The Master case in the project's own round
  65 makes the point brutally: a bank with "on paper" over R$ 90bn in
  assets and R$ 4m in cash at closure. An asset attestation regime would
  have attested the paper assets too — until it didn't.
- Invariant 10 requires valuation basis to be *stated*, not *correct*.
  An asset carried at amortised cost with a stated basis passes; the SVB
  case (US$ 15.16bn unrealised losses on held-to-maturity securities
  against ~US$ 16.0bn equity, disclosed in a footnote) would pass
  Invariant 10 as long as the basis was stated. The paper's answer — "fair
  value alongside amortised cost, every day" — is a disclosure rule, not a
  check the code performs: nothing in `ratios.py` or the Lean snapshot
  compares amortised cost with fair value.
- **Fix.** Either implement the dual-basis check (ratios computed on both
  amortised cost and fair value, both published) or stop presenting §6 as
  closing the SVB gap.

### M3. The buffers are missing from the machine-checked minima.

- `docs/02` and `paper/paper.md` §4 state that the 2.5% capital
  conservation buffer (plus countercyclical and surcharges) is *added* to
  the 4.5%/6%/8% minima, so "the effective CET1 requirement for a typical
  large bank is therefore often 7% or more, not 4.5%".
- `src/bankproof/ratios.py` defaults `cet1_min = 0.045` with the comment
  "(+ buffers in production)"; `formal/BankProofChallenge.lean`
  `isValidSnapshot` checks `1000 * cet1 ≥ 45 * rwa` — 4.5%, no buffer.
  A bank at CET1 5% passes the reference implementation and the Lean
  check while failing real Basel. The shipped artefact therefore certifies
  compliance against a weaker standard than the one the docs describe.
- **Fix.** Make the buffer an explicit, required input of the snapshot
  (per-bank applicable buffer, published), and check the effective minimum
  in code and in Lean. A snapshot that does not state its buffers is
  INCOMPLETE, not PASS.

### M4. The Basel output floor (72.5%) is cited as the cure for wrong risk weights but is never implemented.

- `paper/paper.md` §9: wrong risk weights are "closed by publishing weights
  per class, the Basel output floor (72.5%), supervisory challenge, and
  market comparison". `docs/03` documents the floor (§03, CMS1/CMS2).
- Nothing in the invariants, the Lean snapshot, `ratios.py`, or the proof
  object checks `RWA ≥ 72.5% × standardised RWA`. The snapshot does not
  even carry standardised RWA as a field. The "cure" is prose.
- **Fix.** Add standardised RWA to the snapshot and an invariant
  (Invariant 2b): `RWA ≥ 72.5% × RWA_standardised`, checked mechanically.

### M5. Invariants 9 and 10 are not mechanically checked at all — contradicting docs/02 §2.5.

- `docs/02` §2.5: a snapshot is a proof object iff "Invariants 1–10 all
  check out mechanically from those numbers". `check_snapshot` checks
  Invariants 1–7 only. Invariant 9 (no double counting, encumbrance
  flagging) has no check anywhere in the code; Invariant 10 (valuation
  basis, haircut, valuation date) has no check anywhere. Invariant 8 is
  checked only by the demo's manual comparison (`tree.total ==
  liabilities_total`), not by `check_snapshot`.
- **Fix.** Either implement checks for 8–10 (8: tree total vs `L`; 9: a
  ledger-mapping/encumbrance input check; 10: staleness/attestation
  presence check) or change §2.5 to "Invariants 1–7 mechanical; 8 by the
  tree; 9–10 by attestation".

### M6. Depositor self-checks cannot deliver completeness — and a missing account is undiscoverable by its owner in the strong sense.

- The completeness argument (`docs/04`, `paper/paper.md` §5.3) rests on
  depositors checking their own inclusion. Problems:
  1. **Coverage.** Only depositors who check, check. A bank can omit the
     accounts of non-checkers with certainty of non-detection by this
     mechanism. No sampling protocol, incentive, or coverage target is
     specified; "the more depositors check, the stronger the guarantee"
     is not a guarantee.
  2. **No proof of omission.** A depositor whose check fails cannot
     distinguish "my account was omitted" from "I computed my leaf id
     wrong" (the salt is known only to depositor and bank; if the bank
     changes the salt or the id derivation, the depositor's leaf will not
     match and they cannot tell why). There is no specified dispute
     channel, no way to present the failed check to a supervisor, and no
     consequence defined for a failed check.
  3. **The check is private.** Inclusion proofs travel over a private
     channel (the bank's app). A bank that wants to hide an omission can
     simply not deliver the proof, or deliver a proof against a different
     root than the published one — and the depositor has no published
     reference to compare against unless they fetch the root independently.
- **Fix.** Specify: a public, bank-independent inclusion-check endpoint;
  a dispute procedure with a defined consequence; and a coverage metric
  (e.g. fraction of accounts whose inclusion was checked in the period,
  published per snapshot). Without these, "depositor self-checks close the
  gap" is aspirational.

### M7. Inclusion proofs leak other depositors' balances — docs/04's privacy claim is wrong.

- `docs/04` §"Privacy": "Balances of others are never revealed; only sums
  on the path are shown, and those are sums of subtrees, not individuals."
- False at the bottom of the tree. An inclusion proof's first sibling is
  a single leaf: its "sum" *is* that account's balance, in plaintext
  (`src/bankproof/merkle.py: inclusion_proof` returns `(sibling_hash,
  sibling_sum)` per level; `verify_inclusion` adds `sib_sum` to the
  running total). Any depositor verifying inclusion learns the exact
  balance of at least one other account (the leaf sibling), plus subtree
  sums higher up from which further balances can be narrowed down. The
  sibling's identity is pseudonymous, but its balance is not hidden.
- This is a known property of Merkle sum trees (Buterin's design notes it);
  the project's own doc misstates it. For a small bank, or a subtree with
  few members, re-identification is easy — which `docs/07` acknowledges
  for aggregates but not for proofs.
- **Fix.** Correct docs/04: inclusion proofs reveal sibling subtree sums,
  including single-account balances at the leaf level. Mitigations to
  consider and document: zero-knowledge range proofs (docs/13), larger
  minimum subtree sizes, or per-proof blinding. Do not claim "balances of
  others are never revealed".

### M8. The Python verifier is circular: it checks inclusion against the bank's own tree object.

- `src/bankproof/merkle.py: verify_inclusion` begins by checking
  `account_id in self.leaves` — it consults the bank-supplied leaf list.
  An independent verifier holding only the published root, total, leaf,
  and proof cannot run this function; it needs a standalone verifier that
  takes `(root, total, leaf, proof)` and nothing else. As written, the
  demo's "verification" is the bank's code checking the bank's data.
- **Fix.** Add a standalone `verify_inclusion(root_hex, total, account_id,
  balance, proof)` that takes no tree object, and make the demo use it.

### M9. The paper's worked example no longer matches the code (stale root, stale test count).

- `paper/paper.md` Appendix A gives Merkle root
  `d28d711a…` and §3.4 says "6 tests passing". The current prototype
  produces root `bd4d9170…` (README demo output, `docs/04` fix note) and
  the suite has 10 tests (verified this review: 10 passed). The paper's
  §5.3 "Remark (prototype gap)" still says the prototype "does not yet
  hash the sums into the internal nodes" — that was fixed in the round-39
  code round (09/12/2026), and `docs/04` was updated but the paper was
  not.
- A paper whose worked example cannot be reproduced from its own code is
  a paper that has not been checked end-to-end. For an arXiv submission
  this is the kind of inconsistency a moderator or reader finds first.
- **Fix.** Regenerate Appendix A from the current demo output; update
  §3.4 and §5.3; add a rule that the paper's numbers are regenerated from
  code before any submission (a script, not a manual copy).

### M10. "Proof of solvency" for a bank that refuses to publish is undefined — there is no adoption or enforcement theory.

- Nothing compels a bank to publish anything. The design assumes a
  cooperative bank, a cooperative supervisor, or public pressure that does
  not currently exist. The roadmap's v0.3 "pilot with a cooperative
  institution" is the entire adoption theory, and no pilot exists. The
  paper's §3.2 principle "Incremental… No step depends on the whole world
  agreeing first" is true but beside the point: every step depends on at
  least one bank volunteering to publish daily proof of its own solvency,
  which is the party with the least incentive to do so when the numbers
  are bad — exactly when the proof matters.
- The honest framing is a standard awaiting a mandate (Pillar 3, or a
  supervisor's requirement). The paper gestures at this (§8, Pillar 3) but
  the README's "anyone can verify" framing implies a working system
  rather than a proposal for one.
- **Fix.** Add an explicit adoption section: who mandates, who pays, what
  happens on refusal (is refusal itself a signal supervisors act on?),
  and what the system is while adoption is zero (a specification and a
  demo, not a proof service).

---

## Minor findings

### m1. Paper §5.2, Theorem 4 proof sketch is incomplete as stated.
The sketch argues that if the multiset of balances differs, "either the
sums differ… or the sums coincide while the list differs" and then "the
difference propagates to the root hash". The equal-sum/different-list case
needs the two trees to be compared node by node, but trees built from
different lists can have different shapes and depths; the sketch does not
establish the induction. Also the theorem as stated covers only multisets
of *balances* differing — omitting a zero-balance account changes the leaf
set (and the root hash) without changing any sum, so the theorem's
statement does not cover that omission; the root-hash conclusion still
holds, but not by the argument given. Not false, but not a proof — and the
abstract says "we prove".

### m2. Lean `Snapshot` (Rat) vs challenge `Snapshot` (Nat) are two different models with no stated correspondence.
`formal/BankProof.lean` uses `Rat` and defines 4 of 10 invariants;
`formal/BankProofChallenge.lean` uses `Nat` (cross-multiplied) and defines
7 ratio checks. Nothing states which model is authoritative, and the
challenge file's snapshot omits Invariants 8–10 entirely. A reader cannot
tell whether "the formal model" is the Rat sketch or the Nat snapshot.

### m3. The Python prototype and the Lean model are not the same construction.
The Lean `treeHash` takes child sums as hash inputs; the Python
`_node_hash` also does (post-fix). But the Lean tree has no "odd node
carried up unchanged" rule while the Python `_next_level` promotes odd
nodes, and the Lean inclusion proof (`Step` list) has no `None`/promoted
entry while the Python proof does. No document establishes that the two
implementations compute the same root for the same leaf set. The roadmap
promises a second implementation for cross-checking; the first and the
formal model do not yet cross-check each other.

### m4. `docs/09` is ~3,000 lines and mixes foundations with pasted research-round logs.
It contains, among other things, extended commentary on the Lean challenge
(including the Mathlib discussion and version notes) that duplicates and
sometimes contradicts the paper and the Lean file header (e.g. on whether
the file compiles under which Lean version). A reader cannot tell what is
normative. Split it: foundations stay, round logs stay in
`docs/research/`.

### m5. README "Origin" names the proposer by first name.
The project's own privacy practice elsewhere is to use only the public
account name. The Origin section should do the same, or the naming should
be a deliberate, recorded decision — not an accident in one paragraph.

### m6. Reference [20] (arXiv:2605.13171, "Formal Conjectures") and the
"Formal Papers" claims were not independently verified in this review.
They are plausible and dated consistently with the project's December
2026 timeline, but a submission checklist should verify each arXiv ID
resolves before submission, as `paper/SUBMISSION.md` already advises for
the endorsement rules.

### m7. The demo's synthetic accounts (`acct-00000` …) are sequential, unsalted identifiers.
Fine for a demo, but the README/demo presents inclusion proofs for them as
if they demonstrated the privacy design. They demonstrate the tree, not
the pseudonymisation. The demo should generate salted pseudonymous ids
(the way `docs/04` specifies) so the example exercises the design it
claims.

---

## False or overstated claims (consolidated)

| # | Claim (as written) | Where | Status |
|---|---|---|---|
| 1 | "we prove the core theorems about the Merkle sum tree" | `paper/paper.md` Abstract, §1 | **False** — all 7 theorems are `sorry` in Lean; only proof sketches in the paper |
| 2 | Theorems hold "under the standard collision-resistance assumption" | `paper/paper.md` §5.1–§5.2 | **Inaccurate** — the Lean formalisation needs global injectivity, strictly stronger and unsatisfiable for a real hash (C2) |
| 3 | Formalisation is "building on Mathlib, with no `sorry`" | `paper/paper.md` §5.4 | **False** — the file has no Mathlib import and 9 sorries |
| 4 | "Real-time proof of bank solvency" | README title/tagline | **False** — daily snapshots at best; the monitored institutions publish with multi-month lags (C4) |
| 5 | "Silently rewriting history" is caught by hash-chained snapshots | `docs/07`, `paper/paper.md` §9 | **Unsupported** — only for a verifier who archived an earlier snapshot; no archiver specified (C5) |
| 6 | "Balances of others are never revealed" (inclusion proofs) | `docs/04` Privacy | **False** — leaf-level sibling sums are single accounts' balances (M7) |
| 7 | "Invariants 1–10 all check out mechanically" | `docs/02` §2.5 | **False** — code checks 1–7 only; 9–10 unchecked anywhere (M5) |
| 8 | Buffers are "added" to the minima | `docs/02`, `paper/paper.md` §4 | **False in the artefacts** — code and Lean check 4.5% flat (M3) |
| 9 | Output floor (72.5%) "closes" wrong-risk-weight risk | `paper/paper.md` §9 | **Not implemented** — no such check exists (M4) |
| 10 | Paper worked example: root `d28d711a…`, "6 tests passing" | `paper/paper.md` §3.4, App. A | **Stale** — current root is `bd4d9170…`, 10 tests (M9) |
| 11 | Prototype "does not yet hash the sums into the internal nodes" | `paper/paper.md` §5.3 | **Stale** — fixed in the round-39 code round, 09/12/2026 (M9) |

## Attacks that succeed (against a bank that wants to look solvent)

1. **Lie at the input, pass everything.** Supply understated RWA, inflated
   HQLA, deflated outflows, and a liability list that omits the accounts
   of depositors who never check. All invariants pass; the tree binds only
   the supplied list. (M1, M6)
2. **Omit non-checkers' accounts.** Completeness depends on depositor
   self-checks with no coverage requirement; omission of unchecked
   accounts is undetectable by design. (M6)
3. **Rewrite history and republish.** With no mandatory external anchor
   and no independent archiver, a rewritten hash chain is indistinguishable
   from the original to a new verifier. (C5)
4. **Pass Basel at 5% CET1.** The shipped minima omit the conservation
   buffer; a bank below the real effective requirement passes the
   reference implementation and the Lean check. (M3)
5. **Overvalue assets with a stated basis.** Invariant 10 requires the
   basis to be stated, not correct; amortised-cost valuation passes while
   fair value collapses (the SVB shape). (M2)
6. **Learn a neighbour's balance from your own inclusion proof.** The
   leaf-level sibling sum is a single account's balance in plaintext.
   (M7)

## Attacks that fail (and why)

1. **Tamper with a balance inside the supplied leaf set.** The Merkle sum
   root binds leaf hashes and sums (post-fix prototype, verified: 10/10
   tests pass, including tampered-balance and tampered-sibling-sum cases).
   Changing a listed balance changes the root or the total.
2. **Insert a fake negative balance to cancel a real liability.** Rejected
   at the type level in Lean (`Nat` balances) and at runtime in Python
   (`ValueError`); Theorem 5's content is sound.
3. **Publish a total different from the tree sum.** `tree.total` is
   computed from the leaves and bound into the root hash; the demo's
   comparison catches a mismatch. (Caveat: this binds the *published*
   total to the *supplied* leaves, not to reality.)
4. **Omit a listed account and keep the same root.** Omitting a
   positive-balance leaf changes the sum and, under the hash assumptions,
   the root (Lean Theorems 5–7, stated but unproved; the mechanism is
   sound in the Python implementation as tested).
5. **Forge a depositor's inclusion proof for an account that is not in
   the tree.** Requires a hash collision (or a second preimage) under the
   stated assumptions; no cheaper path was found in the construction as
   specified (Maxwell+ with sums bound into node hashes).

## What must change before the thesis is credible

1. **Fix the paper's false claims first (C1–C3, claims 1–3, 10–11).** No
   arXiv submission with "we prove" while 7 theorems are `sorry`, no
   Mathlib claim about a file with no Mathlib import, no stale worked
   example. These are the cheapest fixes and the most damaging if found
   by a reader.
2. **Make the history-integrity claim true or drop it (C5).** Mandatory
   external anchoring or a specified independent archiver; otherwise the
   "cannot silently rewrite history" row comes out of the threat model.
3. **Close the buffers and output-floor gaps in code and Lean (M3, M4).**
   The shipped checker must enforce the standard the docs describe, or
   the docs must describe the weaker standard the checker enforces.
4. **Specify the completeness mechanism (M6) and fix the privacy claim
   (M7).** Coverage metric, dispute procedure, public check endpoint; and
   correct the "balances of others are never revealed" sentence.
5. **Implement Invariants 8–10 checks or stop claiming they are
   mechanical (M5), and add the dual-basis (amortised vs fair value)
   check for the SVB case (M2).**
6. **Prove — or stop claiming — the theorems.** The Lean challenge is a
   good challenge; but while it is open, the paper is a *proposal with an
   open problem*, and should present itself as such. Filling even
   Theorems 3 and 5 (the easy ones) would change the story materially.
7. **Rename the promise.** "Real-time proof of solvency" → "daily,
   public, machine-checkable consistency of reported numbers, with a
   cryptographic commitment for liabilities". Less exciting. True.

## What survives the attack (credit where due)

- The liability commitment construction (Maxwell+, sums bound into node
  hashes) is sound as specified, and the round-39 fix to the prototype was
  real: the earlier defect (unbound total, dead `_node_hash`) was found,
  recorded honestly in `docs/04`, and fixed with tests. That is how this
  kind of project should work.
- The threat model (`docs/07`) and the paper's §9 state the central limit
  plainly and repeatedly. The project's own documents are its best defence
  against its own marketing.
- The research rounds are careful and self-correcting: round 65 caught and
  corrected a wrong figure from round 44 by going back to the primary
  source, and the FDIC figures (7 failures in 2026; ~US$ 242.3m estimated
  cost for the six costed failures) and the BCB M1 figure for October 2026
  (R$ 650.7bn, re-checked against the BCB SGS API in this review) and the
  Pix 2025 figures (79.8bn transactions, R$ 35.36tn) all check out against
  independent sources. The data work is the strongest part of the project.
- The Python test suite is honest: 10 tests, all passing, including
  tamper cases — verified by running it in this review.

## Verification performed in this review

- Python test suite: `python3 -m pytest tests/ -q` → **10 passed**.
- Lean: **not verified** — Lean is not installed in this environment.
  The Lean claims in this review rest on reading the files, not on
  compiling them.
- External figures re-checked: FDIC 2026 failures = 7 (latest United
  Fidelity Bank, 27 Nov 2026; six costed failures totalling ~US$ 242.3m;
  United Fidelity cost still null in the FDIC record — round 65's caveat
  is correct); BCB SGS series 27791 (M1) for 01/10/2026 = 650,687,929
  (R$ thousands → R$ 650.7bn, matching the paper's Table 1); Pix 2025 =
  79.8bn transactions, R$ 35.36tn, 148m users, 926 institutions (BCB
  report coverage, consistent).
- No files were modified except this review. Nothing was pushed to GitHub.
  No personal data was added.

---

## Resumo em português

O BankProof é uma proposta honesta embrulhada em promessas exageradas. O
modelo de ameaças do próprio projeto diz o limite certo — ele prova que
números *reportados* satisfazem regras *declaradas*, nada mais — mas o
título ("prova de solvência em tempo real"), o resumo e a Seção 5 do artigo
afirmam mais do que o que foi construído. Os problemas mais graves: o
artigo diz "provamos os teoremas centrais", mas os sete teoremas continuam
com `sorry` no Lean; a formalização exige injetividade global do hash, algo
impossível para um hash real, enquanto o artigo fala só em "resistência a
colisão"; o texto se contradiz sobre usar Mathlib; "tempo real" é falso
(snapshots diários, e as próprias rondas do projeto mostram o fundo
garantidor sem publicar nada há três meses e meio); e reescrever o histórico
só é detectável por quem guardou uma cópia antiga — não há arquivador
independente especificado. Dos dez invariantes, só o da árvore de Merkle
sobre passivos tem força real contra um banco que mente, e mesmo assim só
sobre a lista que o banco escolheu entregar; o lado dos ativos é atestado
(confiança, não prova); os testes de rácio usam números fornecidos pelo
próprio banco; o verificador de Python é circular (consulta a lista do
banco); e a prova de inclusão vaza o saldo de outro correntista. O que
sobrevive ao ataque: a construção da árvore de Merkle (com somas no hash)
é correta, o modelo de ameaças é honesto, as rondas de pesquisa são
cuidadosas e se autocorrigem, e os números de FGC/FDIC/BCB conferem com as
fontes primárias. Antes de qualquer submissão ao arXiv: corrigir as
afirmações falsas do artigo, tornar a ancoragem externa obrigatória (ou
retirar a promessa sobre o histórico), implementar o buffer de capital e o
piso de 72,5% no código, e apresentar o projeto pelo que ele é — uma
checagem diária, pública e mecânica da consistência dos números reportados,
com compromisso criptográfico para os passivos. Menos empolgante. Verdadeiro.
