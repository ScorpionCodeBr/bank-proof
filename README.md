# BankProof

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/ScorpionCodeBr/bank-proof.svg)](https://github.com/ScorpionCodeBr/bank-proof/stargazers)

**Daily, public, mechanically verifiable consistency of reported bank numbers, with a cryptographic commitment for liabilities.**

> BankProof proves only that the numbers a bank chose to report satisfy the rules it chose to state, as of one stated instant: of the ten invariants, only Invariant 8 — the Merkle-sum commitment — binds an adversarial reporter, and only over the liability list it supplied; Invariants 1–7 recheck the reporter's own arithmetic; the asset side is attestation by named signatories, not proof; and a bank that lies at input, omits accounts nobody checks, or rewrites a history nobody archived can still publish a PASS.

Banks assert solvency in a PDF, months late, behind closed doors.
BankProof turns that claim into a proof anyone can re-run — in public,
daily, from the same reported numbers.

> Fractional-reserve banking is lawful in every country in the world.
> Banks have nevertheless failed — and committed accounting fraud — throughout
> economic history. The problem is not fractional reserve itself. The problem
> is that solvency is asserted in a PDF, months late, and verified by a
> handful of people behind closed doors.
>
> Bitcoin solved a narrower version of this problem in public: it is
> pseudonymous, yet anyone can verify the total issued, the maximum
> emission, and every movement. BankProof asks the same question for banks:
> **can a bank prove, daily and in public, that its numbers add up?**

BankProof is an open, public project to build software that:

1. **Formalises** the accounting invariants of a bank
   as machine-checkable statements, not prose.
2. **Verifies** Basel III / Basel IV capital, liquidity and leverage
   requirements daily, from the same data, in public.
3. **Publishes** aggregated, privacy-preserving values daily —
   for shareholders, depositors and supervisors — without publishing
   any individual depositor's data.
4. **Lets anyone re-run the proof** — auditors, accountants,
   mathematicians, regulators, journalists, depositors.

This repository is the starting point: the vision, the formal model,
the Basel mapping, the threat model, and a small working prototype.
It is not a bank, not a regulator, not a guarantee, and not a
promise that any bank is solvent. It is a tool to make that claim
checkable.

Languages: [English](README.md) · [Português (Brasil)](README.pt-BR.md) ·
[Español](README.es.md) · [Français](README.fr.md) — the technical
documentation in `docs/` is in English, the canonical text; see
[docs/23-multilingual-docs.md](docs/23-multilingual-docs.md).

## The central idea, in one paragraph

A bank's balance sheet must always satisfy `Assets = Liabilities + Equity`.
Capital is not a vibe — it is a ratio: Common Equity Tier 1 (CET1) over
risk-weighted assets, with floors set by Basel. Liquidity is not a vibe
either: the Liquidity Coverage Ratio (LCR) and the Net Stable Funding
Ratio (NSFR) are arithmetic. If those statements are written as formal
invariants, fed with attested, timestamped data, and published with
cryptographic commitments (Merkle sum trees for liabilities, signed
attestations for assets), then solvency stops being a claim and becomes
a proof that anyone can verify — and a failure to prove becomes visible
immediately, not in the next quarterly report.

## Who reads the proof — one object, four audiences

The same daily proof object serves four audiences, each reading from it
what its own decision needs, and none receiving individual account data
or a real-time position — the claim is a daily verified proof, not a
live feed:

| Audience | Receives | Does not receive |
|---|---|---|
| Market (depositors, shareholders, journalists, public) | Full proof object + verdict per invariant, daily | Individual balances; a judgement on whether the bank *will* fail |
| Central bank (monetary authority + supervisor) | The same public object + a verifiable aggregate series of the deposit base on which reserve requirements are levied; a public tripwire when a bank stops proving | Confidential supervisory data; any power to set the reserve-requirement rate from the proof (the proof verifies the *base*, not the *rate*) |
| Deposit guarantee fund | Verifiable totals of covered deposits per institution + tripwire alert (MISSING/FAIL) + inclusion proofs per creditor in resolution | Identities and balances of depositors in bulk; proof of the fund's own solvency; a ready creditor list (that is the liquidator's) |
| Insurers / reinsurers of banks | Proof object + verifiable historical series per bank and per system, for underwriting | Credit-book detail; a failure forecast; a rating — BankProof is an underwriting input, not a substitute for underwriting |

Insurers and reinsurers are prospective adopters, not validated
requirements: no insurer was consulted in the preparation of this
design. See [paper §8](paper/paper.md) and
[docs/15-adoption-path.md](docs/15-adoption-path.md).

## What BankProof is — and is not

