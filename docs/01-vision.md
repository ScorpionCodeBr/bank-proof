# 01 — Vision: why prove a bank in public?

## 1. Fractional reserve is lawful — and that is not the issue

In every country in the world, banks operate on fractional reserves:
they keep only a fraction of deposits as reserves and lend or invest
the rest. That is the legal, normal business of banking. It is also
inherently fragile: if many depositors ask for their money at once,
a bank that is solvent on paper can still fail from illiquidity,
and a bank that is insolvent can hide it for a long time behind
opaque accounting.

This project takes no position against fractional reserve. It takes
a position against *unverifiable* solvency.

## 2. Banks have failed, and have committed accounting fraud

Economic history is full of both:

- **Failures from bad assets and bad liquidity** — loans that did not
  perform, maturity mismatches, runs. Northern Rock (2007), Lehman
  Brothers (2008), Silicon Valley Bank (2023): different mechanisms,
  same pattern — the market learned the true position too late.
- **Failures from fraud** — accounting that concealed the position.
  Enron is not a bank, but it is the textbook case of audited numbers
  that were fiction. In banking, cases from BCCI to the many
  hidden-loss scandals show the same lesson: a signature on a
  financial statement is not a proof.

Audits help. They are periodic, sampled, and conducted by firms
paid by the audited. Supervision helps. It is confidential, and its
findings usually surface after the damage. Neither gives a depositor
a way to check, *today*, whether the numbers add up.

## 3. The Bitcoin parallel — take it seriously, and literally

Bitcoin is pseudonymous: addresses are not names. Yet anyone, anywhere,
can verify three facts without asking permission:

1. **Total issued so far** — the sum of all block rewards and fees.
2. **Maximum emission** — 21 million, fixed by the protocol.
3. **Every movement** — every transaction, in a public ledger.

Nobody needs to trust a Bitcoin press release about its supply.
The supply *is* the ledger.

Banks cannot publish a ledger of individual accounts — privacy law,
bank secrecy, and basic decency forbid it. But the *structure* of
the Bitcoin answer transfers:

| Bitcoin | BankProof analogue |
|---|---|
| Total issued | Total liabilities, proven by a Merkle sum tree |
| Maximum emission | Regulatory caps: capital ratios, leverage, large-exposure limits |
| Every movement | Timestamped, signed, aggregated flows; reconciliation with payment systems |
| Anyone can verify | Anyone can re-run the proof from published commitments |

The depositors stay pseudonymous — as in Bitcoin, an account is a
commitment, not a name. What becomes public is the aggregate, the
proof that the aggregate is complete, and the proof that the aggregate
satisfies the rules.

## 4. The Lean parallel — proof, not prose

Lean is a proof assistant: mathematicians write a theorem, and Lean
checks every step mechanically. A proof that Lean accepts cannot
have a hidden gap — if a step is wrong, the check fails.

Bank accounting today is the opposite: rules are written in prose
(Basel texts, accounting standards, national regulations), applied
by humans, and checked by sampling. BankProof's claim is that the
core of banking soundness *can* be written as formal invariants:

- `Assets = Liabilities + Equity` — always, exactly.
- `CET1 / RiskWeightedAssets ≥ 4.5%` (+ buffers) — always.
- `HighQualityLiquidAssets / NetCashOutflows(30d) ≥ 100%` — always.
- `Tier1Capital / TotalExposure ≥ 3%` — always.
- No liability omitted from the sum; no asset counted twice;
  no encumbered asset counted as liquid.

If those statements are formalised, the question "is this bank
solvent according to the rules?" becomes a computation — repeatable,
timestamped, public. Disagreement then moves to where it belongs:
are the *rules* right, are the *risk weights* honest, are the
*inputs* attested? Those are real debates, and this project wants
them in the open, with numbers attached.

## 5. Who benefits, and who should be uncomfortable

- **Depositors** get a check they can run themselves, instead of
  a reassurance.
- **Shareholders** get a credible signal of sustainability, instead
  of a quarterly surprise.
- **Supervisors** get continuous, standardised data, instead of
  bespoke reports — and a public tripwire when a bank stops proving.
- **Honest banks** get a way to distinguish themselves from
  dishonest ones, cheaply.
- **Dishonest banks** lose the cheapest hiding place: delay.

## 6. Design principles

1. **Public by default.** Aggregates, proofs, code, and specifications
   are public. Private by necessity: individual customer data never is.
2. **Formal where it counts.** Invariants are machine-checkable;
   prose explains them, it does not replace them.
3. **Basel-compatible.** The project implements existing regulation
   (Basel III/IV, national implementation), it does not invent a
   parallel legal system.
4. **Adversarial.** Assume the reporter may lie; design for
   attestation, sampling, reconciliation and liability, not for trust.
5. **Incremental.** A synthetic prototype today; a real pilot with
   one cooperative bank tomorrow; a standard the day after. No step
   depends on the whole world agreeing first.
6. **Open to the maximum.** MIT for code, CC0 for documentation.
   No one owns the proof of solvency.

## 7. What success looks like

In five years, success would be boring: a depositor opens a bank's
public proof page, sees today's ratios, clicks "verify", and her own
computer re-checks the proof in seconds — the way she can already
check a Bitcoin balance. Bank failure would still be possible.
*Surprise* bank failure, caused by numbers that never added up,
would be much harder.
