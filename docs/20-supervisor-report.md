# 20 — Supervisor report: continuous Pillar 3 form (emulated)

Round 279 (2026-12-15). `src/bankproof/supervisor.py` renders the
regulator's view of the same proof: a KM1-style key-metrics table
over the exported pilot bundle (`bankproof-pilot-bundle-v1`), plus
the emulated auditor attestation when supplied.

## What it shows

- **Columns T-4..T are the five latest publications**, the
  continuous analogue of KM1's T..T-4 quarter-ends — labelled as
  publications, never as quarter-ends.
- **Rows** KM1-1..7 (capital, RWA, ratios), KM1-14 (leverage),
  KM1-15..20 (HQLA, outflows, LCR, ASF, RSF, NSFR), and BP-1..6
  (balance-sheet totals, proven demand deposits, emulated M1 share,
  suspense balance). Ratios are integer basis points recomputed
  from published fields.
- **Linkages** a stranger recomputes: assets = liabilities +
  equity; committed liabilities total = reported total; demand
  deposits inside committed liabilities; CET1 ≤ Tier 1 ≤ total
  capital.
- **Exceptions**, stated explicitly (silence is never the report):
  publication gaps, reconciliation breaks, open suspense, linkage
  failures, ratio-vs-minimum flags (minima from `ratios.py`), and
  auditor disputes. An attestation not bound to the bundle fails
  closed.
- **Not published, never invented:** CC1/CC2, OV1, LIQ1/LIQ2
  detail, and any Pillar 2 add-on. The pilot does not publish
  those inputs, so the form says so instead of fabricating rows.

## Correction exposed by the form

The first rendering flagged NSFR ≈ 60% on every pilot day: the
synthetic required stable funding (R$ 500M) exceeded total assets.
That was a pilot-data inconsistency, fixed in round 279
(RSF R$ 250M, NSFR ≈ 120%) with JS cross-check vectors
regenerated. The report form doing its job on our own data first
is the point.

## Honest limits

A form over synthetic publications, not a filing: no claim of
Basel DIS or Resolução BCB nº 54/2020 template compliance, no real
institution, and a real supervisor receiving or accepting it is a
deployment limit under "só nós e código" (2026-12-15), recorded —
not a v1.0 gate. Formal engagement with supervisors stays a
post-v1.0/adoption matter; the *form* is what code can finish.
