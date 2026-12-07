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
  belief is easier when the numbers are verifiable. The
  comparison of the two largest deposit-insurance designs —
  Brazil's FGC and the US FDIC, with the EU and the IADI global
  picture — is in `docs/12-deposit-insurance-fgc-vs-fdic.md`.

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

Four years on, the practice has matured into a small set of
distinct implementations. This section records them as of
December 2026, from the exchanges' own publications and the
audits and papers about them. Figures are the exchanges' own;
BankProof repeats them to describe the practice, not to vouch
for any exchange.

### 9.5.1 Kraken — the auditor model, running since 2014

- **Kraken (2026).** "Kraken releases December 2025 Proof of
  Reserves", Kraken Blog. Attested as of 31 December 2025;
  covers BTC, ETH, SOL, USDC, USDT, XRP and ADA across spot,
  margin, futures and staked assets. An independent
  accountancy firm takes an anonymised snapshot of all client
  balances, aggregates them into a Merkle tree, collects
  Kraken's signatures proving control of the on-chain
  addresses, and checks that holdings exceed the tree total.
  Each client can verify their own inclusion with an
  open-source Merkle verification tool. Kraken states it
  pioneered proof of reserves in 2014 and commits to
  quarterly publication alongside its financial disclosures;
  futures collateral has its own Merkle leaf since the May
  2023 reviews. Kraken's point of pride, stated on its own
  page, is that it includes *total client liabilities* in
  every report — "anything less isn't a full proof of
  reserves."

Kraken is the longest-running and most conservative model:
the tree is built by an accountant, not by a zero-knowledge
circuit, and the assurance rests on that firm's name. Its
weakness is cadence — quarterly — and the thinness of the
attestor market (see §9.5.5).

### 9.5.2 Binance — Merkle tree plus zk-SNARK, since February 2023

- **Binance (2023).** "How zk-SNARKs Improve Binance's Proof
  of Reserves System", Binance Blog. First proof of reserves
  November 2022 (Merkle tree, BTC only); zk-SNARKs added
  February 2023, built with Polyhedra Network. For each user
  balance leaf, the circuit checks three conditions: the
  user's assets are included in the total net balance
  calculation; the user's total net balance is greater than
  or equal to zero; the Merkle root is valid after
  incorporating that user's data. The proof and its public
  inputs are published with each release, and anyone can
  verify both with open-source code.
- **Binance Academy (updated June 2026).** "Improving Crypto
  Transparency With Zero-Knowledge Proofs." Same three
  per-leaf checks, restated for users: inclusion, non-negative
  net balance, valid root.

By mid-2025 coverage had reached 37 tokens, published
monthly (Spark Money, 2026). The design target stated by
Binance is tens of millions of users holding 300+ assets
each. The zk-SNARK closes the negative-balance hole of a
plain Merkle tree — the exchange cannot insert fake accounts
with negative balances to shrink the apparent total — but
it needs a trusted setup, unlike OKX's zk-STARK, and
generating a full proof takes roughly 40–50 hours after a
snapshot (co-CEO Yi He, November 2026), which bounds how
frequently the proof can run.

### 9.5.3 OKX — Merkle sum tree plus zk-STARK, monthly since November 2022

- **OKX (2022–2026).** Proof of Reserves reports, monthly
  since November 2022. 49th report, snapshot 1 November 2026
  (UTC+8): US$ 33.87bn across 21 assets; BTC 108% (169,755
  held / 156,609 owed), ETH 101%, USDT 106%, USDC 100%.
  48th report, snapshot 3 October 2026: US$ 29.4bn in
  primary assets. The method is a zk-STARK over a Merkle sum
  tree — a transparent proof needing no trusted setup — with
  an open-source validator on GitHub (okx/proof-of-reserves)
  that users run against their own inclusion proof.
- **Hacken (2025).** "Proof of Reserves Audit for OKX",
  published 30 January 2025. Independent audit of OKX's 27th
  report: reserve ratio above 100% across the assets in
  scope; 655,653 wallet addresses validated; 21,000 user
  proof files checked; zk-STARK verification plus
  "send-to-self" transactions to validate ownership of the
  wallets.

OKX has the longest unbroken monthly run — 49 consecutive
reports — and the strongest privacy property of the three
large implementations (no trusted setup). Its later reports
name no outside reviewer on the overview page; the Hacken
audit covers the 27th report.

### 9.5.4 Backpack — daily recursive proofs, the cadence frontier

- **OtterSec (2025).** "PoRv2: a fast, transparent ZK-based
  proof of reserves." Built with Backpack: recursive Plonky2
  proofs (batch circuit of 512, recursive circuit of 8);
  750,000 users proved in 8 minutes on a Mac M3 Pro; final
  proof under 500 KB, each inclusion proof ~52 KB. Open
  source at github.com/otter-sec/por_v2, with an open
  verifier server.
- **Backpack (2025).** "Proof of Reserves at Backpack";
  FinanceFeeds, 18 August 2025. Daily public proofs since
  18 August 2025, internal reconciliation every 10 minutes,
  covering spot balances, margin positions and unrealised
  PnL, continuously monitored by OtterSec. Launch snapshot
  (17 August 2025): customer balances US$ 372.6m, reserves
  US$ 374.1m, ratio 100.42%.

Backpack is the only major exchange proving daily, and the
only one covering unrealised PnL — the closest existing
analogue to BankProof's daily cadence. Its existence proves
the daily cadence is achievable; the monthly norm elsewhere
is a choice, not a technical limit.

### 9.5.5 The auditor exits — and the regulator's warning

- **Mazars (December 2022).** On 16 December 2022 Mazars
  suspended all proof-of-reserves work for its crypto
  clients — Binance, Crypto.com and KuCoin — citing
  "concerns regarding the way these reports are understood
  by the public" (statement to Yahoo Finance). Armanino
  quit crypto proof-of-reserves work the same month.
  Crypto.com has published no platform-wide proof of
  reserves since its 9 December 2022 attestation (9 assets),
  while its reserve page still claims 1:1 backing (Protos,
  November 2026).
- **Public Company Accounting Oversight Board (PCAOB).**
  Office of the Investor Advocate, investor advisory on
  third-party verification / proof-of-reserve reports: these
  engagements "are not audits and, consequently, the related
  reports do not provide any meaningful assurance to
  investors or the public"; the procedures "likely do not
  address the crypto entity's liabilities, the rights and
  obligations of the digital asset holders, or whether the
  assets have been borrowed by the crypto entity to make it
  appear they have sufficient collateral". The US SEC's
  Investor.gov bulletin says the same in substance.

Two lessons. First, the attestor market is thin and
reputation-sensitive: the firms that lend their names can
leave, and a proof that depends on a single firm's
continued participation is fragile. Second, an agreed-upon
procedures engagement is not an audit — management chooses
the procedures, and the report covers one point in time.
Coinbase and Gemini publish no proof of reserves at all,
relying on audited financial statements instead
(Blockchain Reporter, December 2026).

### 9.5.6 Summa — the standardisation attempt

