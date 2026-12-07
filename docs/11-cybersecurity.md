# 11 — Cybersecurity: banks, the proof system, and the attack that corrupts the ledger

## 11.1 Why cybersecurity belongs in a solvency project

A bank can be solvent on paper and insolvent in reality for two
reasons: its numbers are wrong, or its numbers were *made*
wrong. The second is a cybersecurity problem, and the literature
now treats it as a financial-stability problem, not an IT problem.

- **IMF (2024), *Global Financial Stability Report*, April 2024,
  Chapter 3** (Natalucci, Qureshi & Suntheim): cyberattacks have
  more than doubled since the pandemic; financial firms account
  for nearly one-fifth of reported cyber incidents, and banks are
  the most exposed; direct losses to financial firms totalled
  almost US$ 12bn since 2004 and US$ 2.5bn since 2020; the size
  of extreme losses has more than quadrupled since 2017, to
  US$ 2.5bn. The IMF finds no significant "cyber run" yet, but
  modest, persistent deposit outflows at smaller US banks after
  a cyberattack — the Diamond–Dybvig mechanism (§9.2) triggered
  by a cyber event. Only about half of countries surveyed had a
  national, financial-sector-focused cybersecurity strategy.
- **FSB (2024), *2024 FSB Annual Report*:** follow-up on the
  March 2023 banking turmoil and on operational resilience,
  including third-party dependencies.
- **IBM, *Cost of a Data Breach Report 2024*:** average breach
  cost in financial services US$ 6.08m, 22% above the global
  average — the sector is both the most attacked and the most
  expensive to breach.
- **Regulation (EU) 2022/2554 (DORA)**, in force 17 January 2025:
  mapping of critical functions, ICT third-party registers,
  resilience testing, major-incident reporting.

The standing example of a non-attacker systemic event is the
**July 2024 CrowdStrike faulty update**: ~8.5 million Windows
endpoints failed to boot after a defective, automatically pushed
update — no attacker, sector-wide outage in hours, an estimated
US$ 5bn in losses for Fortune 500 firms. A proof system that
depends on a single vendor, a single cloud, or a single
signing key has the same shape of risk.

## 11.2 Threats to a bank's numbers (and to BankProof)

| Threat | Solvency effect | BankProof countermeasure |
|---|---|---|
| Ransomware encrypts the core banking system | Bank cannot prove anything; deposits frozen; run risk | Proof objects are published *before* the attack from an append-only, hash-chained log held outside the core system; the last good snapshot is public and timestamped |
| Attacker alters the general ledger | False solvency: assets inflated, liabilities hidden | Hash-chained snapshots + custodian/central-bank reconciliation: a rewritten ledger breaks the chain and disagrees with independent sources |
| Attacker steals the bank's signing key | Fake proof objects published | Key rotation, multi-signature publication (bank + auditor), public key transparency log; a proof signed with a revoked key is invalid |
| Supply-chain compromise (vendor, library) | Proof engine computes wrong ratios, silently | Two independent implementations (Python + Rust/Go, roadmap v0.2) cross-checking; reproducible builds; pinned dependencies |
| Insider alters risk weights / valuations | Ratios look fine; assets are not worth what they claim | Risk weights and valuation bases are *published per asset class* (§9.4, docs/03); changing them is a visible event, not a silent edit |
| DDoS / outage of the payment rail (Pix/SPI) | Payments stop; in Brazil, where Pix is the daily rail, economic activity stops | The proof system must not depend on the payment rail to publish: snapshots are published on a separate channel, and a missed publication is shown as a gap, not hidden |
| Deepfake / social engineering of treasury staff | Unauthorised transfers (cf. the 2024 Hong Kong case, ~US$ 25.6m lost after a deepfake video call impersonating a CFO) | Out-of-band confirmation for large movements; proof objects record large transfers as reconciliation items |

## 11.3 Security requirements for the BankProof software itself

These are requirements, not aspirations — a pilot bank must
meet them before publishing:

1. **No secrets in the repo.** No API keys, no private keys, no
   credentials — ever. Signing happens in an HSM or equivalent,
   outside this codebase.
2. **Append-only, hash-chained publication log.** A snapshot can
   be superseded by a correction, never silently edited. The
   correction names the error.
3. **Deterministic, reproducible proof engine.** Same input,
   same output, same hashes — on any machine. Two implementations
   must agree (v0.2).
4. **Least privilege ingestion.** The ingestion layer reads the
   ledger; it cannot write to it. The public layer reads proof
   objects; it cannot reach the ledger at all.
5. **Key management:** multi-signature publication, key
   rotation with a published schedule, revocation list.
6. **Incident response:** a compromised proof is *revoked in
   public*, with the reason, within hours — not quietly replaced.
7. **Third-party register:** every vendor and library the proof
   depends on is listed (DORA-style), with a fallback if it fails.
8. **No individual customer data** in any proof object, log, or
   test fixture. Synthetic data only in this repository.

## 11.4 Brazil-specific notes

- Pix's centrality makes its availability a systemic issue:
  with ~86% of adults using Pix, an SPI outage is not a
  product outage, it is a payments outage for the country.
  The BCB publishes SPI availability and incident data in the
  *Relatório Anual do SPI* — the hourly research rounds track it.
- Pix fraud is handled in part through the MED (Mecanismo
  Especial de Devolução) and the DICT directory; the proof
  system must not interfere with fraud investigation, and
  must not publish fraud-suspect data.
- The BCB's Drex pilot (tokenised real) will, if it proceeds,
  put tokenised deposits on a distributed ledger — a natural
  fit for BankProof's proof object, and a new attack surface
  (smart-contract / key-management risk) to track in the
  research rounds.

## 11.5 Open questions

- Should the proof object's hash chain be anchored in a public
  ledger (e.g. periodic anchoring) to make silent rewriting
  detectable even by a colluding bank + auditor? (Roadmap:
  beyond v1.0, optional.)
- Post-quantum signatures for proof objects: the proof must
  remain verifiable for decades; ML-DSA / SLH-DSA migration
  should be planned now, not after a break.
- How should a *cyber* failure be scored in the dashboard?
  A bank under attack that cannot publish is not necessarily
  insolvent — but the market must be able to tell "cannot
  publish because attacked" from "will not publish because
  insolvent". The dashboard needs a third state, with evidence.
