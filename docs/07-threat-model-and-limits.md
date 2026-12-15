# 07 — Threat model and limits

BankProof is designed for an adversarial reporter. Assume the bank
may want to look solvent when it is not. This document names what
the system catches, what it does not, and what must come from
law, supervision, or other data sources.

> **The honest sentence (R6).** BankProof proves only that the
> numbers a bank chose to report satisfy the rules it chose to
> state, as of one stated instant: of the ten invariants, only
> Invariant 8 — the Merkle-sum commitment — binds an adversarial
> reporter, and only over the liability list it supplied;
> Invariants 1–7 recheck the reporter's own arithmetic; the asset
> side is attestation by named signatories, not proof; and a bank
> that lies at input, omits accounts nobody checks, or rewrites a
> history nobody archived can still publish a PASS.
>
> *O BankProof prova apenas que os números que um banco escolheu
> reportar satisfazem as regras que ele escolheu declarar, num
> instante declarado: dos dez invariantes, só o Invariante 8 — o
> compromisso de Merkle-sum — vincula um relator adverso, e só
> sobre a lista de passivos que ele entregou; os Invariantes 1–7
> rechecam a aritmética do próprio relator; o lado dos ativos é
> atestação por signatários nomeados, não prova; e um banco que
> minta na entrada, omita contas que ninguém verifica, ou
> reescreva um histórico que ninguém arquivou ainda pode publicar
> um PASS.*
>
> This sentence accompanies every PASS verdict displayed, in the
> dashboard and in feeds consumed by third parties. A PASS without
> it beside it is an implicit certificate of solvency.

## Attacks it catches

| Attack | Caught by |
|---|---|
| Books do not add up (`A ≠ L + E`) | Invariant 1, mechanical |
| Ratios below minima | Invariants 2–7, mechanical — against the *effective* minimum (4.5% + buffers + P2R, with the dated output-floor factor), not the bare 4.5%; a breach of the buffer alone is `BUFFER_BREACH`, not `FAIL` (see `docs/02` §2.2 / `docs/03`) |
| Omitting a liability from the total | Merkle sum root ≠ published `L`; depositor inclusion check; and the completeness mechanism of §07.2 below (sampling, dispute, independent second entry) |
| Counting the same asset twice | Invariant 9 — **attestation, not a mechanical check**: no code today verifies uniqueness / partition / exclusion of encumbered assets. The check is specified in `docs/02` §2.5 as "1–7 mechanical; 8 by the tree; 9–10 by attestation" until the mechanical check exists |
| Counting encumbered assets as liquid | Encumbrance flagging, HQLA exclusion — attestation until Invariant 9 is mechanical (same caveat as above) |
| Silently rewriting history | Hash-chained snapshots **plus** the transparency log and independent archiver (`docs/06`, R5): a rewrite breaks the chain only if someone kept the old head. Without the log and archiver, a bank that is its own witness proves nothing about history |
| Stale valuations presented as current | Valuation dates published; stale flag (freshness rule, `docs/06`; PASS ≤ 36h, STALE 36h–7d, FAIL > 7d as published design defaults) |
| Stopping publication when things go bad | Dashboard shows the gap; two missed snapshots put the bank on the public list of non-publishers (see `docs/16`) |

## Attacks it does NOT catch alone

| Attack | Why not, and what closes the gap |
|---|---|
| Lying at the data-entry door (fake loans, fake deposits) | No proof system verifies inputs it is given. Closed by: auditor sampling, custodian statements, reconciliation with payment systems and the central bank, and criminal liability for false attestation. For cash deposits specifically, the independent second entry of §07.3 turns reconciliation from a hope into a record produced by the operation itself — it closes the cash channel, not lying at the door in general. |
| Unreported off-balance-sheet vehicles | The model checks what is reported. Closed by: supervision, whistleblowing, reconciliation, and legal disclosure duties. |
| Wrong risk weights (a risky loan weighted as safe) | Weights are inputs. Closed by: publishing weights per class, Basel output floor (dated factor by jurisdiction, not a fixed 72.5%), supervisory challenge, and market comparison. |
| Collusion (bank + auditor + custodian together) | No technical system survives total collusion. Closed by: rotation, multiple independent attestors, public data, and the fact that a public proof creates many independent checkers. The cash rule of §07.3 raises the cost of collusion from one writer to a conspiracy of two (three, counting settlement) — it does not eliminate it. |
| A run that is rational (depositors flee a solvent bank) | Solvency ≠ liquidity under panic. LCR/NSFR mitigate; lender-of-last-resort and deposit insurance are policy, not software. A public FAIL can itself trigger the run it announces — see the supervision-precedence note in §07.5. |