| It is | It is not |
|---|---|
| A public specification + reference implementation | A bank, a CBDC, or a new currency |
| A proof system for *reported* numbers | A guarantee that reported numbers are true |
| Privacy-preserving aggregation (no individual depositors published) | A leak of customer data |
| Compatible with fractional-reserve banking | A proposal to abolish fractional reserve |
| A tool for auditors, supervisors and the public | A replacement for auditors or supervisors |

The honest limit matters: software can prove that *reported* assets,
liabilities and risk weights satisfy the rules. It cannot prove that a
bank did not lie at the data-entry door. That is why the design pairs
formal verification with independent attestation, sampling, reconciliation
against payment systems, and legal liability for false attestation.
See [docs/07-threat-model-and-limits.md](docs/07-threat-model-and-limits.md).

## Verification — the hardened Python verifier

The ratio checks are decidable arithmetic. The hard part is the tree:
does a committed root really mean the total equals the sum of every
liability, with nothing omitted and nothing counted twice? That is
stated as 5 statements in [`paper/paper.md` §5](paper/paper.md);
each is checked by the hardened Python verifier
(`src/bankproof/verify.py`, `ratios.py` with exact `Decimal`
arithmetic, `merkle.py`, `transparency.py`), with golden regression
vectors (`tests/vectors/merkle-vectors.json`) and property tests
(`tests/test_merkle_properties.py`) covering inclusion soundness and
completeness, root sum, no double counting, omission, and no
cancellation. A paper stating the same content is in [`paper/`](paper/).

## Why Lean was removed (2026-12-10)

Lean was tried as the formal backbone and removed, not deferred. It
proved nothing: the challenge file still carried 9 `sorry`
placeholders across 7 theorems (only the trivial
`snapshot_decidable` was proved), the paper's theorem numbering did
not match the Lean file's, paper Theorem 5 (no cancellation) was
never formalised, and the Lean `Snapshot` had no tree field, so
Invariant 8 — the proof-of-liabilities invariant — was not even
statable in it. And it could not certify what mattered: Lean core
has no SHA-256, so the Lean file could never recompute the same
Merkle root as the implementation, and no prover can prove that a
bank's reported inputs are honest — the central risk. What Lean
could check is already checked, in milliseconds, by the hardened
Python verifier (golden vectors, property tests). Closing the 9 `sorry`
was estimated at 1–6 person-weeks, plus permanent toolchain and CI
maintenance, for assurance the verifier already provides. Lean was
therefore both unnecessary — the checkable work is done better
without it — and impotent for its intended purpose — it cannot
prove the honesty of the inputs, which is the only claim that
would make BankProof valuable.

The original ambition — a formal language for bank accounting,
readable by an auditor, in which double-entry bookkeeping,
balance-sheet invariants, Basel ratios, sum-tree completeness and
freshness/anchoring are checked by machine — is postponed, not
abandoned. The Python verifier is the executable MVP of that idea.
Building a purpose-built "Lean for bank auditing" — a small kernel
with native accounting primitives (account, entry, double-entry,
snapshot, inclusion proof), explicit axioms, and machine-checked
rules readable by a human — remains a stated intention, once a
trigger fires: real adoption by at least one bank or the FGC, a
pilot requiring a readable language, an arXiv preprint plus an
active formal contributor, or the project owner's express decision.
It is not built now because building it first would delay the
verifier and real use by months, for assurance the verifier
already provides. See [`CHALLENGE.md`](CHALLENGE.md) for the full
retirement record and [`docs/research/council-phase2-2026-12-09.md`](docs/research/council-phase2-2026-12-09.md)
for the council deliberation that designed it.

Lean is not a dead end; it is an inspiration, with a working
precedent. In December 2026, Lexifina published the whole of US
federal law in force written in Lean 4: 302,443 sections and 2.6
million subdivisions, with ~1.22 million cross-references checked
and over 2.17 million typed rules, finding 2,365 logical errors
confirmed on a second reading — Lean 4.35, core only, no `sorry`,
no axioms beyond Lean's standard ones. If Lean can do that for law,
it can one day be adapted for accounting — and the fit is, if
anything, better, since accounting is more regular than legislation.
The honest caveat, learned from Lexifina itself, is that a theorem
does not prove the reading is right: in BankProof the honesty of
the inputs will always stay outside any kernel. Lean is therefore
kept as inspiration and as a future design, not as the present
method.

## Quick start

Under 5 minutes, no accounts, no real bank data — everything is synthetic.

```bash
git clone https://github.com/ScorpionCodeBr/bank-proof.git
cd bank-proof
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[test]"
python -m bankproof.demo
python -m bankproof verify spec/proof-object.example.json
python -m pytest tests/ -q
```

