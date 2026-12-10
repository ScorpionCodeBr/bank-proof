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
- **IN BCB nº 709/2026** (12 February 2026, DOU 24 February
  2026) — amends IN BCB nº 385/2023: changes the definition
  of "Colunas" in table OR2 and the definition of "Linha 1" in
  table OR3 (operational-risk disclosure). A small 2026 table
  update; no new template was added.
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
rule had not been published and the transitional rule had not
become a norm (Vault Capital, 2026); no final rule was found
in this round's searches as of 8 December 2026, and none was
found in round 35 either — the transitional date (1 July
2026) has lapsed without a rule, and the full-effect date
(1 January 2027) is 24 days away with no rule published, so
Brazil is set to enter 2027 with no bank capital rule for
crypto exposures. The
Basel text itself is also unsettled: the Committee agreed in
November 2025 to expedite a review of targeted elements of
SCO60, said on 1 October 2026 it expected an update by the
end of the year, and then said on **3 December 2026** that
the review continues and an update will be provided in the
**first quarter of 2027** (Basel Committee, media release,
3 December 2026, read directly); no further statement had
appeared by 8 December 2026. Do not confuse this
prudential-capital consultation with the separate VASP
authorisation framework (Resolução Conjunta nº 18 and
Resoluções BCB nº 519, 520 and 521, November 2025;
Resolução BCB nº 589, 23 September 2026, barring regulated
institutions from dealing with unauthorised VASPs from
6 November 2026), which governs who may provide cryptoasset
services, not how banks must capitalise crypto exposures.
That framework did advance in 2026: 120 platforms had filed
for authorisation by the 30 October 2026 deadline and none
had been authorised (0 authorised, 119 under review, 1 denied,
per the BCB list consulted 4 December 2026); 25
already-authorised institutions had separately notified the
BCB of virtual-asset activity under art. 22 of Res. BCB 520
— see the correction note in §3.4.6 — and since February 2026
VASPs must report
proof-of-reserves and staking information under IN BCB
nº 713 — proof of reserves arrived first through the conduct
door, while the capital rule is still missing.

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
Coverage check (8 December 2026, via the Olinda API, full
catalogue read): **9,955** declared `pilar3` resources
(round 18 had read only the first two pages of 1,000 and
reported "at least 2,000"), across **247 institutions**, all
with status "Produção", across table versions 1.2.0 (7,269),
2.0.0 (2,476) and **2.0.1 (210 — new since round 18)**. Only
15 institutions had declared entries for 2026-3 (third
quarter 2026) and 46 for 2026-2, so the catalogue lags the
reporting calendar. A delivery spot-check of seven declared
endpoints the same day found three distinct failure modes:
two Sicoob endpoints (Banco Sicoob and Cocred, `mra/v2/2025`)
both answered **HTTP 520** — a host-wide failure, unchanged
since 7 December; an IBM `ova/2022` URL redirected to a
generic IBM marketing page (the declared JSON file is gone);
and a Safra `ccr3/v2/2026-2` URL answered HTTP 200 with an
empty `{}` body. Four endpoints (BRB `km1/v2/2025-2`, Banco do
Brasil and BTG Pactual `ccr3/v2/2026-1`) returned valid JSON
payloads. Retest of the IBM URL on 8 December 2026 (round
35): the declared address now serves the Banco IBM S.A.
institutional page (directors, LGPD, data-protection officer)
as HTML — still no JSON file, and no republication at another
address was found. Retested again on 8 December 2026 (round
45, ~18:37 -03): unchanged — the declared address still
serves the institutional page as HTML, no JSON (third
confirmation). The catalogue proves declarations, not delivery —
and a 200 with an empty body passes any naive availability
check. A BankProof deployment should treat the DASFN Pilar 3
feed as its first ingestion source and log coverage gaps per
institution and per table, with retests.

### 3.4.4 RCAP: how Brazil's implementation was graded

The Basel Committee's Regulatory Consistency Assessment
Programme (RCAP) checks whether a member's domestic rules
match the Basel standards. Brazil has been assessed four
times, and **graded "Compliant" — the highest of the four
grades — in all four**:

| Assessment | Report date | Grade |
|---|---|---|
| Risk-based capital (Basel III) | December 2013 | Compliant |
| Liquidity Coverage Ratio (LCR) | October 2017 | Compliant |
| Net Stable Funding Ratio (NSFR) | March 2019 | Compliant |
| Large exposures framework (LEX) | March 2019 | Compliant |

Sources: Basel Committee, *Implementation of Basel standards
— A report to G20 Leaders on implementation of the Basel III
regulatory reforms* (November 2020), Annex 3, which tabulates
all four grades and dates for Brazil; the individual RCAP
reports on bis.org (LCR report, October 2017; NSFR report and
LEX report, March 2019; the LEX report states the grade
explicitly). A post-RCAP follow-up report (status as of
31 December 2017, published March 2018) records, by
self-report, the rectifications Brazil made to the findings of
the 2013 capital and 2017 LCR assessments; the Committee did
not re-review those self-reported actions. No further RCAP
assessment of Brazil was found in this round's searches — the
four assessments above remain the latest. Note also that the
RCAP grade "materially non-compliant" was renamed
"partially non-compliant" in October 2025; the rename does not
affect Brazil's grades.

**RCAP beyond Brazil (2026).** On 13 October 2026 the
Committee published the first multi-jurisdictional batch of
leverage-ratio RCAPs — Australia, Canada, Japan, Korea,
Switzerland and the United Kingdom: Australia, Japan, Korea
and Switzerland graded Compliant; Canada and the United
Kingdom Largely compliant (Canada's leverage exposure measure
runs derivatives through unmodified SA-CCR; the UK excludes
more central-bank claims than Basel allows). A second batch
(China, EU, Indonesia, US) is expected in the second quarter
of 2027. The Committee's Basel III adoption progress update
of 5 October 2026 (status as of 30 September 2026) records
that three quarters of member jurisdictions have published
rules adopting the final Basel III standards, that
implementation is complete in 47% of jurisdictions, and that
the revised credit-risk and operational-risk standards and the
output floor are effective in around 85% of jurisdictions
(CVA ~70%, revised market risk >40%); implementation is
expected to be nearly complete by the first half of 2027.

