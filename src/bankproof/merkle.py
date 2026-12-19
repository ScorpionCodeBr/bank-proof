"""Merkle sum tree over liabilities — proof of liabilities (canonical encoding v1).

Each leaf commits to one (pseudonymised) account and its balance.
Each internal node stores the sum of its children, and the sum is
bound into the node hash: node_hash = H(left_hash, left_sum,
right_hash, right_sum). The root therefore commits to the total —
changing any balance, or the published total, changes the root.

Canonical encoding v1 (length-prefix binary; see the encoding
decision recorded 2026-12-09; the deliberation itself is not published):
the previous f-string encoding (``f"leaf:{id}:{balance}"``) was
injective, so the migration is NOT justified by a ``:`` collision —
it is justified by canonicity between implementations: the f-string
encoding existed only implicitly in the Python code (f-string,
implicit UTF-8 ``.encode()``, ``str()`` of integers, hex in ASCII),
and a reimplementation in Rust or Go would have to guess each
of those details. The canonical encoding fixes every byte:

- Hash: SHA-256, full 32-byte output, no truncation.
- Integers: big-endian, unsigned. Balances are u64 (be64); a balance
  >= 2**64 is rejected, as is a node sum that would overflow u64.
- Domain separation (be32): leaf 0, internal node 1, group 2,
  holder signature 3, empty tree 4.
- ``account_id``: exactly 16 bytes — the first 16 bytes of
  ``SHA-256("bankproof-id-v1" || snapshot_salt || canonical_account_ref)``.
- Leaf: ``SHA-256(be32(0) || id_bytes || be64(balance))``.
- Node: ``SHA-256(be32(1) || left_hash || be64(left_sum)
  || right_hash || be64(right_sum))``.
- Empty tree: ``(SHA-256(be32(4) || "empty"), 0)``.

Stage 1 k-anonymity (K=16; see docs/04-proof-of-liabilities.md):
leaves are permuted per snapshot by ``H(snapshot_salt || account_id)``
and partitioned into groups of exactly 16 leaves (the last group has
16-31 leaves). Each group has a flat commitment
``group_root = SHA-256(be32(2) || be32(m) || h_1 || ... || h_m
|| be64(group_sum))`` and the main Merkle-sum tree is built over the
groups as leaves. An inclusion proof has two parts: (a) membership
in the group (the group's leaf hashes, no balances, + ``group_sum``)
and (b) inclusion of the group up to the root (a standard Merkle-sum
proof whose entries carry a direction bit). A depositor therefore
learns the sum of the other 15 balances in her group, never any
single other balance. Snapshots with fewer than 16 accounts do NOT
reach the floor: they are built as a plain leaf-level tree, publish
``k_anonymity = n`` and ``privacy_floor_met = False`` (flag
``K_FLOOR_NOT_REACHED``), and never raise. Zero-balance dummy leaves
do not count towards the floor.

Honest limit: if 15 members of a group collude (or their balances
are known by another route), the 16th balance is revealed by
subtraction; and the bank still knows everything — Stage 1 protects
depositors from each other, not from the bank.

Proof format (v1): ``inclusion_proof`` returns
``(group_leaf_hashes, group_sum, main_proof)`` where ``main_proof``
is a list of ``(direction, sibling_hash_hex, sibling_sum) | None``
with ``direction`` in ``{"L", "R"}`` (``None`` where the node is
promoted, odd count, no sibling). In the sub-floor plain mode
``group_leaf_hashes`` and ``group_sum`` are ``None`` and
``main_proof`` is the leaf-level proof with direction bits. The
direction bit is carried by the proof itself — the standalone
verifier (``src/bankproof/verify.py``) never consults the bank's
leaf list.

Security notes (prototype): SHA-256, negative balances rejected.
A production version needs an audited implementation — do not use
this prototype for a real bank.

History: v0.1 hashed only leaf hashes and kept ``total`` as a
separate, unbound attribute; fixed in Dec 2026 (research round 39)
to bind (hash, sum) per node. The canonical-encoding migration and
Stage 1 grouping were applied 09/12/2026 (council phase 2, R10/R11).
"""
import hashlib
import struct

