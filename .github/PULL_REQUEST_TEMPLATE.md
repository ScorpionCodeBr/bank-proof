## What this PR does

One idea, in one or two sentences.

## Why

Link to the issue it closes (e.g. `Closes #12`), or explain the
motivation. For Basel, accounting, or formal-model claims, cite the
source (Basel Framework paragraph, standard, or theorem).

## Checklist

- [ ] Small PR, one idea only
- [ ] Sources cited for any factual claim
- [ ] `python -m pytest tests/ -q` passes (for code changes)
- [ ] `lean formal/BankProofChallenge.lean` still elaborates, with no
      new `sorry` (for Lean changes)
- [ ] README or docs updated if user-facing output changed
      (e.g. demo output, including the Merkle root hash)
- [ ] Synthetic data only — no real bank data, customer data, or
      credentials anywhere in the change

## Honesty check

Does any wording in this PR claim the system proves more than the
threat model allows? BankProof proves that *reported* numbers satisfy
Basel rules. It does not prove that reported numbers are honest.
If a claim is too strong, weaken the claim, not the warning
(see [docs/07-threat-model-and-limits.md](docs/07-threat-model-and-limits.md)).
