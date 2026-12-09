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

### 9.5.10 Second pass — December 2026: the month after the hack

Research round 16 (7 December 2026) revisited the proof-of-
reserves practice five weeks after the October hack. The
picture is: recovery in the exchange's own numbers, a legal
track that moves slower than the freezes, a December proof
whose snapshot date was then unverified (since dated
1 December 2026; §9.5.12), and a quantum-driven wallet
migration that exposed a design flaw in address-list
monitoring.

**The recovery, in Binance's own numbers.** Binance Research
(Lim & Lam, "Beneath the Bump: Resilience in Liquidity and
Positioning", 2 December 2026) values 813 tracked tokens at
fixed 28 October prices, stripping out price moves: reserves
excluding BNB stood at US$ 133.0bn on 30 November, against
US$ 143.4bn before the hack — a US$ 10.4bn (7.3%) shortfall —
having recovered US$ 3.7bn from the US$ 129.3bn low of
3 November. About 70% of the wider dollar fall came from
falling asset prices (bitcoin −25.7%, ether −28.3% over the
period), not from coins leaving. Bitcoin tracked balances
were 648,516 BTC on 4 December against 650,434 BTC on
28 October (DefiLlama wallets, via OnchainBeat); ether ~6.95m,
1.7% below the pre-hack level; the three main dollar
stablecoins US$ 39.3bn against US$ 49.0bn, USDT alone
accounting for US$ 6.3bn of the gap. Trading barely paused:
combined spot and futures turnover averaged US$ 67.7bn a day
from 30 October to 29 November, 13% above the US$ 59.9bn
daily average of the month before the theft, and Binance's
share of combined spot and perpetual turnover across 80 venues
rose to 32.2% (13–29 November) from a 30.9% baseline.
Withdrawals were resumed on all 15 networks first affected
within 2.4 days. On the freeze side, Tether froze ~US$ 971m
in USDT 56 minutes after the first on-chain transaction of
the incident, and Circle froze US$ 823m in USDC three minutes
later; US$ 2.85bn — 45% of affected funds — was frozen or
recovered within 30 days (Binance Research, 2026).

**The legal track.** The U.S. Justice Department said on
23 November that more than US$ 2.9bn had been frozen, seized
or returned with U.S. help, and obtained court approval to
seize or restrain more than US$ 1.2bn. The Abu Dhabi Global
Market courts' US$ 6.5bn worldwide freezing order of
18 November came before the court again on 1 December: the
judge kept a six-week deadline for 11 firms holding frozen
assets to hand them over (Altcoin Gordon, checked
2 December 2026; CoinDesk, 19 November 2026). About
US$ 2.35bn was still in attacker-linked wallets on
23 November (Elliptic). By 1 December Binance had sent
on-chain legal notices, as small bitcoin transfers, to more
than 23,000 wallet addresses linked to the stolen funds
(Cryptonomist, 3 December 2026). How much has actually been
*returned* — as opposed to frozen — remains small: one
outlet reports ~US$ 32m recovered so far, from a single
source; recorded here as unverified. (Update, round 25,
§9.5.11: the figure is now corroborated by convergent
secondaries — SomaXBT via Wu Blockchain, 20 November 2026.)

**The protection fund is half full.** Binance co-CEO Richard
Teng said on 3 December 2026 that the Secure Asset Fund for
Users (SAFU) holds US$ 500m in USDC against a US$ 1bn
target, with no timetable for restoring it, after the fund
was drawn on to cover part of the breach. At regulators'
request, Binance replaced the fund's remaining 7,500 bitcoin
(~US$ 450m) after switching the reserve to bitcoin only
months earlier (Cryptonomist, 3 December 2026).

**The December proof of reserves.** Binance's official
Chinese-language account posted on 7 December 2026 that the
December proof of reserves had been updated: BNB 100.23%,
BTC 100.15%, ETH 100.58%, USDT 102.80%, USDC 100.16%
(PANews, 7 December 2026). The snapshot date for this
December proof was not stated in the sources read this round
— recorded as unverified. A live read of Binance's
proof-of-reserves page was attempted in round 25 (§9.5.11)
but the page did not load — access to binance.com was
pending user approval, which a scheduled run cannot obtain.
Recorded as blocked, not as absence; the snapshot date
remains unverified. The previous snapshot, 12 November,
covered 198 tokens.

**The quantum migration — and what it breaks.** On 6–7
December 2026 Binance moved about 248,600 BTC (~US$ 11.7bn)
out of a cold wallet whose public key had already been
exposed on-chain, as a precaution against future quantum
attacks, after the U.S. National Security Agency urged
companies to adopt quantum-resistant cryptography faster;
Binance pledged at least US$ 10m for post-quantum research
and migration tools, OKX founder Star Xu pledged the same
minimum for a proposed industry fund, and bitcoin brokerage
River moved ~US$ 1.5bn of reserves (32,231.62 BTC into nine
addresses) a day earlier. Binance said it will update its
proof of reserves once the wallet migration is complete
(CoinDesk, 7 December 2026). Third-party monitors that read
a static published address list saw the migration as a
~US$ 14.2bn net outflow in 24 hours (US$ 15.6bn to the worst
point, 27.4% of covered reserves; CryptoKeyhole, 7 December
2026). It was rotation, not withdrawals. The episode is a
clean demonstration of implication 10 above: address-list
monitoring breaks on rotation, and a reserve claim that
depends on it will misread both real drains and routine
moves.

**Kraken — open item from round 06 closed.** The latest
snapshot is 30 September 2026, BTC 103.2%, ETH 100.7%
(Quasight, 17 November 2026; Blockchain Reporter, re-checked
1 December 2026). The undated ratios read from Kraken's page
in round 06 (BTC 103.2% etc.) were this September snapshot.
The 30 June 2026 snapshot (BTC 102.9%, ETH 100.5%, SOL
100.6%, XRP 102.3%, ADA 100.3%, stablecoins "105%+") was
attested by The Network Firm LLP (The Defiant, reported
1 November 2026; The Crypto Economy, 8 November 2026).
Several secondary pages still cite 30 June — check the date
on Kraken's own page, not the aggregator.

**OKX — still on the 49th report.** The 49th monthly report
(snapshot 1 November 2026, UTC+8; US$ 33.87bn across
21 assets; BTC 108%, ETH 101%, USDT 106%, USDC 100%) was
still the latest as of the 1 December 2026 re-check
(Blockchain Reporter, 2026); no December (50th) report was
found by 7 December 2026. Independent node readings of
OKX's published addresses on 7 December 2026 (CryptoKeyhole)
came to ~100% of the bitcoin OKX states in its files,
183,018 BTC seen against 162,592 BTC stated on 31 October —
the gap being deposits since the snapshot.

**Backpack and the own-token question — resolved on the
primary source in §9.5.11.** Revain's records, cited by
WikiBit (Issue #69, December 2026), show that as of
31 October 2026 Backpack's total reserve ratio stood at
100.28%, of which 35.81% consisted of BP, Backpack's own
token. DefiLlama's exchange-reserves page (7 December 2026)
shows the opposite reading: total reserves US$ 269.29m,
clean reserves (excluding own token) US$ 269.29m, own-token
concentration 0.00%. The two measure different universes —
Backpack's proof-of-reserves page versus the wallets
DefiLlama tracks — so neither figure is asserted here; both
are recorded. (Update, round 25, §9.5.11: Backpack's own
page, read live on 7 December 2026, shows BP at 31.39% of
reserves — the Revain figure is confirmed in direction, and
the DefiLlama 0.00% is a different universe.) Context: BP
launched on 23 March 2026 with a fixed supply of 1bn; 25%
was airdropped,
37.5% unlocks before any IPO as growth milestones are met,
37.5% sits in the company treasury, locked until at least a
year after an IPO; no allocation to founders, employees or
investors. BP traded at ~US$ 0.66 on 7 December 2026 against
an all-time high of ~US$ 1.65 in October 2026. The principle
stands either way: a ratio above 100% says nothing about
reserve quality if a large share of the reserve is the
issuer's own token (see implication 11).

**The practice broadens.** Blockchain Reporter's 1 December
2026 ranking counts seven exchanges publishing monthly proof
of reserves in November 2026 — OKX, Binance, Bybit, KuCoin,
Bitget, Gate and Kraken — all at or above 100% for bitcoin in
their latest reports (Binance 100.05% to Bitget 127%, both
November 12 snapshots). Bybit's latest report was
Hacken-attested (27 October); KuCoin showed a third-party
audit dated 9 November 2026 without naming the firm.
Crypto.com still shows only its December 2022 report;
Coinbase and Gemini publish none.

**PCAOB date resolved.** The advisory left undated in round
06 is: Public Company Accounting Oversight Board, Office of
the Investor Advocate, *Investor Advisory: Exercise Caution
With Third-Party Verification/Proof of Reserve Reports*,
8 March 2023 — "proof of reserve reports are inherently
limited" and "are not audits". The U.S. Securities and
Exchange Commission added its own investor alert on
23 March 2023 (Cryptonist, 2026). (Update, round 25,
§9.5.11: the alert's wording on proof of reserves is now
confirmed via convergent secondaries — CryptoPotato,
Cryptonews and CryptoSlate, 23–25 March 2023; the alert
on investor.gov itself was still not read directly.)

### 9.5.11 Third pass — December 2026: the own-token question answered by the primary source

Research round 25 (7 December 2026) closed three open
items from round 16 and opened a Brazilian regulatory
angle: the Banco Central now requires proof of reserves —
but only to the regulator.

**Backpack / BP — resolved on Backpack's own page.**
Backpack's proof-of-reserves page
(`backpack.exchange/reserves`), read live on 7 December
2026 at 22:48 -03, shows the daily proof for 8 December
2026 (the UTC date): customer balance US$ 395,477,989.30;
Backpack balance US$ 397,182,993.27; total reserve ratio
100.43%. The asset breakdown is published on the page:
USD 38.49%, BP 31.39%, BTC 13.61%, Other 16.52%. The BP
line reads 205,358,174.559 BP (US$ 124,130,802.19) at a
100.00% reserve ratio for the asset. The page carries an
"OtterSec Verified" seal and a "Verify Proofs" flow
(download OtterSec PoRv2, download the proofs, run
`plonky_porv2 verify`; verifier at
github.com/otter-sec/PoRv2). The Revain-derived 35.81%
(31 October 2026, via WikiBit) and the live 31.39%
(8 December 2026) therefore differ mainly by date — both
say roughly a third of the reserves is the issuer's own
token — while DefiLlama's 0.00% own-token concentration
(7 December 2026, ~US$ 270m tracked) measures only the
wallets it tracks, which evidently exclude the BP
holdings. The conflict is resolved: the primary source
confirms the own-token share is real and large. BP traded
at ~US$ 0.60–0.65 on 7 December 2026 (DefiLlama), down
from ~US$ 1.65 in October 2026. Implication 11 stands,
now on primary evidence: a ratio above 100% says nothing
about reserve quality.

**Frozen is not recovered — the US$ 32m now
corroborated.** SomaXBT's analysis, cited by Wu
Blockchain on 20 November 2026 and reported by
TradingView News (Bloomingbit, 21 November 2026) and
Crypto Briefing: of the ~US$ 6.34bn stolen, ~US$ 2.82bn
frozen, ~US$ 2.67bn still under attacker control, and
only ~US$ 32m actually recovered — 0.5%. The round-16
single-source figure is now corroborated by convergent
secondaries and is recorded as verified. The U.S. Justice
Department's civil forfeiture complaint of 23 November
2026 targets 36 USDC addresses across 18 blockchains and
seeks more than US$ 1.1bn — a forfeiture claim against
property, not a recovery and not a payout. The FBI
attributes the theft to the North Korea-linked
TraderTraitor group. The Block's 30 November paid study
adds the run dynamics: US$ 4.65bn withdrawn against
~US$ 1bn deposited in the first 9.5 hours after
withdrawals reopened; Talos counted ~US$ 6.1bn in net
outflows by 5 November. Binance says it covered all
affected customer balances by 12 November, from company
funds, SAFU and the futures insurance fund.

**The Binance Research report, read in the original.**
Lim & Lam (2 December 2026), "Beneath the Bump:
Resilience in Liquidity and Positioning", on
binance.com/research: BTCUSDT perpetual open interest
99,558 BTC on 30 November (+6.4% above the event-hour
reading); funding 22 consecutive positive prints
averaging 0.0055% per 8 hours; two-sided BTC spot depth
within 0.1% of mid-price US$ 11.29m on 30 November
(Kraken US$ 9.16m, Bybit US$ 3.16m, OKX US$ 2.86m,
Coinbase US$ 2.72m — six-snapshot medians); constant-price
reserves excluding BNB US$ 133.0bn on 30 November,
+US$ 3.7bn off the 3 November low; global stablecoin
supply contracted US$ 18.6bn over the period. The figures
are the exchange's own team, not an outside audit —
recorded as such.

**Quantum migration complete; the proof refresh still
pending.** Galaxy Research (via CoinDesk and Decrypt,
7 December 2026): Binance moved ~340,525.76 BTC
(~US$ 15bn) from nine older cold-storage addresses into
eight new SegWit addresses whose public keys had never
appeared on-chain; one address holds ~248,597 BTC (73%
of the moved total); the migration was complete by
6 December, cutting quantum-exposed bitcoin by 3.7% to
under 7 million BTC. The December proof of reserves
reported on 7 December (PANews: BNB 100.23%, BTC
100.15%, ETH 100.58%, USDT 102.80%, USDC 100.16%) still
has no verified snapshot date: a live read of
binance.com/en/proof-of-reserves was attempted in this
round but the page did not load — access to binance.com
was pending user approval, which a scheduled run cannot
obtain. Recorded as blocked, not as absence; the snapshot
date remains unverified. (Update, round 33, §9.5.12: the
snapshot is now dated — 1 December 2026, 00:00 UTC,
block height 978255 — verified by convergent
secondaries; a live text fetch of the page was tried
again and the figures are JavaScript-rendered, so no
direct read of the date was possible. Whether this is
the promised post-migration refresh remains open.)

**The rest of the field, 1 December re-check.** OKX's
50th report had still not appeared by 7 December (49th,
1 November snapshot, remains latest). Kraken still on
the 30 September 2026 snapshot. Bybit report #41
(27 October, Hacken-attested): BTC 102%, ETH 101%,
USDT 112%, USDC 405%. KuCoin 30 November: BTC 118%,
ETH 117%, USDT 108% (third-party audit dated 9 November,
firm unnamed). Bitget 12 November: BTC 127%, ETH 103%,
USDT 114%. Gate 18 October: BTC 121.6%, ETH 123.8%,
USDT 111.7%. Crypto.com still only December 2022;
Coinbase and Gemini publish none (Blockchain Reporter,
1 December 2026; Countroom, December 2026). (Update,
round 33, §9.5.12: Bybit has since published report #43,
1 December 2026; OKX's 50th still not published;
Kraken still 30 September.)

**Brazil — the regulator now requires proof of reserves,
but not to the public.** Resolução BCB 589, 23 September
2026 (DOU 25 September), amending Resolução BCB 520/2025:
from 1 January 2027 virtual-asset service providers must
send the Banco Central client balances, custody
discriminated by asset and client, verifiable proof of
reserves, and staking figures. The reporting already runs
in part: Documento 5711 (custody) is computed daily at
23:59 Brasília time and sent within 3 business days;
Documento 5710 (proof of reserves and staking) is
computed on the last day of each month and sent within
5 business days (IN BCB 713/2026; Blue Consult, 2026).
The decisive point for BankProof: the filing goes to the
regulator, not to the public. Nothing in Resolutions 520
or 589 obliges a provider to publish its proof of
reserves to its clients; what reaches the public is the
biennial audit report (Res. 520, art. 30). Brazil now has
a regulatory proof-of-reserves regime — and the gap
BankProof addresses, public verifiability, remains open
by design. (Correction, round 33, §9.5.12: the
Documento 5711/5710 cadence stated above — daily and
monthly — described the regime as implemented under
Resolução BCB 520/2025 via IN BCB 713/2026; Resolução
BCB 589 removed the periodicities from the resolution
itself and left frequency and procedure to specific
regulation yet to be issued. The cadence is therefore
not yet re-set, and the paragraph should be read with
that correction.)

**SEC alert — wording confirmed.** The SEC's Office of
Investor Education and Advocacy investor alert of
23 March 2023 ("Exercise Caution with Crypto Asset
Securities") says proof of reserves "is not as rigorous,
or as comprehensive, as a financial statement audit and
may not provide any level of assurance", and that
"investors should exercise extreme caution when relying
on proof of reserves to conclude that a crypto asset
entity has sufficient reserve assets to meet customer
liabilities" (CryptoPotato, Cryptonews, CryptoSlate,
23–25 March 2023, convergent). (Update, round 33,
§9.5.12: the alert was read directly at sec.gov on
8 December 2026; the wording is as quoted, and the
alert adds five dimensions of management discretion
and the absence of SIPC/FDIC/NCUA protection for
crypto accounts.)

**A new worked example.** AlgoSys (5 December 2026),
"Proof of reserves: Merkle sum tree example and reserve
reconciliation" — a worked Merkle sum-tree example with
reserve reconciliation, useful as a teaching reference
for the project's own documentation. (Update, round 33,
§9.5.12: read in full on its page on 8 December 2026;
the page's Mazars recalculation — 101.17% net vs
97.47% gross — is now in the record.)

### 9.5.12 Fourth pass — December 2026: the December snapshot lands, and the regulator's rule gets corrected

Research round 33 (8 December 2026) closes the two
items round 25 left open — the Binance December snapshot
date and the SEC alert — and corrects the round-25
account of Resolução BCB 589 on a point of substance.

**Binance's December proof: snapshot 1 December 2026.**
Binance published its December proof of reserves on
7 December 2026, with the assessment dated 1 December
2026 at 00:00 UTC and Bitcoin block height 978255,
verified by zk-SNARKs under a published Merkle root.
Ratios reported: BNB 100.23%, BTC 100.15%, ETH 100.58%,
USDT 102.80%, SOL 106.04%, USDC 100.16%, WBETH 121.74%,
XRP 100.33%, USD1 105.20% (ad-hoc-news, 7 December
2026; PANews, Odaily, BlockBeats, 7 December 2026, all
convergent on the five headline ratios). User BTC
balances fell to ~674,900 BTC, down 1.89% — about
13,010 BTC — from the 12 November snapshot, while ETH
and USDT holdings rose (Wu Blockchain, 8 December
2026). The BNB net account balance was
43,039,854.113 BNB. A text fetch of
binance.com/en/proof-of-reserves on 8 December 2026
returned the explanatory page but empty "Audit Time"
and "Merkle Root Hash" fields — the figures are
JavaScript-rendered — so the snapshot date is recorded
as verified by convergent secondaries, not by a direct
read of the page. Two cautions attach. First, the
snapshot is dated 1 December, five days *before* the
quantum migration finished (6 December), so it does not
reflect the post-migration addresses; whether this is
the post-adjustment refresh Binance promised is
unresolved — one live timeline (iFynx, 8 December
2026) still reports "no updated Proof of Reserves yet",
with Binance repeating it will publish one "after the
adjustments" and giving no date. The two accounts are
recorded side by side rather than reconciled by fiat.
Second, the December snapshot is a month-end picture
published a week late: the ratio says nothing about
the week after 1 December, in which independent node
readings show Binance's published addresses losing
US$ 14.3bn over seven days (CryptoKeyhole, 8 December
2026; price moves included).

**Backpack — same daily snapshot, re-read live.**
Backpack's proof-of-reserves page, read live on
8 December 2026 at 09:37 UTC, shows the same daily
snapshot round 25 read the day before: 8 December
2026, customer balance US$ 395,477,989.30, Backpack
balance US$ 397,182,993.27, total ratio 100.43%,
composition USD 38.49%, BP 31.39%, BTC 13.61%,
Other 16.52%; BP line 205,358,174.559 BP
(US$ 124,130,802.19) at 100.00%; "OtterSec Verified"
seal and "Verify Proofs" flow still present. The
identity of the figures confirms the page publishes
one snapshot per day, not a live balance; the next
new data point is the 9 December snapshot.

**The rest of the field, 8 December re-check.** OKX's
50th report has still not appeared (49th, 1 November
snapshot, remains latest; crypto-economy, checked
16 November 2026; Blockchain Reporter re-check,
1 December 2026). Bybit has moved on: report #43,
1 December 2026 snapshot — BTC 106.5%, 66,765 BTC
owed against 71,087 BTC self-reported in wallets
(AlgoSys, 5 December 2026). Kraken is still on the
30 September 2026 snapshot. Crypto.com still only
December 2022; Coinbase and Gemini publish none.
Independent node readings at 06:00 UTC on 8 December
2026 (CryptoKeyhole): Binance US$ 43.7bn at its
published addresses (307,729 BTC, 3.30m ETH,
US$ 23.2bn stablecoins), net flow −US$ 511.9m over
24 hours and −US$ 14.3bn over 7 days; OKX US$ 20.3bn
(182,056 BTC, 1.14m ETH, US$ 9.51bn stablecoins),
+US$ 275.5m over 24 hours. CryptoKeyhole notes it
stopped reading Binance's proof-of-reserves endpoint
after 7 November 2026 because the endpoint asks
automated clients not to use it, so its address lists
rest on the published files — a stated limit, not a
hidden one.

**The worked example, read in full, and the net-vs-
gross lesson.** AlgoSys (5 December 2026), "Proof of
reserves: Merkle sum tree example and reserve
reconciliation", was read in full on its page on
8 December 2026 (the PDF itself was not downloaded
separately; the page reproduces the example with real
SHA-256 hashes: four customers holding 1.5, 0.25, 3
and 0.75 BTC, root sum 5.50 BTC). The page's
recalculation of the Mazars December 2022 Binance
report is the sharpest item in it: Binance held
582,486 BTC against 575,742 BTC of net customer
balances — 101.17%, the headline — but 597,602 BTC
of gross liabilities, which is 97.47%. Binance said
the gap was BTC lent to margin and loan customers
against other coins, collateral the procedures did
not verify. The same page's tracker (17 venues,
US$ 167.3bn, 1,244,368 BTC at 05:41 UTC on
5 December 2026) finds its own BTC counts 6–18%
below the self-reported figures for Binance and OKX
(dates up to a month apart; coins on unlisted
addresses or chains), while Bybit's addresses fully
match its report — and WEEX is the opposite case, the
tracker at 470% of the self-report because WEEX's
1,000 BTC protection fund sits outside its customer
ratio. Two smaller items: Bitget's snapshot is dated
13 November 2026 by AlgoSys against 12 November by
Blockchain Reporter — a one-day discrepancy, recorded
unresolved; and WEEX's own snapshot is 1 December
2026 at 111.3% BTC.

