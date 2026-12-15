"""Schemas in spec/ actually constrain: example passes, mutations fail."""
import copy
import importlib.util
import json
from pathlib import Path

import pytest

SPEC = Path(__file__).resolve().parent.parent / "spec"
_spec = importlib.util.spec_from_file_location("spec_validate",
                                               SPEC / "validate.py")
validate_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(validate_mod)

EXAMPLE = json.loads((SPEC / "proof-object.example.json").read_text())
PROOF_SCHEMA = json.loads((SPEC / "proof-object.schema.json").read_text())
BALANCE_SCHEMA = json.loads(
    (SPEC / "balance-sheet.schema.json").read_text())


def errors(doc, schema=PROOF_SCHEMA):
    return validate_mod.validate(doc, schema)


def mutated(**changes):
    doc = copy.deepcopy(EXAMPLE)
    for key, value in changes.items():
        if value is ...:
            doc.pop(key, None)
        else:
            doc[key] = value
    return doc


def test_example_valid_against_both_schemas():
    assert errors(EXAMPLE) == []
    assert errors(EXAMPLE, BALANCE_SCHEMA) == []


@pytest.mark.parametrize("doc", [
    mutated(snapshot_id=...),                 # missing required field
    mutated(liabilities_leaf_count=-1),       # negative count
    mutated(liabilities_leaf_count=True),     # bool is not an integer
    mutated(assets_total=1.0),                # float amount (hash-unsafe)
    mutated(liabilities_merkle_root="xyz"),   # not hex64
    mutated(currency="usd"),                  # not ISO uppercase
    mutated(encoding_version=2),              # unknown encoding
    mutated(hash_function="MD5"),             # unknown hash
    mutated(k_anonymity=17),                  # above the K=16 floor cap
    mutated(extra_committed_field=1),         # silent extension
    mutated(timestamp="not-a-date"),
    mutated(coverage={"coverage_count": 0}),  # missing coverage_value
    mutated(bank_signature="abcd"),           # not 64-byte hex
])
def test_mutations_are_invalid(doc):
    assert errors(doc) != []


def test_distressed_bank_is_representable():
    doc = mutated(equity_total=-5, cet1=-5, tier1=-4, total_capital=-3)
    assert errors(doc) == []


def test_inclusion_proof_mutations_are_invalid():
    doc = copy.deepcopy(EXAMPLE)
    doc["example_inclusion_proof"]["main_proof"][0]["direction"] = "X"
    assert errors(doc) != []
    doc = copy.deepcopy(EXAMPLE)
    doc["example_inclusion_proof"]["group_leaf_hashes"][0] = "00"
    assert errors(doc) != []


def test_unsupported_schema_keyword_is_rejected_not_ignored():
    with pytest.raises(validate_mod.SchemaError):
        validate_mod.validate({}, {"type": "object",
                                   "patternProperties": {}})
