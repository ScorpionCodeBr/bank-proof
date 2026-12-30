# Publishing `BankProof` Without Waiting for an arXiv Endorser

arXiv (`cs.CR`) requires a first-time author endorsement, which is an external social gate — **not** a technical requirement. You can publish the preprint and obtain an official, permanent academic identifier **today for \$0** via three respected open-science archives that **do not require an endorser**:

## 1. IACR Cryptology ePrint Archive (Gold Standard in Cryptography — No Endorser Needed)
- **URL:** https://eprint.iacr.org/submit
- **Why:** The primary preprint archive read by cryptographers worldwide (used by Bitcoin, Ethereum, Zcash, and academic security labs). Moderated by IACR editors directly; no endorsement required.
- **Artifact to upload:** Download the auto-compiled `bank-proof-preprint.pdf` produced by the `Build Preprint PDF (IACR / Zenodo / arXiv)` GitHub Actions workflow, or compile `paper/paper.tex` locally (`pdflatex paper.tex`).
- **Key highlight to include in the abstract/cover note:** All 9 theorems in `formal/BankProofChallenge.lean` are constructively machine-checked in Lean 4.15.0 with **0 `sorryAx`** and **0 `Classical.choice`** (only `[propext, Quot.sound]`, and `snapshot_decidable` with zero axioms).

## 2. Zenodo (CERN) — Instant Permanent DOI via GitHub Sync
- **URL:** https://zenodo.org/account/settings/github/
- **How:** Sign in with GitHub, toggle **`ScorpionCodeBr/bank-proof` ON**, and publish a GitHub Release (or tag `v1.0.1`). Because `CITATION.cff` and `.zenodo.json` are already in the repository root, Zenodo automatically mints a permanent, Google Scholar–indexed **CERN DOI** (`10.5281/zenodo.xxxxxxx`).

## 3. OSF Preprints / TechRxiv (Open Interdisciplinary Indexing)
- **URL:** https://osf.io/preprints/
- **How:** Upload `bank-proof-preprint.pdf` directly with MIT/CC-BY license; receives an immediate Crossref DOI indexed by Google Scholar and Semantic Scholar without requiring an institutional email or endorser.