**The SEC alert, read directly at last.** The SEC
Office of Investor Education and Advocacy alert of
23 March 2023 ("Exercise Caution with Crypto Asset
Securities") was read in the original at sec.gov on
8 December 2026, closing the round-25 open item; the
wording quoted in §9.5.11 is exact. The full text adds
material the secondaries had compressed. Proof of
reserves is "a voluntary method", and the alert
enumerates five dimensions of management discretion
in any such engagement: the extent and frequency of
assessments; which wallets and accounts are examined;
the level of assurance and the standards applied; the
type of third-party provider engaged; and whether the
results are made public at all. It also states that
no crypto asset entity is registered with the SEC as a
broker-dealer, exchange or investment adviser, that no
national securities exchange trades crypto asset
securities, and that — unlike bank deposits (FDIC) or
brokerage accounts (SIPC) — "there are no such
protections for accounts that you place with crypto
asset entities". The commingling point matters for
BankProof's design: crypto platforms combine exchange,
broker-dealer and custodial functions that registered
firms must keep separate, which is why a bank proof
must keep the custody proof separate from the trading
book, not blend them into one number. The regulator
chorus around the alert is now on the record too:
PCAOB Office of the Investor Advocate, 8 March 2023
("not audits", "do not provide any meaningful
assurance"); SEC Chief Accountant Paul Munter,
27 July 2023 ("Potential Pitfalls of Purported Crypto
'Assurance' Work"); Mazars itself paused all crypto
proof-of-reserves work on 16 December 2022, citing how
the reports were "understood by the public". As an
adjacent practice, Tether's BDO Italia assurance
report under ISAE 3000R as of 30 September 2026 shows
US$ 191.45bn of assets against US$ 183.50bn of
liabilities — an attestation of a stablecoin issuer's
reserves, not an audit, and a reminder that the
assurance standard matters as much as the number.

**Brazil — correction: Resolução BCB 589 removed the
periodicities.** Round 25 stated that Documento 5711
(custody) is computed daily at 23:59 and sent within
3 business days, and Documento 5710 (proof of reserves
and staking) monthly within 5 business days, under
IN BCB 713/2026. That described the regime as
implemented under Resolução BCB 520/2025; Resolução
BCB 589 (23 September 2026) *removed the periodicities
from the resolution itself* — Pinheiro Neto (23
September 2026) and Vella Pugliese Buosi Guidoni
(19 October 2026) converge: 589 "elimina… a previsão
da periodicidade de envio", decoupling the reporting
duty from the authorisation timetable and leaving
frequency, procedure and other operational aspects to
specific regulation to be issued by the BCB, with a
new normative instruction expected to amend or replace
IN BCB 713/2026. The substance of the required
information is preserved; the cadence is not yet
re-set. The §9.5.11 passage is corrected accordingly
and should be read with this paragraph. Two further
points from the same convergent secondaries: 589
rewrote article 91 of Res. 520 — the exception for
providers "in the process of authorization" was
removed and the cutoff moved from 30 October to
6 November 2026 (in force 1 October, the ban
effective 6 November) — and it expressly extends the
reporting duty to institutions already authorised by
the BCB that provide virtual-asset services (banks,
Caixa, brokers, FX brokers), applicable from the start
of provision, or immediately if already active, with
the rules in force 1 January 2027. Adjacent: a week
after 588/589, Resolução BCB 591 revoked 588 while
keeping the Coaf reporting duty with changed deadlines
(Conjur, 25 October 2026). The official text of
Res. 589 itself still has not been read directly —
third attempt; the BCB normative viewer did not
surface the 589 page in search, and no URL was
constructed. The correction above rests on three
convergent law-firm analyses, not on the primary text.
(Update, round 43, §9.5.13: the official text has now
been read directly, and the correction is confirmed in
the primary source — including the absence of any
periodicity in the operative text. This note is
superseded.)

### 9.5.13 Fifth pass — December 2026: the regulator's rule read in the primary text, and the December snapshot verified live

Research round 43 (8 December 2026) revisited the
proof-of-reserves practice. Two open items from round
33 are closed, two divergences are resolved, and the
December snapshot is now verified by direct live
reading rather than convergent secondaries.

**Resolução BCB 589 — read directly in the primary
text (fourth attempt succeeds).** The official text
was read in the Banco Central's normative viewer
(`bcb.gov.br/estabilidadefinanceira/exibenormativo`,
Resolução BCB nº 589, 23 September 2026; DOU
25/09/2026, Seção 1, p. 84). Article 1 amends
article 88, III, (b)–(e) of Resolução BCB 520/2025:
institutions must send, from the filing of the
authorisation request, (b) accounting balances held
for clients and users; (c) custody data — total
virtual assets custodied, own or third-party, in
Brazil or abroad, by quantity and financial value,
and per-client totals; (d) verifiable statements in
the form of proofs of reserves, per virtual asset,
of the quantities and values custodied for clients;
(e) verifiable statements of client assets destined
for staking. New article 90-A: the information in
article 88, III, (b)–(e) must be sent by the
eligible institutions of article 20 (I) from the
start of virtual-asset service provision, for
article 21 institutions, or (II) immediately, for
article 22 institutions. New article 90-B: the
Banco Central will discipline the form and further
conditions for sending. Article 91 now bans, from
6 November 2026, authorised financial, payment and
other institutions from carrying out or enabling
virtual-asset market operations with unauthorised
counterparties, except as expressly authorised.
Article 2 (entry into force): I — 1 October 2026
for the article 91 changes; II — 1 January 2027
for the remaining provisions. **No periodicity
appears anywhere in the operative text** — no
monthly, quarterly or other frequency for sending
the article 88, III, (b)–(e) information, only the
start/immediately triggers of article 90-A and the
reference to specific regulation in article 90-B.
The round-33 correction is therefore confirmed in
the primary source, and the §9.5.12 note that the
text "still has not been read directly" is
superseded. Consequence: from 1 January 2027,
proof of reserves to the Banco Central is a duty,
but its cadence is still to be fixed by a future
normative instruction (expected to amend or replace
IN BCB 713/2026) — see implication 17.

**Binance December snapshot — verified by direct
live read.** The proof-of-reserves page was read
live on 8 December 2026, 16:48 America/Sao_Paulo
(the round-33 text fetch had returned empty
fields). Audit Time: "01/12/26 00:00:00 UTC | BTC
Block Height 978255"; verification mechanism
zk-SNARKs; Merkle Root Hash
03ccd8acf1d5bdbf6c41a21c8e9ed514f30132e8cf106e34f19c274a56732f9d.
The ratios match round 33's secondary-sourced
figures exactly: BTC 100.15% (net account balances
674,902.034; onchain wallet balance 675,938.804),
ETH 100.58%, USDT 102.80%, USDC 100.16%, BNB
100.23%, SOL 106.04%, WBETH 121.74%, XRP 100.33%.
New from the direct read: the page splits the
onchain wallet balance into **Exchange Balance**
plus **Third-Party Custody** — BTC 668,693,219 +
7,245,585; ETH 3,662,736.96 + 43,463.685; USDT
25,418,822,509.695 + 275,933,768.229; USDC
5,656,151,726.117 + 34,291,994.474; BNB
42,634,649.604 + 504,979.906; SOL 25,743,305.839 +
136,526.325. About 1.07% of the BTC in the ratio
sits with a third-party custodian. A ratio that
does not say whose keys hold the coins is
incomplete; Binance's page now says it.

**The post-migration refresh is still pending.**
The 1 December snapshot predates the completion of
Binance's quantum-driven cold-wallet migration
(6 December). Binance's promise — update proof of
reserves "once the adjustment is complete" — was
still unfulfilled at 16:48 on 8 December. The
round-33 tension (iFynx: "no updated PoR yet", vs
five sources reporting the December snapshot)
resolves as both true at once: the December
snapshot exists and was published 7 December, and
a post-migration refresh is still awaited. The
migration itself: ~340,526 BTC (~US$ 15bn) moved
to 8 new `bc1q` addresses (Galaxy Research, via
Decrypt and TechTimes), 10 destination addresses
published by Binance on 6 December, after the
U.S. NSA / CISA / White House advisory of
2 December on AI-affected cryptography. Binance's
5 December plan ("Advancing Security Together")
adds a Post-Quantum Support Program of at least
US$ 10m and states there is "no public evidence"
a quantum computer can break the signatures
Bitcoin or Ethereum use. OKX's CEO Star Xu called
on 5 December for an industry fund and said OKX
would commit US$ 10m or more; Binance answered
about five hours later. TechTimes notes the limit
of the move: the coins are hidden from a future
quantum computer only until Binance next spends
them, because a spend publishes the key.

**Rotation breaks the address-list check.**
CryptoKeyhole's scorecard (16:00 UTC, 8 December)
reads Binance's published address lists — the
oldest from 4 November, i.e. pre-migration — and
its nodes now see 44% of the bitcoin Binance
states. The coins did not leave; the lists did not
follow them. Until Binance republishes its lists,
third-party verification of its BTC by address
watching is blind. This sharpens implication 10
and motivates implication 16.

**Backpack — third consecutive identical reading.**
The reserves page read live 8 December, 16:48
-03: snapshot "Dec 8, 2026" (Next button disabled),
customer US$ 395,477,989.30, Backpack
US$ 397,182,993.27, reserve ratio 100.43%,
USD 38.49%, BP 31.39%, BTC 13.61%, Other 16.52%,
OtterSec Verified — identical to rounds 25 and 33.
New detail this round: the BP line's full
breakdown (Available 57,332,348.466 BP; Open
Orders 2,482,257; In Flight 3,004.632; Net Lent 0;
ratio 100.00%). A daily snapshot, not a live
balance — the third proof of that in a row.

**Bitget date divergence — resolved.** Bitget's own
blog (7 December 2026) dates its 49th proof-of-
reserves report at a snapshot taken at midnight on
13 November 2026 (UTC+8): 124% overall, BTC 127%
(34,343.04 BTC held), ETH 103% (230,462.75),
USDT 114% (861,904,718.19), USDC 119%
(220,205,409.53), coverage expanded to 47 assets
from 19 in September. The "12 November" date in
Blockchain Reporter is the same instant rendered
in UTC (midnight UTC+8 = 16:00 UTC 12 November) —
a timezone label, not a second snapshot.
AlgoSys's tracker reads 32,827 BTC at Bitget's
addresses against 34,343 self-reported (95.6%).

**OKX 50th report — still unpublished.** Crypto
Economy, last verified 7 December 2026, still
lists the 1 November report (49th) as latest.
OKX's November snapshot reports US$ 33.9bn across
21 assets (CryptoNews). CryptoKeyhole at 18:00 UTC
8 December sees US$ 20.1bn at OKX's published
addresses (181,925 BTC) — 112% of the 162,592 BTC
OKX states. Separately, OKX plans custody changes
over the next few weeks after the 5 December AI
cryptography warning (Star Xu) — a change of
custody arrangement that the next PoR snapshot
will have to reflect.

**Kraken date discrepancy — resolved.** Kraken's
proof-of-reserves page was read directly
8 December 2026 (19:49 UTC): BTC 103.2%,
ETH 100.7%, SOL 101.7%, XRP 102.7%, ADA 100.9%,
USDC 105%+, USDT 105%+, USDG 103.9%. That is the
30 September 2026 ratio set (AlgoSys; Blockchain
Reporter), not the 30 June set (BTC 102.9%, ETH
100.5%, SOL 100.6%, XRP 102.3%) reported by
chainmatch, Top100CEX and Webthreepedia — those
secondaries are superseded. Caveat: the
"Snapshot date" label itself did not render in the
text fetch, so the date rests on the ratio set,
not on a rendered label; the report viewer is
LedgerLens (The Network Firm LLP, per chainmatch).
New methodology note from the page's FAQ: margin
positions adjust balances **only positively** — a
long margin position adds to the asset balance
with no negative offset to the other leg — and
futures balances are adjusted by unrealised P&L
(methodology effective May 2023; review IDs such
as PR30SEP24). A denominator choice, documented
in the open.

**The Block's 30 November paid study — partial
second-source corroboration.** QuantOtter
(2 December 2026) confirms the direction and the
independent anchors: Talos reported ~US$ 6.1bn
net outflows from Binance by 5 November (~92% of
measured net outflows across exchanges after
reopening); CoinGlass found Binance's derivatives
share at 51.2% in the two weeks after the theft,
vs 51.3% before. The study's own figures —
US$ 4.65bn withdrawals against ~US$ 1bn deposits
in the first 9.5 hours after withdrawals reopened
— remain The Block's own and are not independently
verified; QuantOtter notes the same. Adjacent:
KCEX's reading of Binance's 2 November update
(~95% replenishment; ZK proof complete for the
31 October 00:00 UTC snapshot, ten tokens; next
snapshot planned 4 November); Webthreepedia's
comparative analysis (CoinMarketCap ~US$ 221.9bn
of PoR tracked, August 2026, Binance 68%;
Crypto.com's last report December 2022, flagged by
Galaxy Research's Alex Thorn on 29 November);
CryptoQuant (30 November, via BlockBeats): as of
4 November 2026, ~92.8% of exchange BTC and
~94.2% of ETH sat in cold wallets, with hot-wallet
exposure of 230,000 BTC and 851,000 ETH — Upbit
alone holds 77,000 BTC hot (40% of its 193,000),
and OKX's ETH hot share is 19.1% (~228,000).

### 9.5.14 Sixth pass — December 2026: the refresh that did not come, and the scope that shrank

Research round 53 (9 December 2026) revisited the
proof-of-reserves practice one day after round 43.
The December snapshot is unchanged, the promised
post-migration refresh is still unpublished, one
exchange's report quietly shrank its scope, and
the Brazilian regulator's current filing mechanics
are now pinned down in the primary text.

**Binance — refresh still unpublished, verified
live a second time.** The proof-of-reserves page
was read live on 9 December 2026, 02:48
America/Sao_Paulo (browser task
9171cd4e-3fe2-5889-a71f-824e01c2b44b). It still
shows Audit Time "01/12/26 00:00:00 UTC | BTC
Block Height 978255", zk-SNARKs, and the same
Merkle root hash
03ccd8acf1d5bdbf6c41a21c8e9ed514f30132e8cf106e34f19c274a56732f9d.
The audit-time selector lists 01/12/26 (978255),
12/11/26 (975493) and 04/11/26 (974457) — no
December date after 1 December. The ratios are
identical to round 43: BTC 100.15% (net account
balances 674,902.034; onchain wallet balance
675,938.804 = Exchange Balance 668,693.219 +
Third-Party Custody 7,245.585), ETH 100.58%, USDT
102.80%, USDC 100.16%, BNB 100.23%, SOL 106.04%.
Binance's 5 December promise — update proof of
reserves "once the adjustment is complete" — is
now three days past the migration's completion
(6 December) with no visible update. The blind
window of implication 16 is therefore still open,
and lengthening: the address lists an independent
verifier can read are still the 4/7 November lists.

**The tracker itself is now frozen too.**
CryptoKeyhole, read 9 December 2026, 05:00 UTC,
still sees US$ 43.6bn at Binance's published
addresses (302,820 BTC, 3.31M ETH, US$ 23.4bn
stablecoins) against 685,732 BTC stated (all
networks and custodian) — 44%, unchanged from
round 43. New this round: CryptoKeyhole notes it
has read Binance's statements and address lists
only until 7 November 2026, because the endpoint
the proof-of-reserves page reads them from asks
automated clients not to use it — so the
independent check is frozen at the same date as
the lists. Its free charts now use only Binance's
own lists "as last read: 84 and 50 addresses,
reading 302,616 BTC". A second correction: until
12 November the tracker's set counted a wallet
that only a third-party label named as Binance's,
holding about 455,000 ETH; it is no longer
counted. The verifier's access, like the lists,
can be withdrawn by the verified party — a proof
that depends on the prover's endpoint for its
inputs is not independently checkable.
CryptoKeyhole's own series (today's lists applied
back in time) puts the bitcoin on the exchanges
it covers at 777,077 BTC on 9 December 2026, down
from 973,246 BTC a year earlier (−20.2%), with a
peak of 1,140,256 BTC on 5 December 2026 — the
migration week — and a low of 778,151 BTC on
8 December.

**OKX 50th report — still unpublished (third
check).** The OKX page did not load in the live
browser this round (the domain approval was still
pending; recorded, not worked around). Two
independent secondaries agree it is still the
49th: CryptoKeyhole at 05:00 UTC 9 December
still lists OKX's newest file as 31 October 2026
(12,916 addresses), its nodes seeing 181,526 BTC
against 162,592 BTC stated (112%); Crypto
Economy, last verified 7 December 2026, still
lists the 1 November 2026 report as latest.
AutoSignal (9 December, 03:28 UTC) reads
US$ 25.48bn of OKX assets on-chain — assets
only, no liabilities. The 50th report is now
more than a week past the monthly pattern of the
last two files (2 October, 31 October).
Separately, OKX's custody change announced
5 December (Star Xu, on X, after the
Anthropic/OpenAI cryptography warning): deep cold
storage moves to addresses whose public keys
have never been exposed, where the chain supports
it; hot and warm wallets spread across
independently secured wallets and keys, with
about US$ 10m per wallet or key as an example,
not a firm cap; implementation "over the next
few weeks". Xu urged adoption of ML-DSA for
signatures and ML-KEM for key establishment (NIST
standards, August 2024), P-384 and RSA-4096 as
interim steps, and repeated the call for an
industry fund, with OKX committing US$ 10m or
more. The next OKX snapshot will have to reflect
the custody move — and, like Binance's, will
blind address-list verifiers until the new lists
are published.

**The practice spreads to custodians: River.**
River, a US bitcoin-only broker and custodian,
moved 32,231.62 BTC (about US$ 1.4bn) on
5 December 2026 out of a single public
cold-storage address into nine new addresses with
no prior public-key exposure (block 978,897),
announced in advance on 4 December, and pointed
customers to an updated proof-of-reserves page
(river.com/reserves). Technical details are due
the following week. A custodian that is not an
exchange now publishes a proof of reserves and
rotates keys in the open — the practice is no
longer exchange-only.

**Bybit — the scope shrank without explanation.**
Bybit's report released 1 December 2026 (snapshot
24 November; report #43) shows user bitcoin up
13.56% to about 65,200 BTC (from 57,373 BTC on
27 October), ether up 4.56% to 584,100 ETH, and
USDT down 2.15% to about 3.239 billion
(crypto.news, 1 December 2026). What the report
does not show is USDe: Ethena's USDe is omitted
entirely, although the previous disclosure listed
about 549 million USDe in customer balances, and
Hacken's verification had covered 50 assets and
found USDe reserves exceeding customer balances
on 27 October (rsnce.vision). Bybit has not
delisted USDe, and no explanation for the
omission has been reported. A ratio computed over
a smaller scope can stay above 100% while the
omitted asset is unbacked. This motivates
implication 18. (A second secondary reading gives
reserve-side figures — about 66,800 BTC and
637,400 ETH — that would imply an ether ratio
near 109%, conflicting with AutoSignal's 101%;
those figures were checked and not used.)
(Correction, round 63, §9.5.15: the 24 November
snapshot report was #42, not #43; #43 is the
1 December snapshot, in which USDe returns.)

**Bitget — growth detail on the 49th report.**
The 49th report itself was covered in round 43;
new this round is the movement against the
previous period (Odaily, 7 December 2026): BTC
reserves +11.6%, ETH +7.0%, USDC +45.9%.

**Kraken — unchanged, and the date label is
still unverified.** The live browser read did not
complete (same pending domain approval as OKX).
A text fetch on 9 December 2026, 05:37 UTC,
returned the same ratio set as round 43 — BTC
103.2%, ETH 100.7%, SOL 101.7%, XRP 102.7%, ADA
100.9%, USDC 105%+, USDT 105%+, USDG 103.9% —
and the "Snapshot date" label still renders with
no date value. The open item from round 43
therefore stands: the date still rests on the
ratio set (30 September 2026), not on a rendered
label; no new Kraken snapshot has appeared,
consistent with its quarterly cadence.

**IN BCB 713 — the current filing mechanics,
pinned down in the primary text.** The DOU text
of Instrução Normativa BCB nº 713, of 27 February
2026 (DOU 3 March 2026, Seção 1, Nº 41), read
via the CGU knowledge base, and the Banco
Central's own CADOC 5710 filling instructions
(Desig; first publication 27/02/2026) now fix
what round 43 could only describe from the
resolution: document 5710 (proofs of reserves and
staking) is compiled monthly on the last day of
the month at 23:59 Brasília time and sent within
5 business days (IN 713, art. 3); document 5711
(custody services) is compiled daily at 23:59 and
sent within 3 business days (art. 4). The layouts
are published at
bcb.gov.br/estabilidadefinanceira/leiautedocumentoscrd;
filing is by XML through the Banco Central's
file-transfer system; IN 713 art. 6 requires
Unicad registration, a responsible director and
an employee able to answer the supervisor. The
5710 price reference is 23:59 Brasília time, and
the document carries two data blocks — positions
(proof of reserves) and staking operations. IN BCB
693/2025 is cited as an applicable norm. This
matters for implication 17: the cadence exists
today, but only in the instruction — and
Resolução 589 strips the periodicities out of the
resolution text from 1 January 2027, so the
cadence will live or die with whatever
instruction the Banco Central issues under
article 90-B. No such instruction was found in
this round's searches; the open item stands.

**Backpack — fourth daily snapshot, and the
first change.** Read live 9 December 2026, 02:48
-03: snapshot "Dec 9, 2026" (Next button
disabled), total ratio 100.45% — up from 100.43%
in rounds 25, 33 and 43 — customer
US$ 396,889,106.89 (was US$ 395,477,989.30),
Backpack US$ 398,692,600.32 (was
US$ 397,182,993.27); breakdown USD 38.16%, BP
31.88%, BTC 13.48%, Other 16.48% (was USD
38.49%, BP 31.39%, BTC 13.61%, Other 16.52%).
The three-identical-readings streak is broken by
a genuine daily update: small moves, in the
direction a live business would produce.

### 9.5.15 Seventh pass — December 2026: the snapshot that moved, and the scope that came back

Research round 63 (9 December 2026) revisited the
proof-of-reserves practice ten hours after round
53. The December snapshot is still the latest,
the promised post-migration refresh is still
unpublished, one exchange's report quietly
restored the asset it had dropped, the Kraken
date label finally renders, and the Brazilian
filing clock keeps running.

**Binance — third live verification: same
snapshot, same Merkle root, different reserve
figure.** The proof-of-reserves page was read
live on 9 December 2026, 12:38 America/Sao_Paulo
(browser task 9c917b54-4128-5e40-8776-adc4fe948c4f).
It still shows Audit Time "01/12/26 00:00:00 UTC
| BTC Block Height 978255", zk-SNARKs, and the
same Merkle root hash
03ccd8acf1d5bdbf6c41a21c8e9ed514f30132e8cf106e34f19c274a56732f9d.
The selector lists the monthly snapshots back to
22/11/22, with the two off-cycle hack snapshots
(12/11/26, 04/11/26) — no December date after
1 December. The post-migration refresh promised
on 5 December ("once the adjustment is complete")
is still unpublished, three days after the
migration's completion (6 December). New this
round: the page's BTC reserve figure moved
between the round-53 read (02:48, same day) and
this read (12:38). Net account balances are
unchanged at 674,902.034 and third-party custody
unchanged at 7,245.585, but the Exchange Balance
fell by exactly 300 BTC — 668,693.219 to
668,393.219 — so the on-chain wallet balance
reads 675,638.804 (was 675,938.804) and the BTC
ratio reads 100.11% (was 100.15%). Both readings
are internally consistent (exchange + custody =
on-chain, in each case), so this is a genuine
change on the page, not a misread: the reserve
side of a "snapshot" moved while the liability
side and the Merkle root stayed fixed. Whether
the page re-reads live wallet balances or
republished corrected figures is unverified; either
way, the displayed reserve figure is not frozen
at the snapshot instant. The other ratios are
unchanged: ETH 100.58%, USDT 102.80%, USDC
100.16%, BNB 100.23%, SOL 106.04%. This motivates
implication 19. Two clarifications from the
secondary record: the "new PoR snapshot"
headlines dated 3 December describe the 12
November snapshot (198 tokens, announced 12
November), not a post-migration refresh — the
two were conflated in December coverage. And the
regulator's follow-up has begun: Abu Dhabi's
Financial Services Regulatory Authority is
examining Binance's governance, outsourcing and
wallet setup 39 days after the 29 October hack
(TopAML, ~7 December 2026); Binance says the
attackers compromised two engineers' computers
through a fake job interview and malware hidden
in an ad, and that it will absorb the impact
rather than users. The loss figures stand as
reported: about US$ 6.3bn (Binance, 30 October
estimate) to US$ 6.34bn (3 November), with
roughly US$ 2.85bn frozen or intercepted by
3 November. On 28 November Binance moved 7,500
BTC out of SAFU to its own treasury and 500
million USDC in; the fund's size after the change
is not public, and the plan is to refill it to
about US$ 1bn (Coinyara, 5 December 2026).

**OKX 50th report — still unpublished (fourth
check).** The OKX page itself was not re-read
live this round. Three independent secondaries
agree it is still the 49th: CryptoKeyhole at
14:00 UTC 9 December still lists OKX's newest
file as 31 October 2026 (12,916 addresses), its
nodes seeing 181,461 BTC and US$ 20.6bn in
total; Crypto Economy, last verified 7 December
2026, still lists the 1 November 2026 report as
latest; a fresh reading of the OKX detail page
(Backcom.io) still dates its ratios to the
1 November 2026 report — BTC 108% (account
assets 156,609; wallet assets 169,755), ETH
101%, USDT 106%, USDC 100%, with a headline of
US$ 33.87bn across 21 assets. One discrepancy is
recorded, not reconciled: CryptoKeyhole's "OKX
says it holds" is 162,592 BTC (31 October file,
all networks), while Backcom's wallet-assets
figure for the same report is 169,755 BTC — the
two counts differ, and neither is used here as
the other's check. The 50th report is now more
than five weeks past the 31 October file, against
a monthly pattern of 2 October and 31 October.
The custody move announced 5 December (Star Xu)
therefore still has no snapshot reflecting it.

**Bybit — the scope came back.** Bybit's 43rd
report (snapshot 1 December 2026) restores
USDe: about 737 million tokens, up 34.39% from
27 October (CoinCentral, citing Wu Blockchain).
Customer bitcoin is about 66,800 BTC, up 2.47%
from 24 November; ether is up 9.11%; USDT is
down about US$ 231m. The omission lasted exactly
one snapshot and was reversed with no
explanation. (Correction, round 63: §9.5.14
called the 24 November snapshot report "#43";
it was #42 — crypto.news, 1 December 2026 —
and #43 is the 1 December snapshot. Implication
18 stands: the scope moved twice in two
snapshots, silently both times.) The round-53
open item is closed: USDe is back in scope.

**River — the technical details arrived, with a
new proof of reserves.** River's updated reserve
disclosure (15:29 UTC, 5 December 2026) shows
33,114.43 BTC in assets against 32,918.09 BTC
in customer liabilities — about 100.6%
(CoinInsider, reading river.com/reserves). The
nine new SegWit addresses took the 32,231.62
BTC in a single transaction on 5 December; about
20,000 BTC went to one address and about 10,000
to another, the rest split across seven smaller
ones. River says the system took a year to
build, that this is its second reserve-address
rotation in 2026 (the first was in August), and
that the new practice avoids keeping cold-storage
funds at addresses whose public keys have
already been revealed — the quantum rationale,
shared with Binance's and OKX's moves this
month. Binance Research (10 November 2026) is
the number behind the concern: about 7.12
million BTC — 35.4% of issued supply — had
exposed public keys. Two caveats stay open.
First, concentration is reduced, not removed:
two addresses still hold about 30,000 of the
32,231 BTC. Second, River avoids proving
control by transactions that would reveal the
public keys — which leaves the proof-of-control
question open, since a signature is itself a
revelation of the key it proves. The new
addresses are now listed on River's own proof-of-
reserves page, which is the confirmation the
round-53 open item asked for; how control of a
never-exposed key is demonstrated without
exposing it remains a design question, not a
settled practice.

**Bitget — the 49th report, now with its own
numbers.** Bitget's press release of 7 December
2026 confirms the 49th report (snapshot 13
November 2026, UTC+8): 47 asset categories, up
from 19 in September and 4 when monthly
disclosure began in December 2022, with an
overall reserve ratio of 124% — BTC 127%
(34,343.04 BTC held), ETH 103% (230,462.75
ETH), USDT 114% (861,904,718.19), USDC 119%
(220,205,409.53). New categories include BGBTC,
rMSTR and PAXG. The movement figures from round
53 (BTC +11.6%, ETH +7.0%, USDC +45.9% vs the
previous period) are the same report, now
anchored to its own release. No 50th report has
appeared. The contrast with Bybit is the
lesson: scope moved both ways this month — one
exchange widened it from 19 to 47 assets, the
other narrowed it for one snapshot and then
restored it. A proof's scope is a moving part,
and only versioning makes the movement visible.

**Kraken — the date label finally renders.**
Read live 9 December 2026, 12:38 -03 (same
browser task): the "Snapshot date" field now
displays "September 30, 2026", with a "Select
audit" selector. The open item from rounds 43
and 53 is closed — the date rests on a rendered
label now, not on the ratio set, and it confirms
30 September 2026. The ratios are unchanged
(BTC 103.2%, ETH 100.7%, SOL 101.7%, XRP
102.7%, ADA 100.9%, USDC 105%+, USDT 105%+,
USDG 103.9%), and all carry an asterisk with a
footnote about possible material changes. No new
Kraken snapshot has appeared, consistent with
its quarterly cadence.

**Backpack — fifth daily snapshot, no change.**
Read live 9 December 2026, 12:38 -03 (same
browser task): snapshot "Dec 9, 2026" (Next
button disabled), total ratio 100.45%, customer
US$ 396,889,106.89, Backpack US$ 398,692,600.32,
breakdown USD 38.16%, BP 31.88%, BTC 13.48%,
Other 16.48% — identical, figure for figure, to
the round-53 read at 02:48 the same day. The
daily snapshot is stable within the day; the next
one is due 10 December.

**The tracker stays frozen, and the Brazilian
clock keeps running.** CryptoKeyhole at 14:00
UTC 9 December reads US$ 44.8bn at Binance's
published addresses (301,950 BTC, 3.31M ETH,
US$ 23.8bn stablecoins) — but its Binance lists
are still the 4/7 November ones, so the
independent check remains frozen at the same
date as the lists (§9.5.14). On the Brazilian
side, no new normative instruction under
article 90-B was found in this round's searches:
Blue Consult's conservative reading stands —
keep the current 5710/5711 routine until the
Banco Central publishes the new rule. One new
detail: all SPSAVs sit in the S4 prudential
segment from 1 January 2027 (Resolução BCB
580, via Matera). The clock now reads 22 days
to 1 January 2027.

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

### 9.8.6 Second pass — December 2026: new neighbours, and the challenge's first day

Three things arrived after round 07, and one of them is the
closest prior art BankProof has yet found.

**Pacioli — a Lean 4 formalisation of double-entry
accounting, now under way.** A project called *pacioli*
(Reservoir, `@agpalindrome`; repository
`github.com/agpalindrome/pacioli`; Apache License 2.0)
formalises double-entry bookkeeping in Lean 4, split into
two halves: the *mechanics* (Lean) and the *judgment*
(curated in the Open Knowledge Format, OKF). Its charter is
settled and the first mechanics are being built as small,
proved increments. The library is four modules, each
depending only on those before it:

- **`Entry`** — the raw data: an entry bundles an account,
  currency, value, direction (debit/credit) and time, all as
  abstract type parameters; it fixes a *value contract* (a
  value is a nonnegative, ordered, additive magnitude), so
  negative money is unrepresentable and direction cannot hide
  in a sign.
- **`Aggregation`** — totals by currency and direction, with
  lemmas proving they are a list homomorphism (empty list to
  0, concatenation to +, invariant under reordering).
- **`Transaction`** — a list of entries bundled with a proof
  that it balances *per currency* (total debits equal total
  credits in each currency). Because the proof is a field of
  the type, an unbalanced transaction cannot be constructed
  at all — the trial-balance identity (Pacioli, 1494) made
  unrepresentable, not merely checked.
- **`Classification`** — a fixed mechanical taxonomy
  (`AccountClass` = asset or claim; a claim is a liability or
  equity) plus the normal-balance convention; the
  account-to-class assignment enters as a judgment parameter
  `classify`. On top sits the accounting equation: every
  balanced transaction moves assets and claims by equal
  amounts (Δassets = Δclaims) — a corollary of balance.

The design discipline is stated as six principles, the
load-bearing one being that *policy never leaks into Lean
types*: if a Lean type could only be constructed by making a
policy choice, that choice belongs in OKF instead. Everything
the kernel touches is a total function of explicit data
inputs — no hidden policy, no I/O, no ambiguity.

What this changes for BankProof: pacioli proves things about
*journals and transactions*, not about snapshots, sum trees
or proof objects — so the gap stated in §9.8.5 still stands.
But it is now the best template for BankProof's own Lean
layering. Two borrowings are recorded as project readings,
not facts: (a) the module shape Entry → Aggregation →
Transaction → Classification maps onto BankProof's own
stack (leaf → tree → snapshot → ratio predicate), and the
"unbalanced transaction cannot be constructed" pattern is
the model for making an *invalid snapshot* unconstructible
in `formal/BankProof.lean` rather than merely checked; and
(b) the mechanics/judgment seam gives a cleaner statement
of design policy 2 in §9.8.5 — the Basel ratio thresholds
are *judgment* (policy, and they change), while the
arithmetic that checks them is *mechanics* (and it does
not). The snapshot predicate should therefore take the
thresholds as parameters, exactly as pacioli's `classify`
is a parameter, rather than hard-coding them into a type.

**A working Merkle sum-tree proof of liabilities — in
zero knowledge, not in Lean.** The Rand Protocol
documentation ("A proof of liabilities",
randprotocol.org, 2026) describes a confidential program
(a Rust guest run in a zkVM) that builds a SHA-256 Merkle
sum tree over private customer balances and proves the
total is covered by a published reserve figure, without
publishing any single balance or the total. Leaves hash
`(tag 0 ‖ id ‖ balance)`; nodes hash
`(tag 1 ‖ left hash ‖ left sum ‖ right hash ‖ right sum)`;
sums are `u64` with checked addition, so overflow is a
status code, not a wrapped sum; each customer can verify
inclusion of her own leaf with a few lines of plain Python.
The page names, precisely, the attack that a bare sum tree
cannot detect and that BankProof's challenge theorems are
written to rule out: a custodian who writes a parent's sum
as *smaller* than its children's, which no customer can
detect from a single inclusion path. Here the sums are
computed by the program and the proof is cryptographic.

The distinction matters and is recorded as such: Rand
proves, by zero-knowledge execution, that *this* tree was
built correctly; it does not prove, as Lean theorems, the
general statements BankProof's challenge asks for
(inclusion soundness/completeness, root sum = leaf sum, no
double counting, omission changes the root). The two are
complementary, not substitutes — a zkVM program is a
correct *execution*, a Lean formalisation is a *theorem
about all executions*. And the completeness gap is the same
in both: the custodian chooses which accounts go in, and
only the customers checking their own leaves close it.
Round 07's open question — does a Lean formalisation of
Merkle *sum* trees exist anywhere? — is therefore still
answered **no** as of this round. The nearest Lean result
about Merkle trees is adjacent, not the same thing:

**btc-verified (McClelland, 2026).** Keagan McClelland's
Lean 4 formalisation of the Bitcoin protocol, announced on
the bitcoindev mailing list on 1 July 2026
(repository `github.com/ProofOfKeags/btc-verified`),
reports as its first result a statement about the Merkle
tree and root construction inside Bitcoin blocks — that a
Merkle root uniquely identifies the Merkle tree from which
it was derived. That is a Lean theorem about *plain*
Merkle trees (hashes only, no sums); it does not cover sum
trees, and it is cited here as the closest existing Lean
work on the tree side of the challenge, not as a solution
to it.

**Accountable distribution of machine-checked evidence.**
Olaf Horvath's "Accountable Distribution of
Machine-Checked Correctness Evidence: A Transparency Model
and the Lean Transparency Log" (July 2026, revised August
2026, v0.12) studies how a lightweight consumer can obtain
precise, accountable assurance about a deterministic Lean
proof replay without executing the verifier: a specialised
operator replays once and publishes a structured
observation through a signed, append-only log; consumers
verify a signed tree head and a logarithmic inclusion
proof (an RFC 9162 Merkle tree), pin history, and apply
their own policy to the exact reported axiom-name sets for
each theorem. The paper instantiates the model as the Lean
Transparency Log, with a live deployment over four
production Ed25519 codebases and the verification path of
SLH-DSA (FIPS 205), and a Lean mechanisation of the
accumulator's own security arguments (61 human-reviewed
certificates). This is a reading for BankProof's proof
object, not a fact about it: a BankProof snapshot's
`#print axioms` output — the exact axiom set a solution
depends on — is exactly the kind of claim the Transparency
Log is built to distribute accountably, and the log's
collision-extracting arguments for inclusion and
consistency are the same shape as the arguments BankProof
needs for its own hash-chained snapshots.

