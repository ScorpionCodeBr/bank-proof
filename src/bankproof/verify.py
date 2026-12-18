"""Standalone proof-object verifier: needs no tree object.

``verify_inclusion(root_hex, total, account_id, balance, proof)``
recomputes the root hash AND the total from the leaf and the proof
alone. It never consults the bank's leaf list: the position of the
leaf is carried by the proof itself, as a direction bit per level
("L" = sibling on the left, "R" = sibling on the right), as the
paper's Definition 4 requires. A proof for an account that is not
in the tree can only pass by a hash collision (or a second
preimage) under the stated assumptions. See docs/04 and paper §5.

``verify_snapshot(proof_object)`` checks a whole proof object:
schema, ``liabilities_total_committed == liabilities_total``,
root/total recomputation from the published leaf list (or from
group roots, in the privacy-total regime), bank signature presence,
chaining with ``previous_snapshot_hash``, archivist receipt and
anchor presence, and ``key_id`` presence. A proof object that
fails any item is FAILED or INCOMPLETE, never PASS.

Signed payload (defined round 268; no earlier synthetic signature
was ever made over a defined payload — fixtures carried a
placeholder): the bank Ed25519 signature covers
``b"bankproof-snapshot-v1:" + bytes.fromhex(canonical_snapshot_hash(obj))``
(domain-separated canonical snapshot hash). ``sign_snapshot`` is
the matching signing helper (test/demo keys only here; production
signing happens in an HSM, docs/11).

Honest limits of THIS verifier version (prototype, Dec 2026):

- Without a supplied key-transparency log (``key_log``), the bank
  signature is checked for presence and well-formed structure only
  (64 bytes, hex) and key revocation is ``not_checked`` — the
  reason strings say so, and a PASS then is not a complete
  verification. With ``key_log`` supplied, the signature is
  Ed25519-verified under the published public key for ``key_id``
  and the key status is judged by
  ``transparency.snapshot_key_status`` (published before the
  snapshot, not revoked, ``key_revocation_checked_at`` fresh
  within the 4h bound); unknown/revoked/not-yet-published/stale
  keys and forged signatures FAIL, fail-closed.
- The supplied key log is trusted as presented: its own
  distribution/anchoring (that this log is the real, current,
  unforked one) is not verified here — that is the monitors' /
  deployment's job (docs/06). Mirror receipt signatures are
  verified separately by ``check_history_status`` with a
  ``MirrorKeyRegistry`` (transparency.py, round 269), not here.
- Root recomputation needs the data: pass ``leaves`` (the
  published leaf list) or ``group_roots`` (the published group
  commitments). Without either, the root is NOT independently
  recomputed and the verdict is capped at INCOMPLETE.
- This verifier proves structure, not meaning: it checks that the
  committed total equals the published total and that the root
  binds the list the bank delivered. It cannot check that the
  bank delivered every account (completeness, Inv. 8).
"""
import hashlib
import json
import math
from datetime import datetime

from .transparency import (
    KeyTransparencyLog,
    ed25519_publickey,
    ed25519_sign,
    ed25519_verify,
    snapshot_key_status,
)
from .merkle import (
    ENCODING_VERSION,
    K_ANONYMITY,
    MerkleSumTree,
    _build_levels,
    _group_count,
    _group_root,
    _leaf_hash,
    _node_hash,
)

HASH_FUNCTION = "SHA-256"

# Fields a proof object must carry (schema check, item (i)).
REQUIRED_FIELDS = (
    "snapshot_id",
    "encoding_version",
    "hash_function",
    "tree_depth",
    "liabilities_merkle_root",
    "liabilities_total_committed",
    "liabilities_total",
    "liabilities_leaf_count",
    "previous_snapshot_hash",
    "timestamp",
    "key_id",
    "snapshot_salt",
    "k_anonymity",
    "privacy_floor_met",
    "coverage",
)