## The limit, stated plainly

> BankProof proves that *reported* numbers satisfy *stated* rules.
> It raises the cost of lying — a lie must now be consistent across
> a Merkle tree, a hash chain, custodian statements and public
> re-computation, every day, in front of everyone — but it does not
> make lying impossible. Anyone claiming otherwise is selling
> something.

## 07.1 What "catches" means here

Three words in the tables above are doing different work and must
not be confused:

- **Mechanical** — a check the verifier runs on the snapshot
  itself, with no human judgement. Only Invariants 1–7 (against
  the effective minimum) and the tree-sum part of Invariant 8
  (`treeSum = leafSum`) are mechanical today.
- **Attestation** — a named signatory asserts it; the system
  records who asserted it and when, and publishes the assertion
  for challenge. Invariants 9–10 (except presence and freshness
  of the attestation itself) are attestation today.
- **Detection with a published probability** — the completeness
  mechanism of §07.2 does not prove that no account was omitted;
  it publishes the probability that an omission of a given size
  would have been detected, and a procedure for turning a
  detection into a consequence. That is the only sense in which
  BankProof "catches" omission.

## 07.2 Completeness mechanism (R9): sampling, dispute, coverage

Completeness is a probability, not a binary (deliberation, dissenso
12, C5). The mechanism has three legs: random sampling from an
external frame, a dispute procedure with consequence, and a
published coverage metric. The canonical specification lives in `docs/04` (section
"Completeness mechanism") — application by the cryptography
counsellor, pending at the time of writing; this section is the
economic analysis of that mechanism.

### 07.2.1 Sampling — the corrected statistics

Per daily snapshot, the archiver draws **n = 300 accounts** from
the external frame, with allocation proportional by balance band
(bands published in the snapshot), using a public seed derived
from the previous snapshot's hash (reproducible by any third
party). In parallel it takes a **census of the 100 largest
balances** in the frame — a deterministic stratum, not a draw.

The power of the random draw, for omission of a fraction `f` of
the accounts, is:

```
P(detect | f, n) = 1 − (1 − f)^n
```

- `f = 1%`, `n = 300`: `1 − 0,99^300 = 95,1%`. The 95.1% comes
  from the 300 alone.
- The minimum `n` for 95% at `f = 1%` is 299
  (`ln(0,05)/ln(0,99) = 298,07`); 300 is the first integer with
  margin.
- The 100 largest are **not** added to the 300 as if `n = 400`
  (which would give a false 98.2%). They are a census stratum:
  if the 1% omission is concentrated in the largest accounts,
  the census detects it with much higher probability than 95%;
  if it is concentrated in small accounts, the census adds
  almost nothing. **Power by count and power by value are
  published separately, never merged into one `n`.**

Qualifications that must travel with the number:

1. **Drawn ≠ responded.** Real power uses the number of checks
   *completed with a response*, not drawn. With response rate
   `r`, the effective `n` is `300·r` (in expectation): `r = 0,8`
   → 91.0%; `r = 0,5` → 78.0%. The snapshot publishes
   `sampled_count`, `responded_count`, and power computed over
   the responded. The response rate is published **by balance
   band**, with a follow-up protocol for non-respondents: a
   responded sample can be selected *by* the risk — the omission
   may concentrate exactly among the non-respondents.
2. **The frame must exist and be complete.** The formula assumes
   the external frame lists every account that could be omitted.
   The FGC census, the natural candidate frame, has been stopped
   at the 08/2026 base for 3.5 months (`docs/12` §12.3.3, December
   2026 update). Sampling from a stopped frame detects omission
   *inside the stopped frame*, not omission of accounts opened
   after it. The `frame_asof` field is mandatory, and a frame
   older than 90 days downgrades the snapshot to STALE
   (coverage), not PASS. Worse, the stopped frame is also the
   source the FGC would use to pay — the completeness mechanism
   and the payment mechanism share the same single point of
   failure. Who holds the frame, who draws, and how the draw
   preserves the secrecy of the non-drawn (banking secrecy, LC
   105/2001; LGPD) still need their own design — without it, R9
   is a formula without a data source.
