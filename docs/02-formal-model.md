# 02 — Formal model: the invariants

This document states the core of BankProof as invariants — statements
that must hold at every published snapshot. The style is formal:
definitions first, then theorems (invariants) that a checker must
verify. This document is the human-readable contract that the
hardened Python verifier (`src/bankproof/`) implements.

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
The tolerance is **relative**: the allowed discrepancy is
`ε × max(|A|, |L+E|)` with `ε` published in the snapshot
(`epsilon`, e.g. `1e-9`). An absolute tolerance (e.g. 0.01) has no
scale: it is vacuous for a bank balance sheet and meaningless in
smaller units. A failure here is not a "discrepancy": it means the
books do not add up.

## 2.2 Capital

**Definition 2 (Capital stack).** `CET1 ⊆ Tier1 ⊆ TotalCapital`,
where CET1 is common equity Tier 1 (ordinary shares + retained
earnings − deductions), Tier 1 adds Additional Tier 1 instruments,
and Total Capital adds Tier 2.

The Pillar 1 minima below are **bare minima, not the requirement**.
The requirement a bank must meet is the **effective minimum**:

```
effective CET1 minimum = 4.5% + capital conservation buffer (2.5%)
                         + countercyclical buffer (CCyB, institution-weighted)
                         + D-SIB / systemic surcharge (S1 only)
                         + Pillar 2 Requirement (P2R, as declared by the bank)
```

All four add-ons are mandatory declared fields of the snapshot
(`buffer_conservation_bps`, `ccyb_bps`, `sib_surcharge_bps`,
`p2r_cet1_bps`); a missing field makes the snapshot **INCOMPLETE**,
never a pass at 4.5% by omission. The CCyB of an institution is the
weighted average of the CCyB of each jurisdiction where it has
private non-bank credit exposures (Circular Bacen 3.769/2015,
art. 2º); the Brazilian leg is 0% (art. 3º, reaffirmed by the Comef,
Comunicado BCB 43.714, August 2025) — never fix `ccyb_bps = 0` for
every Brazilian bank. The P2R is declared by the bank with its
source; a P2R declared as 0 without a source is INCOMPLETE, not 0.

4.5% is the minimum; 4.5% + 2.5% (conservation) + CCyB + systemic
surcharge + P2R is the combined requirement. A bank between the two
is not in breach of the minimum — it is inside the buffer, with
distributions restricted. The verifier distinguishes the two cases
(PASS / BUFFER_BREACH / FAIL); confusing them falsifies the verdict
in both directions. Falling inside the buffer restricts
distributions (Basel Framework, RBC30.2–30.4; RBC30.3 warns
expressly that the buffer interval is **not** a new minimum) — the
verdict names the regime, it does not compute a Maximum
Distributable Amount, which needs profits and a distribution plan
outside the snapshot.

**Invariant 2 (CET1 ratio).**
```
CET1 / RWA ≥ effective CET1 minimum
```
**Invariant 3 (Tier 1 ratio).**
```
Tier1 / RWA ≥ 6%
```
**Invariant 4 (Total capital ratio).**
```
TotalCapital / RWA ≥ 8%
```
where RWA is the **floored** RWA (see below). The ratios are
published both pre-floor and post-floor (precedent: KM1 rows
4a/5b/6b/7b and OV1 rows 28–29), so the floor's bite is visible
instead of hidden inside a single ratio.

**Output floor.** Modelled RWA may not fall below a factor of
standardised-approach RWA, but the factor is a **declared field
checked against a table by jurisdiction** (`floor_factor_bps`, with
`floor_asof_date`, `jurisdiction`, `framework_version` and
`floorScope`: `"total" | "irb_credit_parcel"`), never a function of
the year. Under Basel (RBC90.1) the factor is 65% in 2026 and 72.5%
only from 1 January 2028, applied to **total** RWA (RBC20/RBC90).
In Brazil the factor is **72.5% flat, with no phase-in**, applied to
the **credit-IRB parcel** (Res. BCB 303/2023, art. 34:
`RWACIRB = max{RWA modelos internos; 0,725 × RWACPAD} +
RWACPAD(Parcial)`). A jurisdiction outside the table is INCOMPLETE,
never defaulted to Basel; a declared factor that disagrees with the
table for (jurisdiction, date) is INCOMPLETE, with the table cited.
The floor binds only banks with internal models (IRB); for a
standardised-only bank `RWA_standardised = RWA` and the floor is
trivially satisfied — the check still runs and still publishes both
numbers. The transitional cap of RBC90.2 (national discretion to
limit the RWA increase from the floor to 25% of pre-floor RWA
during phase-in) is exposed as the declared field
`transitional_cap_applied`, never assumed.