The demo is the first result (seconds). The `verify` command on the
bundled example is expected to print **INCOMPLETE** and exit with
code 1 — that is not an installation failure: the example carries
no bank signature, archivist receipt or anchor, and its root cannot
be recomputed without the leaf list, so an honest verifier must not
call it PASS. The full test suite takes a few minutes.

Python 3.10+ required.

The prototype computes, from a synthetic bank balance sheet:

- CET1 / Tier 1 / Total capital ratios and the leverage ratio
- LCR and NSFR (simplified)
- A Merkle sum tree over liabilities, with an inclusion proof for one
  (pseudonymised) account — proving the total without revealing others
- A pass/fail verdict against Basel III minima, with every input shown

```text
BankProof v0.2 — synthetic demo (NOT a real bank)

[PASS] balance-sheet identity  A = L + E 0.00   (minimum 0.00%)
[PASS] CET1 / RWA                       12.40%   (minimum 7.00%)
[PASS] Tier 1 / RWA                     13.60%   (minimum 6.00%)
[PASS] Total capital / RWA              15.60%   (minimum 8.00%)
[PASS] Leverage  numerator / exposure   6.10%   (minimum 3.00%)
[PASS] LCR  HQLA / outflows (30d)       128.00%   (minimum 100.00%)
[PASS] NSFR  ASF / RSF                  108.97%   (minimum 100.00%)
[PASS] CET1 (fair value) / RWA          12.40%   (minimum 7.00%)

Effective CET1 minimum (4.5% + buffers + P2R): 7.00%
CET1 / RWA pre-floor: 12.92%  (reported, post-floor: 12.40%)
RWA pre-floor: 480,000,000  floored RWA: 480,000,000  reported RWA: 500,000,000
Output floor: 65.0% (Basel-RBC90, total, as of 2026-12-09)
CET1 at fair value / RWA: 12.40% (dual basis, Invariant 10b, gross values)

Verdict: PASS — all minima hold on the REPORTED data

Liabilities proven: $920,000,000 over 12,400 accounts
Merkle root: 7c65ce54cbe494780420611cc3eb6ec94d0f57c6785abc213456699abc52d062
Committed total == published liabilities: True
Inclusion proof for account acct-00000: 16 group leaf hashes + 10 main-proof steps
```

The inclusion proof has two parts: the group's 16 leaf hashes plus the group
sum, and a 10-step main-tree path with direction bits, over 775 groups of
16 accounts. Test suite: 264 tests passing (`python -m pytest tests/ -q`).

No real bank data is included. All examples are synthetic.

## Repository map

| Path | What it is |
|---|---|
| `docs/01-vision.md` | Why this exists; fractional reserve, bank failures, the Bitcoin parallel |
| `docs/02-formal-model.md` | The invariants, in formal statements |
| `docs/03-basel-iii-mapping.md` | Basel III/IV rules mapped to checkable formulas |
| `docs/04-proof-of-liabilities.md` | Merkle sum trees, inclusion proofs, privacy |
| `docs/05-proof-of-assets.md` | Asset attestation, valuation, haircuts, encumbrance |
| `docs/06-architecture.md` | System design: ingestion → proof engine → public dashboard |
| `docs/07-threat-model-and-limits.md` | What it can and cannot prove; attack surface |
| `docs/08-glossary.md` | Terms for non-specialists |
| `docs/09-theoretical-foundations.md` | The real problem, with real citations (Basel, Diamond–Dybvig, Lehman, SVB, IMF cyber) |
| `docs/10-pix-and-money-aggregates-brazil.md` | Pix, M1–M4, and who creates money in Brazil — stock vs flow |
| `docs/11-cybersecurity.md` | Cyber risk as solvency risk; hardening the proof system itself |
| `docs/12-deposit-insurance-fgc-vs-fdic.md` | Deposit insurance: FGC vs FDIC — coverage, funding, payout speed (round 10) |
| `docs/13-zero-knowledge-proofs-for-liabilities.md` | Zero-knowledge proofs for liabilities: the state of the art — Groth16, Plonk, STARKs, Bulletproofs, recursion, zkVMs, small fields (round 11) |
| `docs/14-bank-resolution-brazil.md` | Bank resolution in Brazil: the 1974–1997 regime in force, PLP 281/2019 (stabilisation, bail-in, NCWO, resolution fund), PRSO, what happens to depositors, the Master case as a stress test (round 12) |
| `docs/15-adoption-path.md` | Adoption path: who mandates, who pays, what happens on refusal — per audience |
| `docs/16-enforcement-proposal.md` | Enforcement consequences (design proposals, not current rules) |
| `docs/17-reproducible-builds.md` | Reproducible builds and pinned dependencies: zero runtime deps, exact pins, artifact normalisation, honest limits |
| `docs/18-cybersecurity-gate.md` | Cybersecurity gate: implemented vs designed vs honest limit, secret scanner |
| `docs/19-emulated-pilot.md` | Emulated pilot, auditor and depositor flow (synthetic; deployment limits labelled) |
| `docs/20-supervisor-report.md` | Supervisor continuous Pillar 3 report form (KM1-style, NOT PUBLISHED rows) |
| `docs/21-cross-bank-comparison.md` | Cross-bank comparison form — aligned dates, explicit gaps, no ranking |
| `docs/22-m1-proxy.md` | Daily verifiable M1 proxy form — coverage honesty, not BCB M1 |
| `docs/24-formal-engagement.md` | Formal-engagement package for Basel/BCB — prepared, not sent |
| `docs/25-conformance.md` | Conformance kit: pinned artefacts and rules for claiming format v1 |
| `CHANGELOG.md` | Release history and honest limits per version |
| `impl-js/` `impl-go/` `impl-c/` | Independent implementations cross-checked against Python |
| `dashboard/` | Static self-contained dashboard over emulated fixtures |
| `docs/23-multilingual-docs.md` | Multilingual docs: scope (READMEs in EN/PT-BR/ES/FR, technical docs English-canonical), glossary, parity rules |
| `docs/research/` | Hourly research rounds — one topic per round, with sources checked |
| `CALL.md` / `CHAMADO.md` | The call for contributors — accountants, auditors, mathematicians, bank engineers |
| `CHALLENGE.md` | The retired Lean challenge: why Lean was removed, and what replaces it |
| `paper/` | arXiv manuscript draft (Markdown + LaTeX) + submission guide |
| `submissions/` | Retired draft packages for Formal Conjectures and Formal Papers (they depended on a Lean formalisation that no longer exists) |
| `spec/` | Machine-readable schemas and API sketch |
| `src/bankproof/` | Reference implementation (Python) + adopter verifier CLI (`python -m bankproof verify`) |
| `examples/` | A synthetic bank, end to end |

