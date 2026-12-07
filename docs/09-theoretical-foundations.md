# 09 — Theoretical foundations: the real problem, with real sources

This document is the evidence base for BankProof. Every claim below
is tied to a named author or official document. Where a number is
given, the source is given with it. Where the literature disagrees,
the disagreement is stated instead of hidden.

A research log is kept in `docs/research/` — one entry per research
round, with the sources actually checked that round. This file is
the synthesis; the log is the audit trail.

> Method note: this file does not invent citations. If a claim has
> no source yet, it is marked **[needs source]** and must not be
> quoted as established. Contributors: add a source, or remove
> the claim.

## 9.1 Banks create most money — by lending

The textbook picture — banks take deposits, then lend them out —
is not how modern money creation works. The Bank of England
states it plainly:

> "Whenever a bank makes a loan, it simultaneously creates a
> matching deposit in the borrower's bank account, thereby
> creating new money." — McLeay, Radia & Thomas (2014)

- **McLeay, M., Radia, A. & Thomas, R. (2014).** "Money creation
  in the modern economy." *Bank of England Quarterly Bulletin*,
  2014 Q1. The article explains that the majority of money in the
  modern economy is created by commercial banks making loans;
  banks do not simply act as intermediaries lending out deposits,
  nor do they "multiply up" central-bank money. The central bank
  limits creation ultimately through monetary policy (interest
  rates), not by fixing the quantity of money.

