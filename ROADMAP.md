# Roadmap

## v0.1 — Specification + prototype (now, Dec 2026)

- [x] Vision, formal model, Basel III mapping, threat model
- [x] Proof-of-liabilities (Merkle sum tree) and proof-of-assets design
- [x] Python reference implementation on synthetic data, with tests
- [x] MIT licence (code) + CC0 (docs)

## v0.2 — Make the proof checkable by strangers

- Lean formalisation of invariants 1–10 (core first: identity,
  CET1, leverage, LCR).
- Second implementation (Rust or Go) to cross-check the Python one.
- Machine-readable schemas validated in CI; proof-object examples.
- A static demo dashboard on synthetic data.

## v0.3 — Pilot with a cooperative institution

- One small bank, credit union or fintech publishes daily proof
  objects on synthetic-then-real aggregated data, with an auditor.
- Independent verifiers (at least two, unaffiliated) re-run proofs.
- Publish what broke: mapping problems, data gaps, attestation delays.

## v1.0 — A standard others can adopt

- Stable proof-object format (v1), versioned.
- Supervisor-facing report: same proof, regulator's view.
- Depositor inclusion-proof flow in a real banking app (pilot).
- Multilingual docs (PT-BR, ES, FR at minimum).

## Beyond v1.0

- Cross-bank comparison dashboard (same rules, same format).
- Anchoring snapshot hashes in a public ledger (optional).
- Zero-knowledge variants for finer-grained disclosure without
  revealing individual positions.
- Formal engagement with the Basel Committee / national supervisors
  on continuous Pillar 3 disclosure.

## Non-goals (will not be added)

- Abolishing fractional reserve; issuing a currency; holding
  customer funds; replacing auditors, supervisors or the law.