**Invariant 5 (Leverage).**
```
numerator / TotalExposure ≥ leverage minimum
```
where TotalExposure includes on-balance-sheet assets plus
off-balance-sheet exposures (with credit-conversion factors) and
derivative exposures. The leverage ratio is deliberately
*unweighted*: it catches what risk weights miss. The snapshot
declares the basis and the numerator (`leverage_basis`:
`consolidated` / `individual` / `subconsolidated`;
`leverage_numerator`: `tier1` | `cet1`), because the rule changes
with both. In Brazil (Res. CMN 5.223/2025): on a consolidated basis
the minimum is 3%, phased in at 2% (July–December 2026), 2.5%
(2027) and 3% (from January 2028) — art. 2º, §1º — except for the
banks in art. 2º, §2º (múltiplos, comerciais, de investimento, de
desenvolvimento, BNDES, bancos de câmbio, caixas econômicas,
cooperativas de crédito), to which the phase-in does not apply; on
an individual basis the minimum is **2.25% measured on Capital
Principal (CET1, not Tier 1)**, phased in at 0.75% / 1.5% / 2.25%
on the same dates, for materially relevant institutions of S2
conglomerates — art. 3º. A verifier that applies Tier 1 / exposure
against an individual minimum of 2.25% is checking the wrong thing
with the right number.

**Verdict (three states + INCOMPLETE).** `PASS`: all minima hold
and CET1 (both bases, §2.5 item 6) is at or above the effective
minimum. `BUFFER_BREACH`: all Pillar 1 minima hold, but CET1 is
inside the combined buffer (4.5% + P2R ≤ CET1 < effective minimum),
or CET1 at fair value is below the effective minimum. `FAIL`: any
Pillar 1 minimum breached (CET1 < 4.5% + P2R, Tier 1 < 6%, total
capital < 8%, leverage < minimum, LCR < 100%, NSFR < 100%), or the
balance-sheet identity broken, or the output floor breached, or a
30-day minimum breached. `INCOMPLETE`: any mandatory declared field
missing, any denominator ≤ 0, or the floor declaration disagreeing
with the schedule. (The composition of this verdict with the
freshness states of the freshness rule — a snapshot can be at once
BUFFER_BREACH and STALE — is an open design question for the v0.2
specification, not settled here.)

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

1. It contains the numbers and the declared requirements (§2.1–2.2:
   buffers, P2R, standardised and pre-floor RWA, floor factor,
   jurisdiction, date and framework version, leverage basis and
   numerator, consolidation scope).
2. Invariants 1–7 check out mechanically from those numbers,
   **against the effective minimum** (not 4.5% in isolation) and
   **against the floored RWA**.
3. Invariant 8 checks out mechanically — the total of the tree
   **rebuilt from the published leaves** equals the published `L`
   (`inv8_check`). Comparing a total the bank declares against
   itself proves nothing; the check must rebuild from the leaves,
   using the standalone verifier, never the bank's tree object.
4. Invariant 9 checks out mechanically as to uniqueness of
   accounts, partition, and exclusion of encumbered assets from
   HQLA; uniqueness of *assets* across categories is attestation,
   not mechanical verification.
5. Invariant 10 checks out mechanically as to **presence** of
   attestation and valuation and **freshness** of the valuation
   (window published per deployment — the 90-day valuation window
   is a deployment policy, not a Basel rule); the correctness of
   the valuation is attestation by named signatories.
6. **Invariant 10b (dual basis):** the snapshot publishes, per
   material class, `amortised_cost`, `fair_value`,
   `unrealised_loss` and `valuation_date`. Both `CET1` and
   `CET1_fair = CET1 − Σ unrealised losses` are published, in
   **gross** values, with the valuation basis declared
   (`valuation_basis`: `gross` | `net_of_deferred_tax`; undeclared
   basis is INCOMPLETE). `Σ losses > 10% of CET1` raises the flag
   `MATERIAL_VALUATION_GAP` (a published design parameter, not a
   rule). If `CET1_fair` falls below the effective minimum, the
   verdict is **BUFFER_BREACH** with the flag — never a standalone
   FAIL on fair value — until the tax treatment of unrealised
   losses is specified. HQLA is recalculated at fair value. The
   definition of "material class" is pending.

A snapshot that fails any check is published as **FAILED**, with
the failing invariant named. A snapshot without the mandatory fields
is published as **INCOMPLETE**. Silence — no snapshot — is itself a
signal, and the dashboard must show the gap.

What is *not* mechanical, stated per sub-item above rather than per
invariant as a whole: the correctness of valuations (attestation),
uniqueness of assets across categories (attestation), and anything
about data the bank never reported. The honest sentence (see the
README) stands: only Invariant 8 binds an adversarial reporter,
and only over the liability list it supplied.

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