## Who this is for

- **Accountants and auditors** — to define what "adds up" means, precisely.
- **Mathematicians and formal-methods people** — to turn those definitions
  into machine-checked proofs, and to help design the purpose-built
  accounting kernel (see "Why Lean was removed" above).
- **Bank engineers and supervisors** — to say what data can actually be
  attested, and how often, without breaking the bank.
- **Depositors, shareholders, journalists** — to demand the proof, and
  to verify it themselves.

No background in all four fields is expected of anyone. Start with the
glossary, then the vision, then the piece closest to your field.

## Contributing

Three steps, no permission needed:

1. **Read** the [vision](docs/01-vision.md) and the
   [threat model](docs/07-threat-model-and-limits.md) — they define
   what this project will and will not claim.
2. **Pick a task** from [GOOD_FIRST_ISSUES.md](GOOD_FIRST_ISSUES.md),
   or open an issue for a larger change first.
3. **Open a small PR**, one idea each, with a source cited
   (see [CONTRIBUTING.md](CONTRIBUTING.md) for the ground rules).

Accountants, auditors, mathematicians, bank engineers, students,
depositors — all welcome. You do not need to know all four fields.

## Licence — maximally open

MIT Licence — see [LICENSE](LICENSE). Use it, copy it, modify it,
sell it, build a business on it. The only condition is keeping the
licence notice. Documentation in this repository is likewise released
under CC0 (public domain) unless a file says otherwise, so the
specification itself can never be locked up. The companion paper in
[`paper/`](paper/) is approved (15 December 2026) for release under
**CC BY 4.0** on arXiv submission — see
[`paper/SUBMISSION.md`](paper/SUBMISSION.md); it has not been submitted
yet.

## Status

**v1.0.0 — specification + reference implementation, denominator
closed 2026-12-15** (see [CHANGELOG.md](CHANGELOG.md) and
[ROADMAP.md](ROADMAP.md)): frozen format v1, emulated pilot /
auditor / depositor / supervisor / cross-bank / M1-proxy forms,
multilingual READMEs, engagement package prepared and not sent,
conformance kit. Nothing here is production software, no real bank
publishes proofs yet, and nothing here should be used to judge a
real bank. The paper has not yet been submitted to arXiv (see
[`paper/SUBMISSION.md`](paper/SUBMISSION.md) for the 17-item checklist).

## Origin

Proposed by the author (ScorpionCodeBr) on 6 December 2026, as a public,
open project: a world banking system that is more solid, credible
and auditable daily — starting from the observation that
Bitcoin already proves its supply in public, while banks do not.