**The 2026 G-SIB assessment.** The FSB's 2026 G-SIB list
(25 November 2026, end-2025 data) keeps the same 29 banks as
2025: BNP Paribas moved from bucket 2 to bucket 3 (additional
CET1 buffer 1.5% → 2.0%) and MUFG from bucket 2 to bucket 1
(1.5% → 1.0%); JPMorgan Chase remains alone in bucket 4
(2.5%) and bucket 5 is empty; the new buffers apply from
1 January 2028. The Basel Committee published the denominators,
bank-level indicators, cut-off score and bucket thresholds the
same day. The G-SIB framework itself changed on 16 October
2026 (*Global systemically important banks — revised
assessment framework to address window dressing*): stock
G-SIB indicators must be calculated as averages over the
reporting year rather than year-end values, implemented by
1 January 2030 (best-efforts parallel run from 1 January
2028), and the reporting and disclosure threshold rises from
EUR 200 billion to **EUR 350 billion** of leverage ratio
exposure measure from the end-2026 assessment exercise. Note
a discrepancy in the published texts: the SCO40 version
effective 1 January 2027 carries the EUR 350 billion threshold
(SCO40.32, read directly), but the DIS75 version effective the
same date still states EUR 200 billion in the scope of Template
GSIB1 (read directly, PDF generated 8 December 2026). A
consultation on whether to incorporate the treatment of
cross-border exposures within the European Banking Union into
the G-SIB methodology is open until 14 January 2027.

What RCAP grades do — and do not — mean for BankProof: a
"Compliant" grade says Brazil's *rules on paper* match the
Basel minimum; it says nothing about any individual bank's
capital position, about supervisory effectiveness, or about
the data a bank publishes. That is exactly the gap BankProof
addresses: the rules are compliant, the disclosure templates
exist, but the published numbers are quarterly aggregates.
RCAP validates the framework BankProof plugs into; it does
not substitute for the proof.

**Pipeline 2026–2027 — update of 8 December 2026 (round
35).** The consultation on targeted revisions to the 2008
*Principles for Sound Liquidity Risk Management and
Supervision* was **published on 8 December 2026** (Basel
Committee, consultative document, 38 pp., ISBN
978-92-9279-009-7; comments until **8 March 2027**). It
amends Principles 1, 7, 10, 11 and 12 of chapter LQY10 of
the Consolidated Guidelines: Principle 1 (LQY10.9–10, role
of central-bank liquidity facilities and operational
readiness to access them); Principle 7 (LQY10.73,
concentration of deposits across customer segments, sectors
or product types); Principle 10 (LQY10.105, significant
deposit outflows in the first few days of stress, and the
capacity to monetise assets); Principle 11 (new paragraphs
requiring the contingency funding plan to cover an acute
short-term stress scenario and operational readiness to
access central-bank facilities); Principle 12 (LQY10.138,
barriers to monetisation including the potential impact on
capital; LQY10.139, monetising liquid assets through all
available channels). No changes are proposed to Principles 5
or 14–17. The full text of the 30 November 2026 technical
amendments was read directly in round 35 (4 pp., ISBN
978-92-9279-011-0; comments until 14 January 2027): the
Effective EPE formula (CRE53.13) gains a multiplier of one
year divided by the netting-set maturity, capped at one, so
the formula matches the text for maturities under one year;
the LCR40.11 footnote will trigger a review of the deposit
insurance criteria whenever IADI updates its Core Principles
(last update 2025); the 3% stable-deposit run-off rate is
unchanged. A separate consultation on consequential
amendments for the consolidated guidelines (November 2026,
comments until 21 December 2026) changes DIS only in
cross-references: DIS25/CC1, DIS30/PV1 and DIS40/CRB-A now
cite CAD30, PAP10 and LQY10; no template changes content.
CP 126/2025 still has no final rule as of 8 December 2026,
with the draft's full-effect date (1 January 2027) 24 days
away; the Basel cryptoasset-standard (SCO60) review update
remains promised for Q1 2027. The chapter-by-chapter diff of
the DIS version effective 1 January 2027 was completed in
round 45 (see the update below): the BIS timeline page for
the DIS standard lists 52 items in total, four of them
effective 1 January 2027; DIS75 and SCO40 were verified
directly in round 27.

