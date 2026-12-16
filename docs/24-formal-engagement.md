# 24 — Formal engagement package: continuous Pillar 3 disclosure

Round 283 (2026-12-15). This document is the submission-ready
engagement package for the ROADMAP v1.0 item "Formal engagement
with the Basel Committee / national supervisors (including the
BCB) on continuous Pillar 3 disclosure". It complements, and does
not duplicate, `docs/15-adoption-path.md`: docs/15 sets out who
would mandate, who would pay, and what happens on refusal, per
audience. This document is the material that would actually be
put in front of a supervisor or a public consultation — the
proposal in one place, the mapping to the existing disclosure
elements named in this repository, a draft comment letter,
the questions in both directions, and an evidence index a
reviewer can re-run.

## Status: prepared material, not sent

- **This package has not been sent to anyone.** It is prepared
  material, held in this repository. No channel has been used,
  no submission has been made, and no reply is awaited.
- Sending this package, and any reply, acceptance, rejection or
  silence from the Basel Committee, the BCB, or any other
  national supervisor, is a **post-v1.0 honest limit** —
  not a gate. Under the project's "só nós e código" rule
  (2026-12-15), an external actor's response cannot be a
  milestone this project controls; what code and documentation
  can finish is the package itself, mechanically checked. That
  is what this round finishes. Whether any supervisor ever
  reads, answers or adopts it is recorded here as a limit,
  never as a blocker and never as a claim.
- **Authorship is anonymous / pseudonymous.** The public author
  is the pseudonym ScorpionCodeBr / "The BankProof
  Contributors". No real name, affiliation, or personal
  identifier is asserted in this package, and none should be
  added to it.
- **No endorser or signatory is invented.** Where a channel
  would require an identifiable endorser, signatory or
  affiliation, that requirement is a limit of the anonymous
  channel, recorded as such. This package invents no person,
  no affiliation and no signature to satisfy such a
  requirement; the draft letter below is signed pseudonymously
  and says so.
- **Synthetic data only.** Every artefact referenced here runs
  on synthetic data. Nothing in this package asserts that any
  real bank is solvent or insolvent, and no real bank, customer
  or supervisory data appears in it.

## What is being proposed

A **continuous (daily) Pillar 3-style disclosure**, in the frozen
proof-object format v1 (`spec/FORMAT-V1.md`), rendered for a
supervisor in the form already implemented and emulated in
`docs/20-supervisor-report.md`:

1. A participating institution publishes, daily, one signed
   proof object in format v1: balance-sheet totals, Basel
   ratios, a Merkle-sum commitment to its liability list, a
   hash chain to the previous publication, and the
   reconciliation block described in `docs/19-emulated-pilot.md`.
2. The supervisor-facing rendering is the KM1-style table of
   docs/20: columns T-4..T are the five latest **publications**
   (labelled as publications, never as quarter-ends), rows
   KM1-1..7, KM1-14 and KM1-15..20 as named there, plus the
   BP-1..6 rows (balance-sheet totals, proven demand deposits,
   emulated M1 share, suspense balance). Ratios are integer
   basis points recomputed from the published fields, so a
   stranger — supervisor, auditor, journalist, depositor —
   recomputes the same numbers from the same object.
3. **Exceptions are explicit, never silent.** Publication gaps,
   reconciliation breaks, open suspense, linkage failures,
   ratio-vs-minimum flags and auditor disputes are listed in
   the form itself (docs/20). Silence is never the report: a
   clean exceptions list is stated as clean, and a missing
   publication stays visibly missing (see also the aligned-date
   rules in `docs/21-cross-bank-comparison.md` and the coverage
   honesty rules in `docs/22-m1-proxy.md`).
4. **NOT PUBLISHED rows are never invented.** Where the proof
   object does not carry the inputs for a disclosure element,
   the form says NOT PUBLISHED instead of fabricating rows.
   In the current form that applies to CC1/CC2, OV1, LIQ
   detail (LIQ1/LIQ2 in docs/20) and any Pillar 2 add-on.
5. The same object serves every reader. As docs/15 puts it, one
   artefact, four readers: no audience receives a second
   artefact, a privileged channel, or data the others do not
   see. Cadence is daily for all audiences, never real time.

The adoption sequencing, mandators, payers and consequences of
refusal are the subject of docs/15 and are not restated here;
this package is written so it can be submitted alongside that
path, or on its own as a consultation comment.

