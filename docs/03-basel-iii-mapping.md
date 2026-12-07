# 03 — Basel III / IV mapping: regulation as checkable formulas

Source of truth: the Basel Framework (Bank for International
Settlements, Basel Committee on Banking Supervision). National
implementations (EU CRR/CRD, US capital rule, Brazil — BCB
Resoluções CMN/Bacen, e.g. the Basel III framework in Brazil)
may add buffers or differ in detail; the mapping below is the
Basel core, and each deployment must publish its national delta.

> This file is a *mapping*, not legal advice. Figures are Basel
> minima; always check the current Basel Framework text and the
> national rule in force. Contributions correcting a figure, with
> a citation, are welcome.

## 3.1 Capital — Pillar 1 minima

| Ratio | Minimum | Definition |
|---|---|---|
| CET1 / RWA | 4.5% | Common Equity Tier 1 over risk-weighted assets |
| Tier 1 / RWA | 6.0% | CET1 + Additional Tier 1 over RWA |
| Total capital / RWA | 8.0% | Tier 1 + Tier 2 over RWA |
| Leverage (Tier 1 / exposure) | 3.0% | Unweighted; G-SIBs have an extra buffer |

### Buffers (on top of the 4.5% CET1 minimum)

| Buffer | Size | Notes |
|---|---|---|
| Capital conservation | 2.5% of RWA | Breach restricts distributions (dividends, bonuses) |
| Countercyclical (CCyB) | 0–2.5% of RWA | Set by the national authority; varies by cycle |
| G-SIB surcharge | 1.0–3.5% | For global systemically important banks |
| D-SIB surcharge | national | For domestic systemically important banks |

Effective CET1 requirement for a typical large bank is therefore
often **7% or more**, not 4.5%. The proof must publish the
*applicable* requirement, not just the Basel floor.

## 3.2 Risk-weighted assets (RWA)

```
RWA = Σ (exposure_i × risk_weight_i)   +  operational-risk RWA
                                       +  market-risk RWA
```

- **Credit risk:** standardised approach (fixed weights by asset
  class and rating: e.g. sovereigns 0–150%, mortgages ~35%,
  corporates 20–150%) or internal ratings-based (IRB) models —
  Basel IV ("Basel III final reforms") constrains IRB with an
  **output floor**: modelled RWA may not fall below 72.5% of
  standardised-approach RWA.
- **Market risk:** standardised approach / internal models (FRTB).
- **Operational risk:** standardised approach (business indicator).

BankProof v0.1 takes risk weights as *published inputs* per asset
class, and checks the arithmetic. Challenging the weights is a
separate, essential function — the dashboard must show them.

## 3.3 Liquidity — LCR and NSFR

**LCR (30-day stress):**
```
LCR = HQLA / NetCashOutflows_30d  ≥ 100%
NetCashOutflows = Outflows(stressed) − min(Inflows, 75% × Outflows)
```
Run-off rates (Basel standard): stable retail deposits 3–5%,
less-stable retail 10%, uninsured wholesale higher, etc.
HQLA levels: Level 1 (cash, central-bank reserves, top sovereigns,
0% haircut), Level 2A (15% haircut), Level 2B (25–50% haircut),
with caps on Level 2 share.

**NSFR (1-year structural):**
```
NSFR = AvailableStableFunding / RequiredStableFunding  ≥ 100%
```
ASF weights funding by stability (capital 100%, stable deposits
90–95%, wholesale <1y 0–50%); RSF weights assets by liquidity
(cash 0%, HQLA 5–15%, mortgages 65–85%, etc.).

## 3.4 Pillar 2 and Pillar 3 — where BankProof plugs in

- **Pillar 2 (supervisory review):** supervisors may impose
  additional capital (Pillar 2 Requirement / Guidance) for risks
  Pillar 1 misses. The proof publishes any Pillar 2 add-on it is
  told about; it cannot invent one.
