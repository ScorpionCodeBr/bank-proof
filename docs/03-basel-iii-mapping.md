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

These are bare Pillar 1 minima, not the requirement. The
requirement is the **effective minimum**: 4.5% + capital
conservation buffer + countercyclical buffer + systemic surcharge
+ Pillar 2 Requirement. A snapshot that states only the bare minima
is incomplete: the proof must publish the *applicable* requirement,
not just the Basel floor — and the code must check against it (see
`src/bankproof/ratios.py`, snapshot v0.2).

### Buffers (on top of the 4.5% CET1 minimum)

| Buffer | Size | Notes |
|---|---|---|
| Capital conservation | 2.5% of RWA | Breach restricts distributions (dividends, bonuses); the buffer is not a new minimum (RBC30.3). Brazil: Res. CMN 4.958/2021 (which revoked Res. CMN 4.193/2013; the 2.5% figure is unchanged, the citation is not) |
| Countercyclical (CCyB) | 0–2.5% of RWA | Set by the national authority; varies by cycle. An institution's CCyB is the weighted average of the CCyB of each jurisdiction where it has private non-bank credit exposures (Circular Bacen 3.769/2015, art. 2º). **Brazil: 0%** (Circular Bacen 3.769/2015, art. 3º, as amended by Res. BCB 266/2022 and 313/2023), reaffirmed by the Comef (Comunicado BCB 43.714, meeting of 20 August 2025, keeps 0%). Never fix the CCyB at 0% for every Brazilian bank: a bank with exposures abroad can have an institution CCyB above 0% with Brazil at 0% |
| G-SIB surcharge | 1.0–3.5% | For global systemically important banks |
| D-SIB surcharge | national | For domestic systemically important banks; in Brazil (ACP sistêmico) due only from S1 institutions, factor set per institution by the BCB's methodology — a declared field, never a fixed number by omission |
| Pillar 2 Requirement (P2R) | bank-specific | Supervisory add-on from the SREP; declared by the bank with its source. A P2R declared as 0 without a source is INCOMPLETE, not 0 |

Effective CET1 requirement for a typical large bank is therefore
often **7% or more**, not 4.5%.

### Snapshot v0.2 — what the verifier checks

The snapshot carries every requirement as a mandatory declared
field (`None` = INCOMPLETE): `buffer_conservation_bps`,
`ccyb_bps` (institution-weighted) with the Brazilian leg as
`ccyb_br_bps = 0`, `sib_surcharge_bps`, `p2r_cet1_bps` with
`p2r_source`, `rwa_standardised`, `rwa_pre_floor`,
`floor_factor_bps` with `floor_asof_date`, `jurisdiction`,
`framework_version` and `floorScope` (`"total" |
"irb_credit_parcel"`), `uses_internal_models`,
`transitional_cap_applied` (RBC90.2: national discretion to cap the
RWA increase from the floor at 25% of pre-floor RWA during
phase-in), `leverage_min_bps` with `leverage_basis` and
`leverage_numerator`, `consolidation_scope` (liquidity is also
calculated on a subconsolidated basis — Res. CMN 5.222/2025 and
Res. BCB 477/2025, from 1 July 2026, S1; Res. CMN 5.296/2026
extends the minimum LCR from S1 to S2 from 1 January 2027), the
30-day series (`cet1_avg_30d`, `cet1_min_30d`, `lcr_avg_30d`,
`lcr_min_30d`), and the dual-basis fields of Invariant 10b
(`unrealised_loss_total`, `cet1_fair`, `valuation_date`,
`valuation_basis`). The identity tolerance `epsilon` is relative
(`ε × max(|A|, |L+E|)`), published in the snapshot.

The verdict has four states. `PASS`: all minima hold and CET1 (both
bases) is at or above the effective minimum. `BUFFER_BREACH`: all
Pillar 1 minima hold, but CET1 is inside the combined buffer
(4.5% + P2R ≤ CET1 < effective minimum), or CET1 at fair value is
below the effective minimum — distributions are restricted
(RBC30.2–30.4), and no Maximum Distributable Amount is computed.
`FAIL`: any Pillar 1 minimum breached, the identity broken, the
floor breached, or a 30-day minimum breached. `INCOMPLETE`: any
mandatory field missing, any denominator ≤ 0, or the floor
declaration disagreeing with the schedule below. A CET1 of 5%
against a 7% effective minimum is BUFFER_BREACH, not FAIL:
presenting it as FAIL would be as dishonest as the old PASS at 4.5%.

### The output floor, by jurisdiction

| Jurisdiction | Factor | Scope | Calendar |
|---|---|---|---|
| Basel (RBC90.1) | 50% 2023, 55% 2024, 60% 2025, **65% 2026**, 70% 2027, **72.5% from 1 Jan 2028** | Total RWA | Phase-in; 72.5% is the end state, not the 2026 factor |
| Brazil (Res. BCB 303/2023, art. 34) | **72.5% flat** | Credit-IRB parcel only | No phase-in: `RWACIRB = max{RWA modelos internos; 0,725 × RWACPAD} + RWACPAD(Parcial)` |
| EU (CRR3, art. 465º) | 50% 2025 … 72.5% 2030 | Total RWA | Later start than Basel |
| UK (PRA) | 60% 2027 … 72.5% 2030 | Total RWA | From 1 Jan 2027 |

The factor is a declared snapshot field verified against this table
for (jurisdiction, date) — never derived from the year, and never
defaulted to Basel for an unknown jurisdiction. Applying the Basel
calendar to a Brazilian bank would judge it against a rule that is
not Brazilian law; applying 72.5% in December 2026 to a Basel bank
would fail a bank compliant with the transitional 65%. Both the
pre-floor and the post-floor ratio are always published (KM1 rows
4a/5b/6b/7b).

### Leverage in Brazil (Res. CMN 5.223/2025, 30 May 2025)

On a **consolidated** basis the minimum is 3%, phased in at 2%
(July–December 2026), 2.5% (2027) and 3% (from January 2028)
(art. 2º, §1º) — **except** for the banks in art. 2º, §2º
(bancos múltiplos, comerciais, de investimento, de
desenvolvimento, BNDES, bancos de câmbio, caixas econômicas and
cooperativas de crédito), to which the phase-in does not apply. On
an **individual** basis the minimum is **2.25%, measured on Capital
Principal (CET1, not Tier 1)**, phased in at 0.75% / 1.5% / 2.25%
on the same dates, for materially relevant institutions of S2
conglomerates (art. 3º). The snapshot therefore declares
`leverage_basis` and `leverage_numerator` alongside the minimum:
the individual rule cannot be expressed as Tier 1 / exposure.

## 3.2 Risk-weighted assets (RWA)

```
RWA = Σ (exposure_i × risk_weight_i)   +  operational-risk RWA
                                       +  market-risk RWA
```

- **Credit risk:** standardised approach (fixed weights by asset
  class and rating: e.g. sovereigns 0–150%, mortgages ~35%,
  corporates 20–150%) or internal ratings-based (IRB) models —
  Basel IV ("Basel III final reforms") constrains IRB with an
  **output floor**: modelled RWA may not fall below a factor of
  standardised-approach RWA. Under Basel (RBC90.1) the factor is
  65% in 2026 and 72.5% only from 1 January 2028, applied to
  **total** RWA (RBC20/RBC90). In Brazil the factor is **72.5%
  flat, with no phase-in**, applied to the **credit-IRB parcel**
  (Res. BCB 303/2023, art. 34 — see §3.1). The two floors have
  different factors, different scopes and different calendars;
  stating the floor as "72.5% of standardised RWA" without saying
  which jurisdiction, which scope and which date is wrong in both
  directions.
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
  basis, measured on Capital Principal (CET1, not Tier 1),
  phased in at 0.75% / 1.5% / 2.25% on the same dates, for
  materially relevant institutions of S2 conglomerates (art. 3º).
  The consolidated phase-in does **not** apply to the banks in
  art. 2º, §2º (bancos múltiplos, comerciais, de investimento, de
  desenvolvimento, BNDES, bancos de câmbio, caixas econômicas,
  cooperativas de crédito). The BCB's companion resolution
  (Voto 67/2025–BCB) sets the same requirement for Tipo 3
  institutions and replaces Circular nº 3.748/2015 as the
  leverage-ratio methodology.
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
As of 10 December 2026 the go-live countdown is 22 days:
the UK's Basel 3.1 (PRA PS1/26) takes effect 1 January 2027
with internal models deferred to 1 January 2028, the EU's
FRTB takes effect the same day with a three-year multiplier
limiting market-risk capital increases, and the US adopted
its final rule on 10 December 2026 — Federal Reserve Board
4–3, joint with the FDIC and OCC, effective 1 January 2028
(see the round-103 pipeline block below; this supersedes the
"no final rule as of 7 December 2026" state recorded in
round 93).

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
978-92-9259-913-3, comments closed 5 March 2026 — settled in
round 83 from the consultation PDF itself; round 64 had
recorded 30 April 2026 from a live read of the page, which the
PDF does not support — see §3.4.6). The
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
not established). **Correction (round 83): the 30 April 2026
date is withdrawn.** The 52-page consultation PDF, read in
round 83, says on its cover, verbatim, "Issued for comment by
5 March 2026" — 5 March 2026 is the deadline, confirming the
media release of 5 December 2025 and round 54's secondary
source; the page text round 64 read was not the document.
See §3.4.6. The **"Various technical amendments"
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
until the PDF is read. **Settled in round 83:** the PDF was
read; its cover says, verbatim, "Issued for comment by
5 March 2026" — 5 March 2026 is the deadline and 30 April
2026 is withdrawn. See the round-83 pipeline block and
§3.4.6. The most recent BCBS media release is
now **8 December 2026** (announcing the targeted liquidity
review); the **liquidity consultation's comment deadline of
8 March 2027 is confirmed a third time**, this round from the
media release itself, which states the four themes of the
review: short-term acute liquidity shocks; the role of central
bank liquidity facilities; operational readiness to access
them; and banks' capacity to monetise assets. **Resolução BCB
nº 609, de 25 de novembro de 2026** [correction (round 103):
the act is dated 25/11/2026 — the DOU mirror (Atlas Público,
DOU Seção 1) heads it "RESOLUÇÃO BCB Nº 609, DE 25 DE
NOVEMBRO DE 2026" and the BCB public API registers the norm
on 25/11/2026 (Id 53057); round 93's correction to 24/11/2026
mistook the extraordinary-session date (24 Nov) for the act
date. The DOU edition date itself is still not read directly:
arkar metadata lists "Published: 2026-11-26" while Atlas
Público lists "Published: 2026-11-27" — the mirrors disagree,
item stays open, narrowed to 26 vs 27/11/2026] — a BCB prudential rule missed by rounds
54 and 64 — amends Res. BCB nº 229/2022 on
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

**Pipeline 2026–2027 — update of 10 December 2026 (round
83).** The final standard for **machine-readable Pillar 3
disclosure** is **still unpublished as of 10 December 2026**:
a fourth live check of the BCBS publications list on
10 December 2026, 10h37–10h42 UTC, filtered to December 2026,
returns a single item, the liquidity-principles consultation
of 8 December 2026, and a search for "Machine-readable"
returns only the December 2025 consultation (d604). The list
still holds 819 items in total; the BCBS news list still holds
597 items, the most recent media release still 8 December
2026. The publication window is now 21 days from year-end
with no text available. **The d604 comment deadline is
settled: 5 March 2026.** The 52-page consultation PDF was
read this round; its cover says, verbatim, "Issued for
comment by 5 March 2026" (ISBN 978-92-9259-913-3, online),
confirming the media release of 5 December 2025 and round
54's secondary source. The **30 April 2026 recorded in round
64 from a live read of the d604 page is withdrawn** — the page
text was not the document; the correction note in the round-64
block above and the d604 entry in §3.4.6 are corrected
accordingly, and the open item from round 74 is closed. The
**liquidity consultation's comment deadline of 8 March 2027
is confirmed a fourth time**, this round from the publication
page re-read on 10 December 2026. **Consultas Públicas
nº 132/2026 e 133/2026** — part of the coordinated
25 November 2026 package, missed by round 74 — propose a
standardised methodology for the Comprometimento Financeiro
Individual (CFI) of natural persons, prudential procedures
for clients with CFI equal to or above 40%, and the expansion
of the information on these risks in the **Relatório de
Pilar 3**; contributions until **24 February 2027** (Lefosse
newsletter, read directly 10 December 2026). This is the
first BCB move to put borrower-indebtedness risk into the
Pillar 3 Report — see the reading in §3.4.5. **Resolução BCB
nº 609: the consequence of art. 62, I of Res. BCB 229/2022 is
clarified.** Under art. 62, I, the risk weight (FPR) of the
securitisation exposure is 1/F when the detachment point is
less than or equal to the delinquency-adjusted hypothetical
capital, so the capital requirement equals the exposure
value; the resolution does **not** use the expression
"dedução do capital" — the "deduction from regulatory
capital" reading in round 74 came from secondary sources
(Pinheiro Neto; FIDC News) and is corrected here (source:
wiki.arkar.ai note on Res. BCB 609, reproducing the BCB
public-API text, read directly 10 December 2026). The same
note adds detail round 74 did not record: art. 2º, II of the
609 revokes §3 of art. 62 of the 229; a new art. 20-A extends
the art. 19 §§4–5 look-through to single-class structures
that remunerate securities other than fund quotas (e.g. the
fiduciary regime of Lei 14.430/2022); the 10% credit
conversion factor also reaches unilaterally cancellable
limits (art. 21, §2, II); a senior tranche may be treated as
a fund exposure (new art. 19, §2), subject to §§4–5; and the
150% FPR faculty for unidentified problem assets (art. 59,
§1) excludes FIDC and art. 20-A exposures. The DOU
edition date of the 609 is still not read directly against
the DOU itself: the BCB public API registers the norm on
25/11/2026 (Id 53057) with no DOU date, and the two DOU
mirrors disagree — arkar metadata lists "Published:
2026-11-26" while Atlas Público lists "Published:
2026-11-27". What the Atlas Público DOU mirror does settle
is the act date: its heading is "RESOLUÇÃO BCB Nº 609, DE
25 DE NOVEMBRO DE 2026", confirming the epigraph date
25/11/2026 (session 24/11) and correcting round 93's
correction to 24/11/2026. The edition-date discrepancy
(26 vs 27/11) is recorded, the item stays open. **Comef Comunicado nº 46.362, de 25 de novembro
de 2026**, keeps the Adicional Contracíclico de Capital
Principal at **0%** for exposures to the non-bank private
sector, citing credit contraction under high interest rates
combined with current delinquency, income-commitment and
household and corporate indebtedness levels. **Consulta
Pública nº 131/2026** (adjacent) proposes rules for the
distribution of funding products — best-interest policy,
sales-force remuneration, distribution policy, a monthly
statement showing the distributor's remuneration and FGC
coverage information; contributions until **24 January
2027**, proposed effectiveness 1 January 2028 with contract
adaptation until 30 June 2028. CP 126/2025 still has no final
rule as of 10 December 2026, 21 days from its proposed
full-effect date, with no source newer than 26 November 2026;
the SCO60 update is still promised for the first quarter of
2027. The SPSAV tracker is unchanged: 120 requests (119
under review, 1 denied, 0 authorised), art. 22 list at 25;
the BCB list page still carries "Última atualização:
06/11/2026". The IBM Pillar 3 endpoint (ova/2022) was
retested on 10 December 2026 and still serves no JSON
(seventh confirmation): the URL now returns **HTTP 301**,
redirecting to the bank's institutional financing page
(312,801 bytes of HTML — the same page round 74 read at
HTTP 200). Countdowns: consequential amendments close
21 December 2026 (11 days); CP 131 closes 24 January 2027;
technical amendments (CCR/LCR) and the G-SIB methodology
review close 14 January 2027; IRRBB Pillar 2 closes
9 February 2027; CP 132/133 close 24 February 2027;
liquidity closes 8 March 2027.

