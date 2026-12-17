# BankProof: Publicly Verifiable Bank Accounting via Merkle Sum Trees and Formal Invariants

**The BankProof Contributors**

*Preprint draft, version 0.1 — 6 December 2026. This manuscript has not yet been submitted to arXiv. It is the companion paper to the open-source BankProof project (code MIT, documentation CC0). A LaTeX version of this manuscript, intended for arXiv submission, is `paper.tex` in the same directory.*

*Suggested arXiv categories: primary `q-fin.RM` (Risk Management); cross-list `cs.CR` (Cryptography and Security). See `SUBMISSION.md`.*

---

> **Errata (2026-12-17).** This v0.1 draft predates the current
> implementation and must not be read as its description: (1) Lean was
> removed on 2026-12-10 (see `../CHALLENGE.md`); the method is the
> hardened Python verifier, and §5.4's Lean challenge is retired.
> (2) The §5.3 "prototype gap" is closed: sums are bound into node
> hashes (canonical encoding v1), with JavaScript/C/Go cross-checks.
> (3) Theorems 1–5 are about the honest construction. Against an
> adversarial reporter, the grouped inclusion proof's `group_sum` is
> asserted, not derived from hidden balances: the verifier now
> rejects `group_sum` below the checking depositor's own balance,
> oversized/duplicate groups, and unreconciled leaf counts, but a
> group sum that omits *other* depositors is detectable only by
> those depositors checking — completeness needs coverage, not
> arithmetic alone. A revised manuscript is future work; this draft
> is kept for the record and has not been submitted.

## Abstract

Fractional-reserve banking is lawful in every country in the world. Banks have nevertheless failed — and committed accounting fraud — throughout economic history. The problem is not fractional reserve itself. The problem is that solvency is asserted in a quarterly PDF and verified by a handful of people behind closed doors, months after the fact.

This paper presents BankProof, a design for making bank solvency publicly and continuously verifiable. A bank publishes, at least daily, a signed *proof object*: its balance-sheet totals, its Basel III capital, leverage and liquidity ratios, and a Merkle sum-tree commitment to its liabilities, hash-chained to the previous snapshot. We state the soundness of a bank as ten formal invariants — the balance-sheet identity, the Basel III minima (CET1 4.5%, Tier 1 6%, total capital 8%, leverage 3%, LCR and NSFR 100%), and three completeness invariants (liabilities complete, no double counting, valuation stated) — and we prove the core theorems about the Merkle sum tree on which the completeness invariants rest: the root sum equals the sum of the liabilities; an inclusion proof is sound and complete; and no liability can be omitted or double-counted without changing the published root or total, under the standard collision-resistance assumption on the hash function.

We state the honest limit plainly and prove nothing past it: BankProof proves that *reported* numbers satisfy *stated* rules. It cannot prove that a bank did not lie at data entry. That gap is closed by attestation, reconciliation against payment systems, sampling, and legal liability for false attestation — mechanisms the design names and schedules, rather than assuming away. We illustrate the design with the Brazilian case: Pix is a payment rail that moves demand deposits, not a currency, and the stock of money it moves — M1 to M4 — is a sum of banks' liabilities that the public currently learns monthly, in aggregate, with a lag of about four weeks. A daily, bank-by-bank proof object would make that stock verifiable in something close to real time.

**Keywords:** bank solvency; proof of liabilities; Merkle sum tree; Basel III; formal verification; Pillar 3 disclosure; Pix; monetary aggregates.

---

## 1. Introduction

A bank's solvency is a claim about arithmetic. Assets equal liabilities plus equity. Common Equity Tier 1 capital, divided by risk-weighted assets, must be at least 4.5%. High-quality liquid assets must cover thirty days of stressed net outflows. These are not matters of judgement in the first instance; they are inequalities over numbers the bank already holds in its general ledger. And yet, in practice, solvency is asserted in prose — a quarterly report, a press release, an auditor's signature — and checked by sampling, behind closed doors, months after the positions were taken.

Bitcoin solved a narrower version of this problem in public. It is pseudonymous, yet anyone can verify the total issued, the maximum emission, and every movement, without asking permission [18]. BankProof asks the same question for banks: *can a bank prove, continuously and in public, that its numbers add up?*

The answer this paper defends is: yes, for the numbers as reported — and that qualification is the whole design. A bank cannot publish a ledger of individual accounts; privacy law, bank secrecy, and basic decency forbid it. But it can publish aggregates together with cryptographic commitments that bind those aggregates to the underlying accounts, and it can publish them daily, signed, hash-chained, and machine-checkable. A depositor can then verify that her own balance is included in the published total without seeing anyone else's. An auditor, a supervisor, a journalist, or any member of the public can re-run the ratio arithmetic from the published inputs. A failure to prove — a missing snapshot, a failed invariant — becomes visible immediately, not in the next quarterly report.

This paper makes three contributions. First, it states bank soundness as ten formal invariants (Section 4), covering the balance-sheet identity, the Basel III Pillar 1 minima, and completeness — the invariants that make the others meaningful, because ratios are easy to game by shrinking the denominator or the liability list. Second, it proves the core theorems about Merkle sum trees that underwrite the completeness invariants (Section 5): the root sum is the sum of the liabilities; inclusion proofs are sound and complete; omission or double counting necessarily changes the published commitment. These are the non-trivial theorems of the paper, stated precisely enough to be formalised in a proof assistant, and they are the subject of a companion formalisation challenge in Lean 4 (`formal/BankProofChallenge.lean` in the project repository). Third, it applies the design to Brazil (Section 7), where the instant-payment system Pix moves demand deposits for 86% of the adult population, while the stock of money Pix moves is published monthly, in aggregate, a month late.

We do not claim more than this. Section 9 states the limits: valuation, risk weights, and off-balance-sheet items are inputs, published so they can be challenged; a bank that lies at data entry can produce a valid proof of false numbers. What the design does is raise the cost of lying — a lie must now be consistent across a Merkle tree, a hash chain, custodian statements, and public re-computation, every day, in front of everyone — and it moves the argument to where it belongs: are the rules right, are the risk weights honest, are the inputs attested?

