# 19 — Emulated v0.3 pilot: daily publication + SPI/M1 reconciliation

Status: implemented 2026-12-15 (round 274), `src/bankproof/pilot.py`,
tests in `tests/test_pilot.py`. Run it with
`python -m bankproof.pilot` (deterministic, synthetic data only).

## Why emulated

The ROADMAP v0.3 pilot needs a cooperative institution, a real SPI
settlement feed and a real M1 series — none of which this project
controls. Under the "só nós e código" rule those are honest post-v1.0
limits, not gates: what *can* be built and proven now is the whole
publication and reconciliation machinery, exercised end to end on
synthetic data with the failure modes injected on purpose. A real
pilot then becomes an integration exercise (feed real extracts into
the same loop), not a redesign.

## What the loop does, daily

1. **Pix flows settle.** Each demand-deposit account (the Pix-settled
   liabilities to prove) moves by the day's emulated Pix in/out flows;
   the bank's emulated SPI reserve account moves by the net
   settlement.
2. **Reconciliation is computed and published**, inside the proof
   object: demand-deposits total and delta, SPI net settlement,
   `unreconciled = spi_net − deposits_delta (+ suspense resolved)`,
   suspense balance, emulated system M1 and the bank's M1 share in
   basis points, and the publication-gap count.
3. **A break is published, never absorbed.** Value that settles via
   SPI without allocation to a deposit account appears as a non-zero
   `unreconciled` and sits in a named suspense leaf
   (`liab:suspense-unallocated-spi-credits`) inside the liabilities
   Merkle-sum tree, so the committed total and the identity
   A = L + E keep holding while the break is visible. Allocating it
   later is published as a resolution.
4. **The proof object is signed and chained.** Ed25519 bank signature
   over the canonical snapshot hash (key published 2-of-2 in the
   key-transparency log), `previous_snapshot_hash` linking to the
   prior day, archivist receipt and an anchor explicitly labelled
   `emulated-ledger (simulation)`.
5. **A stranger verifies.** Every day is checked with
   `verify_snapshot(leaves, key_log)` — signature cryptographically
   verified, root/total recomputed — and a sample of depositors
   verifies standalone inclusion proofs; that sample is the published
   coverage (count and value), never silently zero.
6. **Gaps are flagged.** A skipped publication day is detectable from
   the timestamps and reported as `publication_gap_days`; the hash
   chain links across it, so a gap cannot pose as continuity.

Non-deposit liabilities (time deposits, wholesale funding) ride in
the same tree as named aggregate leaves, so
`liabilities_total_committed == liabilities_total` holds exactly
while demand deposits remain separately reconcilable.

## Demonstrated run (default seed, 30 days, 2,000 accounts)

29/30 days published, all verdicts PASS; one injected reconciliation
break on 2026-12-10 (1,234,567 minor units settled unallocated,
parked in suspense, resolved 2026-12-12); one skipped day
(2026-12-20) flagged on the next publication; M1 share ≈ 1.24%
throughout, always within [0, 100%].

## Honest limits

- Flows, SPI settlement, the M1 stock, the archivist receipt and the
  anchor are emulated in-process and labelled `emulated` in every
  object. This proves machinery, not data-feed cleanliness.
- The reconciliation block is bound to the snapshot through the
  report's `snapshot_hash`; it is not yet part of
  `CANONICAL_HASH_FIELDS`, so a publisher could alter the block
  without breaking the signature. Folding it into the canonical hash
  (a format-version decision, Python + JS together) is the next
  hardening step, recorded here rather than silently assumed.
- Ratios (CET1/LCR/…) are carried as static synthetic fields in the
  pilot objects; ratio dynamics under flow stress belong to the
  v1.0 supervisor-report work.
- Real institution, real SPI statement, BCB M1 series, independent
  auditor: post-v1.0/deployment limits, not gates.
