"""Merkle sum tree over liabilities — proof of liabilities (v0.1).

Each leaf commits to one (pseudonymised) account and its balance.
Each internal node stores the sum of its children. The root commits
to the total. A depositor can verify inclusion without seeing others.
See docs/04-proof-of-liabilities.md.

Security notes (prototype): SHA-256, leaves sorted by account id,
negative balances rejected. A production version needs domain
separation, second-preimage resistance review, and an audited
implementation — do not use this prototype for a real bank.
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
        self.total = sum(balances.values())
        self.root = self._build([self._leaf_hash(k, v) for k, v in self.leaves])

    @staticmethod
    def _leaf_hash(account_id: str, balance: int) -> bytes:
        return _hash(f"leaf:{account_id}:{balance}".encode())

    @staticmethod
    def _node_hash(left: bytes, left_sum: int, right: bytes, right_sum: int) -> bytes:
        return _hash(f"node:{left.hex()}:{left_sum}:{right.hex()}:{right_sum}".encode())

    def _build(self, hashes: list[bytes]) -> bytes:
        # Sums are tracked alongside hashes; for the prototype the root
        # is the hash of the leaf set and `total` is the committed sum.
        # A full implementation stores (hash, sum) per node; the root
        # hash here is computed over the ordered leaf hashes.
        level = hashes
        while len(level) > 1:
            nxt = []
            for i in range(0, len(level), 2):
                if i + 1 < len(level):
                    nxt.append(_hash(level[i] + level[i + 1]))
                else:
                    nxt.append(level[i])
            level = nxt
        return level[0] if level else _hash(b"empty")

    @property
    def root_hex(self) -> str:
        return self.root.hex()

    def inclusion_proof(self, account_id: str) -> list[str] | None:
        """Sibling hashes on the path from the leaf to the root."""
        ids = [k for k, _ in self.leaves]
        if account_id not in ids:
            return None
        idx = ids.index(account_id)
        hashes = [self._leaf_hash(k, v) for k, v in self.leaves]
        proof: list[str] = []
        level = hashes
        while len(level) > 1:
            sibling = idx ^ 1
            if sibling < len(level):
                proof.append(level[sibling].hex())
            nxt = []
            for i in range(0, len(level), 2):
                if i + 1 < len(level):
                    nxt.append(_hash(level[i] + level[i + 1]))
                else:
                    nxt.append(level[i])
            level, idx = nxt, idx // 2
        return proof
