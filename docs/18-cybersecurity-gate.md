# 18 — Cybersecurity gate (v0.2): design, checklist, runbook

## 18.1 Purpose and scope

The roadmap's v0.2 milestone carries a gate: *no secrets in repo,
HSM-based signing design, multi-signature publication, key-rotation
schedule, revocation list, third-party register (DORA-style),
incident-response runbook — no pilot without this.* This document
closes the design and repository-side parts of that gate and states
plainly which parts can only exist in a deployment. It implements
the requirements already stated in `docs/11-cybersecurity.md`
§11.3 (items 1, 5, 6, 7) and `docs/06-architecture.md` §5; where
this document and §11.3 could be read differently, §11.3 wins and
this document is the bug.

Scope is the proof system itself: the keys that sign snapshots,
the log that publishes them, the code that verifies them, and the
people and third parties around all three. It is not a bank's
general information-security policy, and it makes no claim about
any real institution. Everything in this repository runs on
synthetic data only.

Three status labels are used throughout, and the distinction is
the point of the gate:

- **Implemented in this repo** — code or checks that exist here and
  can be re-run by a stranger.
- **Designed here, deployment-side** — the design is fixed here;
  carrying it out requires a pilot operator's infrastructure,
  staff, or contracts.
- **Honest limit** — something this project cannot do or prove
  from code and documents alone (external actors, physical
  hardware). A limit is recorded, never treated as a blocker for
  the repository work, and never silently dropped.

## 18.2 Gate checklist

