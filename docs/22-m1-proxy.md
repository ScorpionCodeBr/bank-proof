# 22 — Daily verifiable M1 proxy: stock and flow, with coverage honesty (emulated)

Round 281 (2026-12-15). `src/bankproof/m1proxy.py` renders the
ROADMAP v1.0 "real-time money aggregates" line — a participating
banking system publishing a daily, verifiable M1 proxy alongside
the BCB's monthly M1–M4 — over one or more exported pilot bundles
(`bankproof-pilot-bundle-v1`), each optionally with the emulated
auditor attestation bound to it.

## What the proxy is, and is not

Per docs/10 §10.3 (source: **Banco Central do Brasil, Estatísticas
Monetárias** — Sistema Gerenciador de Séries Temporais (SGS) and
Portal de Dados Abertos), **M1** is "Paper money in the hands of
the public + **demand deposits** in commercial banks." BankProof
can prove only the second component, and only for institutions
that participate and publish. The daily proxy is therefore:

> proven demand deposits of the participating institutions that
> published that date, summed — a *participating-system* stock,
> published daily, re-verifiable from the bundles alone.

It excludes paper money in the hands of the public and every
non-participant. It is a proxy alongside the BCB's monthly M1,
never M1 itself (`is_bcb_m1: False`, stated in the form, not
implied). Each institution's contribution is the supervisor
form's BP-4 row (`reconciliation.demand_deposits_total`, committed
in the canonical snapshot hash, inside the Merkle-committed
liabilities tree), looked up from `supervisor.py` — one definition
of proven demand deposits across the supervisor report, the
cross-bank comparison and this aggregate. Amounts are integer
minor units; ratios are exact integer floor basis points.

## Coverage honesty (the point of the slice)

- **Included/missing, every date.** The date axis is the union of
  publication dates (round 280 alignment). Each row names the
  included institutions and the missing ones with their cell state
  (`BEFORE_FIRST_PUBLICATION`, `MISSING_PUBLICATION`,
  `AFTER_LAST_PUBLICATION`).
- **Partial is labelled partial.** A date where not every
  participant published is `PARTIAL`; its sum is a partial sum of
  the named included institutions, never presented as a system
  total. Missing contributions are `None` — never interpolated,
  never carried forward. There is deliberately no carry-forward
  field: yesterday's stock dressed as today's is exactly the
  dishonesty a daily proof exists to prevent. A bank that stops
  publishing makes the proxy visibly partial, which is the signal.
- **Flow only where comparable.** The change against the previous
  aligned date is computed only when the included set is identical
  on both dates; otherwise it is explicitly `NOT_COMPARABLE`,
  because the difference would mix money movement with who showed
  up. The calendar interval is stated, so a change spanning a gap
  is not read as one day's flow. Stock and flow together, as the
  roadmap promises — but never a flow the coverage cannot support.
- **Exceptions ride along.** Gaps, reconciliation breaks, open
  suspense, linkage failures, minima flags and auditor disputes
  are carried through per institution and per date from the
  supervisor form. A clean-looking aggregate over a broken
  institution would be the worst output this form could produce.

## Monthly reference comparison

An optional monthly reference series is supplied as input data
(`{"YYYY-MM": minor_units}` with a provenance label) — in a real
deployment, the BCB monthly M1 a deployer transcribed; in every
fixture here, a synthetic series labelled synthetic. The coverage
ratio (proxy / reference) is computed only for dates whose month
has a supplied value; nothing is fetched, invented, or carried
across months, and on `PARTIAL` dates it is the coverage of the
partial sum, stated as such. A proxy above its reference is
flagged `PROXY_EXCEEDS_REFERENCE` — a published inconsistency to
explain (wrong month, wrong units, or a proof problem) — never
silently capped at 100%.

## Fail-closed

Empty input, duplicate institution id, the same bundle under two
ids, mixed currencies (across or within bundles), a bundle naming
more than one institution, duplicate publication dates, a
missing/non-integer/negative proven-deposits value, an attestation
not bound to its bundle, or a malformed reference series raise
instead of rendering an aggregate.

## Emulated fixture

`emulated_fixture()` reuses the round-280 cross-bank fixture
(A clean; B reconciliation break, suspense open, ratios below
minima; C late start and a skipped day) plus a synthetic monthly
reference, so the form exercises full and partial coverage,
not-comparable flows and carried-through exceptions. All
institutions are fictional and labelled as such; the reference is
invented for form rehearsal and is not a BCB figure.

## Honest limits

A form over synthetic publications, not a monetary statistic and
not a claim about any real bank. Real institutions publishing
daily in this format, a real BCB reference feed, seasonal
adjustment/comparability methodology against the official monthly
series, and a market or supervisor using the daily proxy are
deployment limits under "só nós e código" (2026-12-15), recorded —
not v1.0 gates. What is proven here is the aggregation machinery
and its honesty rules; what only deployment could prove is
whether anyone publishes.