**Pipeline 2026–2027 — update of 10 December 2026 (round
93).** The final standard for **machine-readable Pillar 3
disclosure** is **still unpublished as of 10 December 2026**:
a fifth live check of the BCBS publications list on
10 December 2026, 17h38–17h42 -03, filtered to December 2026,
returns a single item, the liquidity-principles consultation
of 8 December 2026, and a search for "Machine-readable"
returns only the December 2025 consultation (d604). The list
still holds 819 items in total; the BCBS news list still holds
597 items, the most recent media release still 8 December
2026. The publication window is now 21 days from year-end
with no text available. **A claim from this round's first
browser report — that d604 comments closed on 13 February
2026 — was withdrawn after a targeted re-check of the same
page (17h43–17h44 -03): that date appears nowhere on the
page, which displays no comment deadline at all; the page's
metadata are TYPE: Publication, SERIES: Consultative, DATE
PUBLISHED: 05 December 2025, STATUS: Closed.** The settled
deadline remains **5 March 2026** (PDF cover, round 83). The
page's "List of comments" names 8 commenters (Canadian
Bankers Association, China Banking Association, Global
Association of Risk Professionals, Dr. Max Gutbrod,
IIF/ISDA/GFMA, Japanese Bankers Association, Suade Labs, UK
Finance), and its "Subsequent version" tab has no subsequent
version. **Consultas Públicas nº 132/2026 e 133/2026 are
confirmed and enriched by two new independent sources**
(varejo.news.recifes.net, 10 December 2026; 2viaonline,
December 2026): the CFI is the ratio between what a natural
person has to pay in the next month on obligations in the
Sistema Financeiro Nacional and their monthly payment
capacity; disbursements are computed from the Sistema de
Informações de Créditos (SCR); income must be estimated by
conservative, verifiable criteria (proven income net of tax,
pension contributions and alimony; without proof, the lower
of the 12-month average and median of account credits and
the documented declared income); Res. CMN 4.557 (2017)
already required institutions to monitor total counterparty
indebtedness, and Res. CMN 5.349 / Res. BCB 608 now oblige
them to compute the CFI per client, set high and excessive
risk thresholds, and limit exposure above the first threshold
as a proportion of the Patrimônio de Referência; the REF of
October 2026 counted **20.3 million people in risky
indebtedness in June 2026, 17% of the system's debtors, 75%
more than five years ago**; CP 132's scope also covers
credit-limit increases, overdraft, renewals, renegotiations,
refinancing, consolidation and portability, with quarterly
monitoring; and the BCB is separately consulting on whether
to adopt a regulatory CFI cap (single percentage or
differentiated by income band, modality or other
characteristics) — **not decided**. CP 133's disclosure of
portfolios by CFI band is framed as market discipline "nos
moldes do Pilar 3". **Resolução BCB nº 609 is dated
25 November 2026** (approved in extraordinary session on
24 Nov, disclosed in the evening of 25 Nov) — the DOU mirror
(Atlas Público, DOU Seção 1) heads the act "DE 25 DE
NOVEMBRO DE 2026", correcting round 93's correction, which
had taken the session date for the act date. The DOU edition
date is still not read directly: the mirrors disagree
(arkar 26/11 vs Atlas Público 27/11); the BCB norms detail
page and the DOU search both redirect to homepages
(JavaScript/session-gated). The
**Câmara CFT public hearing of 10 December 2026** (event
85547) on the impacts of the BCB's virtual-asset rules ran
10:37–12:12 and closed with no vote and no new rule; the
Banco Central, the Receita Federal and the Federal
Prosecution Service did not attend; the debated topic was
the US$ 100,000 cap per international transfer (Res. BCB
521). The **Basel III go-live countdown** is now documented:
the UK's Basel 3.1 (PRA PS1/26, 20 January 2026) takes
effect 1 January 2027, with the internal model approach
deferred to 1 January 2028; the EU's FRTB takes effect the
same day with a three-year multiplier; the US proposal of
19 March 2026 (comments due 18 June 2026) has **no final
rule as of 7 December 2026** (ISDA, 30 November 2026;
SmartSuite, updated 6 December 2026). CP 126/2025 still has
no final rule as of 10 December 2026, 22 days from its
proposed full-effect date, with no source newer than
26 November 2026; the SCO60 update is still promised for
the first quarter of 2027. The SPSAV tracker is unchanged:
120 requests (119 under review, 1 denied, 0 authorised),
art. 22 list at 25; the BCB list page still carries "Última
atualização: 06/11/2026". The IBM Pillar 3 endpoint
(ova/2022) was retested on 10 December 2026 and still serves
no JSON (eighth confirmation): the URL now serves the bank's
institutional financing page directly (312,801 bytes of
HTML). Countdowns: consequential amendments close
21 December 2026 (11 days); CP 131 closes 24 January 2027;
technical amendments (CCR/LCR) and the G-SIB methodology
review close 14 January 2027; IRRBB Pillar 2 closes
9 February 2027; CP 132/133 close 24 February 2027;
liquidity closes 8 March 2027.

**Pipeline 2026–2027 — update of 11 December 2026 (round
103).** The final standard for **machine-readable Pillar 3
disclosure** is **still unpublished as of 11 December 2026**:
a sixth live check of the BCBS publications list on
11 December 2026, 06h37–06h41 UTC, filtered to December 2026,
returns a single item, the liquidity-principles consultation
of 8 December 2026, and a search for "Machine-readable"
returns only the December 2025 consultation (d604, status
Closed; the "Subsequent version" tab leads to no subsequent
version). The list still holds 819 items in total; the BCBS
news list still holds 597 items, the most recent media release
still 8 December 2026. The publication window is now 20 days
from year-end with no text available. Note: the two legacy
addresses used in earlier rounds (bis.org/bcbs/publ/index.htm
and /news.htm) now return "Page not found"; the current lists
are at bis.org/committees/bcbs/publications and /news —
future rounds must use these. **The United States adopted its
Basel III final rule on 10 December 2026** (Federal Reserve
Board, joint with the FDIC and OCC; Fed press release and fact
sheet, 10 December 2026, via PolicyQuant, Dodd-Frank Update
and the ABA Banking Journal): the Board voted 4–3 (Warsh,
Bowman, Powell and Waller in favour; Jefferson, Barr and Cook
dissenting) for two final rules — a joint risk-based capital
rule implementing the final Basel III components and revising
the standardised approach, and a Fed-alone rule revising the
GSIB surcharge. The rules take effect **1 January 2028**,
with transitions for some provisions, and still have to be
published in the Federal Register. The Fed fact sheet
estimates aggregate CET1 requirements, inclusive of buffers,
fall **4.1%** for the largest, most internationally active
bank holding companies (Basel III +0.4%, GSIB surcharge −3.9%,
stress-test reforms −0.6%), **5.2%** for other large banks and
**7.9%** for smaller banks; the largest banks will run one set
of risk-based capital calculations instead of two, and banks
with US$ 100 billion or more in assets must reflect
unrealised gains and losses on certain securities in
regulatory capital. Governor Barr's dissent counts "over 20
material downward deviations from the Basel III standard" and
estimates the surcharge rule cuts GSIB surcharges by
US$ 33 billion. This closes the open item from rounds 83 and
93 (whether the US would finalise before year-end, as ISDA
expected on 30 November 2026) and supersedes the "no final
rule as of 7 December 2026" state recorded in round 93.
**Resolução BCB nº 609 is dated 25 November 2026** —
correction of round 93's correction (see the round-79 block,
the §3.4.5 CFI paragraph, the look-through bullet and the
§3.4.6 entry, all corrected this round): the DOU mirror
(Atlas Público, DOU Seção 1) heads the act "RESOLUÇÃO BCB
Nº 609, DE 25 DE NOVEMBRO DE 2026" and the BCB public API
registers the norm on 25/11/2026 (Id 53057); round 93
mistook the extraordinary-session date (24 Nov) for the act
date. The DOU edition date is still not read directly: the
mirrors disagree (arkar "Published: 2026-11-26" vs Atlas
Público "Published: 2026-11-27"), item stays open, narrowed
to 26 vs 27/11/2026. CP 126/2025 still has no final rule as
of 11 December 2026, 21 days from its proposed full-effect
date, with no source newer than 26 November 2026; the SCO60
update is still promised for the first quarter of 2027. The
SPSAV tracker is unchanged: 120 requests (119 under review,
1 denied, 0 authorised), art. 22 list at 25; the BCB list
page still carries "Última atualização: 06/11/2026" (Vault
Capital, data as of 04/12/2026, re-read 11 December 2026).
The IBM Pillar 3 endpoint (ova/2022) was retested on
11 December 2026 and still serves no JSON (ninth
confirmation): the URL now serves the bank's institutional
financing page directly (312,789 bytes of HTML). Countdowns:
consequential amendments close 21 December 2026 (10 days);
CP 131 closes 24 January 2027; technical amendments (CCR/LCR)
and the G-SIB methodology review close 14 January 2027;
IRRBB Pillar 2 closes 9 February 2027; CP 132/133 close
24 February 2027; liquidity closes 8 March 2027.

**Pipeline 2026–2027 — update of 11 December 2026 (round
113).** The final standard for **machine-readable Pillar 3
disclosure** is **still unpublished**: a seventh live check
of the BCBS publications list on 11 December 2026,
16h37–16h38 UTC (bis.org/committees/bcbs/publications),
filtered to December 2026, returns a single item, the
liquidity-principles consultation of 8 December 2026, and a
search for "Machine-readable" returns only the December 2025
consultation (d604, status Closed). Totals unchanged: 819
publications, 597 news items, most recent media release
8 December 2026. The lower positions of the list again
differ in title/order from round 103's transcription (e.g.
position 3 now reads "Risk weight recalibration for low
risk-weight assets: amendment to CRE20", position 6 the
AML/CFT newsletter of 19 Oct 2026) while totals, the newest
item and the December filter are identical — list-view
variance, not a new fact; the open item from round 103
stays open. **The US final rule now has primary-source
detail in this document** (OCC Bulletin 2026-63,
10 December 2026, read directly 11 December 2026; FDIC
Financial Institution Letter of the same date, via search):
the joint rule consolidates the two notices of proposed
rulemaking published in the Federal Register on 27 March
2026 (91 Fed. Reg. 14952 and 91 Fed. Reg. 15332); it
removes the models-based advanced approaches and requires
Category I and II organisations to use a new single
framework, the **expanded risk-based approach (ERBA)**,
while non-Category I/II organisations may elect ERBA or the
standardised approach; Category III and IV organisations
(at least US$ 100 billion in total consolidated assets)
must recognise most elements of accumulated other
comprehensive income in regulatory capital, subject to a
five-year transition; the standardised risk weight falls
from 100% to 95% for corporate exposures and to 90% for
certain other assets; the threshold-based deduction for
mortgage servicing assets is removed for all organisations,
with a 250% risk weight or an LTV-based requirement for
residential MSAs; revised market-risk requirements carry an
**optional six-month compliance delay** beyond the
1 January 2028 effective date; OCC Bulletins 2026-8 and
2026-9 are rescinded. Federal Register publication of the
final rules was still not located this round. Aggregate
dollar estimates of capital relief now diverge three ways
in secondary sources (about US$ 60 billion, about US$ 82
billion, about US$ 178 billion) and remain unverified
against the Fed fact sheet — only the fact-sheet
percentages (round 103) are recorded as fact. **Adjacent
prudential final rule, same day:** the FDIC Board approved
on 10 December 2026 its final rule implementing the GENIUS
Act for FDIC-supervised institutions issuing payment
stablecoins through subsidiaries (FDIC press release,
10 December 2026, read directly): application procedures
and prudential standards on activities, reserve assets,
redemption, capital and risk management; deposits held as
stablecoin reserves are **not** insured to holders on a
pass-through basis, while tokenised deposits meeting the
statutory definition of "deposit" are treated as deposits;
effective **18 January 2027**, the GENIUS Act's own
effective date. Secondary sources add a US$ 5 million
minimum capital floor, a 40% single-counterparty reserve
cap and two-business-day redemption (The Block and
PolicyQuant, 11 December 2026; not read in the FDIC text
itself this round, recorded as attributed). CP 126/2025
still has no final rule (newest source still 26 November
2026; proposed full effect 1 January 2027, 21 days away);
the SPSAV tracker is unchanged (120 requests, 119 under
review, 1 denied, 0 authorised; art. 22 at 25; BCB list
still dated 06/11/2026); the IBM Pillar 3 endpoint
(ova/2022) was retested 11 December 2026 and still serves
the institutional page, no JSON (tenth confirmation,
312,789 bytes, identical to round 103). The DOU edition
date of Resolução BCB nº 609 remains unconfirmed: the
mirrors still disagree (arkar 26/11 vs Atlas Público
27/11/2026) and a further secondary source (Merc Group)
asserts publication on 25/11/2026 without showing the DOU
edition — three attributed dates, none read in the DOU
itself. Countdowns unchanged except time passing:
consequential amendments close 21 December 2026; CP 131
closes 24 January 2027; CCR/LCR and G-SIB methodology
close 14 January 2027; IRRBB Pillar 2 closes 9 February
2027; CP 132/133 close 24 February 2027; liquidity closes
8 March 2027.

