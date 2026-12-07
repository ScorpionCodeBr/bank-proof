# 06 — Architecture

```
                        ┌─────────────────────┐
  bank core banking     │  Ingestion &          │
  general ledger    ──▶ │  normalisation        │  (bank side, private)
  payment systems   ──▶ │  (mapping to schema)  │
  custodian feeds   ──▶ └──────────┬────────────┘
                                   │ signed, timestamped
                                   ▼
                        ┌─────────────────────┐
                        │  Proof engine         │  (bank side, auditable)
                        │  - invariants 1–10    │
                        │  - Basel ratios       │
                        │  - Merkle sum tree    │
                        │  - hash-chained log   │
                        └──────────┬────────────┘
                                   │ public proof object
                                   ▼
              ┌────────────────────────────────────────┐
              │  Public dashboard + API + verifier     │
              │  - today's ratios, PASS/FAIL per rule  │
              │  - history, gaps, stale attestations   │
              │  - inclusion-proof check (depositor)   │
              │  - download the proof, re-run it       │
              └────────────────────────────────────────┘
                                   ▲
                        independent verifier (anyone)
```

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
per invariant. Published at least daily in v1; hourly is the goal.

### 4. Dashboard and verifier (public)
- Today's verdict, per rule, with the numbers.
- History chart; missing snapshots shown as gaps, not smoothed over.
- A depositor inclusion-proof checker (paste your proof, get yes/no).
- One-click download of the raw proof object + verifier code.

### 5. Independent verification
Supervisors, auditors, journalists and depositors run the same
verifier. Disagreement between the bank's published verdict and an
independent re-run is itself a public event.

## Non-goals for the architecture

- No custody of customer funds; no access to individual accounts
  by the public layer.
- No real-time *transaction* publication; snapshots are aggregated.
- No blockchain is required. A hash-chained, signed log is enough;
  anchoring the chain's head in a public ledger is an optional
  extra, not a dependency.

## Technology choices (v0.1 → v1)

- v0.1: Python reference implementation, JSON schemas, Lean sketch.
- v1: a second implementation in a second language (Rust or Go)
  so the two can cross-check each other; Lean formalisation of
  the core invariants; a pilot dashboard on synthetic data.
