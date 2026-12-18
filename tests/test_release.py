"""Release discipline: version, changelog and roadmap agree (v1.0)."""
import re
from pathlib import Path

import bankproof

ROOT = Path(__file__).resolve().parent.parent


def test_versions_agree():
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    match = re.search(r'^version = "([^"]+)"', pyproject, re.M)
    assert match, "pyproject version missing"
    assert match.group(1) == bankproof.__version__ == "1.0.3"


def test_changelog_top_entry_is_current_version_with_limits():
    text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    first = re.search(r"^## \[([^\]]+)\]", text, re.M)
    assert first and first.group(1) == bankproof.__version__
    for marker in ("not sent", "post-v1.0", "emulated",
                   "ScorpionCodeBr"):
        assert marker in text, f"CHANGELOG missing: {marker!r}"


def test_roadmap_v1_closed_with_post_v1_limits():
    text = (ROOT / "ROADMAP.md").read_text(encoding="utf-8")
    assert "v1.0 denominator closed" in text
    assert "25/25" in text
    assert "post-v1.0 limits" in text
