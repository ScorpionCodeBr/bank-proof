# 21 — Cross-bank comparison: same rules, same format (emulated)

Round 280 (2026-12-15). `src/bankproof/crossbank.py` renders the
comparison the ROADMAP v1.0 line promises — several institutions
side by side under identical rules — over two or more exported
pilot bundles (`bankproof-pilot-bundle-v1`), each optionally with
the emulated auditor attestation bound to it.

## What it shows

- **Same rows, by construction.** Each institution is run through
  the supervisor report (docs/20): the KM1-style rows, linkages,
  ratio-vs-minimum flags and exceptions have exactly one definition
  in `supervisor.py`, applied identically to every institution.
  There is no second, comparison-only arithmetic to drift.
- **Alignment by publication date.** The date axis is the union of
  all publication dates. A date an institution did not publish is
  an explicit cell — `BEFORE_FIRST_PUBLICATION`,
  `MISSING_PUBLICATION` (between its first and last publication) or
  `AFTER_LAST_PUBLICATION` — with value `None`. Missing cells are
  never interpolated, carried forward or otherwise invented: a bank
  that stops publishing stays visibly stopped, which is precisely
  the signal a daily proof exists to give.
- **Latest side by side, honestly dated.** The headline table is
  each institution's own latest publication, column-headed with
  its date; when latest dates differ, the rendering says so instead
  of pretending a common date. The structured form carries the
  full aligned per-date series behind it.
- **Exceptions per institution, never averaged away.** Gaps,
  reconciliation breaks, open suspense, linkage failures, minima
  flags and auditor disputes appear under the institution that
  produced them, with counts; a clean institution's empty list is
  stated explicitly.
- **Fail-closed.** Fewer than two institutions, a duplicate
  institution id, the same bundle under two ids, mixed currencies,
  a bundle naming more than one institution, duplicate publication
  dates, or an attestation not bound to its bundle raise instead
  of rendering.

## No ranking, no composite score — deliberately

The only comparisons a stated rule makes meaningful are already in
the form: each ratio against its regulatory minimum, and the
presence or absence of exceptions. Ordering institutions by one
ratio (say CET1) would hide breaks, gaps, suspense and disputes
behind a single number; a composite solvency score would need
weights, which are a policy judgement the proof objects do not
contain. Either would make the dashboard claim more than the
proofs say. The form therefore states `ranking: None` and
`composite_score: None`, with the reason, rather than leaving the
absence ambiguous.

## Emulated fixture

`emulated_fixture()` generates three fictional institutions in
code (distinct names, keys, sizes and capital; labels say
FICTIONAL - NOT A REAL BANK): A clean; B with a reconciliation
break, suspense left open and capital ratios below their minima;
C starting two days later and skipping a publication day. The
pilot gained identity/balance-sheet parameters for this (round
280), defaulting byte-identically to the single pilot institution.

## Honest limits

A form over synthetic publications, not a supervisor filing and
not a claim about any real institution. Real institutions
publishing in this format, and a supervisor or market using the
comparison, are deployment limits under "só nós e código"
(2026-12-15), recorded — not v1.0 gates. The daily M1-proxy
aggregation across institutions is the next v1.0 slice; this form
deliberately does not sum deposits into a system total (a partial
sum over whoever published that day would need its own honesty
rules, which belong to that slice).
