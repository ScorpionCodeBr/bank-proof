# Examples

- `generate_synthetic_liabilities.py` — generates 12,400
  pseudonymised synthetic accounts summing to exactly
  USD 920,000,000 (deterministic, seed 42). Invented data.
  **Not a real bank.** The generated file is not committed, to
  keep the repository small; the demo regenerates the same
  accounts in memory when the file is absent.
- `../spec/proof-object.example.json` — an example public proof object.
- Run the demo: `python -m bankproof.demo` (from the repo root,
  with `PYTHONPATH=src` or after `pip install -e .`).