## What is NOT proposed

- **No change to capital minima.** The minima the ratios are
  checked against are the ones already encoded in the
  repository (`src/bankproof/ratios.py`, as referenced by
  docs/20). This proposal changes the frequency and
  verifiability of disclosure, not the level of any
  requirement, buffer or add-on.
- **No replacement of supervisory confidential reporting.**
  Confidential supervisory data continue on existing channels;
  BankProof neither replaces nor duplicates them (docs/15,
  central-bank audience). The public object carries aggregates,
  not individual account data and not a real-time position.
- **No guarantee.** BankProof is not a guarantee that any bank
  is solvent, and a PASS verdict is not a judgement that a bank
  will not fail. See the honest limit below, which is part of
  the proposal, not an afterthought to it.
- **Not a bank.** BankProof is not a bank, not a regulator,
  not a currency and not a deposit guarantee fund. It holds no
  customer funds and issues nothing.
- **No claim of template compliance.** As docs/20 already
  records, the emulated form makes no claim of Basel DIS or
  template compliance. Where this package mentions Res. BCB
  54/2020, it does so only as already stated in
  `docs/15-adoption-path.md` (which describes a possible
  national route of amending that resolution and the DASFN
  instruction, attributed there); this round has not
  independently verified that route and asserts nothing new
  about it.

## The honest limit, in full

This paragraph is part of the submission. A version of this
package without it would misrepresent the project, and the
mechanical tests for this document fail if its markers are
removed.

> BankProof proves only that the numbers a bank chose to report
> satisfy the rules it chose to state, as of one stated
> instant: of the ten invariants, only Invariant 8 — the
> Merkle-sum commitment — binds an adversarial reporter, and
> only over the liability list it supplied; Invariants 1–7
> recheck the reporter's own arithmetic; the asset side is
> attestation by named signatories, not proof; and a bank that
> lies at input, omits accounts nobody checks, or rewrites a
> history nobody archived can still publish a PASS.

In the terms of the four audiences (docs/15 §15.5): for the
market, PASS does not mean "the bank will not fail"; for the
central bank, a verifiable base does not mean the policy (the
rate) is right; for a deposit guarantee fund, a verified total
does not mean the fund is capitalised to pay it; for insurers,
a verifiable series does not mean the risk is priced. The
design pairs the proof with independent attestation, sampling,
reconciliation and legal liability for false attestation
precisely because the proof alone does not reach the honesty
of the inputs.

## Mapping: continuous disclosure vs the existing elements

Only disclosure elements already named in this repository's
documents appear in this table. "What changes" is limited to
frequency and verification; nothing in the right-hand column
is proposed to change.