3. **The curve, not one point.** At `f = 0,5%`, n = 300 gives
   only 77.8%; at `f = 0,1%`, 26.0%; for 99% at `f = 1%`, 459
   draws would be needed. The project detects large omissions
   well and small omissions badly, and must publish the whole
   curve, not a single point. The 1% detection threshold is a
   design choice, not a property of nature.

### 07.2.2 Inclusion endpoint and dispute

- The public inclusion-verification endpoint is hosted by the
  **archiver**, not by the bank. An endpoint at the bank is the
  bank attesting to its own omission. Verification compares the
  proof against the **published root** in the transparency log,
  never against a root delivered in the bank's app.
- Dispute in three steps (MED model, Res. BCB 1/2020, art. 41-B
  — text to be verified): (1) private check against the
  published root; (2) formal challenge to the supervisor/FGC
  with evidence (holder-signed leaf + statement), answered in
  **7 calendar days**; (3) a successful dispute → snapshot
  **FAILED — Inv. 8**, referral to the supervisor, and a chained
  public record. Three successful disputes in a quarter trigger
  an audit of the creditor list. The judge is named per
  deployment (pending institutional decision).
- A confirmed omission — by any route (sampling, dispute,
  reconciliation) — downgrades the snapshot to FAILED — Inv. 8
  with referral to the supervisor and a chained public record.
  Omission is the only failure that by itself downgrades the
  whole snapshot, because it is the only one that contaminates
  the denominator of everything else.

### 07.2.3 Whistleblower bonus — design parameter, application DEFERRED, with anti-fraud defence (D18)

The bonus formula is retained as a **design parameter, not a
rule in force**:

```
bonus = min(max(R$ 500, 0,5% of the omitted balance), R$ 50.000)
```

paid by the bank. **Its application is DEFERRED** until the
anti-fraud defence below is specified in `docs/04` (section
"Completeness mechanism") and the cost per verification is
measured in the pilot. Without the defence specified, the bonus
must not be applied — an unguarded bonus finances the fraud it
was meant to fight.

**The anti-fraud defence (C5 tie-break, D18):**

1. **Pays only on a successful dispute.** The bonus is paid
   only after success is confirmed by the judge named per
   deployment (item 12), never on mere challenge. The lesson of
   the MED is that cheap challenges multiply requests, not
   confirmed fraud (acceptance fell from 72.5% in 2022 to 9.1%
   in Jan–Oct/2026).
2. **Burden of proof.** The claim must present a holder-signed
   leaf + statement, verified against the **published root** in
   the log and against the external frame — never against a root
   delivered in the bank's app. The claimant proves the account
   exists and is not in the tree; the bank proves the contrary
   by showing the leaf in the tree. Whoever alleges the omission
   carries the leaf; whoever denies it carries the inclusion
   proof.
3. **Fabricated claim.** Challenging in bad faith with a false
   document is a crime of false attestation and **excludes the
   bonus**; a **repeated** fabricated claim (a second claim
   found to be fabricated) → exclusion from future bonuses +
   referral to the supervisor. The consequence is asymmetric by
   design: the cost of a fabricated claim must exceed the
   expected gain from the bonus, or the bonus funds the fraud.
4. **Operating cost as a precondition.** At 300 checks/day/bank,
   the operating cost of the mechanism may exceed the total bonus
   paid — before promising the bonus as "cheap", the pilot must
   measure the cost per verification. The bonus is not applied
   without that estimate.
5. **Honest caveat published with the bonus.** The R$ 50,000 cap
   makes the bonus weak for very large omissions (0.5% of
   R$ 10 million already hits the cap) — the main incentive for
   large omissions is not the bonus, it is the consequence
   (FAILED — Inv. 8 + referral + proposed add-on). The bonus is
   a proposed design parameter, to be decided with the
   supervisor/FGC — never a rule in force.

## 07.3 Cash deposits at another bank — independent second entry (D8)