**Pipeline 2026–2027 — update of 8 December 2026 (round
45).** The G-SIB methodology-review consultation was read in
full (Basel Committee, consultative document, 16 October
2026, 10 pp., ISBN 978-92-9259-994-2; comments until
**14 January 2027**): it would write the Committee's May 2022
agreement into SCO40 as new §§40.30–40.31 — a parallel set of
G-SIB scores for EBU-headquartered banks recognising 66% of
the score reduction from treating intra-EBU exposures as
domestic, with any downward bucket adjustment capped at one
bucket and no effect on G-SIB classification — and update the
GSIB1 disclosure template (DIS75) with the EUR 350 billion
threshold and the parallel-score items; the revisions would
apply with immediate effect once finalised, the methodology
from 2027 on end-2026 data, the corresponding higher loss
absorbency from 1 January 2029. The window-dressing final
standard was also read in full (Basel Committee, 16 October
2026, ISBN 978-92-9259-995-9): at a minimum all banks average
stock G-SIB indicators over quarter-end values in the year;
G-SIBs and near-G-SIBs (prior-year score above 100 bp) use
higher frequencies per Table 1 — daily for OTC-derivatives
notional and on-balance-sheet items containing SFTs and
derivatives, monthly for total exposures, intra-financial-system
assets and liabilities, securities outstanding, assets under
custody and trading/AFS securities, quarterly for
cross-jurisdictional claims and liabilities and Level 3 assets;
flow indicators are unaffected; a transitional period runs
from 1 January 2028 (best-efforts higher-frequency data for
the end-2028 exercise, published 2029, reported alongside
year-end values, supervisors to apply judgement on material
differences), with higher-frequency data required from
1 January 2029 for the assessment published in 2030. The
FSB's 2026 G-SIB list (25 November 2026) was confirmed
against the primary source: 29 banks, the same as 2025; BNP
Paribas bucket 2 → 3 (1.5% → 2.0%), MUFG 2 → 1 (1.5% →
1.0%); JPMorgan Chase sole occupant of bucket 4 (2.5%);
bucket 5 empty; the new buffers apply from 1 January 2028;
next list November 2027. The consolidated guidelines were
finalised on 5 November 2026 without change (the February
2026 consultation drew eight responses); the consultation on
consequential amendments to the Basel Framework stays open
until 21 December 2026. A new Pillar 2 item joined the
pipeline: a consultation on additional IRRBB guidance
(9 November 2026, comments until 9 February 2027) keeps the
15% of Tier 1 outlier test and the six prescribed shock
scenarios, amending SRP31 and rewriting SRP98. CP 126/2025
still has no final rule as of 8 December 2026. The DIS
version effective 1 January 2027 is now fully mapped: the BIS
timeline page for the DIS standard lists 52 items in total,
of which four are effective 1 January 2027 — DIS10
(forthcoming, published 17 July 2024), DIS51 (forthcoming,
CVA risk), DIS75 (forthcoming, macroprudential — the
window-dressing version) and a removed DIS10 version; DIS20,
DIS55 (crypto, current since 1 January 2026) and DIS85
(liquidity, current since 15 December 2019) carry no 2027
version. The DIS75 forthcoming text still needs checking
against the EUR 350 billion threshold: the G-SIB
consultation's Annex 2 writes EUR 350 billion into GSIB1,
but the consultation closes 14 January 2027, after the
effective date. DIS51's 2027 changes are not yet read —
open item for a future round. The IBM Pillar 3 endpoint
(ova/2022) was retested on 8 December 2026 and still serves
the bank's institutional page with no JSON (third
confirmation).