**Pipeline 2026–2027 — update of 11 December 2026 (round
123).** Two independent law-firm analyses of the US final
rule, both dated 11 December 2026 and read directly this
round — WilmerHale, "Changes in Capital Open New Options
for Banks and NonBanks", and Winthrop & Weinstine (Anton J.
Moch et al.), "Capital Rules Reset" — add detail not in
round 113 and partly close its open items. The agencies'
own CET1 estimates, as reported by Winthrop & Weinstine:
Category I/II holding companies **+0.4%**, their subsidiary
depository institutions **−5.4%**, Category III/IV holding
companies **−3.5%**, their subsidiaries **−4.7%**, smaller
banking organisations about **−8%** — consistent with the
round-103 fact-sheet decomposition (Basel III alone +0.4%
for the largest holding companies; the −4.1% headline
includes the GSIB surcharge and stress-test changes), so
the percentage picture is now corroborated by a second
source; the divergent aggregate dollar estimates
(~US$ 60/82/178 billion) remain unverified and unrecorded
as fact. The optional six-month delay covers **both**
market risk **and CVA** frameworks (round 113 recorded
market risk only, from the OCC bulletin summary). ERBA
election mechanics: election is all-or-nothing (no
selective adoption; electing organisations take the
Category I/II capital definition including AOCI), may be
made in Q1 2028 without prior supervisory notice, and any
later change needs notice at least four full calendar
quarters ahead; **no early adoption** of any provision
before 1 January 2028. AOCI transition declines from 100%
in 2028 to 20% in 2032 and 0% thereafter, with irrevocable
early full recognition. Mortgage detail: prudently
underwritten first-lien risk weights by LTV run 20–70%
under ERBA and 25–75% standardised (the 5-point gap
approximating ERBA's operational-risk charge); qualifying
private mortgage insurance cuts 5 percentage points above
80% LTV; MSA LTV-based weights are 150% (LTV ≤80%), 200%
(>80–95%) and 300% (>95% or undeterminable), or a flat
250%; the securitisation risk-weight floor stays at the
current 20% (the proposed 15% was not adopted);
unconditionally cancellable undrawn commitments take a 10%
credit conversion factor under ERBA (0% today) and other
undrawn commitments 40% regardless of maturity (20% today
at ≤1 year). The two March 2026 proposals drew about 500
comments in total (Winthrop & Weinstine). Federal Register
publication of the final rules was still not located.
**FDIC GENIUS Act rule, detail from a secondary alert**
(Mondaq, "FDIC Finalizes GENIUS Act Rule For
Bank-Subsidiary Stablecoin Issuers", 11 December 2026,
read directly; rule text itself still not read): reserves
must at all times equal or exceed par value of outstanding
stablecoins at fair value, with **monthly reserve reports
examined by a registered public accounting firm and
monthly CEO/CFO certification**; minimum capital is the
greater of US$ 5 million or a risk-based amount, plus an
operational backstop of 12 months of expenses, capital
GAAP-based and maintained at all times (not only
quarter-end), breaches reported within 24 hours, and the
parent bank deconsolidates its issuer subsidiary for
regulatory capital; applications are deemed complete or
approved if the FDIC misses its 30-day/120-day deadlines;
the two-business-day redemption clock starts only after
request, onboarding and no outstanding AML/sanctions issue,
requests above 10% of outstanding issuance in 24 hours
must be notified to the FDIC immediately without pausing
the deadline, and disclosures must state the tokens are
not legal tender, not deposits and not FDIC-insured;
reserve deposits are corporate deposits of the issuer,
insured up to US$ 250,000 per bank, no pass-through to
holders. This closes, at secondary-source level, round
113's open item on capital/reserve/redemption detail; the
monthly examined-report-plus-certification cadence is the
closest dated analogue yet to a recurring reserve proof,
and it is still monthly and examiner-mediated, not
publicly verifiable. No new machine-readable Pillar 3
final standard appeared in search this round (consultation
d604 and the 1 October 2026 approval statement remain the
newest items; no live BIS list check was run this round).
CP 126/2025 still has no final rule (newest source still
26 November 2026). The DOU edition date of Resolução BCB
nº 609 remains unread in the DOU itself (ABBC's normative
monitoring for 23–27 November 2026 and Barcellos Tucunduva,
4 December 2026, both date the act 25/11/2026, consistent
with the act date already recorded; neither shows the DOU
edition date). The IBM endpoint still serves HTML, no JSON
(headers retested 11 December 2026, ~23h37 -03).

**Pipeline 2026–2027 — update of 12 December 2026 (round
133).** **EU Pillar 3 ESG/shadow-banking/equity ITS put on
hold — not previously recorded in these docs.** The EBA
published its final draft ITS (EBA/ITS/2026/02, 22 June 2026)
amending Commission Implementing Regulation (EU) 2024/3172:
ESG disclosure extended to all institutions proportionately
(art. 449a CRR3), new equity-exposure (art. 438(e)) and
aggregate shadow-banking (art. 449b) disclosures, "core plus
supplement" simplification (large institutions 37% fewer
datapoints, taxonomy disclosures stopped; medium 17% fewer;
SNCIs 84% fewer than large, with the EBA centrally pre-filling
and disclosing SNCI ESG information in the Pillar 3 Data Hub
from supervisory reporting), expected reference date
31 December 2026 (31 December 2027 for SNCIs) — EBA press
release, read directly 12 December 2026. **That timetable no
longer stands:** by letter of 25 November 2026 the European
Commission asked the EBA to resubmit the draft ITS at a later
stage, for three reasons — the separate ESG supervisory-
reporting revision should precede or accompany the disclosure
revision; the ITS should explain more clearly how it avoids
duplicating CSRD/ESRS requirements; and the first reference
date should be **no earlier than 31 December 2027 for large
institutions**, with proportionate phasing for other listed/
large subsidiaries and SNCIs. The Commission states the delay
creates no regulatory uncertainty because institutions remain
covered by the EBA opinion of 5 August 2025 (A&O Shearman
FinReg, 25 November 2026, and Norton Rose Fulbright, Global
Regulation Tomorrow, 27 November 2026, both read directly
12 December 2026; the Commission letter itself was not read).
Reading for BankProof: even a finished, simplified disclosure
package can slip a full year at the adoption gate when
disclosure and supervisory reporting are sequenced apart —
the same sequencing risk applies to any BankProof schema that
depends on a regulator adopting a new template before the
underlying reporting exists. **CP 133/2026, new independent
source** (ProcTracker, 11 December 2026, read directly): the
edital was published in the DOU of 27 November 2026, Seção 3,
on the same page as CP 132/2026; the BCB consultation system
shows a final date of **24 February 2027**, although a plain
90-day count from 27/11/2026 would land on 25/02/2027 — work
to the system's 24/02/2027; contributions become public after
the deadline. The proposed disclosure is qualitative (criteria
for managing indebtedness risk) plus quantitative (credit
distribution by counterparty financial-commitment bands and
household-indebtedness indicators); the exact new tables and
adoption schedule are in the draft annexed to the edital and
were not read this round, and nothing in CP 133 is in force —
the Relatório de Pilar 3 remains governed by Resolução BCB
nº 54, de 16 de dezembro de 2020. **Machine-readable Pillar 3
final standard still unpublished:** live check of the BCBS
publications list on 12 December 2026 still shows 819 items,
the same total as rounds 83/93/103, and search returns only
the December 2025 consultation (d604) and the 1 October 2026
approval statement. CP 126/2025 still has no final rule
(newest source still 26 November 2026).

**Pipeline 2026–2027 — update of 12 December 2026 (round
143).** **Resolução BCB nº 614, de 10 de dezembro de 2026 —
LCRS calculation methodology, not previously recorded in
these docs.** The BCB published the methodology for the
Indicador de Liquidez de Curto Prazo Simplificado (LCRS),
the simplified LCR for Tipo 1 and 3 institutions in segments
S3 and S4 that fund from the public (deposits or issued
securities), completing the requirement introduced in April
2026 by Resolução CMN nº 5.296 and Resolução BCB nº 560
(both 23 April 2026) and incorporating Consulta Pública
nº 123/2025 contributions; it also amends Circular
nº 3.749/2015 (LCR). Formula (art. 3º): stock of Ativos
Líquidos de Alta Qualidade (ALAQ) over net cash outflows
expected over 30 days under stress, inflows capped at 75%
of outflows. Eligible ALAQ includes cash, free and required
reserves at the BCB, federal securities accepted in intraday
rediscount, voluntary term deposits at the BCB, credit-
cooperative centralisation resources, and the pre-positioned
Linha de Liquidez Imediata (LLI) credit limit capped at
**40% of the ALAQ stock**. Outflow weights reported:
FGC/FGCoop-guaranteed retail deposits **6.5%**; unguaranteed
retail **13%** up to R$ 1.5 million and **25%** above;
unguaranteed non-financial corporate funding **40%** (20% if
the counterparty balance is within FGC coverage); affiliated
cooperative deposits **25%**; other financial institutions
**100%**. E-money balances in payment accounts are not cash
outflows, and backing above the Resolução BCB nº 80
requirement may enter ALAQ if eligible (shortfall deducted).
Minimum: **70% from 1 July 2027, 100% from 1 July 2028** —
the timetable set in November 2026 by Resolução CMN
nº 5.348 and Resolução BCB nº 607 (both 19 November 2026),
which postponed the original January 2027 start (0.90, then
1.0 from July 2027) and exempted, until 31 December 2029 and
subject to notice by 1 July 2027, institutions with no
deposit/security funding balance, daily calculation still
mandatory. Sources read directly 12 December 2026: Let's
Money, 11 December 2026, and Mundo das Fintechs,
11 December 2026, concordant on the parameters above; the
BCB normative page for Resolução BCB nº 614 returned no
extractable text this round, so the primary text was not
read directly. Reading for BankProof: Brazil now has a
published, simplified liquidity ratio for smaller deposit-
takers with explicit run-off weights by funding type — a
ready-made, regulator-defined input schema for a liquidity
proof aimed below S1/S2, and the 40% cap on the central-bank
facility inside ALAQ is the same operational-readiness
concern the Basel LQY10 consultation raises (see round 103
block), expressed as a hard composition limit. **Canada:
OSFI final IRRBB Pillar 3 amendments, not previously
recorded.** OSFI (Office of the Superintendent of Financial
Institutions) published on 19 November 2026 final amendments
to its Pillar 3 disclosure guidelines for domestic
systemically important banks (D-SIBs) and small and medium-
sized banks (SMSBs), incorporating the Basel IRRBB
disclosure standard (DIS70) after a May 2026 consultation;
new disclosures (Table IRRBBA, Template IRRBB1 — ΔEVE and
ΔNII under supervisory shocks) take effect for **fiscal
Q4 2027** reporting periods, Category 1 SMSBs only in scope
(OSFI letter, 19 November 2026, read directly 12 December
2026; competitive-sensitivity removals — non-maturity-deposit
repricing items for D-SIBs, four non-parallel shock scenarios
for SMSBs — via secondary summaries, not the consultation
summary itself). No new machine-readable Pillar 3 final
standard appeared in search this round (BIS publications
list newest BCBS item remains the 8 December 2026 liquidity
consultation); CP 126/2025 still has no final rule (newest
source still 26 November 2026); US capital/GENIUS items
unchanged since round 123 in search results, Federal
Register publication still not located.