**Status (C5 tie-break, D8): ADOPTED WITH MODIFICATIONS, phased
scope, as a COMPLEMENTARY completeness mechanism (R9) with a
general principle (Inv. 8c) — NOT as a universal rule and NOT as
the v0.2 R9 core.** The universal version is outside the core;
the phased version is R9 because it reconciles entries, which is
what R9 does, and complementary because the central completeness
mechanism remains sampling with an external frame + self-check +
signed leaves (item 12). The canonical formulation of the
principle (Inv. 8c) is to be entered in `docs/04` (and `docs/02`
§2.4) by the counsellors responsible for those files — pending at
the time of writing; here only the cross-reference and the
economic analysis.

### 07.3.1 The rule

> **Invariant 8c — Every entry has an independent counterparty
> (cash rule).** A cash deposit into a BankProof bank must be
> received by an independent authorised institution (a different
> bank, or an authorised correspondent/payment network acting as
> receiver), which records the receipt (amount, date-time,
> depositor identity, beneficiary bank and account) and settles
> it to the beneficiary bank through the interbank system
> (SPI/STR). The beneficiary bank's liability is recognised only
> against that record; a cash entry with no independent receipt
> record is published as `UNVERIFIED_ENTRY`, its amount stated
> separately, and it does not count toward a clean PASS. A
> mismatch between the receiver's record, the interbank
> settlement and the beneficiary's record — in amount, date
> (outside D+1 business days) or absence of one side — marks the
> entry `UNRECONCILED` and the snapshot STALE until reconciled.
> The rule generalises: any balance-sheet entry with no
> independent counterparty record is `UNVERIFIED_ENTRY`. Cash is
> the hardest case because it has no prior digital trail;
> electronic entries already carry their counterparty record
> (SPI/STR, custodian, contract). Two books that agree on a lie
> are still a lie — this rule raises the cost of the lie from one
> writer to a conspiracy of two, and makes the conspiracy visible
> in the reconciliation. It does not make fraud impossible.

Terminology: what the user described is **segregation of duties
/ dual control**, not constitutional due process (CF art. 5º,
LIV). The name used here is "independent second entry for cash
deposits" — never unqualified "due process". Nothing about this
rule goes in the Abstract or §1 of the paper; it enters §9 and
§8.

### 07.3.2 Phased scope

- **Phase 1: cash deposits ≥ R$ 50,000.** This threshold already
  exists in Circular BCB 3.978/2020, art. 49 (communication to
  Coaf). Within phase 1, **all receipts, always** — every deposit
  at or above the threshold carries an independent receipt record.
  Below the threshold: sampling (R9) and `UNVERIFIED_ENTRY` **by
  design**, not by omission.
- **Phase 2:** extend downward as measured by the cost per
  reconciled deposit in the pilot (extension criterion recorded
  as a design pending item, not a vote).
- **"Another bank"** includes authorised correspondents and
  authorised payment networks, not only banks — otherwise the
  friction kills adoption. The rule obliges the **bank** to
  recognise the entry only against an independent record; it does
  not oblige the **customer** to deposit at another bank.

### 07.3.3 Three-way reconciliation — and where the honest limit lives

Three legs, reconciled by the **archiver** (two banks reconciling
each other with no third party is the same self-witness problem,
in miniature):

- **A — the beneficiary bank** (the liability);
- **B — the receiving bank** (the cash receipt);
- **BCB — settlement** (SPI/STR liquidation between B and A).

Settlement closes the C→B leg; the D→C leg (the cash handed to
the second bank) remains a statement by B — that is exactly
where the honest limit lives. The second bank publishes **its
own root**, which is what turns its second record into a
commitment rather than a claim. Publication is by reference with
a hash, never data in the clear (LGPD / LC 105/2001).
`correlation_id` = hash of receiver ‖ depositor ‖ timestamp ‖
amount ‖ nonce. Reconciliation, even when perfect, must be
**published**: 100% reconciliation without publication is
indistinguishable from no reconciliation.

**Consequence of a mismatch — sequenced (D8):** STALE during the
reconciliation window (D+1 business day) → DISPUTED after the
window if unreconciled → **FAILED — Inv. 8** if the
investigation confirms omission or duplication.
Investigation/dispute runs in 7 calendar days (the same period
as the inclusion dispute, item 12 — provisional, subject to the
same textual confirmation). The `pending` threshold applies to
the aggregate in parallel: aggregate pending above 1% of the
day's cash value → INCOMPLETE; a single small isolated mismatch
does not downgrade the whole snapshot. The economic reason for
the sequence: STALE is absence of verdict — a D+1 clerical error
is not fraud, and punishing it as fraud destroys the signal;
FAILED only after confirmation, because it is the consequence
that bites (referral, add-on, bonus) and cannot rest on an
uninvestigated divergence. A divergence is of value, of date
(outside the settlement window), or of absence of one side.