- **Pillar 3 (disclosure):** Basel already *requires* public
  disclosure of capital and risk. BankProof is Pillar 3 made
  continuous, standardised and machine-verifiable — the same
  disclosure, but as data + proof instead of a PDF.

### 3.4.1 The Basel disclosure standard (DIS)

Pillar 3 is set out in the Basel Framework's disclosure
standard, **DIS** (Bank for International Settlements, Basel
Committee on Banking Supervision). The version in force was
effective **1 January 2026**, with the next version scheduled
for 1 January 2027. Its scope chapter, DIS10, fixes the rules
that apply across every template:

- Disclosures are made at the **top consolidated level** and
  published in a standalone Pillar 3 report, or a clearly
  identified section of the financial report, **concurrently
  with the financial report** for the corresponding period
  (DIS10.5–10.6).
- Templates have **fixed** or **flexible** formats. Fixed-format
  templates may not be altered, so that figures stay comparable
  across banks and jurisdictions; flexible tables carry
  qualitative content whose form each bank defines.
- Banks must have a formal, **board-approved disclosure
  policy**, with internal controls; fixed-format templates carry
  an attestation that they were prepared in accordance with the
  standard.
- Frequencies vary by template: **quarterly, semiannual or
  annual**, depending on the nature of the disclosure.

The core templates (DIS20 and following chapters):

| Template | What it shows | Frequency |
|---|---|---|
| **KM1** — Key metrics | Capital amounts, RWA, the three ratios, buffer requirements, leverage, LCR, NSFR — current quarter-end (T) plus the four previous quarter-ends (T−1 to T−4) | Quarterly, fixed |
| **KM2** — TLAC key metrics | Total loss-absorbing capacity at resolution-group level (G-SIBs) | Quarterly, fixed |
| **OVA** — Risk management approach | Strategy and how senior management and the board assess and manage risk | Annual, flexible |
| **OV1** — Overview of RWA | Total RWA by risk type and approach; includes the output-floor adjustment line (row 28) and the pre-floor total | Quarterly, fixed |
| **CC1** — Composition of capital | Regulatory capital line by line, including every deduction | Semiannual, fixed |
| **CC2** — Capital reconciliation | Regulatory capital reconciled to the published balance sheet | Semiannual, flexible |
| **CCA** — Main features of capital instruments | Trigger, call date, coupon terms of each instrument | Posted on the bank's website |
| **LR1 / LR2** — Leverage | Reconciliation of accounting assets to the leverage exposure measure; detailed leverage breakdown | Semiannual |
| **LIQ1 / LIQ2** — Liquidity | LCR (quarterly averages of daily observations) and NSFR | Semiannual |
| **CR1–CR8, CRE, CR6–CR7** — Credit risk | Credit quality, defaulted exposures, IRB exposures by PD band, RWA flow statements | Semiannual/annual |
| **CMS1 / CMS2** — Modelled vs standardised RWA | The comparison that underpins the output floor (added with the 2017 Basel III final reforms) | Semiannual |
| **MR1–MR4, OPD** — Market risk | Standardised market-risk factors, internal-models backtesting, derivatives exposures by risk factor | Quarterly/semiannual |
| **OR1–OR3** — Operational risk | Loss history, Business Indicator composition, capital requirement | Annual |
| **IRRBB1** — Interest-rate risk in the banking book | IRRBB metrics | Annual |
| **REM** — Remuneration | Remuneration policy and outcomes | Annual |
| **CAE (DIS55)** — Cryptoasset exposures | Exposures, capital and liquidity treatment of cryptoassets by group; added 17 July 2024, effective 1 January 2026 | Semiannual |

The standard itself states the **linkages that must hold**
between templates — the machine-checkable core that BankProof
reuses. Examples, stated in the KM1 template: KM1 row 1 (CET1)
equals CC1 row 29; KM1 row 4 (total RWA) equals CC1 row 60 and
OV1 row 29; KM1 row 4a (pre-floor RWA) equals OV1 row 29 minus
the floor adjustment in OV1 row 28; KM1 rows 15–17 (HQLA, net
outflows, LCR) equal LIQ1 rows 21–23; KM1 rows 18–20 equal
LIQ2 rows 14, 33 and 34. A Pillar 3 report whose templates
fail these equalities is internally inconsistent — no audit
needed to see it.

