# 10 — Pix and the money aggregates in Brazil: stock, flow, and what a proof adds

## 10.1 The correction first: Pix is the rail, not the currency

Pix is not a currency, and the Banco Central do Brasil (BCB)
does not "issue Pix money". Pix is an instant-payment
*arrangement* operated by the BCB: a payer instructs a transfer,
the payer's bank debits a demand deposit, the payee's bank
credits a demand deposit, and the banks settle between
themselves in central-bank reserves through the SPI (Sistema de
Pagamentos Instantâneos), in real time, 24/7.

That correction is not a pedantic footnote — it is the whole
point of this chapter. There are two different things, and
Brazil confuses them at its peril:

- **Flow** — how much money *moves*, and how fast. Pix is the
  flow champion.
- **Stock** — how much money *exists*, and who created it.
  That is M1, M2, M3, M4 — and BankProof's subject.

A country can have a perfect payment rail and still not know,
in real time, how much money its banks have created. BankProof
is the stock-side complement to Pix's flow-side achievement.

## 10.2 Pix in numbers (BCB, official)

Source: **Banco Central do Brasil (2026), *Relatório de Gestão
do Pix 2023–2025*, August 2026** — the BCB calls Pix
"essential public digital infrastructure for the proper
functioning of the economy" ("Infraestrutura Pública Digital
essencial para o bom funcionamento da economia").