# Fields covered by the canonical snapshot hash — i.e. the hash the
# bank signature covers and the archivist receipt commits to. A
# field that is not in this hash can be altered after publication
# without breaking the chain, so every committed field is listed.
CANONICAL_HASH_FIELDS = (
    "bank",
    "timestamp",
    "currency",
    "assets_total",
    "liabilities_total",
    "equity_total",
    "cet1",
    "tier1",
    "total_capital",
    "rwa",
    "total_exposure",
    "hqla",
    "net_cash_outflows_30d",
    "available_stable_funding",
    "required_stable_funding",
    "liabilities_merkle_root",
    "liabilities_total_committed",
    "liabilities_leaf_count",
    "previous_snapshot_hash",
    "snapshot_id",
    "encoding_version",
    "hash_function",
    "tree_depth",
    "key_id",
    "snapshot_salt",
    "k_anonymity",
    "privacy_floor_met",
    # Round 275: the pilot reconciliation block is committed too —
    # altering unreconciled/suspense/M1 share after publication must
    # break the signature and the chain, not just the report.
    # Optional: objects without it hash exactly as before.
    "reconciliation",
)


def canonical_snapshot_hash(proof_object: dict) -> str:
    """SHA-256 over the canonical JSON of the committed snapshot fields.

    Fixed field set, sorted keys, no whitespace: the same proof
    object always hashes to the same value in any implementation.
    Fields NOT covered (verdict, notes, coverage, receipt, anchor,
    signature) are metadata about the snapshot, not the snapshot.
    Nested committed objects (reconciliation) serialise with sorted
    keys recursively (json sort_keys), integers only by schema.
    """
    canonical = {k: proof_object[k] for k in CANONICAL_HASH_FIELDS
                 if k in proof_object}
    blob = json.dumps(canonical, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()


# Domain separator for the bank signature over a snapshot. The
# signed payload is this prefix + the 32 raw bytes of
# canonical_snapshot_hash(obj); Python and JS must agree byte-for-byte.
SNAPSHOT_SIGNING_DOMAIN = b"bankproof-snapshot-v1:"


def snapshot_signing_payload(proof_object: dict) -> bytes:
    """Exact bytes the bank Ed25519 signature covers (see module docstring)."""
    return SNAPSHOT_SIGNING_DOMAIN + bytes.fromhex(
        canonical_snapshot_hash(proof_object))


def sign_snapshot(proof_object: dict, secret_key: bytes) -> str:
    """Hex Ed25519 bank signature over ``snapshot_signing_payload``.

    Signing helper for tests/demo with synthetic keys; production
    signing happens in an HSM outside this codebase (docs/11).
    """
    if not isinstance(secret_key, (bytes, bytearray)) or len(secret_key) != 32:
        raise ValueError("secret_key must be 32 bytes (test key)")
    secret = bytes(secret_key)
    return ed25519_sign(snapshot_signing_payload(proof_object), secret,
                        ed25519_publickey(secret)).hex()


def _evaluation_time(obj: dict, at):
    """(epoch_seconds, error_detail). ``at`` explicit wins; else derive
    from the snapshot's ISO ``timestamp`` (offset required — a naive
    timestamp has no agreed epoch across implementations)."""
    if at is not None:
        if not isinstance(at, int) or isinstance(at, bool) \
                or not 0 <= at < 2 ** 64:
            return None, ("evaluation time at must be an integer epoch "
                          "timestamp in [0, 2^64)")
        return at, None
    ts = obj.get("timestamp")
    if isinstance(ts, str):
        try:
            parsed = datetime.fromisoformat(ts.replace("Z", "+00:00"))
        except ValueError:
            parsed = None
        if parsed is not None and parsed.tzinfo is not None:
            epoch = int(parsed.timestamp())
            if 0 <= epoch < 2 ** 64:
                return epoch, None
    return None, ("cannot derive evaluation time from snapshot "
                  "timestamp (ISO with UTC offset required); pass at "
                  "explicitly")


def _is_int(v) -> bool:
    # bool is an int subclass in Python; JSON true is not an amount.
    # The JS mirror already rejects booleans via Number.isSafeInteger.
    return isinstance(v, int) and not isinstance(v, bool)


def _is_hex(s, length: int) -> bool:
    return (isinstance(s, str) and len(s) == length
            and all(c in "0123456789abcdefABCDEF" for c in s))


def _normalise_proof(proof):
    """Accept the tuple from MerkleSumTree.inclusion_proof or its JSON form.

    Returns (group_leaf_hashes, group_sum, main_proof) with
    main_proof entries normalised to (direction, hex, sum) | None,
    or None when the proof is malformed.
    """
    if isinstance(proof, dict):
        try:
            group_leaf_hashes = proof["group_leaf_hashes"]
            group_sum = proof["group_sum"]
            main_proof = proof["main_proof"]
        except (KeyError, TypeError):
            return None
    elif isinstance(proof, (tuple, list)) and len(proof) == 3:
        group_leaf_hashes, group_sum, main_proof = proof
    else:
        return None
    if group_leaf_hashes is not None and not isinstance(group_leaf_hashes, list):
        return None
    if group_sum is not None and not _is_int(group_sum):
        return None
    if not isinstance(main_proof, list):
        return None
    normalised: list[tuple[str, str, int] | None] = []
    for entry in main_proof:
        if entry is None:
            normalised.append(None)
            continue
        if isinstance(entry, dict):
            try:
                entry = (entry["direction"], entry["sibling_hash"],
                         entry["sibling_sum"])
            except (KeyError, TypeError):
                return None
        if (not isinstance(entry, (tuple, list)) or len(entry) != 3
                or entry[0] not in ("L", "R")
                or not isinstance(entry[1], str)
                or not _is_int(entry[2])):
            return None
        normalised.append((entry[0], entry[1], entry[2]))
    return (group_leaf_hashes, group_sum, normalised)


def verify_inclusion(root_hex: str, total: int, account_id: bytes,
                     balance: int, proof, *,
                     leaf_count: int | None = None) -> bool:
    """True iff the leaf (account_id, balance) + proof recompute (root, total).

    ``account_id`` is the canonical 16-byte id (see
    ``merkle.derive_account_id``). ``proof`` is the two-part proof
    from ``MerkleSumTree.inclusion_proof`` — ``(group_leaf_hashes,
    group_sum, main_proof)`` — or its JSON dict form. ``leaf_count``
    is optional: a proof with more levels than
    ``ceil(log2(leaf_count)) + 1`` is rejected. Malformed input
    returns False, never raises.
    """
    try:
        if not _is_hex(root_hex, 64):
            return False
        if not isinstance(account_id, (bytes, bytearray)) or len(account_id) != 16:
            return False
        if not isinstance(balance, int) or isinstance(balance, bool):
            return False
        if not 0 <= balance < 2**64:
            return False
        if not isinstance(total, int) or isinstance(total, bool):
            return False
        if not 0 <= total < 2**64:
            return False
        if leaf_count is not None:
            if (not isinstance(leaf_count, int) or isinstance(leaf_count, bool)
                    or leaf_count < 1):
                return False
        norm = _normalise_proof(proof)
        if norm is None:
            return False
        group_leaf_hashes, group_sum, main_proof = norm
        if leaf_count is not None:
            max_depth = math.ceil(math.log2(leaf_count)) + 1 if leaf_count > 1 else 1
            if len(main_proof) > max_depth:
                return False
            if (leaf_count >= K_ANONYMITY) != (group_leaf_hashes is not None):
                return False  # grouped/plain shape contradicts leaf_count

        h = _leaf_hash(bytes(account_id), balance)
        if group_leaf_hashes is not None:
            # Stage 1 grouped proof: (a) group membership, (b) group to root.
            # The group sum is ASSERTED, not derived from the hidden
            # leaf balances, so it must at least cover the one balance
            # this verifier knows: group_sum < balance is the grouped
            # form of negative-balance cancellation (a bank could
            # commit a total smaller than this depositor alone and
            # the proof still recomputed the root; found 2026-12-17).
            # Group shape is format v1: 16..31 leaves, no duplicates
            # (a duplicated hash inflates apparent k-anonymity).
            if group_sum is None or not _is_int(group_sum) \
                    or group_sum < balance or group_sum >= 2**64:
                return False
            if not K_ANONYMITY <= len(group_leaf_hashes) <= 2 * K_ANONYMITY - 1:
                return False
            leaf_hexes = []
            for hex_hash in group_leaf_hashes:
                if not _is_hex(hex_hash, 64):
                    return False
                leaf_hexes.append(bytes.fromhex(hex_hash))
            if len(set(leaf_hexes)) != len(leaf_hexes):
                return False
            if h not in leaf_hexes:
                return False
            h = _group_root(leaf_hexes, group_sum)
            s = group_sum
        else:
            # Sub-floor plain proof: leaf level straight to the root.
            if group_sum is not None:
                return False
            s = balance

        for entry in main_proof:
            if entry is None:
                continue  # promoted level: no sibling, hash and sum unchanged
            direction, sib_hex, sib_sum = entry
            if not _is_hex(sib_hex, 64):
                return False
            if not _is_int(sib_sum) or sib_sum < 0:
                return False
            sh = bytes.fromhex(sib_hex)
            if direction == "R":  # sibling on the right: we are the left child
                h = _node_hash(h, s, sh, sib_sum)
            else:  # sibling on the left: we are the right child
                h = _node_hash(sh, sib_sum, h, s)
            s += sib_sum
        return h.hex() == root_hex.lower() and s == total
    except (ValueError, TypeError, AttributeError):
        return False


def verify_snapshot(proof_object: dict, *, leaves: dict[str, int] | None = None,
                    group_roots: list | None = None,
                    key_log: KeyTransparencyLog | None = None,
                    at: int | None = None) -> dict:
    """Verify a proof object without needing the tree object.

    ``leaves`` is the published leaf list (account ref -> balance);
    ``group_roots`` is the published list of group commitments
    (``(hash_hex, sum)`` pairs or ``{"hash": ..., "sum": ...}``
    dicts) in the privacy-total regime. At most one of them is
    needed to recompute the root; with neither, the root is not
    independently recomputed and the verdict is INCOMPLETE.

    ``key_log`` is the key-transparency log
    (``transparency.KeyTransparencyLog``). When supplied, the bank
    signature is cryptographically Ed25519-verified under the
    published public key for ``key_id`` over
    ``snapshot_signing_payload(obj)`` and the key status is judged
    by ``snapshot_key_status`` at evaluation time ``at`` (epoch
    seconds; default: derived from the snapshot ``timestamp``).
    Unknown/revoked/not-yet-published/rotation-overdue keys, a
    missing/stale/future ``key_revocation_checked_at`` and forged
    signatures all FAIL (fail-closed, never raise). When ``key_log``
    is not supplied, signature/revocation are not checked and the
    checks/limitations say so honestly (backward compatible).

    Returns ``{"verdict": "PASS"|"FAILED"|"INCOMPLETE",
    "snapshot_id": ..., "checks": {name: {"status", "detail"}},
    "failures": [...], "limitations": [...]}``. Verdict rules: any check that positively
    fails -> FAILED; any required check that cannot be performed
    (missing field, missing data, missing receipt/anchor/signature)
    -> INCOMPLETE; otherwise PASS. "limitations" lists what this
    call did not verify, so a PASS is never mistaken for a complete
    verification.
    """
    checks: dict[str, dict[str, str]] = {}
    failures: list[str] = []

    def record(name: str, status: str, detail: str) -> None:
        checks[name] = {"status": status, "detail": detail}
        if status == "fail":
            failures.append(f"{name}: {detail}")

    obj = proof_object if isinstance(proof_object, dict) else {}
    snapshot_id = obj.get("snapshot_id") if isinstance(obj.get("snapshot_id"), str) else None

    # (i) Schema: all required fields present and well-typed.
    missing = [f for f in REQUIRED_FIELDS if f not in obj]
    mistyped = []
    if not missing:
        if not isinstance(obj["snapshot_id"], str) or not obj["snapshot_id"]:
            mistyped.append("snapshot_id")
        if not _is_int(obj["encoding_version"]):
            mistyped.append("encoding_version")
        if not isinstance(obj["hash_function"], str):
            mistyped.append("hash_function")
        if not _is_int(obj["tree_depth"]) or obj["tree_depth"] < 0:
            mistyped.append("tree_depth")
        if not _is_hex(obj["liabilities_merkle_root"], 64):
            mistyped.append("liabilities_merkle_root")
        for f in ("liabilities_total_committed", "liabilities_total",
                  "liabilities_leaf_count"):
            if not _is_int(obj[f]) or obj[f] < 0:
                mistyped.append(f)
        if not _is_hex(obj["previous_snapshot_hash"], 64):
            mistyped.append("previous_snapshot_hash")
        ts = obj["timestamp"]
        try:
            parsed_ts = datetime.fromisoformat(
                ts.replace("Z", "+00:00")) if isinstance(ts, str) else None
        except ValueError:
            parsed_ts = None
        if parsed_ts is None or parsed_ts.tzinfo is None:
            mistyped.append("timestamp")
        if not isinstance(obj["key_id"], str) or not obj["key_id"]:
            mistyped.append("key_id")
        if not _is_hex(obj["snapshot_salt"], 64):
            mistyped.append("snapshot_salt")
        if not _is_int(obj["k_anonymity"]) or obj["k_anonymity"] < 0:
            mistyped.append("k_anonymity")
        if not isinstance(obj["privacy_floor_met"], bool):
            mistyped.append("privacy_floor_met")
        cov = obj["coverage"]
        if (not isinstance(cov, dict)
                or not _is_int(cov.get("coverage_count"))
                or cov.get("coverage_count", -1) < 0
                or not _is_int(cov.get("coverage_value"))
                or cov.get("coverage_value", -1) < 0):
            mistyped.append("coverage")
    if missing:
        record("schema", "incomplete",
               f"missing required fields: {', '.join(missing)}")
    elif mistyped:
        record("schema", "incomplete",
               f"malformed fields: {', '.join(mistyped)}")
    else:
        record("schema", "pass", "all required fields present and well-typed")

    schema_ok = checks["schema"]["status"] == "pass"

    # (ii) Committed total equals published total.
    if schema_ok:
        if obj["liabilities_total_committed"] == obj["liabilities_total"]:
            record("totals", "pass",
                   "liabilities_total_committed == liabilities_total")
        else:
            record("totals", "fail",
                   "liabilities_total_committed != liabilities_total")

    # (ii-bis) Balance-sheet identity (Invariant 1): A = L + E.
    # Without it an object whose own numbers do not add up could
    # still PASS on the strength of the liabilities tree alone.
    if schema_ok:
        assets, equity = obj.get("assets_total"), obj.get("equity_total")
        if not _is_int(assets) or assets < 0 or not _is_int(equity):
            record("balance_sheet_identity", "incomplete",
                   "assets_total/equity_total missing or malformed: "
                   "the A = L + E identity cannot be checked")
        elif assets != obj["liabilities_total"] + equity:
            record("balance_sheet_identity", "fail",
                   "assets_total != liabilities_total + equity_total "
                   f"({assets} != {obj['liabilities_total']} + {equity})")
        else:
            record("balance_sheet_identity", "pass",
                   "assets_total == liabilities_total + equity_total")

    # Hash function and encoding version must be ones this verifier knows.
    if schema_ok:
        if obj["hash_function"] == HASH_FUNCTION:
            record("hash_function", "pass", "SHA-256")
        else:
            record("hash_function", "incomplete",
                   f"unsupported hash function: {obj['hash_function']!r}")
        if obj["encoding_version"] == ENCODING_VERSION:
            record("encoding_version", "pass",
                   f"canonical encoding v{ENCODING_VERSION}")
        else:
            record("encoding_version", "incomplete",
                   f"unsupported encoding_version: {obj['encoding_version']!r}")

    # Privacy floor: k_anonymity must be min(leaf_count, 16) and the
    # flag must agree with it.
    if schema_ok:
        n = obj["liabilities_leaf_count"]
        expected_k = min(n, K_ANONYMITY)
        expected_floor = n >= K_ANONYMITY
        if obj["k_anonymity"] != expected_k:
            record("privacy_floor", "fail",
                   f"k_anonymity {obj['k_anonymity']} != min(leaf_count, 16) "
                   f"= {expected_k}")
        elif obj["privacy_floor_met"] != expected_floor:
            record("privacy_floor", "fail",
                   "privacy_floor_met contradicts leaf count "
                   f"(n={n}, k_anonymity={expected_k})")
        elif expected_floor:
            record("privacy_floor", "pass",
                   f"k-anonymity floor met (K={expected_k})")
        else:
            record("privacy_floor", "pass",
                   f"floor not reached (n={n} < 16); "
                   "K_FLOOR_NOT_REACHED is published honestly")

    # Coverage claims cannot exceed what was committed: coverage is
    # unsigned metadata, so an unbounded value lets a publisher claim
    # more depositors checked (or more value) than the tree contains.
    if schema_ok:
        cov = obj["coverage"]
        if cov["coverage_count"] > obj["liabilities_leaf_count"] \
                or cov["coverage_value"] > obj["liabilities_total_committed"]:
            record("coverage", "fail",
                   "coverage_count/coverage_value exceed the committed "
                   "leaf count / liabilities total")
        else:
            record("coverage", "pass",
                   "coverage within committed leaf count and total "
                   "(unsigned metadata; not proof anyone checked)")

    # (iii) Root and total by recomputation from the published data.
    if schema_ok and obj.get("hash_function") == HASH_FUNCTION \
            and obj.get("encoding_version") == ENCODING_VERSION:
        recomputed = None
        if leaves is not None:
            try:
                salt = bytes.fromhex(obj["snapshot_salt"])
                tree = MerkleSumTree(leaves, snapshot_salt=salt)
                recomputed = (tree.root_hex, tree.total, tree.tree_depth,
                              tree.k_anonymity, tree.privacy_floor_met,
                              len(leaves))
            except (ValueError, TypeError) as exc:
                record("root_recomputation", "fail",
                       f"leaf list does not build a valid tree: {exc}")
        elif group_roots is not None:
            try:
                # Strict types: int("123")/int(True) coercion and an
                # unreconciled group count let one group root stand
                # for a million claimed leaves (found 2026-12-17).
                # O(1) count, never the partition list: the leaf
                # count is declared by the untrusted object, and
                # materialising it OOM-killed the verifier on a
                # 10**12-leaf claim (round 327).
                expected_groups = _group_count(
                    obj["liabilities_leaf_count"])
                if expected_groups == 0:
                    raise ValueError("group_roots supplied for a sub-floor "
                                     "leaf count")
                if not isinstance(group_roots, (list, tuple)) \
                        or len(group_roots) != expected_groups:
                    raise ValueError(
                        f"group_roots count != {expected_groups} groups "
                        "required by liabilities_leaf_count")
                nodes = []
                for entry in group_roots:
                    if isinstance(entry, dict):
                        h_hex, g_sum = entry["hash"], entry["sum"]
                    else:
                        h_hex, g_sum = entry[0], entry[1]
                    if not _is_hex(h_hex, 64) or not _is_int(g_sum) \
                            or not 0 <= g_sum < 2**64:
                        raise ValueError("group root hash/sum malformed")
                    nodes.append((bytes.fromhex(h_hex), g_sum))
                if len({h for h, _ in nodes}) != len(nodes):
                    raise ValueError("duplicate group roots")
                levels = _build_levels(nodes)
                if not levels:
                    record("root_recomputation", "fail",
                           "empty group_roots cannot recompute a root")
                else:
                    root, total = levels[-1][0]
                    recomputed = (root.hex(), total, len(levels) - 1, None, None, None)
            except (ValueError, TypeError, KeyError) as exc:
                record("root_recomputation", "fail",
                       f"group_roots malformed: {exc}")
        if recomputed is not None and "root_recomputation" not in checks:
            root_hex, total, depth, k_an, floor, leaf_n = recomputed
            problems = []
            if root_hex != obj["liabilities_merkle_root"].lower():
                problems.append("root mismatch")
            if total != obj["liabilities_total_committed"]:
                problems.append("total mismatch")
            if depth != obj["tree_depth"]:
                problems.append(
                    f"tree_depth mismatch (recomputed {depth})")
            if k_an is not None and k_an != obj["k_anonymity"]:
                problems.append(f"k_anonymity mismatch (recomputed {k_an})")
            if floor is not None and floor != obj["privacy_floor_met"]:
                problems.append("privacy_floor_met mismatch")
            if leaf_n is not None and leaf_n != obj["liabilities_leaf_count"]:
                problems.append(
                    f"liabilities_leaf_count mismatch (list has {leaf_n})")
            if problems:
                record("root_recomputation", "fail", "; ".join(problems))
            else:
                record("root_recomputation", "pass",
                       "root, total, tree_depth and floor recomputed "
                       "from the published data and match")
        elif "root_recomputation" not in checks:
            record("root_recomputation", "skipped",
                   "no leaf list or group roots supplied: the root was "
                   "NOT independently recomputed")
    else:
        record("root_recomputation", "skipped",
               "schema/hash/encoding check did not pass; root not recomputed")

    # Key status, when a key log is supplied: judged by
    # snapshot_key_status (reuse, no forked logic). Computed here
    # because the signature check needs the published key; recorded
    # under (vii) below. Any non-OK status FAILS (unknown key
    # included): with a log supplied, "cannot tell" is not a pass.
    key_entry = None
    key_status = None  # (status, detail) | ("FAIL", detail)
    eval_at = None
    if key_log is not None:
        eval_at, at_error = _evaluation_time(obj, at)
        if at_error is not None:
            key_status = ("FAIL", at_error)
        else:
            try:
                status, detail = snapshot_key_status(obj, key_log, eval_at)
                keys = getattr(key_log, "keys", None)
                if isinstance(keys, dict) and isinstance(obj.get("key_id"), str):
                    entry = keys.get(obj["key_id"])
                    if isinstance(entry, dict):
                        key_entry = entry
                key_status = (status, detail)
            except Exception as exc:  # malformed log: fail closed
                key_status = ("FAIL",
                              f"key log could not be consulted: {exc}")

    # (iv) Bank signature. Without a key log: presence and structure
    # only, stated honestly. With one: Ed25519 verification under the
    # published public key over snapshot_signing_payload(obj).
    sig = obj.get("bank_signature")
    if sig is None:
        record("bank_signature", "incomplete", "no bank signature present")
    elif not _is_hex(sig, 128):
        record("bank_signature", "fail",
               "bank_signature malformed (expected 64 bytes, hex)")
    elif key_log is None:
        # A well-formed 64-byte string is not a signature: without a
        # key log this required check cannot be performed, so the
        # verdict is capped at INCOMPLETE (conformance rule 3). An
        # all-zero "signature" previously reached PASS (2026-12-17).
        record("bank_signature", "incomplete",
               "signature present and well-formed (64 bytes, hex) but "
               "NOT cryptographically verified because no key log was "
               "supplied; supply a key log to verify it under the "
               "published key for key_id")
    elif key_entry is None or not _is_hex(key_entry.get("public_key"), 64):
        record("bank_signature", "fail",
               f"cannot verify signature: key_id {obj.get('key_id')} is "
               "not in the supplied key log with a well-formed public key")
    else:
        try:
            verified = ed25519_verify(
                bytes.fromhex(sig), snapshot_signing_payload(obj),
                bytes.fromhex(key_entry["public_key"]))
        except Exception:
            verified = False
        if verified:
            record("bank_signature", "pass",
                   "Ed25519 signature cryptographically verified under "
                   f"key_id {obj.get('key_id')} over the "
                   "bankproof-snapshot-v1 payload (canonical snapshot hash)")
        else:
            record("bank_signature", "fail",
                   "Ed25519 signature does not verify under the published "
                   f"public key for key_id {obj.get('key_id')} over the "
                   "bankproof-snapshot-v1 payload (canonical snapshot hash)")

    # (v) Chaining: format of previous_snapshot_hash (continuity
    # across snapshots cannot be checked from a single object).
    if schema_ok:
        record("previous_snapshot_hash", "pass",
               "well-formed 64-hex hash (genesis is all zeros); chain "
               "continuity is checked across snapshots, not from one object")

    # (vi) Archivist receipt and anchor: presence and minimal structure.
    receipt = obj.get("archivist_receipt")
    if receipt is None:
        record("archivist_receipt", "incomplete",
               "no archivist receipt present")
    elif not isinstance(receipt, dict) or "snapshot_hash" not in receipt \
            or "observed_at" not in receipt:
        record("archivist_receipt", "fail",
               "archivist receipt malformed (needs snapshot_hash, observed_at)")
    elif receipt["snapshot_hash"] != canonical_snapshot_hash(obj):
        record("archivist_receipt", "fail",
               "receipt snapshot_hash does not match the canonical "
               "snapshot hash")
    else:
        record("archivist_receipt", "pass",
               "receipt present and bound to the canonical snapshot hash")

    anchor = obj.get("anchor")
    if anchor is None:
        record("anchor", "incomplete", "no anchor present")
    elif not isinstance(anchor, dict) or "method" not in anchor \
            or "anchored_at" not in anchor:
        record("anchor", "fail",
               "anchor malformed (needs method, anchored_at)")
    elif "snapshot_hash" not in anchor:
        # An anchor that does not name what it anchors can be replayed
        # onto any snapshot; presence alone proved nothing.
        record("anchor", "incomplete",
               "anchor is not bound to this snapshot (no snapshot_hash); "
               "an unbound anchor cannot be checked")
    elif anchor["snapshot_hash"] != canonical_snapshot_hash(obj):
        record("anchor", "fail",
               "anchor snapshot_hash does not match the canonical "
               "snapshot hash")
    else:
        record("anchor", "pass",
               f"anchor bound to the canonical snapshot hash "
               f"(method {anchor['method']!r}; the external ledger "
               "entry itself is checked deployment-side)")

    # (vii) key_id present; revocation judged against the supplied
    # key log, or honestly not_checked when none was supplied.
    if schema_ok:
        record("key_id", "pass", f"key_id {obj['key_id']!r} present")
        if key_log is None:
            record("key_revocation", "not_checked",
                   "no key log supplied, so key revocation was not "
                   "checked; this check does not affect the verdict")
        elif key_status is not None and key_status[0] == "OK":
            record("key_revocation", "pass",
                   f"key status OK at evaluation time {eval_at}: "
                   f"{key_status[1]}")
        else:
            detail = key_status[1] if key_status else "key status unknown"
            when = (f" at evaluation time {eval_at}"
                    if eval_at is not None else "")
            record("key_revocation", "fail",
                   f"key status check failed{when}: {detail}")
    elif key_log is not None:
        # Schema failed (e.g. no usable key_id): with a log supplied
        # the key axis fails closed instead of silently vanishing.
        record("key_revocation", "fail",
               "key status cannot be judged: snapshot schema did not pass")

    # Verdict: any fail -> FAILED; any incomplete/skipped required
    # check -> INCOMPLETE; otherwise PASS. Checks this verifier
    # version cannot perform at all are listed as limitations.
    statuses = {c["status"] for c in checks.values()}
    if "fail" in statuses:
        verdict = "FAILED"
    elif "incomplete" in statuses or "skipped" in statuses:
        verdict = "INCOMPLETE"
    else:
        verdict = "PASS"
    if key_log is None:
        limitations = [
            "bank signature is checked for presence and structure only, "
            "not cryptographically verified, because no key log was "
            "supplied",
            "key revocation is not checked, because no key log was "
            "supplied",
            "chain continuity is checked across snapshots, not from a "
            "single proof object",
        ]
    else:
        limitations = [
            "the supplied key log is trusted as presented; its own "
            "distribution/anchoring (that it is the real, current, "
            "unforked log) is not verified here",
            "mirror receipt signatures are verified separately by "
            "check_history_status with a mirror key registry, "
            "not by this verifier",
            "chain continuity is checked across snapshots, not from a "
            "single proof object",
        ]
    return {"verdict": verdict, "snapshot_id": snapshot_id,
            "checks": checks, "failures": failures,
            "limitations": limitations}
