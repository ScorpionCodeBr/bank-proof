# Good First Issues

Small, well-scoped starter tasks. Each one can be done in a single
PR, with no permission needed — just follow the acceptance criteria
and the ground rules in [CONTRIBUTING.md](CONTRIBUTING.md)
(synthetic data only, cite sources, small PRs, one idea each).

When you pick one, open an issue titled with the task name and label
it `good-first`, so two people do not do the same task.

## 1. Add a property test for inclusion soundness on grouped trees

**Files:** `tests/test_merkle_properties.py`

`test_inclusion_soundness_random` already checks tampered proofs on
sub-floor and grouped trees, but only for the balances the random
generator produces. Add a case that builds a grouped tree (≥ 16
leaves) where two accounts share the same balance, and checks that
swapping their proofs still fails — the proof is bound to the
account id, not just to the balance.

**Acceptance criteria**

- The new test uses stdlib `random` with a fixed seed (no new
  dependencies) and passes with the rest of the suite
  (`python -m pytest tests/ -q`).
- It asserts that a proof issued for account A does not verify for
  account B, even when A and B have equal balances.

## 2. Add a golden vector for a grouped tree (≥ 16 leaves)

**Files:** `tests/vectors/merkle-vectors.json`,
`tests/test_merkle_properties.py`

The golden vectors pin the encoding byte-for-byte, but all current
cases are sub-floor trees (1–5 leaves). Add a grouped case: 16
leaves with fixed balances, its root from the implementation, and
the test that reads the file (`test_golden_vectors_file`) already
covers it — just add the entry and confirm the suite passes.

**Acceptance criteria**

- The new entry's root equals the root the implementation computes
  for those exact balances (generate it, do not invent it).
- `python -m pytest tests/ -q` passes, including
  `test_golden_vectors_file`.

## 3. Add inclusion-proof verification to the Merkle sum tree (Python)

**Files:** `src/bankproof/merkle.py`, `tests/test_bankproof.py`

`MerkleSumTree.inclusion_proof()` returns sibling hashes, but nothing
verifies a proof: a depositor cannot yet check one independently.
Add a `verify_inclusion(account_id, balance, proof)` method (or
equivalent) that recomputes the root from the leaf and the proof and
returns `True` only when it matches `self.root`.

**Acceptance criteria**

- A valid proof for an existing account verifies as `True`.
- A proof with a tampered balance, a tampered sibling hash, or a
  wrong account id verifies as `False`.
- New tests in `tests/test_bankproof.py` cover all three cases.
- The existing 6 tests still pass (`python -m pytest tests/ -q`).

## 4. Add edge-case tests for zero denominators and empty trees (Python)

**Files:** `src/bankproof/ratios.py`, `src/bankproof/merkle.py`,
`tests/test_bankproof.py`

`_ratio` returns `None` when a denominator is 0 or negative, and a
check then fails — but no test proves that. Likewise, an empty
`MerkleSumTree({})` is untested.

**Acceptance criteria**

- New tests cover: RWA of 0, net cash outflows of 0, and required
  stable funding of 0 — each yields verdict `FAIL`, not a crash.
- A test covers `MerkleSumTree({})`: it constructs without error,
  `total` is 0, and `inclusion_proof` returns `None` for any id.
- The existing 6 tests still pass.

## 5. Replace the placeholder Merkle root in the proof-object example

**Files:** `spec/proof-object.example.json`, `spec/balance-sheet.schema.json`

The example's `liabilities_merkle_root` is currently the placeholder
text `"see output of python -m bankproof.demo"`, so the example does
not validate against its own schema (which requires a hex SHA-256
root). Run the demo, put the real root hash in the example, and add a
test that loads the example and checks every field listed as
`required` in the schema is present.

**Acceptance criteria**

- `liabilities_merkle_root` in the example equals the root printed
  by `python -m bankproof.demo` (currently
  `d28d711a4deaa0b0441820353b1493904b03023075a70296d19a52e21b780da9` —
  re-run the demo and use whatever it prints; if the value changes,
  update the README demo output too).
- A new test (e.g. `tests/test_spec.py`, standard library only, no
  new dependencies) loads the example JSON and asserts all schema
  `required` fields are present.
- `python -m pytest tests/ -q` passes.

## 6. Add a CI workflow that runs the tests (GitHub Actions)

**File to create:** `.github/workflows/ci.yml`

There is no CI: nothing checks a PR automatically. Add a workflow
that runs on push and pull requests, on Python 3.10, 3.11, and 3.12,
installing the package and pytest (`pip install -e . pytest`) and
running `python -m pytest tests/ -q`.

**Acceptance criteria**

- The workflow file exists and is valid YAML.
- It triggers on push and pull requests to the default branch.
- It tests Python 3.10, 3.11, and 3.12.
- The workflow run is green on the PR that adds it (check the
  Actions tab).
- Do **not** add a CI badge to the README in this PR — badges are
  added only after the workflow is green.

## 7. Cite the Basel Framework paragraph for every minimum in `ratios.py`

**Files:** `src/bankproof/ratios.py`, `docs/03-basel-iii-mapping.md`

The default minima in `ratios.py` (CET1 4.5%, Tier 1 6%, total
capital 8%, leverage 3%, LCR 100%, NSFR 100%) have no source cited
in the code. Verify each one against the Basel Framework
([bis.org/basel_framework](https://www.bis.org/basel_framework/))
and cite the exact paragraph.

**Acceptance criteria**

- Each of the six minima has a Basel Framework paragraph citation,
  as a code comment in `ratios.py` and in `docs/03-basel-iii-mapping.md`.
- Any figure that does not match the Framework is corrected, with
  the correction noted in the PR description.
- `python -m pytest tests/ -q` still passes (no behavior change
  unless a figure was actually wrong).

## 8. Translate the glossary (or another `docs/` file) into Portuguese

**Files:** `docs/08-glossary.md` → new `docs/08-glossary.pt-BR.md`
(or another `docs/` file of your choice — say which in the issue)

Follow the pattern of [README.pt-BR.md](README.pt-BR.md): a complete
translation living alongside the English file. This is how the
project reaches Brazilian accountants, auditors, and students.

**Acceptance criteria**

- The translation is complete — no English left in the body
  (proper names and Basel terms may stay, with a note).
- The English file links to the translation at the top, and the
  translation links back to the English file.
- Brazilian Portuguese, consistent with the tone of
  `README.pt-BR.md`.
