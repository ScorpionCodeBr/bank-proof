# 15 — Adoption path: who mandates, who pays, what happens on refusal

**Status.** Proposal to the supervisor and to the market, not a decision
of this project. Nothing here obliges any bank to publish anything. The
paper carries the short version (`paper/paper.md` §8); this document is
the full path. Version: 9 December 2026.

**Principle.** One artefact, four readers. The proof object is the same
for all audiences — signed snapshot, balance-sheet totals, Basel ratios,
Merkle-sum commitment to liabilities, hash chain, observation receipt and
anchor. What differs is what each reader extracts, how often it consumes
the object, and what decision it takes with it. No audience receives a
second artefact, a privileged channel, or data the others do not see —
in v0.1. Cadence is daily for all four audiences, never real time. The
fund's alert is immediate only because it is the *absence* of an
expected proof, not a real-time proof.

## 15.1 Per audience: mandator, payer, consequence of refusal

### Market (depositors, shareholders, journalists, public)

- **Mandator:** none in v0.1. Voluntary publication; market discipline
  (depositors, shareholders, journalists) prices the absence.
- **Payer:** the bank (cost of disclosure).
- **On refusal:** a public signal with a price. MISSING after 2 missing
  snapshots goes on a public list of non-publishers; the market and
  underwriters price it. PASS does not mean "the bank will not fail" —
  the honest limit (§15.5) is part of the signal, not an afterthought.

### Central bank — supervisor and monetary authority

- **Mandator:** the BCB, by amending Res. BCB 54/2020 and the DASFN
  instruction, extending the open-data duty to the daily feed.
- **Payer:** the bank (cost of disclosure).
- **On refusal:** disclosure deficiency (art. 56, Res. CMN 4.557/2017):
  supervisor inquiry, action plan, consideration in Pillar 2 / SREP,
  public signal on the dashboard. No automatic capital sanction for mere
  absence — that would require its own rule.
- **Boundary:** BankProof verifies the *base* on which reserve
  requirements are levied — the stock of deposits — not the *rate* at
  which they are levied. Setting the rate remains a monetary-policy
  decision, outside this design. No reserve-requirement rate appears in
  the paper: a dated rate in arXiv ages into a permanent factual error.
  The rates verified against the primary source live in `docs/10`
  (verified 24.11.2026), not in the paper.
- **What the central bank does not get:** confidential supervisory data
  (those continue on existing channels — BankProof neither replaces nor
  duplicates them), individual account data, or a real-time position.

### Deposit guarantee fund (FGC)

- **Mandator:** the FGC as contractual mandator (Res. CMN 5.279/2026):
  membership terms require the daily feed.
- **Payer:** the bank (cost of disclosure); independent sampling paid by
  the FGC from existing contributions.
- **On refusal:** MISSING/FAIL is an early-warning tripwire. The fund
  reinforces liquidity, reviews contributions and prepares before
  liquidation, instead of being surprised by it. In resolution, each
  creditor proves inclusion in the published total (Merkle-sum inclusion
  proof) without revealing the others.
- **Expressly rejected:** withdrawal of FGC coverage as a sanction. The
  consequence of refusal is a signal with a price, not the withdrawal of
  the depositors' guarantee — which would punish depositors for the
  bank's non-compliance (`docs/12` §12.10.9).
- **What the fund does not get:** identities and balances of depositors
  in bulk; proof of the fund's own solvency; a ready creditor list (that
  is the liquidator's). The creditor list travels only through a
  confidential channel linked to the public root, never published (not
  even encrypted) in the log — a named exception to the privacy floor
  (paper §10).
- **Governance note:** the FGC governance question is recorded as the
  proposer's position, outside the technical core (`docs/12` §12.10;
  paper §8.3). BankProof is not conditional on governance reform: the
  same artefact feeds the current FGC and would feed a BCB-governed one.

### Insurers and reinsurers of banks

- **Mandator:** none. Underwriting demand — a verifiable history becomes
  a condition of cover, priced in.
- **Payer:** the bank (cost of disclosure), via the premium for the risk
  the proof reduces.
- **On refusal:** a bank without a verifiable history pays more, or is
  not covered, on the same terms as any unproven risk.
- **Evidence status:** prospective adopters, not validated requirements.
  No insurer was consulted in the preparation of this design, and no
  insurer requirement was collected. The formulation in the paper is
  conditional ("an insurer *could* use the series for…"), never
  assertive. No insurer name, premium or market number is cited anywhere
  in this project — none was verified.
- **What insurers do not get:** credit-book detail; a failure forecast;
  individual data; a rating. BankProof is an underwriting input, not a
  substitute for underwriting.

## 15.2 Sequencing

1. **Market + FGC first.** Voluntary publication by cooperative banks
   (step 0 below) creates the public artefact; the FGC adopts it as a
   contractual membership term, because the fund is the audience with
   the most to gain from the tripwire and the least to lose from the
   proof being public.
2. **BCB second.** Once the feed exists and the FGC uses it, the BCB
   extends the mandate nationally (step 1), and the machine-readable
   Pillar 3 standard becomes the target format (step 2).
3. **Insurers last.** Underwriting demand follows the history: a series
   becomes an underwriting input only once it exists for long enough to
   price against. No insurer adoption is assumed before the series
   exists.

## 15.3 The three steps (Brazilian route)

- **Step 0 — voluntary (2027).** A bank publishes the daily feed in
  parallel with quarterly Pillar 3, on the extensive reading of art. 56,
  Res. CMN 4.557/2017 — labelled as an extensive reading, not as settled
  law.
- **Step 1 — national mandate.** The BCB amends Res. BCB 54/2020 and the
  DASFN instruction, extending the open-data duty (art. 23, §3º) to the
  daily feed via DASFN/Olinda. Phased scope: S1–S2 first, then S3–S4.