- **Ethereum Foundation, Privacy and Scaling Explorations
  (PSE) (2023).** "From CEX to CCEX with Summa", Parts 1–2.
  Summa, started March 2023, is a zero-knowledge
  proof-of-solvency tool for centralised exchanges: a Merkle
  sum tree of liabilities constrained inside a Halo2
  zk-SNARK circuit, with liability commitments stored in a
  smart-contract registry so retrieval is not served from
  the custodian's own frontend. Version 3 moved to
  Hyperplonk with the sumcheck protocol. Notably for
  BankProof, Summa handles fiat reserves by a bank-signed
  certificate attesting that the exchange holds a stated
  amount at the bank — the mirror image of BankProof's
  problem, where the bank itself must certify its own fiat
  liabilities. Summa saw limited production adoption and no
  further development is planned (Spark Money, 2026); it
  stands as a "valuable starting point" and a demonstration
  that ZK-constrained proof of reserves is feasible at
  exchange scale.

### 9.5.7 The October 2026 Binance hack — proof of reserves under stress

On 29 October 2026 attackers drained about US$ 6.3–6.4bn
from Binance's hot wallets across ten blockchains in roughly
20 minutes — the largest crypto theft on record, about four
times the ~US$ 1.5bn Bybit theft of February 2025. Binance
estimates the loss at ~US$ 6.34bn; TRM Labs at US$ 6.36bn.
About US$ 3bn was frozen by stablecoin issuers and other
exchanges. The FBI attributed the theft to TraderTraitor, a
North Korean unit, on 31 October 2026. Binance's own account
traces the entry to a compromised DevOps engineer's laptop
giving access to a service container able to submit
withdrawal transactions (Lukka, 2026; The Block, 2026).

The incident is a live stress test of proof of reserves,
and it cuts both ways:

- **What the proof did.** Binance took a new snapshot at
  00:00 UTC on 31 October, covering 10 tokens, and completed
  the full zero-knowledge proof on 2 November: BTC 100.04%,
  USDT 100.00%. A second snapshot on 12 November covered 198
  tokens (BTC 100.05%, ETH 100.02%, USDT 104.34%). The loss
  was covered from corporate funds — treasury, part of the
  Secure Asset Fund for Users (SAFU) and part of the futures
  insurance fund — with no external loan or capital raise.
  Binance held US$ 134.6bn in on-chain reserves after the
  incident, so the loss was ~4.4% of pre-incident holdings
  (excluding BNB/opBNB). Withdrawals reopened 1 November;
  in the first 9.5 hours users withdrew US$ 4.65bn against
  ~US$ 1bn deposited — a net outflow of US$ 3.65bn, 2.1% of
  assets. On 18 November Binance obtained a US$ 6.5bn
  worldwide freezing order from Abu Dhabi courts against the
  attackers.
- **What the proof did not do.** The theft happened between
  snapshots; no proof in force at the time could have caught
  it. The 31 October proof covered only 10 tokens, and the
  full 198-token proof took until 12 November. A proof of
  reserves is a receipt for a frozen instant, not a guarantee
  about the days before or after — and the 40–50 hours needed
  to generate a full ZK proof is the reason the receipt
  arrives late.

### 9.5.8 The limits, restated — now with a published attack

- **Kim, B., Lee, D., Lee, J. & Lee, W. (2025).**
  "Snapshot Cherry-Picking Attack in CEX Proof of Reserves
  and its Mitigation." *IEEE Access*, 13, 77445–77455.
  doi:10.1109/ACCESS.2025.3564999. A malicious exchange can
  manipulate the snapshot to understate liabilities, making
  reserves appear larger. The authors propose user-taken
  snapshots during a strategic trading pause, with a
  user-driven handshake pause model to minimise disruption.

What proof of reserves cannot do — liabilities left out of
the tree, assets borrowed for the snapshot day, obligations
that never appear as a customer balance, debts to lenders
and affiliates that rank ahead of customers, reserves padded
with the exchange's own token — is exactly what
`docs/07-threat-model-and-limits.md` records. BankProof
inherits those limits honestly; it does not claim to have
solved them by cryptography alone. The Kim et al. result
formalises the snapshot attack: the defence is unannounced,
frequent snapshots with a hash-chained history, so that a
borrowed-for-the-day asset leaves a visible discontinuity.

### 9.5.9 Implications for BankProof (project readings, not facts)

1. **The construction is settled.** Merkle sum tree +
   ZK proof of inclusion and non-negativity + signed asset
   control is now the industry standard, implemented three
   different ways (auditor-built tree, zk-SNARK, zk-STARK).
   BankProof does not need to invent it; it needs to adapt
   it to bank liabilities and to run it daily.
2. **Cadence is the gap.** Monthly is the norm; Backpack
   proves daily is achievable. BankProof's daily minimum is
   the differentiator, not the cryptography.
3. **Copy the recursive prover, not the monthly one.**
   Binance's 40–50 hour proof generation cannot fit a daily
   schedule. OtterSec's PoRv2 (750k users in 8 minutes,
   recursive Plonky2) is the architecture to imitate.
4. **Do not depend on a single attestor.** Mazars and
   Armanino both left in December 2022. The ZK proof must be
   independently verifiable with open-source code, with the
   attestor as an additional layer, not the only one.
5. **Include total liabilities, as Kraken does.** A proof
   that shows assets but not the full liability stock is not
   a proof of reserves at all — it is a wallet list.
6. **Cover the whole balance sheet, not the easy assets.**
   The Binance post-hack proof covered 10 tokens first and
   198 only later; the uncovered tail is where the doubt
   lives. A bank proof must cover all liability classes from
   day one, including off-balance-sheet commitments, or say
   explicitly what it excludes.
7. **The snapshot attack is a design requirement, not a
   footnote.** Unannounced snapshots, hash-chained history,
   and a dispute mechanism in which users can trigger their
   own snapshot check (the Kim et al. idea) belong in the
   protocol, not in a later version.
8. **Fiat needs a signed certificate.** Summa's answer for
   exchange fiat — a bank-signed certificate — generalises:
   any asset that cannot be proven on-chain needs a signed,
   chained, timestamped attestation from its custodian.
   For a bank, the fiat liability *is* the proof object; the
   certificate pattern applies to the bank's own assets held
   elsewhere (correspondent balances, central-bank reserves).
9. **A proof is a trust-repair device, not a guarantee.**
   Binance's post-hack proof did not prevent the theft and
   did not cover the theft window — but it let users verify
   backing independently while withdrawals reopened, and
   outflows stayed at 2.1% of assets. That is the realistic
   promise BankProof makes: verifiable facts, fast, when
   confidence is the scarce resource.

   The proving systems behind these constructions — Groth16,
   Plonk, STARKs, Bulletproofs, recursion and folding, zkVMs,
   and the small-field turn — are surveyed in depth in
   `docs/13-zero-knowledge-proofs-for-liabilities.md`
   (research round 11).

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

## 9.8 Formalising accounting invariants: what already exists, and the gap