**The challenge's first day.** GitHub Issue #1 ("Challenge:
prove the Merkle sum-tree theorems in Lean 4 (no
`sorry`)") was published on 2026-12-07 at 02:58 UTC. As of
~19:37 UTC on 7 December 2026 — about seventeen hours
later — it has **zero comments and zero pull requests**
(checked directly against the GitHub API this round).
That is expected, not a signal: a seven-theorem
formalisation challenge is measured in weeks, and the
first day of a public challenge is normally silent. The
challenge stays open; the next check is a later round's
job, not this one's.

**Toolchain drift, recorded.** The challenge file pins
Lean 4.15.0. The current stable release is **Lean 4.36.0**
(16 November 2026). The file is self-contained — no
imports, no Mathlib — so it is *expected* to still
compile under 4.36.0, but that was **not verified this
round**: no Lean toolchain is installed on this machine.
The version pin should be re-verified (in CI or on a
machine with a toolchain) before the next upload batch
cites a Lean version. Two adjacent toolchain facts,
recorded for the same reason: Lean 4.35.0 introduced
`lake check`, which exports a development and validates
it through an isolated, sandboxed external kernel — the
mechanism by which a challenge solution's proof replay
could one day be independently checked; and two kernel
soundness bugs were fixed in July 2026 (4.32.1 on 22 July,
4.32.2 on 28 July), so any proof checked on a pre-4.32.1
toolchain would need re-checking — the BankProof files,
written in December 2026, postdate the fix.

Answers to round 07's open questions, updated: the
bookspec law structure is still a candidate for BankProof's
rule records — and pacioli's four-module shape is now a
second, arguably closer candidate. Ellerman's
multi-dimensional Pacioli group remains unexamined against
Invariant 8. And no Lean formalisation of Merkle sum trees
was found in this round either — the nearest things are a
zkVM program that executes one correctly (Rand) and a Lean
theorem about plain Merkle roots (btc-verified).

### 9.8.7 Third pass — December 2026: the toolchain check, and the neighbours' second month

This round closed round 19's open toolchain items by
actually running Lean, and it found one real defect in
the repo's own files.

**The challenge file compiles under both toolchains.**
`formal/BankProofChallenge.lean` was compiled directly
this round, on this machine, under the pinned
Lean 4.15.0 and under the current stable Lean 4.36.0
(16 November 2026): in both cases it exits 0 with
exactly nine `sorry` warnings (lines 208, 218, 236, 251,
264, 274, 287, 299, 314) — confirming the claim in
Issue #1. The toolchain drift recorded in §9.8.6 is
therefore closed for the challenge file: the pin is
4.15.0, the file is verified under 4.36.0, and no
re-verification is owed. Lean 4.37.0 is still a release
candidate as of 8 December 2026 (rc2 shipped 2 December
2026); there is no stable 4.37.0 to track yet.

**The sketch file does not compile under its own pin —
a correction to round 19.** `formal/BankProof.lean`
(the 53-line sketch of the snapshot invariants) **fails**
under Lean 4.15.0: exit 1, `typeclass instance problem
is stuck` at line 23, column 13, in the `cet1RatioOk`
definition. Round 19 described the file as "53 lines,
definitions only, 0 `sorry`" without compiling it; that
description was true as text, but the file never
elaborated under the toolchain the challenge pins. The
same file **compiles cleanly under Lean 4.36.0**
(exit 0, no errors, no warnings). A minimal
reproduction isolates the cause: under 4.15.0, a bare
`lean` invocation (no imports) cannot synthesise
`OfNat Rat`, `LT Rat` or `HDiv Rat Rat` for the ratio
literals — even `import Lean` does not supply `LT Rat`.
Under 4.36.0 the same definitions elaborate, so the
sketch was effectively written for a newer toolchain
than the one the repo pins. The file itself was **not**
modified in this round (research rounds change
documentation only); the fix is recorded as an open
item — bump the pin to 4.36.0 for the sketch, or give
the file a Mathlib import, or rework the ratios to
avoid `Rat` arithmetic. Until one of those lands, the
honest statement is: the challenge file is checked
under both 4.15.0 and 4.36.0; the sketch file is
checked under 4.36.0 only.

**`lake check` works on the challenge file — all five
kernels accept.** The mechanism described in §9.8.6 was
run end to end this round, in a scratch Lake project
(4.36.0) containing a copy of the challenge file:
`lake check --inadvisably-no-sandbox` reports "Lean
default kernel accepts the solution" and "Uses no
axioms", and `lake check --paranoid` reports acceptance
by all four additional kernels — lean4lean, nanoda,
con-leche and con-ron — plus the default kernel. Two
qualifications, both recorded exactly: first, the plain
`sandboxed` `lake check` fails in this VM
(`bwrap: Can't mount proc on /newroot/proc: Operation
not permitted`), so the runs used
`--inadvisably-no-sandbox`, which the tool itself warns
is "not trustworthy" — the result demonstrates the
mechanism, it is not a trust-grade check in this
environment; second, con-leche and con-ron each report
"accepted 0 declarations", which is what the export of
a file whose seven theorems are all still `sorry`
contains — the kernels accepted the proved part, not
the challenge. The primary source for the mechanism is
now read directly: Leonardo de Moura, "Lean Now Ships
with Verified Kernels" (15 October 2026). `lake check`
exports a development and rechecks it with
`leanchecker`, the official kernel without the
surrounding tooling, inside a sandbox; `--paranoid`
adds the four extra kernels and a variant of the
official kernel built with a hardened memory allocator,
which turns memory corruption into a checked abort.
Con-leche — the first Lean kernel written in Lean and
proven consistent, implemented and proven consistent
by Claude (Fable and Opus) under Joachim Breitner's
supervision at the Lean FRO — executes 0.69x the
instructions of the official kernel on the full Mathlib
export and checks it in about 100 seconds on eight
threads. Verification of lean4lean is expected "in the
next few months" (October 2026), which would make
three verified kernels in the distribution. De Moura
also records the scale problem BankProof's own
snapshot design will eventually meet: Anthropic's
formalisation of Fermat's Last Theorem is over 13M
lines of code, Mathlib 2.5M, Tau Ceti over 3M, and one
repository above 50M — binary export formats and
incremental checking with external checkers are still
to come.

