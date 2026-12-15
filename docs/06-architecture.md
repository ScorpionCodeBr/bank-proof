# 06 — Architecture

```
  bank core banking     ┌─────────────────────┐
  general ledger    ──▶ │  Ingestion &          │
  payment systems   ──▶ │  normalisation        │  (bank side, private)
  custodian feeds   ──▶ │  (mapping to schema)  │
                        └──────────┬────────────┘
                                   │ signed, timestamped
                                   ▼
                        ┌─────────────────────┐
                        │  Proof engine         │  (bank side, auditable)
                        │  - invariants 1–10    │
                        │  - Basel ratios       │
                        │  - Merkle sum tree    │
                        │  - proof object       │
                        └──────────┬────────────┘
                                   │ proof object (bank pushes, never serves)
                                   ▼
                        ┌─────────────────────┐
                        │  Archivist            │  (independent of the bank)
                        │  - bankproof lint     │
                        │  - inclusion endpoint │
                        │  - creditor channel   │
                        └──────────┬────────────┘
                                   │ append-only
                                   ▼
                        ┌─────────────────────┐
                        │  Transparency log     │  (CT model, RFC 6962/9162)
                        │  - STH per snapshot   │
                        │  - consistency proofs │
                        │  - inclusion proofs   │
                        └──────────┬────────────┘
                                   │
              ┌────────────────────┼────────────────────┐
              ▼                    ▼                    ▼
   Public dashboard     Independent monitors     Anchors
   + API + verifier     (>= 2, publish every     - supervisor mirror
   (read from the log,   comparison, including    (signed receipt)
    never from the       "no divergence")        - public ledger
    bank's server)                               (OpenTimestamps)
```

The bank pushes; it never serves. Every public reference — the
dashboard, the verifier, the inclusion endpoint, the monitors —
reads from the log or the archivist, never from the bank's server.
A proof that verifies against the bank's root but not against the
log's root is a proof against a different commitment, and is
worthless.

## Components

### 1. Ingestion (private)
Maps the bank's general ledger, loan book, securities inventory,
deposit system and treasury feeds onto the public schema in
`spec/balance-sheet.schema.json`. Nothing private leaves this layer
except aggregates and commitments. Mapping rules are versioned and
published, so a change in mapping is visible.

### 2. Proof engine (auditable)
Pure functions over a snapshot: compute ratios, build the Merkle
sum tree, check invariants, emit a signed proof object. Deterministic:
same input, same output, same hashes — anyone can re-run it.
Reference implementation: `src/bankproof/`.

### 3. Public proof object (the unit of publication)
A JSON object (see `spec/proof-object.example.json`) containing:
all ratio inputs, the Merkle root, attestation references, the
previous snapshot's hash, the bank's signature, and the verdict
per invariant. Published at least daily in v1.

Cadence is daily, and the honest claim is daily verified proof,
never real time (R4). There is no hourly goal: without a freshness
rule for hourly inputs, "hourly is the goal" would be "real-time"
under another name. The hourly cadence returns only with a design
of its own. (The publication calendar — calendar days vs. business
days — is a deployment decision; the technical recommendation is
calendar days: a log that stops at the weekend has a two-day
rewriting window every week.)

### 3.2 Freshness: the two-axis model (R4)

A snapshot is read on two axes at once — freshness and verdict —
with one display label and a fixed precedence. The paper (§3.2)
carries the label and the precedence; the full model lives here.

| Freshness | Meaning |
|---|---|
| FRESH | Snapshot (and every source it depends on) inside its window |
| STALE | Outside the PASS window, inside the outer window — absence of a verdict, not a verdict |
| MISSING | Outside the outer window, or a required source absent — absence of a verdict |

| Verdict | Meaning |
|---|---|
| PASS | Ratios meet the effective minima, fresh |
| BUFFER_BREACH | Inside the minimum, below the combined buffer requirement — distribution restriction, not failure |
| FAIL | Below a minimum |
| INCOMPLETE | A required field, check or observation is missing |
| DISPUTED | A formal dispute is open (or upheld — see docs/07) |
| SUPERSEDED | Replaced by a correction (the old snapshot is preserved, marked) |

**Display precedence (highest first): MISSING > SUPERSEDED > DISPUTED > FAIL >
INCOMPLETE > STALE > BUFFER_BREACH > PASS.** A STALE snapshot
never displays PASS; a MISSING snapshot never displays anything
but MISSING; a replaced snapshot displays SUPERSEDED, never PASS
(SUPERSEDED joined the precedence in round 266 — the council list
omitted it and the reference code fell through to PASS).

