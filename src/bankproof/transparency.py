"""Transparency log + archivist + daily anchor (R5, v0.2 reference).

Reference implementation, not production. No network, no real keys,
no real bank data: the log lives in memory, the signing key is a
test key held in memory, and anchoring to a public ledger is an
injected callable (live operation is a v0.3 deployment decision).

Design (Council phase 2, C4 consensus, item 10 — R5):

* Append-only log on the Certificate Transparency model
  (RFC 6962/9162, Trillian): hash-chained entries, a signed tree
  head (STH) per snapshot ``{tree_size, timestamp, root_hash,
  signature}``, consistency proofs between STHs, inclusion proofs
  for entries, and independent monitors (>= 2, run by parties
  distinct from the bank and the log operator) that publish the
  result of every comparison, including "no divergence".
* The archivist is a role distinct from bank, auditor and log
  operator. One institution holds at most two roles, with a public
  declaration of the conflict; bank != archivist, always.
* Correction is by supersession (``supersedes`` + mandatory
  ``correction_reason``); the old entry is preserved and marked
  SUPERSEDED. In-place editing is a log FAIL.
* The dashboard reads from the log / archivist, never from the
  bank's server (docs/06, section 4).
* Key transparency: 2-of-2 publication (bank + auditor) per
  snapshot; 90-day rotation with a calendar published in the log;
  revocation 1-of-2 within <= 4h in the key transparency log; the
  proof object carries ``key_id``, ``key_revocation_checked_at``
  and ``signatures[]``; a snapshot without ``key_id`` or with a
  revoked key is INCOMPLETE.
* ``bankproof lint`` runs before publication: the archivist
  refuses snapshots that fail lint, and the refusal is a public
  log event. Lint and publication-FAILED coexist (C4 consensus
  section 2.5): lint bars a snapshot that is inconsistent by
  error; a snapshot that passes lint but fails on ratios is
  published with verdict FAIL and the ratio named. Lint never
  suppresses a FAIL verdict.
* Anchor (fused formulation, C4 consensus section 2.2): the
  primary anchor of application is the supervisor mirror
  (BCB/DASFN, signed receipt); the anchor of independence is the
  public ledger (OpenTimestamps/Bitcoin) or an independent
  archivist. A supervisor mirror counts as an *observer*, never
  as *independent*. A snapshot is valid only if its hash was
  observed by >= 1 mirror independent of the supervisor AND of
  the guarantee-fund governor within 24h; "observed" = the mirror
  holds an identical-hash copy and issued a signed receipt with a
  timestamp. Without a verified secondary anchor the snapshot is
  INCOMPLETE, not PASS (``history_status = UNVERIFIED``).
* The inclusion endpoint (R9, item 12) is hosted by the
  archivist, never by the bank: a proof that verifies against the
  app's root but not against the log's root is a proof against a
  different commitment and is worthless. The dispute mechanics
  themselves are specified by the economics counsellor in
  docs/07; this module carries only the endpoint interface and
  the dispute-status record (Open / Answered / Upheld /
  Dismissed).

PENDING — supervision precedence (D12/D13): whether the
supervisor sees the snapshot before the market, or both see it
at the same time, is in tiebreak C5 x C7 — pending a tiebreak
round, see the phase-2 final report. Nothing in this module
writes either option as decided: the 24h observation window
counts from publication in the log, and if supervision-first is
adopted the window's start point is re-decided with D12.

Ed25519 here is a compact pure-Python reference implementation
(RFC 8032, public-domain reference structure); it exists because
this reference package has no ``cryptography`` dependency. It is
verified against the RFC 8032 section 7.1 TEST 1 vector in
tests/test_transparency.py and impl-js/transparency-crosscheck.json.
Production signing happens in an HSM, outside this codebase
(docs/11, section 11.3 item 1).
"""
import hashlib
import struct

# ---------------------------------------------------------------------------
# Ed25519 (RFC 8032) — compact reference implementation, test keys only.
# ---------------------------------------------------------------------------