### 1.1 What BankProof is not

BankProof is not a bank, a central-bank digital currency, or a new currency. It is not a proposal to abolish fractional-reserve banking; fractional reserve is lawful and, in the Diamond–Dybvig sense, socially useful [3]. It does not hold customer funds, does not replace auditors or supervisors, and does not claim that any named real bank is solvent or insolvent. It is a public specification and a reference implementation for making the claim "this bank's numbers add up" checkable by anyone.

---

## 2. Background and motivation

### 2.1 Banks create most money — by lending

The textbook picture — banks take deposits, then lend them out — is not how modern money creation works. The Bank of England states it plainly: "Whenever a bank makes a loan, it simultaneously creates a matching deposit in the borrower's bank account, thereby creating new money" [1]. Werner (2014) reports the first empirical test of the question in banking history, monitoring a live loan from a cooperating bank, and finds the same: the bank created the money as it extended credit; it did not transfer it from another account [2]. (The credit-creation reading is contested in method; the Bank of England's 2014 account points the same way.)

The consequence is direct. If most money *is* bank deposits created by lending, then the money supply is, to a large extent, the sum of banks' liabilities. A system that cannot prove its liabilities in public cannot prove the money supply either. That is the link to Section 7: the stock of money is a balance-sheet fact before it is a statistic.

### 2.2 Banks are fragile by design

Diamond and Dybvig (1983) showed why banks exist and why they are fragile in the same move [3]. Banks transform illiquid assets (long loans) into liquid liabilities (deposits withdrawable on demand). That transformation is socially useful, but it has multiple equilibria: if depositors keep confidence, the bank works; if they panic, the run itself can kill a solvent bank, because long assets cannot be liquidated at full value in a day. Diamond, Dybvig, and Ben Bernanke received the 2022 Nobel Prize in Economics for this work. Deposit insurance is, in their analysis, the device that removes the bad equilibrium — and it works only if depositors *believe* it. Belief is easier when the numbers are verifiable. BankProof does not abolish Diamond–Dybvig fragility. It attacks one of its triggers: uncertainty about solvency. A run driven by a rumour is more likely when the truth is uncheckable; a run driven by a proven fact is at least a run for a reason.

### 2.3 Accounting can hide insolvency: Lehman Brothers

Lehman Brothers used "Repo 105" transactions — ordinary short-term repos booked as sales when the assets sold were worth more than 105% of the cash received — to remove about US$ 50 billion of assets from its balance sheet at quarter-end (US$ 38.6 billion late 2007, US$ 49.1 billion early 2008, US$ 50.38 billion mid-2008), improving its reported net leverage ratio from 13.9 to 12.1 [4]. The court-appointed examiner found the transactions had no business purpose beyond the accounting effect, and found colourable claims against senior officers for materially misleading financial statements and against the external auditor in connection with them. Lehman filed for bankruptcy on 15 September 2008.

The lesson is not "all banks do this". It is that a leverage ratio — a single number, published quarterly — *can* be moved by tens of billions with an accounting treatment, and that the auditor signed it. A daily, machine-checked proof does not make Repo 105 impossible, but it makes a quarter-end-only manipulation visible the other 89 days, and it forces the manipulation to be consistent across a hash-chained log.

### 2.4 Lawful opacity: Silicon Valley Bank

Silicon Valley Bank (SVB) broke no Repo-105-style rule to look solvent. Its 10-K for 2022, filed 24 February 2023, reported about US$ 209 billion in assets and US$ 175 billion in deposits at 31 December 2022, and the bank was described by its regulator as well capitalised [5, 6]. The same filing disclosed gross unrealised losses of US$ 15.16 billion on held-to-maturity securities against US$ 16.0 billion of stockholders' equity — about 95% of its equity — disclosed in a footnote and in fair value in parentheses, but not recognised in earnings or regulatory capital, because held-to-maturity bonds are carried at cost. On 9 March 2023 depositors tried to withdraw over US$ 40 billion in one day; the bank was closed on 10 March 2023 and the FDIC appointed receiver [5].

SVB's loss was *disclosed*. It was disclosed in a form almost nobody could act on — a footnote, months after the positions were taken, with no machine-readable verdict attached. BankProof's answer to SVB is not "more disclosure" in the abstract; it is disclosure *as a computation*: fair value alongside amortised cost, every day, with the ratio recomputed on both bases.

### 2.5 Basel exists because 2008 happened — and it is still prose

The Basel III framework sets the minima BankProof implements: CET1 4.5% of risk-weighted assets (RWA), Tier 1 6%, total capital 8%, a capital conservation buffer of 2.5%, a leverage ratio of 3%, a Liquidity Coverage Ratio (LCR) of at least 100% over a 30-day stress, and a Net Stable Funding Ratio (NSFR) of at least 100% over one year [7, 8]. The 2017 finalisation of the reforms ("Basel IV") constrains modelled RWA with an output floor of 72.5% of standardised-approach RWA [9].

Basel is the right rulebook; BankProof implements it rather than inventing one. But Basel as published is prose implemented by humans and checked by sampling. The gap BankProof closes is between the rule as written and the rule as *executed, daily, in public, by code anyone can re-run*. Pillar 3 (disclosure) already requires banks to publish capital and risk data. BankProof is Pillar 3 made continuous, standardised, and machine-verifiable — the same disclosure, but as data plus proof instead of a PDF.

### 2.6 Cyber risk is now a solvency risk

The IMF's April 2024 *Global Financial Stability Report* (Chapter 3) finds that cyberattacks have more than doubled since the pandemic; financial firms account for nearly one-fifth of reported cyber incidents, banks the most exposed; direct losses to financial firms totalled almost US$ 12 billion since 2004 and US$ 2.5 billion since 2020; and the size of extreme losses has more than quadrupled since 2017, to US$ 2.5 billion [12]. The Financial Stability Board's 2024 Annual Report continues the follow-up work on the March 2023 banking turmoil and on operational resilience, including third-party dependencies [13]. The EU's Digital Operational Resilience Act (DORA, Regulation (EU) 2022/2554), in force since 17 January 2025, requires financial firms to map critical functions, identify ICT third-party dependencies, test resilience, and report major incidents [14]. The July 2024 CrowdStrike faulty update — about 8.5 million Windows endpoints down, with no attacker involved — is the standing example that a single vendor can be a systemic event.

For BankProof this has two consequences. First, a bank's *proof system* must itself be hardened: a compromised proof is worse than no proof, because it carries false assurance. Second, a cyberattack that corrupts the ledger is a solvency event, and the proof system must be able to show *what changed, when*, from an append-only, hash-chained log — not from a database that can be rewritten.

---

## 3. Design: the proof object

### 3.1 Principles

1. **Public by default.** Aggregates, proofs, code, and specifications are public. Private by necessity: individual customer data never is.
2. **Formal where it counts.** Invariants are machine-checkable; prose explains them, it does not replace them.
3. **Basel-compatible.** The project implements existing regulation (Basel III/IV and national implementation); it does not invent a parallel legal system.
4. **Adversarial.** Assume the reporter may lie; design for attestation, sampling, reconciliation, and liability, not for trust.
5. **Incremental.** A synthetic prototype today; a real pilot with one cooperative institution tomorrow; a standard the day after. No step depends on the whole world agreeing first.
6. **Open to the maximum.** MIT licence for code, CC0 for documentation. No one owns the proof of solvency.

### 3.2 Architecture

The pipeline has four layers. *Ingestion* (private, bank-side) maps the general ledger, loan book, securities inventory, deposit system, and treasury feeds onto a public schema; nothing private leaves this layer except aggregates and commitments, and the mapping rules are versioned and published, so a change in mapping is visible. The *proof engine* (auditable, bank-side) is a set of pure functions over a snapshot: it computes the ratios, builds the Merkle sum tree, checks the invariants, and emits a signed proof object. It is deterministic — same input, same output, same hashes — so anyone can re-run it. The *public proof object* is the unit of publication: a JSON object containing all ratio inputs, the Merkle root, attestation references, the previous snapshot's hash, the bank's signature, and the verdict per invariant, published at least daily. The *public dashboard and verifier* show today's verdict per rule with the numbers, the history (missing snapshots shown as gaps, not smoothed over), a depositor inclusion-proof checker, and a one-click download of the raw proof object and the verifier code. Supervisors, auditors, journalists, and depositors run the same verifier; disagreement between the bank's published verdict and an independent re-run is itself a public event.

No blockchain is required. A hash-chained, signed log is enough; anchoring the chain's head in a public ledger is an optional extra, not a dependency. The system holds no customer funds and publishes no individual transactions; snapshots are aggregated.

### 3.3 The proof object, defined

**Definition 1 (Snapshot).** A *snapshot* at time $t$ is a tuple
$(A, L, E, \mathrm{CET1}, \mathrm{Tier1}, \mathrm{TotalCapital}, \mathrm{RWA}, \mathrm{HQLA}, \mathrm{Outflows}_{30d}, \mathrm{ASF}, \mathrm{RSF}, \mathrm{Exposure})$,
with a timestamp, a reporting currency, and a named source for each figure, together with a Merkle sum root committing to the liability list (Section 5) and signed attestations for the asset side (Section 6).

**Definition 2 (Proof object).** A snapshot is a *proof object* if and only if (i) it contains all the fields of Definition 1; (ii) Invariants 1–10 of Section 4 all check out mechanically from those numbers; (iii) the liability sum is committed by a Merkle sum root and the asset side is committed by signed attestations; and (iv) the whole object is signed by the bank and hash-chained to the previous snapshot, so a snapshot cannot be silently rewritten. A snapshot that fails any check is published as **FAILED**, with the failing invariant named. Silence — no snapshot — is itself a signal, and the dashboard must show the gap.

### 3.4 Prototype (v0.1)

A reference implementation in Python (6 tests passing) computes, from a synthetic bank balance sheet, the capital, leverage, and liquidity ratios, a Merkle sum tree over liabilities, and a pass/fail verdict against the Basel III minima. On the synthetic demo bank: CET1 12.40% (minimum 4.5%), Tier 1 13.60% (minimum 6%), total capital 15.60% (minimum 8%), leverage 6.10% (minimum 3%), LCR 128% (minimum 100%), NSFR 108.97% (minimum 100%), with liabilities of US$ 920,000,000 proven over 12,400 synthetic accounts and the committed total equal to the published liabilities. The full worked example is in Appendix A. No real bank data is used anywhere in the project; all examples are synthetic.

---

## 4. Formal model: ten invariants

Notation: all amounts are in a single reporting currency, at a single timestamp $t$. RWA denotes risk-weighted assets. Ratios are stated as exact rational inequalities; a published snapshot must state its rounding tolerance $\varepsilon$, and a failure beyond $\varepsilon$ is a failure, not a discrepancy.

**Invariant 1 (Balance-sheet identity).** $A = L + E$.

**Invariant 2 (CET1 ratio).** $\mathrm{CET1} / \mathrm{RWA} \geq 4.5\%$ (before buffers).

**Invariant 3 (Tier 1 ratio).** $\mathrm{Tier1} / \mathrm{RWA} \geq 6\%$.

**Invariant 4 (Total capital ratio).** $\mathrm{TotalCapital} / \mathrm{RWA} \geq 8\%$.

**Invariant 5 (Leverage ratio).** $\mathrm{Tier1} / \mathrm{Exposure} \geq 3\%$, where Exposure includes on-balance-sheet assets plus off-balance-sheet exposures (with credit-conversion factors) and derivative exposures. The leverage ratio is deliberately unweighted: it catches what risk weights miss.

**Invariant 6 (Liquidity Coverage Ratio).** $\mathrm{HQLA} / \mathrm{NetCashOutflows}_{30d} \geq 100\%$, where HQLA is high-quality liquid assets after haircuts and outflows are stressed (deposit run-off rates by depositor type, wholesale funding, drawdowns).

**Invariant 7 (Net Stable Funding Ratio).** $\mathrm{ASF} / \mathrm{RSF} \geq 100\%$ over a one-year horizon. A bank funded overnight to hold 30-year mortgages fails this even if it passes the LCR.

Buffers (capital conservation 2.5%, countercyclical, G-SIB/D-SIB surcharges) are *added* to the minima of Invariants 2–4; the published requirement must state which buffers apply and why. The effective CET1 requirement for a typical large bank is therefore often 7% or more, not 4.5%.

Ratios are easy to game by shrinking the denominator or the liability list. So completeness is itself an invariant — the invariants that make the others meaningful:

**Invariant 8 (Liabilities are complete).** $\sum$ liabilities in the Merkle sum tree $= L$. Every liability account is a leaf; the root commits to the sum. An auditor — or a depositor checking her own leaf — can verify inclusion; anyone can verify that the committed sum equals the published $L$ (Section 5).

**Invariant 9 (No double counting).** Each asset and each liability is counted exactly once, in exactly one category. Encumbered assets (pledged as collateral) are flagged and excluded from HQLA.

**Invariant 10 (Valuation is stated, not hidden).** Every asset class carries its valuation basis (amortised cost, fair value, modelled), its haircut, and the date of the last independent valuation. A ratio computed from stale or modelled values must say so.

The following is immediate from the definitions, but it is the property that makes the whole system a computation rather than an opinion:

**Proposition 1 (Decidability of the ratio invariants).** *Given a snapshot as in Definition 1, checking Invariants 1–7 is decidable by exact rational arithmetic: each is an equality or inequality over finitely many rational numbers. A verifier needs no judgement to check them, only the published inputs.*

What is *not* decidable by arithmetic alone is whether the inputs are true. That is the subject of Sections 5, 6, and 9.


## 5. Merkle sum trees: the core theorems

This section states the non-trivial theorems of the paper. They are the mathematical content that the companion Lean 4 formalisation (`formal/BankProofChallenge.lean` in the project repository) is written to prove; the theorem numbers here match that formalisation. Nothing in this section depends on banking: it is a statement about finite lists of non-negative integers, a hash function, and a tree.

### 5.1 Definitions

Let balances be non-negative integers in minor units of the reporting currency (cents, not rounded currency units, so that the sum is exact). Let $B = ((id_1, b_1), \dots, (id_n, b_n))$ be a finite list of accounts, with $b_i \geq 0$ and the $id_i$ pairwise distinct. Let $H$ be a hash function with fixed-length output.

**Definition 3 (Merkle sum tree).** Order the leaves by $id$. The leaf for account $(id, b)$ is the node $(\,H(\text{``leaf''} \parallel id \parallel b),\, b\,)$. An internal node over children $(h_L, s_L)$ and $(h_R, s_R)$ is $(\,H(\text{``node''} \parallel h_L \parallel s_L \parallel h_R \parallel s_R),\, s_L + s_R\,)$. Nodes are combined pairwise, level by level; if a level has an odd number of nodes, the last node is carried up unchanged. The *root* is the single node at the top; the empty tree has root $(\,H(\text{``empty''}),\, 0\,)$. We write $\mathrm{root}(B) = (R, S)$ for its hash and sum. The ``leaf'' and ``node'' prefixes are domain separation: a leaf hash can never equal a node hash by construction of the input string.

**Definition 4 (Inclusion proof).** An *inclusion proof* for account $(id, b)$ against a root $(R, S)$ is the list of sibling nodes on the path from the leaf to the root, together with, at each level, the position (left or right) of the node on the path. The *verifier* recomputes the leaf node from $(id, b)$, folds it with the siblings using Definition 3, and accepts if and only if the recomputed root hash equals $R$ and the recomputed root sum equals $S$.

**Assumption 1 (Collision resistance).** *The hash function $H$ is collision-resistant: no efficient adversary can find two distinct inputs with the same output. All theorems below are conditional on this assumption. Collision resistance is an assumption about $H$, not a theorem of this paper; if it fails, the theorems fail with it. In the reference implementation $H$ is SHA-256.*

### 5.2 The theorems

**Theorem 1 (Root sum).** *For every list $B$ of accounts, the sum component of $\mathrm{root}(B)$ equals the sum of the balances: $S = \sum_{i=1}^{n} b_i$.*

*Proof sketch.* By induction on the construction: each leaf carries its own balance as its sum, and each internal node's sum is the sum of its children's sums. The carried-up odd node keeps its sum. Summation is associative and commutative, so the order of combination does not matter. ∎

**Theorem 2 (Inclusion soundness).** *Assume collision resistance (Assumption 1). If the verifier accepts an inclusion proof for $(id, b)$ against a published root $(R, S)$, then $(id, b)$ is a leaf of the tree that produced $(R, S)$ — that is, the account with identifier $id$ and balance $b$ is present in the committed list.*

*Proof sketch.* The verifier recomputes the root hash from the claimed leaf and the supplied siblings. Acceptance means the recomputed hash equals $R$. Each internal hash commits to both children's hashes and sums (Definition 3), so, absent a hash collision, the recomputed path can equal the committed path only if every node on it — including the leaf — is the node the tree actually contains at that position. In particular the leaf hash $H(\text{``leaf''} \parallel id \parallel b)$ is the leaf stored in the tree, and, absent a collision, the tree stores that leaf only for the account $(id, b)$. ∎

**Theorem 3 (Inclusion completeness).** *For every leaf $(id_i, b_i)$ of $B$, there exists an inclusion proof that the verifier accepts against $\mathrm{root}(B)$.*

*Proof sketch.* Take the siblings on the path from that leaf to the root in the tree of Definition 3. The verifier's recomputation follows exactly the tree's construction, so it reproduces $(R, S)$. ∎

**Theorem 4 (No omission or double counting without changing the commitment).** *Assume collision resistance (Assumption 1). Let $B$ be the committed list and $(R, S) = \mathrm{root}(B)$. Let $B'$ be any list of accounts whose multiset of balances differs from that of $B$ — because an account was omitted, an account was added, a balance was changed, or an account was counted twice. Then $\mathrm{root}(B') \neq (R, S)$: either its root hash differs from $R$ or its root sum differs from $S$ (or both). In particular, a bank cannot publish a total $L' \neq \sum B$ together with the root $(R, S)$ of $B$ without the mismatch being visible, since Invariant 8 requires $L' = S$.*