BankProof's formal layer (`docs/02-formal-model.md`,
`formal/BankProof.lean`, `formal/BankProofChallenge.lean`) does
not start from zero. Three lineages meet here: the algebra of
double entry, the ontology of economic events, and the
machine-checked formalisation of ledgers and authenticated data
structures. This section records what each lineage already
proves — so that BankProof neither re-proves it nor claims it —
and states precisely what is still missing, which is the work
this project exists to do.

### 9.8.1 The algebra of double entry: Pacioli, Ellerman, Mattessich, Ijiri

Double-entry bookkeeping was first published as a system by
Luca Pacioli in 1494 (*Summa de arithmetica, geometria,
proportioni et proportionalita*, Venice). Its mathematical
content — that a T-account is an ordered pair of unsigned
numbers (debits, credits), and that the accounting equation is
the group of differences over those pairs — was first stated
explicitly only in 1982, and is developed in full by David
Ellerman (2014, "On Double-Entry Bookkeeping: The Mathematical
Treatment", *Accounting Education* 23(5), 483–501;
arXiv:1407.1898). Ellerman's identification is: T-accounts =
ordered pairs in the group of differences (the "Pacioli
group"); the balance-sheet identity A = L + E is then a
theorem of the group structure, not a convention; and the
method generalises immediately to multi-dimensional vectors
(one entry per type of property). The lesson BankProof takes
from Ellerman: an invariant that is a theorem of the underlying
algebra cannot be broken by a bookkeeping error — only by
leaving the algebra, i.e. by omitting or inventing entries.
That is why BankProof's Invariant 8 (completeness of the
liability list) is stated alongside the identity, not after it:
the identity is vacuous over an incomplete list.

Richard Mattessich (1964, *Accounting and Analytical Methods*)
gave accounting its first axiomatic treatment: accounting as a
measurement system with explicit axioms, in which ledger
operations are linear-algebraic. Yuji Ijiri (1982,
*Triple-Entry Bookkeeping and Income Momentum*, American
Accounting Association, Studies in Accounting Research; and
1986, "A Framework for Triple-Entry Bookkeeping", *The
Accounting Review* 61(4), 745–759) showed that double entry is
not absolute but logically extendable: his third dimension is
*momentum* — earnings rates in dollars per unit of time, which
integrate over time into wealth. Ijiri's point matters for
BankProof in the negative: a bank's snapshot is a *stock*
(wealth) statement, and no flow statement can substitute for
it; momentum accounting is a different extension from the one
BankProof builds, and the two must not be confused (see §9.8.3).

### 9.8.2 The REA ontology: McCarthy (1982)

William E. McCarthy (1982, "The REA Accounting Model: A
Generalized Framework for Accounting Systems in a Shared Data
Environment", *The Accounting Review*, July 1982, 554–578)
proposed modelling accounting directly on economic reality:
**R**esources, **E**vents, **A**gents, with the *duality
principle* — every economic exchange has a give event and a
take event — as the core. In REA, debits, credits and many
general-ledger accounts disappear as stored objects; they are
derived views computed from events. REA underlies ISO/IEC
15944-4 (Accounting and Economic Ontology) and much of modern
accounting-systems teaching. For BankProof, REA is the
ontological justification for modelling a deposit as a *claim*
(an event-derived liability) rather than as a number in a
column: the liability list that the Merkle sum tree commits to
is, in REA terms, the set of outstanding claims, and
completeness (Invariant 8) is the requirement that no claim be
missing from that set. REA also warns BankProof against
over-fitting to the chart of accounts: the proof object must
commit to claims, not to one bank's internal account codes.

### 9.8.3 Triple entry with cryptography: Grigg (2005)

Ian Grigg (2005, "Triple Entry Accounting", working paper,
Systemics Inc., rev. 1.7, 25 December 2005) gave
"triple-entry accounting" a second, cryptographic meaning,
distinct from Ijiri's: a digitally signed receipt, held in a
shared transaction repository, is a third entry that both
parties to a transaction sign and neither can rewrite — "the
receipt is the transaction". Grigg's three roles (offer,
acceptance, validation) produce three entries for each
transaction. BankProof's snapshot is Grigg's third entry
scaled up to a whole bank: the bank's books and the
depositors' own records are the two private entries; the
published, signed, hash-chained snapshot — with its Merkle
sum root over all liabilities — is the shared third entry
that neither the bank nor any depositor controls alone. The
depositor's self-check (recompute her leaf, verify inclusion
against the published root) is exactly Grigg's receipt check.
What Grigg did not do, and BankProof must: state what the
third entry *proves* — not merely that a transaction
happened, but that the whole liability set sums to the
published total and that the resulting ratios clear the Basel
minima. A receipt proves occurrence; a proof object must
prove solvency.

### 9.8.4 Machine-checked formalisations

The nearest prior art to BankProof's Lean layer, and the
standard it must meet:

- **ledger-semantics (Ledger project).** A Lean 4 formalisation
  of the mathematical semantics of double-entry plain-text
  accounting, proved against Mathlib, with an executable
  oracle built from the same definitions; the C++ Ledger
  project uses the oracle to test implementations. Journals
  are modelled as the free symmetric strict monoidal category
  over finite multisets of accounts; money enters through
  valuations (additive homomorphisms); the master theorem
  `balanced_generators_balance` (in `Ledger/Theorems.lean`)
  shows every morphism built from balanced entries is itself
  balanced, and `trial_balance` states the resulting equality
  of debits and credits. This is the closest existing
  machine-checked proof of a bookkeeping invariant — but it
  operates at the *journal* level: it proves balanced entries
  imply a balanced journal. It says nothing about solvency
  ratios, about snapshots, or about attestations.
- **bookspec.** A formal specification of double-entry
  bookkeeping: every rule stated normatively, sourced to its
  authority, with 39 numbered laws, each with the Lean
  theorems that prove it (`Bookspec.law_*` in
  `Bookspec/Laws.lean`), plus a checker and a runner that
  drive engines (including GnuCash) through hand-worked
  examples. bookspec is the model for how BankProof should
  treat its own rules: each invariant sourced, stated as a
  Lean theorem, and checked by an independent runner — not
  by the code that produces the numbers.
- **Authenticated data structures.** Merkle-tree inclusion
  proofs have been machine-checked in two traditions.
  Lochbihler & Marić (2020, "Authenticated Data Structures
  as Functors in Isabelle/HOL", 2nd Workshop on Formal
  Methods for Blockchains, FMBC 2020,
  doi:10.4230/OASIcs.FMBC.2020.5; formalisation in the
  Archive of Formal Proofs) define authenticated data
  structures as datatypes in Isabelle/HOL, in the *symbolic
  model* — hash collisions are assumed not to occur — and
  model Canton's hierarchical transactions as an application.
  Gregersen, Agarwal & Tassarotti (2025, "Logical Relations
  for Formally Verified Authenticated Data Structures",
  arXiv:2501.10802 [cs.LO], 18 January 2025) give the first
  complete Coq/Iris proof of security and correctness for a
  library that *generates* authenticated data structures
  (the λ• / Authentikit lineage of Miller et al. and Atkey),
  with Merkle trees as the canonical example: if the verifier
  accepts, either the ideal execution would have returned the
  same value or a hash collision occurred. Both prove
  inclusion-proof soundness for *plain* Merkle trees. Neither
  treats *sum* trees, where each node also carries a sum and
  the property to prove is about the total, not only about
  membership.