| Continuous-disclosure element (this proposal) | Existing Pillar 3 / KM1 element (as named in this repo) | What changes (frequency / verification) | What does not change |
|---|---|---|---|
| Daily KM1-style key-metrics table, columns T-4..T = five latest publications (docs/20) | KM1 key metrics, columns T..T-4 quarter-ends (as described in docs/20) | Frequency: daily publications instead of quarter-ends, labelled as publications. Verification: every ratio recomputed by any reader from the published fields, in integer basis points | The rows' definitions (KM1-1..7 capital/RWA/ratios, KM1-14 leverage, KM1-15..20 HQLA/outflows/LCR/ASF/RSF/NSFR, as named in docs/20) and the minima they are flagged against |
| Balance-sheet totals, proven demand deposits, emulated M1 share, suspense balance (rows BP-1..6, docs/20) | No direct KM1 row named in this repo; these are the proof object's own published totals | Verification: committed in the canonical snapshot hash and, for liabilities, in the Merkle-sum tree; linkages (assets = liabilities + equity; committed total = reported total; demand deposits inside committed liabilities; CET1 ≤ Tier 1 ≤ total capital) recomputed by a stranger | The accounting identity and the totals' meaning; suspense and breaks are published, never absorbed (docs/19) |
| Exceptions list in the form itself: gaps, breaks, open suspense, linkage failures, ratio-vs-minimum flags, auditor disputes (docs/20) | No equivalent named in this repo; periodic disclosure states the position at a date | Frequency/verification: absence and failure become visible on the day they occur, in the same artefact, instead of at the next periodic report | A flag is information, not a sanction: any supervisory consequence remains a supervisor's decision (docs/15 §15.4), never an automatic effect of the form |
| CC1/CC2 rows | CC1/CC2 (named in docs/20) | Nothing yet: listed NOT PUBLISHED, never invented, until the proof object carries their inputs | Their definitions; this proposal does not redefine or approximate them |
| OV1 rows | OV1 (named in docs/20) | Nothing yet: listed NOT PUBLISHED, never invented, until the proof object carries their inputs | Its definition; not approximated from other rows |
| LIQ detail | LIQ1/LIQ2 detail (named in docs/20) | Nothing yet: listed NOT PUBLISHED beyond the KM1-15..20 liquidity rows already in the form | Its definition; the LCR/NSFR rows in the form are not presented as LIQ detail |
| Pillar 2 add-on | Pillar 2 (named in docs/15 and docs/20) | Nothing: listed NOT PUBLISHED; a Pillar 2 add-on is a supervisor's decision, not a published proof field | Supervisory discretion over add-ons, in full; no verdict of this software sets one |
| Cross-institution view on aligned publication dates, explicit missing cells, no ranking, no composite score (docs/21) | Institution-by-institution periodic disclosure, as named in this repo's docs | Frequency/verification: same rows, one definition, aligned by publication date; missing dates are explicit cells, never interpolated or carried forward | No composite judgement is introduced: ratios compare only against their stated minima (docs/21) |
| Daily participating-system M1 proxy: proven demand deposits summed per aligned date, coverage named, partial labelled PARTIAL (docs/22) | Monthly money aggregates M1–M4 as discussed in docs/10 and docs/22 | Frequency: a daily, re-verifiable proxy alongside the monthly aggregate. Verification: each contribution is the BP-4 row, recomputed from the bundles | It is a participating-system proxy, not the official M1: paper money and non-participants are outside it, and it is never presented as a system total when coverage is partial (docs/22) |

## Draft comment / submission letter (template)

The text below is a **template**, prepared for a public
consultation response or a formal submission if and when a
suitable channel is chosen. It has not been sent. Placeholders
in square brackets are filled at sending time, if ever; none
of them is filled in this repository, and the signature is
pseudonymous by design.

> [date]
>
> To: [channel — the public consultation or submission process
> to which this comment is addressed]
>
> Subject: Comment on continuous (daily) Pillar 3-style
> disclosure — a verifiable proof-object profile
>
> Dear [addressee as named by the consultation],
>
> We submit this comment as The BankProof Contributors, an
> anonymous / pseudonymous open-source project. We assert no
> institutional affiliation, and we ask that the comment be
> assessed on its technical content and on the artefacts
> referenced below, all of which can be re-run by any
> reviewer.
>
> We propose that continuous Pillar 3-style disclosure be
> recognised as a profile of the existing disclosure
> framework, not a competing format: a participating
> institution publishes daily, in a frozen and versioned
> format, the same key metrics the KM1-style table already
> names, with ratios recomputed from published fields,
> exceptions stated explicitly in the form, and elements the
> publication does not carry (in our current form, CC1/CC2,
> OV1, LIQ detail and any Pillar 2 add-on) marked NOT
> PUBLISHED rather than approximated. What changes is
> frequency and verifiability; capital minima, template
> definitions and supervisory discretion do not change, and
> confidential supervisory reporting is neither replaced nor
> duplicated.
>
> We state the limit of the proposal in the submission itself:
> only Invariant 8, the Merkle-sum commitment, binds an
> adversarial reporter, and only over the liability list it
> supplied; Invariants 1–7 recheck the reporter's own
> arithmetic; the asset side is attestation by named
> signatories, not proof; and a bank that lies at input, omits
> accounts nobody checks, or rewrites a history nobody
> archived can still publish a PASS. BankProof is not a bank
> and not a guarantee that any bank is solvent.
>
> The supporting material is public and re-runnable: the
> frozen format registry, the emulated pilot, the supervisor
> form, the cross-bank comparison form and the daily M1-proxy
> form, each with its honest limits recorded, and a test
> suite that mechanically enforces, among other things, that
> the honest-limit paragraph cannot be silently dropped.
> [repository reference, as the channel permits]
>
> We would welcome the supervisor's view on the questions
> listed in the accompanying package, in particular which
> elements, if any, should remain periodic, and what
> attestation standard would make the asset side acceptable
> as a disclosure input.
>
> Respectfully submitted,
>
> The BankProof Contributors
> (pseudonymous; no affiliation asserted)