| Indicator (2025) | Value |
|---|---|
| Transactions | ~79.8 billion (+25.7% vs 2024) |
| Value moved | over R$ 35 trillion (+33.8% vs 2024; ~3× Brazil's 2024 GDP) |
| Individual users | 148 million — ~86% of the adult population |
| Companies using Pix | 12.8 million (~51% of active companies) |
| Pix keys registered | over 920 million |
| Participating institutions | 926 |
| Record day (5 Dec 2025) | ~313.3 million transactions in one day |
| Record value day (19 Dec 2025) | over R$ 193.4 billion in one day |

Pix launched 16 November 2020. By the first quarter of 2022 it
was already the most-used electronic payment method in Brazil,
ahead of debit and credit cards (Febraban / BCB data). In 2020,
85% of Pix transactions were person-to-person; by 2025,
person-to-business was 43% — Pix had become retail
infrastructure, not just a way to split a bill.

In the second half of 2025, Pix was 54.7% of all payment
transactions in Brazil (BCB, Estatísticas de Pagamentos de
Varejo).

## 10.3 M1, M2, M3, M4 — the stock of money (BCB definitions)

Source: **Banco Central do Brasil, Estatísticas Monetárias** —
Sistema Gerenciador de Séries Temporais (SGS) and Portal de
Dados Abertos. In Brazil the aggregates are defined by
*issuing system*, not strictly by decreasing liquidity:

| Aggregate | Composition (BCB) |
|---|---|
| **Monetary base (restricted)** | Paper money in circulation + bank reserves at the BCB. The BCB's monetary liability — "primary issuance". |
| **M1** | Paper money in the hands of the public + **demand deposits** in commercial banks. The money available for immediate use — the money Pix moves. |
| **M2** | M1 + special remunerated deposits + savings deposits + time deposits and securities issued by deposit-taking institutions (e.g. CDBs). |
| **M3** | M2 + fixed-income fund shares + repo operations registered in Selic. |
| **M4** | M3 + highly liquid public securities. |

**Monetary multiplier:** `K = M1 / restricted monetary base` —
how much M1 the banking system sustains on each unit of base
money. The multiplier is the *measurement* of the
fractional-reserve / credit-creation process in aggregate.

## 10.4 The unfolding (desdobramento): who creates what

1. **The BCB creates base money** — paper money and reserves.
   Only the BCB can do this. This is M0, the restricted base.
2. **Commercial banks create deposit money** — when a bank
   makes a loan, it creates a matching demand deposit
   (McLeay, Radia & Thomas, 2014; Werner, 2014 — see
   `docs/09-theoretical-foundations.md` §9.1). That deposit
   *is* M1. It did not exist before the loan, and it was not
   transferred from another depositor.
3. **The multiplier is the ratio between them.** If M1 is,
   say, 4× the base, then roughly three-quarters of the money
   Brazilians use every day was created by banks, not by the
   BCB. That is normal, lawful, and the reason the proof
   matters: the majority of the money supply is a sum of banks'
   liabilities, and today that sum is published monthly, in
   aggregate, with a lag — not proven daily, bank by bank.

Pix makes the unfolding *visible in flow* and *invisible in
stock*: every Pix payment is a movement of M1, settled in base
money between banks, but the Pix statistics count transactions
and values, not the stock of deposits behind them. A Pix
payment of R$ 100 moves R$ 100 of M1; it does not tell you
whether the paying bank's total deposits are R$ 1 billion or
R$ 1 trillion, or whether those deposits are covered by assets.

## 10.5 What BankProof adds to Pix — and to the real

1. **From flow to stock, daily.** Each participating bank
   publishes a daily proof object: total demand deposits
   (the Pix-movable stock), proven by a Merkle sum tree, with
   CET1, leverage, LCR and NSFR alongside. The BCB already
   publishes M1 monthly; BankProof would let anyone see the
   bank-by-bank components that add up to it, every day.
2. **Reconciliation of Pix flows against stocks.** Aggregate
   Pix outflows from a bank over a day must be consistent with
   the change in its proven deposit stock plus its reserve
   movements in the SPI. A bank whose Pix outflows persistently
   exceed what its proven stock can explain is a bank to look
   at — before it fails, not after.
3. **Legitimacy for Pix, and for the real.** Pix's legitimacy
   today rests on the BCB's word and on its working. A public,
   verifiable stock behind the flow would rest it on arithmetic
   as well: anyone could check that the deposits Pix moves
   exist, are covered, and are not double-counted. That is
   what "knowing M1, M2, … in real time" means in practice —
   not a new currency, but a *proven* one.
4. **A Brazilian pilot is the natural first pilot.** No other
   country has a central-bank instant-payment system with Pix's
   penetration (86% of adults). Brazil is where a real-time
   proof of bank liabilities would be most legible to the
   most people, most quickly.

## 10.6 What BankProof does NOT do here

- It does not issue a currency, a stablecoin, or "Pix money".
- It does not replace the BCB's monetary statistics (SGS) —
  it gives them a bank-level, daily, verifiable source.
- It does not publish individual Pix transactions or
  individual depositors. Pix transaction data stays with the
  BCB and the banks; only aggregates and commitments are public.
- It does not change monetary policy. Knowing M1 in real time
  does not set the Selic rate; it informs the people who watch
  it.

## 10.7 Research questions for the hourly rounds

- BCB SGS series: current M1, M2, M3, M4 and multiplier K —
  fetch the latest monthly values each round and record them
  with date and series code. Latest snapshot: §10.8 (October 2026,
  released 27 November 2026); full round log in
  `docs/research/2026-12-06-round-02.md`.
- Pix fraud / MED (Mecanismo Especial de Devolução) statistics:
  contested transactions per 100k, and what they imply for
  the proof's fraud layer.
- BCB cybersecurity regulation for Pix participants and the
  SPI's availability record (see `docs/11-cybersecurity.md`).
- Drex (the BCB's tokenised-real / CBDC pilot): how a
  tokenised real would change the stock/flow picture, and
  whether BankProof's proof object should cover tokenised
  deposits as well.

## 10.8 Latest values: October 2026 (SGS, released 27 November 2026)

Source: Banco Central do Brasil, Sistema Gerenciador de Séries
Temporais (SGS), queried directly from the BCB API
(`api.bcb.gov.br/dados/serie/bcdata.sgs.{code}/dados`); reference
month October 2026, published in the *Estatísticas Monetárias e
de Crédito* press release of 27 November 2026. Values are
end-of-period balances, in R$ billion. Full round log:
`docs/research/2026-12-06-round-02.md`.

| Aggregate | SGS code | Oct 2026 | Sep 2026 | Oct 2025 | YoY |
|---|---|---|---|---|---|
| Restricted monetary base | 1788 | 438.0 | 434.9 | 431.9 | +1.42% |
| M1 | 27791 | 650.7 | 651.6 | 611.8 | +6.35% |
| M2 | 27810 | 7,910.9 | 7,876.6 | 7,193.9 | +9.97% |
| M3 | 27813 | 14,266.1 | 14,252.4 | 13,125.9 | +8.69% |
| M4 | 27815 | 16,173.9 | 16,060.2 | 14,602.9 | +10.76% |
| Multiplier K | 7534 | 1.47 | 1.47 | 1.44 | — |

Month-on-month in October 2026: base +0.71%, M1 −0.14%,
M2 +0.44%, M3 +0.10%, M4 +0.71%. Over the last 13 months K
ranged from 1.40 (January 2026) to 1.51 (April 2026); it was
1.48 in August and 1.47 in September and October 2026.

### M1 decomposed (October 2026)

| Component | SGS code | Oct 2026 (R$ bn) | Share of M1 |
|---|---|---|---|
| Demand deposits | 27790 | 316.6 | 48.7% |
| Paper money in the hands of the public | 27789 | 334.1 | 51.3% |

The two components sum to M1 (R$ 1 thousand rounding
difference). Two facts matter for BankProof:

1. **The Pix-movable stock is R$ 316.6 billion** — the demand
   deposits a BankProof proof object must cover. It is less
   than half of M1: paper money in the hands of the public
   (R$ 334.1 billion) is now larger than demand deposits.
2. **Broad money grows on bank liabilities, not on base.**
   M4 is up 10.76% year-on-year while the monetary base is up
   only 1.42%, with K stable around 1.47. The expansion of the
   money stock is the expansion of banks' liabilities — the
   stock BankProof proposes to prove daily, bank by bank.

### The lag, and the revision

October's figures were published on 27 November 2026 — a
lag of about four weeks — and they are revised after release:
the September 2026 M4 figure was revised upward by R$ 11.5
billion in the same release. The public therefore learns the
size of the money stock a month late, in aggregate, and the
number can move after publication. A daily, bank-level proof
object would make both the lag and the silent revision visible
as they happen, rather than a month later.

### Method note

The multiplier K reported here is the BCB's published series
(SGS 7534). An arithmetic ratio of the end-of-period balances
(M1 / base = 1.49 for October 2026) differs slightly from it
(1.47); the BCB's K series is compiled on a different balance
basis, and it is the authoritative figure. Do not substitute
the arithmetic ratio for the published K.
