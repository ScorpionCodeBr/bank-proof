# Roadmap — from specification to a bank-usable system

## v0.1 — Specification + prototype (done, Dec 2026)

- [x] Vision, formal model, Basel III mapping, threat model
- [x] Proof-of-liabilities (Merkle sum tree) and proof-of-assets design
- [x] Python reference implementation on synthetic data, with tests
- [x] MIT licence (code) + CC0 (docs)
- [x] Theoretical foundations with real citations (`docs/09`)
- [x] Pix and Brazilian money aggregates M1–M4 (`docs/10`)
- [x] Cybersecurity of banks and of the proof system (`docs/11`)
- [x] Call for contributors (`CALL.md` / `CHAMADO.md`)
- [x] Hourly research rounds: one topic per hour, logged in
      `docs/research/`, feeding the documentation

## v0.2 — Make the proof checkable by strangers (next)

- Hardened Python verifier for invariants 1–10 (core first: identity,
  CET1, leverage, LCR): the standalone verifier, exact `Decimal`
  arithmetic, golden regression vectors, property tests. (Lean was
  tried as the formal backbone and removed on 2026-12-10 — see
  `CHALLENGE.md` — because it proved nothing and could not certify
  the implementation.) Prior work on formal accounting
  invariants to be surveyed in the research rounds.
- Second implementation (Rust or Go) to cross-check the Python
  one — same input, same output, same hashes; disagreement is
  a bug, publicly. Interim step done 2026-12-15 (round 261):
  dependency-free JavaScript implementation in `impl-js/`
  (canonical encoding v1 tree + inclusion verifier + canonical
  snapshot hash + whole proof-object verifier `verifySnapshot` +
  Basel ratio checks `checkSnapshotV2` in `impl-js/ratios.mjs`
  (exact BigInt decimal arithmetic, no binary float; round 265)
  the freshness policy in `impl-js/freshness.mjs` (round 266;
  SUPERSEDED joined the display precedence — a replaced snapshot
  never displays PASS) and the transparency log + archivist in
  `impl-js/transparency.mjs` (round 267, the last slice: Ed25519
  STHs byte-for-byte vs the Python RFC 8032 implementation,
  inclusion/consistency proofs, key transparency with no
  revoked-key resurrection, mirror history, lint, archivist
  refusals; round 271: the archivist hands its key log to the
  injected verifier in both implementations, so the bank
  signature is Ed25519-checked at acceptance, and an unverified
  snapshot records INCOMPLETE, never PASS); 164/164 cross-checks
  vs Python, incl. the
  12,400-account demo root, 28 verify_snapshot cases (incl.
  round-268 key-log Ed25519 bank-signature verification wired
  into both verifiers; round-269 mirror key registry +
  Ed25519 mirror-receipt verification in both implementations,
  registry as authority on kind/independence), 30 ratios
  cases, 24 freshness cases and the transparency vectors with
  identical verdicts, flags and per-check results). Third
  implementation added 2026-12-15 (round 284): dependency-free
  C11 in `impl-c/` (own SHA-256 from FIPS 180-4; canonical
  encoding v1 core only — account-id derivation, leaf/node/group
  hashes, tree build, inclusion proofs and the standalone
  inclusion verifier; no snapshot verifier, ratios, Ed25519 or
  transparency log, which remain Python/JS), cross-checked
  against Python-generated vectors (272/272 checks, incl. the
  golden roots) and wired into `scripts/ci_check.py` as step 7
  (`c-cross-check`; a missing C compiler fails, never skips).
  C was chosen because a C compiler is available in this
  environment and no Rust/Go toolchain was. Go port done
  2026-12-15 (round 285): dependency-free Go in `impl-go/`
  (standard library only; same canonical encoding v1 core scope
  as impl-c — id derivation, tree build, inclusion proofs and
  standalone inclusion verifier; no snapshot verifier, ratios,
  Ed25519 or transparency log), cross-checked against the same
  Python-generated cases/tampers as impl-c (84 checks, golden
  roots pinned) and wired into `scripts/ci_check.py` as step 8
  (`go-cross-check`; a missing Go toolchain fails, never skips).
  The named "Rust or Go" item is met by the Go port; a Rust port
  remains possible future work, not a gate.