- **Werner, R. A. (2014).** "Can banks individually create money
  out of nothing? — The theories and the empirical evidence."
  *International Review of Financial Analysis*, 36, 1–19.
  doi:10.1016/j.irfa.2014.07.015. Werner distinguishes three
  theories — financial intermediation, fractional reserve, and
  credit creation — and reports the first empirical test in
  banking history on the question, monitoring a live loan from a
  cooperating bank: the bank created the money as it extended
  credit; it did not transfer it from another account. The
  credit-creation reading is contested in method (see e.g.
  Gaudefroy de Mombynes, 2026, on Werner's inductivist method),
  but the Bank of England's 2014 account points the same way:
  lending creates deposits, not the reverse.

**Why this matters for BankProof.** If most money *is* bank
deposits created by lending, then the money supply is, to a large
extent, the sum of banks' liabilities. A system that cannot prove
its liabilities in public cannot prove the money supply either.
That is the link to Chapter 10 (Pix and M1–M4 in Brazil): the
stock of money is a balance-sheet fact before it is a statistic.

## 9.2 Banks are fragile by design — Diamond & Dybvig

- **Diamond, D. W. & Dybvig, P. H. (1983).** "Bank Runs, Deposit
  Insurance, and Liquidity." *Journal of Political Economy*,
  91(3), 401–419. Banks transform illiquid assets (long loans)
  into liquid liabilities (deposits withdrawable on demand).
  That transformation is socially useful — it is why banks exist —
  but it has multiple equilibria: if depositors keep confidence,
  the bank works; if they panic, the run itself can kill a
  solvent bank, because long assets cannot be liquidated at full
  value in a day. Diamond, Dybvig and Ben Bernanke received the
  2022 Nobel Prize in Economics for this work. Deposit insurance
  is, in their analysis, the device that removes the bad
  equilibrium — it works only if depositors *believe* it, and
  belief is easier when the numbers are verifiable.

BankProof does not abolish the Diamond–Dybvig fragility. It
attacks one of its triggers: *uncertainty about solvency*.
A run driven by a rumour is more likely when the truth is
uncheckable; a run driven by a proven fact is at least a run
for a reason.

## 9.3 Accounting can hide insolvency — Lehman and SVB

Two documented cases, one of manipulation and one of lawful
opacity, show why a quarterly PDF is not enough.

### Lehman Brothers — Repo 105

- **Valukas, A. R. (2010).** *Report of Anton R. Valukas,
  Examiner, Lehman Brothers Holdings Inc.* — the court-appointed
  examiner's report, ~2,200 pages, made public 11 March 2010.
  Lehman used "Repo 105" transactions — ordinary short-term
  repos booked as sales when the assets sold were worth more
  than 105% of the cash received — to remove about US$ 50
  billion of assets from its balance sheet at quarter-end
  (US$ 38.6bn late 2007, US$ 49.1bn early 2008, US$ 50.38bn
  mid-2008), improving its reported net leverage ratio from
  13.9 to 12.1. The examiner found the transactions had no
  business purpose beyond the accounting effect, and found
  colourable claims against senior officers for materially
  misleading financial statements and against the external
  auditor, Ernst & Young, in connection with them. Lehman filed
  for bankruptcy on 15 September 2008 — the largest bankruptcy
  in US history at the time.

The lesson is not "all banks do this". It is that a leverage
ratio — a single number, published quarterly — *can* be moved
by tens of billions with an accounting treatment, and that the
auditor signed it. A daily, machine-checked proof does not make
Repo 105 impossible, but it makes a quarter-end-only
manipulation visible the other 89 days, and it forces the
manipulation to be consistent across a hash-chained log.

### Silicon Valley Bank — lawful opacity

- **Board of Governors of the Federal Reserve System (2023).**
  *Review of the Federal Reserve's Supervision and Regulation
  of Silicon Valley Bank*, 28 April 2023 (the "Barr report").
- **SVB Financial Group, Form 10-K for 2022** (filed 24 Feb 2023).

SVB reported ~US$ 209bn in assets and ~US$ 175bn in deposits
at 31 Dec 2022, and was described by its regulator as well
capitalised. Its 10-K disclosed gross unrealised losses of
US$ 15.16bn on held-to-maturity securities against US$ 16.0bn
of stockholders' equity — about 95% of its equity, disclosed
in a footnote and in fair value in parentheses, but not
recognised in earnings or regulatory capital, because
held-to-maturity bonds are carried at cost. On 9 March 2023
depositors tried to withdraw over US$ 40bn in one day; the
bank was closed on 10 March 2023 and the FDIC appointed
receiver.

SVB broke no Repo-105-style rule to look solvent: the loss was
*disclosed*. It was disclosed in a form almost nobody could
act on — a footnote, months after the positions were taken,
with no machine-readable verdict attached. BankProof's answer
to SVB is not "more disclosure" in the abstract; it is
disclosure *as a computation*: fair value alongside amortised
cost, every day, with the ratio recomputed on both bases.

## 9.4 Basel exists because 2008 happened — and it is still prose

- **Basel Committee on Banking Supervision (2010).** *Basel III:
  A global regulatory framework for more resilient banks and
  banking systems*, December 2010 (revised June 2011); and
  *Basel III: International framework for liquidity risk
  measurement, standards and monitoring*, December 2010.
  Consolidated since into the **Basel Framework** (BIS).
  Minima: CET1 4.5% of RWA, Tier 1 6%, total capital 8%,
  capital conservation buffer 2.5%, leverage ratio 3%,
  LCR ≥ 100% (30-day stress), NSFR ≥ 100% (one year).
  See `docs/03-basel-iii-mapping.md` for the full mapping.
- **Basel Committee (2017).** *Basel III: Finalising post-crisis
  reforms* ("Basel IV"): output floor of 72.5% of
  standardised-approach RWA for modelled (IRB) calculations.

Basel is the right rulebook — BankProof implements it rather
than inventing one. But Basel as published is prose implemented
by humans and checked by sampling. The gap BankProof closes is
between the rule as written and the rule as *executed, daily,
in public, by code anyone can re-run*. Pillar 3 (disclosure)
already requires banks to publish capital and risk data;
BankProof is Pillar 3 made continuous and machine-verifiable.

## 9.5 Proof of reserves is the working precedent — and its limits

- **Buterin, V. (2022).** "Having a safe CEX: proof of solvency
  and beyond", 19 November 2022. The design BankProof adapts:
  a Merkle sum tree of liabilities that each customer can check,
  a proof that no balance in the tree is negative, and signatures
  from the addresses holding the assets.
- **Maxwell, G. (2013).** Merkle sum tree proposal for exchange
  proof of reserves (the construction Buterin builds on).
- **FTX (November 2022).** The collapse that made proof of
  reserves an industry practice overnight: FTX failed with a
  hole of about US$ 8.7bn in customer assets that no outside
  party had been able to see. Exchanges then rushed to publish
  Merkle-tree proofs — which is also the warning: a proof
  published only after a collapse, as a snapshot, with no
  auditor and no schedule, is marketing. BankProof's design
  answers that with a *schedule* (daily at least), a *chain*
  (each snapshot hash-linked to the last), and an *attestor*
  (named, liable).

What proof of reserves cannot do — liabilities left out of the
tree, assets borrowed for the snapshot day, obligations that
never appear as a customer balance — is exactly what
`docs/07-threat-model-and-limits.md` records. BankProof
inherits those limits honestly; it does not claim to have
solved them by cryptography alone.

## 9.6 Cyber risk is now a solvency risk

- **International Monetary Fund (2024).** *Global Financial
  Stability Report*, April 2024, Chapter 3: "Cyber Risk: A
  Growing Concern for Macrofinancial Stability" (Natalucci,
  Qureshi & Suntheim). Cyberattacks have more than doubled
  since the pandemic; financial firms account for nearly
  one-fifth of reported cyber incidents, banks the most exposed;
  direct losses to financial firms totalled almost US$ 12bn
  since 2004 and US$ 2.5bn since 2020; the size of extreme
  losses has more than quadrupled since 2017, to US$ 2.5bn.
  The IMF finds no significant "cyber run" yet — but modest,
  persistent deposit outflows at smaller US banks after a
  cyberattack. Only about half of countries surveyed had a
  national, financial-sector-focused cybersecurity strategy.