## Questions the project would put to a supervisor

1. Which disclosure elements, if any, should remain periodic
   even if the KM1-style key metrics become daily — and is the
   NOT PUBLISHED treatment (explicit absence, never
   approximation) acceptable for CC1/CC2, OV1 and LIQ detail
   in a continuous profile?
2. What attestation standard for the asset side would a
   supervisor require before a daily proof object could be
   treated as a disclosure input, given that the asset side
   is attestation, not proof?
3. Is daily frequency the right cadence, or would a different
   cadence (with the same verifiability) better balance
   market discipline against procyclicality and operational
   burden?
4. How should a confirmed FAIL be sequenced between supervisor
   and market? This project has recorded a supervision-
   precedence rule in docs/15 §15.6 (simultaneous publication
   by default, a bounded advance window for a confirmed FAIL
   only, simultaneity as the fallback) and would seek the
   supervisor's view before any real FAIL exists.
5. What consequence, if any, should attach to a missing
   publication or a public FAIL beyond the informational
   signal — recognising that any capital consequence is a
   supervisory decision, not an automatic effect of the form
   (docs/15 §15.4)?
6. Would a machine-readable continuous profile be assessed as
   a profile of the existing Pillar 3 framework, and what
   conformance evidence would that assessment require beyond
   a frozen format registry and re-runnable verifiers?
7. For a national implementation, which existing open-data
   duty would a daily feed attach to? (docs/15 records one
   possible Brazilian route, attributed there; this package
   asserts nothing new about it and asks rather than assumes.)
8. What sampling or reconciliation evidence — for example
   against payment-system settlement, as emulated in docs/19
   — would a supervisor want published alongside the proof
   object, and at what coverage?

## Questions a supervisor would likely put to the project

With the project's honest answers, including limits.

1. **Who are you, and who stands behind this?**
   An anonymous / pseudonymous open-source project
   (ScorpionCodeBr / The BankProof Contributors). No
   institution, endorser or signatory stands behind it, and
   none is invented. The submission asks to be assessed on
   re-runnable artefacts; if a channel requires an identifiable
   submitter, that is a limit of this channel for this project,
   recorded rather than disguised.
2. **Does a PASS mean the bank is solvent?**
   No. Only Invariant 8 binds an adversarial reporter, and
   only over the liability list supplied; Invariants 1–7
   recheck the reporter's arithmetic; the asset side is
   attestation, not proof; a lying, omitting or rewriting bank
   can still publish a PASS. PASS means the reported numbers
   satisfy the stated rules as of a stated instant — nothing
   more.
3. **What stops a bank from omitting accounts?**
   Nothing in the proof object alone. Omission is countered,
   partially, by depositor inclusion proofs (a depositor who
   cannot find their account has evidence), by reconciliation
   against settlement flows, by auditor sampling, and by legal
   liability for false attestation. An account nobody checks
   can still be omitted; that limit is stated, not solved.
4. **Is this a replacement for supervisory reporting or for
   audit?**
   No. Confidential supervisory reporting continues on
   existing channels; auditors and supervisors are readers of
   the same public object, not replaced by it. The project is
   not a bank, not a regulator and not a guarantee.
5. **Has any real institution published in this format?**
   No. The pilot, supervisor form, cross-bank comparison and
   M1 proxy are emulated forms on synthetic data, labelled
   emulated in every document (docs/19–docs/22). A real
   institution publishing, and a real supervisor accepting
   the form, are deployment limits, not accomplished facts.
6. **What happens when a bank stops publishing, or publishes
   a FAIL?**
   The absence or the FAIL is visible in the form itself:
   missing dates are explicit cells, never interpolated
   (docs/21), and exceptions are listed, never silent
   (docs/20). What supervisory consequence follows is the
   supervisor's decision; the project proposes an
   informational signal with a price, not an automatic
   sanction (docs/15 §15.4).
7. **Why daily — does that not create run dynamics?**
   That risk is real and is why cadence is a question put to
   the supervisor above, why publication is daily and never
   real time, and why docs/15 §15.6 records a bounded advance
   window for a confirmed FAIL. The countervailing claim is
   that late, periodic disclosure has its own run dynamics
   when bad news arrives all at once; the project does not
   claim to have settled that trade-off empirically.