**The challenge is still untouched.** Issue #1,
published 7 December 2026 at 02:58 UTC, has **zero
comments and zero pull requests** as of ~04:37 UTC on
8 December 2026 — about twenty-six hours after
publication (issue page read directly; pull-request
list read via the GitHub connector). Still expected,
not a signal.

**Pacioli is dormant.** The repository's last commit
is 20 August 2026 (`chore(ci): wire the shared vale
prose gate into nix flake check (#53)`); no commit
since, and the Reservoir page text is unchanged from
round 19. The closest prior art has stalled for over
three months; BankProof's Lean layer cannot wait on
it. No change to §9.8.6's description of pacioli's
content is needed — only its status, now recorded.

**btc-verified: the repo state, new to these docs.**
Round 19 read only the July announcement; this round
read the repository (last commit 16 November 2026,
merge of PR #256). The project now has six proved
directories — `Serialize/` (encoder/decoder pairs
with machine-checked round-trip and unique-encoding
proofs, including CompactSize), `Crypto/` (computable
SHA-256 against published test vectors; Bitcoin's
Merkle tree with proofs of exactly what a root does
and does not commit to, including the defence against
the CVE-2012-2459 duplication attack), `Transaction/`
(legacy and SegWit forms, verified serialisation both
ways, transaction ids proved binding),
`Block/` (every byte parses through a verified codec
checked against real mainnet blocks; block hashes
proved binding; the coinbase SegWit witness commitment
provably binds every witness; a chain's tip hash
provably commits to its whole history), `Script/`
(Script programs as the raw bytes consensus validates)
and `Impl/` (functions transcribed from Bitcoin Core's
own source and proved against the specification,
starting with its Merkle-root computation). The
verified decoders and computable hashes run against
actual mainnet blocks at build time, and an axiom
audit fails CI if any headline theorem depends on an
unproved assumption. Two items from the project's
research blog are recorded because they touch
BankProof directly. First, the October–November 2026
collision fix (PR #256, commit 25 October 2026):
the previous global `Sha256.Collision` hypothesis
held by pigeonhole, so every binding theorem ending
in `∨ Sha256.Collision` was provable without its
hypotheses — the fix scopes each collision witness to
the compared inputs and preserves positions through
Merkle paths, chain depths, transaction indices and
witness layers, with audited regressions showing that
global collision existence and cross-position
collisions cannot satisfy the binding conclusions.
Second, the September 2026 post "The Myth of the Valid
Transaction" proves an accounting identity for the
UTXO set: for a transaction satisfying the
transaction-local and contextual premises, the
resulting state provably conserves value — an ordinary
transaction cannot increase the total value held in
the UTXO set. The project's stated direction is a
minimal consensus model anchored to Bitcoin Core via
the libbitcoinkernel interface, with differential
fuzzing (bitcoinfuzz) as the faithfulness benchmark,
and milestones in dependency order toward
machine-checked proofs of the 21-million-coin cap and
of fork choice selecting the valid chain with the most
work.

**The Transparency Log, revised.** Horvath's paper is
now at v0.14 (revised August 2026; round 19 cited
v0.12). The live log holds nineteen leaves, including
eleven certificates over the SLH-DSA-SHA2-128s
verifier, and since tree size 14 every signed head
additionally carries a deterministic SLH-DSA
co-signature produced with the parameter set whose
verification path the log itself attests. The paper
also records, explicitly, that differential testing
exposed a model/implementation divergence — on
malformed size claims the deployed iterative
consistency verifier was not extensionally equal to
the recursive model proved in Lean — since closed.
The full paper was still not read in full this round
(abstract and summary only); the version and leaf
counts above come from the abstract as published.

**bookspec: no change.** The specification still lists
laws 1–39 with the same structure as rounds 07 and 19;
nothing new to record.

**No Lean formalisation of Merkle sum trees exists —
third check.** Re-searched this round: the nearest
things remain a zkVM program that executes one
correctly (Rand), a Lean theorem about plain Merkle
roots (btc-verified), and now one more adjacent paper
— Bateni & Kambakhsh (Nobitex Labs, October 2024),
"Understanding Leaf Structures: How Merkle Trees
Maintain Privacy in Liabilities", which keeps the
total private by putting it in a last right leaf and
proving its correctness with a zero-knowledge circuit
(no negative balances, sum computed correctly),
rather than by publishing it. That is a privacy
technique for sum trees, not a Lean formalisation of
one, and it is cited as such.

**Ecosystem context (secondary coverage, not
BankProof facts).** Two December items show where the
Lean world moved this month. Google DeepMind quietly
published "Formal Papers" on GitHub between 2 and
4 December 2026: Lean 4 formalisations of published
research papers, generated autonomously by AI
(Gemini 4 in the metadata of 27,286 of them), across
42 period repositories plus a shared library,
PaperLib — an i10X count of the metadata files on
5 December 2026 found 27,939 papers, 237,968 Lean
files, every proof kernel-checked with no `sorry`,
1,109 entries carrying a "Refuted Key Results"
section; the README itself says to expect mistakes,
no human reviewed the translations and the authors
were not contacted, and a later count the same day
found the total already down to ~25,051 after
removals. And on 20 November 2026 Levent Alpoge
released a Claude-assisted Lean 4 library claiming a
proof of the Riemann Hypothesis (17,374,215 lines,
175,187 files), with a joint statement from the Lean
and Mathlib communities. Both are recorded here as
context for what "machine-checked" now means at
scale — and as a warning: a kernel-checked proof
whose statement was written by an AI is only as good
as the statement, which is exactly the gap BankProof's
challenge tries to close by stating its theorems in
prose first (paper, Section 5) and in Lean second.

**Readings for the project (not new facts,
interpretation).** Three. First, the `BankProof.lean`
failure is a small-scale version of the project's own
thesis: an uncompiled sketch is a claim, not a proof
object — and the repo had no gate that would have
caught it, because nothing compiles the sketch. Every
`.lean` file in the repo should be compiled in CI
under the pinned toolchain; the challenge file passes
that bar, the sketch did not, and the defect was only
found because this round ran the compiler instead of
reading the file. Second, `lake check --paranoid`
gives the challenge a real acceptance procedure — a
solution PR can be rechecked by five independent
kernels — but the sandbox failure in this VM is a
reminder that the check's trust depends on the
environment running it; a solution accepted here
should be rechecked in CI, sandboxed, before merge.
Third, btc-verified's collision-scoping fix is
directly relevant to BankProof's challenge
statements: any formalisation that states binding as
"equal roots imply equal sums, unless a collision
exists" can be vacuously provable if the collision
hypothesis is global. BankProof's challenge states
`root_hash_determines_sum` under the stated
`HashAssumptions` hypotheses — those statements
deserve a re-read for the same trap in a later round,
before anyone claims the binding theorem is proved.

### 9.8.8 Fourth pass — December 2026: the vacuity re-read, and the neighbours' third month

This round closed the open item round 28 left behind —
the re-read of the challenge statements for the
global-collision vacuity trap — and re-verified the
toolchain, the challenge's untouched status, and the
neighbours. No new defect was found in the repo's own
files this round; one correction to round 28 was
registered (the Horvath paper is v0.15, not v0.14).

**Toolchain re-verified; the 4.37.0 watch closes for
now.** `formal/BankProofChallenge.lean` was compiled
directly this round, on this machine, under the pinned
Lean 4.15.0 and under the current stable Lean 4.36.0:
in both cases exit 0 with exactly nine `sorry`
warnings (lines 208, 218, 236, 251, 264, 274, 287,
299, 314) — the same result as rounds 19 and 28. The
sketch file `formal/BankProof.lean` is unchanged in
behaviour: it still **fails** under 4.15.0 (exit 1,
`typeclass instance problem is stuck` at 23:13) and
still passes under 4.36.0 (exit 0). The fix — bump
the pin, add a Mathlib import, or rework the ratios
off `Rat` — remains open, and remains a documentation
matter here, not a code change. **Lean 4.37.0 stable
has still not been released**: the GitHub API's
latest-release endpoint, read directly this round
(8 December 2026, 09:37 America/Sao_Paulo), returns
tag `v4.36.0`, published `2026-11-16T15:45:27Z`,
`prerelease: false`, `draft: false`. The newest
pre-release is still rc2 (2 December 2026). When a
stable 4.37.0 lands, the challenge file is owed a
re-verification under it.

**The vacuity re-read — round 28's open item,
closed.** The btc-verified fix (PR #256) was a
*global* collision hypothesis — a `Sha256.Collision`
held by pigeonhole — that made binding theorems
vacuously provable. The question was whether
BankProof's challenge has the same shape. It does
not, on three independent grounds, all checked this
round. First, structure: `HashAssumptions` is a
`structure` passed as a *local hypothesis* (`hH`) to
each binding theorem; the file contains no `axiom`
declaration at all, and the hypotheses are
*injectivity* statements, not existence-of-collision
statements — there is nothing in the file that could
hold a collision. Second, axioms: `#print axioms`
was run this round under 4.36.0 (scratch copy of the
challenge file with the print commands appended):
`root_hash_determines_sum` depends on axioms
`[sorryAx]`, `inclusion_soundness` on `[sorryAx]`,
and the proved `snapshot_decidable` on no axioms at
all. The only axiom in play is the placeholder the
`sorry`s themselves introduce; nothing else is
smuggled in. Third, satisfiability: the three fields
are jointly satisfiable — a Cantor pairing gives an
injective map `Nat × Nat → Nat`, and parity
separation (leaves even, nodes odd) satisfies
`disjoint` at the same time. That is a standard
mathematical argument, and it is recorded here as
reasoning, **not** as a machine-checked fact: two
attempts to machine-check the witness failed, and
the failure is informative. Lean core 4.36.0 has no
pairing function available without imports —
`Nat.pair` is an unknown identifier with no imports,
and `Encodable.encode` is unknown even with
`import Lean` (both live outside core). So a
machine-checked witness would need a hand-rolled
pairing or a Mathlib import, and the challenge
file's no-import rule is what blocks it, not the
assumptions. One scoping note for a future revision:
`leaf_inj` and `node_inj` quantify over *all* `Nat`
values, stronger than needed — only the values that
occur matter — and `disjoint` is likewise global.
Strengthening a hypothesis does not make a theorem
vacuous; it makes it conditional on more. Scoping
the assumptions to occurring values would complicate
the statements for no binding gain, and is not
recommended. **Verdict: the challenge statements are
non-vacuous conditional theorems; the re-read is
closed.** The remaining risk is the documented one:
a real hash satisfies injectivity only
computationally, never unconditionally.

**The challenge is still untouched.** Issue #1 was
checked directly this round via the GitHub connector
(comments and pull requests, all states): zero
comments, zero pull requests, ~34 hours after
publication (2026-12-07T02:58:32Z). Expected, not a
signal — but the counter is now 34 hours, and the
challenge has still had no reader at all.

**The neighbours' third month.** pacioli is still
dormant: last commit 20 August 2026 (#53), no change.
btc-verified is unchanged: last commit 16 November
2026 (the PR #256 merge). bookspec is unchanged in
structure — laws 1–39, same as rounds 07, 19 and 28
— but this round's check surfaced a detail worth
recording: its `Audit.lean` prints the axioms of
every audited theorem, and its checker requires them
to be only `propext`, `Quot.sound` and
`Classical.choice` — the same three standard axioms
BankProof's challenge allows. The axiom discipline
BankProof states in prose, bookspec enforces in CI.
The Horvath paper is now **v0.15** (August 2026, DOI
10.5281/zenodo.22057482 — the correction to round 28,
which cited v0.14), and the live Lean Transparency
Log still holds **19 leaves, tree size 19**
(ltl.zkdefi.org, read directly 8 December 2026,
12:39 UTC). The live page adds a war story this
round's earlier reads had not surfaced: the
mechanised model caught the deployed verifier
omitting a single condition of RFC 9162 — **3,867
wrong acceptances across 73,573 adversarial cases,
zero after the fix** — and the log keeps its bad
days: leaves 0–3 are historical audit-failure
attestations, retained forever, and the provider
Merkle-verified its own signing library's leaf
(index 13, 44/44 certificates) before signing the
head. **No Lean formalisation of Merkle sum trees
exists — fourth check.** The nearest neighbour was
re-read this round: the Rand Protocol proof-of-
liabilities documentation describes a fixed
32-leaf SHA-256 Merkle sum tree (domain-separation
bytes 0 for leaves, 1 for nodes), built inside a
zkVM program that proves the sums are computed
correctly — and it states, explicitly, the attack a
bare sum tree cannot detect: a custodian who writes
a parent's sum smaller than its children's, which no
single inclusion path can catch. That is the same
attack class BankProof's design closes by
construction (`treeSum` is a derived function, not
a stored field; Theorems 3 and 5), and the Rand doc
is now the clearest published statement of why the
closure matters.

**The ecosystem, December 2026.** The Riemann
verification finished end to end: Andrew Sutherland's
MIT page records the Lean default kernel and the
paranoid kernel both accepting the full export
(22–23 November 2026), `lake comparator` (v4.36.0)
passing end to end on 25 November, lean4lean
passing module by module over all 175,187 modules,
and Waterloo clearing the 76K-line compact edition
across all six checkers. The Clay Mathematics
Institute's statement of 4 December 2026 calls the
announcement a moment of enormous historic
significance while affirming that the Millennium
Prize rules — qualifying publication, two years,
broad acceptance flowing from understanding — still
apply, and its problem page still lists the Riemann
Hypothesis as Active. Alpöge announced more on
7–8 December (abc over number fields, Vojta's
conjecture, effective Mordell) — Lean statements
only, no released proofs. Nature published a guide
to Lean on 3 December 2026, and Papex Labs re-ran
the Lean code behind 55 AI-assisted claims on 2–3
December across twenty Lean versions (4.27.0 to
4.37.0-rc1), recording what "checked in Lean"
covers — and what it does not. DeepMind's Formal
Papers moved fast and then shrank: 27,939 papers
counted 5 December, **25,031 on a recount of 6
December — 2,909 removed, about 10.4%, with no
explanation from DeepMind** — and a count of 8
December puts the collection at roughly 270 million
lines of Lean (~190M across ~25,000 papers, ~80M
in PaperLib). One real correction did surface on
6 December: a number theorist pointed to a paper
whose notes fix three small errors in the source.
lean4lean's own verification has no new status since
de Moura's October 2026 post ("in the next few
months"); what is new is the scale at which it has
now been exercised — the full Riemann export, module
by module, in November.

**Readings for the project (not new facts,
interpretation).** Three. First, the vacuity re-read
verdict is worth stating as a rule: every
formalisation that takes "no collision" as a
hypothesis should ship the satisfiability witness
alongside it, or a reviewer cannot tell a
conditional theorem from a vacuous one. BankProof's
challenge passes the test — the witness exists
mathematically — but it passes it in prose, not in
Lean, because core Lean has no pairing function to
write the witness with. That gap should be closed
before a solver needs a concrete hash, not after.
Second, the pairing-function gap is a small parable
about the no-import constraint: the rule keeps the
challenge file barrier-free (plain `lean`, no
project, no dependencies), and the same rule
forbids the very tools a solver would reach for
first. If a solution ever needs a concrete hash
function, the file will need either a hand-rolled
pairing or a relaxed import rule — a decision to
make deliberately, not to discover mid-solution.
Third, Rand Protocol and the LTL point the same
way from opposite directions: Rand states the attack
a bare sum tree cannot see, and the LTL's 3,867
wrong acceptances show a mechanised model catching
what adversarial testing missed. The Lean layer's
value is in the properties testing cannot see — a
smaller parent sum, a missing RFC condition — not
in re-checking arithmetic. That is also why the
challenge's hardest theorem is inclusion soundness,
not the ratio checks.

**Correction registered this round.** Round 28 cited
the Horvath paper as v0.14. The live LTL site now
lists the paper as **v0.15** (August 2026, DOI
10.5281/zenodo.22057482); v0.14 is superseded. The
leaf count (19) and the SLH-DSA co-signature
behaviour (since tree size 14) are unchanged.

### 9.8.9 Fifth pass — December 2026: the satisfiability witness, machine-checked with zero axioms

This round closed the open item round 36 left behind
— the machine-checked satisfiability witness for
`HashAssumptions` — and it closed it in the
strongest form available: the witness is proved in
Lean core with **no imports and no axioms at all**.
The file is preserved as a research artifact,
`docs/research/2026-12-08-round-46-witness.lean`,
and compiles clean under plain `lean` with exit 0
under three toolchains — 4.15.0 (the challenge's
pin), 4.36.0 (current stable) and 4.37.0-rc2 — with
`#print axioms hashAssumptions_satisfiable`
reporting "does not depend on any axioms" under
all three.

The construction. Triangular numbers are defined
by recursion, `tri (n+1) = tri n + (n+1)`, so no
division is used anywhere. The pairing is
Cantor-style, `pair a b = tri (a+b) + b`, and its
injectivity follows from the two-sided bound
`tri (a+b) ≤ pair a b < tri (a+b+1)` plus strict
monotonicity of `tri`, proved by induction on
`Nat.le`. Domain separation needs no parity
reasoning: the witness hashes tag the pair,
`hl id bal = pair 0 (pair id bal)` and
`hn h₁ s₁ h₂ s₂ = pair 1 (pair (pair h₁ s₁)
(pair h₂ s₂))`, so a leaf hash and a node hash
differ already in the tag, and `Nat.noConfusion`
closes the disjointness case. The witness is a
pair of `Nat → Nat` functions, not a claim about
any real hash: it shows the assumption structure
is jointly satisfiable, which is exactly what the
vacuity re-read of round 36 required — a
conditional theorem whose hypotheses can hold.

Three core-Lean findings fell out of the
construction, each verified by a minimal test
file this round. First, `by_contra` is **not**
in Lean core — it is a Mathlib tactic; the
no-import file proves the same step from
`Nat.lt_trichotomy` instead. Second, **`omega`
proofs depend on `[propext, Quot.sound]` even in
core Lean**: a one-line `n < n + 1` proved by
`omega` carries both axioms, while the same fact
proved by `Nat.lt_succ_self` carries none — so
the witness avoids `omega` throughout. Third,
**`Nat.add_left_cancel` and
`Nat.add_right_cancel` in Lean core depend on
`propext`**; the witness replaces them with
two-line induction proofs (`add_left_cancel'`,
`add_right_cancel'`), which are axiom-free. Two
smaller gaps: `Monotone` and
`Nat.monotone_nat_of_le_succ` are unknown in
core Lean without imports, and `cases <term>
with` fails where `cases <hypothesis> with`
succeeds — the scrutinee must be a local
hypothesis for the `with` alternatives to parse.
The first version of the witness, using parity
(`2 * pair …` vs `2 * pair … + 1`) and `omega`,
compiled but depended on `[propext,
Classical.choice, Quot.sound]`; the tag version
with explicit lemmas removes all three.

Toolchain re-verified this round. The challenge
file is unchanged: exit 0, nine `sorry` warnings
on the same lines (208, 218, 236, 251, 264, 274,
287, 299, 314), under 4.15.0, 4.36.0 and
4.37.0-rc2. The sketch `formal/BankProof.lean`
still fails under its own pin (4.15.0, stuck
typeclass, 23:13) and still passes under 4.36.0 —
and now also under 4.37.0-rc2. Lean 4.37.0
stable is still unreleased: the GitHub API's
latest-release endpoint, read directly this
round, returns v4.36.0 (published
2026-11-16T15:45:27Z, prerelease false), and the
releases list shows v4.37.0-rc2 published
2026-12-02T16:48:34Z. Issue #1 is still
untouched: zero comments, zero PRs, about 44
hours after publication (2026-12-07T02:58:32Z).

Neighbours, fifth check. pacioli is dormant
(last commit 20 August 2026, #53); btc-verified
is unchanged (last commit 16 November 2026, PR
#256 merge). bookspec is unchanged: the front
page at git.swaits.com still lists laws 1–39
(`spec/laws.md`), the Lean theorems as
`Bookspec.law_*`, and the `Audit.lean`
requirement that every audited theorem's axioms
be only `propext`, `Quot.sound` and
`Classical.choice`; the commit log was not
visible from the front page this round, so no
latest-commit date is recorded. Horvath's paper
is confirmed at v0.15 on the live LTL site
(August 2026, DOI 10.5281/zenodo.22057482, 25
pages); the live log still has 19 leaves, tree
size 19, log id `205e4c389cb143e0…`. New detail
from the live page: leaf 18 attests the
SLH-DSA implementation (`fips205-slhdsa-verified`,
11/11 certificates proven) and the accumulator
itself is attested at 61/61; the RFC 9162 war
story is confirmed on the page (3,867 wrong
acceptances across 73,573 adversarial cases,
zero after the fix).

Ecosystem. lean4lean's own verification has no
new status since de Moura's October 2026 post
("in the next few months"); what is new is the
scale at which it has now been exercised — the
full Riemann export, module by module, in
November, with the four checkers accepting
within about eight hours (secondary coverage:
nanoda 27m42s; con-leche 3m15s for 1.468
million declarations). The same coverage
records that in July–August 2026 AI systems
built false proofs that Lean's official kernel
accepted, by seven routes — two of which also
got past the main second checker of the time —
which is why 4.35.0 ships four extra kernels.
Alpöge's 7–8 December announcement is now
concrete: abc over number fields, effective
Roth, effective Mordell, Vojta, effective
Zilber-Pink for mixed Shimura varieties, a
candidate notion of absolute shtuki, and a new
proof of ERH/Artin/Dedekind — but the public
artifact is 41 Lean files, 7,424 lines, with
theorem statements only and every proof
replaced by `sorry`, the key new definition
withheld, and the proofs promised "out soon"
(secondary coverage; the author says some
statement files still contain errors). DeepMind's
Formal Papers keeps moving: recounts put it at
25,031 works (FourWeekMBA, 6 December) and
24,504 (joho-todai, 6 December 00:16 UTC),
against 27,939 counted on 5 December — and one
count breaks the 24,504 down as 18,152 papers
with notes on differences in statements, 5,076
with standard Lean axioms only, 1,256 with
notes on formalization, and 20 using a cited
theorem as an unproved axiom; 1,109 papers
carry a refuted-results section; a line count
of 8 December puts the collection at roughly
270 million lines of Lean (~190M across ~25,000
papers, ~80M in PaperLib).

**Readings for the project (not new facts,
interpretation).** Three. First, the vacuity
rule round 36 stated — every formalisation that
takes "no collision" as a hypothesis should ship
the satisfiability witness alongside it — is now
discharged in the strongest form: zero axioms,
not merely satisfiable. The witness can now be
appended to the challenge file as an appendix,
so a solver meets the assumption structure
already inhabited instead of merely asserted;
that merge is a decision for a round allowed to
touch `formal/`, not this one. Second, the
no-import constraint has a now-measured price:
three core gaps (`by_contra`, pairing, and the
`omega`/cancel-lemma axiom footprints) each cost
a workaround, and the workarounds are the kind
of thing a solver would also have to discover.
The constraint is worth keeping — it is what
makes the challenge barrier-free — but its price
should be documented as a known cost, and the
witness file is the documentation. Third, the
abc episode is a live demonstration of the
`sorry` problem at world scale: 41 files of
statements with `sorry` are a claim, not a
proof, and the discipline the challenge
enforces — no `sorryAx` in `#print axioms` —
is exactly what separates Alpöge's Riemann
release (17.4M lines, four independent
checkers) from the abc release (7,424 lines,
zero proofs). The seven false-proof routes are
the same lesson from the other side: a kernel
can be wrong, which is why the project checks
its files under several toolchains and why
`lake check` matters when it lands.

**Open / unresolved.** `formal/BankProof.lean`
fix (bump the pin to 4.36.0 for the sketch, add
a Mathlib import, or rework the ratios off
`Rat`) — not done in this round (docs-only
mandate); the file currently compiles only
under ≥4.36.0 as written. The witness is not
yet merged into the challenge file — it lives
as a research artifact; merging it needs a
round allowed to touch `formal/`. Lean 4.37.0
stable release — watch; the witness and the
challenge already compile under rc2. lean4lean
verification completion ("in the next few
months", de Moura, Oct 2026) — watch; no new
status this round. Horvath paper still not
read in full (abstract, live site and summaries
only). Sandboxed `lake check` unusable in this
VM (bwrap / proc mount denied) — CI, not this
machine, is where a trust-grade check should
run. Rand Protocol docs not re-read this round.
Issue #1 still untouched. No real bank data, no
solvency claim about any named bank — per the
rules.

### 9.8.10 Sixth pass — December 2026: the Horvath paper read, lean4lean published, bookspec grows to 47 laws

This round closed the open item round 46 left
behind — the Horvath paper, until now known only
from its abstract, its live log and summaries —
and re-verified the whole toolchain under the
same three versions. The paper was read in full
(body; appendices D–E only partially examined)
through the Zenodo record preview, and its
findings are now part of the documentation
rather than a pointer to it.

**Toolchain, re-verified.** The challenge file
still compiles with exit 0 and the same nine
`sorry` warnings under 4.15.0, 4.36.0 and
4.37.0-rc2. The sketch still fails under 4.15.0
with the same stuck typeclass instance at 23:13
and still passes clean under 4.36.0 and
4.37.0-rc2. The witness file still compiles
under all three with `#print axioms` reporting
no axioms for `hashAssumptions_satisfiable`,
`pair_inj`, `tri_mono`, `add_left_cancel'` and
`add_right_cancel'`. Lean 4.37.0 stable is
still unreleased: the latest stable remains
v4.36.0 (published 16 November 2026) and the
newest prerelease remains v4.37.0-rc2 (2
December 2026), checked against the GitHub
releases API on 9 December 2026.

**Horvath (2026), read.** "Accountable
Distribution of Machine-Checked Correctness
Evidence", v0.15, August 2026, 25 pages, Zenodo
DOI 10.5281/zenodo.22057482, CC BY 4.0
(published 22 August 2026; file
`ltl-paper-v0.15.pdf`, 224.0 kB). The paper
defines *accountable replay attestation*: a
specialised operator performs an expensive
deterministic replay once and publishes a
structured observation — repository, commit,
toolchain, environment, and per theorem its
name, status and exact axiom-name set — in a
signed append-only log (an RFC 9162 Merkle
tree). A light consumer verifies a signed tree
head and a logarithmic inclusion proof, pins
the history, and applies its own policy to the
exact axiom sets. The construction does not
prove the operator's observation true; it
makes the claim immutable inside a signed
view, comparable across consumers, and
attributable when incompatible signed views
are compared. The formal core is a
transparency-of-attestation scheme (Definition
1), accountable replay distribution
(Definition 2, clauses (i)–(iv) as games in
§5.4), an inclusion theorem (Theorem 2: an
incompatible pair of inclusions extracts a
SHA-256 collision, with Bpb ≤ 2(⌈log2 n⌉ + 1)
hashes), consistency results (Theorems 6–7,
Lemma 5, the FORK game with prefix transport),
two propositions a consumer can use without
replaying (Proposition 1: reject without
replay; Proposition 2: policy separation —
signed heads impose no policy), and a
composition theorem (Theorem 8: the LTL
construction is collision-extractably
accountable, Bhist = O(ℓ log nℓ); receipt
verification costs one Ed25519 signature plus
a logarithmic number of SHA-256 hashes),
with Corollary 1. The mechanisation coverage
(Table 3) is honestly split: inclusion 61
human-reviewed certificates; consistency 6;
scheme-level games 0 — explicit reductions in
the paper, not mechanised; two-transcript
comparison 0; prefix transport 0; SLH-DSA 11
certificates (five uninterpreted hash oracles
— h_msg, f, h, t_l, t_len — and a
137-case differential test with zero
divergences, 28 s). The public log held 19
leaves at 15 August 2026 (root
`7ee23940…`, twelve retained heads); leaf 12
is the Lean mechanisation of the accumulator's
own security arguments, 222 constants
compiled, with a single project-specific
uninterpreted SHA-256 boundary axiom. Since
tree size 14 every signed head also carries a
deterministic SLH-DSA co-signature, produced
with the parameter set whose verification path
the log itself attests (leaf 18). Costs: an
Ed25519 fork replay takes about 30 minutes;
the FORK-game quotas (Table 2) run from 50 s
for one fork to two weeks for 100,000.
Accumulator property tests: 1,000 random
leaves × 10,000 random pairs, 100,000
inclusion paths, 40,000 consistency pairs,
7,500 transport pairs, 200 paths. The
paper's war story is a differential-testing
catch: in 73,573 tied-size boundary cases
there were 3,867 divergences, all one-sided —
the deployed iterative consistency verifier
accepted what the Lean-proved recursive model
rejected, because the verifier omitted the
terminal condition sn = 0 of RFC 9162
§2.1.4.2 step 7 (a valid 2 → 3 proof could be
accepted under a false 1 → 3 size claim). The
issue was closed, with a three-way regression
showing zero divergences after the fix, and
the paper reports the pre-fix measurements.
Limitations (§9, public KNOWN-GAPS file, 15
items) include trust in the operator's
observation, replay-harness integrity, the
source–binary gap, and witness/key
distribution. Consumer prototypes exist in
Rust and Python; proof portability between
RISC Zero and Betrusted differs by 27 lines.

**lean4lean, published and stress-tested.**
Carneiro's "Lean4Lean: Verifying a
Typechecker for Lean, in Lean" is now a
published paper (TYPES 2025, LIPIcs vol. 384,
pp. 2:1–2:23, 2026, DOI
10.4230/LIPIcs.TYPES.2025.2): the first
complete typechecker for Lean 4 other than
the C++ reference implementation, running
20–50% slower and usable to verify all of
Mathlib, with the verification already paying
off in one soundness bug found and fixed. The
Riemann Hypothesis verification page
(Sutherland, MIT, updated 21 November 2026)
records lean4lean (commit `67f63b0c`, built
with Lean v4.33.1) accepting all 175,187
modules of the export — 175,182 with default
settings, five hitting the default step limit
on `decide +kernel` computations. One
distribution oddity, recorded as observed
rather than explained: the GitHub API path
`leanprover/lean4lean` returns 404 as of 9
December 2026; the code evidently exists
elsewhere (the RH page cites a commit hash),
but the public repository path is not
reachable from here.

**bookspec grows: 39 → 47 laws.** The file
`spec/laws.md`, read directly through the
Gitea API on 9 December 2026, now holds 47
rows (laws 1–47), correcting round 46's
"laws 1–39, unchanged": the front page still
says "(1 – 39)" but its text is stale — the
file governs. The eight new laws (40–47)
cover rounding to a step, foreign amounts
booked at the transaction-date rate,
largest-remainder splits, equal-months
schedules, percentages, net pay, aging
buckets, and law 47, "a write is one
transaction, exactly once". The latest commit
is 21 November 2026 (`5127b5b9b110`, merge of
law 47). The axiom discipline is unchanged:
every audited theorem's axioms are only
`propext`, `Quot.sound` and
`Classical.choice`.

**Neighbours, re-checked.** pacioli remains
dormant (last commit 20 August 2026).
btc-verified is unchanged (last commit 16
November 2026, PR #256 merge). The Rand
Protocol proof-of-liabilities docs were
re-read in full and are unchanged since round
36 (last verified 30 September 2026 against
fullnode commit `48dc04b`, chain 18; same 32
leaves, 7,492 cycles, 12,489 gas). The LTL
live log is unchanged: 19 leaves, tree size
19, v0.15. Issue #1 is still untouched: zero
comments, zero pull requests, ~54 hours after
publication (created 2026-12-07T02:58:32Z,
checked 9 December 2026).

**Ecosystem.** The Alpöge abc claim is still
a claim: as of 9 December 2026 no proofs have
been released, and the statements-only archive
(41 Lean files, 7,424 lines, every proof a
`sorry`) is now confirmed by an independent
file-by-file examination (Rubinstein's
Waterloo overview: all 41 files read, not
compiled; three files on zeta and
L-functions, 38 on effective Diophantine
geometry; the proposed absolute shtuka has no
file in the archive). The claimed list has
grown since round 46: Artin holomorphy and
decidability of the Skolem problem are now
among the announced results, and the author
says he hopes other researchers will examine
the new definition in 2027. In parallel, the
resolution of singularities in characteristic
p was solved (Lean code compiles; Masullo).
DeepMind Formal Papers has no new count this
round: the last values stand (25,031 works on
6 December, ~270M lines on 8 December) and
were not re-counted. A new registry worth
watching: Palomar (palomar-registry.org),
whose first entry (SPLAT, registered 3
December 2026) records a mechanically
verified Lean proof checked by Lean's kernel
and by the independent kernels nanoda and
con-ron under Lean v4.36.0 — a comparator-run
registry of the kind the BankProof challenge
will need when solutions arrive.

**Readings for the project (not new facts,
interpretation).**

- Horvath's design is the closest existing
  answer to BankProof's distribution problem.
  The proof producer and the proof consumer
  are different parties, and the log — not the
  signature — is what lets a light consumer
  hold the producer accountable without
  re-running the replay. BankProof's proof of
  liabilities has the same shape: a heavy
  computation (Merkle sum tree plus proof)
  done once, consumed by many light verifiers.
  The pin rule is directly reusable: a
  consumer pins history and rejects any later
  view that contradicts it.
- The differential-testing catch is a warning
  for BankProof's own verification story. The
  model and the deployed verifier diverged on
  a boundary condition (sn = 0), and only
  adversarial boundary testing caught it.
  The challenge's `#print axioms` discipline
  catches missing proofs, not
  model/implementation divergence. The
  witness file and the challenge should be
  tested against adversarial boundary cases
  too, and the gap should be named where the
  challenge states its guarantees.
- The split in Table 3 — accumulator
  mechanised (61 certificates), scheme-level
  games unmechanised (0) — is an honest
  split worth imitating. BankProof should
  state explicitly which parts are
  machine-checked and which are paper
  reductions, rather than letting one
  machine-checked component stand for the
  whole.
- lean4lean's TYPES publication plus the
  Riemann stress test (175,187 modules
  accepted) strengthens the case for a
  second-kernel check on the challenge's
  eventual solutions: the infrastructure for
  it now exists and has been exercised at
  world scale.
- bookspec's growth into rounding, FX,
  payroll and aging (laws 40–47) shows the
  same pattern BankProof should expect: the
  accounting invariants that matter in
  production are the mundane ones. The
  double-entry core is necessary but not
  sufficient — a solvency proof that cannot
  state what rounding a deductible amount
  means will be asked about it by the first
  auditor who reads it.

**Open / unresolved.** `formal/BankProof.lean`
fix (bump the pin to 4.36.0 for the sketch, add
a Mathlib import, or rework the ratios off
`Rat`) — not done in this round (docs-only
mandate); the file currently compiles only
under ≥4.36.0 as written. Unchanged since
round 28. The witness is not yet merged into
the challenge file — it lives as a research
artifact; merging it needs a round allowed to
touch `formal/`. Lean 4.37.0 stable release —
watch; the witness and the challenge already
compile under rc2. lean4lean verification
completion ("in the next few months", de
Moura, Oct 2026) — watch; the TYPES 2025
paper is published but the full verification
is still pending, and the public repository
path returns 404. Horvath paper — read in
full this round except appendices D–E, which
were only partially examined. Sandboxed `lake
check` unusable in this VM (bwrap / proc
mount denied) — CI, not this machine, is
where a trust-grade check should run. Issue
#1 still untouched. Alpöge abc proofs —
watch; still statements only. No real bank
data, no solvency claim about any named bank
— per the rules.

### 9.8.11 Seventh pass — December 2026: the Horvath paper finished (appendices D–E), Geiger's forensic audit of Alpöge's 41 files, toolchain re-verified

The seventh pass of the Lean / double-entry-accounting
topic (updating round 56, the sixth pass) closes the
one item round 56 left open and adds one independent
audit of the week's most-discussed Lean artefact.

**Horvath, appendices D–E — now read in full.**
The two appendices occupy pages 24–25 of the 25-page
paper and contain no numbered theorems or lemmas; they
are two tables with explanatory paragraphs, and they
are where the paper's axiom discipline becomes
concrete enough to copy.

Appendix D, "Four Ed25519 verification tiers" (p. 24),
lists four tiers, each with its upstream Lean
declaration: T1, byte-level acceptance equation,
`verify_accepts_iff`; T2, canonical encoding lift,
`verify_accepts_iff_point`; T3, injectivity / point
equation, `verify_accepts_iff_point_eq`; T4,
constructive decompression lift,
`verify_accepts_iff_decompress`. One paragraph follows:
all four tiers share one opaque boundary — the
SHA-512 challenge hash and the selected wire-format
interfaces (§6); the arithmetic and group certificates
beneath them rest on Lean's foundational axioms alone.
The tiering is the point: a consumer who trusts only
the byte-level equation need not trust the
decompression lift, and the paper says so in the
table rather than in prose.

Appendix E, "SLH-DSA verification certificates and
their cones" (pp. 24–25), covers eleven certificates
over the extracted SLH-DSA-SHA2-128s verify path
(leaf 18): ten loop theorems plus one acceptance
characterisation, `slh_verify_128s_accepts_iff`.
The table's eight layers, with the uninterpreted
hash oracles in each certificate's cone:

| Layer | Lean declaration(s) | Oracles in the cone |
|---|---|---|
| Digit/byte plumbing | `to_int_loop_eq`, `to_byte_loop_eq`, `wots_csum_loop_eq`, `base2b_outer_loop_eq` | — (none) |
| Chain walk | `chain_free_loop_eq` | f |
| WOTS pk recomputation | `wots_loop1_eq` | f |
| XMSS Merkle ascent | `xmss_loop_eq` | h |
| FORS inner ascent | `fors_inner_loop_eq` | h |
| FORS outer loop | `fors_outer_loop_eq` | f, h |
| Hypertree walk | `ht_loop_eq` | f, h, t_l |
| Acceptance characterisation | `slh_verify_128s_accepts_iff` | all five |

The five oracles model the parameter set's SHA-256
hash-suite instantiations: `h_msg` (message digest),
`f` (chain step and FORS leaf), `h` (Merkle node),
`t_l` and `t_len` (the WOTS and FORS compressors —
two axioms over what is one Rust primitive,
deliberately conservative, with the source's naming
inversion against the standard's T_l/T_k documented
at the declarations). Beyond Lean's three foundational
axioms, each certificate's exact axiom set is the
listed oracles, enforced by the audit as set equality
in both directions — the table is machine-checked,
not documentation. The cone grows with the layer:
pure digit/byte arithmetic rests on the kernel alone;
the apex carries all five oracles.

Two structural facts in the closing paragraph matter
for BankProof. First, the acceptance characterisation
is proved directly from the verifier's structure, not
by composing the ten loop theorems — it would remain
provable if any of the ten were deleted. Second, each
loop certificate carries assurance only insofar as a
human has checked its reference fold against the
corresponding FIPS 205 algorithm. The paper is
explicit that the machine check ends where the
human check of the model begins — the same boundary
round 56 flagged from the differential-testing catch,
now stated inside the paper's own appendix rather
than inferred from it. With appendices D–E read, the
Horvath paper is now read in full (body in round 56,
appendices A–C in round 56, D–E in this round).

**Geiger's forensic audit of Alpöge's 41 files.**
Geiger, L. (2026), "Forensic Architecture, Kernel
Type-Checking Audit, and the 12 + j Ackermann
Induction Ladder of Alpöge's 41 Lean Statements",
Zenodo, published 8 December 2026, CC BY 4.0
(concept DOI 10.5281/zenodo.24977938; this version
DOI 10.5281/zenodo.24983273; files
`alpoge_41_lean_forensics_de.pdf` /
`alpoge_41_lean_forensics_en.pdf`; record verified
via the Zenodo API 9 December 2026). The audit takes
the archive as released — `statements_only.tar.gz`,
69,913 bytes, SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`,
41 comment-free Lean 4 specification files, 7,424
lines, each ending with a single `sorry` leaf — and
runs a cold kernel audit on it: all 41 files elaborate
cleanly with exit code 0 in 130.024 s under Lean
v4.36.0 + Mathlib4 (`fc4f59e5`), across 1,016 `def`,
53 `abbrev`, 49 `structure` and 47 instance-level
registrations, with a uniform axiom footprint of
`[propext, sorryAx, Classical.choice, Quot.sound]`
and zero custom axioms (findings as reported in the
paper's abstract; the paper itself was not opened
this round). The audit also reconstructs the
dependency graph from the flattened declarations —
including the minimal Weierstrass cancellation shift
n ↦ n + 5 turning tower 3 (12n + 90) into tower 3
(12n + 150) between the abc and Szpiro files — and
reports a 41-stage Grassmann exterior-power reduction
keeping the Subspace-theorem corollaries within
Grzegorczyk class E3. What the audit does not do is
what no audit of this archive can do: the proofs are
still absent, the key definition is still withheld,
and the statements' correspondence to the announced
mathematics still rests on the authors' word. Alpöge
still has no proof published as of 9 December 2026;
the Wikipedia entry on the Skolem problem now records
the December 2026 announcement with the same caveat
(formal statements released, proofs not made public,
claim not independently verified). The audit is
nonetheless the first independent, machine-checked
statement about the archive: the statements are
well-formed Lean, they elaborate, and they carry no
hidden axioms beyond `sorryAx`.

**Toolchain re-verified, unchanged.** `lean
formal/BankProofChallenge.lean` under 4.15.0, 4.36.0
and 4.37.0-rc2: exit 0, nine `sorry` warnings (lines
208, 218, 236, 251, 264, 274, 287, 299, 314) under
all three. `lean formal/BankProof.lean` under 4.15.0:
exit 1, typeclass instance problem stuck at 23:13;
under 4.36.0 and 4.37.0-rc2: exit 0, clean. Witness
(`docs/research/2026-12-08-round-46-witness.lean`)
under all three: exit 0; `#print axioms` —
`hashAssumptions_satisfiable`, `pair_inj`,
`tri_mono`, `add_left_cancel'`,
`add_right_cancel'` depend on no axioms. Lean 4.37.0
stable is still unreleased: latest stable v4.36.0
(published 2026-11-16T15:45:27Z); releases list
v4.37.0-rc2 (2026-12-02), v4.37.0-rc1 (2026-11-18),
v4.36.0. Lean master latest commit 2026-12-09T13:46:41Z,
"test: add benchmarks for the kernel's unit-like eta
check (#17075)". The lean4lean repository path still
returns 404 via the GitHub API (9 December 2026).

**Neighbours, unchanged.** Issue #1: open, 0
comments, updated 2026-12-07T03:23:20Z; pull
requests 0 — about 60 h after publication, still
untouched. pacioli: last commit 20 August 2026
(#53). btc-verified: last commit 16 November 2026
(PR #256 merge). bookspec: `spec/laws.md` read
directly via the Gitea API — 47 numbered laws
(max 47), 159 lines; latest commit 21 November 2026
(`5127b5b9b110`, law 47); the front page still says
"(1 – 39)". Lean Transparency Log live site: tree
size 19, v0.15 — unchanged. Rand Protocol
proof-of-liabilities docs: unchanged, still "Last
verified against fullnode commit `48dc04b` (chain 18)
on 2026-09-30".

**Ecosystem.** The Palomar registry, whose first
entry (SPLAT, 3 December 2026) round 56 recorded,
is growing daily: entries registered 9 December 2026
include PALOMAR-2026-12-09-000021 (proof of
arXiv:2501.03234 Conjecture 4.4) and
PALOMAR-2026-12-09-000003 (Erdős Problem #264,
irrationality sequence), with further entries on
8 and 7 December; each entry records the Lean
version, the proof and statement checksums, and
verification by Lean's kernel plus the independent
kernels con-ron and nanoda. DeepMind Formal Papers:
no new count this round; the last values stand
(25,031 works, recount 6 December 2026; ~270M
lines, Lichtman, 8 December 2026).

**Project readings.** (1) Appendix E's cone table is
the format BankProof's own audit story should
imitate: for every certificate, the exact axiom set,
enforced as set equality, not asserted in prose —
the challenge's eventual solutions should be
required to state their axiom footprint the same
way. (2) The acceptance characterisation proved
directly from the verifier's structure, independent
of the loop theorems, is a design pattern for the
challenge: prove the acceptance predicate directly
and let the loop lemmas be supporting evidence, so a
divergence in a loop proof cannot silently carry the
acceptance claim with it. (3) Geiger's audit shows
what a cold kernel audit can and cannot settle about
a `sorry`-laden archive — well-formedness and axiom
footprint, yes; truth of the statements, no. The
same distinction applies to BankProof's challenge:
nine `sorry` warnings are a precise, checkable
statement of what is unproved, and nothing more.
(4) Palomar's per-entry record — Lean version,
checksums, two independent kernels — is the
distribution model the Horvath paper argues for,
now operating as a public registry; BankProof's
challenge should be submittable there when a
solution exists.

Open / unresolved: `formal/BankProof.lean` fix (bump
the pin to 4.36.0 for the sketch, add a Mathlib
import, or rework the ratios off `Rat`) — not done
in this round (docs-only mandate); the file currently
compiles only under ≥4.36.0 as written. The witness
is not yet merged into the challenge file — it lives
as a research artifact
(`docs/research/2026-12-08-round-46-witness.lean`);
merging it needs a round allowed to touch `formal/`.
Lean 4.37.0 stable release — watch; the witness and
the challenge already compile under rc2. lean4lean
verification completion ("in the next few months",
de Moura, Oct 2026) — watch; the TYPES 2025 paper is
published but the full verification is still pending,
and the public repository path returns 404.
Horvath paper — now read in full, appendices D–E
closed this round. Sandboxed `lake check` unusable in
this VM (bwrap / proc mount denied) — CI, not this
machine, is where a trust-grade check should run.
Issue #1 still untouched. Alpöge abc proofs — watch;
still statements only, now with Geiger's independent
kernel audit of the statements. No real bank data, no
solvency claim about any named bank — per the rules.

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
fetch, index built 7 December 2026) in rounds 48, 58 and 68:
US$ 18.6m, US$ 97.3m, US$ 1.2m, US$ 5.7m, US$ 5.4m and
US$ 114.1m, all as of 30 September 2026; United Fidelity
still carries no cost in the dataset. § FDIC preliminary estimate at closure; the Treasury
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
90%, and the National Council was due to debate the bill on
16 December 2026 — after this round. UBS puts the
additional CET1 requirement under the 90% rule at about
US$ 16bn; the federal government, via Bloomberg, estimates
an effective shortfall of about US$ 5bn after mitigating
steps. Internationally, the pattern is the same argument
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
the filed data).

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
on capital, liquidity and pledgeable assets. Chairman
Travis Hill told the hearing the US$ 1.8bn loss would be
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
press page still carries only the letter itself. For scale, at 30 June 2026 the bank reported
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
Regulation News, December 2026). The staffing claim now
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
9 December, nothing published early). Her letter to the Federal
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
Bank, EVAL-26-01).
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
   waiting. The gap is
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
   page still carries only the letter itself. A second channel opened
   on 2 December — Senator Warren's four letters, with
   the FDIC's items due 18 December — and whether those
   answers are published on time will be the next test of
   the same point. The capacity question behind the second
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

69. Lim, K. & Lam, K. (Binance Research) (2026). "Beneath
    the Bump: Resilience in Liquidity and Positioning."
    2 December 2026. (Reserves ex-BNB at fixed 28 Oct
    prices: US$ 133.0bn on 30 Nov vs US$ 143.4bn pre-hack;
    US$ 129.3bn low on 3 Nov; ~70% of the dollar fall from
    prices; US$ 2.85bn = 45% frozen/recovered within 30
    days; Tether froze ~US$ 971m USDT 56 min after the
    first on-chain transaction, Circle US$ 823m USDC 3 min
    later; withdrawals on all 15 first-affected networks
    within 2.4 days.) Verified this round via MarketRadar
    (5 Dec 2026), OnchainBeat (4 Dec 2026) and Ghana News
    (5 Dec 2026) reproductions, not read directly.
70. PANews (2026). "Binance Updates December Proof of
    Reserves, Reserve Ratios for BTC and Four Other Assets
    All Above 100%." 7 December 2026. (BNB 100.23%, BTC
    100.15%, ETH 100.58%, USDT 102.80%, USDC 100.16%;
    snapshot date not stated.) Read directly this round.
71. CoinDesk (2026). "Binance moves 248,600 bitcoin (BTC),
    worth $11.7 billion, amid quantum warnings."
    7 December 2026. (Quantum-driven cold-wallet migration;
    NSA urging quantum-resistant cryptography; Binance
    pledge of at least US$ 10m for post-quantum research
    and tools; OKX's Star Xu pledging the same; River
    moving ~US$ 1.5bn; Binance to update PoR once the
    migration is complete.) Read via search excerpt this
    round.
72. CoinDesk (2026). "Binance wins $6.5 billion freezing
    order against hackers behind crypto's largest theft."
    19 November 2026. (ADGM worldwide freezing order;
    ~US$ 2.85bn frozen or intercepted; Tether froze more
    than US$ 1.56bn; SAFU to be restored to ~US$ 1bn.)
    Read via search excerpt this round.
73. Altcoin Gordon (2026). "Binance Hack 2026: How $6.34
    Billion Was Stolen and Where It Is Now." Checked
    2 December 2026. (DOJ: more than US$ 2.9bn frozen,
    seized or returned with US help, 23 Nov; ADGM 1 Dec
    hearing kept a six-week deadline for 11 firms to hand
    over frozen assets; Elliptic: ~US$ 2.35bn still in
    attacker-linked wallets, 23 Nov; ~US$ 2.86bn frozen or
    recovered per Binance's barrister, 1 Dec.) Read via
    search excerpt this round.
74. The Coin Graph (2026). "Binance Hack 2026: $6.3B
    Stolen, Explained." (Withdrawal suspension fully lifted
    26 Nov 2026; DOJ court approval to seize/restrain more
    than US$ 1.2bn on 12 Nov; ~US$ 32m actually recovered
    so far — single outlet, unverified.) Read via search
    excerpt this round.
75. Cryptonomist (2026). "Richard Teng Binance Addresses
    $6.3B Hack Recovery." 3 December 2026. (SAFU US$ 500m
    in USDC vs US$ 1bn target, no timetable; 7,500 BTC
    replaced at regulators' request after the reserve
    switched to bitcoin only; on-chain legal notices to
    more than 23,000 addresses by 1 Dec.) Read via search
    excerpt this round.
76. CryptoKeyhole (2026). "Live Proof of Reserves:
    Binance, OKX, Bybit." Read 7 December 2026. (Own-node
    readings at 14:00 UTC on 7 Dec 2026: Binance US$ 43.6bn
    at published addresses, −US$ 14.2bn in 24h; OKX
    US$ 20.0bn, +US$ 183.7m in 24h; OKX bitcoin seen
    183,018 BTC vs 162,592 BTC stated 31 Oct; OKX files
    99.7–100.8% matched by independent node readings.)
    Third-party node data; the Binance 24h move is the
    quantum migration (§9.5.10), not withdrawals.
77. Quasight (2026). "Proof of Reserves: Binance vs Kraken
    vs Crypto.com." 17 November 2026. (Kraken latest
    snapshot 30 Sep 2026, BTC 103.2%, ETH 100.7%, reviewed
    by an independent third-party accountant; Binance page
    read 13 Nov 2026 showed BTC 100.05%, ETH 100.02% for
    the 12 Nov snapshot; Crypto.com's report still
    December 2022.) Read via search excerpt this round.
78. Blockchain Reporter (2026). "Crypto Exchanges With
    Proof Of Reserves: 2026 Ranking." Last updated
    1 December 2026. (Seven exchanges publishing monthly
    PoR; OKX 49th report, 1 Nov 2026, still latest on
    re-check; Binance 12 Nov snapshot, 198 tokens; Bybit
    Hacken-attested 27 Oct; KuCoin third-party audit
    9 Nov 2026, firm unnamed; Bitget BTC 127%, 12 Nov
    snapshot; Kraken 30 Sep 2026; Crypto.com Dec 2022.)
    Read via search excerpt this round.
79. The Crypto Economy (2026). "Proof of reserves."
    Glossary, updated 8 November 2026. (Kraken snapshot
    30 June 2026, 23:59 UTC, bitcoin block 956,140,
    attested by The Network Firm LLP; Kraken's stated
    limits: cannot prove exclusive possession of keys,
    hidden encumbrances, or that funds were not borrowed.)
    Read via search excerpt this round.
80. Top100CEX (2026). "Kraken Review 2026." Updated
    30 November 2026. (30 June 2026 snapshot by The Network
    Firm LLP: BTC 102.9%, ETH 100.5%, SOL 100.6%, XRP
    102.3%; BTC ratio was 114.9% in March 2025.) Read via
    search excerpt this round.
81. WikiBit (2026). "Exchange Exit-Scam Risk List, Issue
    #69: Backpack Exchange." (Revain records: as of
    31 Oct 2026, total reserve ratio 100.28%, of which
    35.81% consisted of BP token; PoRv2 daily ZK proofs,
    OtterSec verification.) Read via search excerpt this
    round; the 35.81% figure is Revain's, via WikiBit, not
    verified against Backpack's own page — see the
    conflicting DefiLlama reading in §9.5.10.
82. DefiLlama (2026). "Backpack CEX Reserves & Assets."
    Read 7 December 2026. (Total reserves US$ 269.29m;
    clean reserves US$ 269.29m; own-token concentration
    0.00%.) Third-party wallet tracking; conflicts with
    the Revain-derived figure — both recorded, neither
    asserted.
83. Public Company Accounting Oversight Board, Office of
    the Investor Advocate (2023). *Investor Advisory:
    Exercise Caution With Third-Party Verification/Proof of
    Reserve Reports.* 8 March 2023. (PoR engagements "are
    not audits" and "do not provide any meaningful
    assurance"; procedures likely do not address
    liabilities, rights and obligations of holders, or
    whether assets were borrowed.) Verified via the PCAOB
    site (pcaobus.org) this round.
84. U.S. Securities and Exchange Commission, Investor.gov
    (2023). Investor alert on proof-of-reserve reports,
    23 March 2023. Cited via Cryptonist (2026), "What is
    proof of reserves, and what does it actually prove?";
    the alert itself was not read directly this round.

## Bibliography — additions, research round 19 (7 Dec 2026)

85. pacioli (agpalindrome) (2026). *Pacioli: accounting on two
    honest halves — verified mechanics (Lean 4) and curated
    judgment (OKF).* Reservoir `@agpalindrome/pacioli`;
    repository github.com/agpalindrome/pacioli; Apache
    License 2.0. Charter and `docs/architecture.md` read
    directly this round (7 Dec 2026): four modules
    (Entry, Aggregation, Transaction, Classification);
    value contract; unbalanced transaction
    unconstructible; accounting equation Δassets = Δclaims
    as a corollary of balance; "policy never leaks into
    Lean types".
86. Rand Protocol (2026). "A proof of liabilities."
    randprotocol.org/docs/proof-of-liabilities/. Read
    directly this round: confidential program (Rust guest)
    building a SHA-256 Merkle sum tree over private
    customer balances, proving the total is covered by a
    published reserve figure; leaf = SHA-256(be32(0) ‖ id ‖
    be64(balance)); node = SHA-256(be32(1) ‖ left hash ‖
    be64(left sum) ‖ right hash ‖ be64(right sum)); u64
    sums with checked addition; per-customer inclusion
    check in plain Python; 32-leaf tree; names the
    parent-sum-smaller-than-children attack on a bare sum
    tree.
87. McClelland, K. (2026). "btc-verified: formalizing the
    Bitcoin protocol." bitcoindev mailing list, 1 July 2026;
    repository github.com/ProofOfKeags/btc-verified. First
    result reported: a statement about the Merkle tree and
    root construction in Bitcoin blocks — a Merkle root
    uniquely identifies the Merkle tree from which it was
    derived. Lean 4; plain Merkle trees, not sum trees.
    Read via the mailing-list mirror this round.
88. Horvath, O. (2026). "Accountable Distribution of
    Machine-Checked Correctness Evidence: A Transparency
    Model and the Lean Transparency Log." July 2026,
    revised August 2026, v0.12. zkdefi.org. Signed
    append-only log; RFC 9162 Merkle tree; Lean 4 replay
    attestations with per-theorem axiom-name sets; live
    deployment over four production Ed25519 codebases and
    the SLH-DSA (FIPS 205) verification path; Lean
    mechanisation of the accumulator's own security
    arguments (61 human-reviewed certificates). Abstract
    and summary read this round; the full paper was not
    read in full.
89. Lean (proof assistant) — stable release 4.36.0,
    16 November 2026. Verified via Wikipedia ("Lean (proof
    assistant)", retrieved 7 Dec 2026) and Exercism
    ("Bump to Lean v4.36", 2 Dec 2026). The BankProof
    challenge file pins Lean 4.15.0; re-verification of
    the pin under 4.36.0 was not done this round (no Lean
    toolchain on this machine).
90. Lean 4.35.0 release notes (12 October 2026): `lake
    check` command — export a development and validate it
    through an isolated, sandboxed external kernel
    (verified kernels). Cited via secondary coverage
    (techynews.lat, 6 Dec 2026); the release notes
    themselves were not read directly this round.
91. Lean kernel soundness fixes, July 2026: versions 4.32.1
    (22 July) and 4.32.2 (28 July) each fixed a soundness
    bug by which a malicious metaprogram could make the
    kernel accept a proof of `False`. Cited via
    invarians.org ("Lean since 2023"), read this round.
    The BankProof files (December 2026) postdate the fix.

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

120. Backpack Exchange (2026). "Proof of Reserves."
    backpack.exchange/reserves. Read live 7 December
    2026, 22:48 -03 (daily proof for 8 December 2026,
    UTC date). (Customer balance US$ 395,477,989.30;
    Backpack balance US$ 397,182,993.27; total reserve
    ratio 100.43%; asset breakdown USD 38.49%, BP 31.39%,
    BTC 13.61%, Other 16.52%; BP line 205,358,174.559 BP,
    US$ 124,130,802.19, reserve ratio 100.00% for the
    asset; "OtterSec Verified" seal; "Verify Proofs" flow
    with verifier at github.com/otter-sec/PoRv2.)
121. SomaXBT, via Wu Blockchain (2026). Analysis of
    Binance hack fund flows, 20 November 2026; reported
    by TradingView News (Bloomingbit), "Binance $6.4
    Billion Hack Recovery Reaches Just $32 Million After
    Three Weeks", 21 November 2026. (~US$ 2.82bn frozen;
    ~US$ 2.67bn still under attacker control; ~US$ 32m
    actually recovered, 0.5% of the ~US$ 6.34bn stolen.)
    Read via search excerpt this round; corroborated by
    Crypto Briefing's tally, cited in the same coverage.
122. AInvest (2026). "The $1.1 Billion Binance 'Recovery'
    Is a Reprint, Not a Refund." (U.S. Justice Department
    civil forfeiture complaint, 23 November 2026, District
    of Columbia, 36 USDC addresses across 18 blockchains,
    more than US$ 1.1bn sought; FBI attribution to the
    North Korea-linked TraderTraitor group.) Read via
    search excerpt this round.
