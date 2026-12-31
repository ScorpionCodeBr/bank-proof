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

> **Split note (9 December 2026 — council phase 2, R12; updated 10 December 2026, round 96).** The detailed research-round passes that used to live in this file — §9.5.10–§9.5.39 (proof of reserves) and §9.8.6–§9.8.35 (formal foundations) — now live verbatim in `docs/09-research-log.md`, with their dates, sources and bibliography. Cross-references in this file to those sections (for example in §9.5.9) point there. This file keeps the normative foundations (§9.1–§9.9) and the bibliography entries its own text cites; entries cited only by the round passes moved with them, keeping their original numbers — so the bibliography below has gaps, and the gaps are the log's entries.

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
10. **Anchor the proof to the commitment, not to an address
    list.** In December 2026 Binance moved ~248,600 BTC
    between wallets in a day (a post-quantum precaution; see
    §9.5.10); any monitor reading a static published address
    list saw a ~27% "outflow" that was rotation. A proof
    system that relies on outsiders watching addresses will
    cry wolf on every rotation — and will miss a real drain
    that uses fresh addresses. The Merkle commitment plus ZK
    proof is the anchor; the address list is only a
    convenience.
11. **Disclose reserve quality beside the ratio.** Backpack's
    100.28% with ~36% own token (one reading; §9.5.10) shows
    a ratio can be true and uninformative at once. A proof
    must state, per asset, how much of the reserve is the
    prover's own token or an affiliate's liability — the
    equivalent, for a bank, of stating how much of its
    "assets" are loans to its own group. (Round 25,
    §9.5.11: confirmed on Backpack's own page — BP 31.39%
    of reserves on 8 December 2026.)
12. **Frozen, seized, forfeited and returned are four
    different numbers.** The Binance recovery ledger
    (§9.5.11) reads ~US$ 2.82bn frozen, >US$ 1.1bn
    forfeiture sought, and only ~US$ 32m actually returned.
    A proof system that reports recovery must keep the
    ledger split by legal state; a single "recovered"
    headline conflates a court order with cash in hand.
13. **Regulator-facing is not public.** Brazil's
    Resolução BCB 589 (§9.5.11) mandates proof of reserves
    to the Banco Central from 1 January 2027 — and still
    leaves the public with nothing verifiable, because
    publication to clients is not required. BankProof's
    target is the public proof, not the regulatory filing;
    a regime that satisfies the regulator can still fail
    the depositor.
14. **The denominator is a choice, and the choice is the
    claim.** Mazars' December 2022 Binance report read
    101% against net customer balances and ~97% against
    gross liabilities (§9.5.12): the same wallets, the same
    day, a four-point gap from which liabilities are
    counted. A proof must state, in the proof itself,
    whether the denominator is net or gross, and what was
    netted out — lent coins, margin collateral, affiliate
    balances. A ratio without a stated denominator is not
    a number; it is a headline.
15. **The snapshot date is part of the claim, and the
    address list is checkable by anyone.** A reserve ratio
    with no date cannot be verified (§9.5.12: Binance's
    December snapshot is dated 1 December 2026, published
    7 December). And the address list behind the ratio is
    public data: an independent tracker reading Binance's
    and OKX's published addresses finds 6–18% less BTC
    than the exchanges report — coins on unlisted
    addresses or chains, and snapshots up to a month old.
    The gap is not proof of wrongdoing; it is the
    measurable size of "trust us about the rest". A bank
    proof must therefore publish the full address — or
    account — list behind the ratio, with the snapshot
    timestamp, so the gap is zero by construction.
16. **A key rotation breaks the address-list check
    until the lists are republished.** After Binance's
    quantum migration, an independent node reading
    Binance's published lists saw 44% of the bitcoin
    the exchange states — not because coins vanished,
    but because the new addresses are not in the
    published lists yet (§9.5.13). The Merkle
    commitment survives rotation; the address list
    does not. A bank proof must therefore version its
    address — or account — list with each snapshot and
    republish it atomically with the proof, or the
    third-party check goes blind exactly when the
    custodian moves the most money.
17. **A reporting duty without a frequency is not yet
    a proof cadence.** Resolução BCB 589 makes proof
    of reserves a duty to the regulator from 1 January
    2027 but sets no frequency in the resolution
    itself — the cadence will come in a later
    normative instruction (§9.5.13). A duty that says
    "send" without saying "how often" can be satisfied
    by one filing a year. BankProof's claim is the
    opposite: the cadence is the proof, and it must be
    fixed in the rule — daily, public, and
    hash-chained — not left to a future instruction.
18. **A proof's scope is part of the claim, and
    silent shrinkage is a failure mode.** Bybit's
    1 December 2026 report drops USDe — about 549
    million in customer balances the month before —
    with no explanation, while the token stays
    listed (§9.5.14). A ratio over a smaller scope
    can stay above 100% while the omitted asset is
    unbacked. A bank proof must therefore version
    its asset scope with each snapshot and explain
    any removal in the proof itself: a scope change
    without a stated reason is a red flag, not a
    footnote. The same rule applies to the
    denominator (implication 14) and to the address
    list (implication 16): what the proof covers is
    as much a claim as the number it reports.
19. **A snapshot must bind both sides at the same
    instant — a reserve figure that moves after the
    snapshot is not a snapshot.** On 9 December
    2026 Binance's 1 December page showed the same
    Merkle root and the same liabilities at 02:48
    and at 12:38, but the BTC reserve balance had
    fallen by exactly 300 BTC in between, and the
    ratio had moved 100.15% to 100.11%
    (§9.5.15). Whether the page re-reads live
    wallets or republishes corrected figures is
    unverified — either way, the displayed reserve
    side is not frozen at the snapshot instant. A
    ratio computed from liabilities frozen at T
    and reserves read at T+10h is not a claim
    about T. A bank proof must therefore hash or
    sign the reserve balances together with the
    liability commitment at the same instant, and
    any later correction must be a new versioned
    snapshot, not a silent edit of the old one.
20. **Publish the decomposition, not just the
    total — a proof's figures must reconcile
    across the prover's own publications.** OKX's
    1 November 2026 report looked self-contradictory
    for a month: one OKX figure said 162,592 BTC,
    another said 169,755 (§9.5.15). The live read
    of the detail page resolves it: 169,755 =
    162,592 in exchange wallets + 7,163 in
    third-party custody — the same decomposition
    holds, to the unit, for ETH, USDT and USDC
    (§9.5.16). The lesson is not that OKX was
    wrong; it is that the reconciliation was
    invisible until the page showed the split. A
    proof must therefore publish each total
    together with its components, so that any two
    figures from the same prover can be checked
    against each other without a third party. The
    decomposition also locates the unverifiable
    part precisely: the 7,163 BTC in third-party
    custody is the part no outside node can see,
    and OKX's own disclaimer says to verify it
    with the custodians. A bank proof must do the
    same: state, per asset, what is held directly
    and what is held through a custodian — and name
    the custodian — so that the gap between "what
    the prover states" and "what anyone can check"
    is a number, not a doubt.
21. **A proof must name the address generation it
    covers — a rotation opens a window the
    snapshot cannot close.** Between 4 and 6
    December 2026 Binance moved 340,525.76 BTC to
    eight new SegWit addresses and River moved
    32,231.62 BTC to nine new ones, both to retire
    addresses whose public keys had been exposed
    (§9.5.17). Both promised a refreshed proof
    afterwards; by 10 December the Binance refresh
    had not landed — its page still shows the 1
    December snapshot, computed over the old
    addresses — while River's reserve page was
    updated to the new addresses on 6 December.
    During the gap, the published proof points at
    addresses the prover no longer uses, and the
    new addresses are attested only by the
    prover's announcement, not by the proof. A
    proof object must therefore carry the address
    set it was computed over, with a generation
    identifier, and a rotation must publish the new
    address list chained to the old snapshot's
    Merkle root — so a verifier can tell whether
    coins moved, left, or merely changed hands
    inside the prover. For BankProof, whose proof
    is daily, the window is one day at most; for
    a monthly prover it is up to a month of
    unverifiable addresses.
22. **A proof has two dates — snapshot and
    publication — and one canonical source: the
    prover's own page.** The December 2026 Binance
    snapshot was assessed 1 December at 00:00 UTC
    and published 7 December; four secondary sources
    report its BTC ratio as 100.15% while the page
    itself, read live twice on 10 December, shows
    100.11% with internally consistent balances
    (§9.5.18). Whoever verifies from headlines
    inherits the headline's error. The publication
    lag is itself a staleness window: Binance
    publishes by the 7th for the 1st, Bitget
    announced its November report 24 days after its
    snapshot, and OKX's 49th report is 40 days old
    — none of which is visible in the ratio. A proof
    must therefore publish its publication date as
    visibly as its snapshot date, and a verifier
    must cite the prover's page, with the balances
    that sustain the ratio, not the announcement
    and not the coverage. For BankProof, whose proof
    is daily and public, the lag is one day at most
    and the page is the proof: there is no
    announcement to diverge from.

23. **Persistence is not proof, and a locked page is
    not a public proof.** HTX reached fifty
    consecutive monthly disclosures in December 2026
    while its asset composition — related-party
    wrapped tokens, unnamed third-party custody, an
    unnamed auditor — remained the least verifiable
    in the log (§9.5.19); Bitget's page, empty in
    round 94's crawl, was verified live in round 104
    to show 0% and then redirect to login. A streak
    measures that a prover keeps publishing, not
    that what it publishes can be checked; and a
    proof behind an account wall fails the first
    test of a public proof, that anyone can read it.
    BankProof's proof must therefore be judged on
    verifiability per snapshot — named custody,
    native-asset composition, public readability
    without login — never on the length of the
    series.


24. **Housekeeping and a drain are indistinguishable
    from balances alone — rotation must be announced
    in the proof, not after it.** On 11 December 2026
    about 185,900 BTC — roughly 63% of the bitcoin an
    independent node could see at Binance's published
    addresses that morning — moved in four transfers
    at 11:32 UTC to two new addresses, attributed by
    monitors to the cold-wallet security upgrade,
    while the proof page still showed the 1 December
    snapshot with no migration notice (§9.5.20). Every
    tracker read it as an outflow; nothing in the
    public proof distinguished internal rotation from
    customers leaving. Implication 21 required the
    address generation to be named; this round adds
    the timing: the new list, chained to the old
    snapshot, must be published with or before the
    move, because after the move the prover's silence
    is itself the ambiguity. A daily public proof
    bounds that ambiguity to a day; a monthly proof
    leaves it open for the rest of the month.

25. **Announce in the proof artefact, and attest the
    negative: this address has never spent.** Round
    124 corrects §9.5.20 in one respect and sharpens
    it in another. The two 11 December destination
    addresses were announced before the move — on a
    social post at 04:16 UTC, about seven hours
    ahead — yet the proof page still showed the
    1 December snapshot with no migration notice, and
    independent trackers reading the published lists
    still flagged an "unusual reserve outflow" a day
    later (§9.5.21). Implication 24 required the new
    list before the move; this round adds *where*:
    inside the proof object, chained to the previous
    snapshot, because an announcement a verifier
    cannot reach from the proof does not close the
    ambiguity. The same round shows the opposite
    failure: the larger destination address had spent
    a 0.01 BTC test that morning, publishing the very
    public key the migration exists to keep hidden,
    and then received 105,901.6 BTC. Proving control
    by spending and hiding the key by never spending
    are contradictory defaults; a proof must state,
    per address, which one holds — including the
    negative attestation "never spent", checkable
    on-chain by anyone — or the rotation can silently
    defeat its own purpose while every ratio reads
    unchanged.

26. **A completion claim needs a batch manifest; a
    pronoun is not a set.** On 12 December 2026
    Binance's co-founder declared the current wallet-
    reorganisation round complete: funds dispersed
    through dispatch into the previously disclosed
    cold-storage cluster, "the balances of the relevant
    addresses" zeroed, more batches scheduled
    (§9.5.22). The statement named no amount, no
    address and no date, and secondary reports already
    disagree on which addresses were zeroed. The
    tracker meanwhile saw 21,107 BTC return to the old
    published lists in ten hours — about a ninth of
    the 11 December batch — while the proof lists
    themselves stayed dated 4/7 November. Implication
    25 required announcing inside the proof artefact;
    this round adds the closing half: each batch must
    publish a manifest chained to the previous
    snapshot — source set emptied, destination set
    filled, amounts per address, and the exposed-key
    exceptions carried forward — because "relevant
    addresses, zeroed, publicly verifiable" asks the
    verifier to guess the very set the proof exists to
    name. Coinbase's dated quarter-long schedule the
    same week shows the announcement half done well;
    neither artefact yet does the manifest half.


27. **Third-party block scans are not a manifest, and
    the surplus belongs in coins.** Round 144: an
    independent on-chain check (BSCN, 12 December
    2026) named the zeroed source of the morning
    batch, confirmed the seven receivers had not
    moved, and scanned 4.5 hours of blocks to show
    the next batch had not started (§9.5.23) — the
    manifest work of implication 26, done by a
    reporter because the prover did not publish it.
    A proof regime that depends on whoever scans
    blocks that day has outsourced its completeness
    to the press. The same round's coverage restated
    the 1 December ratio as a surplus of 1,037 BTC
    against a 340,525.76 BTC migration — about 328
    times the surplus. Ratios near 100% hide scale;
    BankProof snapshots should publish the surplus
    in units of the asset (and in currency) beside
    every ratio, so a reader can compare it against
    the largest single movement the proof must
    survive.

28. **"Disclosed group" needs a dated set, and
    secondary sources go stale within a batch.**
    Round 154: a reporter's mempool.space audit
    (OnchainBeat, updated 12 December 2026 22:00 UTC)
    named the destination set of the 105,901.6 BTC
    sweep (§9.5.24) — 85,901.6 BTC to six published
    addresses, but 20,000 BTC (about 19%) to a legacy
    address disclosed in June 2023, on neither
    December list, with its public key already
    on-chain. "Moved in full into the disclosed
    group" was true only under an undated, union-of-
    all-disclosures reading. BankProof manifests
    should therefore carry a versioned, dated address
    set, so "the group" is one enumerable artefact,
    and any off-set landing is mechanically visible.
    The same round found a 13 December secondary
    source stating the coins had not moved through
    13 December, a full batch behind the chain:
    cite the artefact, date "as of" claims to the
    hour, and treat narrative summaries as leads,
    not evidence.


29. **Publish the claims written against the venue,
    not only the spot liabilities.** Round 164: the
    tracker's new open-interest table puts BTC/ETH
    perpetual open interest beside on-chain reserves
    (§9.5.25) — 0.37 at Binance, 0.93 at KuCoin at
    11:00 UTC on 13 December 2026, on stale published
    lists and with margin posted in many coins, so
    the ratio is a lower-bound denominator, not a
    shortfall test. The same morning the 24-hour net
    flow at Binance's published addresses flipped
    sign (+US$ 906.4m at 05:00 UTC to −US$ 142.5m at
    11:00 UTC) while the proof lists stayed dated
    4/7 November. A BankProof snapshot should
    therefore state, beside reserves and customer
    liabilities, the leveraged and contingent claims
    written against the institution at the same
    timestamp — otherwise the proof answers the
    smallest of the questions a run would ask.

30. **In-transit needs both legs; pledged needs a
    line of its own.** Round 174: Hacken's Bybit
    report counted 15 million USDe in transit
    between networks at the cutoff, having verified
    departure and arrival (§9.5.26) — the right
    evidence for coins that are, at the snapshot
    instant, at neither address. The same report as
    described leaves open whether reserve assets
    were pledged or subject to third-party claims,
    and mentions staking without amounts or
    unlocking periods. A BankProof snapshot should
    therefore carry separate lines for in-transit
    (with both-leg evidence), staked/locked (with
    unlock dates) and pledged/encumbered assets,
    rather than folding all three into one reserve
    total: a coin counted is not yet a coin
    available.

31. **Publish the surplus in units, with the list's
    vintage.** Round 184: the reported 1 December
    BTC surplus was about 1,037 BTC on all networks
    (§9.5.27), while five hours of movement at the
    stale published address lists alone was
    −1,400 BTC — different sets at different times,
    incomparable without their coverage and dates.
    A BankProof snapshot should therefore state,
    beside every ratio, the surplus or shortfall in
    units of the asset, the address/account-list
    vintage it was measured against, and what the
    set excludes; a percentage alone invites exactly
    the false comparison the two numbers above
    would otherwise suggest.


32. **A proof must expire, visibly.** Round 194: a
    December 2022 agreed-upon-procedures report —
    no assurance opinion, one entity, liability
    completeness unverified, absolute amounts
    undisclosed, Merkle cohort frozen at that
    month's users, own token excluded — still
    anchors a present-tense "1:1" claim four years
    later, promising inclusion work with a verifier
    that left the market that same month, while the
    claimed user base roughly doubled (§9.5.28). A
    BankProof proof object should therefore carry
    its own expiry and supersession status, the
    verifier's current standing, and the cohort and
    exclusions it covers, so that a stale proof
    reads as stale on its face rather than as a
    slogan: a ratio without an as-of date, a cohort
    and a living verifier is not a proof but an
    advertisement. The same round's collector
    (TRdesk) shows the external half of the remedy:
    preserve superseded versions, mark read
    failures, never silently substitute the last
    good value.


33. **Version the metric, and never let a blank
    replace a number silently.** Round 204: a
    report series alternated what it proved — a
    ratio in the 41st report, then balances only
    in the 42nd and 43rd, so growth could be read
    as coverage carried over (§9.5.29) — while a
    tracker's open-interest column for the same
    venue went from 0.32 to an unexplained dash in
    five hours. A BankProof proof object should
    therefore carry a metric-definition version
    (what is proved, over what scope, by what
    formula) and an explicit state for every field
    it previously published: value, not collected,
    not disclosed, or discontinued, with the date
    of the change. A missing field must read as a
    decision, not as a zero and not as silence.

34. **Name the layer, and keep the field's state
    history.** Round 214: the tracker's Bybit
    open-interest cell, blank at 07:00 UTC, was back
    at its previous 0.32 by 12:00 UTC — not
    discontinued, but with no record of when it
    blanked or why, so a five-minute failure and a
    five-hour outage look identical (§9.5.30). The
    same round's comparison source separates the
    layers a proof can cover — an intermediary's
    own liabilities versus an issuer's backing of
    the assets held there — and shows a passing
    proof at one layer being read as passing at the
    other. A BankProof proof object should therefore
    declare its layer on its face and carry a
    timestamped state history for every field it
    publishes, so gaps have a start, an end and a
    stated cause, and no proof is silently promoted
    to a layer it never proved.

35. **Never average ratios across assets; publish
    the minimum and the amounts.** Round 224: a
    December 2026 proof-of-reserves release
    headlined an "average reserve ratio of
    129.61%" over eight assets (§9.5.31) — exactly
    the unweighted mean of the eight printed
    per-asset ratios, recomputed this round, with
    bitcoin, the binding asset, at 100.52% and no
    reserve or liability amounts anywhere in the
    release. An average of ratios weights the
    smallest book equally with the largest and
    buries the minimum, which is the only ratio a
    run tests first. A BankProof snapshot must
    therefore publish per-asset ratios with their
    amounts (so any aggregate can be recomputed
    value-weighted), state the minimum ratio on
    its face, and never headline an unweighted
    mean: coverage is a vector, not a scalar, and
    its weakest component is the claim.

36. **Version the attribution set; a floor's jump
    is not an inflow.** Round 234: a tracker's
    matched-address floor for one venue rose 245.2%
    in 31 days (15,876 to 73,077 BTC, §9.5.32),
    while its own co-spend tracing held 3 BTC —
    and the page concedes a step up may be an
    address newly recognised, not coins arriving.
    Any BankProof-adjacent series built on
    attributed addresses (or attributed accounts)
    must therefore publish a dated change log of
    the set itself — additions, removals, and the
    balance each carried at entry — and restate or
    break the series at set changes, so recognition
    can never masquerade as a deposit, a reserve
    build, or a run in reverse.

37. **Withhold the ratio when the denominator is
    partial; stale evidence fails closed.** Round
    244: a stablecoin reserve monitor (§9.5.33)
    shows comparable ratios for only 3 of 6
    issuers, refuses to present a partial
    denominator as 100% coverage, and zeroes
    coverage when evidence passes its freshness
    limit instead of carrying the last value
    forward. A BankProof dashboard must do the
    same: a missing or stale input yields an
    explicit "not comparable / withheld" state
    naming the missing piece — never a ratio
    computed over whatever happened to arrive,
    and never yesterday's proof in today's tense.

38. **Ship the exclusion ledger with the denominator.**
    Round 254: a reserve report's circulation figure
    (§9.5.34) is a defined quantity — total supply
    minus allowed-but-not-issued, access-denied and
    pending-burn categories, each with amounts — and
    a comment letter the same week asks regulators
    for proofs measured against customer liabilities
    with limitations on their face. A BankProof
    liabilities total must therefore publish its
    exclusion ledger (`excluded_categories`: amount,
    reason, authority) and its `limitations_summary`
    alongside the root; a denominator without its
    exclusions is not comparable, and a trust page
    that consolidates unlike claims must label each
    claim's evidence type and date separately.


39. **Publish the buffer's sensitivity, not only its
    size.** Round 290: a reported excess-reserve
    buffer (§9.5.35) was estimated to have lost
    roughly three quarters of its value between
    snapshots purely by repricing its volatile
    lines, holdings assumed unchanged — while the
    last attestation still spoke in September's
    prices. A BankProof proof must therefore carry
    `valuation_prices` for every non-cash asset
    class and a `buffer_sensitivity` (buffer change
    per stated price move), plus `snapshot_as_of`
    and `publication_lag` on its face; and it must
    state plainly what it cannot see between
    snapshots, because a supervisor may already
    hold a weekly report — or a shortfall notice —
    that the public monthly artefact does not
    reflect.

40. **Separate the customer ratio from the
    headline ratio, and name the engagement.**
    Round 300: one dated report (§9.5.36) printed a
    per-asset customer ratio of 100.05% beside a
    headline 103.69% whose numerator included the
    firm's own coins priced at its own prices, over
    a scope that had shrunk from 819 to 25 assets;
    the outside firm's engagement was agreed-upon
    procedures expressing no assurance, and no
    wallet addresses were listed, so the coins
    could not be followed across a later on-chain
    move. A BankProof proof must therefore carry
    `customer_assets_ratio` and
    `total_holdings_ratio` separately, with
    `numerator_scope`, `valuation_price_source`,
    `assets_in_scope`, `engagement_type`,
    `assurance_level` (including "none") and a
    committed `address_set_hash` on its face; an
    empty engagement field renders as unknown,
    never upgraded by the label "proof of
    reserves", which is not a professional
    standard at all.

41. **Name the audience; supervisor-daily is not
    public-daily.** Round 310: Resolução BCB
    629/2026 (§9.5.37) requires per-asset,
    quantity-based proof-of-reserves statements
    with wallet addresses and key controllers,
    monthly from January 2027 and daily for every
    covered institution from 1 August 2027 —
    addressed to the BCB, with no duty of public
    disclosure; its denominator includes the
    firm's own treasury position, so own coins
    enlarge what must be shown instead of padding
    the ratio. The same morning a press release
    headlined a 411% BTC ratio with no snapshot
    date, amounts or engagement type. A BankProof
    proof must therefore carry `audience`,
    `supervisor_cadence`, `public_cadence` and
    `denominator_scope` on its face, and render a
    ratio announced without date, amounts and
    engagement as unverifiable-by-construction,
    never ranked against dated, amount-bearing
    proofs.