Two KM1 features matter for BankProof's design. First, the
**pre-floor rows** (4a, 5b, 6b, 7b): since the January 2023
update, banks disclose capital ratios both *with* and
*without* the 72.5% output floor, so the floor's bite is
visible instead of hidden inside a single ratio. Second, the
**fully-loaded ECL rows** (1a, 2a, 3a, 5a, 6a, 7a, 14a):
banks applying a transitional arrangement for expected-credit-
loss accounting must show what capital and leverage would be
without the transition. The Brazilian implementation uses
exactly this mechanism for the IFRS 9 transition (see §3.4.2).

### 3.4.2 The Brazilian implementation — Resolução BCB nº 54/2020

Brazil implements Pillar 3 through **Resolução BCB nº 54, de
16 de dezembro de 2020** (DOU 17 December 2020), which
requires the institutions in scope to publish a *Relatório de
Pilar 3* covering risk management, RWA and Patrimônio de
Referência (PR) — Brazil's regulatory capital (Capital
Principal + Nível I + Nível II, per Resolução CMN nº 4.955/2021).

**Scope (proportionality).** The report is required of
institutions in Segments **S1–S4** of the prudential
segmentation (Resolução CMN nº 4.553/2017); S5 institutions
are out of scope. The set of tables each institution must
publish depends on its segment and on which risks apply to it
— e.g. a BNDES report notes that the GSIB1, LIQ1, LIQ2, MRB,
MR2, MR3 and MR4 tables do not apply to it as an S2
institution. Conglomerates classified as **Tipo 3** were
brought into scope by Resolução BCB nº 265/2022. The duty to
maintain a disclosure policy comes from art. 56 of Resolução
CMN nº 4.557/2017.

**Frequencies in Brazil** (as published in current reports;
the resolution itself fixes them per table):

| Frequency | Tables (examples from published reports) |
|---|---|
| Quarterly | KM1, OV1, MR1, OPD (derivatives by market-risk factor), LR2 |
| Semiannual | CC1, CC2, CCA, LR1, CR1, CR2, CCYB1 (geographical distribution for the countercyclical buffer) |
| Annual | OVA, LIQA, CRA, CRB, CCRA, SECA, MRA, IRRBBA, IRRBB1, OR1, OR2, OR3, REM |

Sources for this table: UBS Brasil Pilar III 3T25; BNDES
Relatório de Pilar 3, 4th quarter 2022; Banco Safra Relatório
de Gerenciamento de Riscos — Pilar 3, December 2025; Banco
Daycoval, March 2026. In practice every large Brazilian bank
publishes its Pilar 3 report quarterly on its investor-relations
site, with the semiannual and annual tables added in the
corresponding quarters.

**Amendments since 2020** (the tables are republished by the
BCB as Instruções Normativas; the current set is posted at
`bcb.gov.br/estabilidadefinanceira/regulacao_prudencial_normas`):

- **Resolução BCB nº 265/2022** — Tipo 3 conglomerates in
  scope; tables updated by IN BCB nº 253/2022.
- **Resolução BCB nº 306/2023** (in force 1 July 2023) — new
  disclosure themes: comparison of standardised vs internal-
  models RWA, linked assets, and IRB credit-risk calculation.
- **IN BCB nº 385/2023** — wholesale table update after the
  consolidation of the prudential framework into new resolution
  numbers (references in the tables had become stale), and
  alignment with the new standardised credit-risk RWA
  (Resolução BCB nº 229/2022, in force 1 July 2023).
- **IN BCB nº 425/2023** — added the IRB tables CRE, CR6, CR7
  and CR8; it also *suspended* the open-data publication of
  Pillar 3 (see §3.4.3).