*Proof sketch.* If the multiset of balances differs, either the sums differ — in which case Theorem 1 gives different root sums — or the sums coincide while the list differs. In the latter case the leaf sets differ, so the trees differ at some leaf; by induction up the tree, each ancestor hash commits to its children's hashes, so, absent a collision, the difference propagates to the root hash. ∎

**Theorem 5 (No cancellation).** *If every leaf balance is non-negative, then every subtree sum is at least as large as any single leaf balance in that subtree, and the root sum is at least as large as the largest single balance. In particular, a negative balance cannot be used to cancel a positive one: the construction rejects negative leaves (Definition 3 requires $b_i \geq 0$), and any tree built from non-negative leaves has all partial sums non-negative.*

*Proof sketch.* Immediate from Theorem 1 applied to subtrees: a sum of non-negative integers is at least each of its terms. The classic proof-of-reserves attack — inserting a fake negative balance to offset a real liability — is therefore excluded by construction, not by audit. ∎

### 5.3 What the theorems do and do not establish

Theorems 1–5 establish *internal* soundness: given the leaf list the bank supplied, the published root and total are bound to it, and any depositor can check her own inclusion. They do **not** establish that the bank supplied every account. That is a different claim, and it is closed by the mechanisms of Section 6 and Section 9: depositor self-checks (a missing account is discovered by its owner, and the more depositors check, the stronger the guarantee), reconciliation of the total against payment systems, central-bank reserve accounts, deposit-insurance records, and tax reporting, and auditor attestation of the leaf set's completeness on a sample plus controls, with liability for a false signature.