123. AInvest (2026). "Frozen, Not Recovered: What the
    $1.1 Billion Binance Action Really Means." (The DOJ's
    US$ 2.9bn figure rolls frozen, seized and returned
    assets into one number; Binance customer coverage of
    US$ 6.34bn completed 12 November 2026.) Read via
    search excerpt this round.
124. Quantotter (2026). "After the heist, The Block
    measures market fallout." 2 December 2026. (The Block
    paid study, 30 November 2026: US$ 4.65bn withdrawn
    against ~US$ 1bn deposited in the first 9.5 hours
    after withdrawals reopened; Talos ~US$ 6.1bn net
    outflows by 5 November; CoinGlass derivatives share
    51.2% vs 51.3% before.) AI-generated summary of The
    Block study; figures not independently verified.
125. Lim, K. & Lam, K. (2026). "Beneath the Bump:
    Resilience in Liquidity and Positioning." Binance
    Research, 2 December 2026. Read in the original
    (binance.bh/en/research/analysis/) this round.
    (BTCUSDT open interest 99,558 BTC on 30 November;
    22 consecutive positive funding prints averaging
    0.0055% per 8 hours; BTC spot depth ±0.1%
    US$ 11.29m; constant-price reserves excluding BNB
    US$ 133.0bn on 30 November; global stablecoin supply
    contracted US$ 18.6bn. Figures are Binance's own,
    not an outside audit.)
