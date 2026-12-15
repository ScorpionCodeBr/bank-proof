"""Regenerate impl-js/pilot-crosscheck.json from the Python pilot.

    PYTHONPATH=src python3 impl-js/generate_pilot_vectors.py

Deterministic (fixed seed): re-running must be a byte-identical
no-op unless the pilot/canonical-hash format deliberately changes.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from bankproof.pilot import run_and_export  # noqa: E402

out = Path(__file__).with_name("pilot-crosscheck.json")
out.write_text(json.dumps(run_and_export(), sort_keys=True,
                          separators=(",", ":")) + "\n")
print(f"wrote {out}")