**Pipeline 2026–2027 — update of 13 December 2026 (round
153).** **Resolução BCB nº 614/2026 full text read —
closing round 143's open item in part.** The complete text
(arts. 1–38, English reproduction at RegAlert, read directly
13 December 2026; the BCB normative page itself still was
not read) confirms round 143's parameters and adds what the
press summaries did not carry: retail includes a
small-sized legal entity only if managed as a retail client,
with exposures and funding each below **R$ 5 million** and
revenue below the Resolução BCB nº 229/2022 art. 46, §3
limit, connected counterparties counted as one (art. 2);
collateralised wholesale funding weighs **0%** with
HQLA-eligible collateral and **100%** otherwise (art. 11);
specific wholesale funding weighs **100%** — securitisation
funding, LIG and other asset-guaranteed securities, COE and
similar structured notes, securities maturing within
30 days, **funding raised through third-party platforms**,
and DPGE maturing within 30 days absent a regulatory
renewal limit (0% if such a limit exists) (art. 14);
estimates are permitted for high-complexity daily
parameters, updated at least monthly or on a relevant
unexpected event, on consistent, verifiable, documented
criteria, with eligible parameters defined by the BCB
(art. 33); a detailed LCRS calculation report goes **to the
BCB** in the manner it establishes, daily-calculation inputs
kept available for at least **five years** (art. 35) — the
text imposes **no public or Relatório de Pilar 3 disclosure**
of LCRS results, answering round 143's open question as far
as this resolution goes. Art. 36 amends Circular
nº 3.749/2015 (full LCR) in parallel: other compulsory
reserves enter HQLA capped at **30% of total Tier 1 assets
in Brazil**, voluntary term deposits at the BCB become
HQLA, e-money backing above Resolução BCB nº 80 enters and
shortfall is deducted, the small-entity and third-party-
platform treatments are mirrored, and inflow weights for
securities and fund shares are restated (100%/75%/50% by
class); art. 37 revokes Circular 3.749 art. 17, §2; the
resolution **enters into force 1 July 2027** (art. 38).
Reading for BankProof: the simplified liquidity proof now
has a complete, article-level input schema, but its output
is supervisor-only reporting with a five-year input trail —
exactly the gap a public proof would fill, and the art. 33
estimates regime (monthly refresh, documented criteria) is
the freshness caveat any such proof must disclose. **US
final capital rules: crypto expressly out of scope — new
source.** PYMNTS (11 December 2026, read directly) reports
the 10 December finalisation (1,728 pages, effective
1 January 2028) declines at **page 712** to address capital
treatment of cryptoassets, tokenised assets and other
digital assets despite commenters urging risk-sensitive,
technology-neutral treatment; agencies considered it
outside the rulemaking's scope. **MercGroup Pilar 3
year-end guidance — new source in the docs** (published
9 December 2026, read directly): the capital-methodology
transition running to 2028 changes RWA components feeding
the Pilar 3 tables at the 2026 close; independent audit
does not opine on the Pilar 3 report as it does on the
financial statements, so credibility rests on a
reconciliation trail among Pilar 3, regulatory reporting
and audited statements, with methodology-vs-risk effects
separated in the qualitative narrative. Machine-readable
Pillar 3 final standard still unpublished in search
(13 December 2026; newest items remain the 1 October 2026
approval, "around year-end", and the 8 December liquidity
consultation); CP 126/2025 still has no final rule (newest
source still 26 November 2026).

**Pipeline 2026–2027 — update of 13 December 2026 (round
163).** **Japan: FSA draft Pillar 1/Pillar 3 amendments
introducing Basel prudent valuation (CAP50) — not
previously recorded in these docs.** On 8 December 2026
Japan's Financial Services Agency published for public
comment draft partial amendments to the capital-adequacy
notices (banks and bank holding companies, Pillar 1;
disclosure notice, Pillar 3, Attachment 3; leverage-ratio
notices; supplementary provisions), with opinions due by
15:00 on **8 January 2027** (FSA notice of 8 December
2026, read directly 13 December 2026 via RegAlert's
reproduction; the Japanese draft attachments themselves
were not read). The stated purpose is to introduce in
Japan the Basel Committee's Prudent Valuation Guidance
(PVG), Basel Framework chapter **CAP50**: for financial
instruments in the trading and banking books measured at
fair value, internationally active banks whose eligible
positions exceed an application threshold (threshold value
not stated in the notice summary — unverified) must build
fair-valuation governance, valuation-methodology and
model-management, and independent price-verification
frameworks, and where significant valuation uncertainty is
recognised, recognise regulatory valuation adjustments and
**deduct them from CET1**. Parallel amendments are
planned for Shinkin bank federations, ultimate designated
parent companies, Norinchukin Bank and Shoko Chukin Bank.
Reading for BankProof: this is the asset-side mirror of
the liability proof — a regulator-defined haircut for
positions whose fair value is uncertain, deducted from
the capital numerator and carried into the Pillar 3
disclosure notice. A solvency proof that commits to
liabilities but takes asset fair values at face value is
missing exactly this term; the proof schema should carry
the valuation adjustment as a named, signed line between
reported CET1 and prudent CET1, with the IPV framework as
its provenance. **EU Pillar 3 ESG ITS: datapoint counts
and voluntary-use position — new source.** Legiseye
(Ankit Palan, 10 December 2026, read directly) quantifies
the June 2026 draft's simplification, not previously
recorded with counts: large institutions **2,614 → 1,648
datapoints** (−37%); other listed institutions and large
subsidiaries **1,368**; SNCIs and other non-listed
institutions **269** (−84% vs large), centrally pre-filled
via the Pillar 3 Data Hub. It also records two points
absent from round 133's block: the August 2025 EBA
no-action letter recommends supervisors **deprioritise
enforcement** of specified ESG disclosures until the
amended standards enter into force, and the Commission
has indicated institutions may **voluntarily use** the
proposed templates if prepared, mandatory use remaining
subject to adoption — i.e. a three-state regime (existing
obligation, enforcement relief, voluntary early template)
that any disclosure-ingestion layer must distinguish
rather than treating "published template" as "in force".
**MercGroup LCRS note read in full** (published
12 December 2026; seen in search only in round 143):
concordant with rounds 143/153 on scope, 70%/100%
calendar and the 40% LLI cap, adding a preparation
reading — build the ALAQ composition, LLI-cap control,
30-day outflow methodology and reporting reconciliation
at the 2026 close, since the indicator is not itself
audited but rests on audited accounting and treasury
controls. Machine-readable Pillar 3 final standard still
unpublished in search (13 December 2026; newest items
remain the 1 October 2026 approval and the 8 December
liquidity consultation); CP 126/2025 still has no final
rule (newest source still 26 November 2026); CP 132/133
deadline still 24 February 2027.

**Pipeline 2026–2027 — update of 13 December 2026 (round
173).** **Japan prudent valuation (CAP50): threshold,
mechanics and application date — new source closing round
163's open items in part.** Tokyo Brief, "Japan's FSA
proposes CET1 deductions for uncertain fair values at large
banks" (December 2026; read in full 13 December 2026;
not previously in these docs) reports from the FSA draft
attachments that round 163 did not read: the applicability
threshold is **the larger of two figures, one of them
¥2 trillion** (the second figure is not stated in the
piece — still unverified), and the obligation arises when
the absolute fair-value total exceeds it at **two
consecutive period-ends**; the supplementary provisions
apply the notice from **1 April 2028**, with first-year
coverage turning on positions at **31 March 2027** (bank
or consolidated subsidiary above the threshold on that
date is caught from the application date; early
notification to the FSA Commissioner counts as filed on
that date). Mechanics: where independent market prices are
readily available, valuations run on them at least daily,
using the more conservative of bid/offer unless the bank
is a major market maker able to close out at mid;
independent price verification at least monthly where the
front office helps produce prices or model inputs;
adjustments reviewed for seven named factors — unrealised
credit spread, close-out uncertainty, operational risk,
early termination, investment and funding costs, future
administration costs, and model risk. The leverage-ratio
notices are amended in parallel (asset-related part of the
adjustment deducted in the on-balance-sheet asset
calculation), and the Pillar 3 side adds a qualitative
disclosure item on valuation-process controls plus a **new
template showing prudent valuation adjustments by risk
category**. No estimate of any bank's CET1 impact is
given. Reading for BankProof: the seven-factor list is a
ready-made decomposition for the valuation-adjustment line
proposed in round 163 — a proof schema can commit to the
adjustment by category, not only in total, and the
two-consecutive-period-ends trigger plus the 31 March
2027 look-back date show how a regulator dates entry into
a disclosure regime (a state machine with hysteresis, not
a single snapshot). **EU ESG ITS: same publisher, two
reference dates — source-quality datum.** A second Legiseye
piece of 10 December 2026 ("How Pillar 3 ESG disclosures
are changing under CRR III", read in full 13 December
2026; generative-AI drafting disclosed in the piece)
states the first reference date as **31 December 2026**
for most institutions (SNCIs 31 December 2027), without
mentioning the Commission's 25 November 2026 request,
recorded in round 163 from the same publisher's other
10 December piece, to resubmit with a first reference
date no earlier than 31 December 2027. Recorded as an
unresolved intra-publisher divergence; the Commission
letter position stands as the later-dated official act.
Machine-readable Pillar 3 final standard still unpublished
in search (13 December 2026; newest items remain the
1 October 2026 approval, "around year-end", and the
8 December liquidity consultation); CP 126/2025 still has
no final rule (newest source still 26 November 2026,
Vault Capital); CP 132/133 deadline still 24 February
2027; US final capital rules unchanged (OCC Bulletin
2026-63 / Federal Reserve release of 10 December 2026,
effective 1 January 2028; Federal Register publication
still not located); OSFI IRRBB Pillar 3 unchanged (final
amendments 19 November 2026, fiscal Q4 2027).

**Pipeline 2026–2027 — update of 13 December 2026 (round
183).** **BCB Resolutions nº 615 and 616/2026 — the
10 December sibling norms to nº 614, not previously
recorded.** JusAgora's roundup of the eight BCB
resolutions dated 10 December 2026 (read in full
13 December 2026; primary BCB/DOU texts not read) adds
two supervisor-reporting layers beside the LCRS
methodology of round 153. **Resolução BCB nº 616/2026**
defines monthly remittance to the BCB, by S1–S3
institutions (prudential-conglomerate leader on a
consolidated basis, standalone institutions, and
cooperative structures for their systems), of the
trading-book credit-risk RWA parcel (**RWADRC**) and
market-risk sensitivities (**RWASENS**: standardised-
approach sensitivities and capital requirement, plus
residual-risk notional and its RRAO charge), on
positions open at the last business day of the month;
the BCB may demand other periodicities or reference
dates, daily calculation under Resoluções BCB
nº 313/2023 and 470/2025 is not dispensed, supporting
documentation is kept five years, and a responsible
director must be designated. It enters into force
1 January 2027, first reference date January 2027, with
January–June 2027 remittances allowed until
30 July 2027. **Resolução BCB nº 615/2026** amends
Resolução BCB nº 69/2021 (regulatory-limit reporting)
with five new items: financing for virtual-asset
purchases by securities brokers/dealers, the RA minimum
requirement on an individual/subconsolidated basis
(Resolução BCB nº 478/2025), the amount allocated in
federal public securities (**MATPF**) by FGC-associated
institutions, municipal funding balances at credit
cooperatives, and peer-to-peer lending intermediation —
the last three due only from the March 2027 reference
date; the payment-institution exemption ends from
April 2027 for Type 1 conglomerates in S1/S2 and Type 3
in S2. Reading for BankProof: the supervisor's private
feed keeps getting finer (monthly market-risk
sensitivities, virtual-asset financing, FGC-linked
public-security allocation) while the public Relatório
de Pilar 3 stays quarterly — the asymmetry a public
proof addresses is widening in granularity, not only in
frequency, and MATPF is a named, reportable quantity
linking deposit-insurance funding to sovereign paper
that a proof schema can carry as a line item.
**EU Pillar 3 architecture in counts — new source.**
Line4 (Jess Luper, "Pillar 3 Reporting: ESG Disclosures
and the EBA Data Hub", updated 27 November 2026; read
in full 13 December 2026; vendor guide, not an official
text) quantifies what rounds 133/163/173 described
qualitatively: Implementing Regulation (EU) 2024/3172
templates travel as EBA modules — **CODIS 54 templates,
FINDIS 17, ESGDIS 13** (release 4.4 brings ESGDIS to
**8 templates** from the 31 December 2026 reference
date, per the guide — see the divergence below), plus
smaller G-SII/IRRBB/MREL-TLAC/remuneration modules;
since the June 2025 reference date non-SNCIs file
directly to the EBA Pillar 3 data hub (P3DH) via EUCLID
in **xBRL-CSV with a PDF narrative**, due the day
financial statements are published, SNCIs published by
the EBA from supervisory data, with a contact-persons
template (X 01.00) due 31 January yearly; the separate
ESG risk-data collection (EBA Decision **EBA/DC/498**,
templates D 01.00–D 10.00, semi-annual via national
supervisors) is called an interim solution, and the
guide records the EBA's 6 November 2026 statement that
its final reporting package **defers ESG supervisory
reporting until December 2028**. The same guide states
Brazil's key Pilar 3 tables (KM1, OV1, LIQ1, LIQ2) are
quarterly, due within **60 days** of quarter-end and
**90 days** of 31 December (Resolução BCB nº 54), and
contrasts Chile (quarterly, ≤15 days after the statement
of financial position) and Nigeria (semi-annual, to the
central bank within 30 days of statements) — recorded
as the guide's claims, not verified against the primary
rules this round. **Framework 4.4 phasing — third
source on the ESG date.** Cognitud, "EBA Reporting
Framework 4.4: ESG Disclosure Updates" (published
16 October 2026, updated 7 December 2026; read in full
13 December 2026) records phase 1 (October 2026:
IFRS 18-aligned FINREP, updated Pillar 3, FRTB
disclosure templates integrated into the DPM) and
phase 2 (expected early 2027, supervisory-reporting
simplification), FINREP first reference date
31 March 2027, and — like the second Legiseye piece in
round 173 — states the updated Pillar 3 ESG first
reference date as 31 December 2026 (SNCIs
31 December 2027) with no mention of the Commission's
25 November 2026 resubmission request; the divergence
recorded in round 173 therefore now spans three
secondary sources against the Commission-letter
position, which still stands. Machine-readable Pillar 3
final standard still unpublished in search
(13 December 2026; newest items remain the
1 October 2026 approval, "around year-end", and the
8 December liquidity consultation); CP 126/2025 still
has no final rule (newest source still 26 November
2026, Vault Capital); Japan CAP50 second threshold
figure still not located (Tokyo Brief remains the only
source stating the ¥2 trillion figure).

