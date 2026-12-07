# Formal Papers — blockers and readiness (BankProof)

Status: **BLOCKED — this package cannot be submitted yet.** Nothing
has been submitted. This note exists so nobody mistakes a prepared
draft for a submittable one.

## The blocker (one item, decisive)

**The BankProof paper does not exist on arXiv yet.**

Formal Papers formalises *published papers*. There is no paper to
formalise: no arXiv ID, no version, no submission date, no arXiv
classification, no licence on the source work. Every one of those
fields is marked **TBD** in `formalization.yaml` in this folder, and
no value has been invented for any of them.

The paper manuscript is being written separately in
`~/workspace/bank-proof/paper/` (by another agent). Until it is
posted on arXiv, the sequence is frozen at step 0 of the
CONTRIBUTING.md workflow — even the preflight check
(`doctor.py check --arxiv <id>`) cannot run, because it needs an
arXiv ID.

### Licence decision that must be made at posting time

The preprint must be posted under a **permissive licence** for the
smooth path — **CC BY 4.0** is the recommended choice. The
alternatives and their consequences (from CONTRIBUTING.md):

| Licence on the preprint | Consequence |
|---|---|
| CC BY 4.0 (recommended) | Clean path: third-party permissive licence, attribution in README + `.lean` headers. |
| arXiv-1.0 (arXiv default non-exclusive licence) | Submittable only because the contributor is the paper's author/copyright holder under the Google CLA. Weaker, and must be confirmed explicitly. |
| CC BY-NC / CC BY-ND / CC BY-SA / GPL / all rights reserved | **Excluded.** The work cannot be formalised in Formal Papers at all. |

This choice is made when the paper is posted and cannot be fixed
afterwards without posting a new version. Whoever posts the paper
should choose CC BY 4.0 deliberately.

## Everything else that is already ready

- **The mathematics to formalise** is specified: balance-sheet
  identity, Basel ratio invariants (CET1/Tier 1/Total, leverage,
  LCR, NSFR), decidability of the validity check
  (`formal/BankProof.lean`, `docs/02-formal-model.md`), and the
  Merkle sum-tree theorems (root total = sum of leaves, no double
  counting, inclusion-verifier soundness/completeness —
  `submissions/formal-conjectures/BankProofMerkle.lean`,
  `docs/04-proof-of-liabilities.md`).
- **The scaffold commands** are written out in `README.md` in this
  folder (doctor.py preflight, fork + sparse clone of
  `formal-papers-2026`, scaffold, `lake exe cache get`, gates,
  `check-pr`, PR creation).
- **`formalization.yaml`** is drafted on the v0.4 schema, modelled on
  the real per-work example
  `formal-papers-2024/arxiv/2407.14091/formalization.yaml`. Only the
  paper-dependent fields are TBD.
- **The honest-limit statement** is already written in prose
  (docs/02, 04, 07): the tree proves completeness relative to the
  supplied leaf set; an omitted account is caught by depositor
  self-checks, reconciliation and attestation, not by the tree.
  The formalisation must preserve that boundary — it must not
  formalise a stronger claim than the paper makes.

## What is NOT ready (after the paper exists)

1. **The formalisation itself.** The current Lean code is a sketch
   (`formal/BankProof.lean` states definitions and invariants; it
   proves nothing). Formal Papers requires **0 `sorry`**: every
   theorem must be proved and kernel-checked, with non-vacuity
   witnesses and totalisation guards, inside
   `namespace Papers.<mod_id>`, with no umbrella file. That is a
   substantial work item — it is the actual formalisation task, and
   it cannot start in earnest until the paper's statements are frozen.
2. **A machine with a Lean toolchain** (`elan`/`lake`) and a checkout
   of `formal-papers` + `formal-papers-2026`, to run `lake build`,
   the linters, `lake exe axioms`, and `doctor.py check-pr`. No Lean
   toolchain is installed on the machine where this package was drafted.
3. **Google CLA** signed by the contributor (human-only step;
   once per contributor, at https://cla.developers.google.com/).
4. **`gh` authentication** (`gh auth login`, human-only) for the
   fork/PR steps.
5. **The per-work README.md** (`arXiv:<id>vN`, Source & Attribution,
   section map, Formalization Notes) — drafted only once the paper
   exists, since it must cite the real version and record real
   translation divergences.
6. **A PaperLib search first**: before defining anything new, search
   PaperLib for existing declarations (`scripts/search_paper_lib.py`),
   and reuse them. Any genuinely missing background theory that a
   paper result needs may be stated as a `megatheorem` (visible axiom,
   tracked per paper) — last resort, not a shortcut.

## Alternative route (if Formal Papers stalls)

If the paper route proves too slow, the Merkle definitions/theorems
can still be contributed to **PaperLib itself** (PR against
`formal-papers`, not a period repo): a reusable Merkle-sum-tree
module under `PaperLib/<Area>/...` with companion
`annotations/PaperLib/` literature-links JSONL. That route does not
need the arXiv paper, but it does need the same 0-`sorry` proofs and
the same CLA, and PaperLib is explicitly "broader and less curated"
with material removed as upstream libraries absorb it — so a
PaperLib contribution should be genuinely reusable, not
BankProof-specific. Do not start it as a workaround for the paper
blocker; start it only if the definitions earn a place in the
shared library on their own merits.

## Sequence (when unblocked)

1. Paper posted on arXiv under CC BY 4.0 → record the real ID,
   version, date, classification in `formalization.yaml`.
2. Run `doctor.py check` → fork + sparse-clone `formal-papers-2026`
   → scaffold → `lake exe cache get`.
3. Formalise (0 `sorry`), write the per-work README, run all gates.
4. `doctor.py check-pr` → commit → push to fork → open PR with the
   template body.