42. **Name the compulsion; rotation needs a
    manifest.** Round 320: a Brazilian exchange's
    first public proof (§9.5.38) nets credit
    granted to clients out of the denominator,
    counts only observed wallet/custodian assets
    as reserves, labels unobserved assets instead
    of blanking them, and warns on sub-100%
    coverage with the divergence in reais — but
    it was published ten days after a court
    ordered it under a daily fine, compliance
    unconfirmed. The same day, a major exchange
    began moving cold coins to unexposed-key
    addresses, amount and completion undisclosed,
    monthly proofs continuing. A BankProof proof
    must therefore carry `compulsion`,
    `compliance_status`, gross as well as net
    denominator figures, and a signed migration
    manifest (old/new address-set hashes, window)
    whenever addresses rotate — otherwise hygiene
    reads as disappearance, and disappearance can
    plead hygiene.

> **Round passes §9.5.10–§9.5.38 live in `docs/09-research-log.md`.** Second to thirty-first proof-of-reserves passes (research rounds 16, 25, 33, 43, 53, 63, 73, 84, 94, 104, 114, 124, 134, 144, 154, 164, 174, 184, 194, 204, 214, 224, 234, 244, 254, 290, 300, 310, 320, 330; 7–25 December 2026): the month after the October 2026 Binance hack, the own-token question, the December snapshot, the regulator's rule read in the primary text, the refresh that did not come, the snapshot that moved, the figure that reconciled, the migration that outran the snapshot, the custody details and the corrected report number, the daily snapshot that moved while the empty page locked, the coins that moved while the proof page did not, the destinations announced off-proof while one test spend exposed the key the migration exists to hide, the batch declared complete while only part of the coins reappeared in the old lists, and an independent on-chain check filling part of the manifest gap while the tracker drifted down, and a reporter naming the destination set with one fifth landing off-list while a same-day source missed the sweep, the flow sign flipping in six hours while open interest joined the reserve table, in-transit coins counted with both legs verified while pledged coins stayed unanswered, a reported surplus smaller than five hours of drift at the old lists, and a four-year-old proof still speaking in the present tense while a collector keeps corrections, balances without ratios while a column went blank, the blank column returning at the same value while the proof's layer had to be named, an unweighted average of ratios hiding the thinnest asset while a monthly proof stood one day from a collector's freshness threshold, an attribution floor jumping 245% while a mixed-vintage comparison table named each column's age, and a 21-exchange census in which only 4 of 15 publishers name an auditor while a monitor withholds ratios over a partial denominator, and a comment letter asking for the denominator while supply turns out to be a definition with an exclusion ledger, and a buffer repricing between snapshots while a 51-exchange census finds only 6 published ratios and the supervisor's weekly clock outruns the public monthly one, and two ratios in one report — the customer ratio thin, the headline padded with the firm's own coins at its own prices — under agreed procedures expressing no assurance and listing no addresses, and a supervisor who will receive daily per-asset proofs while the public has no right to any, beside a 411% headline ratio announced with no date, amounts or engagement type, and a court-ordered first proof netting granted credit out of its denominator while cold coins move to unexposed keys between monthly snapshots, and a 50th monthly report splitting its numerator by custody while a second exchange's ratio changes with the perimeter a reader chooses and the oldest publisher's verifier is reported to check wallet ownership no longer.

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

BankProof's formal treatment (`docs/02-formal-model.md`)
does not start from zero. Three lineages meet here: the algebra of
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

The nearest prior art to BankProof's formal layer, and the
standard it must meet:

- **ledger-semantics (Ledger project).** A machine-checked
  formalisation of the mathematical semantics of double-entry plain-text
  accounting, proved against the proof assistant's standard
  library, with an executable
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
  authority, with 39 numbered laws, each with the
  machine-checked theorems that prove it (`Bookspec.law_*` in
  `Bookspec/Laws.lean`), plus a checker and a runner that
  drive engines (including GnuCash) through hand-worked
  examples. bookspec is the model for how BankProof should
  treat its own rules: each invariant sourced, stated as a
  machine-checked theorem, and checked by an independent runner — not
  by the code that produces the numbers. Since v0.1.2 of its
  consuming engine (wanderbooks), the Lean model lives only here,
  in bookspec (`bookspec/lean/`, namespace `Bookspec`, decision
  D-69); consumers require it at a pinned revision and hold no
  copy — one canonical home per invariant (§9.8.35 in
  `docs/09-research-log.md`).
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

No prior work found in this round formalises, in any proof
assistant, the three things together that make a bank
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

That conjunction is BankProof's contribution. From 6 to
10 December 2026 it was pursued as a Lean 4 formalisation
(`formal/BankProof.lean`, `formal/BankProofChallenge.lean`),
and on 10 December 2026 Lean was removed from the project.
The honest state of that attempt, at removal:

- `formal/BankProof.lean` *stated* Invariants 1, 2, 5, 6, 7
  as Lean definitions over `Rat` and `isValidProof` as their
  conjunction. These were definitions, not proved theorems —
  the file was a sketch, and said so.
- `formal/BankProofChallenge.lean` stated 7 Merkle sum-tree
  theorems (inclusion soundness and completeness, root sum =
  leaf sum, no double counting, no omission, root binding)
  plus 2 helper lemmas, all still with `sorry`, and one
  proved result: decidability of the snapshot ratio checks
  (`snapshot_decidable`). In total the challenge file had
  9 `sorry` placeholders across 7 theorems — it proved
  nothing of substance. A council estimate for closing
  them was 1–6 person-weeks.
- Worse, the attempt could not certify what mattered: Lean
  core has no SHA-256, so the Lean file could never
  recompute the same Merkle root as the Python
  implementation, and no prover can prove a bank's reported
  inputs honest — which is the central risk. Hash
  assumptions were explicit hypotheses
  (`HashAssumptions`), taken as arguments by the theorems
  that need them — collision resistance is a hypothesis,
  never silently assumed. This is the same discipline as
  Lochbihler & Marić's symbolic model and Gregersen et al.'s
  "or a hash collision occurred" formulation, and it is
  deliberate: a proof object must say what it assumes.

Verification is now the hardened Python verifier
(`src/bankproof/verify.py`, with `ratios.py` for exact
Decimal arithmetic, `merkle.py` and `transparency.py`),
checked against golden regression vectors and the pytest
suite. The three-point gap above stands as the project's
open work; the vehicle for closing it is the verifier, not
a proof assistant.

Design consequences drawn from the prior work above, adopted
as project policy:

1. **State each invariant as a definition with a named
   check** (ledger-semantics, bookspec): the verifier is an
   independent check, not the code that produced the
   numbers, and an independent runner must be able to verify
   a snapshot without trusting the code that produced it.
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
BankProof's rule records; and whether a machine-checked formalisation of
Merkle *sum* trees already exists anywhere — none was found
in this round, and if one exists it would shorten the
challenge considerably.

> **Round passes §9.8.6–§9.8.35 live in `docs/09-research-log.md`.** Second to twenty-second formal-foundations passes (research rounds 19, 28, 36, 46, 56, 66, 76, 86, 96, 106, 116, 126, 136, 146, 156, 166, 176, 186, 196, 206, 216; 7–14 December 2026): new neighbours and the challenge's first day, the toolchain check, the vacuity re-read, the satisfiability witness, the Horvath paper, Geiger's audit of Alpöge's files, Prizmic building on Alpöge's statements, Palomar's first 10-December entries with the Lean files gone, and the tenth pass: five more 10-December Palomar entries, the explicit abc corrected by a direct read of the archive, and Turchet's conditional-consequences catalogue.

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
| Metropolitan Capital Bank & Trust, Chicago IL | 30 Jan 2026 | US$ 261m | US$ 212m | First Independence | ~US$ 18.6m‡ |
| Community Bank and Trust – West Georgia, LaGrange GA | 1 May 2026 | US$ 306m | US$ 296m | Anchor | ~US$ 97m‡ |
| Kentland Federal S&L, Kentland IN | 10 Jul 2026 | US$ 4m | US$ 4m | Kentland Bank | ~US$ 1.2m‡ |
| Small Business Bank, Lenexa KS | 17 Jul 2026 | US$ 73m | US$ 69m | Farmers State Bank of Oakley | ~US$ 6m‡ |
| Tioga-Franklin Savings Bank, Philadelphia PA | 21 Aug 2026 | US$ 68m** | US$ 67m** | Second Federal S&L of Philadelphia | US$ 5.4m** |
| Nano Banc, Irvine CA | 25 Sep 2026 | US$ 736m | US$ 686m | Sunwest | US$ 114.1m‡ (30 Sep 2026) |
| United Fidelity Bank, fsb, Evansville IN | 27 Nov 2026 | US$ 5.9bn | US$ 5.4bn | First–Citizens | US$ 1.83bn |

\* Revised FDIC estimate; the initial estimates were US$ 20bn
(SVB) and US$ 2.5bn (Signature). † First Republic's assets
were US$ 229.1bn at 31 December 2022; US$ 212.6bn is the
at-closing figure. Its deposits were US$ 176.4bn at
31 December 2022 and US$ 104.5bn by 13 April 2023. ‡ FDIC
estimate as of 31 July 2026 (compilation of FDIC BankFind
data). The six costed 2026 failures were re-verified
directly from the FDIC failures dataset (full-column CSV
fetch, index built 7 December 2026) in rounds 48, 58, 68,
78, 88 and 98: US$ 18.6m, US$ 97.3m, US$ 1.2m, US$ 5.7m, US$ 5.4m and
US$ 114.1m, all as of 30 September 2026 — the sixth
byte-identical fetch, the dataset index
(`failures_1796671769087`, built 7 December 2026,
19:29:29 UTC) not rebuilt since 7 December; United Fidelity
still carries no cost in the dataset thirteen days after
the closure. Method note, round 78: the old BankFind
endpoint (`banks.data.fdic.gov/api/failures`) now
301-redirects to `api.fdic.gov/banks/failures`; future
rounds should fetch the new endpoint directly. § FDIC preliminary estimate at closure; the Treasury
Inspector General's review puts the loss at US$ 42.3m. ¶
Santa Anna's assets had already fallen to US$ 63.8m and
deposits to US$ 53.8m by 18 June 2025, nine days before
closure; the FDIC's initial cost estimate was US$ 23.7m,
US$ 23.5m at 30 September 2025 (Treasury OIG OIG-26-023),
revised to US$ 9.8m by 31 July 2026 after recoveries.
** Tioga-Franklin: assets US$ 68m and deposits US$ 67m at
30 June 2026 (FDIC press release, 21 August 2026); the FDIC
OIG failed bank review REV-27-01 (29 October 2026) puts
total assets at US$ 66,849,160 and the estimated DIF loss at
US$ 5,445,000, about 8% of assets.

By year: 2023 — 5 failures, about US$ 532bn in assets
(at-closing figures); 2024 — 2 failures, about US$ 6.0bn;
2025 — 2 failures, about US$ 126m; 2026 — 7 failures, about
US$ 7.35bn in assets and about US$ 2.07bn in DIF costs.
There were no FDIC-insured failures at all in 2018, 2021 or
2022. The FDIC Failed Bank List was fetched directly again
for round 68 (evening of 9 December 2026): its latest entry
is still United Fidelity, 27 November 2026, fund 10556,
with Nano Banc fund 10555. No further failure was reported
in December 2026 as of the evening of 9 December 2026; no
closure was reported on Friday 4 December, the first
December closing date, and the next Friday closing date,
11 December, had not yet been reached; the 2026 count
stands at seven. The FDIC's failed-bank dataset itself is
unchanged since round 48: its index is still
`failures_1796671769087`, built 7 December 2026, 19:29 UTC
(re-confirmed by the JSON meta in round 68, create
timestamp 2026-12-07T19:29:29Z), and a full-column CSV fetch
in round 68 returns the identical figures — the six costed
2026 failures as US$ 18.6m, US$ 97.3m, US$ 1.2m, US$ 5.7m,
US$ 5.4m and US$ 114.1m (all as of 30 September 2026),
totalling US$ 242.3m; United Fidelity still carries no cost
in the dataset — twelve days after the closure, the
US$ 1.83bn remains a press-release estimate only. Quarter-
before-failure assets total US$ 7,363.7m and deposits
US$ 6,703.1m, confirming the ~US$ 7.35bn figure below.
The system around the failures, for contrast, was calm:
the FDIC's problem-bank list fell to 39 in the third
quarter of 2026, the fewest since 2022, and the industry
earned US$ 84.8bn in the quarter (FDIC Quarterly Banking
Profile, Q3 2026, via Travis Valuation — secondary).
Re-fetched again on the evening of 10 December 2026
(round 98): the dataset is byte-identical for the sixth
time (rounds 48, 58, 68, 78, 88, 98), the index still not
rebuilt since 7 December, United Fidelity still carries
no cost in the dataset thirteen days after the closure,
and the 2026 count still stands at seven — no closure has
been reported since 27 November, and the next Friday
closing date, 11 December, has not yet been reached.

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
CHF 16.5bn of Additional Tier 1 (AT1) bonds — while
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

**The AT1 litigation after the annulment (update, round 21,
7 December 2026).** The annulment did not end the dispute;
it moved it to Lausanne, and the bonds are still worth
nothing while it lasts. FINMA announced on 15 October 2025
that it would appeal the partial decision to the Federal
Supreme Court within the 30-day period, and UBS announced
on 29 October 2025, with its third-quarter results, that it
would appeal as well. The appeals were filed on 13 November
2025 — FINMA's as case 2C_661/2025, UBS's as 2C_662/2025.
On 22 October 2025 the Federal Administrative Court had
already suspended the other roughly 360 AT1 proceedings,
with about 3,000 complainants, until the lead decision is
final; in December 2025 the Federal Supreme Court gave the
appeals suspensive effect, so the annulment does not take
effect for the time being and the write-down stands until
the court rules on the merits. (Secondary sources differ on
the day in December; the month is confirmed.) UBS said in
October 2025 that it expected no liability from the
litigation and had made no provision for it.

The 2026 procedural record is thin but real. A published
Federal Supreme Court decision of 5 March 2026
(2C_565/2025) records the appeal steps and dismisses a
separate appeal over access to the case documents as
inadmissible. In March 2026 the court declined to invite
the Federal Department of Finance to take part in the
proceedings. A decision on the merits had been expected in
summer 2026; as of 7 December 2026 none had been published
— checked this round against the court record as reported
on 18–28 November 2026 and against news to 4 December
2026. UBS's October 2025 guidance was that the appeal
process generally takes around a year, with any subsequent
proceedings taking several years.