**Pipeline 2026–2027 — update of 13 December 2026 (round
193).** **Resolução BCB nº 615/2026 read in (translated)
full text, plus an independent analysis — the SPSAV
exemption end round 183 missed.** RegAlert's reproduction
of the resolution (added 10 December 2026, read in full
13 December 2026; the BCB normative page itself returned
no extractable text this round) gives the operative
wording round 183's JusAgora roundup lacked: the five new
items are art. 3, X–XIV of Resolução BCB nº 69/2021 —
X virtual-asset purchase financing (brokers/dealers, at
grant date), XI RA minimum individual/subconsolidated
(Resolução BCB nº 478/2025; S1/S2, except standalone
institutions outside a prudential conglomerate), XII
MATPF for FGC-associated institutions listed in art. 11
of Annex I to Resolução nº 4.222/2013, XIII municipal
funding at credit cooperatives, XIV P2P-intermediated
loans for the same-creditor/same-debtor exposure limit —
XII–XIV due only from the March 2027 base date, X–XI with
no later base date assigned. Art. 7 as amended also ends
an exemption round 183 did not record: virtual-asset
service providers (SPSAVs) are exempt only for base dates
**before January 2027**, so they enter regulatory-limit
reporting from the January 2027 base date, ahead of the
March categories and the April 2027 payment-institution
carve-out (Type 1 S1/S2, Type 3 S2). Signed by the
Directors of Supervision and Regulation, in force on
publication. Atlas by Pimlico (11 December 2026, read in
full) independently confirms the five items, dates and
carve-outs, and adds the sequence: from 1 January 2027
Resolução BCB nº 580/2026 places SPSAVs and conglomerates
they lead under Type 3 prudential rules and Resolução
BCB nº 584/2026 brings virtual-asset services into BCB
fraud-prevention procedures — so January 2027 is a triple
perimeter step (prudential type, fraud procedures, limit
reporting), not only an authorisation milestone. Source-
quality note: RegAlert's own machine-generated summary
inverts the SPSAV point ("must report on base dates
before January 2027"); its reproduced body text and Atlas
agree the exemption is what ends then — summaries of
negated exemptions are exactly where machine paraphrase
flips meaning, and a proof-ingestion layer must key on
operative text, not summaries. **Brazilian Pilar 3
mechanics — vendor library page read in full.** Line4's
Relatório de Pilar 3 page (last checked 20 November 2026,
read in full 13 December 2026) verifies against
Resolução BCB nº 54/2020 the 60/90-day deadlines round
183 recorded as guide claims (art. 22, §2: 60 days from
31 March/30 June/30 September, 90 from 31 December;
key tables KM1/OV1/LR2/LIQ1/LIQ2 quarterly, others
half-yearly/yearly), and adds mechanics not previously in
these docs: S1–S4 institutions and Type 3 conglomerates
in S2–S4 publish on their own websites (arts. 1–2), in
one public place, fixed- or flexible-format tables, kept
online **five years** (arts. 3, 23), file format not
stated on the pages read; the library lists **no
templates** for the return and found **no published
validation rules**, and the BCB **does not collect the
reports into one dataset** — each firm publishes its own.
Reading for BankProof: the public layer is not merely
quarterly and late, it is uncollected, unvalidated in
public and format-unspecified, while the private layer
(615/616) gains monthly, itemised, dated obligations —
the gap a signed, machine-readable, centrally verifiable
proof fills is now documented at the level of collection
mechanics, not only frequency. Machine-readable Pillar 3
final standard still unpublished in search (13 December
2026; newest remain the 1 October 2026 approval, "around
year-end", and the 8 December liquidity consultation);
CP 126/2025 still has no final rule (newest source still
26 November 2026, Vault Capital); CP 132/133 deadline
still 24 February 2027; EU ESG divergence unchanged
(secondary sources still stating 31 December 2026 against
the Commission resubmission position).

**Pipeline 2026–2027 — update of 14 December 2026 (round
203).** **Japan: FSA equity-interest consolidation draft —
not previously recorded in these docs.** Atlas by Pimlico
(read in full 14 December 2026; FSA draft amendments
published 18 November 2026) reports a second Japanese
Pillar 1/Pillar 3 package beside the CAP50 prudent-
valuation draft of round 163: banks and other financial
businesses would be allowed to consolidate funds under
their control **according to their equity interests**,
under the government's "Financial Strategy for Promoting
Growth Investment", amending the Banking Act Enforcement
Ordinance, the capital-adequacy notifications, the Pillar 3
disclosure rules and the supervisory guidelines (14
attachments; notification forms for starting or suspending
equity-interest consolidation). Two points matter for a
proof schema: the draft **clarifies that the consolidation
scope for liquidity, leverage and TLAC is the same scope
used for the capital adequacy ratio**, and it adjusts
**expired transitional items in the Pillar 3 disclosure
formats for banks using domestic standards**; a separate
part revises the definition of internationally active banks
within bank holding companies, with related Pillar 3
liquidity-disclosure amendments. Proposals, not final
rules: comments by 15:00 on **18 December 2026**, effect
proposed for **31 March 2027**. Reading for BankProof:
consolidation scope is a proof input, not a footnote — a
solvency proof must state which entities are inside the
perimeter and by what method (full vs equity-interest),
because the same fund can enter capital, liquidity,
leverage and TLAC at different weights; Japan aligning the
four scopes to the capital scope is the regulator removing
exactly that ambiguity, and the expired-transitional-item
cleanup is the template-versioning problem of §3.4.5 in
another jurisdiction. **Resolução BCB nº 618/2026 — the
accounting sibling of 614–616, not previously recorded.**
RegAlert's reproduction of the operative text (session of
10 December 2026, read in full 14 December 2026; primary
BCB/DOU Portuguese text not read) amends Resolução BCB
nº 352/2023 and nº 15/2020: art. 22 gains §§7–9 allowing,
exceptionally, a rate other than the originally contracted
effective interest rate for the present value of
**restructured financial instruments** whose characteristics
make the original rate inconsistent, with the BCB to define
the instruments and the rate from market rates for similar
operations; new art. 95-A permits the **renegotiated
effective interest rate until 31 December 2027**, users
owing by **30 June 2027** a specific full-adoption plan
submitted to internal audit and approved by the board;
hedge operations are reclassified into the new categories
on **1 January 2028** (redefinition permitted, art. 99);
Cosif consolidated statements remain permitted alongside
the international standard until fiscal 2028 (art. 100);
deferred-tax-asset conditions are restated (Res. 15,
arts. 4 and 6-A). In force on publication for arts. 95-A
and 108, **1 January 2027** for the rest. Reading for
BankProof: this is the Brazilian valuation-adjustment term
beside Japan's CAP50 — for a year, two present values of
the same restructured cash flows (original vs renegotiated
rate) are both lawful, and the difference flows into
provisions, equity and therefore the CC1/KM1 numerator;
a proof that commits to the liability stock but not to
which discount rate produced the asset side can be
arithmetically perfect and economically ambiguous, so the
rate basis and the adoption-plan status belong in the
proof's provenance. **Resolução BCB nº 616/2026 operative
text read** (RegAlert reproduction, read in full
14 December 2026), confirming round 183's JusAgora-based
account in every particular checked — S1–S3, monthly
RWADRC/RWASENS on last-business-day positions, January
2027 first reference date, January–June 2027 remittances
by 30 July 2027, five-year retention, designated director
(art. 5, §§1–2: other functions allowed absent conflict;
registration kept current in the BCB system), form and
deadline still to be set by the BCB (art. 6), in force
1 January 2027 (art. 7) — closing part of round 193's
"primary texts not read" item, in translation only.
Machine-readable Pillar 3 final standard still unpublished
in search (14 December 2026; newest remain the 1 October
2026 approval and the 8 December liquidity consultation);
CP 126/2025 still has no final rule (newest source still
26 November 2026, Vault Capital); CP 132/133 deadline
still 24 February 2027; Resolução BCB nº 617/2026
(dynamic-boleto clocks, 10 December 2026) is payments,
not disclosure.


**Pipeline 2026–2027 — update of 14 December 2026 (round
213).** **Resoluções BCB nº 619–621/2026 — the internal
siblings of 614–618, not previously recorded.** JusAgora's
roundup of the eight resolutions dated 10 December 2026
(read in full 14 December 2026; primary BCB/DOU texts not
read) completes the sequence rounds 183/193/203 covered
only to 618: **619** amends the BCB Information Governance
Policy (Res. BCB 249/2022) and the Information Governance
Committee (CGI) regulation (Res. BCB 250/2022) — the
compliance audit of regulated information is henceforth
coordinated by the Director of Supervision, who drafts,
proposes and publishes the Compliance Audit Regulation
defining procedures for information-curator units and
curation agents; compliance-audit agents gain the task of
supporting corrective, coercive and punitive measures
against audited entities; the CGI gains power to resolve
doubts, conflicts and omissions in applying the policy;
in force **1 January 2027**. **620** issues the BCB
Integrated Risk Management Policy (PGR-BCB), revoking
Res. BCB 70/2021, in force on publication; **621**
institutes the BCB Business Continuity Management Policy
(PGCN-BCB), likewise internal. Reading for BankProof:
619 is the supervisor auditing its own regulated-
information pipeline — who curates each series, under what
procedure, with what sanction path — in the same week it
imposed monthly RWADRC/RWASENS remittance (616) and
expanded limit reporting (615). A public proof layer needs
the same three artefacts for itself: a named curator per
series, a published audit regulation, and a conflict/
omission arbiter; without them, a disputed proof value
has no procedural home, only an argument. **EBA
Reporting Framework 4.4 Phase 1 package — new source with
dates the docs lacked.** UVA Partners (Shim Jongseob,
published 16 October 2026, updated 15 November 2026; read
in full 14 December 2026) records the Phase 1 final
technical package published **12 October 2026** (DPM,
XBRL taxonomy and validation rules finalised for Pillar 3
ESG, equity-exposure and shadow-banking disclosure,
EBA/ITS/2026/02; draft consulted 24 July–24 August 2026),
the 6 November 2026 Phase 2 rescheduling (first reference
date Q3 2027 → **December 2028**, final DPM/XBRL/validation
package due early 2027) and IFRS 18-aligned FINREP first
reference **31 March 2027**. The same page's FAQ still
states the superseded Phase 2 date (Q3 2027) against its
own updated body — a worked example of why ingestion must
version by section and update date, not by page. The
31 December 2026 / 31 December 2027 ESG reference dates
and the SNCI Data Hub deferral confirm rounds 163/173/183;
the Commission resubmission divergence stands.
**Comparability criteria for machine-readable disclosure —
new source.** Open Variable, "A bank disclosure is only
useful if it can be compared" (published 4 October 2026;
read in full 14 December 2026) states the test the final
Basel standard must pass beyond extraction: the same
measure identifiable across institutions, periods and
reporting boundaries, with period, unit, consolidation
boundary and definition carried with each value and a way
to recognise restatements; approval (1 October 2026) and
publication (expected around year-end) are separate
milestones, and national implementation is a third.
Reading for BankProof: these five fields are the minimum
provenance tuple for every ingested Pillar 3 cell, and
the restatement-recognition requirement is exactly what
the MED/SPI revision findings in the Pix rounds show
official series currently lack. Machine-readable Pillar 3
final standard still unpublished in search
(14 December 2026; newest remain the 1 October 2026
approval and the 8 December liquidity consultation);
CP 126/2025 still has no final rule; CP 132/133 deadline
still 24 February 2027.

**Pipeline 2026–2027 — update of 14 December 2026 (round
223).** **PRA PS11/26 — primary text read, not previously
recorded.** Bank of England/PRA, "PS11/26 – Disclosure:
resolvability resources, capital distribution constraints
and the basis for firm Pillar 3 disclosure" (March 2026;
read directly 14 December 2026) finalises CP16/25 with no
changes to draft policy (minor corrections only; two
consultation responses): standardised MREL disclosure
templates aligned with BCBS TLAC formats but adapted for
the UK, replacing free-form disclosure and widened to
mid-tier MREL firms (UK KM2 annually for mid-tier, vs
quarterly for Article 92a/O-SII firms; average-MREL
disclosure only where the MREL requirement is constrained
by the leverage ratio); a qualitative capital-distribution-
constraint narrative in UK CC1; and a requirement for firms
to state the basis on which their Pillar 3 disclosures are
prepared — which regime applies, hence which disclosures
to expect and at what frequency. Implementation
**1 January 2027**, first reference date the period ending
**31 December 2026**, first disclosures from H1 2027.
Reading for BankProof: "state your disclosure basis" is a
regulator-mandated provenance declaration — the same field
round 213's comparability tuple demands per cell, here
required per firm; a proof layer should carry it per
series. **Cross-jurisdiction review checklist — new
independent source.** RiskHub, "A Banker's Checklist for
Reviewing Regulatory Reporting, Capital and Disclosure
Across Jurisdictions" (published 11 December 2026, updated
12 December 2026; read in full 14 December 2026) works one
synthetic €10bn portfolio through EU/UK/US rulebooks:
IRB RWA €5,400m vs standardised €8,860m, so the output
floor binds from 2028 on the EU phase-in (60% in 2027
leaves €5,400m; 65% in 2028 gives €5,759m; 72.5% in 2030
gives €6,423.5m) and a constant €600m CET1 falls from
11.11% to 9.34% (−177bp) with no change in the business —
arithmetic re-performed this round and correct. Its
disclosure tests restate the three-way tie (supervisory
return ↔ Pillar 3 key metrics ↔ financial-statement
capital note; differences explainable by scope or date,
not arithmetic), taxonomy-version pinning, three-cell
ledger-to-return tracing, and distance-to-distribution-
restriction expressed in CET1 terms. Reading for
BankProof: the worked example is the quantitative form of
"same Basel text, different number" — every published
ratio needs its rulebook, version, phase-in factor and
reference date attached, or a phase-in step reads as
deterioration. NOT new: machine-readable Pillar 3 final
standard still unpublished in search 14 December 2026
(newest: 1 October 2026 approval, "around year-end");
CP 126/2025 still no final rule; CP 132/133 deadline
24 February 2027 unchanged; OSFI IRRBB amendments,
Legiseye ESG datapoint counts and ProcTracker CP 133
already in docs.

