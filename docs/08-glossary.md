# 08 — Glossary

For readers who are not bankers, not accountants, or not programmers.

- **Assets** — what the bank owns or is owed: cash, loans, securities.
- **Liabilities** — what the bank owes: deposits, bonds it issued, bills.
- **Equity / capital** — assets minus liabilities; the buffer that
  absorbs losses before depositors lose money.
- **Fractional reserve** — banks keep only a fraction of deposits as
  reserves and lend/invest the rest. Lawful everywhere; the subject
  of this project is making it *verifiable*, not abolishing it.
- **CET1** — Common Equity Tier 1: the highest-quality capital
  (ordinary shares + retained earnings). The first loss absorber.
- **RWA** — risk-weighted assets: assets weighted by how risky the
  regulator thinks they are, so a mortgage counts less than a
  speculative loan of the same size.
- **Basel III / IV** — the global capital and liquidity standards
  from the Basel Committee on Banking Supervision (BIS). Basel IV
  is the "final reforms" package, including the 72.5% output floor.
- **LCR** — Liquidity Coverage Ratio: high-quality liquid assets
  over 30 days of stressed outflows. Must be ≥ 100%.
- **NSFR** — Net Stable Funding Ratio: stable funding over funding
  needed for a year. Must be ≥ 100%.
- **Leverage ratio** — Tier 1 capital over total exposure,
  *without* risk weights. A backstop against gaming the weights.
- **Merkle sum tree** — a tree of hashes where each node also stores
  the sum of balances below it; the root commits to the total.
  Lets anyone prove "my account is in the total" without seeing
  other accounts.
- **Proof of reserves** — the crypto-exchange practice this project
  adapts: prove liabilities (and ideally assets) with a Merkle tree.
- **Haircut** — a discount applied to an asset's value when counting
  it as liquid (e.g. a bond worth 100 counts as 85).
- **Encumbered asset** — an asset pledged as collateral; it cannot
  also be counted as freely available liquidity.
- **Machine-checked proof** — a proof whose every step is checked
  mechanically by software. BankProof wants the same rigour for
  accounting invariants; its checker is the hardened Python
  verifier (Lean was tried for this role and removed on 2026-12-10
  — see `CHALLENGE.md`).
- **Attestation** — a signed statement by an independent party
  (auditor, custodian) confirming a fact, with legal liability
  if it is false.