What the Federal Supreme Court has to decide, on the lower
court's reasoning, is four questions: whether bondholders
may challenge an order addressed to the bank (standing);
whether the contractual Viability Event occurred — the
lower court read the public-support limb as requiring
support that improves capital adequacy, gave weight to
Credit Suisse's own letter to FINMA hours before the order
("the measures concerned liquidity and not capital", and
the write-down would be "a gift of ca CHF 16bn to the
shareholders of the acquiring party"), and noted that a
Tier 2 instrument was left untouched and FINMA gave no
notice; two professors at the University of Bern argue the
other way, that the public-support limb does not require a
breach of capital requirements, and that liquidity and
capital cannot be separated in a bank run; whether FINMA's
powers over a bank in danger of insolvency (Banking Act
Article 26 protective measures, Financial Market
Supervision Act Article 31) extend to an order of this
kind — the lower court held they do not, because
protective measures are provisional and may affect
creditors only indirectly; and whether the Federal Council
could use emergency law where the too-big-to-fail regime
already applied, and leave the decision to FINMA — the
lower court held Article 5a of the emergency ordinance
unconstitutional, finding it set no conditions, gave no
guidance, and delegated what amounts to expropriation
without the safeguards the Constitution requires. The
court classified the write-down as a formal expropriation,
for which the Constitution requires full compensation, and
named the Confederation as the expropriating party — but
it expressly did not decide the remedy. The holders in the
lead case asked both for annulment and for the write-down
to be reversed; only the first half was granted.

Three outcomes are possible, and only the first leads to a
decision on who pays. If the appeals are dismissed, the
annulment becomes final, the suspended cases resume, and
the Federal Administrative Court decides the remedy —
reinstatement of the notes or compensation by the state —
and either result can be appealed again. If the appeals are
upheld, FINMA's order stands and the Swiss challenge ends
(the treaty arbitrations would continue on their own legal
basis, with less support from the Swiss courts). If the
case is sent back, the lower court takes further findings;
it decided without a further exchange of submissions, and
UBS has said it appealed so that its view of the facts is
taken into account. On any outcome, a final answer on who
pays, and how much, is years away.

Two parallel tracks run outside Switzerland. At ICSID, a
group of 184 Japanese investors filed the first treaty
claim against Switzerland on 4 December 2025
(*Hiroshi Osumi v Swiss Confederation*, ARB/26/1, under
the Japan–Switzerland Free Trade and Economic Partnership
Agreement), alleging unfair and arbitrary treatment,
denial of due process and effective expropriation; a second
Japanese claim followed on 12 December 2025 and a third
was registered by April 2026, with further notices of
dispute outstanding. Procedural Order No. 2, dated
10 July 2026 and published 27 August 2026, sets a
confidentiality regime under which hearings, evidence and
most filings stay behind closed doors, with a redacted
award to be published eventually; Switzerland has also
asked the tribunal to require security for its potential
legal costs. No ruling on jurisdiction or liability had
been reported as of this round. In New York, the U.S.
Court of Appeals for the Second Circuit affirmed on
16 July 2026 (*Creditincome Ltd. v Swiss Confederation*,
No. 25-2733) the dismissal of a US$ 372m bondholder suit
against Switzerland: orchestrating the rescue was an
exercise of sovereign authority, not commercial activity
under the Foreign Sovereign Immunities Act, so the
commercial-activity exception did not apply and Switzerland
kept its immunity. Immunity decided the forum, not the
merits — and the plaintiffs had also missed the thirty-day
Swiss deadline to challenge the order. Whether a petition
for certiorari was filed before the mid-October 2026
window closed was not verified this round.

Two 2026 Federal Supreme Court rulings in neighbouring
Credit Suisse litigation give only a limited signal. On
16 September 2026 the court upheld the cancellation of
Credit Suisse bonuses, reversing the Federal Administrative
Court, on the ground that Banking Act Article 10a
expressly allowed cancelling variable pay at a bank that
had received state aid — an express statutory power, where
the AT1 case turns on a contractual trigger and an
emergency ordinance. And in a state-liability suit by a
shareholder (decision 2E_5/2024, judgment 7 October 2025,
published 2 September 2026) the court dismissed the claim
in full, holding that in the acute crisis giving greater
weight to the interests of the nation as a whole over
shareholders' participation rights was neither a breach of
fiduciary duty nor arbitrary, and that the emergency
measures were within constitutional authority.

The rules have also moved since the write-down, which is
part of why the case matters beyond its own outcome. A
new Article 27a of the Capital Adequacy Ordinance has
applied since 1 January 2025: when the trigger occurs,
FINMA orders the write-down or conversion and fixes its
timing and amount — the Federal Administrative Court noted
the revised rule is worded more precisely. In 2025 the
Federal Council proposed strengthening AT1's
going-concern loss-absorption role, and examined abolishing
the instrument; on 22 April 2026 it shelved the proposed
changes for the time being, because the international
discussion on AT1 is still open. The Banking Act bill
("Lex UBS", bill 26.027) would require systemically
important banks to back their foreign subsidiaries with
Common Equity Tier 1 capital; the Federal Council proposed
100%, the Council of States voted on 23 September 2026 for
90%, and the National Council debate first set for
16 December 2026 was postponed on 11 December 2026 to the
spring session, 1–19 March 2027 (see below). UBS puts the
additional CET1 requirement under the 90% rule at about
US$ 16bn, on top of nearly US$ 15bn already required
following the Credit Suisse acquisition and about US$ 2bn
from other regulatory changes — a total incremental CET1
requirement of about US$ 33bn since the takeover, at an
estimated annual cost of about US$ 2.5bn (UBS estimate,
reported by Zacks, 25 September 2026, and Swiss Financial
Time via SRF, November 2026; GeneveInfos/Keystone-SDA,
11 December 2026, gives the same ~US$ 33bn total; round
138). The federal government, via Bloomberg, estimates
an effective shortfall of about US$ 5bn after mitigating
steps — a different quantity from UBS's US$ 16bn gross
figure, not a competing estimate of the same number. Internationally, the pattern is the same argument
in different forums: Australia's APRA is removing AT1 from
its capital framework; the European Central Bank set out
two options in December 2025 (strengthen AT1 or remove it
from going-concern capital) and the European Banking
Authority assessed the removal option in June 2026,
finding it would leave 56 institutions short of CET1 and
not recommending it; the European Commission's plan of
17 July 2026 does not propose changing AT1. And on
15 October 2026 India's Supreme Court dismissed appeals
by Yes Bank, the central bank and the government,
upholding the Bombay High Court's January 2023 decision to
set aside that bank's AT1 write-down — a court in a second
jurisdiction holding that the administrator lacked the
power to order it.

*Correction recorded this round:* earlier rounds of this
log (and the original §9.9.2 text) gave the write-down as
"about CHF 16bn". The Federal Administrative Court's
press release states the nominal value as CHF 16.5bn
(US$ 17.8bn at March 2023 rates; the Second Circuit
speaks of US$ 17.3bn in AT1 liabilities). CHF 16.5bn is
the figure used from this round on.

The Credit Suisse thread did not end with the rescue: in
December 2026 the chartering of its acquirer came under
review. UBS received a US national bank charter in March
2026. Senate Judiciary Committee Chairman Chuck Grassley
— whose committee has studied Credit Suisse's dealings
with Nazis and looted Jewish assets for three years, after
the Simon Wiesenthal Center shared new leads on thousands
of accounts with potential Nazi ties — wrote in November
2026 to Treasury Secretary Scott Bessent (20 November),
to Deputy Inspector General Loren Sciurba, and to UBS
General Counsel Barbara Levi (23 November), alleging that
UBS had been unresponsive to the committee's questions,
had given conflicting testimony, and had withheld records
from the independent ombudsman appointed to examine the
Nazi-linked accounts (attorney Neil Barofsky, appointed
by UBS as independent investigator into Credit Suisse's
wartime dealings; his final report is due in 2027). Grassley
asked the Treasury OIG to investigate the OCC's process
for granting national charters and to use UBS Bank USA
as "Exhibit A", and asked what Treasury would do about
the alleged obstruction and about the bank's historical
record, arguing that a charter that lets the bank do
business with American depositors carries a heightened
responsibility. He also cited the bank's other legal
problems: in August 2026 FinCEN assessed a US$ 125m
civil money penalty — the largest in its history —
against UBS Financial Services Inc. for recidivist,
willful violations of the Bank Secrecy Act, and FINRA
imposed a US$ 20m penalty for anti-money-laundering
lapses. On 1 December 2026 the Treasury OIG confirmed,
in a letter from Assistant Inspector General for Audit
Pauletta Battle to Grassley, that it was "initiating a
review of the Office of the Comptroller of the
Currency's (OCC) National Bank Chartering Process",
covering the process for granting national bank charters
— including conversions to national banks — and the
continuing oversight of chartered institutions during
calendar years 2025 and 2026; an OIG memorandum quoted
on 2 December says the objective is to assess whether
the OCC's process is consistent with applicable laws,
regulations, policies and procedures, and that a report
is planned for September 2027. The review was announced
publicly on 2 December 2026 (Senate Judiciary press
release; New York Post; Wall Street Journal). UBS
rejects the claims: a spokesperson told PYMNTS on
2 December that its witnesses testified voluntarily under
oath at the February 2026 hearing and that the bank has
provided extensive responses to hundreds of questions
for the record. No charter has been revoked and no
finding has been made; what is new is that the
chartering process itself — the prior attestation a
bank's existence rests on — is now the subject of an
inspector-general review, by the same office that must
conduct the material loss review of the United Fidelity
failure. On the Swiss track, no decision on the merits
of the AT1 appeals had been published as of 20 November
2026 (re-checked rounds 78 and 118, 10–11 December
2026), and the legislative track slipped: on 11 December
2026 the Swiss Parliamentary Services confirmed to
Reuters and Keystone-SDA that the National Council had
removed the "Lex UBS" bill from its programme — the
debate set for 16 December 2026 moves to the spring
session, 1–19 March 2027, because the 2027 federal
budget and the EU treaty package overran and more than
a dozen items were cut (round 128). Lawmakers told
Reuters the lower house had been expected to follow the
Council of States' 90% CET1 backing for foreign
subsidiaries (from ~45% today), which would have closed
the legislative process; the postponement is scheduling,
not a change of direction, but it leaves the final
capital requirement — UBS's estimate ~US$ 16bn of
additional CET1 under the 90% version, ~US$ 33bn in total
incremental CET1 since the Credit Suisse takeover (round
138; corrected attribution — Bloomberg's ~US$ 5bn is the
government's effective-shortfall estimate after mitigating
steps) — unsettled when
UBS presents its strategy update with full-year results
on 3 February 2027, and it squeezes the Federal
Council's planned phase-in from early 2028. For
BankProof the lesson is the calendar risk of
going-concern capital reform: three years after Credit
Suisse, the rule that would stop double leverage at the
parent is still one crowded parliamentary week away from
another quarter's delay — a proof regime that publishes
the parent's ex-subsidiary position daily does not need
the vote to make the exposure visible.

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
indicted by a federal grand jury on 3 December 2025
(announced 4 December 2025; case 5:25-cr-00489-JD, U.S.
District Court for the Western District of Oklahoma) on 18
counts — conspiracy and bank fraud, ten counts of making
false entries, obstruction of an examination, and failure to
maintain an anti-money-laundering programme — for issuing
loans to friends and neighbours that were never repaid or
never recorded, posting fake loans, and altering maturity
dates, due dates and past-due status in the core system to
hide problem loans. He pleaded guilty to one count of bank
fraud on 6 May 2026 — the date is settled in round 48: an
IRS release of 25 September 2026 states it directly, and
the DOJ and IRS releases of 7 May 2026 both say he
"pleaded guilty yesterday"; the OCC consent order
(AA-ENF-2026-27) dates the plea 4 May 2026 and is now the
minority reading — admitting a scheme running from
March 2020 to September 2024, and was prohibited from
banking by OCC consent order on 11 May 2026; no sentencing
date had been set at last check (re-checked in rounds 58
and 68 — evening of 9 December 2026; the latest reporting,
November 2026, still says "a sentencing date has not yet
been set", and the IRS release of 7 May 2026 says the
same). A borrower, Shaun U.
Christian, was indicted on 7 April 2026 and pleaded guilty
on 24 September 2026 to conspiracy to commit bank fraud and
money laundering, admitting he had submitted false
information with Seibel on multiple loans in 2021. The
Treasury OIG's FY 2027 annual plan lists in-depth reviews
of both Lindsay and Santa Anna as in progress. As of
9 December 2026 neither in-depth review had been published
(oversight.gov lists only the two limited reviews,
OIG-25-024 and OIG-26-023, re-checked in rounds 58 and 68
— evening of 9 December 2026); the Lindsay limited review
itself anticipated the in-depth review's completion no
later than December 2025, a date now about a year past,
and secondary coverage puts the Santa Anna in-depth review
due by December 2026. Secondary coverage of 26 November
2026 confirms both in-depth reviews are still open.

Pulaski Savings Bank (Chicago, US$ 49.5m) failed on
17 January 2025 with US$ 20.7m of deposits kept off the core
system entirely, according to the FDIC Inspector General's
failed bank review (REV-25-02, 2 June 2025) and its
in-depth review, completed in the October 2025–March 2026
period. The OIG found the failure stemmed primarily from
the unrecorded deposit liabilities: a contractor hired by
the bank discovered certificates of deposit never posted to
the core system; a December 2024 examination confirmed
major discrepancies in suspense accounts and a widespread
lack of internal documentation; the FDIC deemed the bank
critically undercapitalized on 27 December 2024 and closed
it three weeks later. The OIG put the DIF loss at about
US$ 28.4m — 62% of the bank's US$ 45.9m in assets — the most
expensive failure since at least 2019 as a share of assets
(other vintages: US$ 28.5m initial estimate; US$ 31.9m at
31 July 2026, about 64% of the US$ 49.5m in reported
assets — the two percentages, 62% and ~64%, reflect
different asset bases: US$ 45.9m in the OIG review,
US$ 49.5m in the press release). The FDIC's press release cited suspected
fraud. The Santa Anna National Bank (Texas) was closed on
27 June 2025 after the OCC found its assets "substantially
dissipated through unsafe or unsound practices", with the
FDIC citing suspected fraud; the Treasury Inspector
General's limited review (OIG-26-023, 11 March 2026), read
directly this round, found the primary cause was a critical
breakdown in internal controls that allowed fraudulent
activity affecting a substantial portion of the credit
portfolio, with board oversight and internal-control
deficiencies masking weaknesses in the loan book. The OIG
put the DIF loss at US$ 23.5m at 30 September 2025.
Citizens Bank (Sac City, Iowa, US$ 60m, November 2023) is
the one small 2023 failure without a fraud finding in the
sources checked this round.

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
loans went to two borrowers — Pedcor Homes (the parent
group's own subsidiary) and the Indianapolis developer
Birge & Held. The bank had been under enforcement for
years: enforcement actions from 2023, and a Federal
Reserve cease-and-desist order against its parent over
management concerns in June 2024. On 30 June 2026 it
looked well capitalised — a 10.16% leverage ratio and
15.08% total risk-based capital, both above its
consent-order minimums. One quarter later the book had
turned inside out: noncurrent loans jumped from
US$ 16.7m to US$ 2.16bn (70.6% of the loan book), and
almost all of it was multifamily — nonaccrual multifamily
loans alone went from US$ 121,000 to US$ 2.14bn. Round
37 verified the cliff directly against the FDIC BankFind
API (financials endpoint, certificate 29566; index build
19 November 2026): total assets US$ 6,493,323k →
US$ 5,915,451k; deposits US$ 5,622,418k → US$ 5,369,687k;
equity US$ 652,530k → US$ 389,667k; noncurrent loans
US$ 16,691k → US$ 2,160,796k; net charge-offs
year-to-date US$ 362,593k at 30 September (against US$ 139k
at 30 June — the charge-off cliff was entirely a
third-quarter event, BankFind financials CSV, round 48); net income
−US$ 249,641k year-to-date at 30 September, against
−US$ 2,790k at 30 June. The third quarter alone lost
US$ 246.9m (The Daily BS, 7 December 2026, from the call
report — consistent with the BankFind-verified year-to-date
figures just given). (An earlier draft of this section
said noncurrent loans were US$ 16.2m in June; the filed
figure is US$ 16.7m, corrected here — round 37.) The
allowance figures (US$ 81.7m → US$ 6.3m) remain
secondary-sourced: the BankFind financials view used in
round 37 exposed no allowance field, and a full-column
fetch of the dataset in round 48 confirms it has no
allowance column at all (no ALLL/ACL/PROV field) — the
allowance can only be closed from the FFIEC call-report
schedules. Cobalt Intelligence notes the fall is larger than the year's provision less
charge-offs would imply, with no explanation in the
filings — an unexplained gap in the record. The
loan-loss allowance collapsed the other way, from
US$ 81.7m to US$ 6.3m — about 29 cents of reserve for
every dollar of noncurrent loans, against US$ 4.89 per
dollar three months earlier. Equity fell from US$ 652.5m
to US$ 389.7m; the common equity tier 1 ratio was 4.74%
at 30 September, against the 8% its consent order set.
The tier 1 leverage ratio fell from 10.16% to 5.82% over
the same quarter, and brokered deposits fell from
US$ 1,153.5m to US$ 1,006.5m (Cobalt Intelligence, from
the filed data). One figure in the cliff needs a
qualification that the call-report compilations do not
carry: the US$ 2.14bn of multifamily loans moved to
nonaccrual were put on a nonaccrual cash-basis accounting
method, so interest income could still be recognised when
cash payments were received — the loans had been current
before their reclassification, and nonaccrual status
should not be confused with US$ 2.14bn of borrowers
suddenly ceasing to make payments. The public reporting
does not, however, establish why the loans were
reclassified, and their nonaccrual status should not be
dismissed as a mere accounting adjustment (Kingsley,
American Action Forum, 4 December 2026). The same
analysis records the corporate chain behind the
concentration — Pedcor Financial, LLC owned Pedcor
Financial Bancorp, which owned Fidelity Federal Bancorp,
which in turn owned United Fidelity Bank — and Gould's
description of the emergency financing that kept the bank
operating until its closure as a form of discount-window,
lender-of-last-resort financing from the Federal Home Loan
Bank of St. Louis and the Federal Reserve Bank of
St. Louis.

The supervisory paper trail runs three years back. The
bank entered into a consent order with the OCC on
31 October 2023 over unsafe or unsound practices in board
and management oversight, capital planning, credit review
and concentration risk management; the order set higher
capital minimums — an 8% common equity tier 1 ratio and a
9% leverage ratio — and required a concentration-risk
programme covering commercial real estate lending
including multifamily affordable housing (OCC First
Amended PCA Directive AA-ENF-2026-42A, recital; Warren
letter to the OCC, 2 December 2026, fn 7; Cranes
Financial News, November 2026). The OCC issued a prompt
corrective action directive on 17 September 2026 and a
first amended directive on 29 September 2026 classifying
the bank "critically undercapitalized" under 12 U.S.C.
§ 1831o and 12 C.F.R. Part 6, requiring a capital
restoration plan and a sale-of-shares plan by 4 October
2026, capping total deposits at the 17 September level and
declaring the bank in "troubled condition" (OCC, First
Amended PCA Directive AA-ENF-2026-42A, September 2026).
The classification came from the examination, not the
call report — the September call report's headline ratios
still did not show the bank as critically undercapitalized,
which is the point of reading 7 below. About US$ 2.72bn
of the US$ 3.06bn loan book — 89% — was multifamily
residential at 30 September 2026 (call-report
compilations, BankRegData via MPA Magazine, 30 November
2026); the loan-book total is corroborated directly by
the BankFind financials data (loans net US$ 3,053,067k at
30 September, round 48).
Year-to-date charge-offs reached US$ 362.6m, and the OCC
closed the bank on 27 November 2026, 59 days after an
amended directive of 29 September in which it had
declared the bank critically undercapitalized. About 80%
of its domestic deposits were insured. The failure was
not a sector event so much as a single-bank event at
sector scale: one analysis of the call reports (the
Morrow Report, via HousingWire) found United Fidelity
accounted for 90% of the rise in troubled apartment
loans at US banks, while holding just 0.4% of such loans.
The FDIC's US$ 1.83bn estimated cost is about 31% of
assets — about four times SVB's revised loss rate
(~8%) — and the largest DIF cost since Republic First
in April 2024 (US$ 667m). (An earlier draft of this
section said "the costliest failure for the fund since
2023" and "roughly three times SVB's loss rate"; both
were wrong against the table's own figures and are
corrected here — round 29.) First Citizens assumed about
US$ 4.5bn of the US$ 5.4bn in deposits and US$ 3.1bn in
loans, with a US$ 2.6bn asset discount — about 44% of
the assets taken over — and no deposit premium (First
Citizens release, via secondary coverage). The bank was itself a buyer of
failed banks: it had acquired First City Bank of Florida
out of FDIC receivership in October 2020. The House Financial Services
Committee examined the failure four days later, at its
1 December 2026 "Oversight of Prudential Regulators"
hearing. Comptroller Jonathan Gould told the committee the
bank's September call report had not shown it to be
critically undercapitalized; what forced the closure was
its inability to meet its daily obligations — it "could not
meet its obligations on a daily basis" — and the OCC worked
with the Federal Home Loan Bank of St. Louis and the
Federal Reserve Bank of St. Louis to provide emergency
financing until the closure. FDIC Chairman Travis Hill
said the DIF loss would be significant because "asset
quality was very poor, heavily tied to related interests of
the parent company." First Citizens assumed about
US$ 4.5bn of the US$ 5.4bn in deposits and US$ 3.1bn in
loans, with a US$ 2.6bn asset discount. The regulators'
written statements for the hearing did not mention the
failure at all; it reached the hearing only because members
raised it. Chairman French Hill asked how supervisors had
missed the problems after the SVB failure and its
concentration-risk lessons; Gould did not answer directly.
Representative Bill Foster used the exchange to
argue for giving supervisors standardized, real-time data
on capital, liquidity and pledgeable assets. Representative
Frank Lucas asked what more could be done to encourage
bank formation in rural communities; Gould answered on how
the OCC handles applications — \"following statutory
factors, acting in a timely fashion, and working closely
with the FDIC on deposit insurance applications\" — and
Bowman said new banks have not been opening to replace
institutions lost to mergers (PYMNTS, 1 December 2026).
Chairman Travis Hill told the hearing the US$ 1.8bn loss would be
absorbed by DIF provisions taken in the third and fourth
quarters of 2026, resulting in higher assessments for
riskier banks (hearing summaries; the official transcript
was still not published as of the evening of 9 December
2026 — re-checked in round 68 — though unofficial
transcripts are available: the timestamped transcript at
hearinghighlights.com and an AI-generated transcript of
the NTD broadcast; the Congressional
Record Daily Digest of 1 December 2026 records the
hearing with the four witnesses, and a Lexology summary
of 3 December 2026 confirms Bowman's Basel III
finalisation and GSIB surcharge remarks). Vice
Chair Bowman told the committee the Federal Reserve
expects to finalise the revised Basel III capital
framework before the end of the year (Bank Policy
Institute takeaways from the hearing). The OCC's own risk outlook had
pointed the other way: its Semiannual Risk Perspective
for fall 2026, published about fifteen days before the
closure, described credit risk in supervised banks' loan
portfolios as "modest overall". Senator Jim
Banks (Indiana) wrote to the FDIC on 30 November 2026 with
seven questions — the letter was read directly this round:
(1) confirm in writing that every depositor, insured and
uninsured, has full access to their deposits; (2) the total
uninsured deposits at closing and whether all of them moved
to First Citizens; (3) whether paychecks, Social Security,
veterans' benefits and other direct deposits reached
customers without interruption; (4) which loans or assets
the FDIC kept in receivership, and how it will protect
borrowers and tenants; (5) whether the loss will raise
assessments or require a special assessment on other banks;
(6) what steps the FDIC will take to warn former customers
about scams impersonating bank or government officials
after the failure; (7) the total value of loans tied to
federally subsidised multifamily housing projects. The
letter also records that certain brokered deposits were
left out of the transaction — deposits often bought by
retirees through brokerage accounts — and those customers
were told to contact their brokers. Answers were due
4 December 2026; no public answer had been found as of
8 December 2026. Re-checked in round 58 (morning of
9 December 2026): still no public answer, five days past
the deadline; the senator's office posted on 3 December
that it was demanding answers, but no FDIC response has
been published. Re-checked in round 68 (evening of
9 December 2026): still no public answer; the senator's
press page still carries only the letter itself. Re-checked
in round 78 (morning of 10 December 2026): still no public
answer, six days past the deadline; the press page was
fetched directly this round and still carries only the
letter itself. Re-checked in round 88 (midday of
10 December 2026): still no public answer, six days past
the deadline; the press page was fetched directly this
round and still carries only the letter itself. Re-checked
in round 98 (evening of 10 December 2026): still no
public answer, six days past the deadline; the press page
was fetched directly this round and still carries only the
letter itself. For scale, at 30 June 2026 the bank reported
US$ 969.4m of uninsured deposits — 18.30% of domestic
deposits — and at 30 September 2026 US$ 1,078.2m, 21.4%
of domestic deposits, both now verified directly from the
FDIC's financial data (BankFind financials CSV, round 48;
the June figure was previously secondary-sourced via
economonitor). Both are pre-closing figures, not the
at-closing total question 2 asks for. A second oversight
channel opened on 2 December 2026, when Senator
Elizabeth Warren, ranking member of the Senate Banking
Committee, wrote to the acting Treasury Inspector
General and to the FDIC, OCC and Federal Reserve. She
asked the Treasury OIG to evaluate whether the OCC's
staffing reduction of more than 30% and its efforts to
weaken supervision and regulation over the last two
years contributed to the failure — the largest failure
of an OCC-supervised bank since 2009, in her letter —
and asked the regulators for records and materials on
their roles in supervising and resolving the bank, and
for material loss reviews reported to Congress. She also
asked the Treasury OIG to conduct a material loss review
of the failure on the staffing question (Financial
Regulation News, December 2026). The OIG agreed: on
9 December 2026 the ABA Banking Journal reported, from a
letter obtained by Politico Pro, that the Treasury OIG
"has agreed to review whether Comptroller Gould's severe
staff cuts, deregulation, and rollback of supervision
and enforcement contributed to the failure of United
Fidelity Bank" (Senator Warren's words, in a statement
to the news site). The OIG is in any case obliged to
conduct a material review of any loss to the Deposit
Insurance Fund above US$ 50m, and this failure is
estimated at US$ 1.83bn — so a review was due by statute
whether or not the senator had asked for one; what her
letters add is the staffing question as its stated scope.
Note the ABA's "roughly 25%" workforce figure against the
OPM-based ~30% (3,614 → 2,528) in the next paragraph —
different baselines and dates; the dated OPM figure
stands. The staffing claim now
has numbers: Office of Personnel
Management data reported in December 2026 put the OCC
workforce at 3,614 in January 2025 and 2,528 at the end
of September 2026 — a reduction of about 30% (Credit
and Collection News; BeInsure). Her letter to the Fed
also cites a planned cut of about 30% to the Fed's own
bank supervision unit (Reuters, 30 October 2025). Her
letter to the FDIC asks, by 18 December 2026, for
copies of all bids submitted for the failed bank with
the corresponding least-cost test analysis, the Bank
Merger Act approval order for the First Citizens
acquisition, and the rescission of provisions in the
FDIC's June 2026 assessment proposal that would reduce
premiums for big banks (not yet due at round 68; checked
9 December, nothing published early; still not due at
round 78, checked 10 December). Her letter to the Federal
Reserve notes the bank's three holding companies had
been operating under a consent order for safety and
soundness deficiencies since 2024, and asks for records
of the Fed's supervision of them; the Fed had itself
issued enforcement actions against the three holding
companies in 2024 (Credit and Collection News,
December 2026). The Deposit Insurance Fund held US$ 163.5bn with a
1.50% reserve ratio at 30 September 2026 (FDIC Quarterly
Banking Profile, Q3 2026, published 24 November 2026) —
before the US$ 1.83bn United Fidelity cost, which alone is
more than 1.1% of the fund.
A second independent reading of the same hearing (The
Global Banker, 2 December 2026, read directly in round 98)
adds what the written record omits: none of the three
regulators' written statements to the 1 December hearing
mentions United Fidelity at all — the year's largest
failure, about 4.1 times the assets of the other six 2026
failures combined — and the OCC's Semiannual Risk
Perspective of 12 November 2026 had called credit risk in
OCC-supervised banks' loan portfolios "modest overall",
fifteen days before the OCC closed the bank. The same piece
records that First Citizens assumed roughly US$ 4.5bn of
the bank's US$ 5.4bn in deposits, leaving about US$ 0.9bn —
the brokered deposits the Banks letter asks about —
outside the transaction, and that the FDIC's statement
restated its proposal to lower deposit-insurance assessment
rates even after the estimated US$ 1.83bn hit to the fund,
whose reserve ratio stood at 1.50% at 30 September 2026
against the FDIC's 2% long-term goal.
A third oversight channel opened on 10 December 2026, and
it was closed the same day (Inner City Press, 10 December
2026, read directly in round 108): the FDIC denied
expedited processing of a Freedom of Information Act
request by Inner City Press and Fair Finance Watch for the
United Fidelity records — the closure order, the bid
records, the least-cost analysis, the purchase and
assumption agreement and communications with First
Citizens (FOIA Log nº 2027-FDIC-FOIA-00182). The interim
response, signed by Government Information Specialist
Loredana Kratzer of the FDIC's Legal Division, said only
that the stated reasons did not satisfy 12 C.F.R.
§ 309.5(d)(3)(i), without saying which requirement was
missing, and that the request "will be handled in a timely
manner". The requesters appealed to the FDIC General
Counsel, asking at a minimum for expedited release of the
purchase and assumption agreement, the least-cost
determination and the approvals. The piece also puts the
two numbers the public record still does not reconcile
side by side: a US$ 2.6bn asset discount (about 44% of
US$ 5.9bn in assets) against a US$ 1.83bn estimated fund
cost (about 31%), and roughly US$ 0.9bn less in deposits
transferred than the US$ 5.4bn reported at 30 September.
Neither the bid count nor the least-cost analysis is
public; the Warren deadline for both is 18 December 2026.
Nano Banc (Irvine, California,
US$ 736m, September 2026) was closed for deteriorating
condition, failure to comply with an enforcement order and
a multi-year pattern of management problems, with
shareholder equity below the 3% statutory minimum. The
California Department of Financial Protection and
Innovation cited significant risk-management weaknesses
and law violations discovered from 2020 onward,
including repeated unauthorized changes to the board and
executive self-dealing. Two
cease-and-desist orders of November 2024 named two former
directors for alleged misconduct in CARES Act COVID-relief
fund applications; the bank lost US$ 75.3m in 2025
(FDIC BankFind financials, certificate 58590: net income
−US$ 75,316k at 31 December 2025, verified directly in
round 58), and had posted losses in return on average assets and equity
since the third quarter of 2024 (except the first quarter
of 2026), with a negative efficiency ratio in the second
quarter of 2026; its KBRA KFI score had been E since the
second quarter of 2025. The March 2026 order that preceded
the seizure is now on the record: on 6 March 2026 the
DFPI ordered the bank, within 120 days, to raise and
maintain tangible shareholders' equity of at least 9.5%,
or enter an acceptable merger or sale, or submit an
acceptable voluntary-liquidation plan — and to strengthen
liquidity stress testing, revise its contingency funding
plan, reduce deposit concentrations and reliance on
wholesale non-core deposits, and improve its allowance
methodology (DFPI press release, 26 September 2026). The
bank did none of the three; by the possession order's
22 September 2026 balance sheet its tangible
shareholders' equity was about US$ 5.6m, 0.82% of assets,
against the 3% statutory floor (possession order, as
reported by two secondary sources in agreement). Sunwest Bank bought about
US$ 476m of its assets; the FDIC retained the rest.
Precise figures from the FDIC's failed-bank data:
US$ 736,172,000 in assets, US$ 685,846,000 in deposits,
DIF cost US$ 114,106,000 as of 30 September 2026
(verified directly from the FDIC failures dataset in
rounds 48 and 58 — the figure is unchanged; an earlier draft said US$ 114,000,000, the
press-release preliminary figure — corrected here). No
FDIC OIG failed bank review of Nano Banc had been
published as of 9 December 2026 (re-checked in rounds 58
and 68 — evening of 9 December 2026; the OIG's reports
listing still shows no Nano Banc entry,
and its latest in-depth review remains Pulaski Savings
Bank, EVAL-26-01). Re-checked in round 98 (evening of
10 December 2026): still no FDIC OIG review published —
but the Federal Reserve's OIG lists a review of the Nano
Banc failure as ongoing work, assessing the Board's and
the Federal Reserve Bank of San Francisco's supervision
of the bank (oig.federalreserve.gov, ongoing work); the
same listing shows a review of Small Business Bank to
determine whether the failure presents unusual
circumstances warranting an in-depth review. The watchdog
that has opened a file on Nano Banc is therefore the
Fed's OIG, not the FDIC's.
Tioga-Franklin Savings Bank (Philadelphia, US$ 68m, August
2026) is the fifth 2026 failure and the smallest loss rate
in the log: the FDIC OIG's failed bank review (REV-27-01,
29 October 2026) found the failure came from an extended
period of structural unprofitability — high overhead from
expanding the mortgage banking division eroded capital —
and put the DIF loss at US$ 5,445,000, about 8% of the
bank's US$ 66.8m in assets, below the 20% average DIF loss
on failures of the previous five years. The OIG found no
unusual circumstances warranting an in-depth review.