**Pipeline 2026–2027 — update of 14 December 2026 (round
233).** **Legal status is a five-date tuple, not a label —
new independent source.** Bogdanova, "Basel Standards and
National Implementation" (lawbybogdanova.com, monograph
with evidence cutoff 29 November 2026; read directly
14 December 2026) separates a standard's publication,
adoption by a competent national authority, legal
commencement, bank-level application and actual
supervisory enforcement, and states the unit of analysis
as a particular norm, applied to a particular class of
institutions, on a particular date, by an authority whose
powers are legally established. On disclosure specifically:
its value depends on definitions, frequency, comparability,
institutional accountability and sanctions or correction
mechanisms, and an approved international initiative
scheduled for publication (the October 2026 machine-readable
Pillar 3 approval) is not a binding domestic duty already
in force. Recorded limitation: the 29 November cutoff means
the source does not cover the US final capital rule of
10 December 2026 already recorded in this document, so it
is evidence for the legal-status method, not for current US
law. Reading for BankProof: every ingested Pillar 3 cell
needs the five-date status tuple beside round 213's
provenance tuple, or a consultation, an approved-but-
unpublished standard and an in-force duty collapse into one
"Basel" flag. **Machine-readable ≠ interoperable — new
independent source.** Contextual Solutions, "Machine-Readable
Banking Disclosure: What Basel's Pillar 3 Standard Means"
(published 4 October 2026; read directly 14 December 2026)
records that the December 2025 consultation proposed a
standardised machine-readable format for quantitative
Pillar 3 information without changing the underlying
disclosure requirements, with national supervisors to
determine publication on individual bank websites or
through central repositories; it also notes the GFMA/IIF/
ISDA joint response (already in these docs) warning that
divergent interpretations and parallel taxonomies could
create complexity and cost, and that machine-readable
disclosure makes inconsistencies easier to identify, raising
the weight of data lineage, definitions and controls.
Reading for BankProof: channel choice (bank site vs central
repository) is itself a provenance field — Brazil's
firm-by-firm publication under Resolução BCB 54 is one
choice, the EBA Pillar 3 Data Hub another — and a proof
layer must record which channel a value came from, since
the correction path differs. NOT new: machine-readable
Pillar 3 final standard still unpublished in search
14 December 2026 (newest: 1 October 2026 approval, "around
year-end"); CP 132/133 deadline 24 February 2027 unchanged;
EBA ESG ITS delay (Legiseye, 10 December 2026) and
ProcTracker CP 133 already in docs.

**Pipeline 2026–2027 — update of 15 December 2026 (round
243).** **Formal compliance ≠ market discipline in Brazil —
new independent source.** Costa & Cavalcante, "Credit Risk
Management in Brazilian Banks and Credit Unions: A Multiple
Case Study on Pillar 3 Disclosures and Their Effectiveness
for Market Discipline" (E&S Journal, 2026,
doi:10.22167/2675-6528-202603221; read directly
15 December 2026) compares the 2023–2024 Pillar 3 reports
of an anonymous S1 commercial bank and an anonymous large
credit cooperative under the same BCB framework. Both
formally complied; neither fully served external assessment:
the bank's high technical detail hindered non-specialist
comprehension ("opaque transparency"), while the
cooperative's accessible language came with less analytical
depth on credit exposure and capital structure. Recorded
limitations: the article derives from an undergraduate final
course work adapted with an AI text-synthesis tool, covers
two anonymous institutions, and its institution-level figures
are not reproduced here (synthetic-data rule). Reading for
BankProof: a proof layer that only adds machine-readable
density repeats the S1 failure mode — the intelligible layer
(what changed, what it means, what to check) is part of the
disclosure, not marketing on top of it. **Incorporation by
reference — new primary source.** APRA, Banking (prudential
standard) determination No. 6 of 2026 (made 8 May 2026,
registered 18 May 2026 as F2026L00591, commences
1 January 2027; explanatory statement read directly
15 December 2026) replaces Prudential Standard APS 330
Public Disclosure: locally incorporated significant
financial institutions must make the disclosures in the BCBS
DIS standard "as it exists from time to time", subject to
Australian modifications; quantitative disclosures must be
machine-readable (e.g. CSV or Excel) in an identifiable
"Regulatory Disclosures" website section; a board-approved
disclosure policy, accountable-person attestation and an
APRA power to require rectification or an independent audit
supply the accountability chain; proprietary/confidential or
personal information may be withheld; new paragraphs cover
disclosure after APRA's removal of AT1 capital. Reading for
BankProof: incorporation by reference makes the applicable
DIS version a moving target — every ingested cell needs the
DIS version in force on its reference date pinned beside
round 233's five-date tuple, or a later DIS revision
silently rewrites what a past disclosure meant. **Absence
has semantics — new independent source.** RiskHub, "Data,
Methodology and Interpretation: Proportionality in
Disclosure" (published 23 November 2026, updated
3 December 2026; read directly 15 December 2026) works the
EU classification (large / SNCI nine-condition test /
other, crossed with listed — any listed security, debt
included — and G-SII) into the EBA's seven-column frequency
grid under CRR Articles 433a–433c, and separates three kinds
of silence: *not required* (the bank's column does not owe
the template — design, not concealment), *omitted* (owed
but withheld for immateriality or confidentiality, which
Article 432 requires be explained with more general
information instead; own funds and remuneration can never
be omitted), and *derived* (SNCI figures published by the
EBA from COREP supervisory returns, not prepared by the
bank as disclosure). It also notes the disclosure regulation
(Implementing Regulation (EU) 2024/3172) has no
change-of-status rule, unlike supervisory reporting.
Reading for BankProof: a missing template is uninterpretable
without the institution's category column and the absence
type — both belong in the provenance tuple, and an
unexplained absence in a column that owes the item is the
only one of the three that is itself a finding. NOT new:
machine-readable Pillar 3 final standard still unpublished
in search 15 December 2026 (newest: 1 October 2026
approval, "around year-end"); CP 132/133 deadline
24 February 2027 unchanged.

**Pipeline 2026–2027 — update of 15 December 2026 (round
253).** **Comparability is a provenance property — new
independent source.** Open Variable, "A bank disclosure is
only useful if it can be compared" (published 4 October
2026; read directly 15 December 2026) reads the Basel
Committee's 1 October 2026 approval of the final
machine-readable Pillar 3 standard and separates approval
from publication, national implementation and bank
compliance. Its argument: a structured field removes
extraction friction but does not settle what the number
covers — comparison also needs reporting period, unit,
consolidation boundary and definition, plus a way to
recognise restatements; two cells both labelled
"operational loss" with different periods, categories or
coverage create a misleading comparison if placed side by
side. The strongest test it proposes is a reproducible
comparison whose numbers trace back to the published
records. Reading for BankProof: this converges with round
243's tuple (DIS version, category column, absence type)
and adds restatement recognition as a first-class field —
a restated cell must supersede, never silently replace,
its predecessor, and the proof must name which vintage it
checked. **Consumer-facing reading of CP 132/133 — new
independent source.** Credited, "Nova regra do cartão de
crédito: o que muda em 2027" (published 2 December 2026;
read directly 15 December 2026) confirms from the
consumer side that Editais BCB 132/133 remain 90-day
public-consultation proposals (standardised CFI method;
Pillar 3 disclosure of risk criteria and loan distribution
by income-commitment band), that no single official
income-commitment percentage exists yet, and that
Res. CMN 5.349 already obliges banks from July 2027 to
compute each client's CFI, define high/excessive bands and
restrict new debt raising the commitment of clients in the
excessive band. Reading for BankProof: the Pillar 3
distribution CP 133 would publish is only as comparable as
the CFI definition CP 132 standardises — the two
consultations are one disclosure system, and ingesting the
distribution without the CFI methodology version repeats
the Open Variable failure mode. NOT new: machine-readable
Pillar 3 final standard still unpublished in search
15 December 2026; CP 132/133 deadline 24 February 2027
unchanged; EBA ESG ITS (EBA/ITS/2026/02) unchanged.

**Pipeline 2026–2027 — update of 16 December 2026 (round
289).** **First RCAP assessment of the December 2017 RWA
revisions — Hong Kong SAR compliant (15 December 2026),
with a material transition-clock finding.** The Basel
Committee's media release of 15 December 2026 (read
directly) publishes the RCAP assessment of Hong Kong
SAR's implementation of the Basel III credit and
operational risk-weighted asset standards: overall grade
**compliant**, the highest, and explicitly the first
jurisdictional assessment of the December 2017 RWA
revisions; market-risk and output-floor assessments
follow once credit/operational reviews complete. The
Global Banker (published 16 December 2026, read
directly; secondary, documents used listed) reports the
component detail the release omits: three of four
components compliant, the standardised approach to
credit risk **largely compliant** on one material and
twelve non-material findings, team led by Steven Maijoor
(De Nederlandsche Bank). The material finding is a
transition-clock dispute: Basel bars ratings embedding
implicit government support for exposures to banks,
allowing up to five years' transition from 1 January
2023; Hong Kong implemented on 1 January 2025 and ran
the full five years from local adoption, ending
1 January 2030 — two years past Basel's cut-off — and
the assessors measured the relief against Basel's
original end date, not the local start. The HKMA called
the parallel shift "a conscious decision" and estimated
low impact on a five-bank sample, but that estimate
assumed a planned portfolio adjustment by the most
affected bank; the Basel method grades balance sheets
as they stand, so the finding is material for the whole
transition. **ECB extension lands one day inside the
Basel limit (14 December 2026).** The ECB's press
release of 14 December 2026 (read directly) extends to
31 December 2027 the transitional arrangement letting
banks use ECAI ratings that assume implicit government
support for exposures to institutions (amending
Regulation (EU) 2016/445 and Guideline (EU) 2017/697;
CRR art. 138(g) prohibition, art. 495e transition
available to 31 December 2029 at the latest). The ECB
had set 1 January 2027 in its 2025 options-and-
discretions review because ECAIs needed methodology
time; several now publish support-free ratings, the EBA
clarified the same day that existing ECAI mappings apply
to them, and the extra year is for banks' systems. The
Global Banker's reading: after Hong Kong, using the EU
headroom to 2029 would knowingly choose a deviation
already classed material. Reading for BankProof: (i) a
transition is a dated state, not a duration — the proof's
provenance tuple needs the relief's Basel end date and
the jurisdiction's chosen end date as separate fields,
because the same five-year relief is compliant or
material depending on which clock it is measured
against; a Pillar 3 cell computed under a relief must
name the relief, its basis and its expiry, or two banks'
identical risk weights are not the same number. (ii)
"Planned adjustment" is not evidence: RCAP grades the
balance sheet as it stands, which is exactly the
discipline a daily proof enforces mechanically — a
committed snapshot cannot borrow credibility from an
intended future portfolio. (iii) Support-assuming
ratings are a disclosure-basis problem of the same kind
as round 213's tuple: the rating's support assumption is
part of the number's definition and belongs in the
committed metadata. NOT new: machine-readable Pillar 3
final standard still unpublished in search 16 December
2026 (newest remains the 1 October 2026 approval,
"around year-end"); CP 132/133 deadline 24 February
2027 unchanged; no new BCB prudential act located since
round 253 (Res. BCB 626/2026, 15 December 2026, concerns
consortium administrators, outside this topic).


