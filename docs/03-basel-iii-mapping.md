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
