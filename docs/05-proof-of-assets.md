# 05 — Proof of assets: attestation, valuation, haircuts

Liabilities are provable by a tree, because the bank knows every
account. Assets are harder: a loan's value depends on whether the
borrower will repay, a security's value depends on the market, and
a building's value depends on an appraisal. BankProof does not
pretend assets are as provable as liabilities. It makes the
*claims about assets* explicit, checkable, and attributable.

## 1. Every asset, one line, one basis

Each asset (or asset class, for granular portfolios) is published as:

| Field | Example |
|---|---|
| Identifier (pseudonymised) | `loan-portfolio-mortgages-br-001` |
| Gross amount | 400,000,000 |
| Valuation basis | amortised cost / fair value / modelled |
| Last independent valuation | 2026-11-30, by [valuer] |
| Haircut applied | 0% / 15% / 50% |
| Encumbered? | yes/no, and to whom |
| Risk weight (Basel) | 35% |
| Custodian / holder | [name], with signed statement |

A ratio that uses an asset without these fields is flagged
**unattested** in the dashboard.

## 2. Attestation, not self-assertion

Three kinds of independent statement anchor the asset side:

1. **Custodian / central-bank statement** — for cash, reserves,
   and securities held in custody: the holder confirms the balance.
   This is the strongest anchor, and it should cover as much of
   the balance sheet as possible.
2. **Auditor attestation** — for loan books and modelled assets:
   the auditor confirms the valuation method, the sampling, and
   that the total matches the general ledger.
3. **Market pricing** — for traded securities: price from an
   independent market-data source, with timestamp, not from the
   bank's own model.

Each attestation is signed, timestamped, and hash-linked to the
snapshot it supports. An attestation that is stale (older than the
policy window) is shown as stale, not as current.

## 3. Haircuts and encumbrance

- **Haircuts:** HQLA haircuts follow Basel (Level 1: 0%, 2A: 15%,
  2B: 25–50%). For other assets, the haircut must be published
  and justified; an unjustified 0% is a finding, not a default.
- **Encumbrance:** an asset pledged as collateral (covered bonds,
  repo, central-bank borrowing) cannot also count as unencumbered
  liquidity. Encumbered assets are excluded from HQLA and listed
  separately, with the encumbrance ratio published.

## 4. The honest sentence

The asset side can never be "proven" the way a Merkle root is
proven. The honest sentence is:

> "On the reported data, with the stated valuation bases, haircuts
> and attestations — each of which names its author and date — the
> ratios are X. The following assets are unattested or stale: …"

That sentence, published daily and checkable, is already a large
improvement over a quarterly PDF.