**Pipeline 2026–2027 — update of 16 December 2026 (round
299).** **A central hub does not validate what it
publishes — new independent sources.** PwC Deutschland,
"ECB and EBA sharpen the roadmap for the future of
reporting" (Regulatory Blog article 258120, 30 November
2026; read directly 16 December 2026) reports the EBA's
11–13 November 2026 workshop clarifications on the
Pillar 3 Data Hub: since January 2026 the platform gives
central access for "large" and "other" institutions, with
bulk downloads, automatic publication notifications and
key-metric dashboards intended as further features; for
small and non-complex institutions (SNCIs) the EBA
intends to calculate and publish the quantitative
disclosure itself from supervisory reporting already
submitted, the first publication — originally planned for
end-2026 — could slip to early 2027 to allow pilot
testing of the calculations, a reduced scope is envisaged
for 2027 and the full quantitative requirements for
2028; and, on data quality, the EBA does not currently
plan blocking business validation rules for publication
through the hub, so institutions remain responsible for
the accuracy of what is submitted. The same piece
records that the European Commission had not yet adopted
the revised Pillar 3 ESG disclosure ITS submitted in
June 2026, that scope and application dates were still
under discussion, and that the published technical
packages do not by themselves create an obligation to
apply the requirements. Baker Tilly Deutschland, "Pillar
3 Data Hub: What Changes for Small Banks" (published
24 November 2026, updated 25 November 2026; read
directly 16 December 2026) supplies the institutional
side: for SNCIs, CRR art. 434(4) makes the EBA publish
the art. 433b disclosures from the art. 430 supervisory
reports, initially the art. 447 key metrics (EU KM1 for
the 31 December 2025 reference date from Q4 2026) and
later art. 449a ESG; listed SNCIs keep publishing the
rest themselves during the transition, with the full set
aimed at the 31 December 2027 reference date and first
central publication in 2028; the design rests on
consultation papers (EBA/DP/2026/02 of 8 June 2026 and
EBA/CP/2026/07 of 10 April 2026), so processes and dates
are preliminary proposals; and removing the stand-alone
report does not remove responsibility — completeness,
accuracy and timely submission stay with the institution,
while every supervisory-reporting error becomes publicly
visible. Recorded limitation: both are secondary
readings of workshop statements and consultation
papers, not the EBA's own final texts, and the possible
early-2027 slip is reported as a possibility, not a
decision. Reading for BankProof: (i) centralisation
changes who renders the disclosure, not who answers for
it, and a hub without blocking validation will faithfully
publish a wrong number — the proof layer's value is
precisely the check the hub declines to perform, and its
provenance tuple needs a "who calculated this cell"
field (institution, supervisor, or hub from supervisory
data), because the correction path and the responsible
party differ in each case; (ii) derived disclosure
(round 243's third kind of silence) now has a timetable
and a scope ramp — reduced in 2027, full in 2028 — so an
ingested SNCI cell must carry its derivation scope, or a
2027 reduced set reads as missing templates; (iii) a
published technical package is not a duty (the ESG ITS
point), which is round 233's five-date tuple again:
package, adoption, commencement, application and
enforcement are five different dates. NOT new:
machine-readable Pillar 3 final standard still
unpublished in search 16 December 2026 (newest remains
the 1 October 2026 approval, "around year-end");
CP 132/133 deadline 24 February 2027 unchanged; no new
BCB prudential act on this topic located since round 289.

**Pipeline 2026–2027 — update of 16 December 2026 (round
309).** **An averaged ratio hides its own recent movement,
and the archive is what recovers it — new independent
source.** RiskHub, "How Can Treasury Teams Use Regulatory
Disclosure Market Discipline And Best Practices?"
(published 6 December 2026, updated the same day; read
directly 16 December 2026) works a five-factor
counterparty scorecard for unsecured interbank placements
built only from public Pillar 3 disclosures, on fictional
EU banks (all figures simulated, thresholds stated as
illustrative practice, not regulation). Its load-bearing
point is the EU LCR's construction: CRR art. 451a(2)
requires the average LCR based on end-of-month
observations over the preceding 12 months, whereas Basel
LIQ1 uses simple averages of daily observations over the
previous quarter and the US rule (12 CFR 249.91, as cited
there) daily averages over the calendar quarter — so an
EU/UK figure and a US/Basel figure for the same reference
date measure different windows and are not like for like.
The recovery identity it derives: when a new quarter's
12-month average is published, three month-ends enter and
three leave, so the newest three month-ends sit four times
the quarterly change in the published average away from
the three that dropped out; approximating the dropped
three by the average published a year earlier estimates
the recent position. In its worked example a published
150.4% (down 10.14 points in a quarter) implies an
estimated 122.6% for the newest three month-ends against
a simulated truth of 122.7% and a latest month-end of
116.3% — the published figure, correctly computed,
overstates the recent position by almost 28 points, and
the lag test cuts the fictional placement limit from
EUR 150 million/3 months to EUR 50 million/1 month. The
same piece independently corroborates round 299's hub
finding from the consumer side: the EBA hub (live
28 January 2026, submissions from 26 January) shows
figures "exactly as reported" — it collects and displays,
it does not validate — and lists the disclosure limits a
lender faces (newest month-end up to two months old at
reading, single all-currency group figure, consolidated
assets possibly trapped in subsidiaries, assurance at
management-commentary level not full audit, smaller
institutions less frequent). Reading for BankProof:
(i) an average is a window, not a value — the proof's
provenance tuple needs the averaging window and
observation frequency (12 month-ends vs daily-quarter)
as fields, because two identical LCR cells from
different regimes are different measurements, the same
class of error as round 289's transition clock;
(ii) the lag identity only works for a reader who kept
last year's disclosure — discarding old vintages destroys
information the current cell cannot reproduce, which is
the consumer-side argument for the proof archive keeping
every vintage addressable (round 253's restatement field,
now with a worked cost); (iii) silence scored as risk
(their rubric scores missing concentration/transferability
disclosure at 2 of 5, not neutral) is round 243's absence
taxonomy applied by a market user, not a supervisor.
**A same-day source presents a contested date as settled
— new independent source, recorded as divergence.**
PwC Malta, "How Pillar 3 ESG disclosures are changing
under CRR III" (10 December 2026; read directly
16 December 2026; the page discloses generative AI was
used to draft it) states the EBA/ITS/2026/02 framework
plainly: scope extends beyond large listed institutions
to all institutions differentiated by type and size,
first reference date 31 December 2026 for most
institutions, SNCIs 31 December 2027 with central
pre-filling through the Pillar 3 Data Hub, EU Taxonomy
GAR/BTAR templates and the top-20 carbon-intensive
exposures template removed, alignment with ESRS and the
draft ESG reporting ITS. It does not mention the
European Commission's 25 November 2026 letter asking the
EBA to resubmit at a later stage with a first reference
date no earlier than 31 December 2027 (Legiseye,
10 December 2026, already in these docs) — so two
sources dated the same day present the 31 December 2026
reference date as, respectively, the framework's date
and a date no longer to be treated as confirmed. Neither
is the Commission's or the EBA's own text; the divergence
is recorded, not resolved, and the date stays contested
in these docs until a primary text settles it. Reading
for BankProof: a reference date carried without its
adoption state is round 233's five-date tuple failing in
the wild — an ingested template must name which of
package/adoption/commencement/application/enforcement
its date belongs to, or a contested date reads as a
duty. NOT new: machine-readable Pillar 3 final standard
still unpublished in search 16 December 2026 (newest
remains the 1 October 2026 approval, "around year-end");
CP 132/133 deadline 24 February 2027 unchanged; no new
BCB prudential act on this topic located since round 299
(Res. BCB 613/2026 on SPB infrastructures, already
recorded as adjacent).

**Pipeline 2026–2027 — update of 16 December 2026
(round 319, 30th queue-#4 pass).** New independent
source read directly, contesting the framing of the
25 November 2026 household-indebtedness package
(Res. CMN 5.349/5.350; Res. BCB 608/610; CP 132/133,
all recorded above): Recifes.net (varejo.news),
"O endividamento das famílias na agenda prudencial
do Banco Central", published 9 December 2026 and
updated 16 December 2026 15:41 -03, read directly.
Its claims, recorded as analysis, not as BCB text:
(i) the package has a macroprudential diagnosis but
predominantly microprudential/conduct instruments —
CFI computation, institution-set high/excessive-risk
thresholds and the exposure limit as a proportion of
Patrimônio de Referência protect each creditor's own
balance sheet, and nothing guarantees the sum of
institutional risk appetites matches what the system
can carry; (ii) the CP 133 Pillar 3 disclosure of
credit distribution by CFI bands bets on Basel
market discipline, whose reach the piece argues is
limited — FGC coverage reduces retail depositors'
incentive to monitor portfolios, and shareholders,
unsecured creditors and rating agencies react to each
institution separately; (iii) alongside CP 132 the
BCB opened a call for input (tomada de subsídios) on
a regulatory CFI cap — a borrower-based measure of
the kind the IMF and World Bank recommended to
Brazil in the FSAP published in July 2026 — which
would bind the borrower against the system as a
whole, unlike per-institution thresholds; the BCB
has not decided to adopt it; (iv) a fixed cap would
tighten exactly in a downturn (income falls, rates
rise), so IMF work on international experience
recommends temporary flexibilisation of DSTI limits,
and CP 132 already excludes cost/CFI-reducing
renegotiations, portabilities and substitutions from
the excessive-risk restriction; (v) quantitative
restrictions tend to displace credit outside the
regulated perimeter — the package answers portfolio
sales (assignor keeps reporting to the SCR and
retains part of the risk) but direct origination by
unregulated lenders remains unanswered; (vi) the
conservative income-estimation rule (lower of mean,
median of 12 months' account credits, and documented
declared income) tends to overstate CFI for informal
and self-employed borrowers, who would be first
excluded under a cap — the first question of the
call for input concerns exactly this measurement
difficulty. BankProof reading: disclosure whose
audience has no incentive or no system-wide view is
the exact gap a public, machine-checkable proof
layer addresses — the CFI-band table becomes
comparable only if every institution's numerator
(SCR-based) and denominator (income estimate, with
method and validation state) are committed as
provenance, and a borrower-based cap is a
system-level invariant no single institution's
Pillar 3 report can prove; it needs the aggregate,
which is what a proof over committed stocks
supplies. NOT new: machine-readable Pillar 3 final
standard still unpublished in search 16 December
2026 (newest remains the 1 October 2026 approval,
"around year-end"); BCBS cryptoasset review update
still Q1 2027 per the 3 December 2026 release; CP
132/133 deadline 24 February 2027 unchanged; no new
BCB prudential act on this topic located since round
309 (Res. BCB 622–630 of 15 December 2026 concern
authorisation, payment institutions, consortia and
virtual-asset providers — Res. BCB 629 recorded in
the proof-of-reserves rounds).

**Pipeline 2026–2027 — update of 24 December 2026
(round 329, 31st queue-#4 pass).** **European Banking
Authority, press release of 21 December 2026 (primary,
read directly):** the EBA published the methodology for
the centralised publication of SNCIs' Pillar 3
disclosures through the Pillar 3 Data Hub (P3DH) and,
following a letter from the European Commission of
25 November 2026, **resubmitted the final draft ITS on
ESG Pillar 3 disclosures** first published on
22 June 2026 (EBA/ITS/2026/02). The resubmitted package
is the whole June ITS, including unchanged parts; it
streamlines further datapoints and gives institutions
more time, while institutions that already implemented
the June templates may keep using them until the new
ITS are adopted. The SNCI methodology builds on the
revised ITS on supervisory reporting published
18 December 2026, which align supervisory reporting
with Pillar 3 disclosures for SNCIs; the supporting
technical solution sits in the draft technical package
for phase 2 of reporting framework 4.4, published for
consultation on 18 December 2026. Legal bases recorded
in the primary: Article 434(4) CRR (EBA prepares and
publishes SNCIs' Pillar 3 disclosures from their
supervisory reporting) and Article 434a CRR (the ITS
mandate); the P3DH went live for large and other
institutions on 26 January 2026. **The phased first
reference dates are recorded from a secondary summary
of the EBA final report** (BankRegLens Radar,
22 December 2026, read directly; the dates are not in
the press-release text read this round): ESG
disclosures under Article 449a — 31 December 2027 for
large listed institutions, 31 December 2028 for large
non-listed, other institutions and large subsidiaries,
31 December 2029 for SNCIs; large listed institutions
may voluntarily use the simplified June 2026 templates
from the 31 December 2026 reference date via the new
ESGDIS2 module in
reporting framework 4.4 Phase 2; equity and
shadow-banking disclosures unchanged in substance with
first reference deferred to 31 December 2027; the
existing no-action relief (EBA/Op/2025/11) kept in
force; Commission adoption still pending. **This
changes the dates recorded from the June package**
(31 December 2026 for most institutions, 31 December
2027 for SNCIs): the June timetable is superseded, not
confirmed. **BCBS:** no new Pillar 3 publication was
located in searches of 24 December 2026 for the period
since round 319 (16 December); the final standard for
machine-readable Pillar 3 disclosure is still
unpublished in those searches — an absence recorded as
a timed check, not as proof nothing appeared. A
secondary item dated 17 December 2026 (Legal 500,
via an aggregator) claiming Committee proposals for a
"revised Pillar 3 disclosure framework" was **not**
matched to any BIS primary in this round's searches
and is recorded as unverified, not as fact. **BCB:**
no new Pillar 3 act located; CP 132/133 still close
24 February 2027. Adjacent, secondary only (a daily
briefing of 23 December 2026, read directly): seven
CMN/BCB resolutions published in the DOU of
21 December 2026, effective 15 February 2027, requiring
immediate capital integration and providing for
authorisation cancellation on repeated material
non-compliance, ahead of the 25% milestone of
Resolução Conjunta 14/2025 due 31 December 2026; the
seven resolutions are not named in the source and were
not read in the primary this round, so no numbers or
identifiers are recorded from it. BankProof reading:
central publication *on behalf of* SNCIs, derived from
supervisory reporting, makes the disclosed artefact a
second-hand one — the provenance chain
(reporting → hub publication) becomes part of what a
verifier must check, and a proof layer must commit to
which artefact it verifies (institution-published or
hub-derived), because the two can diverge without
either being forged. The phased dates mean template
versions coexist by institution class and reference
date for years: a verifier must pin
(template version, institution class, reference date)
and never assume a single live version — the same
discipline BankProof's format-freeze registry applies
to its own proof objects.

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
- **The US final rule widens jurisdictional divergence from
  the Basel standard — and the proof must say which
  implementation it follows.** The US adopted its Basel III
  final rule on 10 December 2026 with aggregate CET1
  requirements falling 4.1% for the largest banks, and a
  dissenting governor counts "over 20 material downward
  deviations from the Basel III standard". The UK and the EU
  go live on 1 January 2027 with the standard's calibrations;
  the US goes live a year later, on 1 January 2028, with lower
  ones. A BankProof deployment that claims "Basel III
  compliance" without naming the jurisdiction's implementation
  is therefore claiming two different things at once. The
  proof's input schema must version the jurisdiction —
  DIS as published by the Committee, PRA PS1/26, CRR3, or
  the US final rule — alongside the template version.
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
  5 March 2026. **Round 83 settled it by reading the document
  itself:** the 52-page consultation PDF says on its cover
  "Issued for comment by 5 March 2026", so 5 March 2026 is the
  deadline and 30 April 2026 is withdrawn — a live read of a
  page is not a read of the document, and a correction also
  needs re-verification against the source that actually
  carries the datum. Consultation metadata (deadlines, series,
  status) changes without notice, secondary sources freeze the
  first version, and even a live read can fail to reproduce —
  BankProof must read the publication page, and when the page
  and the release disagree, the underlying document (here the
  52-page consultation PDF) before it asserts a date.
- **Look-through is now a BCB rule, not just a Basel idea.**
  Res. BCB 609 (dated 25 November 2026 — approved in
  extraordinary session 24 Nov, disclosed 25 Nov, effective
  1 July 2027)
  requires a bank investing in FIDC quotas or securitisation
  to know the underlying assets "as if originated by the
  institution" — and punishes opacity (more than 5% unknown)
  with the harshest treatment in Res. BCB 229/2022: FPR 1/F
  under art. 62, I, i.e. a capital requirement equal to the
  full exposure value (round 83 corrects round 74's secondary
  reading of "dedução do capital" — the resolution does not
  use that expression). That is the same principle BankProof
  applies to liabilities: a proof that stops at the fund or
  the aggregate is not a proof. The rule also shows the BCB
  moving first on securitisation transparency while the crypto
  capital rule (CP 126) still has no final text — national
  implementation does not wait for the international clock on
  every front.
- **Pillar 3 is expanding from the bank's ratios to the
  borrower's indebtedness.** Consultas Públicas 132/2026 and
  133/2026 (25 November 2026 package; contributions until
  24 February 2027) would put CFI-based information — a
  standardised individual financial-commitment ratio, with
  prudential procedures from CFI ≥ 40% — into the Relatório
  de Pilar 3. The mechanism is now precise (round 93, two new
  independent sources): the CFI is the ratio between what a
  natural person has to pay in the next month on obligations
  in the Sistema Financeiro Nacional and their monthly payment
  capacity; disbursements are computed from the Sistema de
  Informações de Créditos (SCR); income is estimated by
  conservative, verifiable criteria; the scope covers
  credit-limit increases, overdraft, renewals, renegotiations,
  refinancing, consolidation and portability, with quarterly
  monitoring; and the BCB is separately consulting on whether
  to adopt a regulatory CFI cap (not decided). The REF of
  October 2026 counted 20.3 million people in risky
  indebtedness in June 2026 — 17% of the system's debtors,
  75% more than five years ago. If adopted, the disclosure that
  BankProof ingests as its proof input will carry a
  borrower-side risk dimension alongside the capital, RWA and
  liquidity ratios: a proof object claiming to cover credit
  risk may need to show the CFI distribution and the exposure
  limits applied above the thresholds, not only the ratios.
  Note the cadence mismatch: the CFI is monitored quarterly
  while a BankProof proof is daily, so a daily proof ingesting
  a quarterly indicator must declare the indicator's
  reference date. Watch the consultation outcome; the final
  templates will define the new input schema.
- **The G-SIB list is a yearly snapshot with fourteen months
  of latency.** The 2026 list scores banks on end-2025 data,
  was published in November 2026 and takes effect in January
  2028. BNP Paribas moved up a bucket for activity that
  happened a year ago. A daily proof of liabilities does not
  change anyone's bucket; it changes the fact that the market
  only learns about systemic risk a year late.

- **A stablecoin reserve is now a dated prudential object
  in the US, and its holders are explicitly uninsured.**
  The FDIC's GENIUS Act final rule (10 December 2026,
  effective 18 January 2027) puts reserve assets,
  redemption, capital and risk management for bank-subsidiary
  payment-stablecoin issuers into prudential standards,
  while stating that reserve deposits are not insured to
  holders on a pass-through basis. That pairing — a 1:1
  reserve promise with no deposit insurance behind the
  holder — is exactly where a public, verifiable proof of
  reserves *and* of tokens in circulation does work that
  neither the issuer's attestation nor the insurance regime
  does. It is the US counterpart of the Open BRL question
  recorded in doc 10 (§10.44): continuous audit promised,
  frequency and publicity undefined. BankProof's proof
  object should treat "reserve assets ≥ tokens outstanding,
  at a stated time, under a stated jurisdiction's rule
  version" as a first-class claim alongside bank solvency.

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
  978-92-9259-913-3; comments until **5 March 2026**).
  Round 54 recorded 5 March 2026 from a secondary source;
  round 64 recorded 30 April 2026 from a live read of the
  d604 page. **Disputed (round 74):** a live re-check of the
  d604 HTML page on 9 December 2026, 22h37–22h42 -03, finds
  no deadline date on the page (no "April" string), while the
  related media release of 5 December 2025 says comments were
  requested by 5 March 2026. **Settled (round 83):** the
  52-page consultation PDF was read in the browser on
  10 December 2026, 10h37–10h42 UTC; its cover says,
  verbatim, "Issued for comment by 5 March 2026" — 5 March
  2026 is the deadline and the 30 April 2026 recorded in
  round 64 is withdrawn. Media release, *Basel Committee
  meets to advance supervisory and regulatory initiatives*,
  1 October 2026 (final standard approved; "will be published
  around the end of the year"). **Not published as of
  10 December 2026** — live check of the BCBS publications
  list, 10 December 2026, 10h37–10h42 UTC (round 83, fourth
  check; rounds 54, 64 and 74 agree): December 2026 filter
  returns only the liquidity-principles consultation
  (8 December 2026); no final machine-readable standard
  listed; list total still 819 items; news list still
  597 items, most recent media release 8 December 2026. Old
  BCBS publication URLs (`/bcbs/publ/`) now return "Page not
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
  does not govern. Fourth confirmation (round 83): publication
  page re-read 10 December 2026.
- Banco Central do Brasil, Consultas Públicas nº 132/2026 e
  133/2026 (25 November 2026 package) — standardised
  methodology for the Comprometimento Financeiro Individual
  (CFI) of natural persons, prudential procedures for clients
  with CFI ≥ 40%, and expansion of the information on these
  risks in the Relatório de Pilar 3; contributions until
  24 February 2027. Via Lefosse, *Sistema Financeiro
  Nacional: atualizações regulatórias e perspectivas de
  mercado* (newsletter, read directly 10 December 2026,
  round 83). Enriched in round 93 by two new independent
  sources: varejo.news.recifes.net, "O endividamento das
  famílias na agenda prudencial do Banco Central"
  (10 December 2026) — CFI via SCR, conservative verifiable
  income estimation, Res. CMN 4.557 (2017) background, REF
  October 2026 (20.3 million people in risky indebtedness in
  June 2026, 17% of debtors, +75% in five years), disclosure
  by CFI band as market discipline "nos moldes do Pilar 3";
  and 2viaonline, "Banco Central discute limite de
  endividamento para concessão de crédito" (December 2026) —
  scope (limit increases, overdraft, renewals,
  renegotiations, refinancing, consolidation, portability),
  quarterly monitoring, regulatory CFI cap under discussion
  and not decided.
- Banco Central do Brasil, Consulta Pública nº 131/2026 —
  distribution of funding products (best-interest policy,
  sales-force remuneration, distribution policy, monthly
  statement with distributor remuneration and FGC coverage
  information); contributions until 24 January 2027; proposed
  effectiveness 1 January 2028, contract adaptation until
  30 June 2028. Via Lefosse (same newsletter, round 83).
- Comitê de Estabilidade Financeira (Comef), Comunicado
  nº 46.362, de 25 de novembro de 2026 — Adicional
  Contracíclico de Capital Principal kept at 0% for exposures
  to the non-bank private sector. Via Lefosse (same
  newsletter, round 83).
- wiki.arkar.ai, note on *Resolução BCB nº 609* (read
  directly 10 December 2026, round 83) — reproduces the BCB
  public-API text (API registers the norm on 25/11/2026,
  Id 53057, with no DOU date; arkar metadata lists
  "Published: 2026-11-26"): art. 62, caput, inciso I of Res.
  BCB 229/2022 sets FPR 1/F when the detachment point is
  ≤ the delinquency-adjusted hypothetical capital, so the
  capital requirement equals the exposure value; the 609 does
  not use the expression "dedução do capital"; art. 2º, II
  revokes §3 of art. 62 of the 229; new art. 20-A extends
  art. 19 §§4–5 to single-class structures remunerating
  securities other than fund quotas (Lei 14.430/2022); 10%
  FCC also for unilaterally cancellable limits (art. 21, §2,
  II); senior tranche as fund exposure (new art. 19, §2);
  art. 59, §1 150% FPR faculty excludes FIDC and art. 20-A
  exposures. Corrects round 74's secondary reading ("dedução
  do capital regulatório", Pinheiro Neto via AmFi; FIDC
  News, 26/11/2026). **Date correction (round 103):** the
  resolution is dated 25/11/2026 (extraordinary session 24
  Nov, disclosed in the evening of 25/11) — the DOU mirror
  (Atlas Público, DOU Seção 1) heads the act "DE 25 DE
  NOVEMBRO DE 2026"; round 93's correction to 24/11/2026
  mistook the session date for the act date. The DOU edition
  date is still not read directly — the mirrors disagree
  (arkar "Published: 2026-11-26" vs Atlas Público
  "Published: 2026-11-27"); the BCB norms detail page and
  the DOU search both redirect to homepages
  (JavaScript/session-gated), attempts of 10 December 2026.