- **IN BCB nº 532/2024** (from 1 December 2024) — added CMS1
  and CMS2 (standardised vs modelled RWA comparison); OV1, MR1
  and MR2 gained the RWADRC (default-risk charge) and RWACVA
  (CVA risk) components of market-risk RWA.
- **Resolução BCB nº 356/2023** — new standardised operational-
  risk capital requirement (RWAOPAD), in force January 2025,
  replacing the three previous approaches (BIA, ASA, ASA2) with
  a single Business-Indicator method plus an internal-loss
  multiplier (ILM) for S1/S2, phased in gradually for S3 until
  2030. The BCB estimated the change would raise the aggregate
  capital requirement of the system by about **R$ 34 billion**
  (Matera, 2025, reporting the BCB estimate).
- **Resolução CMN nº 5.222/2025 and Resolução BCB nº 477/2025**
  (30 May 2025; risk-management duties from 1 September 2025)
  — LCR must also be calculated on a **subconsolidated** basis
  (the "subconglomerado prudencial", created by Resolução CMN
  nº 5.221/2025) from 1 July 2026, initially for S1, with timely
  intra-group liquidity transfer required; the package follows
  IMF/World Bank FSAP (2017–2018) recommendations. From
  1 January 2027, Resolução CMN nº 5.296/2026 extends the
  minimum-LCR requirement from S1 to S2 institutions.
- **Resolução CMN nº 5.223/2025** (30 May 2025) — minimum
  **leverage ratio of 3%** on a consolidated basis for S1/S2
  institutions, phased in at 2% (July–December 2026), 2.5%
  (2027) and 3% (from January 2028); 2.25% on an individual
  basis, measured on Capital Principal. The BCB's companion
  resolution (Voto 67/2025–BCB) sets the same requirement for
  Tipo 3 institutions and replaces Circular nº 3.748/2015 as
  the leverage-ratio methodology.
- **IFRS 9 transition (Resolução CMN nº 5.199/2024 and
  Resolução BCB nº 448/2024)** — the expected-loss accounting
  standard in force since 1 January 2025; its impact on
  regulatory capital is phased back in over 2025–2028, and the
  KM1 "fully loaded" rows (1a, 2a, 3a, 4b) show the figures
  without the transition, exactly as Basel's DIS requires. This
  is visible in published reports — e.g. J.P. Morgan Brasil's
  Pilar 3 report of 30 June 2026 shows both the reported and
  the fully-loaded CET1.

**Not yet adopted in Brazil.** The Basel cryptoasset
disclosure chapter DIS55 (effective 1 January 2026
internationally) has no Brazilian Pillar 3 table yet. The BCB
opened **Consulta Pública nº 126/2025** (29 October 2025,
contributions until 30 January 2026) proposing the Basel
SCO60 prudential treatment — four subgroups (1A tokenised
traditional assets, 1B stabilised stablecoins, 2A hedgeable,
2B other unbacked cryptoassets), a 1,250% risk weight for
Group 2B, and a 1% of Tier 1 cap on total Group 2 exposure —
with a transitional rule proposed from 1 July 2026 and full
effect from 1 January 2027. As of 26 November 2026 the final
rule had not been published (Vault Capital, 2026).

### 3.4.3 Pillar 3 as open data — the DASFN catalogue

Pillar 3 in Brazil is not only a PDF. Resolução BCB nº 54/2020,
art. 23 §3, requires the information in the report to be made
available **as open data**; each institution publishes its
tables through the BCB's *Dados Abertos das Instituições do
SFN* (DASFN) framework, and the BCB's open-data portal
indexes them per institution as the datasets **"Tabelas do
Relatório de Pilar 3 (v1)"** and **"(v2)"**, with a published
OpenAPI specification (v1.2.0 and v2.0.0/2.0.1). The catalogue
is queryable through the BCB Olinda API (`DASFN`, resource
`pilar3`).