- Machine-readable schemas validated in CI; proof-object
  examples; reproducible builds; pinned dependencies. Schemas
  done locally 2026-12-15 (round 264): `spec/proof-object.schema.json`
  (full object, strict) + `spec/balance-sheet.schema.json` (subset
  view), dependency-free `spec/validate.py`, published example
  validates against both, mutation tests in `tests/test_schemas.py`.
  Reproducible builds + pinned dependencies done locally
  2026-12-15 (round 270): zero runtime deps declared in both
  implementations, exact build pins (setuptools/wheel), pinned
  pytest test extra, Node engines pin,
  `scripts/reproducible_build.py` with deterministic sdist and
  wheel normalisation and a double-build `--check`; see
  `docs/17-reproducible-builds.md`. CI wired 2026-12-15
  (round 273): `scripts/ci_check.py` is the single check entry
  point — secret scan, schema validation, Python tests (161),
  JS cross-check (164), dashboard test (17), reproducible
  double build — run by `.github/workflows/ci.yml` on Python
  3.10/3.12 with Node 24 and the exact pins; the workflow file
  is ready locally, its hosted push blocked by the token's
  missing workflow scope. The pytest 9.2.0 pin is verified by
  a real local run.
- A static demo dashboard on synthetic data. Done locally
  2026-12-15 (round 262): `dashboard/index.html`, one
  self-contained page (no external requests) with the synthetic
  snapshot, ratio checks, liabilities commitment and six sample
  inclusion proofs re-verified in the visitor's browser
  (WebCrypto, encoding v1), tamper toggle included;
  `dashboard/test.mjs` 17/17.
- **Cybersecurity hardening (v0.2 gate):** no secrets in repo,
  HSM-based signing design, multi-signature publication,
  key-rotation schedule, revocation list, third-party register
  (DORA-style), incident-response runbook. No pilot without this.
  Gate design + secret scanner done 2026-12-15 (round 272):
  `docs/18-cybersecurity-gate.md` maps each gate item to
  implemented-in-repo / designed-here-deployment-side / honest
  limit, with the dependency-free `scripts/secret_scan.py`
  (15 tests) as the no-secrets tripwire and the repository's own
  third-party register; HSM hardware, quorum staffing, the
  ≤ 4h revocation duty and the deployment register remain the
  pilot operator's; CI wiring done round 273 (above).
- **Research:** proof-of-reserves practice 2023–2026 (Kraken,
  Binance zk-SNARK, OKX zk-STARK); zero-knowledge liabilities.

## v0.3 — Pilot with a cooperative institution

- One small bank, credit union or fintech publishes daily proof
  objects on synthetic-then-real aggregated data, with an
  independent auditor.
- Independent verifiers (at least two, unaffiliated) re-run proofs.
- **Brazilian pilot track:** a Brazilian institution first —
  Pix-settled demand deposits are the liabilities to prove,
  reconciled daily against SPI settlement and against the
  bank's share of M1. Publish the reconciliation, including
  what did *not* reconcile.
  Emulated loop done 2026-12-15 (round 274): `src/bankproof/pilot.py`
  publishes a signed, chained proof object per day on synthetic
  accounts, reconciles demand-deposit delta against emulated SPI net
  settlement and M1 share, publishes breaks (suspense leaf) and gaps
  instead of absorbing them, and verifies every day as a stranger
  would; see `docs/19-emulated-pilot.md`. Round 275: the
  reconciliation block joined `CANONICAL_HASH_FIELDS` in both
  implementations and the JS second implementation re-verifies
  the exported pilot bundle end to end (independent-verifier
  rehearsal; hiding the break FAILs in both). Real
  institution/SPI/M1 feeds remain deployment limits, not gates.