_Q = 2 ** 255 - 19
_L = 2 ** 252 + 27742317777372353535851937790883648493
_D = (-121665 * pow(121666, _Q - 2, _Q)) % _Q
_I = pow(2, (_Q - 1) // 4, _Q)


def _edwards(P, Q):
    x1, y1, z1, t1 = P
    x2, y2, z2, t2 = Q
    a = (y1 - x1) * (y2 - x2) % _Q
    b = (y1 + x1) * (y2 + x2) % _Q
    c = t1 * 2 * _D * t2 % _Q
    d = z1 * 2 * z2 % _Q
    e = b - a
    f = d - c
    g = d + c
    h = b + a
    return (e * f % _Q, g * h % _Q, f * g % _Q, e * h % _Q)


def _scalarmult(P, e):
    if e == 0:
        return (0, 1, 1, 0)
    Q = _scalarmult(P, e // 2)
    Q = _edwards(Q, Q)
    if e & 1:
        Q = _edwards(Q, P)
    return Q


def _xrecover(y):
    xx = (y * y - 1) * pow(_D * y * y + 1, _Q - 2, _Q) % _Q
    x = pow(xx, (_Q + 3) // 8, _Q)
    if (x * x - xx) % _Q != 0:
        x = x * _I % _Q
    if x % 2 != 0:
        x = _Q - x
    return x


_BY = 4 * pow(5, _Q - 2, _Q) % _Q
_BX = _xrecover(_BY)
_B = (_BX % _Q, _BY % _Q, 1, _BX * _BY % _Q)


def _encodeint(y):
    return y.to_bytes(32, "little")


def _encodepoint(P):
    x, y, z, _t = P
    inv_z = pow(z, _Q - 2, _Q)
    bits = (y * inv_z) % _Q
    bits |= ((x * inv_z) % _Q & 1) << 255
    return bits.to_bytes(32, "little")


def _decodeint(s):
    return int.from_bytes(s, "little")


def _decodepoint(s):
    y = _decodeint(s) & ((1 << 255) - 1)
    if y >= _Q:
        raise ValueError("non-canonical point encoding (y >= q)")
    sign = (s[31] >> 7) & 1
    x = _xrecover(y)
    if x & 1 != sign:
        x = _Q - x
    P = (x, y, 1, x * y % _Q)
    x1, y1, z1, t1 = P
    # Curve -x^2 + y^2 = 1 + d x^2 y^2, in extended coordinates:
    # -X^2 + Y^2 - Z^2 - d T^2 == 0 and X Y == Z T.
    if (z1 % _Q == 0 or (-x1 * x1 + y1 * y1 - z1 * z1 - _D * t1 * t1) % _Q != 0
            or x1 * y1 % _Q != z1 * t1 % _Q):
        raise ValueError("point not on curve")
    return P


def _hint(m):
    return int.from_bytes(hashlib.sha512(m).digest(), "little")


def _affine(P):
    """Affine (x, y) of an extended-coordinates point."""
    x, y, z, _t = P
    inv_z = pow(z, _Q - 2, _Q)
    return (x * inv_z % _Q, y * inv_z % _Q)


def ed25519_publickey(secret_key: bytes) -> bytes:
    """Public key for a 32-byte secret key (RFC 8032)."""
    h = hashlib.sha512(secret_key).digest()
    a = 2 ** 254 + sum(2 ** i * ((h[i // 8] >> (i % 8)) & 1)
                       for i in range(3, 254))
    return _encodepoint(_scalarmult(_B, a))


def ed25519_sign(message: bytes, secret_key: bytes, public_key: bytes) -> bytes:
    """Ed25519 signature (RFC 8032). Deterministic; test keys only."""
    h = hashlib.sha512(secret_key).digest()
    a = 2 ** 254 + sum(2 ** i * ((h[i // 8] >> (i % 8)) & 1)
                       for i in range(3, 254))
    r = _hint(h[32:] + message)
    R = _scalarmult(_B, r)
    S = (r + _hint(_encodepoint(R) + public_key + message) * a) % _L
    return _encodepoint(R) + _encodeint(S)


def ed25519_verify(signature: bytes, message: bytes, public_key: bytes) -> bool:
    """True iff the signature is valid for the message and public key."""
    if len(signature) != 64 or len(public_key) != 32:
        return False
    try:
        R = _decodepoint(signature[:32])
        A = _decodepoint(public_key)
    except ValueError:
        return False
    # Small-order A or R makes signatures forgeable for any message
    # (identity public key: R = [S]B verifies everything).
    if _affine(_scalarmult(A, 8)) == (0, 1) \
            or _affine(_scalarmult(R, 8)) == (0, 1):
        return False
    S = _decodeint(signature[32:])
    if S >= _L:
        return False
    h = _hint(signature[:32] + public_key + message)
    return _affine(_scalarmult(_B, S)) == _affine(_edwards(R, _scalarmult(A, h)))


# ---------------------------------------------------------------------------
# Hash helpers (RFC 6962 Merkle tree hash: 0x00 leaf, 0x01 node).
# ---------------------------------------------------------------------------

def _hash(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def _be64(n: int) -> bytes:
    return struct.pack(">Q", n)


def _mth(hashes: list[bytes]) -> bytes:
    """Merkle tree hash of a list of leaf hashes (RFC 6962)."""
    n = len(hashes)
    if n == 0:
        return _hash(b"")
    if n == 1:
        return hashes[0]
    k = 1 << ((n - 1).bit_length() - 1)  # largest power of 2 smaller than n
    return _hash(b"\x01" + _mth(hashes[:k]) + _mth(hashes[k:]))


def _leaf_hash(entry_bytes: bytes) -> bytes:
    return _hash(b"\x00" + entry_bytes)


def _is_int(value) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _check_timestamp(value, name: str = "timestamp") -> int:
    if not _is_int(value) or not 0 <= value < 2 ** 64:
        raise ValueError(f"{name} must be an integer in [0, 2^64)")
    return value


def _is_hex64(value) -> bool:
    if not isinstance(value, str) or len(value) != 64:
        return False
    try:
        bytes.fromhex(value)
    except ValueError:
        return False
    return True


# ---------------------------------------------------------------------------
# Transparency log
# ---------------------------------------------------------------------------

class LogEntry:
    """One immutable log entry: a snapshot hash, hash-chained."""

    def __init__(self, index: int, snapshot_hash: str, timestamp: int,
                 prev_hash: bytes, verdict: str):
        if not _is_int(index) or not 0 <= index < 2 ** 64:
            raise ValueError("index must be an integer in [0, 2^64)")
        if not _is_hex64(snapshot_hash):
            raise ValueError("snapshot_hash must be 64 hex characters")
        if len(prev_hash) != 32:
            raise ValueError("prev_hash must be 32 bytes")
        if not isinstance(verdict, str) or not verdict:
            raise ValueError("verdict must be a non-empty string")
        self.index = index
        # Canonical form is lowercase: the same hash in another case
        # is the same snapshot, never a second entry.
        self.snapshot_hash = snapshot_hash.lower()
        self.timestamp = _check_timestamp(timestamp)
        self.prev_hash = bytes(prev_hash)
        self.verdict = verdict  # verdict recorded at publication time
        self.entry_hash = _leaf_hash(self._canonical())

    def _canonical(self) -> bytes:
        return (b"bankproof-log-entry-v1" + _be64(self.index)
                + bytes.fromhex(self.snapshot_hash) + _be64(self.timestamp)
                + self.prev_hash + self.verdict.encode())

    def to_dict(self) -> dict:
        return {"index": self.index, "snapshot_hash": self.snapshot_hash,
                "timestamp": self.timestamp,
                "prev_hash": self.prev_hash.hex(),
                "verdict": self.verdict,
                "entry_hash": self.entry_hash.hex()}


class SignedTreeHead:
    """STH: {tree_size, timestamp, root_hash, signature} (RFC 6962)."""

    def __init__(self, tree_size: int, timestamp: int, root_hash: bytes,
                 signature: bytes):
        if not _is_int(tree_size) or not 0 <= tree_size < 2 ** 64:
            raise ValueError("tree_size must be an integer in [0, 2^64)")
        if len(root_hash) != 32:
            raise ValueError("root_hash must be 32 bytes")
        self.tree_size = tree_size
        self.timestamp = _check_timestamp(timestamp)
        self.root_hash = bytes(root_hash)
        self.signature = bytes(signature)

    def canonical_bytes(self) -> bytes:
        return (b"bankproof-sth-v1" + _be64(self.tree_size)
                + _be64(self.timestamp) + self.root_hash)

    def verify(self, public_key: bytes) -> bool:
        return ed25519_verify(self.signature, self.canonical_bytes(),
                              public_key)

    def to_dict(self) -> dict:
        return {"tree_size": self.tree_size, "timestamp": self.timestamp,
                "root_hash": self.root_hash.hex(),
                "signature": self.signature.hex()}


class TransparencyLog:
    """Append-only, hash-chained log. Entries are never edited or
    deleted; correction happens by supersession (see Archivist)."""

    def __init__(self, secret_key: bytes):
        if len(secret_key) != 32:
            raise ValueError("log signing key must be 32 bytes (test key)")
        self._secret_key = secret_key
        self.public_key = ed25519_publickey(secret_key)
        self.entries: list[LogEntry] = []
        self.refusals: list[dict] = []  # public lint-refusal events
        self.superseded: dict[str, dict] = {}  # old hash -> supersession

    def _root(self) -> bytes:
        return _mth([e.entry_hash for e in self.entries])

    def append(self, snapshot_hash: str, timestamp: int,
               verdict: str) -> LogEntry:
        prev = self.entries[-1].entry_hash if self.entries else bytes(32)
        entry = LogEntry(len(self.entries), snapshot_hash, timestamp,
                         prev, verdict)
        self.entries.append(entry)
        return entry

    def signed_tree_head(self, timestamp: int) -> SignedTreeHead:
        sth = SignedTreeHead(len(self.entries), timestamp, self._root(),
                             b"")
        sig = ed25519_sign(sth.canonical_bytes(), self._secret_key,
                           self.public_key)
        sth.signature = sig
        return sth

    # -- inclusion proofs -------------------------------------------------

    def inclusion_proof(self, index: int) -> list[tuple[str, bool]]:
        """Audit path for entry ``index``: [(sibling_hash_hex,
        sibling_is_left), ...] from leaf to root. Empty for a
        single-entry log."""
        hashes = [e.entry_hash for e in self.entries]
        if not 0 <= index < len(hashes):
            raise IndexError("log index out of range")
        return [(h.hex(), left) for h, left in _inclusion_path(hashes, index)]

    @staticmethod
    def verify_inclusion(leaf_hash: bytes, index: int, tree_size: int,
                         proof: list[tuple[str, bool]],
                         root_hash: bytes) -> bool:
        """Recompute the root from one leaf + its audit path. The
        sibling sides and proof length are derived from
        (index, tree_size), never trusted from the proof: a proof
        for one position must not verify at another."""
        if not _is_int(index) or not _is_int(tree_size):
            return False
        if not 0 <= index < tree_size:
            return False
        if len(leaf_hash) != 32 or len(root_hash) != 32:
            return False
        expected_sides = _expected_sides(index, tree_size)
        if len(proof) != len(expected_sides):
            return False
        h = bytes(leaf_hash)
        for (sib_hex, sibling_is_left), expected_left in zip(
                proof, expected_sides, strict=True):
            if bool(sibling_is_left) != expected_left:
                return False
            if not _is_hex64(sib_hex):
                return False
            sib = bytes.fromhex(sib_hex)
            h = (_hash(b"\x01" + sib + h) if expected_left
                 else _hash(b"\x01" + h + sib))
        return h == bytes(root_hash)

    # -- consistency proofs (RFC 6962 SUBPROOF) ---------------------------

    def consistency_proof(self, first_size: int,
                          second_size: int) -> list[str]:
        """Hashes proving the log of ``first_size`` entries is a
        prefix of the log of ``second_size`` entries. ``first_size``
        must be >= 1 and <= ``second_size``."""
        if not 1 <= first_size <= second_size <= len(self.entries):
            raise ValueError("invalid sizes for consistency proof")
        hashes = [e.entry_hash for e in self.entries[:second_size]]
        return [h.hex() for h in _subproof(first_size, hashes, True)]

    @staticmethod
    def verify_consistency(first_root: bytes, second_root: bytes,
                           first_size: int, second_size: int,
                           proof: list[str]) -> bool:
        """Verify a consistency proof against two STH roots only —
        no log access. False on any tampering, including a fork:
        a rewritten history cannot produce a proof that matches
        both roots."""
        if not _is_int(first_size) or not _is_int(second_size):
            return False
        if len(first_root) != 32 or len(second_root) != 32:
            return False
        if first_size == second_size:
            return not proof and first_root == second_root
        if not 1 <= first_size < second_size or not proof:
            return False
        if not all(_is_hex64(h) for h in proof):
            return False
        path = [bytes.fromhex(h) for h in proof]
        if first_size & (first_size - 1) == 0:  # exact power of 2
            path = [first_root] + path
        fn, sn = first_size - 1, second_size - 1
        while fn % 2 == 1:
            fn >>= 1
            sn >>= 1
        fr = sr = path[0]
        path = path[1:]
        for c in path:
            if sn == 0:
                return False
            if fn % 2 == 1 or fn == sn:
                fr = _hash(b"\x01" + c + fr)
                sr = _hash(b"\x01" + c + sr)
                while fn % 2 == 0 and fn != 0:
                    fn >>= 1
                    sn >>= 1
            else:
                sr = _hash(b"\x01" + sr + c)
            fn >>= 1
            sn >>= 1
        return fr == first_root and sr == second_root


def _expected_sides(index: int, tree_size: int) -> list[bool]:
    """Sibling-is-left flags for (index, tree_size), leaf to root,
    derived from the RFC 6962 tree shape alone."""
    if tree_size == 1:
        return []
    k = 1 << ((tree_size - 1).bit_length() - 1)
    if index < k:
        return _expected_sides(index, k) + [False]
    return _expected_sides(index - k, tree_size - k) + [True]


def _inclusion_path(hashes: list[bytes], index: int) -> list[tuple[bytes, bool]]:
    n = len(hashes)
    if n == 1:
        return []
    k = 1 << ((n - 1).bit_length() - 1)
    if index < k:
        return _inclusion_path(hashes[:k], index) + [(_mth(hashes[k:]), False)]
    return _inclusion_path(hashes[k:], index - k) + [(_mth(hashes[:k]), True)]


def _subproof(m: int, hashes: list[bytes], b: bool) -> list[bytes]:
    """RFC 6962 SUBPROOF(m, D_n, b)."""
    n = len(hashes)
    if m == n:
        return [] if b else [_mth(hashes)]
    k = 1 << ((n - 1).bit_length() - 1)
    if m <= k:
        return _subproof(m, hashes[:k], b) + [_mth(hashes[k:])]
    return _subproof(m - k, hashes[k:], False) + [_mth(hashes[:k])]


# ---------------------------------------------------------------------------
# Roles and conflicts
# ---------------------------------------------------------------------------

ROLE_BANK = "bank"
ROLE_AUDITOR = "auditor"
ROLE_LOG_OPERATOR = "log_operator"
ROLE_ARCHIVIST = "archivist"
ROLE_SUPERVISOR = "supervisor"
ROLE_FUND = "guarantee_fund"

KNOWN_ROLES = frozenset({ROLE_BANK, ROLE_AUDITOR, ROLE_LOG_OPERATOR,
                         ROLE_ARCHIVIST, ROLE_SUPERVISOR, ROLE_FUND})


def declare_roles(institution: str, roles: list[str]) -> dict:
    """Public role declaration. One institution holds at most two
    roles; bank != archivist, always. Returns the declaration to be
    published in the log."""
    if not isinstance(institution, str) or not institution:
        raise ValueError("institution must be a non-empty string")
    unknown = [r for r in roles if r not in KNOWN_ROLES]
    if unknown:
        # A misspelled role ("archvist") must not evade the
        # bank != archivist rule by being unrecognised.
        raise ValueError(f"unknown role: {unknown[0]}")
    if len(roles) > 2:
        raise ValueError("one institution holds at most two roles")
    if ROLE_BANK in roles and ROLE_ARCHIVIST in roles:
        raise ValueError("bank != archivist, always")
    if len(set(roles)) != len(roles):
        raise ValueError("duplicate role")
    return {"institution": institution, "roles": sorted(roles),
            "conflict_declared": len(roles) == 2}


# ---------------------------------------------------------------------------
# Key transparency (2-of-2 publication, 1-of-2 revocation, 90d rotation)
# ---------------------------------------------------------------------------

ROTATION_DAYS = 90
REVOCATION_MAX_HOURS = 4


class KeyTransparencyLog:
    """Which signing keys exist, who published them, which are
    revoked. Publication is 2-of-2 (bank + auditor); revocation is
    1-of-2 within <= 4h; rotation every 90 days on a calendar
    published in the log."""

    def __init__(self):
        self.keys: dict[str, dict] = {}

    def publish_key(self, key_id: str, public_key_hex: str,
                    published_by: list[str], published_at: int) -> dict:
        if not isinstance(key_id, str) or not key_id:
            raise ValueError("key_id must be a non-empty string")
        if key_id in self.keys:
            # Re-publishing an existing key_id would silently
            # resurrect a REVOKED key (or swap the public key under
            # a known id). Rotation publishes a NEW key_id.
            raise ValueError(f"key_id already published: {key_id}")
        if not _is_hex64(public_key_hex):
            raise ValueError("public_key must be 64 hex characters")
        _check_timestamp(published_at, "published_at")
        if set(published_by) != {ROLE_BANK, ROLE_AUDITOR}:
            raise ValueError("key publication is 2-of-2 (bank + auditor)")
        entry = {"key_id": key_id, "public_key": public_key_hex.lower(),
                 "published_by": sorted(published_by),
                 "published_at": published_at,
                 "rotation_due_at": published_at + ROTATION_DAYS * 86400,
                 "status": "ACTIVE", "revoked_by": None,
                 "revoked_at": None, "revocation_reason": None}
        self.keys[key_id] = entry
        return entry

    def revoke_key(self, key_id: str, revoked_by: str, reason: str,
                   revoked_at: int) -> dict:
        if key_id not in self.keys:
            raise KeyError(f"unknown key_id: {key_id}")
        _check_timestamp(revoked_at, "revoked_at")
        if revoked_by not in (ROLE_BANK, ROLE_AUDITOR):
            raise ValueError("revocation is 1-of-2 (bank or auditor)")
        entry = self.keys[key_id]
        if entry["status"] == "REVOKED":
            return entry
        entry.update({"status": "REVOKED", "revoked_by": revoked_by,
                      "revoked_at": revoked_at, "revocation_reason": reason})
        return entry

    def check_key(self, key_id: str, at: int) -> tuple[str, str]:
        """(status, detail). A snapshot must carry this check's
        timestamp as ``key_revocation_checked_at``."""
        _check_timestamp(at, "at")
        entry = self.keys.get(key_id)
        if entry is None:
            return ("UNKNOWN", f"key_id {key_id} never published")
        if at < entry["published_at"]:
            return ("NOT_YET_PUBLISHED",
                    f"key_id {key_id} not published until "
                    f"{entry['published_at']}")
        if entry["status"] == "REVOKED":
            return ("REVOKED", f"key_id {key_id} revoked at "
                    f"{entry['revoked_at']}: {entry['revocation_reason']}")
        if at > entry["rotation_due_at"]:
            return ("ROTATION_OVERDUE",
                    f"key_id {key_id} past 90-day rotation due date")
        return ("ACTIVE", f"key_id {key_id} active")


def snapshot_key_status(snapshot: dict, key_log: KeyTransparencyLog,
                        at: int) -> tuple[str, str]:
    """Key axis of a snapshot verdict. Returns ("OK", ...) or
    ("INCOMPLETE", reason): a snapshot without ``key_id`` or with a
    revoked key is INCOMPLETE. This is one of three revocations
    (docs/11 section 11.3 item 6): key revocation, proof
    revocation by supersession, attestation revocation."""
    _check_timestamp(at, "at")
    key_id = snapshot.get("key_id")
    if not key_id:
        return ("INCOMPLETE", "snapshot carries no key_id")
    checked_at = snapshot.get("key_revocation_checked_at")
    if checked_at is None:
        return ("INCOMPLETE", "key_revocation_checked_at missing")
    if not _is_int(checked_at):
        return ("INCOMPLETE",
                "key_revocation_checked_at must be an integer timestamp")
    if checked_at > at:
        return ("INCOMPLETE", "key_revocation_checked_at is in the future")
    if at - checked_at > REVOCATION_MAX_HOURS * 3600:
        # A check older than the 4h revocation-propagation bound
        # can miss a revocation that should already be visible.
        return ("INCOMPLETE",
                f"key_revocation_checked_at stale (> {REVOCATION_MAX_HOURS}h "
                "before snapshot time)")
    status, detail = key_log.check_key(key_id, at)
    if status != "ACTIVE":
        return ("INCOMPLETE", detail)
    return ("OK", detail)


# ---------------------------------------------------------------------------
# Anchoring and mirror observation (fused formulation, C4 section 2.2)
# ---------------------------------------------------------------------------

MIRROR_SUPERVISOR = "supervisor"          # observer, never independent
MIRROR_PUBLIC_LEDGER = "public_ledger"     # the independence anchor
MIRROR_INDEPENDENT_ARCHIVIST = "independent_archivist"

OBSERVATION_WINDOW_HOURS = 24


MIRROR_KINDS = frozenset({MIRROR_SUPERVISOR, MIRROR_PUBLIC_LEDGER,
                          MIRROR_INDEPENDENT_ARCHIVIST})


class MirrorKeyRegistry:
    """Published mirror public keys: who the mirrors are, what kind
    each one is, and what independence the deployment declares for
    it. The registry — not the receipt — is the authority on kind
    and independence: a receipt cannot upgrade itself from
    supervisor to independent, nor claim independence the registry
    does not declare. Registration is one-shot per ``mirror_id``
    (re-registering would resurrect a revoked mirror or swap the
    key under a known id; rotation registers a NEW mirror_id),
    mirroring ``KeyTransparencyLog.publish_key``. Revocation is
    fail-closed like bank keys: a mirror revoked at any point in
    the registry's current state verifies nothing, even receipts
    dated before the revocation (a compromised key can backdate).
    The registry as presented is trusted; its trusted distribution/
    anchoring is deployment work, same as the key log.
    """

    def __init__(self):
        self.mirrors: dict[str, dict] = {}

    def register_mirror(self, mirror_id: str, mirror_kind: str,
                        public_key_hex: str,
                        independent_of_supervisor: bool,
                        independent_of_fund_governor: bool,
                        registered_at: int) -> dict:
        if not isinstance(mirror_id, str) or not mirror_id:
            raise ValueError("mirror_id must be a non-empty string")
        if mirror_id in self.mirrors:
            raise ValueError(f"mirror_id already registered: {mirror_id}")
        if mirror_kind not in MIRROR_KINDS:
            raise ValueError(f"unknown mirror_kind: {mirror_kind}")
        if not _is_hex64(public_key_hex):
            raise ValueError("public_key must be 64 hex characters")
        if not isinstance(independent_of_supervisor, bool) or \
                not isinstance(independent_of_fund_governor, bool):
            raise ValueError("independence declarations must be booleans")
        _check_timestamp(registered_at, "registered_at")
        entry = {"mirror_id": mirror_id, "mirror_kind": mirror_kind,
                 "public_key": public_key_hex.lower(),
                 "independent_of_supervisor": independent_of_supervisor,
                 "independent_of_fund_governor":
                     independent_of_fund_governor,
                 "registered_at": registered_at, "status": "ACTIVE",
                 "revoked_at": None, "revocation_reason": None}
        self.mirrors[mirror_id] = entry
        return entry

    def revoke_mirror(self, mirror_id: str, reason: str,
                      revoked_at: int) -> dict:
        if mirror_id not in self.mirrors:
            raise KeyError(f"unknown mirror_id: {mirror_id}")
        _check_timestamp(revoked_at, "revoked_at")
        entry = self.mirrors[mirror_id]
        if entry["status"] == "REVOKED":
            return entry
        entry.update({"status": "REVOKED", "revoked_at": revoked_at,
                      "revocation_reason": reason})
        return entry

    def check_mirror(self, mirror_id: str, at: int) -> tuple[str, str]:
        """(status, detail) for a receipt observed at ``at``."""
        _check_timestamp(at, "at")
        entry = self.mirrors.get(mirror_id)
        if entry is None:
            return ("UNKNOWN", f"mirror_id {mirror_id} never registered")
        if at < entry["registered_at"]:
            return ("NOT_YET_REGISTERED",
                    f"mirror_id {mirror_id} not registered until "
                    f"{entry['registered_at']}")
        if entry["status"] == "REVOKED":
            return ("REVOKED", f"mirror_id {mirror_id} revoked at "
                    f"{entry['revoked_at']}: {entry['revocation_reason']}")
        return ("ACTIVE", f"mirror_id {mirror_id} active")

    def is_independent(self, mirror_id: str) -> bool:
        entry = self.mirrors.get(mirror_id)
        if entry is None or entry["mirror_kind"] == MIRROR_SUPERVISOR:
            return False
        return (entry["independent_of_supervisor"]
                and entry["independent_of_fund_governor"])


def mirror_receipt_payload(mirror_id: str, mirror_kind: str,
                           snapshot_hash: str, observed_at: int) -> bytes:
    """The exact bytes a mirror signs. Domain-separated and
    length-prefixed so no field boundary can be shifted (a
    mirror_id containing separators cannot impersonate another
    receipt). No earlier receipt signature was ever made over a
    defined payload (fixtures carried placeholders), so there is
    nothing to stay compatible with."""
    mid = mirror_id.encode("utf-8")
    kind = mirror_kind.encode("utf-8")
    return (b"bankproof-mirror-receipt-v1:"
            + _be64(len(mid)) + mid
            + _be64(len(kind)) + kind
            + bytes.fromhex(snapshot_hash)
            + _be64(observed_at))


def sign_mirror_receipt(mirror_id: str, mirror_kind: str,
                        snapshot_hash: str, observed_at: int,
                        secret_key: bytes, public_key: bytes) -> str:
    """Signature hex for a receipt. Test keys only; production
    mirror signing stays in the mirror's own HSM (docs/11)."""
    return ed25519_sign(
        mirror_receipt_payload(mirror_id, mirror_kind, snapshot_hash,
                               observed_at),
        secret_key, public_key).hex()


class MirrorReceipt:
    """A mirror's signed statement: 'I hold a copy of this snapshot
    hash, observed at this time.' The mirror's independence from the
    supervisor and from the fund governor is declared by the
    deployment, not assumed by this code.

    ``signature_hex`` is verified by ``verify_mirror_receipt``
    against a ``MirrorKeyRegistry`` (round 269): with a registry,
    ``check_history_status`` counts only receipts whose Ed25519
    signature verifies under the registered key, whose kind and
    independence match the registry, and whose mirror is active.
    Without a registry the receipt fields are trusted as presented
    (legacy path) and the verdict detail says the signature was
    not checked — VERIFIED then is not cryptographic proof.
    """

    def __init__(self, mirror_id: str, mirror_kind: str, snapshot_hash: str,
                 observed_at: int, signature_hex: str,
                 independent_of_supervisor: bool,
                 independent_of_fund_governor: bool):
        if mirror_kind not in MIRROR_KINDS:
            # "Supervisor" or "supervisor " must not count as
            # independent by failing to match the supervisor kind.
            raise ValueError(f"unknown mirror_kind: {mirror_kind}")
        if not _is_hex64(snapshot_hash):
            raise ValueError("snapshot_hash must be 64 hex characters")
        _check_timestamp(observed_at, "observed_at")
        if not isinstance(signature_hex, str) or not signature_hex:
            raise ValueError("signature_hex must be a non-empty string")
        self.mirror_id = mirror_id
        self.mirror_kind = mirror_kind
        self.snapshot_hash = snapshot_hash.lower()
        self.observed_at = observed_at
        self.signature_hex = signature_hex
        self.independent_of_supervisor = independent_of_supervisor
        self.independent_of_fund_governor = independent_of_fund_governor

    @property
    def is_independent(self) -> bool:
        """Independent of the supervisor AND of the fund governor.
        A supervisor mirror is an observer, never independent —
        even when it is the primary anchor of application."""
        if self.mirror_kind == MIRROR_SUPERVISOR:
            return False
        return (self.independent_of_supervisor
                and self.independent_of_fund_governor)


def verify_mirror_receipt(receipt: MirrorReceipt,
                          registry: MirrorKeyRegistry
                          ) -> tuple[bool, str]:
    """Cryptographically verify one receipt against the registry.
    Fails closed on every malformed input; never raises. The
    registry is the authority on kind and independence: a receipt
    whose kind differs from the registered kind, or that claims
    independence the registry does not declare, fails even with a
    valid signature."""
    try:
        entry = registry.mirrors.get(receipt.mirror_id)
        if entry is None:
            return (False,
                    f"mirror_id {receipt.mirror_id} never registered")
        if receipt.mirror_kind != entry["mirror_kind"]:
            return (False,
                    f"receipt kind {receipt.mirror_kind} does not match "
                    f"registered kind {entry['mirror_kind']} for "
                    f"{receipt.mirror_id}")
        if receipt.independent_of_supervisor is not \
                entry["independent_of_supervisor"] or \
                receipt.independent_of_fund_governor is not \
                entry["independent_of_fund_governor"]:
            return (False,
                    f"receipt independence claims do not match the "
                    f"registry declaration for {receipt.mirror_id}")
        status, detail = registry.check_mirror(receipt.mirror_id,
                                               receipt.observed_at)
        if status != "ACTIVE":
            return (False, detail)
        if not isinstance(receipt.signature_hex, str):
            return (False, "signature_hex must be a hex string")
        # bytes.fromhex tolerates spaces; the JS mirror does not.
        # Reject anything but plain hex so both agree.
        if len(receipt.signature_hex) % 2 or any(
                c not in "0123456789abcdefABCDEF"
                for c in receipt.signature_hex):
            return (False, "signature_hex is not valid hex")
        signature = bytes.fromhex(receipt.signature_hex)
        payload = mirror_receipt_payload(
            receipt.mirror_id, receipt.mirror_kind,
            receipt.snapshot_hash, receipt.observed_at)
        if not ed25519_verify(signature, payload,
                              bytes.fromhex(entry["public_key"])):
            return (False,
                    f"Ed25519 signature does not verify for mirror "
                    f"{receipt.mirror_id}")
        return (True,
                f"receipt signature verified for mirror "
                f"{receipt.mirror_id} ({receipt.mirror_kind})")
    except Exception:
        return (False, "malformed receipt or registry")


def check_history_status(snapshot_hash: str, receipts: list[MirrorReceipt],
                         now: int,
                         window_hours: int = OBSERVATION_WINDOW_HOURS,
                         registry: MirrorKeyRegistry | None = None
                         ) -> tuple[str, str]:
    """History axis of a snapshot verdict. Returns ("VERIFIED", ...) iff
    >= 1 independent mirror observed this exact snapshot hash within
    the window; otherwise ("UNVERIFIED", reason). A snapshot whose
    only witness is the supervisor mirror is UNVERIFIED for history
    independence. A deployment that declares no anchor type at all
    has history_status UNVERIFIED.

    With ``registry`` supplied, only receipts that pass
    ``verify_mirror_receipt`` count, and independence is read from
    the registry, not the receipt. Without it, receipt fields are
    trusted as presented and the detail says so."""
    _check_timestamp(now, "now")
    window_start = now - window_hours * 3600
    wanted = snapshot_hash.lower() if isinstance(snapshot_hash, str) \
        else snapshot_hash
    for r in receipts:
        if r.snapshot_hash != wanted:
            continue
        if not (window_start <= r.observed_at <= now):
            continue
        if registry is not None:
            ok, _detail = verify_mirror_receipt(r, registry)
            if ok and registry.is_independent(r.mirror_id):
                return ("VERIFIED",
                        f"observed by independent mirror {r.mirror_id} "
                        f"({r.mirror_kind}) at {r.observed_at}; "
                        "receipt signature verified against the "
                        "mirror key registry")
        elif r.is_independent:
            return ("VERIFIED",
                    f"observed by independent mirror {r.mirror_id} "
                    f"({r.mirror_kind}) at {r.observed_at} "
                    "(signature not checked: no mirror key registry "
                    "supplied)")
    return ("UNVERIFIED",
            "no independent mirror observed this snapshot hash within "
            f"{window_hours}h (a supervisor mirror alone does not count)")


def history_verdict(snapshot_hash: str, receipts: list[MirrorReceipt],
                    now: int, **kwargs) -> str:
    """Verdict contribution of the history axis: "INCOMPLETE" when
    the history is UNVERIFIED, else None (no objection from this
    axis). Without a verified secondary anchor the snapshot is
    INCOMPLETE, not PASS. ``registry=`` is passed through."""
    status, _detail = check_history_status(snapshot_hash, receipts, now,
                                           **kwargs)
    return "INCOMPLETE" if status == "UNVERIFIED" else None


# ---------------------------------------------------------------------------
# Lint (ex ante) — structural checks before publication
# ---------------------------------------------------------------------------

def lint_snapshot(snapshot: dict, key_log: KeyTransparencyLog,
                  at: int) -> list[dict]:
    """``bankproof lint``: structural findings, each naming the rule,
    the field and the value — never a bare 'FAIL'. An empty list
    means the snapshot may enter the log; a non-empty list means
    the archivist refuses it (the refusal is a public log event).
    Content verdicts (ratios) are NOT lint: a snapshot that passes
    lint but fails on ratios is published with verdict FAIL."""
    findings = []
    if not _is_hex64(snapshot.get("snapshot_hash")):
        # Without this, accept_snapshot crashed with KeyError
        # instead of recording a public refusal.
        findings.append({"rule": "required-field", "field": "snapshot_hash",
                         "value": snapshot.get("snapshot_hash"),
                         "detail": "snapshot_hash must be 64 hex characters"})
    if snapshot.get("supersedes") and not _is_hex64(snapshot["supersedes"]):
        findings.append({"rule": "supersession", "field": "supersedes",
                         "value": snapshot.get("supersedes"),
                         "detail": "supersedes must be 64 hex characters"})
    key_status, key_detail = snapshot_key_status(snapshot, key_log, at)
    if key_status != "OK":
        findings.append({"rule": "key-transparency", "field": "key_id",
                         "value": snapshot.get("key_id"),
                         "detail": key_detail})
    if "supersedes" in snapshot and not snapshot.get("correction_reason"):
        findings.append({"rule": "supersession", "field": "correction_reason",
                         "value": None,
                         "detail": "a superseding snapshot must state "
                         "correction_reason"})
    if "correction_reason" in snapshot and not snapshot.get("supersedes"):
        findings.append({"rule": "supersession", "field": "supersedes",
                         "value": None,
                         "detail": "correction_reason without supersedes"})
    for field in ("liabilities_merkle_root", "liabilities_total_committed",
                  "timestamp", "bank"):
        if field not in snapshot:
            findings.append({"rule": "required-field", "field": field,
                             "value": None,
                             "detail": f"missing required field {field}"})
    return findings


# ---------------------------------------------------------------------------
# Archivist
# ---------------------------------------------------------------------------

DISPUTE_JUDGE_BY_TYPE = {
    # Judge by dispute type (C2, adopted). The archivist judge for
    # inclusion disputes is named per deployment — pending (D13).
    "list_vs_public_root": "guarantee_fund",   # fund is the directly harmed party
    "snapshot_vs_supervisor_report": "supervisor",
    "inclusion": "archivist (named per deployment)",
    "series_rewrite": "the log itself (consistency proofs, no human judge)",
}

DISPUTE_OPEN = "Open"
DISPUTE_ANSWERED = "Answered"
DISPUTE_UPHELD = "Upheld"
DISPUTE_DISMISSED = "Dismissed"


class Archivist:
    """The archivist: accepts snapshots into the log, serves the
    inclusion endpoint and the confidential creditor-list channel,
    and records disputes. The archivist holds no bank role and
    serves no proof from the bank's server — every reference is
    the log."""

    def __init__(self, name: str, log: TransparencyLog,
                 key_log: KeyTransparencyLog):
        self.name = name
        self.log = log
        self.key_log = key_log
        self.disputes: list[dict] = []
        self.access_register: list[dict] = []  # append-only access record

    def accept_snapshot(self, snapshot: dict, timestamp: int,
                        verify=None) -> dict:
        """Lint, then append. ``verify`` is the injected standalone
        verifier, ``verify_snapshot``-shaped (verify.py, item 9 —
        the single code path the demo, dashboard, endpoint and
        monitors use): it is called as
        ``verify(snapshot, key_log=self.key_log, at=timestamp)`` so
        the bank signature is Ed25519-checked against this
        archivist's key log at acceptance time. A wrapper may add
        ``leaves=``/``group_roots=`` for root recomputation; the
        archivist itself holds neither, so a bare ``verify_snapshot``
        caps the recorded verdict at INCOMPLETE. With no verifier
        injected the recorded verdict is INCOMPLETE — an unverified
        snapshot is never recorded as PASS. A lint failure is
        refused and the refusal is recorded as a public log event.
        A snapshot that passes lint is appended with its verdict —
        including FAIL: lint never suppresses a FAIL verdict
        (C4 consensus section 2.5)."""
        _check_timestamp(timestamp)
        findings = lint_snapshot(snapshot, self.key_log, timestamp)
        if not findings:
            snap_hash = snapshot["snapshot_hash"].lower()
            logged = {e.snapshot_hash for e in self.log.entries}
            if snap_hash in logged:
                findings.append(
                    {"rule": "duplicate-snapshot", "field": "snapshot_hash",
                     "value": snapshot["snapshot_hash"],
                     "detail": "snapshot_hash already in log; correction "
                     "is by supersession with a new snapshot"})
            elif snapshot.get("supersedes"):
                old = snapshot["supersedes"].lower()
                if old not in logged:
                    findings.append(
                        {"rule": "supersession", "field": "supersedes",
                         "value": snapshot["supersedes"],
                         "detail": "superseded snapshot is not in the log"})
                elif old in self.log.superseded:
                    findings.append(
                        {"rule": "supersession", "field": "supersedes",
                         "value": snapshot["supersedes"],
                         "detail": "superseded snapshot already superseded; "
                         "supersede the current entry instead"})
        if findings:
            refusal = {"event": "lint_refusal", "archivist": self.name,
                       "timestamp": timestamp,
                       "snapshot_hash": snapshot.get("snapshot_hash"),
                       "findings": findings}
            self.log.refusals.append(refusal)
            return {"accepted": False, "refusal": refusal}
        verdict = "INCOMPLETE"
        if verify is not None:
            verdict = verify(snapshot, key_log=self.key_log,
                             at=timestamp).get("verdict", "INCOMPLETE")
        entry = self.log.append(snapshot["snapshot_hash"], timestamp, verdict)
        if snapshot.get("supersedes"):
            self.log.superseded[snapshot["supersedes"].lower()] = {
                "superseded_by": snapshot["snapshot_hash"].lower(),
                "correction_reason": snapshot["correction_reason"],
                "timestamp": timestamp}
        return {"accepted": True, "entry": entry.to_dict(),
                "verdict": verdict}

    def inclusion_check(self, account_id: str, balance: int, proof,
                        snapshot_hash: str, proof_object: dict,
                        verify_inclusion) -> dict:
        """R9 inclusion endpoint (interface + reference wiring).
        The root and total come from the proof object the ARCHIVIST
        holds for the logged snapshot — never from the bank's
        server. ``verify_inclusion`` is the injected standalone
        verifier; it receives (root_hex, total, account_id, balance,
        proof). A proof that verifies against the app's root but
        not the log's root is a proof against a different
        commitment: worthless."""
        wanted = snapshot_hash.lower() \
            if isinstance(snapshot_hash, str) else snapshot_hash
        entry = next((e for e in self.log.entries
                      if e.snapshot_hash == wanted), None)
        if entry is None:
            return {"included": False, "reason": "snapshot not in log",
                    "snapshot_hash": snapshot_hash}
        obj_hash = proof_object.get("snapshot_hash")
        if not isinstance(obj_hash, str) or obj_hash.lower() != wanted:
            return {"included": False,
                    "reason": "proof object does not match the logged "
                    "snapshot",
                    "snapshot_hash": snapshot_hash}
        if "liabilities_merkle_root" not in proof_object or \
                "liabilities_total_committed" not in proof_object:
            return {"included": False,
                    "reason": "proof object missing liabilities root/total",
                    "snapshot_hash": snapshot_hash}
        root_hex = proof_object["liabilities_merkle_root"]
        total = proof_object["liabilities_total_committed"]
        ok = verify_inclusion(root_hex, total, account_id, balance, proof)
        return {"included": bool(ok), "log_index": entry.index,
                "snapshot_hash": snapshot_hash, "root_hex": root_hex,
                "total": total}

    def register_dispute(self, snapshot_hash: str, dispute_type: str,
                         claimant_ref: str, timestamp: int) -> dict:
        """Record a dispute. Mechanics and deadlines are specified
        in docs/07 (economics counsellor); this is the record the
        endpoint keeps. ``claimant_ref`` is a pseudonymous
        reference, never personal data."""
        _check_timestamp(timestamp)
        if dispute_type not in DISPUTE_JUDGE_BY_TYPE:
            raise ValueError(f"unknown dispute type: {dispute_type}")
        dispute = {"snapshot_hash": snapshot_hash,
                   "type": dispute_type,
                   "judge": DISPUTE_JUDGE_BY_TYPE[dispute_type],
                   "claimant_ref": claimant_ref,
                   "status": DISPUTE_OPEN, "opened_at": timestamp,
                   "resolved_at": None, "outcome": None}
        self.disputes.append(dispute)
        return dispute

    def resolve_dispute(self, dispute: dict, outcome: str,
                        timestamp: int) -> dict:
        _check_timestamp(timestamp)
        if outcome not in (DISPUTE_ANSWERED, DISPUTE_UPHELD,
                           DISPUTE_DISMISSED):
            raise ValueError(f"unknown dispute outcome: {outcome}")
        if dispute.get("status") != DISPUTE_OPEN:
            raise ValueError("dispute already resolved")
        dispute.update({"status": outcome, "resolved_at": timestamp,
                        "outcome": outcome})
        return dispute

    def record_access(self, who: str, what: str, snapshot_hash: str,
                      timestamp: int) -> dict:
        """Append-only access register for restricted views
        (e.g. the creditor list served to the fund over the
        confidential channel). The list itself is never published,
        encrypted or otherwise, in the log — only its commitment
        (the root) and the fact of delivery."""
        _check_timestamp(timestamp)
        record = {"who": who, "what": what,
                  "snapshot_hash": snapshot_hash, "timestamp": timestamp}
        self.access_register.append(record)
        return record