Two caveats, both verified: the open-data duty was **suspended
from 29 November 2023** by IN BCB nº 425/2023, and the
suspension was **revoked by IN BCB nº 650, de 19 de agosto de
2025** — so open-data publication is required again. And the
DASFN catalogue lists the *URLs each institution declares*;
whether every institution's endpoint is live and current is a
data-quality question, not settled by the catalogue's existence.
A BankProof deployment should treat the DASFN Pilar 3 feed as
its first ingestion source and log coverage gaps.

### 3.4.4 What this means for BankProof (project readings)

- **The template set is the proof's input schema.** KM1 + OV1
  + CC1 + CC2 + LR2 + LIQ1/LIQ2 already define, in fixed
  format, every number a solvency proof needs at the top
  level: capital, RWA by risk type, leverage exposure, HQLA
  and outflows. BankProof does not need to invent a disclosure
  format; it needs to (a) ingest these tables, (b) check the
  DIS linkages between them, and (c) raise the frequency from
  quarterly to daily.
- **The linkages are free consistency checks.** KM1↔CC1↔OV1↔
  LIQ equalities are stated in the standard itself. A daily
  BankProof feed that re-checks them on every publication
  catches restatements and template errors that a human reader
  never would — and the IFRS 9 "fully loaded" rows show the
  standard already accepts publishing *two* versions of the
  same ratio (with/without transition), which is the precedent
  for publishing a proof alongside the reported figure.
- **The gap is frequency and granularity, not existence.**
  Brazil already publishes standardised, machine-readable
  Pillar 3 tables. What it does not publish is (i) anything
  between quarter-ends — the SVB lesson is that a bank can
  lose its capital in days — and (ii) the liability stock
  itself: KM1/OV1 disclose aggregates, never the per-deposit
  commitments a Merkle proof of liabilities would commit to.
  That is exactly the two gaps BankProof fills.
- **The output floor is now visible.** CMS1/CMS2 (in force
  since 1 December 2024) and the KM1 pre-floor rows mean the
  market can see how much of a bank's reported ratio depends
  on internal models. A BankProof deployment should surface
  the pre-floor ratio next to the reported one, and flag any
  institution whose ratio depends heavily on the floor.
- **Watch the 2026–2027 pipeline.** The leverage-ratio
  phase-in (2% → 3% by January 2028), the subconsolidated LCR
  (July 2026), the LCR extension to S2 (January 2027) and the
  cryptoasset framework (proposed January 2027) all change
  what KM1 must show. A BankProof deployment must version its
  template parser against the IN BCB table updates, not hard-
  code the 2025 set.

### 3.4.5 Sources for §3.4

- Bank for International Settlements, Basel Committee on
  Banking Supervision, *Basel Framework — DIS, Disclosure
  requirements*, version effective 1 January 2026 (next version
  1 January 2027), read directly at bis.org, 7 December 2026.
  DIS10 (scope, frequency, timing), DIS20 (KM1, KM2, OVA,
  OV1), DIS55 (cryptoasset exposures, added 17 July 2024).
- Basel Committee, *Pillar 3 disclosure requirements — updated
  framework*, January 2022 (consolidated DIS standard); January
  2023 update adding pre-floor KM1/OV1 rows and the output-floor
  disclosure.
- Banco Central do Brasil, Resolução BCB nº 54, de 16 de
  dezembro de 2020 (DOU 17 December 2020); Resolução BCB
  nº 265, de 25 de novembro de 2022; Resolução BCB nº 306, de
  2023; Instrução Normativa BCB nº 385, de 30 de maio de 2023;
  Instrução Normativa BCB nº 425, de 29 de novembro de 2023;
  Instrução Normativa BCB nº 532, de 24 de outubro de 2024;
  Instrução Normativa BCB nº 650, de 19 de agosto de 2025.
