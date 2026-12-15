"""Validate BankProof JSON documents against the schemas in spec/.

Dependency-free (Python >= 3.10 standard library only) so the same
command can run in CI without installing anything:

    python3 spec/validate.py                 # the published example
    python3 spec/validate.py doc.json        # against proof-object schema
    python3 spec/validate.py --schema spec/balance-sheet.schema.json doc.json

This implements the JSON Schema (draft 2020-12) subset the schemas in
this directory actually use, and *rejects* any schema keyword outside
that subset instead of silently ignoring it — a schema that quietly
stops constraining is worse than no schema. Supported: $schema, $id,
title, description, $defs, $ref (local "#/$defs/..." only), type
(single or list), const, enum, required, properties,
additionalProperties (bool or schema), items, pattern, format
("date-time" only), minLength, minimum, maximum, minItems.

Deliberate strictness beyond JSON Schema: ``integer`` accepts only a
JSON integer, not a float with an integral value (``1.0``). Committed
proof-object fields feed the canonical snapshot hash, whose float
formatting is not cross-implementation defined (impl-js/README.md),
so a float amount must fail here rather than hash differently in
another implementation. Booleans are never integers/numbers.
"""
import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

SUPPORTED = {
    "$schema", "$id", "title", "description", "$defs", "$ref", "type",
    "const", "enum", "required", "properties", "additionalProperties",
    "items", "pattern", "format", "minLength", "minimum", "maximum",
    "minItems",
}
TYPES = {"object", "array", "string", "integer", "number", "boolean",
         "null"}


class SchemaError(ValueError):
    """The schema itself uses something this validator cannot check."""


def _type_ok(value, type_name):
    if type_name == "object":
        return isinstance(value, dict)
    if type_name == "array":
        return isinstance(value, list)
    if type_name == "string":
        return isinstance(value, str)
    if type_name == "boolean":
        return isinstance(value, bool)
    if type_name == "null":
        return value is None
    if type_name == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if type_name == "number":
        return (isinstance(value, (int, float))
                and not isinstance(value, bool))
    raise SchemaError(f"unknown type {type_name!r}")


def _resolve(schema, root):
    ref = schema.get("$ref")
    if ref is None:
        return schema
    prefix = "#/$defs/"
    if not ref.startswith(prefix):
        raise SchemaError(f"only local $defs $ref supported, got {ref!r}")
    name = ref[len(prefix):]
    try:
        return root["$defs"][name]
    except KeyError:
        raise SchemaError(f"unresolvable $ref {ref!r}") from None


def validate(instance, schema, root=None, path="$"):
    """Return a list of error strings (empty = valid)."""
    if root is None:
        root = schema
    if not isinstance(schema, dict):
        raise SchemaError(f"schema at {path} is not an object")
    unknown = set(schema) - SUPPORTED
    if unknown:
        raise SchemaError(
            f"unsupported schema keyword(s) at {path}: "
            f"{', '.join(sorted(unknown))}")
    schema = _resolve(schema, root)
    if schema is not root and set(schema) - SUPPORTED:
        raise SchemaError(f"unsupported keyword in $ref target at {path}")
    errors = []
    if "const" in schema and instance != schema["const"]:
        errors.append(f"{path}: {instance!r} != const {schema['const']!r}")
    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{path}: {instance!r} not in {schema['enum']!r}")
    types = schema.get("type")
    if types is not None:
        names = [types] if isinstance(types, str) else types
        for name in names:
            if name not in TYPES:
                raise SchemaError(f"unknown type {name!r} at {path}")
        if not any(_type_ok(instance, name) for name in names):
            errors.append(
                f"{path}: expected {'|'.join(names)}, "
                f"got {type(instance).__name__} {instance!r}")
            return errors  # further keywords would only add noise
    if isinstance(instance, str):
        if "pattern" in schema and not re.search(schema["pattern"],
                                                 instance):
            errors.append(
                f"{path}: {instance!r} does not match "
                f"{schema['pattern']!r}")
        if "minLength" in schema and len(instance) < schema["minLength"]:
            errors.append(f"{path}: shorter than {schema['minLength']}")
        if schema.get("format") == "date-time":
            try:
                datetime.fromisoformat(instance.replace("Z", "+00:00"))
            except ValueError:
                errors.append(f"{path}: {instance!r} is not date-time")
        elif "format" in schema:
            raise SchemaError(f"unsupported format {schema['format']!r}")
    if isinstance(instance, (int, float)) \
            and not isinstance(instance, bool):
        if "minimum" in schema and instance < schema["minimum"]:
            errors.append(f"{path}: {instance} < minimum "
                          f"{schema['minimum']}")
        if "maximum" in schema and instance > schema["maximum"]:
            errors.append(f"{path}: {instance} > maximum "
                          f"{schema['maximum']}")
    if isinstance(instance, list):
        if "minItems" in schema and len(instance) < schema["minItems"]:
            errors.append(f"{path}: fewer than {schema['minItems']} items")
        if "items" in schema:
            for i, item in enumerate(instance):
                errors += validate(item, schema["items"], root,
                                   f"{path}[{i}]")
    if isinstance(instance, dict):
        for field in schema.get("required", []):
            if field not in instance:
                errors.append(f"{path}: missing required field {field!r}")
        props = schema.get("properties", {})
        for key, value in instance.items():
            if key in props:
                errors += validate(value, props[key], root,
                                   f"{path}.{key}")
            elif schema.get("additionalProperties") is False:
                errors.append(f"{path}: additional property {key!r}")
            elif isinstance(schema.get("additionalProperties"), dict):
                errors += validate(value,
                                   schema["additionalProperties"], root,
                                   f"{path}.{key}")
    return errors


def main(argv=None):
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--schema", type=Path,
                        default=here / "proof-object.schema.json")
    parser.add_argument("documents", nargs="*", type=Path,
                        default=[here / "proof-object.example.json"])
    args = parser.parse_args(argv)
    schema = json.loads(args.schema.read_text(encoding="utf-8"))
    status = 0
    for doc_path in args.documents:
        doc = json.loads(doc_path.read_text(encoding="utf-8"))
        try:
            errors = validate(doc, schema)
        except SchemaError as exc:
            print(f"{doc_path}: SCHEMA ERROR: {exc}")
            status = 2
            continue
        if errors:
            status = 1
            print(f"{doc_path}: INVALID against {args.schema.name}")
            for error in errors:
                print(f"  {error}")
        else:
            print(f"{doc_path}: valid against {args.schema.name}")
    return status


if __name__ == "__main__":
    sys.exit(main())