| Gate item | Status | Where |
|---|---|---|
| No secrets in repo | Implemented in this repo (scanner + tests); CI wiring pending as a separate milestone | `scripts/secret_scan.py`, `tests/test_secret_scan.py`; §18.3 |
| HSM-based signing design | Designed here, deployment-side (hardware and ceremony are the operator's) | §18.4 |
| Multi-signature publication | Designed here (§11.3 item 5: 2-of-2 bank + auditor); key-status verification implemented in both implementations | `src/bankproof/transparency.py`, `impl-js/transparency.mjs`; §18.5 |
| Key-rotation schedule | Designed here (90 days, calendar in the key transparency log); enforcement is deployment-side | §18.6 |
| Revocation list | Implemented in this repo as key-transparency-log entries with fail-closed verification; mirror registry likewise | `KeyTransparencyLog`, `MirrorKeyRegistry`; §18.7 |
| Third-party register (DORA-style) | Implemented in this repo for this repository's own dependencies; deployment template provided | §18.8 |
| Incident-response runbook | Designed here; staffing and notification duties are deployment-side | §18.9 |

## 18.3 No secrets in the repository

Requirement (§11.3 item 1): no API keys, no private keys, no
credentials in the repository, ever. Signing happens outside this
codebase (§18.4). The repository-side enforcement is a
dependency-free scanner, standard library only, like the rest of
the verifier toolchain:

```
python3 scripts/secret_scan.py [PATH ...]
```

With no path it scans the current directory tree. Exit code 0 is
clean, 1 is findings, 2 is a usage or I/O error. It skips `.git`,
`__pycache__` and `node_modules`, symbolic links, files over
2 MiB, and binary files. Rules: `pem-private-key`,
`github-token`, `aws-access-key`, `slack-token`,
`google-api-key`, `url-embedded-password`, and
`generic-secret-assignment` (a credential-named assignment of a
quoted literal). Obvious placeholders (values containing
*example*, *synthetic*, *dummy*, *fake*, *placeholder*,
*changeme*, *redacted*, *xxxx*, an angle-bracket placeholder, or
one repeated character) are not findings. A line carrying the
marker `secret-scan: allow` is skipped, and in review that marker
must be followed by a written reason on the same line; an
unexplained marker is treated as a finding. Findings print as
`path:line: rule-name` and never include the matched value, so a
CI log cannot become the leak. Tests:
`python3 tests/test_secret_scan.py` (15 tests, also runnable
under pytest).

Honest limits of the scanner, stated so a clean run is never
oversold: it is a tripwire for common credential shapes, not a
proof that no secret exists. The generic-assignment rule matches
standalone credential names only, so a prefixed variable name is a
known blind spot; the token-format rules and human review are the
cover for that shape. It does not scan history, binary files, or
anything outside the paths given. Wiring the scanner (with the
schema validation, the test suites, and the reproducibility
check) into CI is a separate v0.2 milestone; until then it is run
manually before publication, and that manual step is recorded in
the round log.

If a real secret is ever found in the tree, the response is not
"delete the line": the credential is treated as compromised from
the moment it was committed, revoked or rotated at its issuer
first, and only then removed. History rewriting, if any, is a
separate decision and never a substitute for revocation.

## 18.4 HSM-based signing design

Designed here, deployment-side. The design fixes the interface
and the invariants; the hardware, the ceremony, and the staff are
the pilot operator's.

- **Sign-only interface.** The proof engine never holds a private
  key. It sends the canonical signing payload (the exact bytes the
  verifier recomputes) to a signing service backed by a hardware
  security module (HSM) and receives a signature. There is no
  export operation in the interface, and the HSM is configured so
  the key is non-exportable: it is generated inside the device,
  used inside the device, and destroyed inside the device.
- **Algorithm.** Ed25519 (RFC 8032), matching the existing code:
  both implementations verify Ed25519 bank signatures against the
  key transparency log, and the signed tree heads use the same
  algorithm. A future migration (the roadmap's post-quantum item)
  is a key-rotation event under §18.6, not a flag day.
- **Quorum activation.** No single person can enable signing.
  Activation of the signing key (after generation, after a
  restart, after any tamper event) requires a quorum of named
  custodians — at minimum two of three — each authenticating
  independently to the device. Day-to-day snapshot signing runs
  under a standing policy (payload shape, rate, time window)
  approved by that quorum; anything outside the policy needs a
  fresh quorum approval. The auditor's key lives in the auditor's
  own HSM under the auditor's own quorum; neither party can sign
  for the other (§18.5).
- **Separation.** The signing service is reachable only from the
  publication pipeline, which is read-only against the ledger
  (§11.3 item 4). The public verification path has no route to
  the signer at all.
- **What the code in this repo is.** The pure-Python Ed25519 in
  `src/bankproof/transparency.py` and its JavaScript counterpart
  are reference implementations for test and synthetic keys only.
  They exist so a stranger can verify signatures and reproduce
  the test vectors byte for byte. They must never sign a real
  snapshot: a software key in a general-purpose process is
  exactly what this section designs away. Test keys are published
  test vectors or derived from public seeds, and are labelled as
  such wherever they appear.

Honest limit: this project cannot supply, certify, or test an HSM,
and no claim is made about any vendor's device. The design is
vendor-neutral on purpose; a pilot operator picks hardware that
meets the interface above and records the choice in the
third-party register (§18.8).

## 18.5 Multi-signature publication

Consistent with §11.3 item 5; this section adds no new numbers.

- **Publication is 2-of-2.** Every snapshot carries two
  signatures over the same canonical payload: the bank's and the
  independent auditor's. A snapshot with only one, or with a
  signature that does not verify against the key transparency
  log, is **INCOMPLETE** — never PASS, never silently accepted.
  This is implemented: both verifiers check the bank signature
  and key status against the log, and the archivist hands its key
  log to the verifier at acceptance time, recording INCOMPLETE
  when no verifier is injected rather than defaulting to PASS.
- **Revocation is 1-of-2.** Either party alone can revoke a
  compromised key in the key transparency log, within **≤ 4
  hours** of the decision that the key is compromised (§18.7,
  §18.9). Making revocation easier than publication is
  deliberate: stopping trust must never wait for the party that
  may be the problem.
- **Identity of keys.** The proof object carries `key_id`,
  `key_revocation_checked_at`, and `signatures[]` (§11.3 item 5).
  A snapshot without `key_id`, or signed with a revoked key, is
  INCOMPLETE. Keys are identified by their log entries, not by
  certificates fetched from the signer at verification time, so a
  verifier needs only the log and the proof object.
- **Mirrors.** Independent mirrors receipt what they saw; mirror
  keys are registered in `MirrorKeyRegistry`, which is the
  authority on mirror kind and independence, and mirror receipts
  are signature-checked against it in both implementations. A
  mirror is evidence about publication, never a substitute for
  the two publication signatures.

## 18.6 Key-rotation schedule

- **Period: 90 days** (§11.3 item 5), for bank and auditor
  publication keys alike, on a **calendar published in the key
  transparency log** in advance — the next rotation date is a log
  entry, not a private intention, so a missed rotation is
  publicly visible as a missed rotation. This is partly
  implemented already: `publish_key` stamps each key with
  `rotation_due_at` (publication + 90 days) and `check_key`
  returns `ROTATION_OVERDUE` past it, which the snapshot verdict
  treats as INCOMPLETE — an overdue key fails closed, it does not
  quietly keep signing.
- **Overlap / dual-sign window.** The successor key is published
  in the log before it signs anything. During a short overlap
  window (days, fixed in the published calendar), snapshots are
  signed by the outgoing and incoming bank keys as well as the
  auditor, so verifiers can chain trust from old to new without
  a gap. After the window, the outgoing key is retired in the
  log: it remains verifiable for the snapshots it legitimately
  signed, and any later use is a FAIL, not a curiosity.
- **Emergency rotation** is revocation plus accelerated
  succession (§18.9): revoke first (1-of-2, ≤ 4 hours), then
  publish the successor out of calendar, with the reason recorded
  in the log. The calendar is then re-published. An emergency
  rotation never reuses key material and never backdates.
- **What rotation does not fix.** Rotation bounds the useful life
  of a stolen key; it does not make snapshots signed during a
  compromise window trustworthy. Those are handled by
  supersession and attestation revocation (§18.9), in public.

## 18.7 Revocation list

The revocation list is not a separate file to fetch and trust; it
**is** the key transparency log. `KeyTransparencyLog` in
`src/bankproof/transparency.py` (mirrored in
`impl-js/transparency.mjs`) records each key's publication and,
when it happens, its revocation: `revoke_key` records who revoked
(bank or auditor), when, and the reason. Verification is
fail-closed and already implemented: `check_key` /
`snapshot_key_status` treat an unknown key, a not-yet-valid key,
and a revoked key as not trustworthy, and a snapshot signed with
a revoked key is INCOMPLETE. A revoked key cannot be resurrected
by re-registering it. `MirrorKeyRegistry` applies the same
fail-closed discipline to mirror keys.

Design consequences worth stating: revocation takes effect for
every verifier that has the log entry, with no separate
distribution channel to attack or delay; the ≤ 4-hour bound in
§18.5 is therefore about the decision and the log append, not
about propagation to a list. Verifiers that cannot obtain a
current log must say so (the freshness policy's STALE/MISSING
states) rather than verify against a silently old revocation
state.

## 18.8 Third-party register (DORA-style)

Requirement (§11.3 item 7): every vendor and library the proof
depends on is listed, with a fallback if it fails — the register
idea of Regulation (EU) 2022/2554 (DORA), already cited in
§11.1. The register below is the real one for **this
repository**; it is short because the dependency surface was kept
near zero on purpose (see `docs/17-reproducible-builds.md`).

| Third party | Purpose here | Criticality | Fallback if it fails or turns hostile |
|---|---|---|---|
| Python 3 standard library (runtime, ≥ 3.10) | Reference implementation and verifier; zero runtime dependencies beyond it | High — the verifier is the product | The JavaScript second implementation cross-checks every verdict; a standard-library compromise would have to fool both to pass silently |
| Node.js 24.x (`impl-js/package.json` engines pin) | Second implementation and dashboard tests | Medium — cross-check and demo, not the reference | Python implementation stands alone; dashboard is a static page with no server side |
| setuptools 68.1.2 + wheel 0.42.0 (exact build pins) | Building the sdist/wheel | Low — build-time only, pinned exactly, reproducible-build check | Build from the source tree directly; nothing at verification time depends on the packaging toolchain |
| pytest 9.2.0 (exact test pin) | Test runner | Low — tests are plain functions, runnable standalone | Run the test files directly with Python; no test needs a pytest fixture |
| Repository hosting (the public git host) | Publication of code and docs | Medium — availability and integrity of the public copy | The transparency log, mirrors, and any clone carry the content; hashes, not the host, are the authority. Loss of the host is an availability incident, not a correctness one |

Deployment template: a pilot operator keeps the same register for
its deployment, one row per provider, with at least these fields
— provider; service; function it supports (signing, publication,
mirroring, ingestion, verification); criticality; data it can
see; substitutability and exit plan; fallback if it fails; last
review date. Rows a pilot must expect to add: the HSM provider
(§18.4), the auditor, mirror operators, the publication channel,
and any ingestion provider between the ledger and the proof
engine. An empty fallback column is a gate failure, not a
formatting issue: the July 2024 faulty-update outage in §11.1 is
the standing example of a single vendor becoming a sector-wide
event.

## 18.9 Incident-response runbook

Designed here; staffing, legal notification duties, and regulator
contact are the pilot operator's. Target times are ceilings, not
aspirations, and missing one is itself recorded in the log.

The three revocations of §11.3 item 6 stay distinct throughout:
**(a) key revocation** (the signing key is revoked in the key
transparency log), **(b) proof revocation** (a published proof is
withdrawn only by supersession — a new snapshot with `supersedes`
and a mandatory `correction_reason`, the old one preserved and
marked SUPERSEDED), **(c) attestation revocation** (an auditor or
valuer attestation is withdrawn; the snapshot becomes INCOMPLETE
until re-attested). Nothing is ever deleted from the append-only
log, and a silent replacement is a log FAIL, not a correction.

| Phase | Action | Who acts | Target |
|---|---|---|---|
| Detect | Monitoring and mirror disagreement raise the incident; freeze new publication if integrity is in doubt (a gap is honest, a false PASS is not) | Bank operations; auditor and mirrors can raise it too | Immediately on detection |
| Contain | Isolate the signing service and ingestion path; preserve logs and device audit trails untouched for forensics | Bank; auditor isolates its own signer if its key is in scope | ≤ 1 hour from detection |
| Revoke | Key revocation in the key transparency log, 1-of-2, with reason; emergency successor prepared (§18.6) | Bank **or** auditor, whoever is able first | ≤ 4 hours from the compromise decision (§18.5) |
| Supersede | Every snapshot that cannot be trusted is superseded with `correction_reason`, or its attestation is revoked; the correction names the error | Bank publishes, auditor co-signs (2-of-2 still applies to the correction) | First corrected snapshot ≤ 24 hours; full affected range enumerated in the log |
| Notify | Public notice pointing at the log entries; depositors, mirrors, and the supervisor informed through the operator's own channels and duties | Bank, with auditor's independent notice if the bank is silent | With the revocation entry, not after it |
| Postmortem | Public postmortem: timeline, blast radius, which snapshots were affected, what changed so it cannot recur the same way | Bank and auditor, separately if they disagree | ≤ 14 days, appended to the log |

What verifiers see while this runs, by design: snapshots signed
with a revoked key or missing a required signature show
**INCOMPLETE**; a withdrawn proof shows **SUPERSEDED** and is
never displayed as PASS; if publication stops, freshness decays
to **STALE** and then **MISSING** — the absence is visible
instead of papered over. The dashboard and both verifiers
already implement these states; an incident must not require
verifiers to learn a new vocabulary mid-crisis.

Two rules override convenience in every phase: revocation never
waits for a complete investigation (revoke on credible suspicion,
explain in the postmortem), and no step is taken off-log — if it
is not in the transparency log, it did not happen, and verifiers
are right to ignore claims that it did.

## 18.10 Gate verdict

"No pilot without this" now means, concretely:

- **Done in this repository:** the no-secrets scanner and its
  tests; fail-closed key-status and mirror-registry verification
  in both implementations; the three-revocation semantics in code
  and display states; this design for HSM signing, 2-of-2
  publication with 1-of-2 revocation, the 90-day rotation
  calendar, and the runbook; the third-party register for the
  repository itself.
- **The pilot operator's, before any real snapshot:** HSM
  procurement, key ceremony, and quorum staffing; the auditor's
  independent signing setup; publishing the rotation calendar in
  a real key transparency log; staffing the runbook, including
  the ≤ 4-hour revocation duty out of hours; completing the
  deployment third-party register with fallbacks; CI wiring for
  the scanner and the other checks (tracked as its own v0.2
  milestone, §18.3).
- **Not waivable by enthusiasm:** a pilot that cannot revoke
  within 4 hours, cannot keep private keys inside an HSM, or
  cannot publish corrections by supersession is not a pilot of
  this design, whatever it calls itself.

## 18.11 Honest limits

- No HSM, auditor, mirror operator, or pilot institution exists
  yet; §§18.4–18.6 and 18.9 are designs awaiting an operator, and
  their target times are untested against a real organisation.
- The scanner (§18.3) is a tripwire with a stated blind spot, not
  a proof of absence of secrets; history and binary content are
  out of its scope.
- 2-of-2 publication assumes bank and auditor do not collude; if
  they do, mirrors and the append-only log bound what can be
  rewritten silently, but no signature scheme in this document
  detects a jointly signed false snapshot. That is what
  reconciliation against independent sources (custodian,
  central-bank settlement) is for, elsewhere in the design.
- Independent security review of this code by a qualified third
  party has not happened and cannot be supplied from inside the
  project; until it does, "designed and self-tested" is the
  strongest honest claim.
