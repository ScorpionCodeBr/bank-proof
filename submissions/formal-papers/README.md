# Formal Papers — submission package draft (BankProof paper)

Target: **https://github.com/google-deepmind/formal-papers** (index
repo, holds PaperLib) and the period repo
**https://github.com/google-deepmind/formal-papers-2026** (holds the
formalised papers for 2026).

Status: **DRAFT — nothing has been submitted.** No fork, no PR, no
CLA signed for this contribution yet. This package is preparation
only, and it **cannot** be submitted until the blocker in
`NOTES.md` is cleared (the BankProof paper must first exist on arXiv
under a permissive licence).

## What this package is

A Formal Papers contribution formalises a *published paper*: one
paper = one standalone Lake package in its own subdirectory of the
period repository for the paper's publication year, pinning a
revision of PaperLib. This folder drafts everything that can be
drafted before the paper exists:

| File | What it is |
|---|---|
| `README.md` | This file: target repo/path and the scaffold commands. |
| `formalization.yaml` | Per-work metadata file (v0.4 schema), filled in as far as possible now; arXiv ID, version, dates and classification are **TBD**. |
| `NOTES.md` | The honest blocker list, what is already ready, and what the formalisation itself must contain. |

## Target path (once the arXiv ID exists)

```
formal-papers-2026/
  arxiv/<arXiv-ID>/                  # e.g. arxiv/2612.xxxxx  — ID TBD
    lakefile.toml
    formalization.yaml               # ← this draft, completed
    README.md                        # arXiv:<id>vN, Source & Attribution,
                                     # section map, Formalization Notes
    Papers/
      arxiv_<id_underscored>/
        MainTheorem.lean             # the formalised theorems
        ...                          # further modules as needed
```

Rules from `google-deepmind/formal-papers/CONTRIBUTING.md` (read
2026-12-06; the guide is the authority, not this file):

- Formalise/update a paper → fork and PR against
  **`formal-papers-<period>`**, **never** against `formal-papers`
  itself. `formal-papers` takes only PaperLib extensions and proofs
  of open `megatheorem`s.
- Every work directory contains its own `lakefile.toml`,
  `formalization.yaml`, and Lean files under `Papers/<mod_id>/`.
- `module` header; 100% inside `namespace Papers.<mod_id>`; no
  `Papers/<mod_id>.lean` umbrella file.
- **`0` `sorry`** — unlike Formal Conjectures, where `sorry` in a
  statement is the contribution, Formal Papers requires every proof
  to be checked by the Lean 4 kernel with no placeholder. Also
  `warn.sorry = true` and `warningAsError = true` in the lakefile.
- Standard Lean axioms + documented PaperLib `megatheorem`s only;
  axiom footprint recorded automatically in `formalization.yaml`
  (do not hand-author `status.axioms`).
- Non-vacuity witnesses and totalisation guards for every definition.
- Never commit raw manuscript source files: stage arXiv/LaTeX/PDF
  sources locally in gitignored `.source/` only, verify `.source/`
  is absent from `git status` and the PR diff, and link the canonical
  URL in `formalization.yaml`.
- Attribution header (Apache-2.0) on new `.lean` files; retain
  existing copyright/licence notices.

## Scaffold commands (from CONTRIBUTING.md — run only once the arXiv ID exists)