**Remark (prototype gap, stated honestly).** The v0.1 reference implementation computes the root hash over the ordered leaf hashes and publishes the total alongside it; it does not yet hash the sums into the internal nodes as Definition 3 specifies. The theorems above are therefore theorems about the *specified* construction, which the Lean formalisation implements, and the prototype is scheduled to be upgraded to it (a second implementation in a second language is part of the roadmap, so the two can cross-check each other). No claim in this paper rests on the prototype's simplified root.

### 5.4 The formalisation challenge

The definitions and theorems of this section are written to be formalised in Lean 4, building on Mathlib, with no `sorry` and no axioms beyond the standard ones: the companion file `formal/BankProofChallenge.lean` states Theorems 1–5 as formal statements to be proved, and the project invites contributions completing the proofs. The challenge is deliberately scoped: the theorems are about finite lists, natural-number sums, and a hash function treated axiomatically through Assumption 1 — no banking knowledge is needed to attempt them, only the definitions above. A completed formalisation would let the Merkle-sum-tree core of BankProof be checked by machine, the way Lean checks mathematics, and would make the project eligible for submission to the formal-mathematics collections that only accept formalisations of published work — which is one reason this paper exists.

---

## 6. Proof of assets: attestation, not self-assertion

Liabilities are provable by a tree because the bank knows every account. Assets are harder: a loan's value depends on whether the borrower will repay, a security's value depends on the market, and a building's value depends on an appraisal. BankProof does not pretend assets are as provable as liabilities. It makes the *claims about assets* explicit, checkable, and attributable.

