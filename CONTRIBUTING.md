# Contributing to BankProof

Everyone is welcome — accountants, auditors, mathematicians,
bank engineers, supervisors, students, depositors. You do not need
to know all four fields. You need to be precise, cite sources,
and be willing to be corrected.

## How to contribute

1. **Read the vision** (`docs/01-vision.md`) and the threat model
   (`docs/07-threat-model-and-limits.md`) first — they define what
   this project will and will not claim.
2. **Open an issue** before a large change: state the claim, the
   source, and what would change.
3. **Small PRs, one idea each.** A corrected Basel figure with a
   citation is a perfect PR. So is a test, a translation, or a
   tightened definition.
4. **Cite sources.** Basel figures cite the Basel Framework
   paragraph. Accounting claims cite the standard. Code claims
   cite a test.

## Good first contributions

See [GOOD_FIRST_ISSUES.md](GOOD_FIRST_ISSUES.md) — 8 concrete starter
tasks with acceptance criteria, from adding a property test to the
Merkle verifier to
adding edge-case tests, translating a doc, or citing the Basel
Framework paragraph behind every minimum. In short:

- Correct or refine a Basel formula in `docs/03-basel-iii-mapping.md`
  (with a BIS citation).
- Translate a `docs/` file into your language.
- Add a test for an edge case in `src/bankproof/` (negative leaf,
  zero RWA, encumbered HQLA).
- Challenge an assumption in the threat model — with a concrete
  attack and a concrete fix.
- Add a property test for the Merkle verifier in
  `tests/test_merkle_properties.py` (stdlib `random`, fixed seeds).

## Ground rules

- **No real bank data.** Synthetic data only, clearly labelled.
  Never paste real customer, account, or bank-internal data.
- **No individual depositor data, ever** — not even "anonymised"
  examples that could be re-identified.
- **Honesty about limits.** Do not claim the system proves what
  the threat model says it cannot prove. If a claim is too strong,
  weaken the claim, not the warning.
- **Universal and public.** No personal data in issues, PRs or
  docs. Proposals are about the system, not about any person.
- **Respectful disagreement.** This project brings together
  professions that use the same words differently (a "proof" to a
  mathematician is not a "proof" to an auditor). Define terms,
  then argue.

## Languages

Working language is English for the technical specification, so
the widest community can review it. Portuguese (and other)
translations of the README and docs are welcome and live alongside
the English files.