126. CoinDesk (2026). "Binance moves 248,600 bitcoin …
    amid quantum warnings." 7 December 2026, updated
    with Galaxy Research. (~340,525.76 BTC, ~US$ 15bn,
    moved to eight new SegWit addresses; one address
    ~248,597 BTC; migration complete by 6 December 2026;
    quantum-exposed bitcoin cut 3.7% to under 7 million
    BTC; Binance and OKX each pledge at least US$ 10m
    for post-quantum work.) Read via search excerpt this
    round; Decrypt and Bitcoin Magazine, citing the same
    Galaxy Research figures, agree.
127. U.S. Securities and Exchange Commission, Office of
    Investor Education and Advocacy (2023). "Exercise
    Caution with Crypto Asset Securities." Investor Alert,
    23 March 2023. Wording on proof of reserves confirmed
    via convergent secondaries this round (CryptoPotato,
    25 March 2023; Cryptonews, 24 March 2023;
    CryptoSlate, 23 March 2023); the alert on investor.gov
    was not read directly. Supplements entry 84.
128. Banco Central do Brasil (2026). Resolução BCB 589,
    23 September 2026 (DOU 25 September 2026), amending
    Resolução BCB 520/2025. (Proof of reserves, custody
    and client-balance reporting to the BCB from
    1 January 2027.) Read via FCM Law and Vault Capital
    summaries this round; the resolution text itself was
    not read directly.
129. Blue Consult (2026). "Supervisão do BC a partir de
    2027: o que a SPSAV vai reportar." (Documento 5711
    daily custody, 23:59 Brasília time, sent within
    3 business days; Documento 5710 monthly proof of
    reserves and staking, sent within 5 business days;
    IN BCB 713/2026; Res. 589 arts. 90-A/90-B.) Read via
    search excerpt this round.
130. Blockchain Reporter (2026). "Crypto Exchanges With
    Proof Of Reserves: 2026 Ranking." Updated 1 December
    2026. (Latest snapshots: OKX 1 November, 49th report;
    Binance 12 November; Bybit 27 October, report #41,
    Hacken; KuCoin 30 November, BTC 118%; Bitget
    12 November, BTC 127%; Gate 18 October; Kraken
    30 September.) Read via search excerpt this round.
131. Countroom (2026). "Proof of Reserves: How 11 Crypto
    Exchanges Compare." December 2026. (Eleven-exchange
    comparison; Bybit report #41 USDC 405%; Backpack
    daily PoRv2 gives no ratio on its own page — now
    superseded by the live read in §9.5.11, entry 120.)
    Read via search excerpt this round.
132. AlgoSys (2026). "Proof of reserves: Merkle sum tree
    example and reserve reconciliation." 5 December 2026
    (PDF). Read via search excerpt this round; the PDF
    itself was not read in full.
133. DefiLlama (2026). "Backpack CEX Reserves & Assets."
    Read 7 December 2026. (Total reserves ~US$ 270–272m;
    clean reserves equal to total; own-token concentration
    0.00%; BP ~US$ 0.60–0.65.) Conflicts with Backpack's
    own page — see §9.5.11 for the resolution (different
    universes measured).

## Bibliography — additions, research round 28 (8 Dec 2026)

134. Lean (proof assistant) — stable release 4.36.0,
    16 November 2026; release candidate 4.37.0-rc2,
    2 December 2026; no stable 4.37.0 as of 8 December
    2026. Verified this round by direct compilation:
    `formal/BankProofChallenge.lean` exits 0 with
    exactly nine `sorry` warnings under both Lean
    4.15.0 (the pin) and Lean 4.36.0; `formal/
    BankProof.lean` fails under 4.15.0 (exit 1,
    `typeclass instance problem is stuck`, 23:13) and
    compiles cleanly under 4.36.0 (exit 0). Toolchains
    installed and run on this machine this round
    (elan: leanprover/lean4:v4.15.0 and v4.36.0).