The case log's first Brazilian entry is not a bank failure
in the FDIC sense at all — and that is the point. On
4 December 2026 the Banco Central do Brasil decreed the
extrajudicial liquidation of the two institutions of the
BMP prudential conglomerate — BMP Sociedade de Crédito
Direto S.A. (SCD) and BMP Sociedade de Crédito ao
Microempreendedor e à Empresa de Pequeno Porte Ltda.
(SCMEPP) — by Acts of the President nº 1.395 and 1.396,
published in the Diário Oficial da União on 7 December
(Comunicados nº 46.437 and 46.438), naming José Eduardo
Victória as liquidator; the same day it liquidated the
payment institution Conta Pronta in a separate act,
bringing 2026 to 24 liquidations (see `docs/14`, and
`docs/12`, §12.5, for the FGC angle — none of the three
had deposits covered by the FGC). The stated ground was
not insolvency: the BCB cited serious, repeated and
persistent breaches of essential legal and regulatory
duties — the conduct ground of article 15, I, "b" of Law
nº 6,024/1974, with no insolvency declared (PSNA, 4
December 2026, read directly in round 98). The
conglomerate was in prudential segment S5 and held about
0.012% of the financial system's assets; its weight was
elsewhere — banking as a service for about 450 companies
(Finsiders Brasil), 280 through the SCD and 170 through
the SCMEPP, the second-largest BaaS provider in Brazil by
number of companies served (Matriz de Risco, from the
BCB's published BaaS links), and originator of bank credit
notes (CCBs) assigned to receivables funds: a CVM review
found 157 funds and classes with BMP among their nine
largest assignors, holding R$ 21.2bn in net assets, and in
84 of them BMP accounted for at least half the portfolio
(PSNA, from October 2026 CVM monthly reports).
The liquidation came one day after the Federal Police
closed its Operação Cliente Fantasma inquiry (3 December
2026) and indicted seven partners and officers — among
them the chief executive, Carlos Eduardo Benitez — for
fraudulent management, money laundering, withholding
information from the BCB and obstructing the
investigation. An indictment is not a charge and not a
conviction; the case now rests with the Federal Public
Prosecutor's Office and the courts. The 210-page PF
report, as reported by Times Brasil | CNBC from the
document obtained by Estadão, alleges a mechanism built
to mislead four parties — the BCB, the judiciary,
creditors and Coaf — by keeping clients invisible: accounts
allegedly not reported to the BCB's Cadastro de Clientes
do Sistema Financeiro (CCS), or reported late, with
internal messages treating CCS reporting as harmful to
the business; patrimonial protection against judicial
freezes allegedly sold as a commercial differentiator, for
a fee, to clients who valued "non-visibility before the
system"; sealed judicial and investigative measures
allegedly passed on to clients and business partners; and
atypical transactions allegedly not reported to Coaf. The
operation is a spin-off of Operações Alcaçaria and
Tai-Pan, which identified movements estimated at
R$ 25bn linked to organised-crime resources, including
more than R$ 1bn in cash deposits between 2021 and 2024,
partly sent abroad through cryptoassets; the PF says the
documented acts go back at least to May 2021, and is
assessing whether conduct fits article 5 of Law
nº 7,492/1986 (appropriation or diversion of client
funds). A BCB inspection concluded in December 2024 had
already found 25 findings related to control deficiencies.
O Globo, as reported by Matriz de Risco, describes the
alleged mechanism in one image: the client's balance was
moved to a guarantee account and the institution lent the
client the same amount, so the account appeared zeroed to
any judicial freeze. The head of internal audit is
reported to have testified that he communicated compliance
failures to the statutory board.
The public balance sheet tells the other half of the
story, and it is the half that matters for this project
(Matriz de Risco, read directly in round 98, from the
BCB's published balance sheets, document 4010). The
SCMEPP concentrated the clients' payment accounts —
R$ 1.5bn in prepaid accounts in September 2026 — backed
by R$ 1.6bn in repo operations, 109% of the balance, and
the "protected balance" indicator at its maximum; the
money was, on the public record, where it should have
been. The June 2025 C&M cyberattack is visible in the same
balance sheet: the SCMEPP's free reserves at the BCB fell
from R$ 438m in May 2025 to R$ 5m in June, and June's net
result was negative by R$ 116m at the SCMEPP and R$ 87m
at the SCD, turning a semester that had accumulated
R$ 160m of profit into a R$ 44m loss; about R$ 160m of
the R$ 541m diverted was recovered in the first 48 hours
(see §11.6.2). What the balance sheet shows after the
attack is not a liquidity problem but an institution
losing business month by month: prepaid balances fell
from a R$ 3.2bn peak in October 2024 to R$ 1.5bn in
September 2026, 53% below the peak, and payment volume
fell from R$ 26.9bn in December 2025 to R$ 17.4bn in
September 2026 (−35%), after the BCB banned the opening
of new accounts at the time of the PF operation and
clients such as Casas Bahia and Mercado Pago left. In the
second half of 2025, about R$ 118m left the two companies'
equity as remuneration to the partners — R$ 55m distributed
by the SCD in November and R$ 60m declared by the SCMEPP
in December, of which R$ 56m was still payable in
September 2026. The SCD's revenue came almost entirely
from gains on the sale or transfer of financial assets —
R$ 324m of R$ 376m in the second half of 2025 (86%): it
issued the CCB, assigned the credit, usually to a FIDC,
and booked the gain on the assignment, while the loan book
that stayed on its balance sheet was small (R$ 44m–
R$ 139m). The liquidation's mechanics are those of Law
nº 6,024/1974: lawsuits and enforcement are stayed,
obligations are accelerated, interest stops accruing
against the estate, the liquidator publishes a notice
giving creditors 20 to 40 days to file claims (articles 18
and 22), and third-party money held by the institution is
not part of the estate and can be recovered through a
restitution claim (article 34; Law nº 11,101/2005,
article 85) — the channel published is
liquidacao@moneyp.com.br, telephone 4003-8389, and as of
4 December 2026, 21:10, no notice with a specific claims
deadline had been located in the official channels
(Coletto Advogados). The BCB also opens an inquiry into
the causes of the liquidation and the officers' liability
(article 41), and the assets of the controlling shareholder
and former officers are frozen automatically (article 36;
Law nº 9,447/1997, article 2).
The fund-market footprint is larger than the balance sheet
suggests, and three independent counts now sit side by
side without reconciling (UOL Economia, 7 December 2026,
read directly in round 108, from documents filed with the
CVM between 4 and 7 December): at least 54 funds or fund
classes had filed statements on the liquidation by
7 December; nine portfolios reported R$ 1.26bn in
BMP-endorsed credits at 30 November 2026, net of loss
provisions — two Solfácil-linked funds alone held
R$ 805.4m of that (Solfácil VII R$ 728.4m, 87.5% of its
net assets; Solfácil II R$ 77m, 95.9%), though in those
two the debtors pay the funds directly, not through BMP;
the most concentrated was TKO I, R$ 162.9m, 99.8% of its
Class A net assets. At least three funds (Ironwood Consig
Multi I, Storrberg, Saque FGTS) reported that BMP
received and passed on debtor instalments, and suspended
new investments, amortisations and receivable purchases;
the JP MM fund put continuation versus liquidation to a
shareholder vote closing 22 December 2026. Beyond the
funds, Vitrify counted BMP in at least 105 securitisation
operations with R$ 8.1bn in outstanding balance at
3 December — in 63 of them (R$ 3bn) as depositary bank or
holder of the accounts receiving payments or collateral,
in 33 (R$ 4.3bn) as original creditor or endorser; the
survey does not say how much cash actually sat in those
accounts, and outstanding balance is not cash at BMP.
Daniel Coquieri (Liqi), cited by UOL, counted 168 FIDCs
that declared a BMP entity as assignor in CVM filings
from September to November, R$ 22bn in net assets in
October, about R$ 8.9bn in BMP-attributed credits across
the 135 with consistent percentages, and BMP at least
half the portfolio in 53. Set against PSNA's 157 funds
and classes (R$ 21.2bn, BMP at least half in 84) and
Matriz de Risco's 171 FIDCs (30 at 90% or more), the
three counts differ by universe, date and what counts as
exposure — assignor, endorser, or payment account — and
no source yet reconciles them. What they agree on is the
mechanism that matters here: the loss, if any, runs
through the payment path, not the credit — whether
debtor money had to pass through BMP's accounts to reach
the fund. On the creditor side, Barroso Advogados
Associados (informativo dated 9 December 2026, published
10 December, read directly in round 108) reports the
liquidation still in its initial phase — the liquidator
surveying assets and liabilities and identifying creditors
before the official creditor notice — but restitution
requests can already be filed, and the proof required is
exactly a register proof: the account contract, statements
proving the balance at 4 December 2026, documents proving
accounting segregation (that the institution recorded the
amount as a liability to the holder, not as its own cash),
and a reconciliation spreadsheet. There is no estimable
return deadline, and any deadline the institution itself
publishes has no legal effect.
A fourth count and the payment-path mechanics arrived on
11 December 2026 (round 118). Uqbar's 2026 FIDC
retrospective (Ronan Messias, published 11 December 2026,
read directly) reports that in just four days 63 FIDCs
published material facts on the BMP liquidation, raising
to at least 175 the number of funds with identified links
to the group — many of them not shown as exposed in the
October monthly reports. The four counts (157 PSNA, 168
Liqi, 171 Matriz de Risco, 175 Uqbar) still do not
reconcile; the newest is also the largest, and its
universe is disclosure-driven, which is itself the
finding: exposure that only becomes visible when the
fund announces it was not in the register anyone was
reading. The same retrospective puts the industry around
the case: FIDC net assets reached a record R$ 959.7bn in
October 2026 across 4,339 funds, and 120 operational
funds (R$ 72.2bn in last known net assets) were missing
from the monthly-report base in September. On the
mechanics, a Credit Guide mapping reported by
Televendas & Cobrança (December 2026, read directly in
round 118; originally Valor Econômico) shows why
substituting the banking-as-a-service provider does not
free the old flow: in FGTS saque-aniversário advance
funds, Caixa, as FGTS operating agent, pays the
instalments not to the fund but to the account of the
bank that issued the CCB, which passes them on within
one business day — five such funds (Via Invest II,
Poupacred, NXFS, Ironwood Consig Multi I, FGTS MT II)
hold R$ 480m assigned by BMP, all five suspended
purchases and amortisations pending shareholder
meetings, and Caixa states in a note that in an
extrajudicial liquidation the transfers remain directed
to the original institution, under the BCB-appointed
liquidator; at Via Invest II a substitute (QI SCD) can
take over only new operations, not the legacy CCBs. The
NTZ Consignado Público fund shows the payroll variant:
payroll deductions flow to an escrow account in BMP
SCMEPP's name pledged to the fund, and moving the flow
requires transferring the payroll discount code to
another institution with shareholder approval — until
then the money keeps arriving in the liquidated
institution's account. The largest single manager
exposure in Credit Guide's top-35 was Régia Capital,
about R$ 1.4bn across the most fund classes, but as
banking agent only, with no financial flows through BMP
and no new acquisitions since July 2026 — exposure in
name, not in path. On the creditor side, the ANFIDC
(Associação Nacional dos Participantes em FIDCs) stated
on 9 December 2026 (reported by JBR, read directly in
round 118) that it had sent an ofício to the BMP
liquidator, copied to the BCB, asking for release of
fund balances held in payment accounts, deadlines and
procedures for restitution, and clarification of
payments made after the liquidation decree; its legal
basis is article 12 of Law nº 12,865/2013 — payment-
account resources are separate patrimony (patrimônio
separado), not assets of the liquidated institution and
not available for its debts or liquidation expenses —
and it cites the BCB Liquidator's Manual orientation
that payment-account management be transferred to
another institution as quickly as possible or the
balances returned. The segregation the law already
declares is thus being enforced by letter, fund by fund,
after the fact — the same register gap the restitution
proof exposed, now at industry-association level.

The Brazilian sequence did not end with BMP. On
17 December 2026 the BCB decreed the extrajudicial
liquidation of BK Instituição de Pagamento S.A.
(BK Bank), by Act of the President nº 1.398 of
17 December 2026, published in the Diário Oficial da
União on 18 December (BCB official note of
17 December 2026, read directly in round 332). The
stated ground was again conduct, not declared
insolvency: "serious, repeated and persistent
violations of legal and regulatory duties essential
to the regular functioning of institutions in the
Brazilian Payment System (SPB)", together with
serious violations of the rules governing the
activity — the conduct ground of article 15, I, "b"
of Law nº 6,024/1974. The institution held less than
0.0004% of the financial system's total assets; it
held **no funding through instruments covered by
the FGC**; and the assets of its controllers and
former administrators were made unavailable from
17 December, with the BCB investigating
responsibilities. Secondary reporting (labelled as
such) adds that Marina Ramos was named liquidator,
that the legal term (termo legal) was set at
19 October 2026, that BK had been authorised on
12 November 2024 as an electronic-money issuer, and
that the institution had been a target of the
Carbono Oculto operation (August 2025, Federal
Police and prosecutors, on suspicion of laundering
linked to the PCC) — a suspicion, not a conviction;
the liquidation is an administrative act, not a
criminal judgment. On the broad count (Fronteira
Econômica, secondary, read in round 332), BK is the
BCB's 25th liquidation of 2026 and the fourth of
December, after BMP SCD, BMP SCMEPP and Conta
Pronta on 4 December — updating the count of 24
recorded above after 4 December. Another secondary
source (Lawletter) counts 14 liquidations for the
year; the two counts diverge by universe (payment
institutions alone versus all institution types),
and this log records the divergence without
reconciling it, as it did for the BMP fund counts.
The project reading is the BMP reading, now with a
pattern instead of an exception: the second
consecutive Brazilian liquidation on the conduct
ground, with no insolvency declared and no FGC
coverage — the 2026 Brazilian case log runs through
payment and credit institutions whose failure does
not pass through the deposit guarantee at all, so a
balance holder's protection is the segregation
register (third-party money outside the estate,
article 34 of Law nº 12,865/2013), not deposit
insurance. Two cases are a pattern, not an anomaly.

The United States year closed, on the readings
available, where November left it: no new FDIC
failure after United Fidelity Bank (27 November
2026). Readings of 25 December (House Financial
Services material, on BankFind data) and 26 December
2026 (Finantrix, updated 26 December) keep 2026 at
**7 FDIC failures totalling US$ 7.36bn in assets**.
The honest caveat stands: a failure on 30–31
December would only appear in a later reading, so
the year is recorded as closing at 7 on readings
through 26 December, not asserted beyond them.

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

The FDIC's own Inspector General has since put the 2023
resolutions' valuation work under the same lens. Its
report *FDIC's Valuation Process for Large Regional Bank
Resolutions* (2026) finds that, responding to the SVB,
Signature and First Republic failures under compressed
timeframes, the FDIC did not consistently adhere to its
established valuation policies and procedures: it did not
complete required reconciliations of bank financial data,
did not separately value a specialised asset, did not
obtain full asset valuation reviews for Signature and
Silicon Valley Bank, and did not conform to established
resolution guidance and practices for First Republic. Its
models provided incomparable or unreliable asset-valuation
and receivership-expense information for use in the
resolutions. The OIG made five recommendations, all
concurred with, with corrective actions due by
30 September 2027. The finding matters for this project
because the least-cost test — the rule that decides which
bid wins a failed bank — is only as good as the valuations
fed into it; a resolution whose asset values were never
reconciled cannot demonstrate that the cheapest bid was
in fact the cheapest.

The least-cost test itself came under pressure at the
1 December 2026 hearing. In his written testimony FDIC
Chairman Travis Hill told Congress that three bank
failures since 2023 left uninsured depositors with losses,
and that the gap between the least-cost resolutions and
the lowest all-deposit bids was about US$ 5.5m combined —
and asked Congress to consider a *de minimis* exception to
the least-cost rule, so the FDIC could protect uninsured
depositors when the added cost stays small. The figure is
now verified directly from the Chairman's written
statement as published on fdic.gov, read in round 68:
"the combined difference in cost to the DIF between the
least-cost resolution method and the lowest-cost
all-deposit bids was approximately $5.5 million, about
1/20th of 1% of the estimated cost of covering uninsured
deposits at Silicon Valley Bank, and less than 1/200th of
1% of the net worth of the DIF." It had previously been
carried here as reported by American Banker, FinanceFeeds
and Morning Interest, 1–2 December 2026. In the same testimony Hill asked
Congress to fix a gap in the GENIUS Act (P.L. 119-27,
in force 18 January 2027): section 11(g) directs the FDIC
to wind down an uninsured national bank that issues payment
stablecoins, but says neither how the wind-down would be
carried out nor how it would be funded — and, in Hill's
view, the Deposit Insurance Fund, paid for by insured
institutions, must not fund such a resolution (passage
verified in the primary text in round 68). The
testimony also records that the FDIC approved 19 deposit
insurance applications in 2026, the most since before the
financial crisis, including 11 traditional community
banks — new entry into the system continuing even as its
largest failure since April 2024 was being resolved
(verified in the primary text in round 68).

The same testimony records two further items on the 2023
resolutions. The FDIC has engaged an independent third
party to conduct a comprehensive review of the resolutions
of Silicon Valley Bank, Signature Bank and First Republic
Bank, intended to provide public transparency around them
and to inform the agency's efforts to improve preparedness
for future large bank failures; and earlier in 2026 the
FDIC released a staff study of deposit flows at the three
banks, using detailed data from their deposit and wire
systems to give a day-by-day account of depositor behaviour
around the closures. Both belong in the record of what the
resolver is willing to publish about its own decisions —
and the independent review, when it appears, will be the
next document that can test whether the least-cost test was
demonstrable in the three cases the OIG's valuation report
already criticised.
A legislative proposal now points the same way from the
other side of the aisle: Representative Bill Foster has
circulated a discussion draft of the Real-Time Regulatory
Study Act of 2026 (2 November 2026), which would direct a
study of real-time supervisory data — dashboards, a test
environment and the use of historical supervisory data —
so that deterioration is visible between exams rather than
discovered at them (reported by Cybiont Capital,
5 December 2026, read in round 98; the same piece lists
all sixteen failures since March 2023 with the issue the
examiners missed, or saw and did not act on in time, for
each). It is a draft, not a bill, and it proposes a study,
not a system — but it is the first proposal in the log
that states the tripwire idea in legislative language.

On the European side, the Single Resolution Board
published its bi-annual MREL dashboard for the first half
of 2026 on 11 December 2026 (round 148): banks under the
SRB's remit continue to meet their MREL targets; the
average final MREL target for resolution entities,
including the Combined Buffer Requirement, remained stable
over the last two years at 27.9% of Total Risk Exposure
Amount (TREA), and the aggregate shortfall against final
targets was EUR 0.4bn, less than 0.01% of TREA,
attributed to a limited number of banks still in
transitional periods — all entities meet the requirements
currently applicable to them. The dashboard is based on
bank data reported to the SRB. For BankProof the contrast
is the publication rhythm: a twice-yearly aggregate
dashboard can show the system holds its loss-absorbing
cushion in total, but it cannot show which entity's
cushion is thinning between editions — exactly the
entity-level, dated attestation a public proof would add,
without claiming any named bank is solvent or insolvent.

A quieter European case closed its operational phase this
weekend, and it is in the log precisely because it was not
a failure: Bank of Cyprus acquired a portfolio of
performing loans and deposits and certain other assets and
liabilities from Cyprus Development Bank (cdbbank) under an
agreement concluded on 26 March 2026; after legal transfer
and a transition period in which customers kept their
cdbbank accounts, IBANs, cards and channels, the technical
migration to Bank of Cyprus systems was set for completion
on 12 December 2026 (Bank of Cyprus, update of 4 December
2026, read directly in round 158). A secondary account
published 13 December 2026 (MoneyHabit, read directly)
reports the cut-offs in detail — cdbbank services until
14:30 on 10 December, cards until 15:00 that day, 1bank
servicing from 08:00 on 12 December, payments to old
cdbbank IBANs rejected rather than forwarded, direct
debits relinked automatically, pre-scheduled payments
after 10 December not processed and to be resubmitted,
cheque deposits paused 8–13 December and resuming
14 December, cdbbank cheques acceptable until 30 June
2027 — and puts the announced portfolio at approximately
EUR 150m of performing loans and EUR 500m of deposits
transferring at par. Those operational details and
portfolio figures are secondary-sourced here; the primary
page read this round confirms the transaction, the
transition structure and the 12 December date, not each
cut-off. For BankProof the lesson is the mirror image of
a resolution weekend: even an orderly, announced transfer
breaks payment routing silently — balances survive while
yesterday's instructions fail — so a public proof regime
needs a dated, machine-checkable statement of which
institution holds which liabilities from which moment,
not only a solvency ratio. No claim is made here about
the solvency of either named institution.

The liquidity-backstop conclusion of the FSB's 2023
lessons-learnt review (above) has now been measured
jurisdiction by jurisdiction, and the measurement is
unflattering. The FSB's *Thematic Review on Public Sector
Backstop Funding Mechanisms* (9 October 2026, read
directly in round 168) — work initiated after the 2023
failures, chaired by Soledad Núñez of Banco de España —
finds that fifteen years after the FSB issued its
recommendations on designing a public sector backstop,
approximately half of jurisdictions still have material
gaps, and sets out six recommendations for full and
consistent implementation of Key Attribute 6 and its
Guiding Principles. The review assesses only public
liquidity provision as a last resort, not the full range
of resolution powers, and does not assess jurisdictions'
overall ability to respond to crises. The SRB Chair,
Dominique Laboureix, put the sharpest number on record
at the FSB-FSI-IADI 2026 Resolution Conference on
2 December 2026 (speech read directly in round 168):
only four jurisdictions were found fully compliant with
Key Attribute 6 on funding in resolution, and the
Banking Union is not among them, despite being home to
some of the very largest institutions; without a public
liquidity backstop of appropriate size, readily available
in advance, authorities may still be questioning
mid-crisis whether sufficient funding exists to support
a resolution. His four dimensions of readiness — the
right tools, prepared institutions, prepared people,
cooperation — are a useful checklist against which a
public proof regime should be judged: a proof that
arrives only as a document, untested by the institutions
that must act on it, fails his second dimension even if
the cryptography is sound. For BankProof the narrower
lesson is that solvency attestation and liquidity
backstops answer different questions: a bank can be
provably solvent on Friday and still need temporary
public funding on Monday if its liabilities run faster
than its assets can be sold, so the proof object must
never be presented as a substitute for the backstop the
FSB finds missing in most jurisdictions.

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
   Pulaski ~62–64% (62% at failure on the OIG's asset
   base; ~64% on the revised 31 July 2026 estimate); the 2023 triad ~6% of combined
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
7. **A bank can fail on cash while its capital ratios still
   look alive.** United Fidelity's September 2026 call
   report did not show it as critically undercapitalized,
   and its common equity tier 1 ratio only fell to 4.7%
   in the same quarter it closed; what forced the closure,
   in the Comptroller's words to Congress, was that the
   bank "could not meet its obligations on a daily basis".
   A solvency proof that reports capital ratios on a
   quarterly cadence would have missed the trigger
   entirely. The snapshot must therefore commit to
   liquidity-relevant facts — the liability stock and its
   maturity, and the assets actually available to meet
   daily obligations — not only to solvency ratios. The
   cliff itself was visible in public data before the
   closure: the September call report figures were already
   in the FDIC's public financial-data index by 19 November
   2026, eight days before the closure (the filing date
   itself was not established by the source) — the
   noncurrent-loan jump from 0.49% to 70.63% of the book
   was there to be read, just not in the ratios the
   quarter's headline figures emphasised. The figures
   have now been verified directly from the FDIC's own
   API (round 37), not only through secondary analyses —
   the data was public and machine-readable; the failure
   was that no tripwire was attached to it. Round 48
   sharpens the point: the supervisor had already acted —
   a consent order since 31 October 2023, a prompt
   corrective action directive on 17 September 2026 and an
   amended directive on 29 September 2026 classifying the
   bank critically undercapitalized — and still the
   September call report's headline ratios did not show
   it. The examination lens and the public-ratio lens
   disagreed in the same month, and only the second is
   visible to a depositor. Round 58 sharpens it once more:
   the bank was then kept alive for 59 days with emergency
   financing from the OCC, the Federal Home Loan Bank and
   the St. Louis Fed, and was closed not when a ratio
   crossed a line but when it could no longer meet its
   daily obligations — a liquidity trigger that no
   capital-ratio disclosure, at any cadence, would have
   fired. Round 68 adds a third sharpening: the FDIC's own
   failures dataset, re-fetched on the evening of
   9 December 2026, still carries no cost for United
   Fidelity twelve days after the closure — the public
   record of a US$ 1.83bn failure is still a press-release
   number with no dataset row behind it; a proof object
   that waited for the official dataset would still be
   waiting. Round 78 adds a fourth: re-fetched on the
   morning of 10 December 2026, the dataset is
   byte-identical for the fourth time and still carries
   no cost for United Fidelity thirteen days after the
   closure; the index has not been rebuilt since
   7 December. Round 88 adds a fifth: re-fetched at midday
   on 10 December 2026, the dataset is byte-identical for
   the fifth time, still with no cost for United Fidelity
   thirteen days after the closure; the index has not been
   rebuilt since 7 December. Round 98 adds a sixth: re-fetched on the
   evening of 10 December 2026, the dataset is byte-identical for the
   sixth time, still with no cost for United Fidelity thirteen days after
   the closure; the index has not been rebuilt since 7 December. The gap is
   therefore not only one of disclosure cadence but of
   what the disclosed numbers are made to show.
8. **Annulment is not reversal, and a proof must record the
   trigger, not just the outcome.** The Credit Suisse AT1
   write-down was annulled as unlawful in October 2025 —
   and fourteen months later the bonds are still worth
   zero, no holder has been paid, and the remedy has not
   even been decided. A proof object that recorded only
   "AT1: written down" would show the same fact in March
   2023 and in December 2026, and would miss the whole
   dispute. The snapshot must therefore commit to the
   trigger conditions and the legal basis asserted for
   each loss-absorbing action — the contract terms invoked,
   the statutory provision relied on, and whether the
   trigger was contractual or statutory — because that is
   exactly what the courts litigated. It must also keep
   "order annulled" and "liabilities restored" as two
   different states: a hierarchy can be rewritten by
   emergency ordinance, unwritten by a court, and still
   not restored, for years, while the appeal and the
   remedy are pending. A proof that cannot express that
   gap cannot describe a real resolution.
9. **Oversight that depends on the overseer's initiative
   arrives late or not at all.** Four days after the
   largest US bank failure since April 2024, the three
   prudential regulators' written statements to Congress
   did not mention it; the OCC's own risk outlook, two
   weeks earlier, had called credit risk "modest overall";
   and the FDIC's written answers to a senator's seven
   questions, due 4 December 2026, were not public as of
   9 December. Re-checked in round 58 (morning of
   9 December 2026): still not public, five days past the
   deadline. Re-checked again in round 68 (evening of
   9 December 2026): still not public — the senator's press
   page still carries only the letter itself. Re-checked
   again in round 78 (morning of 10 December 2026):
   still not public, six days past the deadline — the
   press page was fetched directly and still carries only
   the letter. Re-checked again in round 88 (midday of
   10 December 2026): still not public, six days past the
   deadline — the press page was fetched directly and still
   carries only the letter. Re-checked again in round 98
   (evening of 10 December 2026): still not public, six
   days past the deadline — the press page was fetched
   directly this round and still carries only the letter
   itself. A second channel opened
   on 2 December — Senator Warren's four letters, with
   the FDIC's items due 18 December — and whether those
   answers are published on time will be the next test of
   the same point. That second channel has now produced
   its first answer: on 9 December 2026 the Treasury OIG
   agreed to review whether the OCC's staffing cuts and
   deregulation contributed to the failure (see §9.9.3);
   the FDIC's items are still due 18 December. The capacity question behind the second
   channel now has numbers: the OCC workforce fell from
   3,614 (January 2025) to 2,528 (end September 2026),
   about 30% (OPM data, reported December 2026), and a
   similar ~30% cut was planned for the Fed's supervision
   unit (Reuters, 30 October 2025). The failure itself was not hidden — the
   September call report showed the cliff — but nothing
   in the system compelled anyone to say so on a fixed
   schedule. A proof that is produced by the bank's own
   data, on a fixed cadence, and checkable by anyone with
   a leaf, does not wait for a regulator to choose to
   speak. The Banks letter adds a second-order reason:
   question 6 asks what the FDIC will do about scams
   impersonating bank or government officials after a
   failure — a public, verifiable proof object is also the
   thing a depositor can check instead of trusting a
   phone call that claims to be the FDIC.
10. **Oversight is widening from supervision to chartering.**
    On 1–2 December 2026 the Treasury OIG opened a review
    of the OCC's national-bank chartering process for
    2025–2026, with UBS's March 2026 charter as "Exhibit
    A" (see §9.9.2) — the same office that must conduct
    the material loss review of the United Fidelity
    failure. A proof object that only attests a bank's
    balance sheet says nothing about how the bank got its
    charter, or whether the supervisor that granted it
    followed its own process. The chartering decision is
    a prior attestation the proof inherits; BankProof's
    design should record it as such — who chartered the
    institution, when, and under what process — rather
    than treating the charter as a given. The same logic
    applies to the supervisor's own capacity: the OCC
    workforce fell ~30% in twenty months, and the
    question whether that contributed to a US$ 1.83bn
    failure is now itself the subject of an OIG review.
    A proof that depends on the supervisor staying
    competent and staffed inherits that risk; a proof
    checkable by any depositor does not.
11. **A failure is not a crisis, and the proof must not be
    asked to prevent failures.** The first published
    policy reading of the United Fidelity failure
    (Kingsley, American Action Forum, 4 December 2026)
    argues the opposite of the instinct the case log
    documents in reading 9: a bank can be poorly managed,
    inadequately capitalised or excessively concentrated
    without that being representative of the wider
    industry, and the right response is effective
    supervision, market discipline and a resolution
    framework that lets banks fail — not additional
    regulation or expanded guarantees, and not weakening
    the least-cost requirement, prompt corrective action
    or statutory deposit-insurance limits. A practitioner
    reading the same week agrees from the other side:
    \"the first lever is better risk management inside
    the bank, not more supervision\" — regulators had
    flagged the risks in consent orders since October
    2023 and the bank was too slow to act (Ford and
    Robb, SolomonEdwards, via FinAi News, 1 December
    2026). Both readings point the same way for the
    design: the proof's job is not to make failure
    impossible — no supervision can guarantee that — but
    to make failure orderly, visible while it is
    happening, and cheap to resolve. Robb adds the
    operational version of BankProof's own thesis:
    supervisors could use AI to monitor call-report data,
    funding mix, loan performance and concentration trends
    across thousands of institutions and flag
    deterioration between exams. That is exactly what a
    daily, machine-readable, depositor-checkable proof
    object is for: the tripwire the September call report
    already contained, attached before the closure
    instead of read after it. The Kingsley qualification
    of the US$ 2.14bn figure belongs in the same lesson:
    a proof that reports a stock without its accounting
    basis — nonaccrual cash-basis, in this case — invites
    misreading in both directions, so the snapshot must
    commit to the treatment as well as the number.
12. **The register is the proof, not only the balance
    sheet.** BMP is the case that breaks the comfortable
    reading of this log. On the public balance sheet the
    clients' money was where it should have been: R$ 1.5bn
    in prepaid accounts in September 2026, backed 109% by
    repo operations, with the protected-balance indicator at
    its maximum — and the BCB liquidated the institution
    anyway, on conduct grounds, with no insolvency
    declared. A proof object that only attested assets
    against liabilities would have passed BMP on the day it
    was liquidated. What allegedly failed was the register
    of who the liabilities belong to — clients not reported
    to the CCS, or reported late, so that the supervisor,
    the judiciary, creditors and Coaf were, in the PF's
    words, the "destinatários do engano" — and the controls
    around that register. The snapshot must therefore commit
    to the liability *register* itself — every depositor
    and every balance, checkable by the depositor against
    their own leaf — not only to the totals the register
    sums to, because a total can be right while the register
    is false. The same case shows the other direction of
    the cyber link (§9.6): the June 2025 C&M attack took
    R$ 541m out of BMP's own reserve account at the BCB —
    free reserves R$ 438m to R$ 5m in a month — without
    touching client money, and still turned a profitable
    semester into a loss and started the slide that ended
    in liquidation eighteen months later. A cyber event
    that never touches a depositor's balance can still be
    the event that kills the institution; the proof must
    cover the institution's own reserves and the integrity
    of its payment rails, not only the client ledger.

13. **Oversight itself is now the contested variable**
    (round 294, 16 December 2026). On 15 December 2026
    the Senate Banking Committee held its "Oversight of
    Prudential Regulators" hearing with the heads of the
    Fed supervision, OCC, NCUA and FDIC; Ranking Member
    Warren's opening statement, published in full by the
    Committee (banking.senate.gov, read directly),
    accused the four regulators of having "slashed bank
    examination staff, weakened supervision and
    enforcement, rolled back rules that help prevent big
    bank failures", tied that claim to United Fidelity
    (7th failure of 2026, largest in over two years,
    projected DIF cost nearly US$ 2bn — the FDIC estimate
    remains US$ 1.83bn), and promised the next Congress
    would compel compliance with information requests.
    These are a legislator's allegations, recorded as
    such, not findings. Two practitioner readings the
    same day converge on the operational point without
    the politics: R&T Deposit Solutions (15 December
    2026, read directly) reconstructs United Fidelity as
    concentration meeting funding pressure — multifamily
    ~90% of the loan book (via Banking Dive), CD-heavy
    funding costing more than loans yielded, negative
    net interest income for three years, ~US$ 2.16bn
    (~71% of the portfolio, KBRA) on nonaccrual at
    quarter-end, OCC consent order since October 2023
    and critically-undercapitalized classification in
    September 2026 — and prescribes testing credit and
    funding shocks *together*; Ncontracts' December 2026
    regulatory update (read directly) says regulators
    "have not given a complete explanation of what
    ultimately caused it" and that early-warning
    indicators deserve the same scrutiny as the risks:
    who sees a trigger, who must act, how quickly. The
    design reading: readings 9–11 assumed a supervisor
    who may be slow, understaffed or silent; the hearing
    adds a supervisor whose *mandate* is politically
    contested in both directions. A proof object whose
    cadence, trigger thresholds and escalation are fixed
    in the object itself — published whether or not any
    regulator chooses to speak, checkable by any
    depositor — is the part of the system that does not
    change when oversight politics does. The ABC Bank
    receivership adds the mirror image from the
    resolution side (BusinessPress, 15 December 2026,
    read directly): KDIC's moratorium freezes deposit
    and creditor claims and caps interest at the Central
    Bank Rate (8.75%, held 9 December) until normal
    operations resume, with insured payout only on
    liquidation and no timetable announced — the
    depositor's claim keeps existing but its *terms*
    (access, interest) are rewritten by the receiver.
    A snapshot should therefore commit not only to the
    balance but to the claim's terms as of the snapshot
    date, so a later moratorium is measurable against
    what was promised, not against memory.

## Bibliography — note on the split (9 December 2026)

This bibliography keeps the entries cited by the normative text above. Entries cited only by the research-round passes (§9.5.10–§9.5.38, §9.8.6–§9.8.35) moved to `docs/09-research-log.md`, keeping their **original numbers** — so the numbering below has gaps, and each gap is an entry that lives in the log. Entries cited by both documents (78, 83, 128, 170) stay here; the log refers to them by these numbers. No entry was duplicated and none was dropped: together the two files hold entries 1–499 exactly once.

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
    accounting, formalised in a proof assistant and
    machine-checked against its standard library; master theorem `balanced_generators_balance` in
    `Ledger/Theorems.lean`; executable oracle used by the C++
    Ledger project. (README read via a mirror of the
    repository page, 7 December 2026; direct GitHub fetch
    redirected in this round.)
39. bookspec. *A formal accounting specification, with a
    checker, a runner and examples.* git.swaits.com/swaits/
    bookspec. 39 numbered laws, each with the machine-checked theorems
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
    deposits kept off the core system.) Verified via the
    OIG's Semiannual Report to the Congress, October 2025–
    March 2026 (in-depth review completed in that period;
    DIF loss about US$ 28.4m, 62% of US$ 45.9m in assets)
    and secondary compilations of REV-25-02; the review
    itself was not read directly. Updated in round 20.
58. U.S. Department of the Treasury, Office of Inspector
    General (2026). *Failed Bank Limited Review: The Santa
    Anna National Bank.* OIG-26-023, 11 March 2026. (Primary
    cause: critical breakdown in internal controls allowing
    fraud affecting a substantial portion of the credit
    portfolio; DIF loss US$ 23.5m at 30 September 2025.)
    Read directly in round 20.
59. Federal Deposit Insurance Corporation (2025). Press
    releases: Pulaski Savings Bank, 17 January 2025
    (initial DIF estimate US$ 28.5m); The Santa Anna
    National Bank, 27 June 2025 (initial DIF estimate
    US$ 23.7m).
60. Federal Deposit Insurance Corporation (2026). Press
    releases: Metropolitan Capital Bank & Trust, 30 January
    2026 (DIF estimate US$ 19.7m); Tioga-Franklin Savings
    Bank, 21 August 2026 (assets US$ 68m, deposits US$ 67m,
    preliminary DIF estimate about US$ 5.5m); Nano Banc,
    25 September 2026 (DIF estimate ~US$ 114m); United
    Fidelity Bank, fsb, 27 November 2026 (DIF estimate
    US$ 1.83bn).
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

## Bibliography — additions, research round 16 (7 Dec 2026)

> Nota: as entradas 69–77, 79–82, 84 desta ronda mudaram para `docs/09-research-log.md`, onde mantêm a numeração original de docs/09.

78. Blockchain Reporter (2026). "Crypto Exchanges With
    Proof Of Reserves: 2026 Ranking." Last updated
    1 December 2026. (Seven exchanges publishing monthly
    PoR; OKX 49th report, 1 Nov 2026, still latest on
    re-check; Binance 12 Nov snapshot, 198 tokens; Bybit
    Hacken-attested 27 Oct; KuCoin third-party audit
    9 Nov 2026, firm unnamed; Bitget BTC 127%, 12 Nov
    snapshot; Kraken 30 Sep 2026; Crypto.com Dec 2022.)
    Read via search excerpt this round.
83. Public Company Accounting Oversight Board, Office of
    the Investor Advocate (2023). *Investor Advisory:
    Exercise Caution With Third-Party Verification/Proof of
    Reserve Reports.* 8 March 2023. (PoR engagements "are
    not audits" and "do not provide any meaningful
    assurance"; procedures likely do not address
    liabilities, rights and obligations of holders, or
    whether assets were borrowed.) Verified via the PCAOB
    site (pcaobus.org) this round.

## Bibliography — additions, research round 20 (7 Dec 2026)

92. Federal Deposit Insurance Corporation (2026). "Second
    Federal Savings and Loan Association of Philadelphia
    Assumes All Deposits of Tioga-Franklin Savings Bank,
    Philadelphia." Press release, 21 August 2026. (Assets
    US$ 68m, deposits US$ 67m at 30 June 2026; preliminary
    DIF cost about US$ 5.5m.)