- **Algebraic accounting (Seddiqi, 2026).** "Algebraic
  Accounting: A Vector-Algebraic Framework for Immutable,
  Branchable Financial Ledgers" (K³Labs Working Paper v1.0,
  April 2026) models a ledger as a state vector in ℝⁿ,
  transactions as delta vectors, and proves determinism,
  reconstructability and invariant preservation for the core
  operations, with SHA-256 content hashing for immutability.
  It is a working paper, not peer-reviewed, and it stays at
  the ledger level; it does not touch bank solvency. Cited
  here as the most recent statement of the algebraic
  programme, and for its explicit lineage (Pacioli, Ellerman,
  Mattessich, Ijiri).
- **Adjacent: formal ledger specifications (Intersect MBO).**
  The Cardano Conway-era ledger is specified as a transition
  system in Agda — a machine-checked ledger, but for a
  blockchain's UTxO and governance rules, not for accounting
  invariants. It shows the method scales to production
  ledgers; it does not supply BankProof's theorems.

### 9.8.5 The gap BankProof fills — and what it has not yet proved

No prior work found in this round formalises, in Lean or any
other prover, the three things together that make a bank
solvency proof object:

1. the balance-sheet identity *together with* the Basel ratio
   thresholds (CET1 ≥ 4.5%, Tier 1 ≥ 6%, total ≥ 8%,
   leverage ≥ 3%, LCR/NSFR ≥ 100%) as a single *snapshot*
   validity predicate;
2. Merkle *sum* tree completeness — root sum equals the sum
   of the leaves, no omission, no double counting — as
   theorems about that predicate's liability input; and
3. the signed, hash-chained snapshot as a proof object whose
   verification is mechanical.

That conjunction is BankProof's contribution, and it is the
content of `formal/BankProof.lean` and
`formal/BankProofChallenge.lean`. The honest state of that
contribution, as of this round (7 December 2026):

- `formal/BankProof.lean` *states* Invariants 1, 2, 5, 6, 7
  as Lean definitions over `Rat` and `isValidProof` as their
  conjunction. These are definitions, not yet proved
  theorems — the file is a sketch, and says so.
- `formal/BankProofChallenge.lean` states 7 Merkle sum-tree
  theorems (inclusion soundness and completeness, root sum =
  leaf sum, no double counting, no omission, root binding)
  plus 2 helper lemmas, all currently with `sorry`, and one
  proved result: decidability of the snapshot ratio checks.
  The file compiles under Lean 4.15.0; a solution removes
  every `sorry` so that `#print axioms` shows no `sorryAx`.
- Hash assumptions are explicit hypotheses
  (`HashAssumptions`), taken as arguments by the theorems
  that need them — collision resistance is a hypothesis,
  never silently assumed. This is the same discipline as
  Lochbihler & Marić's symbolic model and Gregersen et al.'s
  "or a hash collision occurred" formulation, and it is
  deliberate: a proof object must say what it assumes.

Design consequences drawn from the prior work above, adopted
as project policy:

1. **State each invariant as a Lean definition with a named
   theorem** (ledger-semantics, bookspec): the checker is a
   proof, not a script, and an independent runner must be
   able to verify a snapshot without trusting the code that
   produced it.
2. **Derive the identity from the algebra where possible**
   (Ellerman), but keep the snapshot predicate independent
   of any journal implementation: BankProof verifies
   published snapshots, it does not re-implement a bank's
   ledger.
3. **Treat hash-collision freedom as an explicit hypothesis**
   (Lochbihler & Marić; Gregersen et al.), stated in the
   proof object itself.
4. **Keep the third-entry discipline** (Grigg): the public
   root is the entry no single party controls, and the
   depositor's leaf check is the receipt check.
5. **Model liabilities as claims, not account codes** (REA):
   the tree commits to the set of outstanding claims.

Open questions for later rounds: whether Ellerman's
multi-dimensional Pacioli group gives a cleaner statement of
Invariant 8 (completeness across asset/liability classes);
whether the bookspec law structure can be reused for
BankProof's rule records; and whether a Lean formalisation of
Merkle *sum* trees already exists anywhere — none was found
in this round, and if one exists it would shorten the
challenge considerably.

## 9.9 Case log: bank failures 2023–2026

Between 10 March 2023 and 27 November 2026, sixteen
FDIC-insured banks failed in the United States: five in 2023,
two in 2024, two in 2025, seven in 2026. The count is small;
the distribution is not. The 2023 failures included three of
the four largest bank failures in US history; the 2026
failures include the largest since April 2024. The source of
record for the list is the FDIC's Failed Bank List; asset and
deposit figures below are the banks' last reported figures
before failure (the FDIC convention), and DIF costs are FDIC
estimates, revised as receiverships are wound down — the
vintage is given where it matters. Two further cases belong
in the log without being failures: Credit Suisse, rescued by
forced merger in March 2023, and Silvergate Bank, which
announced a voluntary wind-down on 8 March 2023 rather than
failing.

| Bank | Closed | Assets | Deposits | Acquirer | FDIC est. DIF cost |
|---|---|---|---|---|---|
| Silicon Valley Bank, Santa Clara CA | 10 Mar 2023 | US$ 209.0bn | US$ 175.4bn | First–Citizens | US$ 16.1bn* |
| Signature Bank, New York NY | 12 Mar 2023 | US$ 110.4bn | US$ 88.6bn | Flagstar | US$ 2.4bn* |
| First Republic Bank, San Francisco CA | 1 May 2023 | US$ 212.6bn† | US$ 176.4bn† | JPMorgan Chase | US$ 13bn |
| Heartland Tri-State Bank, Elkhart KS | 28 Jul 2023 | US$ 139m | US$ 130m | Dream First | ~US$ 43m‡ |
| Citizens Bank, Sac City IA | 3 Nov 2023 | US$ 60m | US$ 52m | Iowa Trust & Savings | ~US$ 12m‡ |
| Republic First Bank, Philadelphia PA | 26 Apr 2024 | US$ 6.0bn | US$ 4.4bn | Fulton | US$ 667m |
| First National Bank of Lindsay, Lindsay OK | 18 Oct 2024 | US$ 108m | US$ 98m | First Bank & Trust | ~US$ 43m§ |
| Pulaski Savings Bank, Chicago IL | 17 Jan 2025 | US$ 50m | US$ 43m | Millennium | US$ 32m‡ |
| Santa Anna National Bank, Santa Anna TX | 27 Jun 2025 | US$ 77m¶ | US$ 71m¶ | Coleman County State | US$ 10m‡ |
| Metropolitan Capital Bank & Trust, Chicago IL | 30 Jan 2026 | US$ 261m | US$ 212m | First Independence | ~US$ 20m |
| Community Bank and Trust – West Georgia, LaGrange GA | 1 May 2026 | US$ 306m | US$ 296m | Anchor | ~US$ 97m‡ |
| Kentland Federal S&L, Kentland IN | 10 Jul 2026 | US$ 4m | US$ 4m | Kentland Bank | ~US$ 1m‡ |
| Small Business Bank, Lenexa KS | 17 Jul 2026 | US$ 73m | US$ 69m | Farmers State Bank of Oakley | ~US$ 6m‡ |
| Tioga-Franklin Savings Bank, Philadelphia PA | 21 Aug 2026 | not verified | not verified | Second Federal S&L of Philadelphia | not verified |
| Nano Banc, Irvine CA | 25 Sep 2026 | US$ 736m | US$ 686m | Sunwest | ~US$ 114m |
| United Fidelity Bank, fsb, Evansville IN | 27 Nov 2026 | US$ 5.9bn | US$ 5.4bn | First–Citizens | US$ 1.83bn |