```bash
# 0. Human-only prerequisites: gh auth login; sign the Google CLA
#    at https://cla.developers.google.com/ (once per contributor).

# 1. Preflight: duplicate / open-PR / licence check. Stop on FAIL.
curl -fsSL https://raw.githubusercontent.com/google-deepmind/formal-papers/main/scripts/doctor.py \
    -o /tmp/formal_papers_doctor.py
python3 /tmp/formal_papers_doctor.py check --arxiv <ARXIV-ID>

# 2. Fork and blobless sparse-clone the period repo (2026).
gh repo fork google-deepmind/formal-papers-2026 --clone=false
git clone --filter=blob:none --no-checkout \
  "https://github.com/<GH_USER>/formal-papers-2026.git" ./formal-papers-2026
cd ./formal-papers-2026
git remote add upstream "https://github.com/google-deepmind/formal-papers-2026.git"
git fetch upstream main
git sparse-checkout init --cone
git sparse-checkout set "arxiv/<ARXIV-ID>"
git checkout -b "formalize/arxiv-<ARXIV-ID>" upstream/main

# 3. Scaffold the work package and fetch prebuilt caches
#    (never compile Mathlib, TauCeti or PaperLib from scratch).
python3 /tmp/formal_papers_doctor.py scaffold --arxiv <ARXIV-ID> --repo-dir "$(pwd)"
cd "arxiv/<ARXIV-ID>" && lake exe cache get

# 4. Stage the paper source locally (gitignored .source/ only).
python3 .lake/packages/PaperLib/scripts/prepare_source.py --arxiv <ARXIV-ID> --out-dir .source
#    Confirm: git status --ignored shows .source/ as ignored.

# 5. Read the workspace rules, then formalise:
#    $FP_DIR/AGENTS.md and $FP_DIR/.agents/skills/formalize/SKILL.md
#    Map every definition/theorem/figure up to \end{document};
#    search PaperLib before defining anything new;
#    implement under Papers/$MOD_ID/*.lean.

# 6. Pre-PR verification gates (inside arxiv/<ARXIV-ID>/):
python3 "$FP_DIR/scripts/fix_lean_lint.py" --check "Papers/$MOD_ID"
lake build --no-ansi -q
lake exe runLinter --no-build "Papers.$MOD_ID"
lake exe module-system "Papers.$MOD_ID"
lake exe axioms --root Papers
python3 "$FP_DIR/scripts/check_source_options.py" "Papers/$MOD_ID"
python3 "$FP_DIR/scripts/formalization_yaml.py" validate formalization.yaml
python3 "$FP_DIR/scripts/doctor.py" check-pr --repo-dir "$REPO_DIR" --arxiv <ARXIV-ID>

# 7. Commit, push to the fork, open the PR.
git add "arxiv/<ARXIV-ID>"
git commit -m "Formalize arXiv:<ARXIV-ID>"
git push --force-with-lease -u origin "formalize/arxiv-<ARXIV-ID>"
gh pr create --repo google-deepmind/formal-papers-2026 --base main \
  --head "<GH_USER>:formalize/arxiv-<ARXIV-ID>" \
  --title "Formalize arXiv:<ARXIV-ID>: BankProof — Formally verifiable, real-time proof of bank solvency" \
  --body-file "arxiv/<ARXIV-ID>/.lake/pr_body.md"
#    (Fill pr_body.md from the repo's .github/pull_request_template.md;
#     gh pr create --body-file does not auto-apply GitHub templates.)
```

## Licence requirement on the source paper (decides everything)

Formal Papers publishes formalisations **only** of permissively
licensed works: CC BY 4.0/3.0/2.5/2.0/1.0, CC0 1.0, CC-PDM-1.0,
CC-PDDC, Apache-2.0, MIT, BSD-2/3-Clause, or public domain — or your
own arXiv-1.0 paper contributed as author/copyright holder under the
Google CLA. Excluded: third-party arXiv-1.0, CC BY-NC*, CC BY-ND*,
CC BY-SA*, copyleft (GPL/LGPL/AGPL/MPL), all-rights-reserved
manuscripts, and empirical/survey texts with no mathematical theorems.

Consequence for BankProof: **the arXiv preprint must be posted under
CC BY 4.0** (the standard arXiv permissive choice) for the smooth
path. If it is posted under arXiv-1.0 (arXiv's non-exclusive licence
to distribute), submission is still possible only because the
contributor is the paper's author/copyright holder — but CC BY 4.0
is cleaner and is what the `formalization.yaml` draft assumes.
This licence choice must be made when the paper is posted; it cannot
be fixed afterwards without re-posting a new version.

## What the formalisation must cover

The paper's mathematical content, as currently sketched in
`formal/BankProof.lean` and `docs/02-formal-model.md` /
`docs/04-proof-of-liabilities.md`:

1. The balance-sheet identity and the Basel ratio invariants
   (CET1/Tier 1/Total, leverage, LCR, NSFR) as `Rat` statements,
   with decidability of the validity check.
2. The Merkle sum-tree theorems: root total = sum of leaf balances,
   no double counting, inclusion-verifier soundness and completeness
   (the statements drafted in
   `submissions/formal-conjectures/BankProofMerkle.lean`).
3. The honest-limit statement: the tree proves completeness
   *relative to the supplied leaf set* — the gap (an omitted account)
   is closed by attestation/reconciliation, not by the tree. This
   must be formalised as a statement about the model (e.g. "if the
   leaf set is complete then ..."), not smuggled in as a theorem
   that claims more than the tree delivers.

Any result the paper invokes that would need substantial missing
background theory may be stated in PaperLib as a `megatheorem`
(a tagged declaration backed by a visible axiom, tracked per paper
by `lake exe axioms` / `#print axioms`). That is a last resort, not
a shortcut: a misformulated megatheorem is not caught by proof
checking.

## Sources checked

- `google-deepmind/formal-papers/CONTRIBUTING.md` (fetched
  2026-12-06): CLA, code review routing, licensing/raw-source rules,
  §1 paper-formalisation workflow (doctor.py, scaffold, gates, PR).
- `google-deepmind/formal-papers` README (fetched 2026-12-06):
  PaperLib organisation, period-repo layout, "Expect Mistakes" note,
  "This is not an officially supported Google product."
- Per-work `formalization.yaml` example:
  `formal-papers-2024/arxiv/2407.14091/formalization.yaml` (v0.4)
  — the template for the draft in this folder.
- BankProof `docs/02-formal-model.md`, `docs/04-proof-of-liabilities.md`,
  `formal/BankProof.lean`.