**Pipeline 2026–2027 — update of 9 December 2026 (round
54).** The final standard for **machine-readable Pillar 3
disclosure** — approved 1 October 2026, publication expected
"around the end of the year" (BIS media release, 1 October
2026) — is **still unpublished as of 9 December 2026**:
a live check of the BCBS publications list on 9 December
2026, 03h37–03h41 -03, filtered to December 2026, returns a
single item, the liquidity-principles consultation of
8 December 2026, and a search for "machine-readable Pillar 3"
returns only the December 2025 consultation (d604, ISBN
978-92-9259-913-3, comments closed 30 April 2026 — corrected
in round 64; round 54 recorded 5 March 2026 from a secondary
source). The
publication window is now three weeks from year-end with no
text available; the final standard's scope, formats and
implementation timetable remain unverifiable until it appears.
The **DIS51 forthcoming version effective 1 January 2027
was read in full and compared cell by cell** against the
current version (round 54): §51.1 is identical — same six
items (Tables CVAA, CVAB; Templates CVA1–CVA4), same
frequencies and formats, same MAR50 references — and the
only change in the chapter is in the OV1 linkages for the
basic CVA approaches: CVA1 moves from "[CVA1:3/b] is equal
to [OV1:10/a]" to "[OV1:10/c]", and CVA2 from "[CVA2:3/a]
is equal to [OV1:10/a]" to "[OV1:10/c]"; the SA-CVA
linkages (CVA3 to OV1:10/a, CVA4 to OV1:10/b and /a) are
unchanged. The forthcoming text has been published since
8 November 2023. The DIS 2027 diff is therefore closed
except for DIS75, whose GSIB1 threshold (EUR 200 billion in
the forthcoming text vs EUR 350 billion in SCO40.32 and in
the EBU consultation's Annex 2) can only be settled after
the EBU consultation closes on 14 January 2027. The
liquidity-principles consultation's comment deadline is
confirmed as **8 March 2027** (publication page, read
directly 9 December 2026) — the BCBS list page's "06 Mar
2027" rendering does not govern. CP 126/2025 still has no
final rule as of 9 December 2026, 23 days from its proposed
full-effect date. The IBM Pillar 3 endpoint (ova/2022) was
retested on 9 December 2026 and still serves the bank's
institutional page as HTML with no JSON (fourth
confirmation; HTTP 200, ~162 kB).

**Pipeline 2026–2027 — update of 9 December 2026 (round
64).** The final standard for **machine-readable Pillar 3
disclosure** is **still unpublished as of 9 December 2026**:
a second live check of the BCBS publications list on
9 December 2026, 13h37–13h42 -03, filtered to December 2026,
returns a single item, the liquidity-principles consultation
of 8 December 2026, and a search for "machine-readable Pillar
3" returns only the December 2025 consultation (d604), whose
"Subsequent version" tab is greyed out — no later version is
linked. The list holds 819 items in total. The publication
window is now 22 days from year-end with no text available.
The **d604 comment deadline is corrected to 30 April 2026**:
the d604 page, read live this round, says "The Committee
welcomes comments by 30 April 2026", superseding the 5 March
2026 recorded in round 54 from a secondary source (whether
the deadline was extended or the secondary source erred was
not established). The **"Various technical amendments"
consultation (30 November 2026)** is confirmed on the BCBS
list with comments until **14 January 2027** — CRE53.13
(Effective EPE correction for netting sets under one year)
and LCR40.11 (deposit-insurance criteria reviewed when IADI
updates its Core Principles, latest version 2025). The
**0% risk weight for claims on the Inter-American Investment
Corporation (IDB Invest, CRE20.14)** was published as a
**standard on 30 November 2026**, integrated into the
consolidated Basel Framework — closing the item from the
18 November 2026 media release. The **G-SIB methodology
review consultation (16 October 2026)** is located on the
BCBS list with comments until **14 January 2027**; it is the
consultation carrying the EBU cross-border treatment, so the
DIS75 threshold question (EUR 200 billion in the forthcoming
text vs EUR 350 billion in SCO40.32 and in the consultation's
Annex 2) can only be settled after it closes. The **2026
G-SIB list is an FSB publication, not a BCBS one** (FSB,
25 November 2026, P251126) — which is why the BCBS list
shows no item with that title; the BCBS published the same
day the denominators, thresholds, thirteen indicators and
links to banks' disclosures. The 29 G-SIBs hold EUR 72,477
billion of leverage-ratio exposure, 65.5% of the assessment
sample total. The **SCO60 cryptoasset review has formally
slipped**: BIS media release of 3 December 2026 — "An update
on this work will be provided in the first quarter of 2027",
replacing the end-of-2026 expectation from the October
guidance. The **18 November 2026 meeting media release was
read in full**: the Committee's work programme and strategic
priorities for 2027–28 go to the GHOS for endorsement in
early 2027; information security and third-party dependency
remain the leading supervisory priorities, with digital
channels, cloud and AI raising exposure to cyber attacks,
fraud, technology failures and correlated dependencies; the
RCAP now commences jurisdictional assessments of the
outstanding Basel III standards, the first covering Hong Kong
SAR's revised credit-risk and operational-risk standards.
**Basel III implementation** (progress update of 5 October
2026, position at 30 September 2026): three quarters of the
27 member jurisdictions have published regulations adopting
the full final Basel III package; revised credit risk and
operational risk plus the output floor are effective in
around 85%; almost all jurisdictions have announced banks
must apply Basel III by April 2027 or earlier. CP 126/2025
still has no final rule as of 9 December 2026, 22 days from
its proposed full-effect date, with no source newer than
26 November 2026. The IBM Pillar 3 endpoint (ova/2022) was
retested on 9 December 2026 and still serves the bank's
institutional page as HTML with no JSON (fifth confirmation;
HTTP 200, 312,765 bytes — the page is live and its size
changes; the absence of JSON does not).

**Pipeline 2026–2027 — update of 9 December 2026 (round
74).** The final standard for **machine-readable Pillar 3
disclosure** is **still unpublished as of 9 December 2026**:
a third live check of the BCBS publications list on
9 December 2026, 22h37–22h42 -03, filtered to December 2026,
returns a single item, the liquidity-principles consultation
of 8 December 2026, and a search for "Machine-readable"
returns only the December 2025 consultation (d604). The list
still holds 819 items in total. The publication window is now
21 days from year-end with no text available. **The d604
comment deadline is now disputed:** the re-check finds the
d604 HTML page shows no deadline date at all (no "April"
string on the page), while the related media release of
5 December 2025 says "Comments on the proposals are requested
by 5 March 2026" — the 5 March 2026 recorded in round 54.
The "30 April 2026" recorded in round 64 from a live read of
the page could not be re-confirmed on the page; whether it
appears in the 52-page consultation PDF was not checked (no
download). The deadline is therefore recorded as disputed
until the PDF is read. The most recent BCBS media release is
now **8 December 2026** (announcing the targeted liquidity
review); the **liquidity consultation's comment deadline of
8 March 2027 is confirmed a third time**, this round from the
media release itself, which states the four themes of the
review: short-term acute liquidity shocks; the role of central
bank liquidity facilities; operational readiness to access
them; and banks' capacity to monetise assets. **Resolução BCB
nº 609, de 25 de novembro de 2026** — a BCB prudential rule
missed by rounds 54 and 64 — amends Res. BCB nº 229/2022 on
the prudential treatment of exposures to FIDCs, securitisation
and structured credit, effective **1 July 2027**: single-tranche
FIDCs are equated to securitisation securities for due
diligence and underlying-asset assessment (art. 16 §2);
underlying assets must be continuously identified "as if
originated by the institution" (art. 19 §4); if the necessary
information is unknown for more than 5% of the nominal value
of the underlying assets, the exposure takes the treatment of
art. 62, I of Res. BCB 229/2022 (art. 19 §5); commitments to
acquire or originate present or future assets, including fund
quotas, count as exposures, with a 10% credit conversion factor
in certain cases. It is part of a coordinated 25 November 2026
package against household over-indebtedness (Res. CMN 5.349
and 5.350; Res. BCB 608 and 610; Res. Conjunta 22).
**Resolução BCB nº 589 is dated 23 September 2026** (DOU
25 September 2026, Seção 1, p. 84) — corrected in this round
in §3.4.2 and §3.4.6; the 22 September date was that of Voto
108/2026. CP 126/2025 still has no final rule as of
9 December 2026, 22 days from its proposed full-effect date,
with no source newer than 26 November 2026. The SPSAV
tracker is unchanged: 120 requests (119 under review,
1 denied, 0 authorised), art. 22 list at 25; the BCB list
page still carries "Última atualização: 06/11/2026".
Res. BCB 613 (3 December 2026, SPB infrastructures, adjacent)
gives authorised institutions until 31 March 2027 to adapt
and followed a public consultation with 87 contributions.
The IBM Pillar 3 endpoint (ova/2022) was retested on
9 December 2026 and still serves the bank's institutional
page as HTML with no JSON (sixth confirmation; HTTP 200,
312,801 bytes). Countdowns unchanged: consequential
amendments close 21 December 2026; technical amendments
(CCR/LCR) and the G-SIB methodology review close
14 January 2027; IRRBB Pillar 2 closes 9 February 2027;
liquidity closes 8 March 2027.

### 3.4.5 What this means for BankProof (project readings)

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
- **Averaging is the regulator's answer to the snapshot
  problem — and it stops at G-SIB indicators.** The 16 October
  2026 window-dressing standard makes the Committee say out
  loud what BankProof's thesis assumes: year-end values
  understate systemic importance because banks temporarily
  lower indicators around reference dates. The fix is
  averaging over the year, with daily frequency for the most
  gameable items (OTC-derivatives notional, SFT/derivative
  balance-sheet items). But the fix applies only to the stock
  G-SIB indicators, only from the 2029 reporting year, and
  only to the largest banks. Every other Pillar 3 number —
  KM1, OV1, LIQ1 — is still a quarter-end snapshot. BankProof's
  daily proof is the generalisation of this fix to all templates
  and all banks.
- **Supervisory judgement is now written into the score.** The
  EBU consultation would codify a 66% parallel-score adjustment
  into SCO40. A BankProof deployment must treat such judgement
  overlays as first-class inputs — published, versioned and
  attributable — because a score that depends on an unpublished
  judgement is not reproducible from the disclosure alone.
- **Machine-readable is now the Committee's own direction —
  but the text is not out yet.** The final standard for
  machine-readable Pillar 3 disclosure was approved on
  1 October 2026 and is still unpublished on 9 December 2026.
  BankProof's ingestion design should therefore track the final
  text the moment it appears — its formats (the December 2025
  consultation weighed JSON, CSV, XBRL and SDMX) and its
  implementation timetable decide whether BankProof can consume
  disclosures natively or must keep parsing PDFs. The DIS51
  2027 read carries the same lesson at smaller scale: the only
  change in the chapter is a column letter in two OV1 linkages
  (OV1:10/a → /c for the BA-CVA templates). A parser must
  version its mappings per Basel chapter *and* per column —
  hard-coding "OV1:10/a is the CVA RWA" reads the wrong
  approach's figure in the 2027 version.
- **Watch the 2026–2027 pipeline.** The leverage-ratio
  phase-in (2% → 3% by January 2028), the subconsolidated LCR
  (July 2026), the LCR extension to S2 (January 2027) and the
  cryptoasset framework (proposed January 2027, now with no
  final rule and the Basel review update slipped to Q1 2027)
  all change what KM1 must show. The DIS version effective
  1 January 2027 carries the G-SIB window-dressing package
  (Basel Committee, 16 October 2026): stock G-SIB indicators
  averaged over the year by 1 January 2030 and the
  reporting/disclosure threshold raised to EUR 350 billion
  from the end-2026 exercise — but the DIS75 template text
  itself still reads EUR 200 billion, so a parser must
  reconcile chapters rather than trust one. Brazil has no
  G-SIB, so the direct effect on Brazilian templates is
  limited, but DIS75 also carries the CCyB1
  countercyclical-buffer template. Two consultations close
  on 14 January 2027 (technical amendments to CCR and LCR,
  published 30 November 2026; G-SIB treatment of
  cross-border exposures within the European Banking Union),
  and a consultation on targeted revisions to the 2008
  *Principles for Sound Liquidity Risk Management and
  Supervision* was published on 8 December 2026 (38 pp.;
  Principles 1, 7, 10, 11 and 12 of LQY10; comments until
  8 March 2027). A BankProof deployment
  must version its template parser against the IN BCB table
  updates, not hard-code the 2025 set — and version it per
  Basel chapter, with cross-chapter reconciliation.
- **A formal slip cascades.** The SCO60 update is the first
  pipeline clock to slip *in writing*: the Committee said in
  October that an update would come by the end of 2026, and
  on 3 December 2026 it said the first quarter of 2027. The
  BCB's CP 126 mirrors SCO60, so the international delay is a
  ready-made justification for a national one — a proof design
  that promises the revised crypto treatment on 1 January 2027
  is building on a date, not a rule. The same lesson applies
  to metadata: round 54 recorded the d604 comment deadline as
  5 March 2026 from a secondary source, round 64 recorded
  30 April 2026 from a live read of the official page, and
  round 74 re-checked the page live and found no deadline date
  on it at all — while the related media release says
  5 March 2026. Consultation metadata (deadlines, series,
  status) changes without notice, secondary sources freeze the
  first version, and even a live read can fail to reproduce —
  BankProof must read the publication page, and when the page
  and the release disagree, the underlying document (here the
  52-page consultation PDF) before it asserts a date.
- **Look-through is now a BCB rule, not just a Basel idea.**
  Res. BCB 609 (25 November 2026, effective 1 July 2027)
  requires a bank investing in FIDC quotas or securitisation
  to know the underlying assets "as if originated by the
  institution" — and punishes opacity (more than 5% unknown)
  with the harshest treatment in Res. BCB 229/2022. That is
  the same principle BankProof applies to liabilities: a proof
  that stops at the fund or the aggregate is not a proof. The
  rule also shows the BCB moving first on securitisation
  transparency while the crypto capital rule (CP 126) still
  has no final text — national implementation does not wait
  for the international clock on every front.
- **The G-SIB list is a yearly snapshot with fourteen months
  of latency.** The 2026 list scores banks on end-2025 data,
  was published in November 2026 and takes effect in January
  2028. BNP Paribas moved up a bucket for activity that
  happened a year ago. A daily proof of liabilities does not
  change anyone's bucket; it changes the fact that the market
  only learns about systemic risk a year late.

### 3.4.6 Sources for §3.4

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
- Basel Committee, *Global systemically important banks —
  revised assessment framework to address window dressing*,
  16 October 2026 (reporting/disclosure threshold EUR 200bn
  → EUR 350bn from 1 January 2027; averaging of stock
  indicators by 1 January 2030; parallel run from 1 January
  2028). SCO40 version effective 1 January 2027 (threshold
  in SCO40.32, read directly) and DIS75 version effective
  1 January 2027 (GSIB1 scope still EUR 200bn, read directly,
  PDF generated 8 December 2026) — discrepancy recorded in
  §3.4.4. Full text read directly in round 45 (ISBN
  978-92-9259-995-9): Table 1 averaging frequencies (daily for
  OTC-derivatives notional and SFT/derivative balance-sheet
  items; monthly for total exposures, intra-financial-system
  assets and liabilities, securities outstanding, assets under
  custody, trading/AFS securities; quarterly for
  cross-jurisdictional claims and liabilities and Level 3
  assets; flows unaffected); near-G-SIBs defined as prior-year
  score above 100 bp; transitional best-efforts period from
  1 January 2028; higher-frequency data from 1 January 2029
  for the 2030 exercise. Consultation on cross-border exposures
  within the European Banking Union open until 14 January 2027.
- Basel Committee, *Global systemically important banks —
  methodology review*, consultative document, 16 October 2026
  (10 pp., ISBN 978-92-9259-994-2; comments until 14 January
  2027) — read directly, round 45. EBU parallel scores
  (66% recognition, one-bucket cap), SCO40 §§40.30–40.31,
  GSIB1 template (DIS75) with EUR 350 billion threshold;
  applies from 2027 on end-2026 data, HLA from 1 January 2029.
- Financial Stability Board, *2026 List of Global Systemically
  Important Banks (G-SIBs)*, 25 November 2026 (29 banks;
  BNP Paribas bucket 2 → 3, MUFG 2 → 1; buffers from
  1 January 2028); Basel Committee, 2026 G-SIB assessment
  denominators and bank-level indicators, same day. List
  confirmed against the primary source (fsb.org, P251126.pdf)
  in round 45: JPMorgan Chase sole occupant of bucket 4 (2.5%),
  bucket 5 empty, next list November 2027. **Update (round
  64):** the list is an FSB publication, not a BCBS one — the
  BCBS publications list carries no item with that title
  (live check, 9 December 2026). Aggregate figures (The Global
  Banker, 30 November 2026, secondary): the 29 G-SIBs hold
  EUR 72,477 billion of leverage-ratio exposure, 65.5% of the
  total for the 77 banks in the assessment sample.
- Basel Committee, *Consolidated guidelines and sound
  practices*, finalised 5 November 2026 without change after
  consultation (February 2026 consultation drew eight
  responses); consultation on *Consequential amendments to the
  Basel Framework for the consolidated guidelines* open until
  21 December 2026 — finalisation date and response count per
  RegReportingDesk (secondary), November 2026; the
  consultative document's introduction states the finalisation
  without change.
- Basel Committee, *Interest rate risk in the banking book:
  additional Pillar 2 guidance*, consultative document,
  9 November 2026 (comments until 9 February 2027) — via
  secondary summary (RegReportingDesk, November 2026): keeps
  the 15% of Tier 1 outlier test and the six prescribed shock
  scenarios; amends SRP31, rewrites SRP98 (which may move to
  MIR20 of the consolidated guidelines depending on the
  consequential-amendments consultation).
- Bank for International Settlements, Basel Framework timeline
  page for the DIS standard, read via browser 8 December 2026
  (round 45): 52 items in total; four effective 1 January 2027
  (DIS10 forthcoming, DIS51 forthcoming, DIS75 forthcoming,
  one removed DIS10 version); DIS20, DIS55 and DIS85 carry no
  2027 version. **Update (round 54):** the DIS51 forthcoming
  version (effective 1 January 2027, published 8 November 2023)
  was read in full and compared cell by cell with the current
  version (effective 1 January 2023, last update 27 March
  2020): §51.1 identical (CVAA, CVA1–CVA4, CVAB; same
  frequencies and formats); the only change is the OV1 linkage
  for BA-CVA templates (CVA1: OV1:10/a → /c; CVA2: OV1:10/a →
  /c), SA-CVA linkages unchanged. The DIS 2027 diff is now
  closed except for DIS75 (threshold discrepancy pending the
  EBU consultation, comments until 14 January 2027).
- Basel Committee, consultative document, *Machine-readable
  Pillar 3 disclosure*, December 2025 (d604, ISBN
  978-92-9259-913-3; comments until 30 April 2026 — as
  recorded in round 64 from a live read of the d604 page;
  round 54 recorded 5 March 2026 from a secondary source).
  **Disputed (round 74):** a live re-check of the d604 HTML
  page on 9 December 2026, 22h37–22h42 -03, finds no deadline
  date on the page (no "April" string), while the related
  media release of 5 December 2025 says comments were
  requested by 5 March 2026; whether "30 April 2026" appears
  in the 52-page consultation PDF was not checked. Do not
  cite either date as settled until the PDF is read. Media
  release, *Basel Committee meets to advance supervisory and
  regulatory initiatives*, 1 October 2026 (final standard
  approved; "will be published around the end of the year").
  **Not published as of 9 December 2026** — live check of the
  BCBS publications list, 9 December 2026, 22h37–22h42 -03
  (round 74, third check; rounds 54 and 64 agree): December
  2026 filter returns only the liquidity-principles
  consultation (8 December 2026); no final machine-readable
  standard listed; list total still 819 items. Old BCBS
  publication URLs (`/bcbs/publ/`) now return "Page not
  found"; the current list is
  `bis.org/committees/bcbs/publications`.
- Basel Committee, consultative document, *Liquidity —
  Targeted review of the Principles for Sound Liquidity Risk
  Management and Supervision*, 8 December 2026 (ISBN
  978-92-9279-009-7); comments until **8 March 2027** —
  deadline confirmed on the publication page, read directly
  9 December 2026 (round 54), and in the media release of the
  same day, read directly 9 December 2026 (round 74), which
  states the four themes (short-term acute liquidity shocks;
  role of central-bank liquidity facilities; operational
  readiness to access them; banks' capacity to monetise
  assets); the BCBS list page renders "06 Mar 2027", which
  does not govern.
- Basel Committee, media release, *Basel Committee discusses
  risks and vulnerabilities faced by global banking system*,
  18 November 2026 (liquidity-principles consultation promised
  for December 2026 — published 8 December 2026, see below;
  CCR/LCR technical-amendments consultation promised for
  November 2026 — published 30 November 2026, comments until
  14 January 2027; SCO60 review continues — update now promised
  for Q1 2027 per the 3 December 2026 release; work programme
  2027–2028 to GHOS in early 2027). Read in full, round 64:
  information security and third-party dependency remain the
  leading supervisory priorities; RCAP commences jurisdictional
  assessments of the outstanding Basel III standards, first
  Hong Kong SAR (revised credit risk and operational risk);
  0% risk weight for claims on IDB Invest (CRE20.14).
- Basel Committee, media release, *Basel Committee review of
  prudential standard for banks' cryptoasset exposures*,
  3 December 2026 — read directly, round 64: the review of
  targeted elements of SCO60 continues; "An update on this work
  will be provided in the first quarter of 2027."
- Basel Committee, *Risk weight for the Inter-American
  Investment Corporation*, standard, 30 November 2026 —
  0% risk weight for claims on IDB Invest, integrated into the
  consolidated Basel Framework; confirmed on the BCBS
  publications list, live check 9 December 2026 (round 64).
- Basel Committee, media release, *Basel III applicable in
  almost all member jurisdictions by 2027*, 5 October 2026
  (progress update, position at 30 September 2026): three
  quarters of the 27 member jurisdictions have published
  regulations adopting the full final Basel III package;
  revised credit risk and operational risk plus the output floor
  effective in around 85%; almost all jurisdictions have
  announced banks must apply Basel III by April 2027 or
  earlier. Dashboard figures (implementation completed in 47%
  of jurisdictions; CVA in nearly 70%; revised market risk in
  more than 40%) via secondary reporting (RegReportingDesk,
  GOWISE Academy) — not read directly on the dashboard.
- Basel Committee, consultative document, *Principles for
  Sound Liquidity Risk Management and Supervision*,
  8 December 2026 (38 pp., ISBN 978-92-9279-009-7; comments
  until 8 March 2027) — read directly, round 35. Amends
  Principles 1, 7, 10, 11 and 12 of LQY10 (short-term acute
  liquidity shocks; central-bank liquidity facilities and
  operational readiness; asset monetisation); no changes to
  Principles 5 or 14–17. Media release of the same day, read
  directly.
- Basel Committee, consultation, *Various technical
  amendments*, 30 November 2026 (effective-EPE correction,
  CRE53.13 — multiplier of one year over netting-set
  maturity, capped at one; LCR footnote on the 3% stable-deposit
  run-off rate tied to IADI Core Principles updates; comments
  until 14 January 2027) — full text read directly in round 35
  (4 pp., ISBN 978-92-9279-011-0); round 27 had recorded it
  from concordant summaries only.
- Basel Committee, consultation, *Consequential amendments to
  the Basel Framework for the consolidated guidelines*,
  November 2026 (ISBN 978-92-9279-003-5; comments until
  21 December 2026) — read directly, round 35. DIS changes are
  cross-references only (DIS25/CC1, DIS30/PV1, DIS40/CRB-A
  citing CAD30, PAP10, LQY10); Annex 2 migrates the
  "Application guidance" chapters (CAP99, CRE99, LCR99, NSF99,
  MAR99, SRP98, SRP99) to the consolidated guidelines.
- Basel Committee, Regulatory Consistency Assessment
  Programme, leverage-ratio assessments, 13 October 2026
  (Australia, Japan, Korea, Switzerland: Compliant; Canada,
  United Kingdom: Largely compliant; next batch Q2 2027);
  *Basel III adoption progress summary (September 2026)*,
  5 October 2026 (three quarters of jurisdictions published
  final Basel III rules; 47% fully implemented).
- Basel Committee, Regulatory Consistency Assessment
  Programme: *Assessment of Basel III risk-based capital
  regulations — Brazil*, December 2013; *Assessment of Basel
  III LCR regulations — Brazil*, October 2017; *Assessment of
  the Basel Committee's NSFR regulations — Brazil*, March 2019;
  *Assessment of the Basel Committee's large exposures
  framework — Brazil*, March 2019 (grade "Compliant" stated
  explicitly); *Post-RCAP follow-up report: Brazil*, March
  2018 (status as of 31 December 2017, self-reported
  rectifications). Grades tabulated in Basel Committee,
  *Implementation of Basel standards — A report to G20 Leaders
  on implementation of the Basel III regulatory reforms*,
  November 2020, Annex 3.
- Basel Committee, media release, *Basel Committee review of
  prudential standard for banks' cryptoasset exposures*,
  3 December 2026, read directly at bis.org, 7 December 2026:
  "An update on this work will be provided in the first
  quarter of 2027." (Prior statement, 1 October 2026, had
  expected an update by the end of 2026.)