**Quantification (simple model, stated assumptions — not
measured empirical rates):** with effective reconciliation,
P(passing) falls from `1−p` to `(1−p)²`, where `p` is the
probability that a single false record is audited/detected.
With `p = 0,1`: passing falls from 90% to 81% — little. With
`p = 0,5`: from 50% to 25% — much. The honest conclusion is
conditional: **the rule raises the cost of fraud a lot only if
reconciliation is actually done and published**; without
reconciliation, two unreconciled books are two pieces of paper,
not two witnesses. Systemic friction recorded: cash in
circulation R$ 334.1 bi vs. demand deposits R$ 316.6 bi
(Oct/2026) — that is what justifies phasing, not rejection.

### 07.3.4 Honest limits: what the idea does NOT solve

1. **Collusion between the two banks.** If B and C conspire,
   the two books agree on a lie. The rule raises the cost; it
   does not eliminate it. Collusion between the managements of
   two banks is rare but is exactly the profile of systemic
   fraud (the Master case, `docs/12` §12.5–§12.6, involved a
   whole conglomerate, not an isolated bank).
2. **The second bank fabricating alone.** C can record a cash
   entry that never happened (to favour B, or through a
   corrupted employee at C). The rule moves the single point of
   failure from B to C; it does not remove it. What stops it is
   the same thing that stops B today: audit, reconciliation of
   C's physical cash, and the fact that C must justify where the
   cash went (cash must physically be somewhere — or have left
   through another recorded channel).
3. **Money that never existed (two books agreeing on a lie).**
   The central case: B and C record R$ X that never existed in
   cash. The two records reconcile perfectly — and
   reconciliation, the detection mechanism, passes. What catches
   this case is not reconciliation between B and C; it is
   reconciliation with **physical cash** (cash counting, cash
   transport, vault records) and with the **origin** of the
   money (where did the cash come from? who delivered it?). The
   rule creates a second record; it does not create money.
4. **Cash diverted after registration.** D delivers R$ X to C;
   C records it; the cash is diverted between C and B (or inside
   C) and never reaches B; B records it anyway (or records it
   and C records a transfer that never happened). Here the books
   diverge — and that is where the rule works: the mismatch is
   the signal. But the signal exists only if someone compares
   the books in time.
5. **Splitting / "laranjas" (straw men).** The rule does not
   stop cash deposits split across many depositors/straw men at
   many different C banks, each below any attention threshold.
   The defence is aggregation by ultimate beneficiary
   (CPF/CNPJ), not by transaction.
6. **It does not touch the rest of the balance sheet.** Fake
   loans, overvalued assets, wrong risk weights,
   off-balance-sheet vehicles — none of these pass through a
   cash deposit. The rule is a completeness mechanism for the
   **cash liability**, not for solvency.

### 07.3.5 Generalisation: every entry without an independent counterparty (Inv. 8c)

Cash is the hardest case because it has no prior digital trail;
the principle generalises to every balance-sheet entry. By
`source_kind`: electronic transfer (SPI/STR record); cash via
another bank (receiver record, §07.3.1); intra-group credit;
internal adjustment with no counterparty — the last with
justification and signatory, counting toward the exceptions cap.
Suggested exceptions cap: **0.1% of the value of the period's
entries** (starting number to calibrate, not a rule). Any entry
with no independent counterparty record is `UNVERIFIED_ENTRY`,
its aggregate amount published in the snapshot and excluded from
a clean PASS (the snapshot becomes PASS-with-qualification, with
the unverified amount itemised).

Where the rule sits in the system: sampling detects the omission
*afterwards*; the independent counterparty prevents it
*beforehand*. They are the two legs of the same R9 completeness
mechanism, specified in `docs/04`.

## 07.4 What this document does not claim

- No claim of "real-time" verification anywhere in this project:
  the stock is **daily**; only the flow (Pix/SPI) settles in
  real time, 24/7. The honest phrase is "daily for the stock,
  real time for the flow".