8. **What does adoption cost, and who pays?**
   docs/15 records the project's proposal: the publishing
   bank bears the cost of disclosure, as with existing
   disclosure duties. No cost figure is asserted in this
   package, because none has been measured with a real
   institution; any figure would be invented, and invented
   figures are exactly what this project refuses to publish.
9. **What if the format needs to change?**
   Format v1 is frozen under explicit versioning rules
   (`spec/FORMAT-V1.md`): a committed-byte change is a new
   version, there is no silent extension, and an unknown
   version never passes. A supervisor is never asked to trust
   that the format stayed still; the freeze is mechanically
   tested.

## Channel notes (generic; no channel used)

- The natural channels for material of this kind are **public
  consultation and comment processes** run by the Basel
  Committee and by national supervisors (including the BCB),
  and formal submission processes where a supervisor invites
  proposals on disclosure. This package is written to fit
  such a process: a comment letter (above), a mapping to the
  existing elements, questions in both directions, and a
  re-runnable evidence index.
- **No specific channel is named here, deliberately.** This
  document records no email address, no URL, no deadline and
  no contact person, because none has been verified for this
  package and an invented or stale one would be worse than
  none. A channel is chosen, and its current terms verified
  from the channel's own publication, at sending time — if
  sending ever happens.
- **No channel has been used.** Nothing has been submitted to
  the Basel Committee, the BCB or any other supervisor; no
  reply is awaited, and no reply, acceptance or silence is a
  gate for this project's v1.0. Sending and any response are
  a post-v1.0 honest limit, as recorded in the status header.
- If a chosen channel requires an identifiable submitter,
  endorser or signatory, that requirement meets the anonymous
  authorship recorded above: it is a limit to be recorded or
  a real person to be found who willingly acts in their own
  name — never an identity to be invented.

## Evidence index (re-runnable by a reviewer)

- `spec/FORMAT-V1.md` — the frozen format v1 registry and
  versioning rules; enforced by `tests/test_format_freeze.py`.
- `docs/15-adoption-path.md` — adoption path per audience:
  mandator, payer, consequence of refusal, sequencing, and
  the supervision-precedence rule (§15.6). This package
  references it and does not restate it.
- `docs/19-emulated-pilot.md` — the emulated daily publication
  and reconciliation loop (`src/bankproof/pilot.py`,
  `tests/test_pilot.py`); breaks and gaps published, never
  absorbed.
- `docs/20-supervisor-report.md` — the continuous Pillar 3
  supervisor form (`src/bankproof/supervisor.py`,
  `tests/test_supervisor.py`): KM1-style rows, recomputed
  linkages, explicit exceptions, NOT PUBLISHED rows.
- `docs/21-cross-bank-comparison.md` — same rules, same format
  across institutions (`src/bankproof/crossbank.py`,
  `tests/test_crossbank.py`): aligned dates, explicit missing
  cells, no ranking, no composite score.
- `docs/22-m1-proxy.md` — the daily verifiable M1 proxy
  (`src/bankproof/m1proxy.py`, `tests/test_m1proxy.py`):
  coverage honesty, partial labelled partial, comparable flow
  only.
- `docs/23-multilingual-docs.md` — README parity in EN/PT-BR/
  ES/FR, including the honest-limit paragraph in every
  language (`tests/test_multilingual_docs.py`).
- `tests/test_formal_engagement.py` — mechanical checks on
  this package itself: it exists, carries the honest-limit
  markers, states that it is not sent and that sending is a
  post-v1.0 limit, records anonymous authorship, contains no
  personal-data pattern, and is referenced from the ROADMAP
  v1.0 bullet.
- The full test suite (`python -m pytest tests/ -q`, pinned
  pytest per `pyproject.toml`) and `scripts/ci_check.py` —
  secret scan, schema validation, Python tests, JS
  cross-check, dashboard test, reproducible double build.

## Honest limits of this package

- Prepared, not sent; no supervisor has seen, answered or
  accepted it. Any claim otherwise would be invented.
- The forms it proposes submitting are emulated forms on
  synthetic data. They prove the machinery, not a deployment.
- Regulatory references are limited to elements already named
  in this repository's documents, attributed as such; this
  round added no new citation, regulation number, date or
  contact, and verified none externally.
- Anonymous authorship may close some channels. That is a
  recorded limit of the project as constituted, not a defect
  this document can argue away.