# Canonical encoding v1 (see module docstring).
ENCODING_VERSION = 1
LEAF_DOMAIN = 0
NODE_DOMAIN = 1
GROUP_DOMAIN = 2
HOLDER_SIGNATURE_DOMAIN = 3
EMPTY_DOMAIN = 4

# Stage 1 k-anonymity floor (consensus §2.2): groups of exactly 16.
K_ANONYMITY = 16

ID_DOMAIN_STRING = b"bankproof-id-v1"
U64_MAX = 2**64

# Default snapshot salt: 32 zero bytes. Deterministic, so the demo
# root is reproducible; a real snapshot MUST use a fresh random
# 32-byte salt per snapshot, published in the proof object.
DEFAULT_SNAPSHOT_SALT = b"\x00" * 32


def _hash(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def derive_account_id(account_ref: str, snapshot_salt: bytes) -> bytes:
    """Canonical 16-byte account id for a snapshot.

    First 16 bytes of ``SHA-256("bankproof-id-v1" || snapshot_salt ||
    canonical_account_ref)`` where the reference is UTF-8. The salt
    is part of the derivation, so ids are re-pseudonymised every
    snapshot and cannot be correlated across snapshots by the id
    alone.
    """
    if len(snapshot_salt) != 32:
        raise ValueError("snapshot_salt must be exactly 32 bytes")
    return _hash(ID_DOMAIN_STRING + snapshot_salt
                 + account_ref.encode("utf-8"))[:16]


def _leaf_hash(account_id: bytes, balance: int) -> bytes:
    if len(account_id) != 16:
        raise ValueError("account_id must be exactly 16 bytes")
    if not 0 <= balance < U64_MAX:
        raise ValueError("balance must fit in u64")
    return _hash(struct.pack(">I", LEAF_DOMAIN) + account_id
                 + struct.pack(">Q", balance))


def _node_hash(left: bytes, left_sum: int, right: bytes, right_sum: int) -> bytes:
    if len(left) != 32 or len(right) != 32:
        raise ValueError("child hashes must be 32 bytes")
    if not 0 <= left_sum < U64_MAX or not 0 <= right_sum < U64_MAX:
        raise ValueError("child sums must fit in u64")
    if left_sum + right_sum >= U64_MAX:
        raise ValueError("node sum overflows u64")
    return _hash(struct.pack(">I", NODE_DOMAIN) + left
                 + struct.pack(">Q", left_sum)
                 + right + struct.pack(">Q", right_sum))


def _group_root(leaf_hashes: list[bytes], group_sum: int) -> bytes:
    """Flat commitment to a group of >=16 leaves: hashes + sum, no balances."""
    if len(leaf_hashes) < K_ANONYMITY:
        raise ValueError("group below k-anonymity floor")
    if group_sum < 0:
        raise ValueError("negative group sum rejected")
    return _hash(struct.pack(">I", GROUP_DOMAIN)
                 + struct.pack(">I", len(leaf_hashes))
                 + b"".join(leaf_hashes)
                 + struct.pack(">Q", group_sum))


def _empty_root() -> tuple[bytes, int]:
    """Canonical root of the empty tree: domain-separated, sum 0."""
    return (_hash(struct.pack(">I", EMPTY_DOMAIN) + b"empty"), 0)


def _next_level(level: list[tuple[bytes, int]]) -> list[tuple[bytes, int]]:
    nxt: list[tuple[bytes, int]] = []
    for i in range(0, len(level), 2):
        if i + 1 < len(level):
            lh, ls = level[i]
            rh, rs = level[i + 1]
            nxt.append((_node_hash(lh, ls, rh, rs), ls + rs))
        else:
            nxt.append(level[i])  # odd node promoted unchanged
    return nxt


def _build_levels(nodes: list[tuple[bytes, int]]) -> list[list[tuple[bytes, int]]]:
    """Fold (hash, sum) pairs level by level; returns all levels.

    levels[0] is the input level, levels[-1] is [(root, total)].
    The empty input yields [] (the caller uses _empty_root()).
    """
    if not nodes:
        return []
    levels = [list(nodes)]
    while len(levels[-1]) > 1:
        levels.append(_next_level(levels[-1]))
    return levels


def _partition_groups(n: int, size: int = K_ANONYMITY) -> list[tuple[int, int]]:
    """(start, length) of each group for n leaves, in order.

    Groups of exactly ``size`` leaves; the last group has
    ``size``..``2*size-1`` leaves (the remainder merges with the
    previous group). Returns [] when n < size (sub-floor: no groups).
    """
    if n < size:
        return []
    groups: list[tuple[int, int]] = []
    start = 0
    remaining = n
    while remaining > 0:
        if remaining <= 2 * size - 1:
            groups.append((start, remaining))
            break
        groups.append((start, size))
        start += size
        remaining -= size
    return groups


def _group_count(n: int, size: int = K_ANONYMITY) -> int:
    """``len(_partition_groups(n, size))`` in O(1), without the list.

    The verifier needs only the count, and there ``n`` is a leaf
    count DECLARED by an untrusted proof object: materialising the
    partition made a one-line object claiming 10**12 leaves (with a
    single group root actually supplied) allocate tuples until the
    process was OOM-killed, and 160M declared leaves cost ~3s of
    CPU before the count mismatch was even reported (measured
    2026-12-18, round 327). Counting must never cost more than the
    data actually supplied. ``_partition_groups`` itself stays for
    tree building, where ``n`` is the real leaf list length.
    """
    if n < size:
        return 0
    return (n - size) // size + 1


def _proof_for_index(levels: list[list[tuple[bytes, int]]],
                     idx: int) -> list[tuple[str, str, int] | None]:
    """Direction-bit proof for the node at index ``idx`` of levels[0].

    One entry per level: ``(direction, sibling_hash_hex, sibling_sum)``
    where direction is "R" when the node is a left child (sibling on
    the right) and "L" when it is a right child; ``None`` where the
    node is promoted (odd count, no sibling).
    """
    proof: list[tuple[str, str, int] | None] = []
    for level in levels[:-1]:
        sibling = idx ^ 1
        if sibling < len(level):
            direction = "R" if idx % 2 == 0 else "L"
            proof.append((direction, level[sibling][0].hex(), level[sibling][1]))
        else:
            proof.append(None)
        idx //= 2
    return proof


class MerkleSumTree:
    def __init__(self, balances: dict[str, int], *,
                 snapshot_salt: bytes = DEFAULT_SNAPSHOT_SALT,
                 min_group: int = K_ANONYMITY):
        """balances: pseudonymous account ref -> balance in minor units.

        ``snapshot_salt`` is the public 32-byte per-snapshot salt: it
        drives both the canonical id derivation and the leaf
        permutation, so groups are remade every snapshot. ``min_group``
        is the k-anonymity floor (default 16); snapshots with fewer
        accounts than the floor are built as a plain leaf-level tree
        and publish ``privacy_floor_met = False``.
        """
        if len(snapshot_salt) != 32:
            raise ValueError("snapshot_salt must be exactly 32 bytes")
        if min_group < 2:
            raise ValueError("min_group must be at least 2")
        if any(not isinstance(v, int) or isinstance(v, bool)
               or v < 0 or v >= U64_MAX for v in balances.values()):
            raise ValueError("liability balance must be an integer "
                             "fitting in u64 and be non-negative")
        self.snapshot_salt = snapshot_salt
        self.min_group = min_group
        self._ids: dict[str, bytes] = {
            ref: derive_account_id(ref, snapshot_salt) for ref in balances
        }
        # Leaves in canonical order: sorted by the 16-byte id.
        self.leaves = sorted(balances.items(),
                             key=lambda kv: (self._ids[kv[0]], kv[0]))
        leaf_entries = [(self._ids[ref], bal, _leaf_hash(self._ids[ref], bal))
                        for ref, bal in self.leaves]

        self.grouped: bool = False
        self._group_list: list[list[tuple[bytes, str, int, bytes]]] = []
        self._group_pos: dict[str, tuple[int, int]] = {}
        self._plain_index: dict[str, int] = {}

        if not leaf_entries:
            self.root, self.total = _empty_root()
            self._levels: list[list[tuple[bytes, int]]] = []
            self.k_anonymity = 0
            self.privacy_floor_met = False
        elif len(leaf_entries) < min_group:
            # Sub-floor: plain leaf-level tree, no grouping.
            # Root of a 1-leaf tree is the leaf hash; proof is empty.
            self._levels = _build_levels([(h, b) for _, b, h in leaf_entries])
            self.root, self.total = self._levels[-1][0]
            self._plain_index = {ref: i for i, (ref, _) in enumerate(self.leaves)}
            self.k_anonymity = len(leaf_entries)
            self.privacy_floor_met = False
        else:
            # Stage 1: permute by H(snapshot_salt || account_id), group.
            permuted = sorted(
                [(ref, bal, h) for (id_bytes, bal, h), (ref, _)
                 in zip(leaf_entries, self.leaves, strict=True)],
                key=lambda t: (_hash(snapshot_salt + self._ids[t[0]]),
                               self._ids[t[0]]))
            group_nodes: list[tuple[bytes, int]] = []
            for start, length in _partition_groups(len(permuted), min_group):
                group = [(self._ids[ref], ref, bal, h)
                         for ref, bal, h in permuted[start:start + length]]
                gidx = len(self._group_list)
                for pos, (_, ref, _, _) in enumerate(group):
                    self._group_pos[ref] = (gidx, pos)
                self._group_list.append(group)
                group_sum = sum(bal for _, _, bal, _ in group)
                group_nodes.append(
                    (_group_root([h for _, _, _, h in group], group_sum),
                     group_sum))
            self._levels = _build_levels(group_nodes)
            self.root, self.total = self._levels[-1][0]
            self.grouped = True
            self.k_anonymity = min_group
            self.privacy_floor_met = True

    @property
    def root_hex(self) -> str:
        return self.root.hex()

    @property
    def tree_depth(self) -> int:
        """Edges from a main-tree leaf (group, or leaf in plain mode) to the root.

        0 for a single-group / single-leaf / empty tree.
        """
        return len(self._levels) - 1 if self._levels else 0

    def inclusion_proof(self, account_id: str
                        ) -> tuple[list[str] | None, int | None,
                                   list[tuple[str, str, int] | None]] | None:
        """Two-part inclusion proof for an account (see module docstring).

        Returns ``(group_leaf_hashes, group_sum, main_proof)``: the
        leaf hashes of the account's group (hex, no balances) and the
        group sum, plus the direction-bit Merkle-sum proof of the
        group up to the root. In sub-floor plain mode the group part
        is ``(None, None)`` and ``main_proof`` is the leaf-level
        proof. Returns None for an unknown account.
        """
        if account_id not in self._ids:
            return None
        if self.grouped:
            gidx, _pos = self._group_pos[account_id]
            group = self._group_list[gidx]
            group_leaf_hashes = [h.hex() for _, _, _, h in group]
            group_sum = sum(bal for _, _, bal, _ in group)
            main_proof = _proof_for_index(self._levels, gidx)
            return (group_leaf_hashes, group_sum, main_proof)
        if not self._levels:
            return None
        idx = self._plain_index[account_id]
        return (None, None, _proof_for_index(self._levels, idx))

    def verify_inclusion(self, account_id: str, balance: int,
                         proof: tuple[list[str] | None, int | None,
                                      list[tuple[str, str, int] | None]] | None
                         ) -> bool:
        """Recompute root hash AND total from leaf + proof (wrapper).

        Delegates to the standalone verifier in ``verify.py``, which
        never consults the bank's leaf list; this method only maps
        the account ref to its canonical 16-byte id.
        """
        if proof is None or account_id not in self._ids:
            return False
        from .verify import verify_inclusion as _standalone_verify
        return _standalone_verify(self.root_hex, self.total,
                                  self._ids[account_id], balance, proof)