- No consequence in `docs/16` (enforcement proposal) is a rule
  in force; the sanctionary half of that table is a proposal to
  be submitted to the supervisor, labelled line by line.
- The withdrawal of FGC coverage as a sanction is expressly
  rejected (see `docs/16` §16.4).

**Cross-references — state at the time of writing (2026-12-09).**
`docs/04` Inv. 8c and the "Completeness mechanism" section, the
archiver role in `docs/06` (R5), and `docs/15-adoption-path.md`
are applications by the counsellors responsible for those files,
pending when this document was written — they are cited here as
the places where the canonical formulations live, not as text
already present. If any of them is renamed or reshaped in
application, the cross-reference here follows the new location.

## 07.5 Supervision precedence (D12/D13) — decided

> **Supervision precedence (D12/D13, decided).**
> 1. **Default rule: simultaneous publication.** The transparency log is the single publication event. The supervisor (BCB) and the market see each verdict at the same time, through the same log — except the FAIL verdict, under para. 2.
> 2. **Exception: advance notice for a confirmed FAIL only.** A confirmed FAIL (a final verdict with no pending dispute, including FAILED–Inv. 8 and FAIL following an upheld dispute) is delivered first to the BCB and to the FGC, through a confidential channel, with an advance W — a fixed interval, published per deployment before the first real snapshot, equal for all banks, with no per-bank and no per-snapshot discretion, agreed with the BCB, and subject to: (i) W of at most 12 hours; (ii) W short enough that the snapshot is not STALE when published (36h freshness limit); (iii) W long enough for the supervisory response to exist. PASS, BUFFER_BREACH, INCOMPLETE, STALE, DISPUTED and SUPERSEDED have no advance notice.
> 3. **Purpose of W.** W is time for the supervisor to execute a pre-agreed standing response protocol (communication, liquidity, FGC readiness) — not time to negotiate the verdict. Any attempt to negotiate or delay the verdict during W is recorded in the log as an event.
> 4. **Fallback: simultaneity, never blocking.** Agreement on W is sought with the BCB before the first real FAIL. If there is no agreement before the first real FAIL, the FAIL is published simultaneously, under para. 1. In no case does lack of agreement block publication of a FAIL.
> 5. **Publication at the end of the window.** At the end of W, the FAIL is published immediately, with the dispute context attached — no discretionary delay, no suppression by bank, no negotiated "delayed FAIL". Publication at expiry is automatic, regardless of any supervisor action.
> 6. **A leak cancels the window.** If the FAIL verdict leaks during W, through any channel — including an observable anticipation of FGC contributions — the public publication is immediate, with the full verdict and the attached context. The window ends at the instant of the leak.
> 7. **Confidentiality during W.** The verdict in the window is confidential supervisory information: the BCB and the FGC may not trade on it nor disclose it before the public time; a breach is recorded in the log. The FGC receives the verdict as deposit insurer, for operational readiness (creditor-list verification), not as supervisor.
> 8. **Two times in the log.** The log records the supervisor time and the public time; the 24h observation rule and freshness count from the public time. `bankproof lint` counts as "published" at the public time.
> 9. **Decided before the first real FAIL.** W and the agreement with the BCB are decided before the first real FAIL, never after. No real FAIL is published before this rule is agreed with the supervisor; if the embargo duration is not agreed before the first real FAIL, the rule falls back to pure simultaneity (para. 4).
> 10. **Notification.** The BCB and the FGC receive an automatic notification at the instant of publication.

Decidido por desempate do Conselheiro 3 (regulação) em 2026-12-09; ver tiebreak-D12-D13-decision.md. No deployment publishes a real FAIL before the rule is agreed with the supervisor, and the informational consequences of this section apply to snapshots published under the rule above. The reflexivity behind the dispute is real either way: a public FAIL can realise the insolvency it announces, and the channel of informational contagion between audiences (FGC anticipates contributions → market reads FAIL → run) is the dominant risk of the scope expansion.

## Privacy and safety

- Individual depositor data must never be published. Leaves use
  salted pseudonymous identifiers; inclusion proofs travel over a
  private channel.
- Aggregates must be checked for re-identification risk when a
  bank is small or a category has few members (publish a coarser
  aggregate instead).
- The system must not become a tool for bank runs: publish on a
  fixed schedule, with context, and with the supervisor's
  communication — a FAILED verdict needs an explanation channel,
  not just a red light.
