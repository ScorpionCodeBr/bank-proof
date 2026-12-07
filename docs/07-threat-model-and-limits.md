# 07 — Threat model and limits

BankProof is designed for an adversarial reporter. Assume the bank
may want to look solvent when it is not. This document names what
the system catches, what it does not, and what must come from
law, supervision, or other data sources.

## Attacks it catches

| Attack | Caught by |
|---|---|
| Books do not add up (`A ≠ L + E`) | Invariant 1, mechanical |
| Ratios below minima | Invariants 2–7, mechanical |
| Omitting a liability from the total | Merkle sum root ≠ published `L`; depositor inclusion check |
| Counting the same asset twice | Invariant 9 + ledger mapping rules |
| Counting encumbered assets as liquid | Encumbrance flagging, HQLA exclusion |
| Silently rewriting history | Hash-chained snapshots; a rewrite breaks the chain |
| Stale valuations presented as current | Valuation dates published; stale flag |
| Stopping publication when things go bad | Dashboard shows the gap |

## Attacks it does NOT catch alone

| Attack | Why not, and what closes the gap |
|---|---|
| Lying at the data-entry door (fake loans, fake deposits) | No proof system verifies inputs it is given. Closed by: auditor sampling, custodian statements, reconciliation with payment systems and the central bank, and criminal liability for false attestation. |
| Unreported off-balance-sheet vehicles | The model checks what is reported. Closed by: supervision, whistleblowing, reconciliation, and legal disclosure duties. |
| Wrong risk weights (a risky loan weighted as safe) | Weights are inputs. Closed by: publishing weights per class, Basel output floor (72.5%), supervisory challenge, and market comparison. |
| Collusion (bank + auditor + custodian together) | No technical system survives total collusion. Closed by: rotation, multiple independent attestors, public data, and the fact that a public proof creates many independent checkers. |
| A run that is rational (depositors flee a solvent bank) | Solvency ≠ liquidity under panic. LCR/NSFR mitigate; lender-of-last-resort and deposit insurance are policy, not software. |

## The limit, stated plainly

> BankProof proves that *reported* numbers satisfy *stated* rules.
> It raises the cost of lying — a lie must now be consistent across
> a Merkle tree, a hash chain, custodian statements and public
> re-computation, every day, in front of everyone — but it does not
> make lying impossible. Anyone claiming otherwise is selling
> something.

## Privacy and safety

- Individual depositor data must never be published. Leaves use
  salted pseudonymous identifiers; inclusion proofs travel over a
  private channel.
- Aggregates must be checked for re-identification risk when a
  bank is small or a category has few members (publish a coarser
  aggregate instead).
- The system must not become a tool for bank runs: publish on a
  fixed schedule, with context, and with the supervisor's
  communication — a FAILED verdict needs an explanation channel,
  not just a red light.