- **Step 2 — international format.** The machine-readable Pillar 3
  standard of the Basel Committee (consultation d604; standard approved
  1 October 2026, not yet published on 9 December 2026) is the target
  format. Until the final text exists, the design claims compatibility
  of design, not conformity: the BankProof feed is a profile of that
  standard, not a competing format.

## 15.4 The consequence of refusal is a signal with a price

No automatic capital sanction follows from a verdict of this software:
a Pillar 2 add-on is a supervisor's decision (SREP), not an automatic
effect of a dashboard verdict, and the 50/100 bp figures sometimes
quoted for it are uncalibrated design parameters, not law. What the
project can decide on its own is the informational consequence: a
public list of non-publishers, a public FAIL with its context, and
pricing by the market and by underwriters. The enforcement consequences
that would need their own rule — buffer add-ons, additional FGC
contributions, whistleblower rewards (`max(R$ 500, 0.5% of the omitted
balance)`, cap R$ 50,000, paid by the bank) — are design proposals, not
current rules, and are specified in `docs/16-enforcement-proposal.md`.
They are labelled as such wherever they appear, with the procyclicality
caveat attached: an add-on tightens exactly the bank that needs room.

## 15.5 The honest limit, instantiated four times

- **Market:** PASS does not mean "the bank will not fail".
- **Central bank:** a verifiable base does not mean the policy (the
  rate) is right.
- **Fund:** a verified total does not mean the fund is capitalised to
  pay it.
- **Insurers:** a verifiable series does not mean the risk is priced.

## 15.6 Supervision precedence (D12/D13, decided)

Decided by tie-break of the regulation counsellor (C3) on 2026-12-09.
The rule below is the exact text of
`docs/research/council-phase2/tiebreak-D12-D13-decision.md` §5. It is
sought with the BCB before the first real FAIL. The exact duration of W
within the cap, the leak-detection mechanism, the standing response
protocol, the FGC's operational readiness and the confidential channel
are deployment parameters to be fixed with the BCB — none of them blocks
the rule, and none blocks publication: without agreement, simultaneity
applies (para. 4).

> **Supervision precedence (D12/D13, decided).**
> 1. **Default rule: simultaneous publication.** The transparency log is
> the single publication event. The supervisor (BCB) and the market see
> each verdict at the same time, through the same log — except the FAIL
> verdict, under para. 2.
> 2. **Exception: advance notice for a confirmed FAIL only.** A
> confirmed FAIL (a final verdict with no pending dispute, including
> FAILED–Inv. 8 and FAIL following an upheld dispute) is delivered first
> to the BCB and to the FGC, through a confidential channel, with an
> advance W — a fixed interval, published per deployment before the first
> real snapshot, equal for all banks, with no per-bank and no
> per-snapshot discretion, agreed with the BCB, and subject to: (i) W of
> at most 12 hours; (ii) W short enough that the snapshot is not STALE
> when published (36h freshness limit); (iii) W long enough for the
> supervisory response to exist. PASS, BUFFER_BREACH, INCOMPLETE, STALE,
> DISPUTED and SUPERSEDED have no advance notice.
> 3. **Purpose of W.** W is time for the supervisor to execute a
> pre-agreed standing response protocol (communication, liquidity, FGC
> readiness) — not time to negotiate the verdict. Any attempt to
> negotiate or delay the verdict during W is recorded in the log as an
> event.
> 4. **Fallback: simultaneity, never blocking.** Agreement on W is sought
> with the BCB before the first real FAIL. If there is no agreement
> before the first real FAIL, the FAIL is published simultaneously, under
> para. 1. In no case does lack of agreement block publication of a
> FAIL.
> 5. **Publication at the end of the window.** At the end of W, the FAIL
> is published immediately, with the dispute context attached — no
> discretionary delay, no suppression by bank, no negotiated "delayed
> FAIL". Publication at expiry is automatic, regardless of any
> supervisor action.
> 6. **A leak cancels the window.** If the FAIL verdict leaks during W,
> through any channel — including an observable anticipation of FGC
> contributions — the public publication is immediate, with the full
> verdict and the attached context. The window ends at the instant of the
> leak.
> 7. **Confidentiality during W.** The verdict in the window is
> confidential supervisory information: the BCB and the FGC may not trade
> on it nor disclose it before the public time; a breach is recorded in
> the log. The FGC receives the verdict as deposit insurer, for
> operational readiness (creditor-list verification), not as supervisor.
> 8. **Two times in the log.** The log records the supervisor time and
> the public time; the 24h observation rule and freshness count from the
> public time. `bankproof lint` counts as "published" at the public
> time.
> 9. **Decided before the first real FAIL.** W and the agreement with the
> BCB are decided before the first real FAIL, never after. No real FAIL
> is published before this rule is agreed with the supervisor; if the
> embargo duration is not agreed before the first real FAIL, the rule
> falls back to pure simultaneity (para. 4).
> 10. **Notification.** The BCB and the FGC receive an automatic
> notification at the instant of publication.

**Pending deployment parameters (do not block the rule):** the exact
duration of W within the 12h cap; the leak-detection mechanism (what
counts as a leak, who declares it, how immediate publication is
triggered); the content of the standing response protocol; the FGC's
operational readiness within W (unverified — until demonstrated, W is
calibrated by what the BCB can do, and advance notice to the FGC is
subject to review); the concrete confidential channel.

## 15.7 What adoption does not change

Adoption changes who reads the proof, not what the proof is. No new
theorem, no new invariant, no new mechanism and no new format in v0.1.
The four audiences read the same artefact; the technical body of the
paper (§§3–6) does not change per audience. While adoption is zero,
this project is a specification, a demo, and an open formalisation
challenge — not a proof service.