93. Federal Deposit Insurance Corporation, Office of
    Inspector General (2026). *Failed Bank Review:
    Tioga-Franklin Savings Bank, Philadelphia, PA.*
    REV-27-01, 29 October 2026. (Estimated DIF loss
    US$ 5,445,000, about 8% of US$ 66,849,160 in assets;
    cause: extended structural unprofitability from
    mortgage banking expansion overhead; no in-depth
    review warranted; average DIF loss on failures of the
    previous five years 20%.) Read via the OIG summary
    and the report text this round.
94. Federal Deposit Insurance Corporation (2026).
    "First-Citizens Bank & Trust Company, Raleigh, North
    Carolina Assumes Substantially All Deposits and
    Purchases Substantially All Assets of United Fidelity
    Bank, fsb, Evansville, Indiana." Press release,
    27 November 2026. (Assets about US$ 5.9bn, deposits
    about US$ 5.4bn at 30 September 2026; DIF cost
    US$ 1.83bn; 22 branches.) First Citizens assumed about
    US$ 4.5bn in deposits and US$ 3.1bn in loans with a
    US$ 2.6bn asset discount, per the FDIC failed-bank
    page for the bank.
95. U.S. House Committee on Financial Services (2026).
    "Oversight of Prudential Regulators." Hearing,
    1 December 2026. Testimony in the question session of
    Comptroller of the Currency Jonathan Gould and FDIC
    Chairman Travis Hill on the United Fidelity Bank
    failure, via PYMNTS, Banking Dive (2 December 2026)
    and The Global Banker: September call report had not
    shown the bank critically undercapitalized; closure
    forced by inability to meet daily obligations; the
    regulators' written statements did not mention the
    failure. Representative Bill Foster's call for
    standardized, real-time supervisory data on capital,
    liquidity and pledgeable assets. Updated round 29:
    Chairman Travis Hill told the hearing the US$ 1.8bn
    loss would be absorbed by DIF provisions taken in Q3
    and Q4 2026, resulting in higher assessments for
    riskier banks (via the newsfilter.io hearing summary);
    Chairman French Hill's question on how supervisors
    missed the problems after SVB went unanswered
    directly; the official transcript was not yet
    available as of 8 December 2026.
96. U.S. Senate, Office of Senator Jim Banks (2026). Letter
    to FDIC Chairman Travis Hill, 30 November 2026, with
    seven questions on the United Fidelity Bank failure,
    answers due 4 December 2026. Read directly this round
    (banks.senate.gov); the seven questions are enumerated
    in §9.9.3. No public answer had been found as of
    8 December 2026.
97. Federal Deposit Insurance Corporation (2026). *Quarterly
    Banking Profile,* Third Quarter 2026, published
    24 November 2026. (Deposit Insurance Fund US$ 163.5bn;
    reserve ratio 1.50% at 30 September 2026.) Cited via
    secondary reporting (TFTC; The Fault Lines); the QBP
    itself was not read directly this round.
98. U.S. Department of Justice (2025). "Former President of
    Failed Oklahoma Bank Indicted for Bank Fraud." Press
    release, 4 December 2025. (Grand jury indictment
    returned 3 December 2025, 18 counts; case
    5:25-cr-00489-JD, W.D. Okla.)
99. U.S. Department of Justice (2026). "Former President and
    CEO of Failed Oklahoma Bank Pleads Guilty to Bank
    Fraud." Press release, 7 May 2026 — an earlier draft of
    this bibliography dated it 11 May 2026; the DOJ and
    IRS releases are both dated 7 May (corrected round 48).
    (Seibel pleaded guilty to one count of bank fraud on
    6 May 2026; scheme March 2020–September 2024.) The
    date is settled in round 48: an IRS release of
    25 September 2026 states it directly ("Seibel pleaded
    guilty to one count of bank fraud on May 6, 2026"),
    and the 7 May releases both say "pleaded guilty
    yesterday"; the OCC consent order AA-ENF-2026-27
    (11 May 2026) dates the plea 4 May 2026 and is now the
    minority reading.
100. U.S. Department of Justice / Internal Revenue Service
    (2026). "Lindsay man pleads guilty to bank fraud and
    money laundering charges related to failed bank." IRS
    release, 25 September 2026. (Shaun U. Christian
    indicted 7 April 2026; pleaded guilty 24 September
    2026 to conspiracy to commit bank fraud and money
    laundering, with Seibel, on loans in 2021.)
101. U.S. Department of the Treasury, Office of Inspector
    General (2026). *Annual Plan, Fiscal Year 2027.*
    OIG-CA-27-005, October 2026. (In-depth reviews of the
    First National Bank of Lindsay and of Santa Anna
    National Bank in progress, mandated.)
102. KBRA (2026). "California Community Bank Failure Is Sixth
    Closure in 2026." (Nano Banc: two November 2024 cease
    and desist orders against former directors over CARES
    Act COVID-relief fund applications; US$ 75.3m loss in
    2025; Sunwest Bank to buy about US$ 476m of assets.)
    Precise Nano Banc figures (assets US$ 736,172,000;
    deposits US$ 685,846,000; DIF cost US$ 114,106,000 as
    of 30 September 2026, verified directly from the FDIC
    failures dataset in round 48)
    via the FDIC failed-bank data compilation reported
    14 November 2026. Updated round 29: KFI Score E since
    2Q 2025; losses in return on average assets and equity
    since 3Q 2024 except 1Q 2026; negative efficiency
    ratio in 2Q 2026.

## Bibliography — additions, research round 21 (7 Dec 2026)

103. Swiss Financial Market Supervisory Authority FINMA
    (2025). "FINMA to appeal partial decision of the
    Federal Administrative Court concerning AT1." Press
    release, 15 October 2025. (FINMA will contest the
    judgment of 1 October 2025 and appeal to the Federal
    Supreme Court within the 30-day period; the judgment
    is the first of around 360 proceedings and is not
    final; no comment yet on the consequences of the
    annulment.)
104. UBS Group AG (2025). "Court ruling related to
    write-off of Credit Suisse AT1 capital instruments in
    2023." Frequently asked questions, 29 October 2025.
    (UBS intends to appeal; the decision will not be
    enforced while an appeal is pending; the appeal
    process generally takes around a year, subsequent
    proceedings several years; UBS expects no liability
    and has made no provision.)
105. Swiss Federal Supreme Court (2026). Judgment
    2C_565/2025, 5 March 2026. (Records the appeal steps
    in 2C_661/2025 and 2C_662/2025 and dismisses a
    separate appeal over access to case documents as
    inadmissible.) Cited via Ryan O'Connell (2026),
    entry 114 below.
106. Carsted Rosenberg (2026). "The Credit Suisse AT1 Bond
    Controversy Revisited." Updated 25 November 2026.
    Read directly this round. (Fullest current account:
    FAC reasoning in three parts; the four questions for
    the Supreme Court; the three possible outcomes;
    suspensive effect December 2025; no merits decision
    published as of 20 November 2026; bonus case of
    16 September 2026 as a limited signal; Article 27a
    Capital Adequacy Ordinance from 1 January 2025;
    Federal Council shelved AT1 redesign 22 April 2026;
    Lex UBS bill, Council of States 90% CET1 on
    23 September 2026; APRA removing AT1; ECB December
    2025 options; EBA June 2026 assessment; European
    Commission plan of 17 July 2026; India Supreme Court
    15 October 2026 on Yes Bank.)
