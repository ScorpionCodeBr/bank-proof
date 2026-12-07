# BankProof

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/ScorpionCodeBr/bank-proof.svg)](https://github.com/ScorpionCodeBr/bank-proof/stargazers)

**Formally verifiable, real-time proof of bank solvency.**

Banks assert solvency in a PDF, months late, behind closed doors.
BankProof turns that claim into a proof anyone can re-run — in public,
in real time, from the same reported numbers.

> Fractional-reserve banking is lawful in every country in the world.
> Banks have nevertheless failed — and committed accounting fraud — throughout
> economic history. The problem is not fractional reserve itself. The problem
> is that solvency is asserted in a PDF, months late, and verified by a
> handful of people behind closed doors.
>
> Bitcoin solved a narrower version of this problem in public: it is
> pseudonymous, yet anyone can verify the total issued, the maximum
> emission, and every movement. BankProof asks the same question for banks:
> **can a bank prove, continuously and in public, that its numbers add up?**

BankProof is an open, public project to build software that:

1. **Formalises** the accounting invariants of a bank the way Lean
   formalises mathematics — as machine-checkable statements, not prose.
2. **Verifies** Basel III / Basel IV capital, liquidity and leverage
   requirements continuously, from the same data, in public.
3. **Publishes** aggregated, privacy-preserving values in real time —
   for shareholders, depositors and supervisors — without publishing
   any individual depositor's data.
4. **Lets anyone re-run the proof** — auditors, accountants,
   mathematicians, regulators, journalists, depositors.

This repository is the starting point: the vision, the formal model,
the Basel mapping, the threat model, and a small working prototype.
It is not a bank, not a regulator, and not a promise that any bank
is solvent. It is a tool to make that claim checkable.

🇧🇷 Versão em português: [README.pt-BR.md](README.pt-BR.md)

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

## The challenge — prove the Merkle sum tree

The ratio checks are decidable arithmetic. The hard part is the tree:
does a committed root really mean the total equals the sum of every
liability, with nothing omitted and nothing counted twice? That is
stated as 7 theorems in
[`formal/BankProofChallenge.lean`](formal/BankProofChallenge.lean)
(self-contained Lean 4, no Mathlib — it compiles, the proofs are left
open). See [`CHALLENGE.md`](CHALLENGE.md) for the rules and how to take
part. A paper stating the same theorems is in [`paper/`](paper/).

## Quick start (prototype, v0.1)

Under 5 minutes, no accounts, no real bank data — everything is synthetic.

```bash
git clone https://github.com/ScorpionCodeBr/bank-proof.git
cd bank-proof
python3 -m venv .venv && source .venv/bin/activate
pip install -e . pytest
python -m pytest tests/ -q
python -m bankproof.demo
```

Python 3.10+ required. To check the Lean challenge instead, install
Lean 4.15.0 and run `lean formal/BankProofChallenge.lean` — see
[CHALLENGE.md](CHALLENGE.md).

The prototype computes, from a synthetic bank balance sheet:

- CET1 / Tier 1 / Total capital ratios and the leverage ratio
- LCR and NSFR (simplified)
- A Merkle sum tree over liabilities, with an inclusion proof for one
  (pseudonymised) account — proving the total without revealing others
- A pass/fail verdict against Basel III minima, with every input shown

```text
BankProof v0.1 — synthetic demo (NOT a real bank)

[PASS] balance-sheet identity  A = L + E 0.00   (minimum 0.00%)
[PASS] CET1 / RWA                       12.40%   (minimum 4.50%)
[PASS] Tier 1 / RWA                     13.60%   (minimum 6.00%)
[PASS] Total capital / RWA              15.60%   (minimum 8.00%)
[PASS] Leverage  Tier 1 / exposure      6.10%   (minimum 3.00%)
[PASS] LCR  HQLA / outflows (30d)       128.00%   (minimum 100.00%)
[PASS] NSFR  ASF / RSF                  108.97%   (minimum 100.00%)

Verdict: PASS — all invariants hold on the REPORTED data

Liabilities proven: $920,000,000 over 12,400 accounts
Merkle root: d28d711a4deaa0b0441820353b1493904b03023075a70296d19a52e21b780da9
Committed total == published liabilities: True
Inclusion proof for account acct-00000: 14 sibling hashes
```

No real bank data is included. All examples are synthetic.

## Repository map

| Path | What it is |
|---|---|
| `docs/01-vision.md` | Why this exists; fractional reserve, bank failures, the Bitcoin parallel |
| `docs/02-formal-model.md` | The invariants, in Lean-style formal statements |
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
| `docs/research/` | Hourly research rounds — one topic per round, with sources checked |
| `CALL.md` / `CHAMADO.md` | The call for contributors — accountants, auditors, mathematicians, bank engineers |
| `formal/` | Lean sketch of the core invariants (to be completed) + the Merkle challenge (`BankProofChallenge.lean`) |
| `CHALLENGE.md` | The open challenge: prove the Merkle sum-tree theorems |
| `paper/` | arXiv manuscript draft (Markdown + LaTeX) + submission guide |
| `submissions/` | Draft packages for Formal Conjectures and Formal Papers + outreach drafts |
| `spec/` | Machine-readable schemas and API sketch |
| `src/bankproof/` | Reference implementation (Python, v0.1) |
| `examples/` | A synthetic bank, end to end |

## Who this is for

- **Accountants and auditors** — to define what "adds up" means, precisely.
- **Mathematicians and formal-methods people** — to turn those definitions
  into machine-checked proofs (Lean and beyond).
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
specification itself can never be locked up.

## Status

**v0.1 — specification + prototype.** Nothing here is production
software, and nothing here should be used to judge a real bank yet.
The roadmap is in [ROADMAP.md](ROADMAP.md).

## Origin

Proposed by the author (ScorpionCodeBr) on 6 December 2026, as a public,
open project: a world banking system that is more solid, credible
and auditable in real time — starting from the observation that
Bitcoin already proves its supply in public, while banks do not.
