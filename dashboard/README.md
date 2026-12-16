# Static demo dashboard (roadmap v0.2; cross-bank + M1 proxy round 286)

`index.html` is a single self-contained page (no external requests)
showing the synthetic demo snapshot, its Basel-ratio checks, the
Merkle-sum liabilities commitment, and inclusion proofs for six
sample synthetic accounts that the visitor's browser re-verifies
(WebCrypto SHA-256, canonical encoding v1) — including a tamper
toggle that must fail.

Since round 286 the same page also renders, from the emulated
fixtures in `src/bankproof/crossbank.py` and
`src/bankproof/m1proxy.py` (embedded verbatim in the page DATA, no
second arithmetic):

- **Cross-bank comparison** (docs/21): the emulated institutions
  side by side under the same rules and format — publication
  coverage aligned by date with explicit
  `BEFORE_FIRST_PUBLICATION` / `MISSING_PUBLICATION` /
  `AFTER_LAST_PUBLICATION` cells (never interpolated), the latest
  KM1-style rows per institution with their own dates, exceptions
  carried through per institution, and — deliberately — no ranking
  and no composite score, stated on the page.
- **Daily M1 proxy** (docs/22): per-date coverage labelled `FULL`
  or `PARTIAL` with included/missing institutions named; a partial
  sum is never presented as a system total; flow against the
  previous aligned date only where coverage is identical, otherwise
  `NOT_COMPARABLE`; `is_bcb_m1: false` — it is not BCB M1, and the
  monthly reference shown is synthetic, labelled as such.

Synthetic data only: not a real bank, the cross-bank/M1-proxy
institutions are emulated and fictional, and no claim about any
real institution is made or implied. Real institutions publishing
in these formats is a deployment limit. The page checks structure
and arithmetic on reported data, not input honesty or completeness.

Regenerate and test, from the repo root:

```sh
PYTHONPATH=src python3 dashboard/generate.py
node dashboard/test.mjs
```
