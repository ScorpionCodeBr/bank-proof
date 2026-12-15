# 16 — Enforcement proposal: consequences of a failed, stale or missing snapshot (v0.3)

> **Status: proposal, not law.** This document is a design
> proposal (v0.3) of the BankProof Advisory Council, phase 2,
> Counsellor 5 (Economics / threat model), applying consensus
> item 14, tie-break D3. **Nothing in this document is a rule in
> force.**
>
> *The consequences in this table are proposed design parameters,
> not rules in force. None of them exists today as a legal norm.
> They require legal validation (Pillar 2, Res. CMN 4.222/2013
> and 5.295/2026, Lei 6.024/1974) before any deployment treats
> them as sanctions. They are published so that the price of
> lying is stated in advance, not invented after the lie.*
>
> **Numbering note:** `docs/15` is the adoption path
> (`docs/15-adoption-path.md`); this file is therefore `docs/16`,
> not `docs/15` as proposed in phase 1.

## 16.1 Why a consequences table exists at all

A proof without a consequence is a press release. The threat
model (`docs/07`) raises the cost of lying by making the lie
consistent across a Merkle tree, a hash chain and public
re-computation — but consistency is only a cost if inconsistency
has a price. This document states that price in advance, in two
separate tables, because the two kinds of consequence have
different authors: the council can decide the informational ones;
only the supervisor (or the FGC, contractually) can decide the
sanctionary ones.

**History of the numbers (recorded, not applied).** The phase 1
proposal carried two calibrated-looking numbers: +50 bp on the
effective CET1 minimum for 90 days on a FAILED snapshot, and
+100 bp for 90 days on a confirmed omission. Both were **rejected
in that form** (D3): a Pillar 2 add-on is a supervisor's decision
in SREP, not an automatic effect of a software verdict, and
neither number exists today as a legal norm. They are recorded
here only as **withdrawn historical design parameters**, with the
reason for withdrawal — never as calibrated values. No number in
this document is a sanction.

## 16.2 The test every consequence must pass

> **Does the consequence punish the lie, or does it punish the
> weakness? Only the first is legitimate here.**

A capital add-on imposed when the bank is already weak is
**procyclical** — it tightens exactly the bank that needs slack
(the buffer exists, by design, to be *used* in stress, not to be
increased in stress). And the FGC's additional contribution
already prices the bank's risk (Res. CMN 4.222/2013; Res. CMN
5.295/2026, `docs/12` §12.4.1): adding a CET1 add-on + an
additional contribution + a public listing for the same fact is
triple penalisation without coordination. Any sanctionary
proposal submitted to the supervisor must carry this procyclicality
caveat attached, and must answer the test above line by line.
Informational consequences pass the test by construction: they
publish a fact; they do not take capital from a weak bank.

## 16.3 Table (i) — Informational consequences (decidable by the council, applicable now)

| State / event | Consequence |
|---|---|
| FAILED (any invariant) | Snapshot published as FAILED with the invariant named; mandatory explanation by the bank on the same day |
| BUFFER_BREACH | Restriction on distributions (*Maximum Distributable Amount*); no PASS seal until back to the combined requirement |
| STALE / MISSING | Public list of non-publishers after 2 missed snapshots; supervisory inquiry |
| Confirmed omission | FAILED — Inv. 8 + referral to the supervisor + whistleblower bonus (deferred, see `docs/07` §07.2.3) + chained public record |
| False attestation | Signatory liability + rotation of the attestor + removal from the attestation history |
| DISPUTED | Snapshot labelled DISPUTED with the dispute attached; the label is absence of verdict, not a verdict |

Each row is labelled: **informational consequence, decidable by
the council**. Publication as FAILED with the invariant named,
the mandatory same-day explanation, the public list after 2
missed snapshots, the referral, and the chained public record are
applicable already — they require no new legal norm, only the
log, the archiver and the dashboard (`docs/06`).

## 16.4 Table (ii) — Sanctionary consequences (proposal to submit to the supervisor, no calibrated numbers)

| State / event | Consequence |
|---|---|
| FAILED (general, no omission) | *Proposta, sem base legal vigente; exige norma própria* — capital add-on analogous to a Pillar 2 add-on, for a fixed period (number and period to be calibrated by the supervisor, not by this council) |
| Confirmed omission | *Proposta, sem base legal vigente; exige norma própria* — capital add-on analogous to a Pillar 2 add-on, for a fixed period, plus referral to the supervisor and the whistleblower bonus (deferred, see `docs/07` §07.2.3) |
| STALE / MISSING (persistent) | *Proposta, sem base legal vigente; exige norma própria* — additional contribution to the FGC (existing risk-pricing mechanism, Res. CMN 4.222/2013 and 5.295/2026; coordination with any capital add-on required to avoid double penalisation for the same fact) |

Every line in this table carries the label *"proposta, sem base
legal vigente; exige norma própria"*. The procyclicality caveat
(§16.2) is attached to the table as a whole, and the
"punish the lie or punish the weakness?" test must be answered
for each line before the proposal is submitted. The strict
reading — withdraw the table until a supervisor asks for it —
was considered and not adopted: withdrawing the table would hide
the price of lying, which is exactly what §2.8 of the economics
foundations was written to publish. The error would be to trade a
table with numbers to calibrate for no table at all.

## 16.5 Expressly rejected: withdrawal of FGC coverage as a sanction

**The withdrawal of FGC coverage as a sanction is EXPRESSLY
REJECTED.** Coverage of guaranteed deposits (up to R$ 250,000 per
CPF/CNPJ per conglomerate, ceiling of R$ 1 million in 4 years) is
the protection of the depositor, not a lever against the bank:
withdrawing it punishes the depositor for the bank's lie, inverts
the purpose of the guarantee, and would itself trigger the run
the system exists to prevent. No version of this table, present
or future, may propose it. (C3, adopted by C6 and C5.)

## 16.6 Supervision precedence (D12/D13) — decided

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

Decidido por desempate do Conselheiro 3 (regulação) em 2026-12-09; ver tiebreak-D12-D13-decision.md. No deployment publishes a real FAIL before the rule is agreed with the supervisor, and the informational consequences of §16.3 apply to snapshots published under the rule above.

## 16.7 What this document is not

- Not a norm: no line here creates a sanction, a contribution or
  a payment. Legal validation (Pillar 2, Res. CMN 4.222/2013 and
  5.295/2026, Lei 6.024/1974) is external to the project.
- Not a price list: the withdrawn numbers (+50 bp / +100 bp for
  90 days) are history, not calibration.
- Not a substitute for adoption: who mandates, who pays and what
  refusal costs are in `docs/15-adoption-path.md`; refusal is a
  priced signal, not an automatic capital sanction.