Every asset (or asset class, for granular portfolios) is published as one line: a pseudonymised identifier, the gross amount, the valuation basis (amortised cost, fair value, or modelled), the date of the last independent valuation, the haircut applied, whether it is encumbered and to whom, the Basel risk weight, and the custodian or holder with a signed statement. A ratio that uses an asset without these fields is flagged **unattested** in the dashboard.

Three kinds of independent statement anchor the asset side. A *custodian or central-bank statement* — for cash, reserves, and securities held in custody, the holder confirms the balance; this is the strongest anchor and should cover as much of the balance sheet as possible. An *auditor attestation* — for loan books and modelled assets, the auditor confirms the valuation method, the sampling, and that the total matches the general ledger. And *market pricing* — for traded securities, the price comes from an independent market-data source with a timestamp, not from the bank's own model. Each attestation is signed, timestamped, and hash-linked to the snapshot it supports; an attestation older than the policy window is shown as stale, not as current.

Haircuts follow Basel for HQLA (Level 1: 0%, Level 2A: 15%, Level 2B: 25–50%, with caps on the Level 2 share); for other assets the haircut must be published and justified, and an unjustified 0% is a finding, not a default. An asset pledged as collateral (covered bonds, repo, central-bank borrowing) cannot also count as unencumbered liquidity: encumbered assets are excluded from HQLA and listed separately, with the encumbrance ratio published.

The honest sentence for the asset side is therefore: "On the reported data, with the stated valuation bases, haircuts, and attestations — each of which names its author and date — the ratios are X. The following assets are unattested or stale: …". That sentence, published daily and checkable, is already a large improvement over a quarterly PDF. It is also the direct answer to SVB (Section 2.4): had fair value been published alongside amortised cost every day, with the ratio recomputed on both bases, the US$ 15.16 billion unrealised loss would have been a daily, machine-readable fact rather than a footnote.

---

## 7. Brazil, Pix, and the money stock

### 7.1 The correction first: Pix is the rail, not the currency

Pix is not a currency, and the Banco Central do Brasil (BCB) does not "issue Pix money". Pix is an instant-payment arrangement operated by the BCB: a payer instructs a transfer, the payer's bank debits a demand deposit, the payee's bank credits a demand deposit, and the banks settle between themselves in central-bank reserves through the SPI (Sistema de Pagamentos Instantâneos), in real time, 24/7 [15].

