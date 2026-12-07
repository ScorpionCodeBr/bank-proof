# 02 — Formal model: the invariants

This document states the core of BankProof as invariants — statements
that must hold at every published snapshot. The style is Lean-like:
definitions first, then theorems (invariants) that a checker must
verify. A Lean sketch lives in `formal/BankProof.lean`; this document
is the human-readable contract that the Lean code must implement.

Notation: all amounts are in a single reporting currency, at a single
timestamp `t`. `RWA` = risk-weighted assets.

## 2.1 The balance-sheet identity

**Definition 1 (Balance sheet).** A snapshot is a tuple
`(A, L, E)` — total assets, total liabilities, total equity.

**Invariant 1 (Identity).**
```
A = L + E
```
No snapshot may be published in which this fails, even by rounding
beyond a stated tolerance `ε` (which must itself be published).
A failure here is not a "discrepancy": it means the books do not add up.

## 2.2 Capital

**Definition 2 (Capital stack).** `CET1 ⊆ Tier1 ⊆ TotalCapital`,
where CET1 is common equity Tier 1 (ordinary shares + retained
earnings − deductions), Tier 1 adds Additional Tier 1 instruments,
and Total Capital adds Tier 2.

**Invariant 2 (CET1 ratio).**
```
CET1 / RWA ≥ 4.5%
```
**Invariant 3 (Tier 1 ratio).**
```
Tier1 / RWA ≥ 6%
```
**Invariant 4 (Total capital ratio).**
```
TotalCapital / RWA ≥ 8%
```
Buffers (capital conservation 2.5%, countercyclical, G-SIB/D-SIB
surcharges) are *added* to these minima; the published requirement
must state which buffers apply and why. See `docs/03-basel-iii-mapping.md`.

**Invariant 5 (Leverage).**
```
Tier1 / TotalExposure ≥ 3%
```
where TotalExposure includes on-balance-sheet assets plus
off-balance-sheet exposures (with credit-conversion factors) and
derivative exposures. The leverage ratio is deliberately
*unweighted*: it catches what risk weights miss.

## 2.3 Liquidity

**Invariant 6 (LCR — Liquidity Coverage Ratio).**
```
HQLA / NetCashOutflows(30 days, stress) ≥ 100%
```
HQLA = high-quality liquid assets after haircuts. Outflows are
stressed (deposit run-off rates by depositor type, wholesale
funding, drawdowns).

**Invariant 7 (NSFR — Net Stable Funding Ratio).**
```
AvailableStableFunding / RequiredStableFunding ≥ 100%
```
over a one-year horizon. A bank funded overnight to hold 30-year
mortgages fails this even if it passes the LCR.

## 2.4 Completeness — the invariants that make the others meaningful

Ratios are easy to game by shrinking the denominator or the
liability list. So completeness is itself an invariant:

**Invariant 8 (Liabilities are complete).**
```
Σ liabilities in the Merkle sum tree = L
```
Every liability account is a leaf; the root commits to the sum.
An auditor (or a depositor checking her own leaf) can verify
inclusion; anyone can verify that the committed sum equals the
published `L`. See `docs/04-proof-of-liabilities.md`.

**Invariant 9 (No double counting).**
Each asset and each liability is counted exactly once, in exactly
one category. Encumbered assets (pledged as collateral) are flagged
and excluded from HQLA.

**Invariant 10 (Valuation is stated, not hidden).**
Every asset class carries its valuation basis (amortised cost,
fair value, modelled), its haircut, and the date of the last
independent valuation. A ratio computed from stale or modelled
values must say so.

## 2.5 What "proof" means here

A published snapshot is a **proof object** if and only if:

1. It contains `(A, L, E, CET1, Tier1, TotalCapital, RWA, HQLA,
   outflows, ASF, RSF, TotalExposure)` with timestamps and sources.
2. Invariants 1–10 all check out mechanically from those numbers.
3. The liability sum is committed by a Merkle sum root, and the
   asset side is committed by signed attestations (auditor /
   custodian / central-bank reserve statement).
4. The whole object is signed by the bank and hash-chained to the
   previous snapshot, so a snapshot cannot be silently rewritten.

A snapshot that fails any check is published as **FAILED**, with
the failing invariant named. Silence — no snapshot — is itself a
signal, and the dashboard must show the gap.

## 2.6 What is deliberately out of scope for v0.1

- Risk-weight *correctness* (is a mortgage really 35%?): modelled
  as an input, with the weight published per asset class so it can
  be challenged.
- Off-balance-sheet *discovery*: the model checks reported
  off-balance-sheet items; finding unreported ones needs
  reconciliation and supervision, discussed in the threat model.
- Legal enforcement: the software proves; the law must punish
  false attestation. The project documents the hook; it does not
  replace it.