107. Koller Law (2025). "Credit Suisse AT1 Notes: The
    Federal Administrative Court has Ruled." (Lead case:
    three investors holding USD 6.4m nominal of the
    4.500% notes; 77-page ruling; emergency ordinance
    held unconstitutional; partial decision not yet
    legally binding; remedy phase would be appealable
    again.) Read via search excerpt this round.
108. Chabrier Avocats (2025). "Unlawful write-off of AT1
    capital instruments!" (FAC ruling of 1 October 2025
    a first victory; question of compensation expressly
    left open.) Read via search excerpt this round.
109. Lindemann Law (2026). "Credit Suisse AT1 Bonds: Legal
    Challenges Ahead." (Federal Supreme Court to review;
    suspensive effect granted, bonds remain written down
    without value until a final ruling; final judgment
    not expected immediately.) Read via search excerpt
    this round.
110. Drew & Napier via Reuters (2025). "Japanese investors
    sue Switzerland over Credit Suisse's AT1 write-down."
    4 December 2025. (184 investors filed an ICSID
    arbitration request under the Japan–Switzerland Free
    Trade and Economic Partnership Agreement; firm
    represents around 560 Asian bondholders with total
    claimed losses exceeding US$ 300m; further filings
    expected.) Read via search excerpt this round.
111. Antigua News (2026). "Credit Suisse AT1 arbitration
    moves behind closed doors as Switzerland's paper
    trail stays hidden." 29 August 2026. (*Hiroshi Osumi
    v Swiss Confederation*, ICSID Case No. ARB/26/1;
    Procedural Order No. 2 dated 10 July 2026, published
    27 August 2026, confidentiality regime; request for
    arbitration of 12 December 2025 sought production of
    592 documents cited in the PInC report; Switzerland
    sought security for costs.) Read via search excerpt
    this round.
112. Global Arbitration Review (2026). "Credit Suisse
    claims gather pace." 14 April 2026. (ICSID registered
    a third claim by Japanese investors; six other
    notices of dispute yet to progress to arbitration;
    second claim filed 12 December 2025.) Read via search
    excerpt this round.
113. U.S. Court of Appeals for the Second Circuit (2026).
    *Creditincome Ltd. v Swiss Confederation*,
    No. 25-2733, 16 July 2026. (Affirmed dismissal for
    lack of subject-matter jurisdiction: Switzerland's
    orchestration of the rescue was sovereign, not
    commercial, activity under the FSIA; US$ 372m claim;
    plaintiffs missed the thirty-day Swiss deadline.)
    Read via the Justia report of the judgment and the
    JFC Attorneys analysis this round; the slip opinion
    itself was not read directly. Certiorari window to
    mid-October 2026 — whether a petition was filed was
    not verified this round.
114. Ryan O'Connell (2026). "Credit Suisse Collapse: The
    UBS Rescue and AT1 Write-Down." Published 18 November
    2026. (Appeals filed 13 November 2025 as 2C_661/2025
    and 2C_662/2025; suspensive effect 8 December 2025;
    FAC suspended other cases 22 October 2025; no
    published ruling on the merits or recovery order as
    of 18 November 2026; FAC reproduced the terms of the
    USD 4.500% notes, Regulation S issue USH3698DDD33.)
    Read via search excerpt this round. Note: the
    suspensive-effect day (8 December) differs from the
    10 December given by Century Finance (2026) for the
    UBS appeal; this round records December 2025 only.
115. International Financial Law Review (2026). "Swiss
    Supreme Court dismisses another state liability claim
    after Credit Suisse–UBS merger." (Judgment of
    7 October 2025, Decision 2E_5/2024, published
    2 September 2026: shareholder state-liability claim
    dismissed in full; emergency measures within
    constitutional authority.) Read via search excerpt
    this round.
116. MT Newswires via Webull (2026). "Swiss Top Court
    Supports Government in Bonus Dispute with Former
    Credit Suisse Bankers." 15 October 2026. (Federal
    Supreme Court, 16 September 2026: government right
    to reduce or cancel bonuses of up to 1,000 former
    Credit Suisse employees; overturns a 2025 lower-court
    ruling for 12 employees.) Read via search excerpt
    this round.
117. Expertistan (2026). "Lex UBS: National Council
    decides on 90%." 28 November 2026. (Bill 26.027;
    Council of States 23 September 2026, 29–16 on the
    model, final vote 33–10 with 2 abstentions;
    National Council committee 24 November 2026, 13–12
    for 90% against 80%; full National Council debate
    scheduled Wednesday 16 December 2026; UBS additional
    CET1 about US$ 16bn; government effective shortfall
    about US$ 5bn per Bloomberg, 24 November 2026.)
    Read via search excerpt this round.
118. Opera News (2026). "Who had the power to wipe out
    AT1 bonds at Yes Bank and Credit Suisse?" (India's
    Supreme Court, 15 October 2026, dismissed appeals by
    Yes Bank, the central bank and the government,
    upholding the Bombay High Court's January 2023
    decision to set aside the write-down; Swiss appeals
    still outstanding; no published decision on the
    merits as of 28 November 2026; FAC paragraph 3.9.3:
    annulment alone does not reverse the write-down.)
    Read via search excerpt this round.
119. Century Finance (2026). "Convertible bonds and CoCos:
    how do they work?" (AT1 write-down about CHF 16bn,
    March 2023; FAC ruled the order unlawful 1 October
    2025; FINMA appealed; Supreme Court granted
    suspensive effect to UBS's appeal on 10 December
    2025.) Read via search excerpt this round. See entry
    114 for the conflicting day (8 December) given by
    another secondary source.

## Bibliography — additions, research round 25 (7 Dec 2026)

> Nota: as entradas 120–127, 129–133 desta ronda mudaram para `docs/09-research-log.md`, onde mantêm a numeração original de docs/09.

128. Banco Central do Brasil (2026). Resolução BCB 589,
    23 September 2026 (DOU 25 September 2026), amending
    Resolução BCB 520/2025. (Proof of reserves, custody
    and client-balance reporting to the BCB from
    1 January 2027.) Read via FCM Law and Vault Capital
    summaries this round; the resolution text itself was
    not read directly.

## Bibliography — additions, research round 29 (8 Dec 2026)

144. Federal Deposit Insurance Corporation (2026). Failed
    Bank List, fetched 8 December 2026 (crawl of
    7 December 2026, 11:24 UTC). Latest entry United
    Fidelity Bank, fsb, 27 November 2026, fund 10556;
    Nano Banc fund 10555; no December 2026 closure; the
    seven 2026 failures are fund numbers 10550–10556.
    United Fidelity itself appears as acquirer of First
    City Bank of Florida (16 October 2020).
145. FFIEC Central Data Repository / FDIC BankFind —
    United Fidelity Bank, fsb (RSSD 391575; certificate
    29566), call reports 30 June and 30 September 2026,
    via secondary analyses of the filed data: Rila Fi
    Advisory (LinkedIn, 29 November 2026); Cobalt
    Intelligence newsletter (2026); AInvest (29 November
    2026); RealtyWire (2026). Noncurrent loans US$ 16.7m
    → US$ 2,160.8m (0.49% → 70.63% of loans); nonaccrual
    multifamily loans US$ 121k → US$ 2.14bn; loan-loss
    allowance US$ 81.7m → US$ 6.3m; equity US$ 652.5m →
    US$ 389.7m; CET1 4.74% at 30 September against an 8%
    consent-order minimum; leverage 10.16% and total
    risk-based capital 15.08% at 30 June; about 80% of
    domestic deposits insured. The FDIC financial-data
    index carrying the figures has a build date of
    19 November 2026 (Cobalt Intelligence).
146. HousingWire (2026). "Is United Fidelity Bank failure
    a multifamily canary in a coalmine?" Multifamily 89%
    of the loan book at 30 September; more than 93% of
    loans to Pedcor Homes and Birge & Held; OCC declared
    the bank critically undercapitalized in September,
    amended directive 29 September, closed 59 days
    later; January 2024 OCC evaluation on the niche
    affordable-housing strategy; Morrow Report: United
    Fidelity accounted for 90% of the rise in troubled
    apartment loans at US banks while holding 0.4% of
    such loans.
147. Berkowitz, B. / The Motley Fool (2026). "The U.S.
    Just Experienced Its Largest Bank Failure in 2 Years",
    5 December 2026. First Citizens bought the assets at
    a 44% discount and paid no deposit premium;
    non-performing loans over US$ 2bn in the third-quarter
    call report.
148. Newsfilter.io (2026). Hearing summary, "Oversight of
    Prudential Regulators", 1 December 2026. Hill: the
    US$ 1.8bn DIF loss absorbed by provisions taken in Q3
    and Q4 2026, resulting in higher assessments for
    riskier banks; Foster on real-time regulatory
    dashboards. Secondary summary; the official transcript
    was not yet available this round.
149. The Fault Lines (2026). "The failure none of the
    regulators mentioned", 2 December 2026; The Global
    Banker (2026). "Fed, OCC and FDIC written testimony
    omits the $5.9bn United Fidelity failure",
    2 December 2026. Written statements omit the failure;
    the OCC's Semiannual Risk Perspective, fall 2026,
    said credit risk "remains modest overall" about
    fifteen days before the closure.
150. Orange County Register (2026). "Nano Banc seized, sold
    to Sunwest." CDFPI: deteriorating condition, failure
    to comply with an enforcement order, "multi-year
    pattern of executive mismanagement and regulatory
    violations"; risk-management weaknesses and law
    violations from 2020, repeated unauthorized board
    changes, executive self-dealing; Sunwest bought
    roughly US$ 476m of assets.
151. EcommerceParadise (2026). "OCC: United Fidelity Failed
    on Cash, Not Capital", 3 December 2026. Via American
    Banker: Federal Reserve cease-and-desist order
    against United Fidelity's parent over management
    concerns, June 2024; Chairman French Hill's question
    on how supervisors missed the problems after SVB went
    unanswered directly. Secondary; the American Banker
    piece itself was not read directly.
152. U.S. Senate, Office of Senator Jim Banks (2026).
    Letter to FDIC Chairman Travis Hill, 30 November
    2026. Read directly this round (banks.senate.gov).
    Seven questions: depositor access; uninsured deposits;
    direct deposits; assets kept in receivership;
    assessments; post-failure scam warnings; federally
    subsidised multifamily housing loans. Brokered
    deposits left out of the transaction; answers due
    4 December 2026; no public answer found as of
    8 December 2026.

## Bibliography — additions, research round 33 (8 Dec 2026)

> Nota: as entradas 153–169, 171 desta ronda mudaram para `docs/09-research-log.md`, onde mantêm a numeração original de docs/09.

170. Mazars on Binance (2022). BTC proof-of-reserves
    report, 7 December 2022 (agreed-upon-procedures,
    "not an assurance engagement"); Mazars paused all
    crypto PoR work 16 December 2022. Figures via
    AlgoSys (2026) recalculation: 582,486 BTC held,
    575,742 BTC net customer balances (101.17%),
    597,602 BTC gross liabilities (97.47%).

## Bibliography — additions, research round 37 (8 Dec 2026)

180. Federal Deposit Insurance Corporation (2026).
    Failed Bank List, fetched directly 8 December
    2026 (page crawl 7 December 2026, 11:24 UTC —
    the same crawl round 29 used): latest entry
    still United Fidelity Bank, fsb, 27 November
    2026, fund 10556; no December 2026 closure; the
    2026 count stands at seven. Confirmed by
    independent compilations dated 8 December 2026:
    ismymoneyinsured.com (FDIC failed bank list);
    567business.com, "US bank failures hit 7 this
    year, the most since 2017", 2 December 2026
    (DIF US$ 163.5bn, reserve ratio 1.50% at
    30 September 2026, via the FDIC Quarterly
    Banking Profile published 24 November 2026).
181. Federal Deposit Insurance Corporation (2026).
    BankFind API, financials endpoint, certificate
    29566 (United Fidelity Bank, fsb), read directly
    8 December 2026 (index `risview_20261119164126`,
    build 19 November 2026, no key required):
    30 June 2026 — assets US$ 6,493,323k, deposits
    US$ 5,622,418k, equity US$ 652,530k, noncurrent
    loans US$ 16,691k, net income −US$ 2,790k
    year-to-date; 30 September 2026 — assets
    US$ 5,915,451k, deposits US$ 5,369,687k, equity
    US$ 389,667k, noncurrent loans US$ 2,160,796k,
    net charge-offs US$ 362,593k year-to-date, net
    income −US$ 249,641k year-to-date. The
    financials view used returned no allowance field
    (`ALLL`/`ACL` absent); the allowance figures
    (US$ 81.7m → US$ 6.3m) remain secondary-sourced.
182. U.S. Senate Committee on Banking, Housing, and
    Urban Affairs (2026). "Following Largest Bank
    Failure in Over Two Years and a Staggering Loss
    to the Deposit Insurance Fund, Warren Presses
    Banking Regulators for Answers", 2 December
    2026, read directly this round
    (banking.senate.gov). Four letters (Treasury
    OIG, FDIC, OCC, Fed): Treasury OIG asked to
    evaluate whether the OCC's staffing reduction of
    more than 30% and supervision-weakening efforts
    contributed to the failure, described as the
    largest failure of an OCC-supervised bank since
    2009; material loss reviews requested. VitalLaw
    (2026) summary: FDIC items due 18 December
    2026 — all bids with the least-cost test
    analysis, the Bank Merger Act approval order, and
    rescission of the assessment-reduction
    provisions; the Fed letter notes the three
    holding companies under a consent order since
    2024.
183. PYMNTS (2026). "Lawmakers Grill Bank Regulators
    Over United Fidelity Failure", December 2026.
    1 December 2026 hearing, "Oversight of
    Prudential Regulators": Gould — the September
    call report had not shown the bank critically
    undercapitalized; the closure was forced by its
    inability to meet daily obligations; Hill — DIF
    losses would be significant because asset
    quality was very poor, heavily tied to related
    interests of the parent company; Foster on
    real-time regulatory dashboards. Hearing
    Highlights (hearinghighlights.com) carries an
    unofficial timestamped transcript of the same
    hearing; the official transcript was still not
    published as of 8 December 2026.
184. Bank Policy Institute (2026). "6 Takeaways from
    the Prudential Regulators Hearing", 1 December
    2026. Vice Chair Bowman: the Federal Reserve
    expects to finalise the revised Basel III capital
    framework before the end of the year.
185. Cobalt Intelligence newsletter (2026). "OCC
    closes $5.9B United Fidelity Bank." Full
    30 June → 30 September 2026 table from the
    filed data: noncurrent loans US$ 16.7m →
    US$ 2,160.8m (0.49% → 70.63% of loans);
    allowance US$ 81.7m → US$ 6.3m; equity
    US$ 652.5m → US$ 389.7m; tier 1 leverage
    10.16% → 5.82%; brokered deposits
    US$ 1,153.5m → US$ 1,006.5m; net charge-offs
    US$ 362.6m, provision US$ 319.0m, net loss
    US$ 249.6m year-to-date. Notes the allowance
    fall exceeds provision less charge-offs, with
    no explanation in the filings.
186. economonitor.com (2026). "United Fidelity Bank,
    fsb" profile, from FDIC Call Reports, checked
    8 December 2026: Q2 2026 assets US$ 6.5bn,
    deposits US$ 5.6bn, CET1 11.08%, uninsured
    deposits about US$ 969.4m (18.30% of domestic
    deposits), net interest margin −0.46%,
    efficiency ratio 127.86%, return on equity
    −0.86%.
187. bankvaluehunter.com (2026). "Bank Failures in
    2025" (compilation of FDIC BankFind data):
    Pulaski Savings Bank — US$ 49.5m assets,
    US$ 42.7m deposits, US$ 31.9m FDIC estimated
    loss as of 31 July 2026.
188. Federal Deposit Insurance Corporation, Office of
    Inspector General (2026). *Semiannual Report to
    the Congress, October 1, 2025 – March 31,
    2026* (oversight.gov): the Pulaski Savings Bank
    failed bank review (2 June 2025, US$ 28.449m,
    62% of US$ 45,919,248 in assets) was followed by
    an in-depth review completed in this period;
    cause — impaired capital from at least
    US$ 20.7m of deposit liabilities unaccounted for
    in the core system. Council of Inspectors
    General on Financial Oversight (2026), *2026
    Annual Report* (July 2026), same figures.

## Bibliography — additions, research round 48 (8 Dec 2026)

213. Federal Deposit Insurance Corporation (2026).
    BankFind API, failures endpoint, full-column CSV
    fetch, 8 December 2026: index
    `failures_1796671769087` (built 7 December 2026,
    19:29 UTC), ending the staleness noted 29 November
    2026 (data then stopped at 17 July 2026); 7 failures
    in 2026; COST / COSTMOSTRECENTASOF as of
    30 September 2026 for the six costed failures —
    US$ 18,598,139 (Metropolitan Capital), US$ 97,284,000
    (West Georgia), US$ 1,194,000 (Kentland),
    US$ 5,671,000 (Small Business Bank), US$ 5,445,000
    (Tioga-Franklin), US$ 114,106,000 (Nano Banc);
    United Fidelity COST blank; QBFASSET total
    US$ 7,363,723k; QBFDEP total US$ 6,703,105k.
214. Federal Deposit Insurance Corporation (2026).
    BankFind API, financials endpoint, full-column CSV
    fetch, 8 December 2026: certificate 29566 (United
    Fidelity Bank, fsb), REPDTE 20260930 and 20260630 —
    DEPUNINS US$ 1,078,206k at 30 September 2026
    (US$ 969,398k at 30 June); NTLNLS US$ 362,593k at
    30 September (US$ 139k at 30 June); LNLSNET
    US$ 3,053,067k; NCLNLSR 70.628% at 30 September
    (0.486% at 30 June); the dataset has no ALLL/ACL/PROV
    column — the allowance figures remain
    secondary-sourced.
215. Office of the Comptroller of the Currency (2026).
    First Amended Prompt Corrective Action Directive,
    United Fidelity Bank, F.S.B., AA-ENF-2026-42A,
    29 September 2026 (occ.gov): bank classified
    critically undercapitalized (12 U.S.C. § 1831o;
    12 C.F.R. Part 6); prior PCA directive
    17 September 2026; consent order 31 October 2023;
    capital restoration plan and sale-of-shares plan due
    4 October 2026; total deposits capped at the
    17 September level; "troubled condition".
216. Warren, E. (2026). Letter to Comptroller of the
    Currency Jonathan Gould re United Fidelity Bank,
    2 December 2026, read directly this round
    (banking.senate.gov): the bank had been operating
    under an OCC consent order for safety and soundness
    deficiencies since 2023 (fn 7, citing OCC, "OCC
    Announces Enforcement Actions for November 2023",
    NR-2023-126, 16 November 2023); examination reports
    and internal communications due 18 December 2026.
217. Warren, E. (2026). Letter to Federal Reserve Vice
    Chair for Supervision Michelle Bowman re United
    Fidelity Bank, 2 December 2026, read directly this
    round (banking.senate.gov): the three holding
    companies — Pedcor Financial LLC, Pedcor Financial
    Bancorp, Fidelity Federal Bancorp — under a Fed
    consent order since 2024 (fn 6, Fed press release,
    25 June 2024); planned cut of about 30% to the Fed's
    bank supervision unit (fn 2, Reuters, 30 October
    2025); records due 18 December 2026.
218. Credit and Collection News (2026). "Warren wants
    OCC, FDIC, Fed to answer for Indiana bank failure",
    December 2026; BeInsure (2026). "Senator Elizabeth
    Warren probes $1.83 bn United Fidelity Bank failure",
    December 2026: OCC workforce 3,614 (January 2025)
    to 2,528 (end September 2026) per Office of Personnel
    Management data — a reduction of about 30%.
219. Internal Revenue Service (2026). "Lindsay man
    pleads guilty to bank fraud and money laundering
    charges related to failed bank", press release,
    25 September 2026 (irs.gov): "Seibel pleaded guilty
    to one count of bank fraud on May 6, 2026" — settles
    the plea date (see entry 99). U.S. Department of
    Justice, Office of Public Affairs (2026). "Former
    President and CEO of Failed Oklahoma Bank Pleads
    Guilty to Bank Fraud", press release, 7 May 2026
    (justice.gov): "pleaded guilty yesterday".
220. Congressional Record Daily Digest (2026).
    1 December 2026 (govinfo.gov): House Financial
    Services Committee hearing "Oversight of Prudential
    Regulators" held; testimony from Michelle Bowman,
    Jonathan Gould, John Crews and Travis Hill. Lexology
    (2026). "FRB, FDIC, OCC and NCUA testify at
    congressional oversight hearing", 3 December 2026:
    Bowman — revised Basel III capital requirements
    expected to be finalised before year-end; GSIB
    surcharge framework revisions shortly. Official
    transcript still not published as of the evening of
    8 December 2026.
221. MPA Magazine (2026). "United Fidelity Bank failure
    shows how fast multifamily risk can turn",
    30 November 2026: about US$ 2.72bn of US$ 3.06bn in
    loans in multifamily residential at 30 September
    2026 (BankRegData compilation of call reports);
    US$ 2.14bn of apartment loans nonaccrual. Secondary;
    the loan-book total is corroborated directly by the
    BankFind financials data (entry 214).
222. Cranes Financial News (2026). "United Fidelity Bank
    Failure: OCC Closes Evansville Lender, First Citizens
    Takes Deposits", November 2026: the 31 October 2023
    consent order set an 8% common equity tier 1 minimum
    and a 9% leverage ratio and required a
    concentration-risk programme covering commercial real
    estate lending including multifamily affordable
    housing; PCA directive 17 September 2026, first
    amended directive 29 September 2026.

## Bibliography — additions, research round 58 (9 Dec 2026)

249. Federal Deposit Insurance Corporation (2026),
    BankFind API, failures endpoint — full-column CSV
    fetch, read directly 9 December 2026, morning
    America/Sao_Paulo (round 58): index unchanged
    since round 48 (`failures_1796671769087`,
    built 7 December 2026, 19:29 UTC); 7 failures
    in 2026 with identical figures to round 48 —
    costs US$ 18,598,139 (Metropolitan Capital),
    US$ 97,284,000 (West Georgia), US$ 1,194,000
    (Kentland), US$ 5,671,000 (Small Business Bank),
    US$ 5,445,000 (Tioga-Franklin), US$ 114,106,000
    (Nano Banc), all as of 30 September 2026;
    United Fidelity COST blank; quarter-before-
    failure assets US$ 7,363,723k, deposits
    US$ 6,703,105k.
250. Federal Deposit Insurance Corporation (2026),
    Failed Bank List — fetched directly 9 December
    2026, morning America/Sao_Paulo (round 58):
    latest entry still United Fidelity Bank, fsb,
    27 November 2026, fund 10556; Nano Banc fund
    10555; no December 2026 closure; no closure
    on Friday 4 December 2026; next Friday closing
    date, 11 December, not yet reached.
251. California Department of Financial Protection
    and Innovation (2026), "California Seizes Nano
    Banc, Ending Years-Long Struggles Culminating
    in Significant Financial Loss", press release,
    26 September 2026 (dfpi.ca.gov), read via
    search this round: March 2026 order after a net
    loss of roughly US$ 75.3m — raise and maintain
    at least 9.5% tangible shareholders' equity,
    or voluntarily liquidate, sell or merge; equity
    fell below the 3% statutory minimum; assets
    roughly US$ 690m; Sunwest assumed all deposits
    including uninsured. Possession-order balance
    sheet, 22 September 2026 — tangible equity
    about US$ 5.644m, 0.82% of assets — as reported
    by Daily Hodl (27 September 2026) and
    RiskTemplate (26 September 2026), in agreement;
    secondary, from the order.
