# Static demo dashboard (roadmap v0.2)

`index.html` is a single self-contained page (no external requests)
showing the synthetic demo snapshot, its Basel-ratio checks, the
Merkle-sum liabilities commitment, and inclusion proofs for six
sample synthetic accounts that the visitor's browser re-verifies
(WebCrypto SHA-256, canonical encoding v1) — including a tamper
toggle that must fail.

Synthetic data only: not a real bank, and no claim about any real
institution. It checks structure and arithmetic on reported data,
not input honesty or completeness.

Regenerate and test, from the repo root:

```sh
PYTHONPATH=src python3 dashboard/generate.py
node dashboard/test.mjs
```