\* Revised FDIC estimate; the initial estimates were US$ 20bn
(SVB) and US$ 2.5bn (Signature). † First Republic's assets
were US$ 229.1bn at 31 December 2022; US$ 212.6bn is the
at-closing figure. Its deposits were US$ 176.4bn at
31 December 2022 and US$ 104.5bn by 13 April 2023. ‡ FDIC
estimate as of 31 July 2026 (compilation of FDIC BankFind
data). § FDIC preliminary estimate at closure; the Treasury
Inspector General's review puts the loss at US$ 42.3m. ¶
Santa Anna's assets had already fallen to US$ 63.8m and
deposits to US$ 53.8m by 18 June 2025, nine days before
closure; the FDIC's initial cost estimate was US$ 23.7m,
revised to US$ 9.8m by 31 July 2026.

By year: 2023 — 5 failures, about US$ 532bn in assets
(at-closing figures); 2024 — 2 failures, about US$ 6.0bn;
2025 — 2 failures, about US$ 126m; 2026 — 7 failures so far,
at least US$ 7.3bn (Tioga-Franklin excluded, figures
unverified). There were no FDIC-insured failures at all in
2018, 2021 or 2022. The FDIC Failed Bank List page fetched
for this round was last updated 21 August 2026 and therefore
does not yet show Nano Banc or United Fidelity; those two
are confirmed from FDIC press releases and the FDIC's "Bank
Failures in brief" page.

### 9.9.1 The 2023 triad: SVB, Signature, First Republic

SVB is treated in §9.3; the other two complete the pattern.
All three were closed by their state regulator with the FDIC
appointed receiver, all three were resolved through bridge
banks and purchase-and-assumption sales, and all three were
the largest failures of their kind: First Republic the
second-largest bank failure in US history (after Washington
Mutual, US$ 307bn, 2008), SVB the third, Signature the
fourth (Congressional Research Service, 2023).

**Signature Bank** (closed 12 March 2023 by the New York
State Department of Financial Services) had grown 64% in
assets between 2019 and 2020 and funded that growth
overwhelmingly with uninsured deposits, about a fifth of
them from crypto-industry clients. The FDIC's own review
(28 April 2023) blames "poor management" and a "rapid,
unrestrained growth" strategy pursued without adequate risk
management, and is unusually candid about the supervisor:
an average of 40% of positions in the FDIC's New York large
bank supervisory staff were vacant or filled by temporary
employees from 2020. On 10 March 2023 — the day SVB failed
— Signature lost 20% of its deposits in a matter of hours,
after its management had rejected examiner concerns about
uninsured-deposit stability as late as noon that day. The
FDIC was also preparing a consent order against the bank for
apparent Bank Secrecy Act / anti-money-laundering and
sanctions violations. Flagstar Bank bought substantially all
deposits and about US$ 38.4bn of assets.

**First Republic Bank** (closed 1 May 2023 by the California
Department of Financial Protection and Innovation) was the
14th-largest US bank. Its deposits fell from US$ 176.4bn at
the end of 2022 to US$ 104.5bn by 13 April 2023 — a
US$ 72bn run spread over weeks rather than a single day —
before the FDIC sold it to JPMorgan Chase the same day it
was closed, with a loss-share agreement on the loan books.
No systemic risk determination was made for First Republic,
unlike SVB and Signature; its US$ 13bn DIF cost therefore
falls directly on the fund rather than on the special
assessment described below.

The three failures together cost the DIF about US$ 31.5bn
on the revised estimates. On 12 March 2023 the Treasury
Secretary, on the recommendation of the FDIC and Federal
Reserve boards, invoked the systemic risk exception for SVB
and Signature, protecting all depositors including the
uninsured; the FDIC estimated about US$ 15.8bn of the
combined loss was attributable to covering uninsured
deposits, recoverable by law through special assessments on
the industry. The Deposit Insurance Fund held US$ 128.2bn
at 31 December 2022. The same day, the Federal Reserve
created the Bank Term Funding Program (BTFP) under section
13(3) of the Federal Reserve Act: one-year loans against
Treasuries and agency securities valued at par, with no
haircut — a facility designed precisely so that banks would
not have to realise the unrealised losses that killed SVB.
It stopped extending new credit on 11 March 2024; by
7 March 2025 all loans had been repaid in full (Federal
Reserve, FEDS 2025-099).

### 9.9.2 Credit Suisse: the failure that did not happen

Credit Suisse is the control case for everything in this
log: a global systemically important bank (G-SIB) that met
its capital and liquidity requirements at group level four
days before it was taken over, and died anyway — of a
loss of confidence. The sequence, all from the bank's own
reporting and the Swiss authorities' records: a CHF 7.3bn
net loss for 2022; net asset outflows of CHF 110.5bn in the
fourth quarter of 2022 and CHF 61.2bn in the first quarter
of 2023; on 15 March 2023 the chairman of its largest
shareholder, Saudi National Bank, said "absolutely not" when
asked about another capital injection; the Swiss National
Bank offered a CHF 50bn liquidity backstop the same day and
it did not stop the run. Over the weekend of 17–19 March
the Federal Council, FINMA and the SNB engineered a
takeover by UBS for CHF 3bn in shares, backed by up to
CHF 100bn in SNB liquidity assistance (plus a further
CHF 100bn emergency facility) and a CHF 9bn federal loss
guarantee, under an emergency ordinance that suspended
shareholder votes. FINMA ordered the write-down to zero of
about CHF 16bn of Additional Tier 1 (AT1) bonds — while
shareholders, who rank *below* AT1 holders in the normal
loss hierarchy, received CHF 3bn in UBS shares. The
inversion was possible because the bond terms provided for
a write-down on "extraordinary support from the public
sector", and the ordinance was amended on 19 March to
authorise FINMA to order it.