252. Federal Deposit Insurance Corporation (2026),
    BankFind API, financials endpoint — CSV fetch,
    read directly 9 December 2026 (round 58):
    Nano Banc, certificate 58590, REPDTE
    20251231: NETINC −US$ 75,316k, equity
    US$ 41,534k, assets US$ 875,372k — the
    US$ 75.3m 2025 loss is now primary-sourced.
253. Federal Deposit Insurance Corporation, Office
    of Inspector General (2026), "FDIC's Valuation
    Process for Large Regional Bank Resolutions"
    (fdicoig.gov), read via search this round:
    for SVB, Signature and First Republic the FDIC
    did not consistently adhere to its valuation
    policies — no required reconciliations of bank
    financial data, no separate valuation of a
    specialised asset, no full asset valuation
    reviews for Signature and Silicon Valley Bank,
    no conformance to resolution guidance for First
    Republic; models gave incomparable or
    unreliable information; five recommendations,
    all concurred with, corrective actions due by
    30 September 2027.
254. Hill, T., Chairman, FDIC (2026), written
    testimony, "Oversight of Prudential Regulators",
    House Committee on Financial Services,
    1 December 2026 — least-cost *de minimis*
    proposal (three failures since 2023 left
    uninsured depositors with losses; gap between
    least-cost resolutions and lowest all-deposit
    bids about US$ 5.5m combined) and GENIUS Act
    §11(g) gap (DIF must not fund resolution of an
    uninsured stablecoin-issuing national bank),
    as reported by American Banker, FinanceFeeds
    and Morning Interest, 1–2 December 2026; the
    govdelivery copy of the statement returned only
    its introduction on direct fetch, so the
    US$ 5.5m figure is the Chairman's as reported,
    not re-derived here. Same testimony, via
    FinanceFeeds / DC Forecasts: 19 deposit
    insurance applications approved in 2026, the
    most since before the financial crisis,
    including 11 traditional community banks.
255. House Financial Services Committee hearing,
    "Oversight of Prudential Regulators",
    1 December 2026 — official transcript still
    unpublished as of the morning of 9 December
    2026 (re-checked round 58); unofficial
    transcripts: hearinghighlights.com (timestamped)
    and ScribeHawk (AI-generated transcript of the
    NTD broadcast, 27,394 words); Congressional
    Record Daily Digest, 1 December 2026
    (govinfo.gov), records the hearing and the
    four witnesses. Gould's daily-obligations
    statement and the emergency financing from the
    OCC, the Federal Home Loan Bank of St. Louis
    and the Federal Reserve Bank of St. Louis are
    reported convergently by Housing Finance,
    Taslos and BankInfoBook (December 2026).
256. Seibel sentencing — re-checked 9 December 2026
    (round 58): no sentencing date set; latest
    reporting (GC News Star, November 2026) still
    says "a sentencing date has not yet been set".
    Treasury OIG in-depth reviews of Lindsay and
    Santa Anna: still unpublished as of 9 December
    2026 — oversight.gov lists only the limited
    reviews OIG-25-024 (27 March 2025) and
    OIG-26-023 (11 March 2026); the Lindsay limited
    review anticipated the in-depth review's
    completion no later than December 2025
    (The Oklahoma Post, 19 December 2025, reading
    the memo); secondary coverage (BotMinds, 2026)
    puts the Santa Anna in-depth review due by
    December 2026.
257. Banks, J., U.S. Senate (2026), letter to FDIC
    Chairman Travis Hill, 30 November 2026 —
    re-checked 9 December 2026 (round 58): no
    public FDIC answer found, five days past the
    4 December deadline; the senator's office
    posted on 3 December 2026 that it was demanding
    answers (Ft Wayne Times, December 2026).
    Warren letters (2 December 2026): items due
    18 December 2026, not yet due at this round.

## Bibliography — additions, research round 68 (9 Dec 2026)

278. Federal Deposit Insurance Corporation (2026),
    BankFind API, failures endpoint — full-column CSV
    fetch and JSON meta, read directly 9 December 2026,
    evening America/Sao_Paulo (round 68): index
    `failures_1796671769087`, create timestamp
    2026-12-07T19:29:29Z — unchanged since rounds 48
    and 58; 7 failures in 2026 with figures identical to
    rounds 48 and 58 — costs US$ 18,598,139
    (Metropolitan Capital), US$ 97,284,000 (West
    Georgia), US$ 1,194,000 (Kentland), US$ 5,671,000
    (Small Business Bank), US$ 5,445,000 (Tioga-
    Franklin), US$ 114,106,000 (Nano Banc), all as of
    30 September 2026; United Fidelity COST blank,
    twelve days after closure; quarter-before-failure
    assets US$ 7,363,723k, deposits US$ 6,703,105k.
    Copy of the fetch saved as
    `failures_2026_round68.csv` (byte-identical to the
    round-58 copy).
279. Hill, T., Chairman, FDIC (2026), written testimony,
    "Oversight of Prudential Regulators", House
    Committee on Financial Services, 1 December 2026 —
    read directly on fdic.gov in round 68 (full text;
    the govdelivery copy had returned only the
    introduction in round 58): "Least Cost Test" section
    verifies the ~US$ 5.5m combined gap in the primary
    text ("approximately $5.5 million, about 1/20th of
    1% of the estimated cost of covering uninsured
    deposits at Silicon Valley Bank, and less than
    1/200th of 1% of the net worth of the DIF") and the
    *de minimis* proposal; GENIUS Act §11(g) passage
    verified in the primary text (DIF must not fund
    resolution of an uninsured stablecoin-issuing
    national bank); 19 deposit insurance applications
    approved in 2026, the most since before the financial
    crisis, including 11 traditional community banks,
    verified in the primary text; "Review of 2023 Bank
    Failures" section — independent third-party
    comprehensive review of the SVB, Signature and First
    Republic resolutions engaged, and a staff study of
    deposit flows at the three banks released earlier in
    2026.
280. Banks, J., U.S. Senate (2026), letter to FDIC
    Chairman Travis Hill, 30 November 2026 —
    re-checked 9 December 2026, evening (round 68): no
    public FDIC answer found, five days past the
    4 December deadline; the senator's press page still
    carries only the letter itself.
281. House Financial Services Committee hearing,
    "Oversight of Prudential Regulators",
    1 December 2026 — official transcript still
    unpublished as of the evening of 9 December 2026
    (re-checked round 68); unofficial transcripts:
    hearinghighlights.com (timestamped) and ScribeHawk
    (AI-generated transcript of the NTD broadcast).
    Hill's full written statement is now on fdic.gov
    and financialservices.house.gov (see 279).
282. Warren, E., U.S. Senate (2026), letters of
    2 December 2026 to the Treasury OIG, FDIC, OCC and
    Federal Reserve — new details, read via search in
    round 68 (Financial Regulation News; Credit and
    Collection News; cdbanks.org; The Daily BS, 7
    December 2026): Warren asked the Treasury OIG to
    conduct a material loss review of the United
    Fidelity failure on the OCC staffing question; the
    OCC workforce fell from 3,614 (January 2025) to
    2,528 (end September 2026), about 30%; the Federal
    Reserve had issued enforcement actions against the
    bank's three holding companies in 2024; the bank
    posted a US$ 246.9m loss in the third quarter of
    2026; the OCC had flagged problems with the bank's
    lending standards and management of interest-rate
    and liquidity risk in 2023 and issued a corrective
    directive in September 2026; the FDIC items (bids
    with least-cost test analysis, Bank Merger Act
    approval order, assessment-proposal rescission) are
    due 18 December 2026 — not yet due at round 68,
    nothing published early.
283. United Fidelity Bank, fsb — third-quarter 2026
    loss: US$ 246.9m (The Daily BS, 7 December 2026,
    from the call report), consistent with the
    BankFind-verified year-to-date net income of
    −US$ 249,641k at 30 September 2026 against
    −US$ 2,790k at 30 June 2026 (round 37). First
    Citizens deal: no deposit premium (First Citizens
    release, via secondary coverage).
284. Seibel sentencing — re-checked 9 December 2026,
    evening (round 68): no sentencing date set; the IRS
    release of 7 May 2026 still says "A sentencing date
    has not yet been set"; latest reporting (GC News
    Star, November 2026) says the same. Treasury OIG
    in-depth reviews of Lindsay and Santa Anna: still
    unpublished as of the evening of 9 December 2026
    (re-checked round 68); secondary coverage of
    26 November 2026 (Zavient) confirms both in-depth
    reviews are still open; the Santa Anna in-depth
    review is due by December 2026 (OIG-26-023) and the
    Lindsay one is about a year past the December 2025
    completion its own limited review anticipated.
285. Federal Deposit Insurance Corporation, Office of
    Inspector General (2026), failed bank reviews —
    re-checked 9 December 2026, evening (round 68): no
    Nano Banc review published; the latest in-depth
    review remains Pulaski Savings Bank, EVAL-26-01.
286. Federal Deposit Insurance Corporation (2026),
    Quarterly Banking Profile, Q3 2026 — problem banks
    39 in the third quarter of 2026, the fewest since
    2022, and industry net income US$ 84.8bn in the
    quarter; via Travis Valuation (secondary), read via
    search in round 68.
287. Federal Deposit Insurance Corporation (2026),
    Failed Bank List — secondary compilations retrieved
    8 December 2026 confirm 7 failures in 2026, latest
    United Fidelity Bank, fsb, 27 November 2026
    (brandcomparisons.org; ismymoneyinsured.com, which
    checks the FDIC lists every Friday night US time).
288. Gould, J., Comptroller of the Currency (2026),
    testimony, House Financial Services Committee,
    1 December 2026 — as reported convergently by
    ecommerceparadise.com and The Daily BS (December
    2026): United Fidelity "failed on cash, not
    capital"; the September call report did not show
    the bank as critically undercapitalized; the closure
    came from the bank's inability to meet its daily
    obligations; emergency financing was arranged with
    the Federal Reserve Bank of St. Louis and the
    Federal Home Loan Bank of St. Louis.

## Bibliography — additions, research round 78 (10 Dec 2026)

314. Federal Deposit Insurance Corporation (2026), BankFind
    API, failures endpoint — full-column CSV fetch and
    JSON meta, read directly this round
    (`api.fdic.gov/banks/failures`,
    `format=csv&download=true&limit=10000&filters=
    FAILYR:2026`, plus `format=json&limit=1`): index
    `failures_1796671769087`, create timestamp
    2026-12-07T19:29:29Z — the same index rounds 48, 58
    and 68 used; byte-identical CSV for the fourth time.
    7 failures in 2026; COST / COSTMOSTRECENTASOF as of
    30 September 2026 for the six costed failures;
    United Fidelity COST still blank, thirteen days
    after the closure. Method note: the old endpoint
    (`banks.data.fdic.gov/api/failures`) now
    301-redirects to `api.fdic.gov/banks/failures`.
    Copy of the fetch saved as
    `failures_2026_round78.csv` in `docs/research/`.
315. American Bankers Association, ABA Banking Journal
    (2026). "Treasury inspector general to review role
    of OCC staff cuts, policies in recent bank failure",
    9 December 2026, 12:58 UTC — read directly this
    round (bankingjournal.aba.com): the Treasury OIG
    agreed to look into whether OCC staff cuts and
    deregulatory policies contributed to the United
    Fidelity failure, from a letter obtained by Politico
    Pro; the OIG is obliged to conduct a material review
    of any DIF loss above US$ 50m; Warren: pleased the
    OIG "has agreed to review whether Comptroller
    Gould's severe staff cuts, deregulation, and rollback
    of supervision and enforcement contributed to the
    failure of United Fidelity Bank"; ABA puts the OCC
    workforce cut at "roughly 25%".
316. Banks, J., U.S. Senate (2026), letter to FDIC
    Chairman Travis Hill, 30 November 2026 — press page
    re-checked this round by direct fetch (10 December
    2026, 05:38 UTC): still carries only the letter
    itself; no FDIC answer published, six days past the
    4 December deadline.
317. House Financial Services Committee hearing,
    "Oversight of Prudential Regulators", 1 December
    2026 — transcript status re-checked this round:
    no official transcript published as of the morning
    of 10 December 2026. Unofficial transcripts exist:
    hearinghighlights.com (timestamped) and ScribeHawk
    (AI-generated transcript of the NTD broadcast, 2
    December 2026, 27,394 words), which records the
    chair's instruction that witnesses respond to
    questions for the record no later than 1 January
    2027. Bank Policy Institute, "6 Takeaways from the
    Prudential Regulators Hearing", 1 December 2026
    (already cited in §9.9.4 via round 29).
318. Senate Committee on the Judiciary, Office of Senator
    Chuck Grassley (2026). "Grassley Raises Questions
    Over UBS Bank's U.S. Charter Amid Ongoing
    Investigation of Nazi-Linked Accounts", press
    release, 2 December 2026 — read via search:
    Grassley asked Treasury Secretary Bessent, OCC
    Comptroller Gould and Deputy Inspector General
    Sciurba to investigate the UBS charter; Treasury
    OIG confirmed it is initiating a review of the
    OCC's National Bank Chartering Process; Grassley
    seeking a Treasury response by the end of the week;
    FinCEN assessed a US$ 125m civil money penalty —
    the largest in history — against UBS Financial
    Services Inc. for recidivist, willful Bank Secrecy
    Act violations.
319. New York Post (2026). "Treasury probes UBS bank
    charter after alleged obstruction of probe into
    Nazi-linked accounts", 2 December 2026 — read via
    search: Assistant Inspector General for Audit
    Pauletta Battle wrote to Grassley on Tuesday
    (1 December) confirming the OIG was "initiating a
    review of the Office of the Comptroller of the
    Currency's (OCC) National Bank Chartering Process";
    scope covers the chartering process including
    conversions and continuing oversight during calendar
    years 2025 and 2026; UBS accused of withholding
    tens of thousands of records about Credit Suisse's
    Nazi ties.
320. Wall Street Journal (2026). "Senate Committee Heaps
    Pressure on UBS Over Nazi Accounts", ~4 December
    2026 — read via search: Grassley's 20 November
    letter to Secretary Bessent; February 2026 hearing;
    final report by the outside investigator (Barofsky)
    on Credit Suisse's activities due in 2027; the
    congressional probe covers only Credit Suisse,
    acquired by UBS in 2023; UBS received the national
    charter in March 2026.
321. PYMNTS (2026). "UBS Rejects Sen. Chuck Grassley's
    Claims as He Seeks Bank Charter Review", 2 December
    2026 — read via search: UBS spokesperson rejects
    any suggestion the bank failed to cooperate or
    withheld information during its national bank
    application; witnesses testified under oath at the
    February 2026 hearing; extensive responses to
    hundreds of questions for the record; OIG memorandum
    quoted — review initiated in response to a
    congressional request, report planned for September
    2027; objective: assess whether the OCC's process
    for granting national bank charters is consistent
    with applicable laws, regulations, policies and
    procedures.
322. Particle (2026). "Treasury Watchdog Opens Review of
    OCC's UBS Bank Charter", 2 December 2026, 16:26 UTC
    — read directly this round: OIG confirmed on
    Tuesday it is initiating the review; UBS received
    its US national bank charter in March 2026; US$ 20m
    FINRA penalty and US$ 125m Treasury action in
    August 2026; Barofsky appointed independent
    investigator into Credit Suisse's wartime dealings.
323. Seibel sentencing — re-checked 10 December 2026,
    no sentencing date set: IRS release of 7 May 2026
    still says "A sentencing date has not yet been
    set"; latest reporting (GC News Star, November
    2026) says the same. (Shaun U. Christian's guilty
    plea of 24 September 2026 already recorded in
    §9.9.3.)
324. Federal Deposit Insurance Corporation, Office of
    Inspector General — failed bank reviews re-checked
    10 December 2026: no Nano Banc review published;
    the latest in-depth review remains Pulaski Savings
    Bank, EVAL-26-01.
325. Treasury OIG in-depth reviews of Lindsay and Santa
    Anna — re-checked 10 December 2026: still
    unpublished; only the limited reviews are listed —
    OIG-25-024 (Lindsay, 27 March 2025) and OIG-26-023
    (Santa Anna, 11 March 2026); Santa Anna's in-depth
    review is due by December 2026.