That correction is not a pedantic footnote; it is the whole point of this section. There are two different things, and they must not be confused:

- **Flow** — how much money *moves*, and how fast. Pix is the flow champion.
- **Stock** — how much money *exists*, and who created it. That is M1, M2, M3, M4 — and BankProof's subject.

A country can have a perfect payment rail and still not know, in real time, how much money its banks have created. BankProof is the stock-side complement to Pix's flow-side achievement.

### 7.2 Pix in numbers

In 2025 Pix processed about 79.8 billion transactions and moved over R$ 35 trillion, with 148 million individual users (about 86% of the adult population), 12.8 million companies, over 920 million registered Pix keys, and 926 participating institutions; 5 December 2025 saw about 313.3 million transactions in a single day [15]. Pix launched on 16 November 2020 and by the first quarter of 2022 was already the most-used electronic payment method in Brazil. In the second half of 2025, Pix was 54.7% of all payment transactions in Brazil (BCB retail payment statistics).

### 7.3 The stock: M1–M4, October 2026

The BCB defines the aggregates by issuing system: the restricted monetary base is paper money in circulation plus bank reserves at the BCB; M1 is paper money in the hands of the public plus demand deposits in commercial banks — the money Pix moves; M2 adds savings and time deposits and securities issued by deposit-taking institutions; M3 adds fixed-income fund shares and repo operations registered in Selic; M4 adds highly liquid public securities. The monetary multiplier is $K = \mathrm{M1} / \text{restricted base}$ [16].

Table 1 gives the latest values at the time of writing, from the BCB's Sistema Gerenciador de Séries Temporais (SGS), reference month October 2026, published in the *Estatísticas Monetárias e de Crédito* press release of 27 November 2026 (end-of-period balances) [16].

| Aggregate | SGS code | Oct 2026 (R$ bn) | Oct 2025 (R$ bn) | YoY |
|---|---|---:|---:|---:|
| Restricted monetary base | 1788 | 438.0 | 431.9 | +1.42% |
| M1 | 27791 | 650.7 | 611.8 | +6.35% |
| M2 | 27810 | 7,910.9 | 7,193.9 | +9.97% |
| M3 | 27813 | 14,266.1 | 13,125.9 | +8.69% |
| M4 | 27815 | 16,173.9 | 14,602.9 | +10.76% |
| Multiplier $K$ | 7534 | 1.47 | 1.44 | — |

*Table 1: Brazilian monetary aggregates, October 2026 (BCB SGS). M1 decomposes into demand deposits R$ 316.6 billion (48.7%, SGS 27790) and paper money in the hands of the public R$ 334.1 billion (51.3%, SGS 27789). The published $K$ is the BCB's series (SGS 7534); the arithmetic ratio of end-of-period balances (M1/base ≈ 1.49) differs slightly from it, because the BCB's $K$ series is compiled on a different balance basis, and the published series is authoritative.*

Two facts matter for BankProof. First, the Pix-movable stock — demand deposits, R$ 316.6 billion — is less than half of M1: paper money in the hands of the public (R$ 334.1 billion) is now larger than demand deposits. A proof object for a Brazilian bank must therefore cover demand deposits first, and must not confuse them with M1 as a whole. Second, broad money grows on bank liabilities, not on base: M4 is up 10.76% year-on-year while the monetary base is up only 1.42%, with $K$ stable around 1.47. The expansion of the money stock *is* the expansion of banks' liabilities — the stock BankProof proposes to prove daily, bank by bank.

There is also a lag, and a revision. October's figures were published on 27 November 2026 — a lag of about four weeks — and they are revised after release: the September 2026 M4 figure was revised upward by R$ 11.5 billion in the same release. The public therefore learns the size of the money stock a month late, in aggregate, and the number can move after publication. A daily, bank-level proof object would make both the lag and the silent revision visible as they happen, rather than a month later.

### 7.4 What BankProof adds to Pix — and to the real

1. **From flow to stock, daily.** Each participating bank publishes a daily proof object: total demand deposits (the Pix-movable stock), proven by a Merkle sum tree, with CET1, leverage, LCR, and NSFR alongside. The BCB already publishes M1 monthly; BankProof would let anyone see the bank-by-bank components that add up to it, every day.
2. **Reconciliation of Pix flows against stocks.** Aggregate Pix outflows from a bank over a day must be consistent with the change in its proven deposit stock plus its reserve movements in the SPI. A bank whose Pix outflows persistently exceed what its proven stock can explain is a bank to look at — before it fails, not after.
3. **Legitimacy for Pix, and for the real.** Pix's legitimacy today rests on the BCB's word and on its working. A public, verifiable stock behind the flow would rest it on arithmetic as well: anyone could check that the deposits Pix moves exist, are covered, and are not double-counted. That is what "knowing M1, M2, … in real time" means in practice — not a new currency, but a *proven* one.
4. **A Brazilian pilot is the natural first pilot.** No other country has a central-bank instant-payment system with Pix's penetration (86% of adults). Brazil is where a real-time proof of bank liabilities would be most legible to the most people, most quickly.

BankProof does not issue a currency, a stablecoin, or "Pix money"; does not replace the BCB's monetary statistics (it gives them a bank-level, daily, verifiable source); does not publish individual Pix transactions or individual depositors; and does not change monetary policy. Knowing M1 in real time does not set the Selic rate; it informs the people who watch it.

---

## 8. Related work

**Proof of liabilities and proof of solvency.** The Merkle sum tree for proof of reserves was proposed by Maxwell (2013) [11] and developed into a full proof-of-solvency design by Buterin (2022): a Merkle sum tree of liabilities that each customer can check, a proof that no balance in the tree is negative, and signatures from the addresses holding the assets [10]. BankProof adapts that construction from crypto exchanges to banks, adds the Basel ratio invariants, the hash-chained daily schedule, and the attestor — and inherits its limits honestly (Section 9). The November 2022 collapse of FTX, in which customer assets were found to be missing on a large scale, made proof of reserves an industry practice overnight; it is also the warning. A proof published only after a collapse, as a snapshot, with no auditor and no schedule, is marketing. BankProof's design answers that with a schedule (daily at least), a chain (each snapshot hash-linked to the last), and an attestor (named, liable).