Three post-mortems matter for BankProof. FINMA's own
*Lessons Learned from the CS Crisis* (19 December 2023)
documents years of supervisory findings — Archegos,
Greensill, repeated strategy changes — that did not prevent
the run. The Swiss Parliamentary Investigation Committee
(PUK), set up 8 June 2023, heard 79 people in 45 sessions
and reviewed more than 30,000 pages; its report of
17 December 2024 (published 20 December 2024) placed
primary blame on Credit Suisse's board and management for
years of mismanagement, found no misconduct by the
authorities that caused the collapse, and still addressed 20
recommendations to the Federal Council — including
restricting future easing of capital and liquidity
requirements for systemically important banks, after finding
the bank would have breached its capital requirements in
2021 and 2022 without a regulatory filter. And on
1 October 2025 the Swiss Federal Administrative Court, in a
partial decision on appeals by about 3,000 complainants,
revoked FINMA's 19 March 2023 decree: the write-off lacked
legal basis, because the contractual viability event had not
been triggered — at the time of the write-off the bank was
sufficiently capitalised and met its regulatory capital
requirements, and the federal and SNB measures served solely
to ensure liquidity. The decision is subject to appeal to
the Federal Supreme Court, and the court has not yet decided
whether the write-off must be reversed. The episode is a
live demonstration that the creditor hierarchy itself can
be rewritten by emergency ordinance after the fact — and
then unwritten by a court two and a half years later.

### 9.9.3 The small-bank pattern, 2023–2026: fraud and concentration

Strip out the three 2023 giants, Republic First and United
Fidelity, and the remaining eleven failures are community
banks with assets under US$ 1bn — and their causes are
strikingly different from the giants'. Two mechanisms
dominate: insider fraud that falsified the bank's own
records, and single-name or single-sector concentration.

**Fraud.** Heartland Tri-State Bank (Elkhart, Kansas,
US$ 139m in assets) failed because its chief executive,
Shan Hanes, wired US$ 47.1m of bank funds — more than the
bank's US$ 13.7m of capital — to cryptocurrency wallets in
10–11 transfers over eight weeks in mid-2023, after being
drawn into a "pig butchering" investment scam on WhatsApp.
He had begun with his own money in late 2022, then stole
from the bank, his church, an investment club and his
daughter's college fund. He pleaded guilty to embezzlement
by a bank officer in May 2024 and was sentenced in August
2024 to 24 years and five months — the maximum under the
guidelines — and was banned from banking by the Federal
Reserve in November 2024. The FBI recovered about US$ 8m
from a Tether wallet; in June 2025 the Department of Justice
tied the same scam network to a US$ 225m USDT laundering
seizure, identifying US$ 3.3m of Hanes's money inside it.

The First National Bank of Lindsay (Oklahoma, US$ 108m)
was closed on 18 October 2024 over "false and deceptive"
bank records; the FDIC said alleged fraud caused the
failure. Its former president and CEO, Danny Seibel, was
indicted by a federal grand jury in December 2025 on 18
counts — conspiracy and bank fraud, ten counts of making
false entries, obstruction of an examination, and failure to
maintain an anti-money-laundering programme — for issuing
loans to friends and neighbours that were never repaid or
never recorded, posting fake loans, and altering maturity
dates, due dates and past-due status in the core system to
hide problem loans. Pulaski Savings Bank (Chicago,
US$ 49.5m) failed on 17 January 2025 with US$ 20.7m of
deposits kept off the core system entirely, according to the
FDIC Inspector General's review — the most expensive
failure since at least 2019 as a share of assets (about
58–64% of assets, depending on the vintage of the estimate).
The Santa Anna National Bank (Texas) was closed on
27 June 2025 after the OCC found its assets "substantially
dissipated through unsafe or unsound practices", with the
FDIC citing suspected fraud; the Treasury Inspector
General's review (March 2026) found the same pattern as
Lindsay — the bank's own records described troubled loans
as healthier than they were. Citizens Bank (Sac City, Iowa,
US$ 60m, November 2023) is the one small 2023 failure
without a fraud finding in the sources checked this round.

**Concentration.** Republic First Bank (Philadelphia,
US$ 6bn) failed the way SVB did, a year later and a
hundred times smaller: unable to hold its held-to-maturity
securities to maturity, it had to recognise about US$ 500m
of fair-value losses, which drove its capital ratios below
zero. The FDIC Inspector General's material loss review
(November 2024) adds a dysfunctional board and management
team that could not adjust strategy, and liquidity
projections that depended on Federal Reserve secondary
credit and Federal Home Loan Bank advances — including
US$ 660m of BTFP and FHLB advances maturing in August
2024. United Fidelity Bank (Evansville, Indiana,
US$ 5.9bn) is the sharpest concentration case in the log:
89% of its US$ 3.06bn loan book was multifamily
residential property, largely affordable-housing projects
tied to its own parent group, and more than 93% of its
loans went to two borrowers. On 30 June 2026 it looked
well capitalised — a 10.16% leverage ratio and 15.08%
total risk-based capital, both above its consent-order
minimums. One quarter later noncurrent loans had jumped
from US$ 16.2m to US$ 2.16bn (70.6% of the loan book),
year-to-date charge-offs reached US$ 362.6m, and the OCC
closed it on 27 November 2026. The FDIC's US$ 1.83bn
estimated cost is about 31% of assets — roughly three
times SVB's loss rate — and it is the costliest failure
for the fund since 2023. Nano Banc (Irvine, California,
US$ 736m, September 2026) was closed for deteriorating
condition, failure to comply with an enforcement order and
a multi-year pattern of management problems, with
shareholder equity below the 3% statutory minimum.

### 9.9.4 The regulatory aftermath

The Financial Stability Board's review *2023 Bank Failures:
Preliminary lessons learnt for resolution* (10 October
2023) upheld the international resolution framework as
feasible — it gave the Swiss authorities an executable
alternative to the merger they chose — but drew three
conclusions that matter here: Credit Suisse showed the need
for an effective temporary public-sector liquidity backstop
that banks are operationally ready to use; the US failures
showed that banks not identified as G-SIBs can still be
systemically significant in failure, and that the scope of
resolution planning and loss-absorbing-capacity
requirements may need to extend to them (long-term debt
ranking below uninsured deposits could have forestalled, or
largely reduced, the runs or the need for the systemic risk
exception); and bank runs are now faster, with social media
a visible accelerant in SVB's case. The Basel Committee's
companion *Report on the 2023 banking turmoil* (October
2023) assessed the prudential and supervisory response,
including questions about the design and calibration of the
Basel III liquidity standards. Both reports are preliminary
lessons-learnt exercises, not rule changes — but the US
agencies' long-term-debt proposal for large banks, already
underway before March 2023, is the direct regulatory
descendant of the FSB's second conclusion.

### 9.9.5 What the case log means for BankProof (project readings, not facts)

1. **Runs are now measured in hours; disclosure is measured
   in quarters.** SVB lost US$ 42bn in a day; Signature
   lost a fifth of its deposits in hours; United Fidelity
   went from well capitalised to closed in one quarter.
   A quarterly Pillar 3 table cannot be the tripwire for
   any of these. The case log is the empirical case for
   daily proof: the failure modes in it move faster than
   the publication cycle that is supposed to catch them.
2. **There are two different failure modes, and a proof
   object must cover both.** Large banks die of liquidity
   runs on uninsured deposits plus unrealised losses the
   balance sheet is allowed not to show (SVB, Signature,
   First Republic, Republic First). Small banks die of
   falsified records (Heartland Tri-State, Lindsay,
   Pulaski, Santa Anna). A proof that merely re-publishes
   the bank's own books catches the first mode and is
   blind to the second: the Lindsay and Pulaski cases are
   precisely banks whose books lied. Hence the design
   requirement already in `docs/02-formal-model.md` —
   the liability tree must be independently verifiable
   by depositors checking their own leaves, and the
   proof must be hash-chained so that a restated history
   is visible, not silently overwritten.