**Thresholds (proposed defaults, published per deployment as
`freshness_policy` — not Basel rules):**

| Input | FRESH | STALE | MISSING |
|---|---|---|---|
| Snapshot age | ≤ 36h | 36h–7d | > 7d |
| Attestation age | ≤ 7d | > 7d | absent |
| Valuation age | ≤ 90d | > 90d | absent |

Justification published with the policy: 36h = daily cadence +
12h of publication tolerance (one missed day).

**STALE inheritance.** Any snapshot that depends on a STALE
source inherits STALE, transitively, with
`freshness_inherited_from` recording the source. The registry of
Brazilian-source freshness (docs/10 §10.29) is the table that
feeds the inheritance; the policy/mechanism itself is generic
(`src/bankproof/freshness.py`: `FreshnessPolicy`,
`classify_snapshot`, `display_label`, `snapshot_label`).

**Flow vs. stock.** The Brazilian flow is real time (Pix/SPI
settles in real time, 24/7); the proven stock is daily. "Real
time" is retired for everything concerning the stock and the
proof, and kept only for the flow.

### 4. Dashboard and verifier (public)
- Today's verdict, per rule, with the numbers — read from the
  log/archivist, never from the bank's server.
- History chart; missing snapshots shown as gaps, not smoothed over.
- A depositor inclusion-proof checker (paste your proof, get yes/no)
  served by the archivist's inclusion endpoint (§5).
- One-click download of the raw proof object + verifier code.
- Correction is by supersession: a corrected snapshot carries
  `supersedes: <snapshot_hash>` and a mandatory
  `correction_reason`; the old snapshot is preserved and marked
  SUPERSEDED. In-place editing is a log FAIL.

### 5. Transparency log (R5)

The log is mandatory, not optional (R5 resolves the old
contradiction between this document and docs/11 §11.2 in favour
of docs/11). Reference implementation:
`src/bankproof/transparency.py` (`TransparencyLog`,
`SignedTreeHead`, `Archivist`, `KeyTransparencyLog`).

**Log.** Append-only, hash-chained, on the Certificate
Transparency model (RFC 6962/9162, Trillian): one signed tree
head (STH) per snapshot — `{tree_size, timestamp, root_hash,
signature}` — consistency proofs between STHs, inclusion proofs
for entries. A rewritten history cannot produce a consistency
proof that matches both roots; a fork is detectable by any
monitor holding an earlier STH.

**Monitors.** At least two independent monitors, run by parties
distinct from the bank and the log operator, compare STHs and
publish the result of every comparison — including "no
divergence". A monitor that only speaks when it finds a problem
is a monitor that can be silenced by not speaking.

**Archivist.** A role distinct from bank, auditor and log
operator. One institution holds at most two roles, with a public
declaration of the conflict; bank ≠ archivist, always. The
archivist accepts snapshots into the log, hosts the inclusion
endpoint (R9), serves the guarantee fund's creditor list over a
confidential channel (the list itself is never published,
encrypted or otherwise, in the log — only its commitment, the
root, and the fact of delivery), and keeps an append-only access
register of every restricted-view access.

**Lint before publication.** `bankproof lint` runs before a
snapshot enters the log: structure, references (attestation,
previous STH, `supersedes`), internal consistency (the root
matches the total; the inclusion verifies; the signature verifies
against the declared key; `sum(parts) <= total`; the `log_index`
is the next one; each derived view matches the public
commitment). A snapshot that fails lint does not enter the log —
it is returned to the bank with the findings named (each finding
cites the rule, the field and the value — never a bare "FAIL"),
and the refusal is a public event of the log.

Lint and publication-FAILED coexist, with different jobs. Lint
bars a snapshot that is inconsistent by error; publication-FAILED
exists for the snapshot that was published and later revealed
inconsistent, or that the bank insisted on publishing. A snapshot
that passes lint but fails on ratios **is published, with the
verdict FAIL and the ratio named** — lint never suppresses a FAIL
verdict. Hiding a bad snapshot would be worse than publishing it
as FAIL.