**Formal methods in finance and accounting.** The use of proof assistants for mathematics — Lean 4 in particular [19] — has shown that statements written as formal invariants can be checked by machine with no hidden gaps. BankProof applies the same move to accounting: the invariants of Section 4 are written to be formalised, and Section 5 states the theorems in a form a proof assistant can consume. Recent large-scale formal-mathematics collections — Google DeepMind's *Formal Conjectures* (a collection of formalised conjecture statements in Lean 4, used as a benchmark for automated theorem provers) and its *Formal Papers* (tens of thousands of AI-generated Lean 4 formalisations of published papers, released December 2026) — show that the infrastructure for machine-checked mathematics now exists at scale; this paper is written so that its theorems can enter that infrastructure, which requires a published paper as the source work.

**Basel, Pillar 3, and disclosure.** Basel's Pillar 3 already requires public disclosure of capital and risk; BankProof is Pillar 3 made continuous and machine-verifiable. The design is complementary to, not a replacement for, supervision under Pillar 2, deposit insurance, and the lender of last resort — all of which address risks (a rational run, a wrong risk weight, a fraudulent input) that a proof object cannot address on its own.

---

## 9. Limits and threat model

BankProof is designed for an adversarial reporter: assume the bank may want to look solvent when it is not. Table 2 summarises what the system catches and what it does not.

| Attack | Caught by |
|---|---|
| Books do not add up ($A \neq L + E$) | Invariant 1, mechanical |
| Ratios below minima | Invariants 2–7, mechanical |
| Omitting a liability from the total | Merkle sum root $\neq$ published $L$; depositor inclusion check (Theorem 4) |
| Counting the same asset twice | Invariant 9 + ledger mapping rules |
| Counting encumbered assets as liquid | Encumbrance flagging, HQLA exclusion |
| Silently rewriting history | Hash-chained snapshots; a rewrite breaks the chain |
| Stale valuations presented as current | Valuation dates published; stale flag |
| Stopping publication when things go bad | Dashboard shows the gap |

*Table 2: Attacks the proof object catches.*

What it does **not** catch alone: lying at the data-entry door (fake loans, fake deposits) — no proof system verifies inputs it is given; closed by auditor sampling, custodian statements, reconciliation with payment systems and the central bank, and criminal liability for false attestation. Unreported off-balance-sheet vehicles — the model checks what is reported; closed by supervision, whistleblowing, reconciliation, and legal disclosure duties. Wrong risk weights — weights are inputs; closed by publishing weights per class, the Basel output floor (72.5%), supervisory challenge, and market comparison. Collusion between a bank, its auditor, and its custodian — no technical system survives total collusion; closed by rotation, multiple independent attestors, public data, and the fact that a public proof creates many independent checkers. And a run that is rational — depositors fleeing a solvent bank — is not a solvency failure at all; LCR and NSFR mitigate it, and deposit insurance and the lender of last resort are policy, not software.

The limit, stated plainly: **BankProof proves that *reported* numbers satisfy *stated* rules.** It raises the cost of lying — a lie must now be consistent across a Merkle tree, a hash chain, custodian statements, and public re-computation, every day, in front of everyone — but it does not make lying impossible. Anyone claiming otherwise is selling something.

Two further limits deserve emphasis. First, *privacy and safety*: individual depositor data must never be published; leaves use salted pseudonymous identifiers and inclusion proofs travel over a private channel; aggregates must be checked for re-identification risk when a bank is small or a category has few members (publish a coarser aggregate instead); and the system must not become a tool for bank runs — publish on a fixed schedule, with context and with the supervisor's communication, because a FAILED verdict needs an explanation channel, not just a red light. Second, *valuation*: the asset side can never be "proven" the way a Merkle root is proven, and the paper does not claim otherwise; the honest sentence of Section 6 is the deliverable.

---

## 10. Roadmap and conclusion

The roadmap is incremental by design. Version 0.1 — this paper, the specification, and the Python prototype — establishes the invariants, the proof-object format, and the Merkle sum-tree core. Version 0.2 completes the Lean formalisation of Theorems 1–5, adds a second implementation in a second language so the two can cross-check each other, and passes a cybersecurity gate for the proof system itself. Version 0.3 is a pilot with a cooperative institution, with a Brazilian track first: Pix-settled deposits reconciled against the SPI and against M1. Version 1.0 is a stable proof-object format, a daily verifiable M1 proxy, and a supervisor and Pillar 3 view. Beyond that: public-ledger anchoring of the hash chain, zero-knowledge variants of the liability proof, tokenised deposits, and post-quantum signatures.

Non-goals, restated for clarity: abolishing fractional reserve; issuing a currency (including "Pix money"); holding customer funds; replacing auditors, supervisors, or the law.

Fractional-reserve banking is lawful, and it will remain. What can change — and what this paper argues should change — is the *verifiability* of the numbers on which it rests. A bank's solvency is arithmetic, and arithmetic can be proven in public, daily, by anyone with a computer. The theorems of Section 5 show that the completeness half of that claim is not a slogan but a provable statement about a tree. The limits of Section 9 show where proof ends and attestation, reconciliation, and law must begin. Between those two boundaries there is a system worth building: boring, in the best sense — a depositor opening a bank's public proof page, seeing today's ratios, clicking "verify", and her own computer re-checking the proof in seconds. Bank failure would still be possible. *Surprise* bank failure, caused by numbers that never added up, would be much harder.

---

## Appendix A. Worked example (synthetic data)

The prototype's demo bank (synthetic — no real bank data) publishes the following proof object. Amounts in US dollars.

