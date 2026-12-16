"""BankProof 1.0.0 — reference implementation (synthetic data only).

Computes Basel III ratios from a reported snapshot and proves
liabilities with a Merkle sum tree. See docs/02-formal-model.md.
"""
from .ratios import Snapshot, check_snapshot
from .merkle import MerkleSumTree

__all__ = ["Snapshot", "check_snapshot", "MerkleSumTree"]
__version__ = "1.0.0"