326. Credit Suisse AT1 litigation — re-checked
    10 December 2026: no decision on the merits of the
    lead appeals published as of 20 November 2026
    (Carsted Rosenberg, "The Credit Suisse AT1 Bond
    Controversy Revisited"; Ryan O'Connell, "Credit
    Suisse Collapse: The UBS Rescue and AT1
    Write-Down", 18 November 2026). The 16 September
    2026 bonus ruling is already recorded in §9.9.2.
327. Cybiont Capital (2026). "Better-Informed Offsite
    Monitoring Will Improve the Outcomes of Onsite
    Exams", 5 December 2026 — read via search:
    sixteen banks have failed since March 2023, with
    the examiner-missed issue for each; Representative
    Bill Foster's discussion draft of the Real-Time
    Regulatory Study Act of 2026 (House Legislative
    Counsel, 2 November 2026). The sixteen-bank count
    is already in §9.9; Foster's call for real-time
    supervisory data is already recorded there — this
    entry records the draft itself and the independent
    count.
328. BrandComparisons (2026). "Irvine's Nano Banc left
    the FDIC a $114 million loss when it failed",
    8 December 2026 — read via search: Nano Banc's
    US$ 114.1m estimate (30 September 2026) is 15.5%
    of the US$ 736.2m in reported assets; the most
    expensive of the six costed 2026 failures; the
    figures are the FDIC's own records, already in
    §9.9 — this entry records the independent
    compilation and the 15.5% loss rate.

## Bibliography — additions, research round 88 (10 Dec 2026)

329. Federal Deposit Insurance Corporation (2026), BankFind
    API, failures endpoint — full-column CSV fetch and
    JSON meta, read directly this round
    (`api.fdic.gov/banks/failures`,
    `format=csv&download=true&limit=10000&filters=
    FAILYR:2026`, plus `format=json&limit=1`): index
    `failures_1796671769087`, create timestamp
    2026-12-07T19:29:29Z — the same index rounds 48, 58,
    68 and 78 used; byte-identical CSV for the fifth time.
    7 failures in 2026; COST / COSTMOSTRECENTASOF as of
    30 September 2026 for the six costed failures;
    United Fidelity COST still blank, thirteen days
    after the closure. Copy of the fetch saved as
    `failures_2026_round88.csv` in `docs/research/`
    (byte-identical to the round-58, round-68 and
    round-78 copies).
330. Kingsley, T. (2026). "A Healthy Banking System Must
    Allow Banks to Fail." American Action Forum, Insight,
    4 December 2026 — read directly this round
    (americanactionforum.org; press release same day):
    United Fidelity's collapse reflects concentrated
    multifamily exposure, affiliated business interests,
    deteriorating asset quality and deficient risk
    management, not generalised weakness; policymakers
    should resist additional regulation or expanded
    guarantees; effective supervision, market discipline
    and a resolution framework that allows banks to fail
    are the priorities; the FDIC's least-cost
    requirement, prompt corrective action and statutory
    deposit-insurance limits should not be weakened;
    Congress and regulators should examine supervisory
    effectiveness, affiliated-party exposures and
    concentration, and whether earlier intervention could
    have reduced DIF losses. Also the qualification this
    round adds to §9.9.3: the US$ 2.14bn in loans moved
    to nonaccrual cash-basis accounting, so interest
    income could still be recognised on cash receipt and
    the loans had been current before reclassification;
    and Gould's description of the emergency financing
    as discount-window, lender-of-last-resort financing.
331. FinAi News (2026). "Risk management lesson from United
    Fidelity Bank collapse", 1 December 2026, 23:53 UTC
    — read directly this round (finainext.substack.com):
    Prescott Ford, principal at SolomonEdwards and former
    OCC examiner — "the first lever is better risk
    management inside the bank, not more supervision";
    regulators flagged concerns in consent orders from
    October 2023 but the bank did not take decisive steps
    to remedy them; Carissa Robb, managing partner at
    SolomonEdwards — "regulators did their job in
    pointing out the risk, but the bank was too slow to
    act"; supervisors could use AI to monitor call-report
    data, funding mix, loan performance and concentration
    trends across thousands of institutions and flag
    deterioration between exams. First Citizens' conversion
    of United Fidelity to its own systems to take place
    later (First Citizens spokesperson).
332. U.S. Senate, Office of Senator Jim Banks (2026).
    Letter to FDIC Chairman Travis Hill, 30 November
    2026 — press page re-checked by direct fetch this
    round (banks.senate.gov, midday 10 December 2026):
    still carries only the letter itself; no FDIC answer
    published, six days past the 4 December deadline.
333. House Financial Services Committee hearing,
    "Oversight of Prudential Regulators", 1 December
    2026 — transcript status re-checked this round: no
    official transcript published as of midday
    10 December 2026; written statements are published
    (financialservices.house.gov, fdic.gov); unofficial
    transcripts remain hearinghighlights.com and
    ScribeHawk. PYMNTS, "Lawmakers Grill Bank
    Regulators Over United Fidelity Failure",
    1 December 2026 (already entry 183): Representative
    Frank Lucas asked about encouraging bank formation in
    rural communities; Gould answered on the OCC's
    applications process; Bowman said new banks have not
    been opening to replace institutions lost to mergers.
334. FDIC OIG failed bank reviews and Treasury OIG
    in-depth reviews — re-checked this round by search
    (no new publication found): no Nano Banc review
    published as of midday 10 December 2026; the latest
    FDIC OIG in-depth review remains Pulaski Savings
    Bank, EVAL-26-01; the Treasury OIG in-depth reviews
    of Lindsay and Santa Anna remain unpublished as of
    midday 10 December 2026 (Santa Anna's is due by
    December 2026; the month is not over). The Treasury
    OIG FY 2027 Annual Plan (OIG-CA-27-005, October
    2026), listing both in-depth reviews as in progress,
    is already recorded in §9.9.3.

## Bibliography — additions, research round 98 (10 Dec 2026)

335. Federal Deposit Insurance Corporation (2026), BankFind
    API, failures endpoint — full-column CSV fetch and JSON
    meta, read directly this round (`api.fdic.gov/banks/
    failures`, `format=csv&download=true&limit=10000&filters=
    FAILYR:2026`, plus `format=json&limit=1`): index
    `failures_1796671769087`, create timestamp
    2026-12-07T19:29:29Z — the same index rounds 48, 58, 68,
    78 and 88 used. 7 failures in 2026; COST /
    COSTMOSTRECENTASOF as of 30 September 2026 for the six
    costed failures — Metropolitan Capital US$ 18,598,139;
    West Georgia US$ 97,284,000; Kentland US$ 1,194,000;
    Small Business Bank US$ 5,671,000; Tioga-Franklin
    US$ 5,445,000; Nano Banc US$ 114,106,000; United
    Fidelity COST blank; QBFASSET total US$ 7,363,723k;
    QBFDEP total US$ 6,703,105k. Byte-identical to rounds
    48, 58, 68, 78 and 88 in every figure — the sixth
    byte-identical fetch. Copy saved as
    `failures_2026_round98.csv` in `docs/research/`
    (md5-identical to the round-88 copy).
336. U.S. Senate, Office of Senator Jim Banks (2026).
    Letter to FDIC Chairman Travis Hill, 30 November
    2026 — press page re-checked by direct fetch this
    round (banks.senate.gov, evening 10 December 2026):
    still carries only the letter itself; no FDIC answer
    published, six days past the 4 December deadline.
337. The Global Banker (2026), "Fed, OCC and FDIC written
    testimony omits the $5.9bn United Fidelity failure",
    2 December 2026 — read directly this round
    (theglobalbanker.com): none of the three regulators'
    written statements to the 1 December 2026 hearing
    mentions United Fidelity; the OCC's Semiannual Risk
    Perspective of 12 November 2026 called credit risk
    "modest overall", fifteen days before the closure;
    First Citizens assumed roughly US$ 4.5bn of US$ 5.4bn
    in deposits, leaving about US$ 0.9bn in brokered
    deposits outside the transaction; the FDIC's statement
    restated its proposal to lower deposit-insurance
    assessment rates after the estimated US$ 1.83bn hit;
    DIF reserve ratio 1.50% at 30 September 2026 against
    the 2% long-term goal; United Fidelity's US$ 5.9bn of
    assets about 4.1 times the other six 2026 failures
    combined.
338. Panucci, Severo e Nebias Advogados — PSNA (2026),
    "BMP liquidation: what changes for fintechs, FIDCs
    and…", 4 December 2026 (updated 7 December) — read
    directly this round (psna.com.br): BCB placed BMP
    SCMEPP and BMP SCD under extrajudicial liquidation
    on 4 December 2026 (Acts of the President nº 1.395 and
    1.396), liquidator José Eduardo Victória, and the
    payment institution Conta Pronta the same day, bringing
    2026 to 24 liquidations; ground: serious, repeated and
    persistent breaches of essential legal and regulatory
    duties — article 15, I, "b" of Law nº 6,024/1974, no
    insolvency declared; segment S5, about 0.012% of SFN
    assets; no CDBs, LCIs or LCAs, so no FGC coverage;
    BaaS infrastructure for about 800 companies (Folha de
    S.Paulo); timeline — C&M attack 30 June 2025, R$ 541m
    diverted from BMP, part recovered; Operação Cliente
    Fantasma 25 February 2026, suspicion of laundering more
    than R$ 25bn, failures to identify clients to the BCB
    and few suspicious transaction reports to Coaf; 3
    December 2026, seven partners and officers indicted;
    three tracks (criminal, administrative under article
    41, civil/asset); effects — lawsuits stayed,
    obligations accelerated, interest stops accruing,
    liquidator's notice gives creditors 20 to 40 days
    (articles 18 and 22); third-party money not part of the
    estate (article 34; Law nº 11,101/2005, article 85);
    CVM review of October 2026 monthly reports — 157 funds
    and classes with BMP among their nine largest assignors,
    R$ 21.2bn in net assets, 80 managers, 21 administrators,
    in 84 of them BMP at least half the portfolio; about 450
    companies used the structure (Finsiders Brasil),
    including payroll loans and FGTS saque-aniversário
    advances.
339. Times Brasil | CNBC (2026), "PF aponta ocultação de
    clientes e ativos no BMP" — read directly this round
    (timesbrasil.com.br): the 210-page Operação Cliente
    Fantasma report (obtained by Estadão) identifies four
    "destinatários do engano" — BCB, judiciary, creditors
    and Coaf; patrimonial protection against judicial
    freezes allegedly used as a commercial differentiator
    to attract and keep clients, for a fee; internal
    messages treating CCS reporting as harmful to the
    business; "a vantagem consistiria, assim, na captação e
    na retenção de clientela que valorizava, precisamente, a
    não visibilidade perante o sistema"; the seven indicted
    (Carlos Eduardo Benitez, Daniel Carlos Cesarino,
    Edilson Belotto, Flávia Santana de Almeida Massini,
    João Paulo Bono, Paulo Henrique Witter Soares,
    Priscilla Alves Rocha); the operation as a spin-off of
    Alcaçaria and Tai-Pan, movements estimated at R$ 25bn
    linked to organised-crime resources; more than R$ 1bn
    in cash deposits 2021–2024, partly sent abroad through
    cryptoassets; accounts opened and maintained through
    correspondents without effective client identification,
    monitoring or Coaf communication; acts dating back at
    least to May 2021; possible framing under article 5 of
    Law nº 7,492/1986; BCB inspection concluded December
    2024 found 25 control-deficiency findings; the head of
    internal audit testified he reported compliance failures
    to the statutory board; BMP's statement — facts predate
    March 2026, restructuring since March 2026.
340. Matriz de Risco (2026), "Liquidação do BMP: um olhar de
    fora usando os dashboards do blog" — read directly this
    round (matrizderisco.com.br): from the BCB's published
    balance sheets (document 4010) — SCMEPP concentrated
    client payment accounts, R$ 1.5bn in prepaid accounts
    in September 2026, backed by R$ 1.6bn in repo
    operations (109%), protected-balance indicator at its
    maximum; SCD revenue almost entirely from gains on sale
    or transfer of financial assets (R$ 324m of R$ 376m in
    H2 2025, 86%; R$ 185m of R$ 223m in H1 2026, 83%);
    C&M attack in the balance sheet — SCMEPP free reserves
    at the BCB R$ 438m in May 2025 to R$ 5m in June 2025,
    disponibilidades R$ 445m to R$ 14m; June 2025 net result
    −R$ 116m (SCMEPP) and −R$ 87m (SCD); semester profit
    R$ 160m turned into a R$ 44m loss; about R$ 160m of the
    R$ 541m recovered in the first 48 hours; fraud expenses
    R$ 50m in H2 2025; prepaid balances peaked at R$ 3.2bn
    in October 2024, R$ 1.5bn in September 2026, 53% below
    the peak; payment volume R$ 26.9bn in December 2025 to
    R$ 17.4bn in September 2026 (−35%); BCB banned new
    accounts at the time of the PF operation; Casas Bahia
    suspended services in October, Mercado Pago internalised
    its only product with BMP; about R$ 118m left equity as
    remuneration to partners in H2 2025 (R$ 55m distributed
    by the SCD in November, R$ 60m declared by the SCMEPP
    in December, R$ 56m still payable in September 2026);
    BaaS for 450 companies (280 SCD, 170 SCMEPP), second
    largest in Brazil by count after Asaas; 171 FIDCs with
    BMP among the nine largest assignors, 30 with 90% or
    more of receivables (InvestNews); Casas Bahia FIDC
    liquidated October 2026 with 84.1% of the portfolio
    provisioned; O Globo mechanism — client balance moved
    to a guarantee account and the institution lent the
    client the same amount, so the account appeared zeroed
    to judicial freezes.
341. Federal Reserve — Office of Inspector General (2026),
    Ongoing Work (oig.federalreserve.gov) — read by search
    this round: reviewing the failure of Nano Banc
    (FDIC-estimated US$ 114m DIF loss), assessing the
    Board's and the Federal Reserve Bank of San Francisco's
    supervision of Nano Banc; reviewing the failure of
    Small Business Bank (estimated US$ 5.7m DIF loss) to
    determine whether it presents unusual circumstances
    warranting an in-depth review.
342. Cybiont Capital (2026), "Better-Informed Offsite
    Monitoring Will Improve the Outcomes of Onsite Exams",
    5 December 2026 — read by search this round
    (cybiontcapital.com): sixteen banks failed since March
    2023, each with the issue examiners missed or saw and
    did not act on in time; Representative Bill Foster has
    circulated a discussion draft of the Real-Time
    Regulatory Study Act of 2026 (2 November 2026) —
    findings §2(4), modules §3(a), test environment §3(h),
    dashboards §3(d)(7), historical supervisory data
    §3(g)(2)(C).
343. House Financial Services Committee hearing,
    "Oversight of Prudential Regulators", 1 December
    2026 — transcript status re-checked this round by
    search: still no official transcript published as of
    the evening of 10 December 2026; written statements
    published (financialservices.house.gov, fdic.gov);
    unofficial transcripts remain hearinghighlights.com
    and ScribeHawk (AI-generated, 2 December 2026).
    Questions for the record due 1 January 2027.
344. Treasury OIG in-depth reviews — re-checked this round
    by search (no new publication found): the Lindsay and
    Santa Anna in-depth reviews remain unpublished as of
    the evening of 10 December 2026; Santa Anna's is due
    by December 2026 and the month is not over. The
    Treasury OIG FY 2027 Annual Plan (OIG-CA-27-005,
    October 2026) listing both in-depth reviews as in
    progress is already recorded in §9.9.3. The Santa Anna
    limited review (OIG-26-023, 11 March 2026) is the
    source for the due date and for the finding that fraud
    affected a substantial portion of the credit portfolio.

## Bibliography — additions, research round 108 (11 Dec 2026)

345. Inner City Press (2026), "OCC Closed United Fidelity
    Bank and FDIC Hands It to First-Citizens With No Public
    Comment FOIA Expedition Denied", 10 December 2026 —
    read directly this round (innercitypress.com): FOIA
    requests to the OCC and FDIC for the closure order, bid
    records, least-cost analysis, purchase and assumption
    agreement and First Citizens communications; FDIC
    denial of expedited processing, FOIA Log
    nº 2027-FDIC-FOIA-00182, interim response signed by
    Loredana Kratzer, citing 12 C.F.R. § 309.5(d)(3)(i)
    without specifying the missing requirement; appeal to
    the FDIC General Counsel. Figures as reported there:
    US$ 2.6bn asset discount (~44% of assets) vs US$ 1.83bn
    estimated DIF cost (~31%); ~US$ 0.9bn of deposits not
    transferred. Advocacy source (Fair Finance Watch);
    the FOIA denial is reported from the agency's own
    interim response as quoted there, not independently
    verified from FDIC records this round.
346. UOL Economia (2026), "Liquidação da BMP trava
    operações de fundos e põe pagamentos em risco",
    7 December 2026 — read directly this round
    (economia.uol.com.br), from documents filed with the
    CVM 4–7 December 2026: at least 54 funds/classes filed
    statements; nine portfolios reported R$ 1.26bn in
    BMP-endorsed credits at 30 November, net of
    provisions; Solfácil VII R$ 728.4m (87.5% of net
    assets), Solfácil II R$ 77m (95.9%), TKO I R$ 162.9m
    (99.8% of Class A); Ironwood Consig Multi I, Storrberg
    and Saque FGTS suspended investments, amortisations
    and purchases over payment-blocking risk; JP MM
    shareholder vote to 22 December 2026; Vitrify: at
    least 105 securitisation operations, R$ 8.1bn
    outstanding at 3 December (63 as depositary/account
    holder, R$ 3bn; 33 as original creditor/endorser,
    R$ 4.3bn); Daniel Coquieri (Liqi): 168 FIDCs declaring
    BMP as assignor (Sep–Nov filings), R$ 22bn net assets
    in October, ~R$ 8.9bn BMP-attributed credits in 135
    consistent cases, BMP at least half the portfolio in
    53. Counts differ from PSNA (157) and Matriz de Risco
    (171) by universe and definition; not reconciled.
347. Barroso Advogados Associados (2026), "Informativo aos
    clientes — liquidação extrajudicial do grupo BMP",
    dated 9 December 2026, published 10 December 2026 —
    read directly this round (baa.adv.br): liquidation in
    initial phase, liquidator surveying assets/liabilities
    and identifying creditors before the official notice;
    restitution requests already filable, requiring the
    account contract, balance proof at 4 December 2026,
    proof of accounting segregation (recorded as a
    liability to the holder, not own cash) and a
    reconciliation spreadsheet; restitution (third-party
    segregated money, outside the creditors' ranking)
    distinguished from credit habilitation; no estimable
    return deadline; no FGC guarantee. Law-firm client
    guidance, not an official liquidator notice — the
    creditor notice with a specific claims deadline had
    still not been located as of this round.
348. Federal Deposit Insurance Corporation (2026), BankFind
    API, failures endpoint — re-fetched directly this round
    (api.fdic.gov/banks/failures, FAILYR:2026): index
    `failures_1796671769087`, built 7 December 2026
    19:29:29 UTC, unchanged; 7 failures in 2026; CSV
    byte-identical to rounds 48, 58, 68, 78, 88 and 98
    (md5 acbac6caadce94277d57ef7e8da9eb4c) — seventh
    identical fetch, recorded as re-verification, not a
    new fact. United Fidelity COST still blank fourteen
    days after closure; no December closure as of the
    morning of 11 December 2026 (US closing hours not yet
    reached).

## Bibliography — additions, research round 118 (11 Dec 2026)

349. Messias, Ronan (Uqbar) (2026), "Entre recordes
    históricos e desafios de governança, confira a
    retrospectiva da indústria de FIDCs em 2026",
    published 11 December 2026 — read directly this round
    (uqbar.com.br): in four days 63 FIDCs published
    material facts on the BMP liquidation, raising to at
    least 175 the funds with identified links to the
    group, many not shown as exposed in the October
    monthly reports — a fourth count beside 157 (PSNA),
    168 (Liqi) and 171 (Matriz de Risco), unreconciled.
    Industry context: FIDC net assets a record
    R$ 959.7bn in October 2026, 4,339 funds; 120
    operational funds missing from the monthly-report
    base in September (R$ 72.2bn last known net assets);
    November monthly reports still within the filing
    deadline on 10 December.
350. Televendas & Cobrança (2026), "Liquidação da BMP
    trava fluxo de antecipação de saque-aniversário do
    FGTS e consignado", December 2026, reporting a
    Credit Guide mapping (originally Valor Econômico) —
    read directly this round
    (televendasecobranca.com.br): Caixa pays FGTS
    saque-aniversário instalments to the CCB-issuing
    bank's account, passed to the fund within one
    business day; five funds (Via Invest II, Poupacred,
    NXFS, Ironwood Consig Multi I, FGTS MT II) hold
    R$ 480m assigned by BMP, all suspended pending
    shareholder meetings; Caixa note: in extrajudicial
    liquidation transfers remain directed to the
    original institution under the liquidator; Via
    Invest II's substitute (QI SCD) covers new
    operations only. NTZ Consignado Público: payroll
    deductions to an escrow account in BMP SCMEPP's
    name; moving the flow needs shareholder-approved
    transfer of the payroll discount code. Régia
    Capital: largest manager exposure in Credit Guide's
    top-35, ~R$ 1.4bn, banking agent only, no flows
    through BMP, no new acquisitions since July 2026.
351. ANFIDC — Associação Nacional dos Participantes em
    FIDCs (2026), statement reported by Jornal Brasil
    Regional (JBR), "ANFIDC afirma que recursos de
    FIDCs não podem ser usados para pagar dívidas do
    BMP", 9 December 2026 — read directly this round
    (jbr.jor.br): ofício to the BMP liquidator, copied
    to the BCB, requesting release of fund balances in
    payment accounts, restitution deadlines/procedures
    and clarification of post-decree payments; legal
    basis article 12 of Law nº 12,865/2013 (payment-
    account resources are patrimônio separado, not
    assets of the liquidated institution); BCB
    Liquidator's Manual orientation to transfer
    payment-account management promptly or return
    balances; president Samuel Garson quoted.

## Bibliography — additions, research round 128 (12 Dec 2026)

352. Reuters (2026), "Swiss parliament postpones UBS
    capital rules debate until next year", 11 December
    2026 — read directly this round (reuters.com):
    Parliamentary Services spokesperson confirmed the
    National Council debate due Wednesday 16 December
    2026 was postponed, likely delaying a final decision
    until at least March 2027 (next regular session);
    lawmakers from various parties said the lower house
    had been set to follow the upper house's 90% CET1
    backing for foreign subsidiaries, up from 45% now;
    delay prolongs legal uncertainty ahead of UBS's
    February 2027 strategy update.
353. FinPrism (2026), "UBS capital rules: Swiss vote
    delayed to March 2027", 11 December 2026, synthesising
    Reuters, Keystone-SDA, Bloomberg, AWP and the
    Financial Times — read directly this round
    (finprism.org): spring session 1–19 March 2027;
    more than a dozen items cut for extra evening
    sittings on the 2027 budget and EU treaty package;
    ~US$ 16bn additional CET1 under the 90% version
    (Bloomberg estimate), ~US$ 18bn under the
    government's 100% package (Reuters); phase-in
    planned from early 2028 now squeezed; UBS full-year
    results and targets update 3 February 2027 comes
    before the vote. Corroborated by CTOL Digital
    (11 December 2026, read directly) and Keystone-SDA
    reporting via The Geneva Times (11 December 2026,
    via search).
354. Federal Deposit Insurance Corporation (2026),
    BankFind API, failures endpoint — re-fetched directly
    this round (api.fdic.gov/banks/failures, FAILYR:2026):
    index `failures_1796671769087`, built 7 December 2026
    19:29:29 UTC, unchanged; still 7 failures in 2026,
    latest United Fidelity 27 November 2026, COST still
    blank. Recorded as re-verification, not a new fact;
    the index predates Friday 11 December, so a closure
    that day would not yet appear — searches this round
    located no December closure announcement.

## Bibliography — additions, research round 138 (12 Dec 2026)

355. GeneveInfos (2026), "Lex UBS: National Council
    postpones capital debate to March 2027",
    11 December 2026 — read directly this round
    (geneveinfos.ch), reporting Keystone-SDA: Parliamentary
    Services confirmed to Keystone-SDA on 11 December 2026
    that the National Council examination moves from
    16 December 2026 to the March 2027 spring session
    (2027 budget and EU agreements package; open-ended
    evening debates 14 and 16 December); Council of States
    opted for 90% on 23 September 2026; EATC-N recommended
    90% over 80% by 13 votes to 12 on 24 November 2026;
    "about 33 billion dollars: additional CET1 capital for
    UBS AG since the Credit Suisse takeover, according to
    UBS, if the 90% is confirmed"; per SDA only UBS is
    affected in practice.
356. Zacks Investment Research (2026), "UBS Weighs
    Potential Exit From Switzerland Amid Tougher Capital
    Rules", 25 September 2026 — read directly this round
    (zacks.com): UBS estimates the 90% requirement would
    require approximately US$ 16bn of additional CET1, on
    top of nearly US$ 15bn already required following the
    Credit Suisse acquisition and about US$ 2bn from other
    regulatory changes, bringing total incremental CET1 to
    approximately US$ 33bn, with an estimated annual cost
    of around US$ 2.5bn; Federal Council April 2026
    estimate for 100% was around US$ 20bn; Council of
    States rejected the AT1-compromise (at least 50% CET1)
    and backed 90% CET1.
357. Swiss Financial Time (2026), "National Council
    Committee Backs 90% UBS Capital Rule as Bank Vows to
    Stay Global", November 2026 (reporting SRF, finews.ch
    and Bloomberg via swissinfo.ch, 24–26 November 2026)
    — read directly this round (swissfinancialtime.ch):
    EATC-N voted 13–12 for 90% (from 45% today), rejected
    100% by 17–7 with one abstention, 75% minority defeated
    12–8 with 5 abstentions; UBS estimates ~US$ 16bn
    additional capital at 90% and ~US$ 33bn total
    additional CET1 including earlier ordinances and
    takeover conditions (SRF). Note: its "debate on
    16 December" scheduling was superseded by the
    11 December postponement (entry 355).

## Bibliography — additions, research round 148 (12 Dec 2026)

358. Single Resolution Board (2026), "SRB confirms banks
    continue to meet their MREL targets through its
    bi-annual Dashboard", 11 December 2026 — read directly
    this round (srb.europa.eu): MREL dashboard for H1 2026;
    average final MREL target for resolution entities,
    including the Combined Buffer Requirement, stable over
    the last two years at 27.9% of Total Risk Exposure
    Amount (TREA); aggregate shortfall against final
    targets EUR 0.4bn, less than 0.01% of TREA, attributed
    to a limited number of banks in transitional periods;
    all entities meet requirements currently applicable to
    them; dashboard based on bank data reported to the SRB
    and covering entities under the SRB's remit.

## Bibliography — additions, research round 158 (13 Dec 2026)

359. Bank of Cyprus (2026), "Transfer of Business of
    cdbbank — FAQs", update 4 December 2026 — read
    directly this round (bankofcyprus.com): Bank of
    Cyprus acquired a portfolio of performing loans and
    deposits and certain other assets and liabilities of
    cdbbank; transition period with existing cdbbank
    account, IBAN, card and channels unchanged; "On
    12 December 2026, the technical migration of your
    accounts to Bank of Cyprus systems will be
    completed"; new account/IBAN details to be provided
    in advance; loan key terms and deposit rate not
    changed by the transfer itself; chequebook usable
    until 30 June 2027.
360. MoneyHabit (2026), "Old cdbbank IBANs Now Reject
    Payments: What to Do", published 13 December 2026
    — read directly this round (moneyhabit.blog):
    technical migration completed 12 December 2026;
    agreement concluded 26 March 2026; announced
    portfolio approximately EUR 150m performing loans
    and EUR 500m deposits at par; cut-offs 10 December
    14:30 (services) / 15:00 (cards), 1bank from
    08:00 12 December; old-IBAN payments rejected, not
    forwarded; direct debits relinked automatically;
    pre-scheduled payments after 10 December not
    processed; cheque deposits resume 14 December,
    cdbbank cheques acceptable until 30 June 2027.
    Secondary source: operational details not each
    confirmed on the primary page read this round.

## Bibliography — additions, research round 168 (13 Dec 2026)

361. Financial Stability Board (2026), "FSB report
    assesses jurisdictions on public sector backstops",
    9 October 2026, Ref. 11/2026 — read directly this
    round (fsb.org): publication of the *Thematic Review
    on Public Sector Backstop Funding Mechanisms*, work
    initiated after the 2023 bank failures, chaired by
    Soledad Núñez (Banco de España); approximately half
    of jurisdictions still have material gaps fifteen
    years after the FSB's design recommendations; six
    recommendations for full implementation of Key
    Attribute 6 and its Guiding Principles; scope limited
    to public liquidity provision as a last resort, not
    an assessment of overall crisis-response ability.
362. Laboureix, D. / Single Resolution Board (2026),
    "Ready for crisis: Are we the cranes of today?
    Turning resolution frameworks into effective action",
    keynote at the FSB-FSI-IADI 2026 Resolution
    Conference, 2 December 2026 — read directly this
    round (srb.europa.eu): readiness as four dimensions
    (tools, institutions, people, cooperation); only four
    jurisdictions fully compliant with Key Attribute 6 on
    funding in resolution, the Banking Union not among
    them despite hosting some of the very largest
    institutions; a resolution strategy credible on paper
    may still depend on liquidity being available at the
    critical moment; transfer tools, bail-in execution
    and cross-border recognition (SEC no-action letters
    for UK and Swiss bail-in) discussed.

## Bibliography — additions, research round 332 (31 Dec 2026)

363. Banco Central do Brasil (2026), official note on
    the extrajudicial liquidation of BK Instituição
    de Pagamento S.A., Brasília, 17 December 2026
    (bcb.gov.br/detalhenoticia/21364/nota) — read
    directly this round: serious, repeated and
    persistent violations of duties essential to the
    SPB; institution below 0.0004% of the financial
    system's assets; no funding covered by the FGC;
    controllers' and former administrators' assets
    unavailable; responsibilities under investigation.
364. Fronteira Econômica (2026), count of BCB
    liquidations in 2026 — secondary, read this
    round: BK as the 25th liquidation of the year
    and the fourth of December (after BMP SCD, BMP
    SCMEPP and Conta Pronta on 4 December).
365. Lawletter (2026), count of BCB liquidations in
    2026 — secondary, read this round: 14
    liquidations; the divergence from entry 364 is
    by universe and is recorded unreconciled.
366. Finantrix (2026), FDIC bank failures list,
    updated 26 December 2026 — secondary, read this
    round: 2026 closes at 7 failures totalling
    US$ 7.36bn in assets, none after United Fidelity
    Bank (27 November 2026); corroborated by House
    Financial Services material of 25 December 2026
    on BankFind data.
367. BitNotícias (2026), on the Diário Oficial da
    União of 18 December 2026 — secondary, read this
    round: Act of the President nº 1.398 of
    17 December 2026 (BK liquidation), liquidator
    Marina Ramos, legal term 19 October 2026.