135. de Moura, L. (2026). "Lean Now Ships with Verified
    Kernels." 15 October 2026. leodemoura.github.io.
    Read in full this round: `lake check` (Lean
    4.35.0) exports a development and rechecks it with
    `leanchecker` in a sandbox; `lake check --paranoid`
    adds four kernels (nanoda, lean4lean, con-leche,
    con-ron) plus a hardened-memory-allocator variant of
    the official kernel; con-leche, first Lean kernel
    written in Lean and proven consistent, implemented
    and proven consistent by Claude (Fable and Opus)
    under Joachim Breitner (Lean FRO), 0.69x the
    official kernel's instructions on the full Mathlib
    export (~100 s, eight threads); lean4lean
    verification expected within a few months; kernel
    renovation plan (issue #14977).
136. Lean 4.35.0 `lake check` — mechanism run this
    round (8 Dec 2026) on a scratch Lake project
    (4.36.0) containing a copy of
    `formal/BankProofChallenge.lean`: default kernel
    accepts, "Uses no axioms"; `lake check --paranoid`
    accepted by lean4lean, nanoda, con-leche and
    con-ron plus the default kernel. Sandboxed
    `lake check` fails in this VM (bwrap cannot mount
    /proc); the runs used `--inadvisably-no-sandbox`,
    which the tool flags as not trustworthy. Con-leche
    and con-ron each reported "accepted 0 declarations"
    — the file's seven theorems are all still `sorry`.
137. McClelland, K. (2026). btc-verified — repository
    state as of 16 November 2026 (last commit: merge of
    PR #256), read via the GitHub connector this round:
    six proved directories (Serialize, Crypto,
    Transaction, Block, Script, Impl); decoders and
    hashes run against real mainnet blocks at build
    time; axiom audit fails CI. PR #256 / commit
    25 October 2026: binding-collision witnesses scoped
    to the compared inputs (the previous global
    `Sha256.Collision` held by pigeonhole, making
    binding theorems vacuously provable). Blog:
    "The Myth of the Valid Transaction", 8 September
    2026 (UTXO conservation identity — an ordinary
    transaction cannot increase the total value in the
    UTXO set); "Connecting Map to Territory",
    19 October 2026 (libbitcoinkernel interface,
    differential fuzzing as faithfulness benchmark).
    Milestones toward machine-checked proofs of the
    21-million-coin cap and of fork choice.
138. Horvath, O. (2026). "Accountable Distribution of
    Machine-Checked Correctness Evidence: A Transparency
    Model and the Lean Transparency Log." July 2026,
    revised August 2026, **v0.14** (round 19 cited
    v0.12). Abstract read this round (zkdefi.org):
    nineteen leaves in the live log; eleven
    certificates over the SLH-DSA-SHA2-128s verifier;
    deterministic SLH-DSA co-signature on every signed
    head since tree size 14; differential testing
    exposed a model/implementation divergence in the
    consistency verifier (since closed). Full paper
    still not read in full.
139. pacioli (agpalindrome) (2026) — repository status
    as of 8 December 2026, read via the GitHub
    connector this round: last commit 20 August 2026
    (`chore(ci): wire the shared vale prose gate into
    nix flake check (#53)`); no commits since; no
    change to the Reservoir page text from round 19.
    Dormant for over three months.
140. Bateni, H. & Kambakhsh, K. (Nobitex Labs) (2024).
    "Understanding Leaf Structures: How Merkle Trees
    Maintain Privacy in Liabilities." HackerNoon,
    7 October 2024. Read via search excerpt this
    round: total liabilities kept private by placing
    the total in a last right leaf, with a
    zero-knowledge circuit proving the sum is computed
    correctly and no leaf is negative. A privacy
    technique for sum trees, not a Lean formalisation
    of one.
141. Google DeepMind (2026). "Formal Papers" — Lean 4
    formalisations of published research papers,
    generated autonomously by AI, published on GitHub
    2–4 December 2026 (42 period repositories plus
    shared library PaperLib). Secondary coverage this
    round (i10X, 5 Dec 2026 count of the metadata
    files: 27,939 papers, 237,968 Lean files, 27,286
    naming Gemini 4, 1,109 with a "Refuted Key
    Results" section, all kernel-checked with no
    `sorry`, review status "agent-reviewed", authors
    not contacted; README expects mistakes; later
    count the same day ~25,051 after removals).
    Cited as ecosystem context only.
142. Alpoge, L. (2026). Lean 4 formalisation claiming a
    proof of the Riemann Hypothesis, released
    20 November 2026 (17,374,215 lines, 175,187
    files), with a joint statement from the Lean and
    Mathlib communities. Secondary coverage this round
    (themorningcommit.com, 2 Dec 2026; Lean community
    channels). Cited as ecosystem context only; the
    proof itself was not checked this round.
143. bookspec (swaits) (2026) — re-checked this round
    (8 Dec 2026): still laws 1–39 with the same
    structure as rounds 07 and 19; no change recorded.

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

153. PANews (2026). "Binance Updates December Proof of
    Reserves, Reserve Ratios for BTC and Four Other
    Assets All Above 100%", 7 December 2026. BNB
    100.23%, BTC 100.15%, ETH 100.58%, USDT 102.80%,
    USDC 100.16%; Binance's official Chinese-language
    account as source.
154. Odaily (2026). "Five asset reserve ratios all exceed
    100%, Binance updates December Proof of Reserves",
    7 December 2026, 13:00 UTC+8. Same five ratios as
    153.
155. BlockBeats (2026). "Binance Updates December Reserve
    Proof: BTC Reserve Ratio 100.15%, USDT Reserve Ratio
    102.8%", 7 December 2026. Same ratios, via
    Binance's official website data.
156. ad-hoc-news.de (2026). "BNB price: Binance publishes
    December reserve proof", 7 December 2026. Assessment
    1 December 2026, 00:00 UTC; Bitcoin block height
    978255; BNB net balance 43,039,854.113; full ratio
    list incl. SOL 106.04%, WBETH 121.74%, XRP 100.33%,
    USD1 105.20%.
157. Wu Blockchain (2026), via CryptoPanic, 8 December
    2026. "Binance's Latest Reserve Snapshot Shows Rising
    ETH and USDT Holdings, Lower BTC Balances": user BTC
    ~674,900, −1.89% (−13,010 BTC) from 12 November.
158. iFynx (2026). "Binance Moves 248,600 BTC to New
    Wallets: Not a Hack", live timeline checked 8
    December 2026, 07:45 Gaza (05:45 UTC). "No updated
    Proof of Reserves yet. Binance repeats that it will
    publish one 'after the adjustments', with no date."
    Recorded as in tension with 153–157; unresolved
    whether the 1 December snapshot is the promised
    post-migration refresh.
159. Backpack Exchange (2026). Proof of Reserves page
    (backpack.exchange/reserves), read live 8 December
    2026, 09:37 UTC: daily snapshot 8 December 2026,
    customer US$ 395,477,989.30, Backpack
    US$ 397,182,993.27, ratio 100.43%; USD 38.49%,
    BP 31.39%, BTC 13.61%, Other 16.52%; BP line
    205,358,174.559 BP (US$ 124,130,802.19), 100.00%;
    "OtterSec Verified" seal and "Verify Proofs" flow
    present. Identical to the round-25 read: one
    snapshot per day.
160. CryptoKeyhole (2026). "Live Proof of Reserves:
    Binance, OKX, Bybit", read 8 December 2026
    (06:00 UTC figures). Binance US$ 43.7bn at
    published addresses (307,729 BTC, 3.30m ETH,
    US$ 23.2bn stablecoins), net flow −US$ 511.9m/24h,
    −US$ 14.3bn/7d; OKX US$ 20.3bn (182,056 BTC,
    1.14m ETH, US$ 9.51bn stablecoins), +US$ 275.5m/24h.
    Binance endpoint reads stopped after 7 November
    2026 at the endpoint's request; lists rest on
    published files.
161. AlgoSys (2026). "Proof of Reserves: Merkle Trees,
    Attestations and Limits" (algosys.ai), with "Proof
    of reserves: Merkle sum tree example and reserve
    reconciliation" (PDF, 5 December 2026). Page read
    in full 8 December 2026; PDF not downloaded
    separately. Worked example (A 1.5, B 0.25, C 3,
    D 0.75 BTC; root 5.50 BTC); Mazars December 2022
    recalculation 101.17% net vs 97.47% gross;
    tracker 17 venues, US$ 167.3bn, 1,244,368 BTC
    (05:41 UTC, 5 December 2026); Bybit report #43,
    1 December 2026 (BTC 106.5%); Bitget snapshot
    13 November 2026; WEEX snapshot 1 December 2026
    (BTC 111.3%, tracker 470% incl. protection fund).
162. U.S. Securities and Exchange Commission, Office of
    Investor Education and Advocacy (2023). "Exercise
    Caution with Crypto Asset Securities: Investor
    Alert", 23 March 2023. Read directly at sec.gov
    8 December 2026. Proof of reserves "a voluntary
    method"; five dimensions of management discretion;
    "not as rigorous, or as comprehensive, as a
    financial statement audit"; no SIPC/FDIC/NCUA
    protection for crypto accounts; no crypto entity
    registered as broker-dealer, exchange or
    investment adviser.
163. Public Company Accounting Oversight Board, Office
    of the Investor Advocate (2023). "Investor Advisory:
    Exercise Caution With Third-Party Verification/Proof
    of Reserve Reports", 8 March 2023. Via AlgoSys
    (2026): PoR engagements "are not audits" and "do
    not provide any meaningful assurance".
164. Munter, P., Chief Accountant, U.S. SEC (2023).
    "The Potential Pitfalls of Purported Crypto
    'Assurance' Work", 27 July 2023. Via AlgoSys
    (2026).
165. Pinheiro Neto Advogados (2026). "Banco Central
    publica as Resoluções BCB nº 588 e nº 589",
    23 September 2026. Res. 589 "elimina… a previsão
    da periodicidade de envio" of the Res. 520
    reporting duties; art. 91 rewritten; new
    normative instruction expected.
166. Vella Pugliese Buosi Guidoni (2026). "BACEN amends
    reporting rules for VASPs and other authorized
    institutions", 19 October 2026. Res. 589 decouples
    reporting from the authorisation timetable; daily
    and monthly frequencies removed from the
    resolution; frequency and procedure left to
    specific BCB regulation; reporting duty extended
    to authorised institutions (banks, Caixa, brokers,
    FX brokers).
167. Transfero (2026). "BCB Resolution 589: Brazil's
    New VASP Counterparty Rule". Art. 91: start date
    moved 30 October → 6 November 2026; "or in the
    process of authorization" removed; counterparties
    now "institutions or entities".
168. Consultor Jurídico (Conjur) (2026). "Uso de
    informações é desafio nas novas regras sobre
    criptoativos", 25 October 2026. Resolução BCB 591
    revoked 588 a week later, keeping the Coaf duty
    with changed deadlines.
169. Tether / BDO Italia (2026). Assurance Report
    According to ISAE 3000R, financial figures as of
    30 September 2026: US$ 191.45bn assets against
    US$ 183.50bn liabilities. Via AlgoSys (2026).
170. Mazars on Binance (2022). BTC proof-of-reserves
    report, 7 December 2022 (agreed-upon-procedures,
    "not an assurance engagement"); Mazars paused all
    crypto PoR work 16 December 2022. Figures via
    AlgoSys (2026) recalculation: 582,486 BTC held,
    575,742 BTC net customer balances (101.17%),
    597,602 BTC gross liabilities (97.47%).
171. Crypto Economy (2026). "OKX: licences, proof of
    reserves and track record", last verified
    30 November 2026; OKX page checked 16 November
    2026. Latest report 1 November 2026 (49th);
    50th not yet published as of this round.

## Bibliography — additions, research round 36 (8 Dec 2026)

172. GitHub API, leanprover/lean4, `releases/latest`,
    read directly 8 December 2026, 09:37
    America/Sao_Paulo: latest stable release
    `v4.36.0`, published 2026-11-16T15:45:27Z,
    `prerelease: false`, `draft: false`. No stable
    4.37.0 as of this round; newest pre-release
    remains 4.37.0-rc2 (2 December 2026).
173. Horvath, O. (2026). "Accountable Distribution of
    Machine-Checked Correctness Evidence: A
    Transparency Model and the Lean Transparency
    Log", v0.15, August 2026, DOI
    10.5281/zenodo.22057482. Live log at
    ltl.zkdefi.org, read directly 8 December 2026,
    12:39 UTC: 19 leaves, tree size 19; mechanised
    model caught a missing RFC 9162 condition
    (3,867 wrong acceptances across 73,573
    adversarial cases, zero after the fix); leaves
    0–3 are retained audit-failure attestations;
    provider verified its own signing library's
    leaf (index 13, 44/44) before signing.
174. Rand Protocol (2026). "A proof of liabilities",
    randprotocol.org/docs/proof-of-liabilities/
    (re-cited this round with new detail read
    directly): fixed 32-leaf SHA-256 Merkle sum
    tree, domain-separation bytes 0 (leaf) and 1
    (node), sums proved inside a zkVM program;
    states the attack a bare sum tree cannot
    detect (custodian writes a parent sum smaller
    than its children).
175. Sutherland, A. (MIT) et al. (2026). Verification
    of the Alpöge Riemann Hypothesis Lean library,
    math.mit.edu/~drew/grh/ (November 2026):
    Lean default and paranoid kernels accept the
    full export; `lake comparator` (v4.36.0) end to
    end, 25 November 2026; lean4lean module by
    module, 175,187 modules; Waterloo cleared the
    76K compact edition across all six checkers.
    Lean & Mathlib communities joint statement,
    21 November 2026. Clay Mathematics Institute
    statement, 4 December 2026 (RH still Active).
176. Nature (2026). Guide to Lean, 3 December 2026.
    Papex Labs (2026). "What is Lean, and what does
    'checked in Lean' cover? 55 AI maths claims,
    re-run", papex.org, 4 December 2026: 55 claims
    re-run 2–3 December 2026, Lean versions
    4.27.0–4.37.0-rc1; kernel bugs of July 2026.
177. i10X (2026). "DeepMind Formal Papers: 27,939
    Papers in Lean 4", 5 December 2026.
    FourWeekMBA recount, 6 December 2026: 25,031
    works (−2,909, −10.4%), no explanation from
    DeepMind. vibemathlab update, 8 December 2026:
    ~270M lines of Lean (J. Duker Lichtman count:
    ~190M across ~25,000 papers, ~80M PaperLib);
    one real correction found 6 December 2026
    (three small errors in one paper's notes).
178. Alpöge, L. (2026). Announcements 7–8 December
    2026: abc over number fields, Vojta's
    conjecture, effective Mordell — Lean statements
    only, no released proofs. Secondary coverage:
    vwulf.github.io, accessed 8 December 2026.
179. swaits/bookspec (2026). git.swaits.com/swaits/
    bookspec, checked 8 December 2026: laws 1–39,
    unchanged; `Audit.lean` requires every audited
    theorem's axioms to be only `propext`,
    `Quot.sound` and `Classical.choice`.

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

## Bibliography — additions, research round 43 (8 Dec 2026)

189. Banco Central do Brasil (2026). Resolução BCB
    nº 589, de 23 de setembro de 2026 — official text
    read directly 8 December 2026 in the BCB
    normative viewer
    (bcb.gov.br/estabilidadefinanceira/exibenormativo,
    tipo Resolução BCB, número 589); DOU 25/09/2026,
    Seção 1, p. 84. Art. 1 (art. 88, III, b–e),
    art. 90-A, art. 90-B, art. 91, art. 2 (entry into
    force 01/10/2026 for art. 91, 01/01/2027 for the
    remaining provisions). No periodicity in the
    operative text.
190. Binance (2026). Proof of Reserves page, read
    directly live 8 December 2026, 16:48
    America/Sao_Paulo: Audit Time 01/12/26 00:00:00
    UTC, BTC block height 978255, zk-SNARKs, Merkle
    Root Hash
    03ccd8acf1d5bdbf6c41a21c8e9ed514f30132e8cf106e34f19c274a56732f9d;
    ratios BTC 100.15%, ETH 100.58%, USDT 102.80%,
    USDC 100.16%, BNB 100.23%, SOL 106.04%, WBETH
    121.74%, XRP 100.33%; onchain balance split into
    Exchange Balance + Third-Party Custody.
191. Galaxy Research, via Decrypt and TechTimes
    (2026). Binance moved ~340,526 BTC (~US$ 15bn)
    to 8 new bc1q addresses, 6 December 2026; 10
    destination addresses published by Binance.
    TechTimes (8 December 2026), "Binance Moves
    340,526 Bitcoin to New Addresses: Quantum
    Protection Lasts Only Until First Spend".
192. Binance (2026). "Advancing Security Together:
    Binance's Initial Post-Quantum Actions and
    Industry Support Plan", 5 December 2026 —
    cold-wallet migration to unexposed-key addresses;
    Post-Quantum Support Program of at least
    US$ 10m; proof of reserves to be updated once
    the adjustments are complete; "no public
    evidence" a quantum computer can break the
    signatures Bitcoin or Ethereum use. Read via
    MABOnChain, Monafy and recoin.jp summaries,
    5–7 December 2026.
193. Unchained (2026). "Binance Puts $10 Million
    Into Post-Quantum Grants After OKX's Call for an
    Industry Fund", 7 December 2026. CryptoNews
    (2026). "OKX Plans Custody Changes After AI
    Cryptography Warning" — Star Xu, 5 December
    2026; OKX November proof-of-reserves snapshot
    US$ 33.9bn across 21 assets.
194. Bitget (2026). "Bitget Reports 124% Reserve
    Ratio in Latest PoR", 7 December 2026
    (bitget.com blog): snapshot midnight 13 November
    2026 (UTC+8), 49th report, 124% overall, BTC
    127%, ETH 103%, USDT 114%, USDC 119%, 47 assets.
    Corroborated by Coin Edition and TokenPost,
    7 December 2026.
195. Backpack Exchange (2026). Proof of reserves
    page, read directly live 8 December 2026, 16:48
    America/Sao_Paulo: snapshot Dec 8, 2026;
    customer US$ 395,477,989.30; Backpack
    US$ 397,182,993.27; ratio 100.43%; USD 38.49%,
    BP 31.39%, BTC 13.61%, Other 16.52%; BP line
    205,358,174.559 BP (US$ 124,130,802.19), ratio
    100.00%; OtterSec Verified. Third consecutive
    identical reading (rounds 25, 33, 43).
196. Kraken (2026). Proof of Reserves page, read
    directly 8 December 2026 (19:49 UTC): BTC
    103.2%, ETH 100.7%, SOL 101.7%, XRP 102.7%, ADA
    100.9%, USDC 105%+, USDT 105%+, USDG 103.9% —
    the 30 September 2026 ratio set; snapshot-date
    label not rendered in the text fetch. Margin and
    futures methodology: positive-only margin
    adjustments; futures P&L adjustments effective
    May 2023; review IDs such as PR30SEP24.
197. CryptoKeyhole (2026). "Live Proof of Reserves:
    Binance, OKX, Bybit" and "Crypto Exchange
    Scorecard", readings 16:00–18:00 UTC 8 December
    2026: Binance US$ 43.4bn at published addresses
    (304,002 BTC, 3.29M ETH); node sees 44% of
    stated BTC, lists from 4 Nov 2026; OKX
    US$ 20.1bn (181,925 BTC), node sees 112% of
    stated 162,592 BTC; OKX newest list 31 Oct 2026.
198. QuantOtter (2026). "After the heist, The Block
    measures market fallout", 2 December 2026: The
    Block's 30 November paid study — US$ 4.65bn
    withdrawals vs ~US$ 1bn deposits in the first
    9.5 hours after reopening; Talos ~US$ 6.1bn net
    outflows by 5 November (~92% of measured);
    CoinGlass derivatives share 51.2% vs 51.3%
    before; paid-study figures not independently
    verified.
199. Crypto Economy (2026). "OKX: licences, proof of
    reserves and track record", last verified
    7 December 2026: latest report still 1 November
    2026 (49th); 50th not published.
200. AlgoSys (2026). "Proof of Reserves: Merkle
    Trees, Attestations and Limits", 5 December 2026
    — tracker table: Bitget 13 Nov 2026, 34,343 BTC
    self-reported vs 32,827 tracked (95.6%); Kraken
    proof-of-reserves snapshot 30 September 2026;
    Bybit report #43, 1 December 2026.
201. KCEX Blog (2026). "Binance Proof of Reserves
    After the Hack: What 95% Replenishment and a ZK
    Proof Actually Establish" — Binance 2 November
    2026 update: ~95% replenishment; ZK proof
    complete for the 31 October 2026 00:00 UTC
    snapshot, ten tokens (BTC, ETH, USDT, BNB, SOL,
    USDC, XRP, USD1, RLUSD, ZEC); next snapshot
    planned 4 November.
202. Webthreepedia (2026). "[COMPARATIVE ANALYSIS]
    Exchange Proof-of-Reserves: 22B Tracked,
    Standards Missing" — CoinMarketCap ~US$ 221.9bn
    of proof of reserves tracked, August 2026,
    Binance 68%; Crypto.com last report December
    2022, flagged by Galaxy Research's Alex Thorn
    29 November 2026; Kraken quarterly, last
    displayed snapshot June 30, 2026 (superseded
    this round by the live page).
203. CryptoQuant, via BlockBeats (2026). "BTC and ETH
    reserves on trading platforms show 'hot-cold
    imbalance'", 30 November 2026: as of 4 November
    2026, ~92.8% of exchange BTC and ~94.2% of ETH
    in cold wallets; hot-wallet exposure 230,000 BTC
    and 851,000 ETH; Upbit 77,000 BTC hot (40% of
    193,000); OKX ETH hot share 19.1% (~228,000).

## Bibliography — additions, research round 46 (8 Dec 2026)

204. GitHub API, leanprover/lean4, `releases/latest`
    and `releases?per_page=6`, read directly 8
    December 2026: latest stable still v4.36.0
    (published 2026-11-16T15:45:27Z, prerelease
    false); v4.37.0-rc2 published
    2026-12-02T16:48:34Z (prerelease true); no
    stable 4.37.0.
205. BankProof (2026). Satisfiability witness for
    `HashAssumptions`, research artifact
    `docs/research/2026-12-08-round-46-witness.lean`:
    triangular numbers by recursion, Cantor-style
    pairing, tag 0/1 domain separation; compiled
    under Lean 4.15.0, 4.36.0 and 4.37.0-rc2, exit
    0, `#print axioms` reports no axioms for
    `hashAssumptions_satisfiable`, `pair_inj`,
    `tri_mono`, `add_left_cancel'`,
    `add_right_cancel'`.
206. Horvath, O. (2026). Lean Transparency Log, live
    site ltl.zkdefi.org, read directly 8 December
    2026 (crawled 22:46 UTC): 19 leaves, tree size
    19, log id `205e4c389cb143e0…`; paper v0.15,
    August 2026, 25 pages, DOI
    10.5281/zenodo.22057482; leaf 18
    `fips205-slhdsa-verified` 11/11 certificates;
    `ltl-accumulator-verified` 61/61; RFC 9162 war
    story confirmed (3,867 wrong acceptances /
    73,573 adversarial cases).
207. Alpöge, L. (2026). X post, 7 December 2026: abc
    over number fields, effective Roth, effective
    Mordell, Vojta, effective Zilber-Pink, absolute
    shtuki, new proof of ERH/Artin/Dedekind —
    statements only. Secondary coverage, accessed
    8 December 2026: explainx.ai; dev.to; forklog.com;
    digialps.com; vwulf.github.io (Lean and AI
    Formalization, updated 7 December 2026): 41 Lean
    files, 7,424 lines, proofs as `sorry`, key
    definition withheld, proofs promised "out soon".
208. de Moura, L. (2026). "Lean Now Ships with
    Verified Kernels", 15 October 2026,
    leodemoura.github.io: Lean ships four additional
    kernels (nanoda, lean4lean, con-leche, con-ron);
    verification of lean4lean expected "in the next
    few months".
209. Riemann Hypothesis Lean verification, secondary
    coverage, December 2026: htx.co.si / longbridge.com
    (joint Lean–Mathlib statement 21 November 2026;
    four checkers; nanoda 27m42s; con-leche 3m15s for
    1.468 million declarations); AI Research Center
    (2026), "Checked before it was read": seven
    false-proof routes against the official kernel,
    July–August 2026.
210. DeepMind Formal Papers, recounts December 2026
    (secondary coverage): FourWeekMBA, 6 December
    2026, 25,031 works (down 2,909 from 27,940 on
    5 December); joho-todai.com, 6 December 2026,
    24,504 works at 00:16 UTC, with category split
    (18,152 notes on differences in statements;
    5,076 standard Lean axioms only; 1,256 notes on
    formalization; 20 cited theorem as axiom);
    vibemathlab.com, updated 8 December 2026,
    ~270M lines of Lean (Lichtman count, 8 December
    01:40 Pacific); i10X, 5 December 2026, 1,109
    papers with a refuted-results section.
211. Neighbour projects, checked 8 December 2026:
    pacioli (agpalindrome/pacioli), GitHub API, last
    commit 2026-08-20T03:12:22Z (#53, vale prose
    gate); btc-verified (ProofOfKeags/btc-verified),
    GitHub API, last commit 2026-11-16T18:51:19Z
    (PR #256 merge); bookspec (swait s),
    git.swaits.com/swaits/bookspec front page read
    directly 8 December 2026: laws 1–39, `Audit.lean`
    axiom discipline unchanged (commit log not
    visible from the front page).
212. GitHub, ScorpionCodeBr/bank-proof, Issue #1:
    comments (`issue_read`, `get_comments`) → `[]`;
    pull requests (`list_pull_requests`, state all)
    → `[]`. Zero comments, zero PRs, ~44 h after
    publication (2026-12-07T02:58:32Z), checked
    8 December 2026.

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

## Bibliography — additions, research round 53 (9 Dec 2026)

223. Binance (2026). Proof of Reserves page, read
    directly live 9 December 2026, 02:48
    America/Sao_Paulo (browser task
    9171cd4e-3fe2-5889-a71f-824e01c2b44b): still Audit
    Time 01/12/26 00:00:00 UTC, BTC block height
    978255, zk-SNARKs, Merkle Root Hash
    03ccd8acf1d5bdbf6c41a21c8e9ed514f30132e8cf106e34f19c274a56732f9d;
    audit-time selector lists 01/12/26, 12/11/26
    (975493), 04/11/26 (974457); ratios BTC 100.15%,
    ETH 100.58%, USDT 102.80%, USDC 100.16%, BNB
    100.23%, SOL 106.04%; BTC split Exchange Balance
    668,693.219 + Third-Party Custody 7,245.585. No
    post-migration refresh.
224. Backpack Exchange (2026). Reserves page, read
    directly live 9 December 2026, 02:48
    America/Sao_Paulo: snapshot Dec 9, 2026, total
    ratio 100.45%, customer US$ 396,889,106.89,
    Backpack US$ 398,692,600.32; USD 38.16%, BP
    31.88%, BTC 13.48%, Other 16.48%.
225. CryptoKeyhole (2026). Live Proof of Reserves,
    read 9 December 2026, 05:00 UTC: Binance
    US$ 43.6bn, 302,820 BTC, lists 4 Nov (BTC/ETH/
    stablecoins) and 7 Nov (LTC/DOGE/BCH), 44% of
    685,732 BTC stated; OKX US$ 20.2bn, 181,526 BTC,
    latest list 31 Oct 2026, 112% of 162,592 BTC
    stated; Binance statement/list reading stopped
    after 7 Nov 2026 at the endpoint's request;
    ~455,000 ETH third-party-labelled wallet removed
    from the set after 12 Nov; covered-exchange BTC
    973,246 (9 Dec 2025) → 777,077 (9 Dec 2026),
    peak 1,140,256 BTC on 5 Dec 2026.
226. Crypto Economy (2026). OKX: licences, proof of
    reserves and track record — last verified
    7 December 2026: latest report 1 November 2026
    (49th).
227. AutoSignal (2026). OKX reserves: US$ 25.48bn
    total assets on-chain, 9 Dec 2026, 03:28 UTC;
    Bybit reserves: US$ 11.73bn, 9 Dec 2026, 03:29
    UTC. Assets only; not proof of reserves.
228. CryptoNews (1 December 2026). "Bybit
    Proof-of-Reserves Report Omits Ethena USDe as
    User Bitcoin Holdings Rise 13.56%" (via
    bsc.news): snapshot 24 November 2026; user BTC
    ~65,200 (+13.56% from 57,373 on 27 Oct), ETH
    584,100 (+4.56%), USDT ~3.239bn (−2.15%); USDe
    omitted.
229. rsvision (2026). "Bybit proof of reserves omits
    USDe as BTC balances rise": previous disclosure
    ~549m USDe in customer balances; Hacken
    verification covered 50 assets and found USDe
    reserves exceeding customer balances on
    27 Oct 2026.
230. CryptoNews (6 December 2026). "OKX Plans
    Custody Changes After AI Cryptography Warning"
    (via The Defiant, 6 Dec 2026): Star Xu,
    5 December 2026 — deep cold storage at
    never-exposed-key addresses; hot/warm spread,
    ~US$ 10m per wallet/key as example; ML-DSA /
    ML-KEM (NIST, August 2024); US$ 10m+ industry
    fund.
231. Coindaro (2026). "River bitcoin custody move:
    32,231 BTC, OKX to follow": River moved
    32,231.62 BTC on 5 December 2026 to 9 new
    addresses, block 978,897; announced 4 December;
    updated proof-of-reserves page at
    river.com/reserves.
232. Banco Central do Brasil (2026). Instrução
    Normativa BCB nº 713, de 27 de fevereiro de 2026
    — DOU 3 March 2026, Seção 1, Nº 41 (text read
    via CGU knowledge base): art. 3 (doc 5710
    monthly, last day of month 23h59 Brasília,
    5 business days), art. 4 (doc 5711 daily 23h59,
    3 business days); layouts at
    bcb.gov.br/estabilidadefinanceira/leiautedocumentoscrd.
233. Banco Central do Brasil (2026). Documento 5710
    — Instruções de Preenchimento (Desig), first
    publication 27/02/2026: monthly proof of
    reserves and staking; price reference 23h59
    Brasília; two data blocks (positions, staking);
    IN BCB 693/2025 referenced.
234. Blue Consult (2026). "Supervisão do BC a partir
    de 2027: o que a SPSAV vai reportar": IN BCB 713
    mechanics (docs 5710/5711, Unicad registration,
    XML via STA); Resolução BCB 589 removes
    periodicities from the text of Res. 520 from
    01/01/2027.
235. Blue Consult (2026). "Dezembro da mesa: o
    fechamento do primeiro ano sob a regra nova":
    docs 5710/5711 per IN BCB 713 (layouts checked
    15 Oct 2026); travel rule stage I ends
    02/02/2027.
236. Binance (5 December 2026). "Advancing Security
    Together: Binance's Initial Post-Quantum Actions
    and Industry Support Plan" — via Dexsheet and
    Cointelegraph summaries: "Once the adjustments
    are complete, we will update our Proof of
    Reserves so that users can verify the backing of
    their assets."
237. Odaily (7 December 2026). "Bitget Releases 49th
    Reserve Proof, Asset Coverage Expands to 47
    Categories with 124% Total Reserve Ratio": BTC/
    ETH/USDC reserves +11.6%/+7.0%/+45.9% vs previous
    period.
238. Kraken (2026). Proof of Reserves page, read by
    text fetch 9 December 2026, 05:37 UTC: same ratio
    set as 8 December (BTC 103.2%, ETH 100.7%, SOL
    101.7%, XRP 102.7%, ADA 100.9%, USDC/USDT 105%+,
    USDG 103.9%); "Snapshot date" label still renders
    with no date value.

## Bibliography — additions, research round 56 (9 Dec 2026)

239. Horvath, O. (2026). "Accountable Distribution
    of Machine-Checked Correctness Evidence",
    v0.15, August 2026, 25 pp., Zenodo DOI
    10.5281/zenodo.22057482, CC BY 4.0. Record
    verified 9 December 2026 (published 22 August
    2026; file `ltl-paper-v0.15.pdf`, 224.0 kB,
    md5 b372651799f68a037b28a722d75f51e6); full
    text read via the record preview 9 December
    2026 (body by page jumps; appendices D–E
    partially examined). Definitions 1–2,
    Theorems 2, 6–8, Lemma 5, Propositions 1–2,
    Corollary 1; Table 3 mechanisation coverage
    (inclusion 61, consistency 6, scheme-level
    games 0, SLH-DSA 11); log state 15 August
    2026: 19 leaves, root `7ee23940…`, 12
    retained heads; differential-testing catch
    (3,867 divergences / 73,573 tied-size
    boundary cases; missing sn = 0, RFC 9162
    §2.1.4.2 step 7).
240. Carneiro, M. (2026). "Lean4Lean: Verifying a
    Typechecker for Lean, in Lean", 31st
    International Conference on Types for Proofs
    and Programs (TYPES 2025), LIPIcs vol. 384,
    pp. 2:1–2:23, Schloss Dagstuhl, DOI
    10.4230/LIPIcs.TYPES.2025.2. First complete
    typechecker for Lean 4 other than the C++
    reference implementation; 20–50% slower;
    usable to verify all of Mathlib; one
    soundness bug found and fixed through the
    verification work.
241. Sutherland, A. (MIT), Riemann Hypothesis Lean
    verification page, math.mit.edu/~drew/grh/,
    updated 21 November 2026: lean4lean
    (`67f63b0c`, built with Lean v4.33.1) accepts
    all 175,187 modules of the export; 175,182
    with default settings, five hitting the
    default step limit on `decide +kernel`
    computations.
242. GitHub API, leanprover/lean4, `releases/latest`
    and `releases?per_page=5`, read directly 9
    December 2026: latest stable still v4.36.0
    (published 2026-11-16T15:45:27Z, prerelease
    false); v4.37.0-rc2 published
    2026-12-02T16:48:34Z (prerelease true); no
    stable 4.37.0. GitHub API path
    `leanprover/lean4lean` returns 404 as of
    9 December 2026.
243. bookspec (swait s), `spec/laws.md`, read
    directly through the Gitea API 9 December
    2026: 47 rows, laws 1–47 (was 1–39; the
    front page text "(1 – 39)" is stale); new
    laws 40–47 (rounding, FX at transaction-date
    rate, largest-remainder splits, equal-months
    schedules, percentages, net pay, aging
    buckets, law 47 "a write is one transaction,
    exactly once"); latest commit
    2026-11-21T10:54:38-07:00, `5127b5b9b110`,
    merge of law 47.
244. Neighbour projects, checked 9 December 2026:
    pacioli (agpalindrome/pacioli), GitHub API,
    last commit 2026-08-20T03:12:22Z (#53);
    btc-verified (ProofOfKeags/btc-verified),
    GitHub API, last commit 2026-11-16T18:51:19Z
    (PR #256 merge); Rand Protocol (2026), "A
    proof of liabilities",
    randprotocol.org/docs/proof-of-liabilities/,
    re-read in full 9 December 2026, unchanged
    since round 36 (last verified 30 September
    2026, fullnode `48dc04b`, chain 18); Lean
    Transparency Log, live site ltl.zkdefi.org,
    read 9 December 2026: 19 leaves, tree size
    19, v0.15, unchanged.
245. GitHub, ScorpionCodeBr/bank-proof, Issue #1:
    API read 9 December 2026 — comments 0, pull
    requests (state all) 0, ~54 h after
    publication (created 2026-12-07T02:58:32Z).
246. Alpöge, L. (2026), abc claim, secondary
    coverage 9 December 2026: explainx.ai
    (claim vs verified, 8 December 2026);
    neoteo.com (Waterloo file-by-file
    examination, Rubinstein overview: 41 files
    read, not compiled; 3 on zeta/L-functions,
    38 on Diophantine geometry; absolute shtuka
    has no file); asiadaily.org; emergent.sh;
    peakmath.org (Artin holomorphy, Skolem
    decidability, resolution of singularities in
    characteristic p); en.wikipedia.org/wiki/
    Skolem_problem. No proofs released as of
    9 December 2026.
247. Palomar registry (palomar-registry.org),
    entry PALOMAR-2026-12-03-000050 v1,
    registered 3 December 2026 (secondary
    coverage, search result 9 December 2026):
    SPLAT, mechanically verified; exported proof
    checked by Lean's kernel and by the
    independent kernels nanoda and con-ron;
    Lean v4.36.0; comparator run.
248. DeepMind Formal Papers — no new count this
    round; last values 25,031 works (6 December
    2026) and ~270M lines (8 December 2026),
    secondary coverage, not re-counted.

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

## Bibliography — additions, research round 63 (9 Dec 2026)

258. Binance (2026). Proof of Reserves page, read
    live 9 December 2026, 12:38 America/Sao_Paulo
    (browser task 9c917b54-4128-5e40-8776-adc4fe948c4f):
    still Audit Time 01/12/26 00:00:00 UTC, BTC block
    height 978255, same Merkle root hash
    03ccd8acf1…32f9d; BTC ratio 100.11% (was 100.15%
    at 02:48 the same day), on-chain wallet balance
    675,638.804 (was 675,938.804), Exchange Balance
    668,393.219 (was 668,693.219), Third-Party Custody
    7,245.585 and net account balances 674,902.034
    unchanged; ETH 100.58%, USDT 102.80%, USDC
    100.16%, BNB 100.23%, SOL 106.04%; selector lists
    monthly snapshots back to 22/11/22 plus the
    off-cycle 12/11/26 and 04/11/26.
259. CoinCentral (2026). "Bybit Reserve Report
    Reveals 9.11% ETH Rise and a $231M USDT Decline"
    — 43rd report, snapshot 1 December 2026: USDe
    about 737 million tokens (+34.39% vs 27 October),
    BTC about 66,800 (+2.47% vs 24 November), ETH
    +9.11%, USDT down about US$ 231m; USDe returned
    after its absence from the previous report (Wu
    Blockchain).
260. CryptoNews (1 December 2026). "Bybit Proof-of-
    Reserves Report Omits Ethena USDe as User Bitcoin
    Holdings Rise 13.56%" — the 24 November snapshot
    report was the 42nd (not #43 as §9.5.14 said):
    BTC about 65,200, ETH 584,100, USDT about
    3.239 billion; USDe omitted with no explanation.
261. CryptoKeyhole (2026). "Live Proof of Reserves",
    read 9 December 2026, 14:00 UTC: Binance
    US$ 44.8bn at published addresses (301,950 BTC,
    3.31M ETH, US$ 23.8bn stablecoins), lists still
    04/11 and 07/11; OKX US$ 20.6bn, latest file
    31 October 2026 (12,916 addresses), 181,461 BTC
    seen vs 162,592 BTC stated; OKX ether seen 1.15M
    vs 1.87M stated (stated covers all networks and
    staked coins).
262. Crypto Economy (2026). "OKX: licences, proof of
    reserves and track record", last verified
    7 December 2026: latest report still
    1 November 2026.
263. Backcom.io (2026). "OKX Proof Of Reserves: BTC
    108%, ETH 101%, USDT 106%" — reading of the OKX
    detail page, 1 November 2026 report: BTC 108%
    (account assets 156,609; wallet assets 169,755),
    ETH 101%, USDT 106%, USDC 100%; headline
    US$ 33.87bn across 21 assets. Recorded
    discrepancy, not reconciled: CryptoKeyhole's
    "OKX says it holds" is 162,592 BTC for the same
    report.
264. CoinInsider (2026). "River Moves 32,231 Bitcoin
    in Custody Security Upgrade" — new proof of
    reserves: 33,114.43 BTC in assets vs 32,918.09
    BTC in customer liabilities, about 100.6%, as of
    15:29 UTC 5 December 2026; nine new SegWit
    addresses matched against the published
    proof-of-reserves page.
265. TradingView / Crypto Briefing (5 December 2026).
    "River moves 32,231 Bitcoin into a new in-house
    custody system" — single transaction 4–5
    December 2026; about 20,000 BTC to one address
    and about 10,000 BTC to another; system took a
    year to build; second reserve-address change in
    2026 (first in August); new PoR promised shortly.
266. CoinCourier (2026). "River Completes 32,231 BTC
    Custody Migration" — Binance Research, 10
    November 2026: about 7.12 million BTC, 35.4% of
    issued supply, had exposed public keys.
267. Bitget (7 December 2026). "Bitget Reports 124%
    Reserve Ratio in Latest PoR" (press release) —
    49th report, snapshot 13 November 2026 (UTC+8):
    47 asset categories (4 at start in December
    2022, 19 in September 2026), overall ratio 124%;
    BTC 127% (34,343.04 BTC held), ETH 103%
    (230,462.75 ETH), USDT 114% (861,904,718.19),
    USDC 119% (220,205,409.53); new categories
    include BGBTC, rMSTR and PAXG.
268. Kraken (2026). Proof of Reserves page, read
    live 9 December 2026, 12:38 America/Sao_Paulo
    (same browser task as 258): "Snapshot date" now
    renders "September 30, 2026", with a "Select
    audit" selector; ratios unchanged (BTC 103.2%,
    ETH 100.7%, SOL 101.7%, XRP 102.7%, ADA 100.9%,
    USDC/USDT 105%+, USDG 103.9%), each with an
    asterisk and a footnote about material changes.
269. Backpack Exchange (2026). Reserves page, read
    live 9 December 2026, 12:38 America/Sao_Paulo
    (same browser task): snapshot Dec 9, 2026, total
    ratio 100.45%, customer US$ 396,889,106.89,
    Backpack US$ 398,692,600.32, breakdown USD
    38.16%, BP 31.88%, BTC 13.48%, Other 16.48% —
    identical to the 02:48 read the same day.
270. Blue Consult (2026). "Supervisão do BC a partir
    de 2027: o que a SPSAV vai reportar" — no new
    normative instruction under art. 90-B found;
    conservative reading: keep the current 5710/5711
    routine until the Banco Central publishes the new
    rule; Res. BCB 589 art. 2, II, from 1 January 2027.
271. Matera (2026). "Como iniciar uma operação de
    ativos virtuais pronta para operar em padrão
    'nível banco'" — all SPSAVs in the S4 prudential
    segment from 1 January 2027 (Resolução BCB 580);
    IN BCB 713 mechanics (5711 daily, 5710 monthly).
272. TopAML (2026). "FSRA Reviews Binance Governance
    After $6.3B Hack" — Abu Dhabi's Financial
    Services Regulatory Authority examining Binance's
    governance, outsourcing and wallet setup 39 days
    after the 29 October 2026 hack; attackers
    compromised two engineers' computers through a
    fake job interview and malware hidden in an ad.
273. BitRss (1 December 2026). "Binance says it
    covered assets hit by breach and publishes
    reserve snapshot" — the "new snapshot" in the
    3 December headlines is the 12 November snapshot
    (198 tokens, announced 12 November 2026), not a
    post-migration refresh.
274. Coinyara (2026). "Is Binance safe after the
    October 2026 hack?" (checked 5 December 2026) —
    SAFU change of 28 November 2026: 7,500 BTC out
    to treasury, 500 million USDC in; fund size after
    the change not public; plan to refill to about
    US$ 1bn; about US$ 2.85bn of stolen assets frozen
    or intercepted by 3 November.

## Bibliography — additions, research round 66 (9 Dec 2026)

275. Geiger, L. (2026). "Forensic Architecture,
    Kernel Type-Checking Audit, and the 12 + j
    Ackermann Induction Ladder of Alpöge's 41 Lean
    Statements", Zenodo, published 8 December 2026,
    CC BY 4.0, concept DOI 10.5281/zenodo.24977938
    (this version DOI 10.5281/zenodo.24983273; files
    `alpoge_41_lean_forensics_de.pdf` /
    `alpoge_41_lean_forensics_en.pdf`). Record
    verified via the Zenodo API 9 December 2026
    (created 2026-12-08T18:03:38Z, modified
    2026-12-09T01:54:34Z). Elaboration findings as
    reported in the paper's abstract (search result,
    OpenAlex W7248841641): all 41 files elaborate
    cleanly, exit 0, in 130.024 s under Lean v4.36.0
    + Mathlib4 (`fc4f59e5`); 1,016 `def`, 53 `abbrev`,
    49 `structure`, 47 instance-level registrations;
    uniform axiom footprint [propext, sorryAx,
    Classical.choice, Quot.sound]; zero custom axioms.
    Archive `statements_only.tar.gz`, 69,913 bytes,
    SHA-256
    8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796.
    The paper itself was not opened this round.
276. Horvath, O. (2026) — entry 239, continued.
    Appendices D–E read in full 9 December 2026 via
    the live browser (browser task
    398638a0-b70d-5bd9-b0b6-de7d7870807e): Appendix D,
    "Four Ed25519 verification tiers" (p. 24), four
    tiers T1–T4 (`verify_accepts_iff`,
    `verify_accepts_iff_point`,
    `verify_accepts_iff_point_eq`,
    `verify_accepts_iff_decompress`); Appendix E,
    "SLH-DSA verification certificates and their
    cones" (pp. 24–25), eleven certificates over the
    extracted SLH-DSA-SHA2-128s verify path (leaf 18)
    — ten loop theorems plus `slh_verify_128s_accepts_iff`
    — with five uninterpreted hash oracles (`h_msg`,
    `f`, `h`, `t_l`, `t_len`). The paper is now read
    in full.
277. Palomar registry (2026). Entries registered
    9 December 2026, via search results 9 December
    2026: PALOMAR-2026-12-09-000021 (proof of
    arXiv:2501.03234 Conjecture 4.4, Theta Arithmetic
    Sum Growth) and PALOMAR-2026-12-09-000003
    (Erdős Problem #264, irrationality sequence
    2^(2^n)); further entries registered 8 and
    7 December 2026. Each entry records the Lean
    version, proof and statement checksums, and
    verification by Lean's kernel plus the independent
    kernels con-ron and nanoda.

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