- International Swaps and Derivatives Association (ISDA),
  Panayiotis Dionysopoulos, "Trading Book Capital: Basel 3
  Implementation and Latest Industry Trends", 30 November
  2026 (round 93) — UK Basel 3.1 in effect from the start of
  2027 except the internal model approach for market risk;
  EU FRTB in effect from the start of 2027 with temporary
  adjustments including a three-year multiplier; US regulators
  expected to finalise their rules before year-end
  (confirmed 10 December 2026 — see the Federal Reserve
  entry below).
- SmartSuite, "Basel 3.1 and Basel III: UK, EU and US Status"
  (published 2026-03-17, updated 2026-12-06; round 93) — UK
  PS1/26 (20 January 2026) effective 1 January 2027, internal
  model approach 1 January 2028, SS14/13 withdrawn from
  1 January 2027; EU CRR3 (Regulation (EU) 2024/1623) applies
  from 1 January 2025, output floor factor 50% (2025) to 70%
  (2029) to 72.5% (2030); US proposal of 19 March 2026
  (comments due 18 June 2026) with **no final rule published
  as of 7 December 2026** — superseded 10 December 2026, see
  the Federal Reserve entry below.
- Federal Reserve Board, Federal Deposit Insurance Corporation
  and Office of the Comptroller of the Currency, *Agencies
  issue final rules modernizing the regulatory capital
  framework*, 10 December 2026, with the Federal Reserve fact
  sheet on the final rules (round 103; read via PolicyQuant,
  "Fed Splits 4-3 to Finalize Basel Capital Rules, Cutting
  Big-Bank Needs 4.1%", 10 December 2026, and corroborated by
  Dodd-Frank Update and the ABA Banking Journal the same day)
  — Board vote 4–3 (Warsh, Bowman, Powell, Waller in favour;
  Jefferson, Barr, Cook dissenting); two final rules, a joint
  risk-based capital rule implementing the final Basel III
  components and revising the standardised approach, and a
  Fed-alone GSIB surcharge rule; effective **1 January 2028**,
  transitions for some provisions, Federal Register publication
  still pending; Fed fact sheet: aggregate CET1 requirements
  fall 4.1% (largest banks), 5.2% (other large), 7.9%
  (smaller); largest banks run one set of risk-based capital
  calculations instead of two; banks with US$ 100 billion or
  more in assets must reflect unrealised gains and losses on
  certain securities in regulatory capital; Governor Barr's
  dissent counts "over 20 material downward deviations from
  the Basel III standard" and estimates the surcharge rule cuts
  GSIB surcharges by US$ 33 billion. Closes the open item from
  rounds 83 and 93 on whether the US would finalise before
  year-end.
- Office of the Comptroller of the Currency, OCC Bulletin
  2026-63, *Regulatory Capital Rule: Regulatory Capital,
  Standardized Approach, Expanded Risk-based Approach,
  Market Risk, and Credit Valuation Adjustment Risk
  Requirements*, 10 December 2026 (round 113; read directly
  11 December 2026, occ.gov/news-issuances/bulletins/2026/
  bulletin-2026-63.html) — primary source for the joint
  final rule: consolidates the NPRMs at 91 Fed. Reg. 14952
  and 91 Fed. Reg. 15332 (27 March 2026); advanced
  approaches removed, Category I/II on the expanded
  risk-based approach (ERBA) as their single framework,
  others may elect ERBA or standardised; AOCI recognition
  for Category III/IV (≥US$ 100 billion) with five-year
  transition; corporate risk weight 100%→95%, certain other
  assets 100%→90%; MSA threshold deduction removed (250%
  or LTV-based); effective 1 January 2028 with optional
  six-month delay for revised market-risk compliance;
  rescinds OCC Bulletins 2026-8 and 2026-9. Corroborated by
  the FDIC Financial Institution Letter of 10 December 2026
  (via search).
- Federal Deposit Insurance Corporation, *FDIC Board
  Approves Final Rule Implementing the GENIUS Act*,
  10 December 2026 (round 113; read directly 11 December
  2026, fdic.gov/news/press-releases/2026/fdic-board-
  approves-final-rule-implementing-genius-act) — final rule
  for FDIC-supervised institutions issuing payment
  stablecoins through subsidiaries: application procedures,
  prudential standards (activities, reserve assets,
  redemption, capital, risk management), custodial/
  safekeeping requirements; reserve deposits not insured to
  holders on a pass-through basis; tokenised deposits
  meeting the statutory definition treated as deposits;
  effective 18 January 2027. Secondary detail (US$ 5
  million capital floor, 40% counterparty cap, two-business-
  day redemption) via The Block and PolicyQuant,
  11 December 2026, attributed, not read in the rule text.
- Câmara dos Deputados, Comissão de Finanças e Tributação,
  public hearing, event 85547, 10 December 2026 (round 93;
  via criptos.ai and Agência Câmara) — impacts of the BCB's
  normative changes on virtual assets; held 10:37–12:12,
  closed, no vote, no new rule; BCB, Receita Federal and
  Federal Prosecution Service did not attend; the debated
  topic was the US$ 100,000 cap per international transfer
  (Res. BCB 521). Adjacent to CP 126, not Pillar 3.
- Basel Committee, consultative document, *Machine-readable
  Pillar 3 disclosure* (d604) — "List of comments" (round 93,
  live read 10 December 2026): 8 commenters — Canadian
  Bankers Association, China Banking Association, Global
  Association of Risk Professionals, Dr. Max Gutbrod,
  IIF/ISDA/GFMA, Japanese Bankers Association, Suade Labs,
  UK Finance; "Subsequent version" tab has no subsequent
  version. A first browser report this round claiming comments
  closed 13 February 2026 was withdrawn on re-verification —
  that date appears nowhere on the page, which displays no
  comment deadline; the settled deadline remains 5 March 2026
  (PDF cover, round 83).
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
  novembro de 2026 [correction (round 103): act dated
  25/11/2026 — session 24/11/2026; round 93's correction to
  24/11 was wrong], amending Res. BCB 229/2022 (FIDC /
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

- European Banking Authority (2026), "The EBA
  implements an efficient, transparent and comparable
  Pillar 3 disclosure framework, especially for SNCIs"
  (press release, 21 December 2026, eba.europa.eu, read
  directly 24 December 2026): P3DH methodology for
  SNCIs, resubmission of the final draft ITS on ESG
  Pillar 3 disclosures after the Commission letter of
  25 November 2026, revised supervisory-reporting ITS
  of 18 December 2026, reporting framework 4.4 phase 2.
  BankRegLens, "RegLens Radar · 22 December 2026"
  (bankreglens.com, read directly): phased first
  reference dates of the resubmitted ITS and the
  ESGDIS2 voluntary early use — secondary summary of
  the EBA final report, used only for the dates.
  Radar xTech briefing, 23 December 2026
  (efagundes.com, read directly): seven CMN/BCB
  resolutions in the DOU of 21 December 2026 —
  adjacent, secondary, details unverified.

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