3. **The DIF loss rate is the price of opacity.** United
   Fidelity cost the fund ~31% of assets; Lindsay ~40%;
   Pulaski ~58–64%; the 2023 triad ~6% of combined
   assets. Small-bank fraud is expensive per dollar of
   assets because nothing is discovered until the bank is
   already hollow. Early, public, verifiable liability
   data is the cheapest loss-mitigation the fund never
   had.
4. **Meeting the ratios is not the same as being safe.**
   Credit Suisse met its capital and liquidity
   requirements days before its rescue; United Fidelity
   met its consent-order capital minimums one quarter
   before closure. A proof object that reports ratios
   alone repeats the error. BankProof's snapshot must
   commit to the liability *stock* itself — the thing
   that runs — not only to ratios computed from it.
5. **The liability stack that a proof commits to must
   include the instruments whose treatment can change.**
   The AT1 write-down, and its partial reversal by a
   court two and a half years later, show that the
   creditor hierarchy is a legal fact that can be
   rewritten after the event. A proof object should
   commit to the full stack — deposits, senior debt,
   AT1, equity — with the governing terms referenced,
   so that a later reordering is at least visible
   against what was committed.
6. **The supervisor is part of the system being proved,
   not an outside guarantor.** The FDIC's Signature
   review concedes its own staffing gaps; the PUK
   concedes coordination failures; the FSB concedes the
   framework was not operationalised. BankProof's
   premise is that verification must not depend on any
   single institution — bank, auditor or supervisor —
   staying competent and honest. That is why the proof
   must be checkable by any depositor with a leaf, and
   why the attestor in the design is named and liable
   rather than anonymous.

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
16. Binance (2023). "How zk-SNARKs Improve Binance's Proof of
    Reserves System." Binance Blog, February 2023.
17. Binance Academy (updated June 2026). "Improving Crypto
    Transparency With Zero-Knowledge Proofs."
18. Ethereum Foundation, Privacy and Scaling Explorations (PSE)
    (2023). "From CEX to CCEX with Summa", Parts 1–2.
    pse.dev.
19. Hacken (2025). "Proof of Reserves Audit for OKX." 30 January
    2025 (updated 13 November 2026).
20. Kim, B., Lee, D., Lee, J. & Lee, W. (2025). "Snapshot
    Cherry-Picking Attack in CEX Proof of Reserves and its
    Mitigation." *IEEE Access*, 13, 77445–77455.
    doi:10.1109/ACCESS.2025.3564999.
21. Kraken (2026). "Kraken releases December 2025 Proof of
    Reserves, continuing our commitment to trust through
    transparency." Kraken Blog.
22. Lukka (2026). "Following the $6.3 Billion: Inside the Binance
    Exploit with Lukka Blockchain Analytics." November 2026.
23. OKX (2022–2026). Proof of Reserves reports, monthly since
    November 2022; 49th report, snapshot 1 November 2026.
24. OtterSec (2025). "PoRv2: a fast, transparent ZK-based proof
    of reserves." osec.io.
25. Public Company Accounting Oversight Board (PCAOB), Office of
    the Investor Advocate. Investor advisory on third-party
    verification / proof-of-reserve reports.
26. The Block (2026). "Binance: Security Incident Response and
    Market Resilience." November 2026.
27. Backpack (2025). "Proof of Reserves at Backpack."
    learn.backpack.exchange; FinanceFeeds, 18 August 2025.
28. Protos (2026). "Crypto.com hasn't published a proof of
    reserves in four years." 29 November 2026.
29. Spark Money (2026). "Proof of Reserves After FTX: How Bitcoin
    Exchanges Prove Solvency and Why It Still Falls Short";
    "Crypto Proof of Reserves: Attestation Services Compared."
30. AInvest (2026). "Binance's Post-Hack Proof of Reserves: The
    Receipt, and What It Doesn't Prove." November 2026.

## Bibliography — additions, research round 07 (7 Dec 2026)

31. Pacioli, L. (1494). *Summa de arithmetica, geometria,
    proportioni et proportionalita.* Venice. (Double-entry
    bookkeeping first published as a system, in *Particularis
    de computis et scripturis*.)
32. Ellerman, D. (2014). "On Double-Entry Bookkeeping: The
    Mathematical Treatment." *Accounting Education*, 23(5),
    483–501. doi:10.1080/09639284.2014.949803.
    arXiv:1407.1898. (The treatment was first published in
    1982; T-accounts as ordered pairs in the group of
    differences, the "Pacioli group".)
33. Mattessich, R. (1964). *Accounting and Analytical Methods:
    Measurement and Projection of Income and Wealth in the
    Micro- and Macro-Economy.* Richard D. Irwin.
34. Ijiri, Y. (1982). *Triple-Entry Bookkeeping and Income
    Momentum.* American Accounting Association, Studies in
    Accounting Research.
35. Ijiri, Y. (1986). "A Framework for Triple-Entry
    Bookkeeping." *The Accounting Review*, 61(4), 745–759.
36. McCarthy, W. E. (1982). "The REA Accounting Model: A
    Generalized Framework for Accounting Systems in a Shared
    Data Environment." *The Accounting Review*, July 1982,
    554–578.
37. Grigg, I. (2005). "Triple Entry Accounting." Working
    paper, Systemics Inc., rev. 1.7, 25 December 2005.
    iang.org/papers/triple_entry.html.
38. Ledger project. *ledger-semantics* repository (GitHub):
    the mathematical semantics of double-entry plain-text
    accounting, formalised in Lean 4 and proved against
    Mathlib; master theorem `balanced_generators_balance` in
    `Ledger/Theorems.lean`; executable oracle used by the C++
    Ledger project. (README read via a mirror of the
    repository page, 7 December 2026; direct GitHub fetch
    redirected in this round.)
39. bookspec. *A formal accounting specification, with a
    checker, a runner and examples.* git.swaits.com/swaits/
    bookspec. 39 numbered laws, each with the Lean theorems
    that prove it (`Bookspec.law_*` in `Bookspec/Laws.lean`).
    Accessed 7 December 2026.
40. Lochbihler, A. & Marić, O. (2020). "Authenticated Data
    Structures as Functors in Isabelle/HOL." 2nd Workshop on
    Formal Methods for Blockchains (FMBC 2020), OpenAccess
    Series in Informatics. doi:10.4230/OASIcs.FMBC.2020.5.
    Formalisation in the Archive of Formal Proofs.
41. Gregersen, S. O., Agarwal, C. & Tassarotti, J. (2025).
    "Logical Relations for Formally Verified Authenticated
    Data Structures." arXiv:2501.10802 [cs.LO], 18 January
    2025. Mechanised in Coq with the Iris framework.
42. Seddiqi, R. (2026). "Algebraic Accounting: A
    Vector-Algebraic Framework for Immutable, Branchable
    Financial Ledgers." K³Labs Working Paper v1.0, April
    2026. (Working paper, not peer-reviewed.)