- **Financial Stability Board (2024).** *2024 FSB Annual Report*,
  18 November 2024 — follow-up work on the March 2023 banking
  turmoil, and operational resilience including third-party
  dependencies.
- **Regulation (EU) 2022/2554 (DORA)**, in force 17 January 2025:
  EU financial firms must map critical functions, identify ICT
  third-party dependencies, test resilience, and report major
  incidents. The July 2024 CrowdStrike faulty update — ~8.5
  million Windows endpoints down, no attacker involved — is the
  standing example that a single vendor can be a systemic event.

For BankProof this has two consequences, developed in
`docs/11-cybersecurity.md`: (1) a bank's *proof system* must
itself be hardened — a compromised proof is worse than no
proof, because it carries false assurance; (2) a cyberattack
that corrupts the ledger is a solvency event, and the proof
system must be able to show *what changed, when*, from an
append-only, hash-chained log — not from a database that can
be rewritten.

## 9.7 The Brazilian case: Pix is the rail, not the currency

See `docs/10-pix-and-money-aggregates-brazil.md` for the full
treatment. The short version, with sources:

- **Banco Central do Brasil (2026).** *Relatório de Gestão do
  Pix 2023–2025*, August 2026. The BCB calls Pix "essential
  public digital infrastructure for the proper functioning of
  the economy". In 2025: ~79.8 billion transactions, over
  R$ 35 trillion moved, 148 million individual users (~86% of
  the adult population), 12.8 million companies, over 920
  million Pix keys, 926 participating institutions. 5 December
  2025: ~313.3 million transactions in a single day.
- **Banco Central do Brasil — Estatísticas Monetárias (SGS /
  Dados Abertos).** M1 = paper money in the hands of the public
  + demand deposits; M2 = M1 + savings + time deposits and
  securities issued by deposit-taking institutions; M3 adds
  fixed-income fund shares and repo operations; M4 adds highly
  liquid public securities. The monetary multiplier is
  K = M1 / restricted monetary base.

The correction that matters: **Pix is not a currency issued by
the BCB, and it does not create base money.** Pix moves demand
deposits (M1) between accounts and settles between banks in
central-bank reserves through the SPI (Sistema de Pagamentos
Instantâneos), in real time. What Pix *is*, in practice, is the
rail on which Brazilian money now moves — which is why a
proof system for Brazilian banks must cover Pix-settled
liabilities first, and why publishing M1–M4 in real time,
reconciled against banks' proven liabilities, would give Pix
(and the real) more legitimacy, not less: the market would see
the stock of money, not only its flow.

## Bibliography (v0.1 — first round, 6 Dec 2026)

1. Basel Committee on Banking Supervision (2010). *Basel III:
   A global regulatory framework for more resilient banks and
   banking systems.* BIS, December 2010 (rev. June 2011).
2. Basel Committee on Banking Supervision (2010). *Basel III:
   International framework for liquidity risk measurement,
   standards and monitoring.* BIS, December 2010.
3. Basel Committee on Banking Supervision (2017). *Basel III:
   Finalising post-crisis reforms.* BIS, December 2017.
4. Board of Governors of the Federal Reserve System (2023).
   *Review of the Federal Reserve's Supervision and Regulation
   of Silicon Valley Bank.* 28 April 2023.
5. Buterin, V. (2022). "Having a safe CEX: proof of solvency
   and beyond." 19 November 2022.
6. Diamond, D. W. & Dybvig, P. H. (1983). "Bank Runs, Deposit
   Insurance, and Liquidity." *Journal of Political Economy*,
   91(3), 401–419.
7. Financial Stability Board (2024). *2024 FSB Annual Report.*
   18 November 2024.
8. International Monetary Fund (2024). *Global Financial
   Stability Report*, April 2024, Chapter 3: "Cyber Risk: A
   Growing Concern for Macrofinancial Stability."
9. McLeay, M., Radia, A. & Thomas, R. (2014). "Money creation
   in the modern economy." *Bank of England Quarterly Bulletin*,
   2014 Q1.
10. Regulation (EU) 2022/2554 on digital operational resilience
    for the financial sector (DORA), in force 17 January 2025.
11. SVB Financial Group (2023). Form 10-K for the year ended
    31 December 2022 (filed 24 February 2023).
12. Valukas, A. R. (2010). *Report of Anton R. Valukas,
    Examiner, Lehman Brothers Holdings Inc.* 11 March 2010.
13. Werner, R. A. (2014). "Can banks individually create money
    out of nothing?" *International Review of Financial Analysis*,
    36, 1–19. doi:10.1016/j.irfa.2014.07.015.
14. Banco Central do Brasil (2026). *Relatório de Gestão do Pix
    2023–2025.* August 2026.
15. Banco Central do Brasil. *Estatísticas Monetárias* — Sistema
    Gerenciador de Séries Temporais (SGS) / Portal de Dados
    Abertos: monetary aggregates M1–M4 and monetary multiplier.
