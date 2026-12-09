"""Merkle sum tree over liabilities — proof of liabilities (v0.1).

Each leaf commits to one (pseudonymised) account and its balance.
Each internal node stores the sum of its children, and the sum is
bound into the node hash: node_hash = H(left_hash, left_sum,
right_hash, right_sum). The root therefore commits to the total —
changing any balance, or the published total, changes the root.
A depositor can verify inclusion (and the sum along the path)
without seeing others. See docs/04-proof-of-liabilities.md.

Security notes (prototype): SHA-256, leaves sorted by account id,
negative balances rejected. A production version needs domain
separation, second-preimage resistance review, and an audited
implementation — do not use this prototype for a real bank.

Fixed in Dec 2026 (research round 39 defect): v0.1 used to hash
only leaf hashes and keep `total` as a separate, unbound attribute
(`_node_hash` was dead code, proofs carried no sibling sums), so
the docs' claim "Total is binding" was false. The tree now stores
(hash, sum) per node and `verify_inclusion` checks both the hash
path and the sum path against root and total.
"""
import hashlib


def _hash(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


class MerkleSumTree:
    def __init__(self, balances: dict[str, int]):
        """balances: pseudonymous account id -> balance in minor units."""
        if any(v < 0 for v in balances.values()):
            raise ValueError("negative liability balance rejected")
        self.leaves = sorted(balances.items())
        nodes = [(self._leaf_hash(k, v), v) for k, v in self.leaves]
        self.root, self.total = self._build(nodes)

    @staticmethod
    def _leaf_hash(account_id: str, balance: int) -> bytes:
        return _hash(f"leaf:{account_id}:{balance}".encode())

    @staticmethod
    def _node_hash(left: bytes, left_sum: int, right: bytes, right_sum: int) -> bytes:
        return _hash(f"node:{left.hex()}:{left_sum}:{right.hex()}:{right_sum}".encode())

    def _build(self, nodes: list[tuple[bytes, int]]) -> tuple[bytes, int]:
        """Fold (hash, sum) pairs level by level; returns (root_hash, total)."""
        level = nodes
        while len(level) > 1:
            level = self._next_level(level)
        return level[0] if level else (_hash(b"empty"), 0)

    @property
    def root_hex(self) -> str:
        return self.root.hex()

    def inclusion_proof(self, account_id: str) -> list[tuple[str, int] | None] | None:
        """Sibling (hash_hex, sum) pairs on the path from leaf to root.

        One entry per level: ``None`` where the node is promoted (odd
        count, no sibling), so the verifier can track the index level
        by level exactly as _build does.
        """
        ids = [k for k, _ in self.leaves]
        if account_id not in ids:
            return None
        idx = ids.index(account_id)
        level = [(self._leaf_hash(k, v), v) for k, v in self.leaves]
        proof: list[tuple[str, int] | None] = []
        while len(level) > 1:
            sibling = idx ^ 1
            if sibling < len(level):
                proof.append((level[sibling][0].hex(), level[sibling][1]))
            else:
                proof.append(None)
            level = self._next_level(level)
            idx //= 2
        return proof

    def _next_level(self, level: list[tuple[bytes, int]]) -> list[tuple[bytes, int]]:
        nxt: list[tuple[bytes, int]] = []
        for i in range(0, len(level), 2):
            if i + 1 < len(level):
                lh, ls = level[i]
                rh, rs = level[i + 1]
                nxt.append((self._node_hash(lh, ls, rh, rs), ls + rs))
            else:
                nxt.append(level[i])
        return nxt

    def verify_inclusion(self, account_id: str, balance: int,
                         proof: list[tuple[str, int] | None] | None) -> bool:
        """Recompute root hash AND total from leaf + proof.

        True only if the recomputed root matches self.root and the
        accumulated sum matches self.total — so a tampered balance,
        a tampered sibling sum, or a tampered published total fails.
        """
        if proof is None:
            return False
        ids = [k for k, _ in self.leaves]
        if account_id not in ids:
            return False
        idx = ids.index(account_id)
        h = self._leaf_hash(account_id, balance)
        s = balance
        for entry in proof:
            if entry is None:
                idx //= 2  # promoted level: no sibling, index still halves
                continue
            sib_hex, sib_sum = entry
            sh = bytes.fromhex(sib_hex)
            if idx % 2 == 0:
                h = self._node_hash(h, s, sh, sib_sum)
            else:
                h = self._node_hash(sh, sib_sum, h, s)
            s += sib_sum
            idx //= 2
        return h == self.root and s == self.total
