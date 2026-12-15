"""Format v1 freeze-check (round 278).

spec/FORMAT-V1.md is the registry; this suite fails on drift between
the registry, the schema, the Python verifier and the JS mirror, so
a format change can never land silently. See FORMAT-V1.md for the
versioning rules these tests enforce.
"""

import json
import re
from pathlib import Path

from bankproof.merkle import ENCODING_VERSION
from bankproof.verify import CANONICAL_HASH_FIELDS, REQUIRED_FIELDS, verify_snapshot

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "spec/proof-object.schema.json").read_text())
REGISTRY = (ROOT / "spec/FORMAT-V1.md").read_text()

# The only optional top-level fields in v1 (FORMAT-V1.md). Adding one
# is a format change: update schema, registry and this set together.
OPTIONAL_FIELDS = {
    "anchor", "archivist_receipt", "bank_signature",
    "example_inclusion_proof", "key_revocation_checked_at", "notes",
    "reconciliation", "verdict",
}
# The only optional *committed* block (rule 4 precedent).
OPTIONAL_COMMITTED = {"reconciliation"}


def test_encoding_and_hash_constants_frozen():
    assert ENCODING_VERSION == 1
    assert SCHEMA["properties"]["encoding_version"] == {"const": 1}
    assert SCHEMA["properties"]["hash_function"] == {"const": "SHA-256"}
    assert SCHEMA["additionalProperties"] is False


def test_schema_required_is_exactly_verifier_fields():
    expected = (set(REQUIRED_FIELDS) | set(CANONICAL_HASH_FIELDS)) \
        - OPTIONAL_COMMITTED
    assert set(SCHEMA["required"]) == expected


def test_schema_properties_are_required_plus_registered_optional():
    assert set(SCHEMA["properties"]) == set(SCHEMA["required"]) | OPTIONAL_FIELDS
    # Optional fields really are optional in the schema.
    assert not (OPTIONAL_FIELDS & set(SCHEMA["required"]))


def test_only_reconciliation_is_optional_and_committed():
    assert OPTIONAL_FIELDS & set(CANONICAL_HASH_FIELDS) == OPTIONAL_COMMITTED
    block = SCHEMA["properties"]["reconciliation"]
    assert block["additionalProperties"] is False


def test_js_canonical_fields_match_python():
    js = (ROOT / "impl-js/bankproof.mjs").read_text()
    m = re.search(r"CANONICAL_HASH_FIELDS = \[(.*?)\];", js, re.S)
    assert m, "CANONICAL_HASH_FIELDS not found in impl-js/bankproof.mjs"
    js_fields = re.findall(r'"([a-z0-9_]+)"', m.group(1))
    assert js_fields == list(CANONICAL_HASH_FIELDS)


def test_every_format_identifier_is_registered_and_vice_versa():
    in_code = set()
    for base in ("src", "impl-js"):
        for path in (ROOT / base).rglob("*"):
            if path.suffix in (".py", ".mjs") and "__pycache__" not in str(path):
                in_code |= set(re.findall(
                    r"bankproof-[a-z0-9-]+-v\d+", path.read_text()))
    in_registry = set(re.findall(r"bankproof-[a-z0-9-]+-v\d+", REGISTRY))
    assert in_code == in_registry, (
        f"unregistered in code: {sorted(in_code - in_registry)}; "
        f"registered but absent from code: {sorted(in_registry - in_code)}")


def test_unknown_encoding_version_never_passes():
    example = json.loads((ROOT / "spec/proof-object.example.json").read_text())
    for bad in (0, 2, 99):
        obj = dict(example, encoding_version=bad)
        result = verify_snapshot(obj)
        verdict = result["verdict"] if isinstance(result, dict) else result.verdict
        assert verdict != "PASS", f"encoding_version={bad} must not PASS"