43. Intersect MBO. *Formal Ledger Specifications* (Agda) —
    Conway-era ledger transition system.
    intersectmbo.github.io/formal-ledger-specifications.
    (Adjacent work.)

## Bibliography — additions, research round 08 (7 Dec 2026)

44. Federal Deposit Insurance Corporation. *Failed Bank
    List.* fdic.gov/bank/individual/failed/cbg.html.
    Accessed 7 December 2026 (page last updated 21 August
    2026 at fetch; Nano Banc and United Fidelity confirmed
    from FDIC press releases and the FDIC "Bank Failures in
    brief" page).
45. Federal Deposit Insurance Corporation (2023). *FDIC's
    Supervision of Signature Bank.* 28 April 2023.
46. Board of Governors of the Federal Reserve System (2023).
    *Review of the Federal Reserve's Supervision and
    Regulation of Silicon Valley Bank.* 28 April 2023.
    (Already entry 4; the Barr report.)
47. U.S. Government Accountability Office (2023). *Bank
    Regulation: Preliminary Review of Agency Actions Related
    to March 2023 Bank Failures.* GAO-23-106736, 28 April
    2023; and GAO testimony GAO-23-106857 (2023).
48. Congressional Research Service (2023). *Financial
    Institution Insolvency and the Federal Response to the
    Regional Bank Failures of 2023.* CRS R47658.
49. Federal Deposit Insurance Corporation (2023). Testimony
    of Chairman Martin J. Gruenberg before the U.S. Senate
    Committee on Banking, Housing, and Urban Affairs, May
    2023 (revised DIF estimates: SVB US$ 16.1bn, Signature
    US$ 2.4bn; US$ 15.8bn attributable to uninsured
    deposits; DIF balance US$ 128.2bn at 31 December 2022).
50. Financial Stability Board (2023). *2023 Bank Failures:
    Preliminary lessons learnt for resolution.*
    10 October 2023. fsb.org/uploads/R101023.pdf.
51. Basel Committee on Banking Supervision (2023). *Report
    on the 2023 banking turmoil.* October 2023.
52. Board of Governors of the Federal Reserve System (2025).
    "The Federal Reserve's Response to the 2023 Banking
    Turmoil: The Bank Term Funding Program." *Finance and
    Economics Discussion Series* 2025-099, 4 November 2025.
    (BTFP authorised 12 March 2023; ceased extending credit
    11 March 2024; all loans repaid in full by 7 March 2025.)
53. Federal Deposit Insurance Corporation (2024). "Fulton
    Bank, N.A. … Assumes Substantially All Deposits of
    Republic First Bank, Philadelphia." Press release,
    26 April 2024. (DIF cost US$ 667m.)
54. Federal Deposit Insurance Corporation, Office of
    Inspector General (2024). *Material Loss Review of
    Republic First Bank.* EVAL-25-01, 12 November 2024.
    (Final DIF loss US$ 667.1m recorded 21 May 2024.)
55. Federal Deposit Insurance Corporation (2024). Press
    release on the closure of The First National Bank of
    Lindsay. 18 October 2024. (Preliminary DIF cost
    ~US$ 43m; alleged fraud.)
56. U.S. Department of the Treasury, Office of Inspector
    General (2025). *Failed Bank Limited Review: The First
    National Bank of Lindsay.* OIG-25-024, March 2025.
    (Loss US$ 42.3m; loan records altered to hide problem
    loans.)
57. Federal Deposit Insurance Corporation, Office of
    Inspector General (2025). *Failed Bank Review: Pulaski
    Savings Bank.* REV-25-02, June 2025. (US$ 20.7m of
    deposits kept off the core system.) Verified this round
    via secondary compilations of the review, not read
    directly.
58. U.S. Department of the Treasury, Office of Inspector
    General (2026). *Failed Bank Limited Review: The Santa
    Anna National Bank.* OIG-26-023, March 2026. (Records
    described troubled loans as healthier than they were.)
    Verified this round via secondary compilations, not
    read directly.
59. Federal Deposit Insurance Corporation (2025). Press
    releases: Pulaski Savings Bank, 17 January 2025
    (initial DIF estimate US$ 28.5m); The Santa Anna
    National Bank, 27 June 2025 (initial DIF estimate
    US$ 23.7m).
60. Federal Deposit Insurance Corporation (2026). Press
    releases: Metropolitan Capital Bank & Trust, 30 January
    2026 (DIF estimate US$ 19.7m); Nano Banc, 25 September
    2026 (DIF estimate ~US$ 114m); United Fidelity Bank,
    fsb, 27 November 2026 (DIF estimate US$ 1.83bn).
61. Finantrix (2026). "US Bank Failures: Every Failure Since
    1934 (2026)." Updated 6 November 2026. Compilation of
    FDIC BankFind data; FDIC estimated losses as of
    31 July 2026. (Used for the small-bank DIF costs:
    Heartland Tri-State ~US$ 43m, Citizens ~US$ 12m,
    Community Bank and Trust – West Georgia ~US$ 97m,
    Kentland ~US$ 1m, Small Business Bank ~US$ 6m,
    Pulaski US$ 31.9m, Santa Anna US$ 9.8m.)
62. U.S. Attorney's Office, District of Kansas, and Federal
    Reserve (2024). Sentencing of Shan Hanes, former CEO of
    Heartland Tri-State Bank, August 2024 (24 years and five
    months); Federal Reserve industry ban, November 2024.
    See also U.S. Department of Justice complaint (June
    2025) tying the scam network to a US$ 225m USDT
    seizure, as reported by CoinDesk, 18 June 2025.
63. Swiss Financial Market Supervisory Authority FINMA
    (2023). *Lessons Learned from the CS Crisis.*
    19 December 2023.
64. Swiss Parliament, Parliamentary Investigation Committee
    (PInC) (2024). *Conduct of federal authorities in the
    context of the Credit Suisse crisis.* Report of
    17 December 2024 (published 20 December 2024); summary.
65. Swiss Federal Administrative Court (2025). Partial
    decision revoking FINMA's decree of 19 March 2023 on
    the write-off of Credit Suisse AT1 instruments.
    1 October 2025. Press release: "Unlawful write-off of
    AT1 capital instruments."
66. Columbia Law School, CLS Blue Sky Blog (2023).
    "Bailout Blues: The Write-Down of the AT1 Bonds in the
    Credit Suisse Bailout." 17 April 2023.
67. Credit Suisse Group (2023). *Annual Report 2022* / Form
    20-F (filed 14 March 2023) — CHF 7.3bn net loss for
    2022, CHF 110.5bn net asset outflows in Q4 2022; and
    *First-quarter 2023 results*, 24 April 2023 — CHF 61.2bn
    net asset outflows in Q1 2023.
68. PGIM Fixed Income (2023). "Insights on UBS Deal to Buy
    Credit Suisse." March 2023. (CHF 3bn all-share merger;
    ~CHF 16bn AT1 write-down; CHF 100bn SNB liquidity;
    CHF 9bn federal loss guarantee.)