**Anchoring.** The head is anchored daily. Primary anchor of
application: the supervisor mirror (BCB/DASFN, with signed
receipt). Anchor of independence: the public ledger
(OpenTimestamps/Bitcoin) or an independent archivist. The
supervisor mirror counts as an *observer*, never as
*independent* — if the supervisor also governs the guarantee
fund, it is simultaneously the consumer of the proof, its
witness and its beneficiary. **Observation rule:** a snapshot is
valid only if its hash was observed by ≥ 1 mirror independent of
the supervisor AND of the fund governor within 24h; "observed"
means the mirror holds an identical-hash copy and issued a signed
receipt with a timestamp. A snapshot whose only witness is the
supervisor mirror has `history_status = UNVERIFIED` for history
independence. **Without a verified secondary anchor the snapshot
is INCOMPLETE, not PASS.** The deployment's `freshness_policy`
declares which anchor type is in use; a deployment with no anchor
type declared has `history_status = UNVERIFIED`. Wiring (round
269): mirror public keys, kinds and independence declarations
live in a `MirrorKeyRegistry` (one-shot registration, fail-closed
revocation, no resurrection); `check_history_status`/
`checkHistoryStatus`, when given the registry, counts only
receipts whose Ed25519 signature verifies over the
domain-separated payload `bankproof-mirror-receipt-v1:` +
length-prefixed mirror_id/kind + snapshot hash bytes +
observed_at, with kind and independence read from the registry —
a receipt cannot upgrade itself from supervisor to independent.
Without a registry the receipt fields are trusted as presented
and the verdict detail says the signature was not checked. The
registry's own trusted distribution/anchoring remains deployment
work, same as the key log.

**Key transparency.** Publication 2-of-2 (bank + auditor) per
snapshot; rotation every 90 days on a calendar published in the
log; revocation 1-of-2 within ≤ 4h in the key transparency log.
The proof object carries `key_id`,
`key_revocation_checked_at` and `signatures[]`; a snapshot
without `key_id` or with a revoked key is INCOMPLETE.
Wiring (round 268): `verify_snapshot`/`verifySnapshot`, when given
the key log, Ed25519-verifies `bank_signature` under the published
public key for `key_id` over the domain-separated payload
`bankproof-snapshot-v1:` + canonical snapshot hash bytes, and
judges key status via `snapshot_key_status`; unknown, revoked,
late-published or stale-checked keys and forged signatures FAIL.
Without a supplied key log nothing is checked and the result says
so; the log's own distribution/anchoring remains deployment work.
Three
revocations are distinct (docs/11 §11.3 item 6): key revocation,
proof revocation by supersession (the log is append-only, nothing
is deleted), attestation revocation (the snapshot becomes
INCOMPLETE).

**What is still deployment, not code.** Live operation of the
log, live OpenTimestamps anchoring, monitors in production and
the supervisor mirror are [DESIGN v0.3]: they depend on pending
decisions — who operates the log and the archivists, who pays for
daily anchoring, which anchoring ledger for the reference
deployment. This module is the reference; the deployment is not
the reference.

### 6. Supervision precedence — decided (D12/D13 compromise)

The supervisor sees a confirmed FAIL before the market, under a
fixed published window; all other verdicts are simultaneous:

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

Decidido por desempate do Conselheiro 3 (regulação) em 2026-12-09; ver tiebreak-D12-D13-decision.md. The consequence is architectural, not editorial: the log needs two publication times and lint needs to know which one counts as "published" for freshness purposes — and the 24h observation window (§5) counts from the public time. No FAIL is published for real before the rule is agreed with the supervisor.

## Non-goals for the architecture

- No custody of customer funds; no access to individual accounts
  by the public layer.
- No real-time *transaction* publication; snapshots are aggregated.
- No real-time proof of the stock: the claim is daily verified
  proof (R4, §3.2 above).
- **A hash-chained, signed log is necessary but not sufficient:
  publication is valid only through an append-only transparency
  log (§5) operated independently of the reporting bank,
  publishing a signed tree head per snapshot, with consistency
  proofs between heads, independent monitors comparing heads,
  and daily anchoring of the head in a public ledger
  (OpenTimestamps). A bank that is its own witness proves
  nothing about history.** Anchoring is not an optional extra.
- No blockchain is required as the *only* anchor — the supervisor
  mirror is the primary anchor of application in Brazil — but
  some anchor independent of the supervisor and the fund governor
  is required (§5).

## Technology choices (v0.1 → v1)

- v0.1: Python reference implementation, JSON schemas.
- v1: a second implementation in a second language (Rust or Go)
  so the two can cross-check each other; a pilot dashboard on
  synthetic data.
- The transparency log, archivist and freshness policy are part
  of v0.2 (`src/bankproof/transparency.py`,
  `src/bankproof/freshness.py`); live log operation, live
  anchoring and production monitors are v0.3 deployment work.