- Banco Central do Brasil, Resolução BCB nº 229, de 12 de maio
  de 2022 (RWACPAD); Resolução BCB nº 356, de 28 de novembro
  de 2023 (RWAOPAD); Resolução BCB nº 448, de 23 de dezembro
  de 2024 (IFRS 9 transition).
- Conselho Monetário Nacional, Resolução nº 4.553, de 30 de
  janeiro de 2017 (segmentation S1–S5); Resolução nº 4.557, de
  23 de fevereiro de 2017, art. 56 (disclosure policy);
  Resolução nº 4.955, de 21 de outubro de 2021 (PR);
  Resolução nº 5.199, de 23 de dezembro de 2024 (IFRS 9);
  Resolução nº 5.221, de 30 de maio de 2025 (subconglomerado
  prudencial); Resolução nº 5.222, de 30 de maio de 2025 (LCR
  subconsolidated); Resolução nº 5.223, de 30 de maio de 2025
  (leverage ratio); Resolução nº 5.296, de 23 de abril de 2026
  (LCR extended to S2 from 1 January 2027).
- Banco Central do Brasil, Voto 67/2025–BCB, 29 May 2025
  (leverage-ratio methodology, Tipo 3); Voto 79/2026–BCB,
  23 June 2026 (LCR reporting, subconglomerado); Voto
  223/2024–BCB, 12 December 2024 (amendments to Res. BCB 54).
- Banco Central do Brasil, Consulta Pública nº 126/2025, 29
  October 2025 (prudential treatment of cryptoasset
  exposures); final rule not published as of 26 November 2026
  (Vault Capital, "Basileia e cripto", 2026).
- Published Pillar 3 reports consulted: UBS Brasil, Pilar III
  3T25; BNDES, Relatório de Pilar 3, 4th quarter 2022; Banco
  Safra, Relatório de Gerenciamento de Riscos — Pilar 3,
  December 2025; Banco Daycoval, March 2026; J.P. Morgan
  Brasil, Relatório de Gerenciamento de Riscos (Pilar III),
  30 June 2026; Banco Cooperativo Sicredi, Relatório de Pilar 3,
  1st quarter 2026.
- Banco Central do Brasil, Portal de Dados Abertos, datasets
  "Tabelas do Relatório de Pilar 3 (v1)" and "(v2)" (DASFN,
  API `pilar3`); specifications at
  `bcb.gov.br/htms/dasfn/pilar3/1.2.0/redoc.html` and
  `.../pilar3/2.0.0/redoc.html`.
- Matera (2025), "Prepare-se para o novo requerimento de
  capital para Risco Operacional" — BCB estimate of ~R$ 34bn
  aggregate impact of Resolução BCB nº 356/2023 (secondary
  source for the estimate only).

> Research log: `docs/research/2026-12-07-round-05.md`.

## 3.5 Large exposures and concentration

Basel large-exposure limit: exposure to a single counterparty (or
connected group) ≤ **25% of Tier 1 capital** (15% for G-SIB to
G-SIB). The proof checks the largest exposures against this cap
from the published (anonymised where required) exposure list.

## 3.6 Checklist for a deployment

A deployment claiming "Basel-verified by BankProof" must publish:

- [ ] Which Basel version and national implementation apply
- [ ] Applicable CET1/Tier 1/Total/leverage minima *including buffers*
- [ ] Risk weights per asset class, and whether standardised or IRB
- [ ] LCR/NSFR assumptions (run-off rates, haircuts, ASF/RSF factors)
- [ ] Pillar 2 add-ons, if any
- [ ] Reporting currency, timestamp, and data sources
- [ ] Pillar 3 templates published (KM1/OV1 quarterly at minimum)
  and the DIS linkages between them verified (KM1↔CC1↔OV1↔LIQ)
- [ ] Pre-floor ratios disclosed next to reported ratios
  (KM1 rows 4a/5b/6b/7b; CMS1/CMS2 where applicable)
- [ ] Pillar 3 tables available as open data (DASFN) in the
  current BCB table version, not only as PDF