- Banco Central do Brasil, Resolução BCB nº 54, de 16 de
  dezembro de 2020 (DOU 17 December 2020); Resolução BCB
  nº 265, de 25 de novembro de 2022; Resolução BCB nº 306, de
  2023; Instrução Normativa BCB nº 385, de 30 de maio de 2023;
  Instrução Normativa BCB nº 425, de 29 de novembro de 2023;
  Instrução Normativa BCB nº 532, de 24 de outubro de 2024;
  Instrução Normativa BCB nº 650, de 19 de agosto de 2025;
  Instrução Normativa BCB nº 709, de 12 de fevereiro de 2026
  (DOU 24 February 2026; OR2/OR3 definitions).
- Banco Central do Brasil, Resolução BCB nº 229, de 12 de maio
  de 2022 (RWACPAD); Resolução BCB nº 356, de 28 de novembro
  de 2023 (RWAOPAD); Resolução BCB nº 448, de 23 de dezembro
  de 2024 (IFRS 9 transition); Resolução BCB nº 609, de 25 de
  novembro de 2026, amending Res. BCB 229/2022 (FIDC /
  securitisation prudential treatment — single-tranche FIDCs
  equated to securitisation securities, art. 16 §2;
  continuous identification of underlying assets, art. 19 §4;
  >5% unknown information → art. 62, I treatment, art. 19 §5;
  acquisition/origination commitments count as exposures with
  a 10% credit conversion factor in certain cases; effective
  1 July 2027) — text as reproduced by Okai (resolution text)
  and analysed by Barcellos Tucunduva (4 Dec 2026), Lefosse
  and Pinheiro Neto via AmFi (secondary); part of the
  coordinated 25 November 2026 package (Res. CMN 5.349 and
  5.350; Res. BCB 608 and 610; Res. Conjunta 22). Added in
  round 74; missed by rounds 54 and 64.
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
  (Vault Capital, "Basileia e cripto", 2026); no final rule
  found as of 9 December 2026 (rounds 27, 35, 45, 54, 64 and
  74) — the transitional date (1 July 2026) has lapsed and
  the full-effect date (1 January 2027) is 22 days away with
  no rule published.
  For the separate VASP authorisation framework, see
  Resolução Conjunta nº 18 and Resoluções BCB nº 519, 520 and
  521 (November 2025), Resolução BCB nº 589, de 23 de setembro
  de 2026, and IN BCB nº 713 (February 2026, proof-of-reserves
  and staking reporting). **Correction (round 45):** the BCB's
  disclosure of 6 November 2026 listed **120 SPSAV
  authorisation requests (119 under review, 1 denied —
  Higherway Tech Soluções)** and, separately, **24
  already-authorised financial institutions that notified the
  BCB they will offer virtual-asset services** (8 custody +
  intermediation, 16 intermediation only, under Res. BCB
  520/2025). The earlier reading in this document ("24
  approved" out of the 120) conflated the two lists and is
  withdrawn; press reporting (Boletim Bitcoin, Token Economy,
  Webitcoin, November 2026) is concordant on the split,
  secondary source. At least seven platforms exited or sharply
  restricted retail operations in 2026 under the new framework
  (NovaDAX, Digitra, Coinext among them), per the same press
  reporting. **Update (round 54):** the BCB's own list,
  consulted 4 December 2026 (Vault Capital SPSAV tracker,
  reading the BCB page directly — list dated "Última
  atualização: 06/11/2026"), still shows the same 120 requests
  (119 under review, 1 denied, **0 authorised**); by modality
  73 intermediary, 46 broker, 1 custodian (SRM Trust). The
  art. 22 list grew from 24 to **25** on 11 November 2026
  (OZ Sociedade CC S.A. joined; 17 intermediation only, 8
  custody + intermediation). A BCB note of 9 November 2026
  states that listed SPSAVs may operate while their request
  is under review; institutions off the list lost access to
  regulated banks. Resolução BCB nº 552 (March 2026) extended
  Res. BCB nº 155 (client relations) to authorised SPSAVs.
- Vault Capital, "Corretoras cripto no Banco Central: pedidos
  e autorizações" (SPSAV tracker, consulted 4 December 2026;
  updated weekly): BCB list of 120 SPSAV requests (119 under
  review, 1 denied — Higherway Tech Soluções Ltda., 0
  authorised; 73 intermediary / 46 broker / 1 custodian) and
  25 art. 22 institutions (Res. BCB 520); BCB list page dated
  "Última atualização: 06/11/2026". Corroborated by CriptoMedios
  (3 December 2026) and Boletim Bitcoin / BitNotícias
  (6 November 2026). One secondary source (CriptoMedios) dates
  Res. BCB 589's signature to 23 September 2026 (DOU
  25 September) under Voto 108/2026 of 22 September.
  **Correction (round 74):** the resolution is dated
  **23 September 2026** (DOU 25 September 2026, Seção 1,
  p. 84) — confirmed by five convergent sources (log.law,
  24 Nov 2026; FCM Law; VPBG, 19 Oct 2026; GSGA;
  esquerdacripto, citing the BCB norm search, last verified
  09/12/2026 08:16; Vault Capital timeline, updated
  04/12/2026). The 22 September date was that of Voto
  108/2026, the Board vote, not the resolution. This document
  previously recorded 22 September; corrected in round 74 in
  §3.4.2 and here.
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
  `.../pilar3/2.0.0/redoc.html`. Coverage check via the Olinda
  API, 8 December 2026 (round 27): 9,955 declared `pilar3`
  resources, 247 institutions, all status "Produção",
  versions 1.2.0 (7,269), 2.0.0 (2,476) and 2.0.1 (210);
  delivery spot-check of seven declared endpoints — two
  Sicoob endpoints HTTP 520 (host-wide, persistent since
  7 December), one IBM URL redirecting to a generic page,
  one Safra URL returning HTTP 200 with an empty `{}` body,
  four endpoints returning valid JSON. (Round 18, 7 December
  2026, had read only the first two catalogue pages and
  reported "at least 2,000" resources.)
- Matera (2025), "Prepare-se para o novo requerimento de
  capital para Risco Operacional" — BCB estimate of ~R$ 34bn
  aggregate impact of Resolução BCB nº 356/2023 (secondary
  source for the estimate only).

> Research log: `docs/research/2026-12-07-round-05.md`,
> `docs/research/2026-12-07-round-18.md`,
> `docs/research/2026-12-08-round-27.md`,
> `docs/research/2026-12-08-round-35.md`,
> `docs/research/2026-12-08-round-45.md`.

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