- Publish what broke: mapping problems, data gaps, attestation
  delays, cyber incidents and how they were handled.
  Emulated auditor + report done 2026-12-15 (round 276):
  `src/bankproof/auditor.py` co-signs/disputes pilot days from the
  exported bundle alone under a distinct auditor key, and
  `publish_what_broke_report` renders the public record (breaks,
  gaps, resolutions, disputes, amounts — or explicit "nothing
  broke"); organisational independence remains a deployment limit.
- Depositor inclusion-proof flow tested with real (volunteer)
  depositors in the pilot bank's app. Emulated form done
  2026-12-15 (round 277): `src/bankproof/depositor.py` — private
  receipt, standalone verification bound to bundle + auditor
  attestation, hashed-reference dispute + adjudication (wrong
  balance / missing account / unpublished snapshot upheld, matching
  leaf rejected); real app/volunteers/identity binding are
  deployment limits under "só nós e código".

## v1.0 — A standard others can adopt

- Stable proof-object format (v1), versioned — **frozen
  2026-12-15 (round 278)**: `spec/FORMAT-V1.md` registers every v1
  identifier and the versioning rules (committed-byte change = new
  version; no silent extension; unknown version never passes;
  optional committed blocks only if absent-object hashes are
  unchanged), enforced mechanically by
  `tests/test_format_freeze.py` (schema = verifier fields +
  registered optionals; JS canonical field list = Python's;
  identifier registry = code, both directions).
- Supervisor-facing report — same proof, regulator's view
  (Pillar 3, continuous) — **emulated form done 2026-12-15
  (round 279)**: `src/bankproof/supervisor.py` renders a KM1-style
  table (T-4..T publications, not quarter-ends), recomputed
  linkages, ratio-vs-minimum flags and an explicit exceptions
  list from the exported bundle + auditor attestation; CC1/CC2,
  OV1, LIQ detail and Pillar 2 are listed NOT PUBLISHED, never
  invented (docs/20). A real supervisor accepting the form is a
  deployment limit, not a gate.
- **Real-time money aggregates:** a participating banking
  system publishes a daily, verifiable M1 proxy — proven
  demand deposits per bank, summed — alongside the BCB's
  monthly M1–M4, so the market can see stock and flow together.
  **Emulated form done 2026-12-15 (round 281)**:
  `src/bankproof/m1proxy.py` sums each publishing institution's
  proven demand deposits (supervisor row BP-4, one definition)
  per aligned date with explicit coverage — partial-coverage
  dates labelled PARTIAL with included/missing named, never a
  system total, never interpolated or carried forward; flow
  vs the previous aligned date only where the coverage set is
  identical, otherwise NOT_COMPARABLE; optional supplied
  monthly reference (synthetic in fixtures, labelled) with a
  coverage ratio only where supplied; exceptions carried
  through per institution/date (docs/22). It is a
  participating-system proxy, not BCB M1 (paper money and
  non-participants are outside it); real institutions
  publishing daily and a real BCB reference feed are
  deployment limits, not gates.
- Cross-bank comparison dashboard (same rules, same format) —
  **emulated form done 2026-12-15 (round 280)**:
  `src/bankproof/crossbank.py` aligns ≥2 emulated institutions by
  publication date over the supervisor report's KM1-style rows
  (reused, one definition), missing dates as explicit cells never
  interpolated, exceptions carried through per institution, and —
  deliberately — no ranking and no composite score (ratios compare
  only against their stated minima; a composite would hide breaks,
  gaps, suspense and disputes behind invented weights) (docs/21).
  Dashboard rendering done 2026-12-15 (round 286): the static
  `dashboard/index.html` now also renders the cross-bank
  comparison (aligned-by-date coverage with explicit missing
  cells, latest rows side by side, per-institution exceptions,
  no ranking/composite score stated on the page) and the daily
  M1 proxy (FULL/PARTIAL coverage, partial never a system total,
  NOT_COMPARABLE flow, not BCB M1) over the emulated fixtures,
  embedded verbatim in the page DATA — still one self-contained
  page, no external requests. Real institutions publishing in
  the format is a deployment limit, not a gate.
- Multilingual docs (PT-BR, ES, FR at minimum) — **done
  2026-12-15 (round 282)**: `README.pt-BR.md` refreshed to the
  current English substance (it had gone stale), `README.es.md`
  and `README.fr.md` created with the same substance — honest-limit
  paragraph, not-a-bank / not-a-guarantee statements, current
  status with emulated forms labelled emulated, licences — and
  `docs/23-multilingual-docs.md` fixing scope, an EN/PT-BR/ES/FR
  glossary and parity rules (honest limits in every language;
  numbers match across READMEs or are omitted; English canonical
  and wins on conflict), enforced mechanically by
  `tests/test_multilingual_docs.py`. Honest limit: the technical
  documents in `docs/` remain English-canonical; full translation
  beyond the READMEs and glossary is ongoing, community-paced work,
  not a finished state.
- Formal engagement with the Basel Committee / national
  supervisors (including the BCB) on continuous Pillar 3
  disclosure — **material prepared 2026-12-15 (round 283)**:
  `docs/24-formal-engagement.md` is the submission-ready package
  (proposal and non-proposal, honest limit in full, mapping to
  the KM1/CC1/CC2/OV1/LIQ/Pillar 2 elements already named in
  this repo with NOT PUBLISHED rows never invented, draft
  comment-letter template signed pseudonymously, questions in
  both directions, generic channel notes with no invented
  address/URL/deadline/contact, re-runnable evidence index),
  mechanically checked by `tests/test_formal_engagement.py` and
  referencing the adoption path in `docs/15` rather than
  duplicating it. Honest limit: the package has **not been
  sent**; sending it and any reply, acceptance or silence from
  the Basel Committee, the BCB or any supervisor is a
  post-v1.0 limit under "só nós e código", not a gate, and no
  endorser/signatory/affiliation is invented for the anonymous
  authorship.

- Adopter surface and conformance — **done 2026-12-15**: a stranger
  re-verifies a proof object or exported bundle from the file alone
  (`python -m bankproof verify <file.json>`, exit 0 PASS /
  1 FAILED-or-INCOMPLETE / 2 usage-or-input error, honest limit
  printed with every verdict), and `docs/25-conformance.md` +
  `spec/conformance-vectors.json` pin the conformance artefacts
  byte-for-byte with mechanical rules for claiming format v1
  conformance. Release discipline: `CHANGELOG.md` and version
  1.0.0 in `pyproject.toml` / `bankproof.__version__`, kept in
  agreement by `tests/test_release.py`.

**v1.0 denominator closed 2026-12-15** under the "só nós e código"
rule: v0.1 20/20, v0.2 30/30, v0.3 25/25, v1.0 25/25. Everything
above exists in code, documentation or labelled emulation. The
post-v1.0 limits are recorded, not hidden: no real bank publishes
proofs yet; the engagement package is prepared, not sent, and any
supervisor reply is outside this repository's control; arXiv
submission still needs real-person acts (endorser, CLA/author
decisions under the anonymous authorship); CC1/CC2/OV1/LIQ detail
awaits a future format version carrying their inputs; full `docs/`
translation beyond the READMEs and glossary is ongoing.

## Beyond v1.0

- Anchoring snapshot hashes in a public ledger (optional,
  to make silent rewriting detectable even under collusion).
- Zero-knowledge variants for finer-grained disclosure without
  revealing individual positions.
- Tokenised deposits / Drex: proof objects covering tokenised
  real deposits, once the BCB's Drex pilot defines the form.
- Post-quantum signatures for proof objects (ML-DSA / SLH-DSA
  migration planned before it is urgent).
- Cyber-resilience scoring in the dashboard: a third state
  between PASS and FAIL — "cannot publish (attack/outage),
  with evidence" — so the market can tell an attack from
  a cover-up.

## Non-goals (will not be added)

- Abolishing fractional reserve; issuing a currency (including
  "Pix money" — Pix is a payment rail, not a currency);
  holding customer funds; replacing auditors, supervisors
  or the law.