| Quantity | Value | Minimum | Verdict |
|---|---:|---:|---|
| Assets $A$ | 1,000,000,000 | — | — |
| Liabilities $L$ | 920,000,000 | — | — |
| Equity $E$ | 80,000,000 | — | — |
| Balance-sheet identity $A = L + E$ | 0.00 difference | 0 | PASS |
| CET1 / RWA | 12.40% | 4.50% | PASS |
| Tier 1 / RWA | 13.60% | 6.00% | PASS |
| Total capital / RWA | 15.60% | 8.00% | PASS |
| Leverage (Tier 1 / exposure) | 6.10% | 3.00% | PASS |
| LCR (HQLA / outflows, 30d) | 128.00% | 100.00% | PASS |
| NSFR (ASF / RSF) | 108.97% | 100.00% | PASS |

Liabilities proven: US$ 920,000,000 over 12,400 synthetic accounts; Merkle root `d28d711a4deaa0b0441820353b1493904b03023075a70296d19a52e21b780da9`; committed total equal to published liabilities: true. Verdict: PASS — all invariants hold on the reported data.

## Appendix B. How to cite, licence, and data availability

**How to cite this paper.** The BankProof Contributors (2026). *BankProof: Publicly Verifiable Bank Accounting via Merkle Sum Trees and Formal Invariants.* Preprint, version 0.1, 6 December 2026. (arXiv identifier to be added on submission.)

**Licence.** The BankProof project's code is released under the MIT Licence and its documentation under CC0 (public domain). This paper is released under CC BY 4.0 for arXiv submission (see `SUBMISSION.md`); the documentation licence (CC0) and the paper licence (CC BY 4.0) are both permissive and compatible with formalisation in collections that accept only permissively licensed works.

**Code and data availability.** Specification, reference implementation, and formalisation sketch: https://github.com/ScorpionCodeBr/bank-proof. All worked examples use synthetic data. No real bank data and no customer data are included in the project, and none were used in this paper.

**Competing interests / funding.** None declared. The project is an open-source, volunteer effort; it is not a bank, a regulator, or a commercial product.

---

## References

[1] McLeay, M., Radia, A., and Thomas, R. (2014). Money creation in the modern economy. *Bank of England Quarterly Bulletin*, 2014 Q1.

[2] Werner, R. A. (2014). Can banks individually create money out of nothing? — The theories and the empirical evidence. *International Review of Financial Analysis*, 36, 1–19. doi:10.1016/j.irfa.2014.07.015.

[3] Diamond, D. W., and Dybvig, P. H. (1983). Bank runs, deposit insurance, and liquidity. *Journal of Political Economy*, 91(3), 401–419.

[4] Valukas, A. R. (2010). *Report of Anton R. Valukas, Examiner, Lehman Brothers Holdings Inc.* 11 March 2010. (Approximately 2,200 pages.)

[5] Board of Governors of the Federal Reserve System (2023). *Review of the Federal Reserve's Supervision and Regulation of Silicon Valley Bank.* 28 April 2023.

[6] SVB Financial Group (2023). Form 10-K for the year ended 31 December 2022 (filed 24 February 2023).

[7] Basel Committee on Banking Supervision (2010). *Basel III: A global regulatory framework for more resilient banks and banking systems.* Bank for International Settlements, December 2010 (revised June 2011).

[8] Basel Committee on Banking Supervision (2010). *Basel III: International framework for liquidity risk measurement, standards and monitoring.* Bank for International Settlements, December 2010.

[9] Basel Committee on Banking Supervision (2017). *Basel III: Finalising post-crisis reforms.* Bank for International Settlements, December 2017.

[10] Buterin, V. (2022). Having a safe CEX: proof of solvency and beyond. 19 November 2022. https://vitalik.eth.limo/general/2022/11/19/proof_of_solvency.html

[11] Maxwell, G. (2013). Merkle sum tree construction for proof of reserves. Unpublished proposal; discussed in Buterin (2022) [10].

[12] International Monetary Fund (2024). *Global Financial Stability Report*, April 2024, Chapter 3: Cyber Risk: A Growing Concern for Macrofinancial Stability.

[13] Financial Stability Board (2024). *2024 FSB Annual Report.* 18 November 2024.

[14] Regulation (EU) 2022/2554 of the European Parliament and of the Council of 14 December 2022 on digital operational resilience for the financial sector (DORA), in force 17 January 2025.

[15] Banco Central do Brasil (2026). *Relatório de Gestão do Pix 2023–2025.* August 2026.

[16] Banco Central do Brasil. *Estatísticas Monetárias* — Sistema Gerenciador de Séries Temporais (SGS) / Portal de Dados Abertos. Series 1788 (restricted monetary base), 27789 (paper money in the hands of the public), 27790 (demand deposits), 27791 (M1), 27810 (M2), 27813 (M3), 27815 (M4), 7534 (monetary multiplier K). Reference month October 2026, published in the *Estatísticas Monetárias e de Crédito* press release of 27 November 2026. Accessed December 2026.

[17] BankProof Contributors (2026). *BankProof v0.1 — specification, reference implementation, and formalisation sketch.* https://github.com/ScorpionCodeBr/bank-proof

[18] Nakamoto, S. (2008). Bitcoin: A peer-to-peer electronic cash system. https://bitcoin.org/bitcoin.pdf

[19] de Moura, L., and Ullrich, S. (2021). The Lean 4 theorem prover and programming language. In *Automated Deduction — CADE 28*, Lecture Notes in Computer Science 12699, 625–635. Springer.

[20] Firsching, M., Lezeau, P., Mercuri, S., Horváth, M. Z., Dillies, Y., Sønne, C., Wieser, E., Zhang, F., Hubert, T., Agüera y Arcas, B., and Kohli, P. (2026). Formal Conjectures: An open and evolving benchmark for verified discovery in mathematics. arXiv:2605.13171.

[21] Google DeepMind (2026). Formal Papers: Open collection of machine-checked mathematical and computer science formalizations in Lean 4. https://github.com/google-deepmind/formal-papers
