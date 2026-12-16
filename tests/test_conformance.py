"""Conformance kit drift tripwire (docs/25, v1.0)."""
import hashlib
import json
from pathlib import Path

from bankproof.cli import verify_payload
from bankproof.verify import canonical_snapshot_hash

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "spec" / "conformance-vectors.json"


def _manifest():
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def test_manifest_shape():
    m = _manifest()
    assert m["format"] == "bankproof-conformance-v1"
    assert m["encoding_version"] == 1
    assert m["hash_function"] == "SHA-256"
    assert len(m["artefacts"]) >= 5
    assert m["conformance_rules"]


def test_pinned_artefacts_match_hashes():
    for artefact in _manifest()["artefacts"]:
        data = (ROOT / artefact["path"]).read_bytes()
        assert hashlib.sha256(data).hexdigest() == artefact["sha256"], \
            f"conformance artefact drifted: {artefact['path']}"


def test_example_canonical_hash_and_verdict():
    entry = next(a for a in _manifest()["artefacts"]
                 if a["path"] == "spec/proof-object.example.json")
    obj = json.loads((ROOT / entry["path"]).read_text(encoding="utf-8"))
    assert canonical_snapshot_hash(obj) == \
        entry["canonical_snapshot_hash"]
    assert verify_payload(obj)["verdict"] == entry["expected_verdict"]
    assert entry["expected_verdict"] != "PASS"


def test_docs25_states_rules_and_limits():
    text = (ROOT / "docs" / "25-conformance.md").read_text(
        encoding="utf-8")
    for marker in ("conformance-vectors.json", "INCOMPLETE",
                   "never PASS", "post-v1.0", "not sent"):
        assert marker in text, f"docs/25 missing: {marker!r}"
