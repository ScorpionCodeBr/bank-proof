# Machine-readable schemas

- `proof-object.schema.json` — the full proof object (encoding v1):
  the fields `src/bankproof/verify.py` requires
  (`REQUIRED_FIELDS` + `CANONICAL_HASH_FIELDS`), plus optional
  signature/receipt/anchor, example inclusion proof, verdict and
  notes. Top-level `additionalProperties: false`: a new committed
  field needs a format version bump, not silent extension.
- `balance-sheet.schema.json` — balance-sheet subset view of the same
  object (additional properties allowed, since a proof object
  carries more than the balance sheet).
- `proof-object.example.json` — published synthetic example; must
  validate against both schemas.
- `FORMAT-V1.md` — the v1 freeze registry (round 278): every
  format identifier, the committed/optional field sets, and the
  versioning rules. Enforced by `tests/test_format_freeze.py`.
- `validate.py` — dependency-free validator (Python ≥ 3.10 stdlib
  only) for the JSON Schema subset these schemas use. It rejects
  schema keywords outside that subset instead of ignoring them, and
  rejects float amounts (`1.0` is not an integer here): committed
  fields feed the canonical snapshot hash, whose float formatting is
  not cross-implementation defined (see `../impl-js/README.md`).
  Capital fields may be negative — the schema must be able to
  represent a distressed bank.

## Run

```sh
python3 spec/validate.py
python3 spec/validate.py --schema spec/balance-sheet.schema.json \
    spec/proof-object.example.json
python3 -m pytest tests/test_schemas.py   # where pytest is available
```

Wiring this into CI is a v0.2 item; the command above is the whole
CI step (no dependencies to install).
