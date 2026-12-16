"""Mechanical checks for the formal-engagement package (round 283).

The rules these tests enforce are stated in
docs/24-formal-engagement.md: the package is prepared material
that has not been sent; sending/reply/acceptance by the Basel
Committee, the BCB or any supervisor is a post-v1.0 honest limit,
not a gate; authorship is anonymous/pseudonymous with no invented
endorser or signatory; the honest-limit paragraph appears in
full; no personal-data pattern (email address, CPF-like number)
appears; and the ROADMAP v1.0 bullet references docs/24.

Mutation check (by construction): deleting docs/24 fails
test_formal_engagement_doc_exists; removing the honest-limit
paragraph fails test_honest_limit_markers_present; deleting the
"not been sent" status fails test_not_sent_post_v1_limit_markers;
removing the pseudonymous authorship fails
test_anonymous_authorship_markers; inserting an email address or
a CPF-like number fails test_no_personal_data_patterns; removing
the docs/24 reference from ROADMAP.md fails
test_roadmap_bullet_references_docs24; dropping a NOT PUBLISHED
element from the mapping fails
test_mapping_names_not_published_elements.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOC = ROOT / "docs" / "24-formal-engagement.md"

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
CPF_RE = re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b")


def _text():
    return DOC.read_text(encoding="utf-8")


def test_formal_engagement_doc_exists():
    assert DOC.is_file(), "docs/24-formal-engagement.md missing"
    assert len(_text()) > 2000, "docs/24 is implausibly short"


def test_honest_limit_markers_present():
    text = _text()
    for marker in (
        "only Invariant 8",
        "Invariants 1–7",
        "attestation by named signatories, not proof",
        "can still publish a PASS",
        "not a guarantee",
        "not a bank",
    ):
        assert marker in text, f"docs/24 missing honest-limit marker: {marker!r}"


def test_not_sent_post_v1_limit_markers():
    text = _text()
    for marker in (
        "has not been sent",
        "post-v1.0 honest limit",
        "not a gate",
        "No channel has been used",
        "no reply is awaited",
    ):
        assert marker in text, f"docs/24 missing not-sent marker: {marker!r}"


def test_anonymous_authorship_markers():
    text = _text()
    for marker in (
        "anonymous / pseudonymous",
        "The BankProof Contributors",
        "No endorser or signatory is invented",
    ):
        assert marker in text, f"docs/24 missing authorship marker: {marker!r}"


def test_no_personal_data_patterns():
    text = _text()
    assert "@" not in text, "docs/24 contains an '@' (possible email address)"
    assert not EMAIL_RE.search(text), "docs/24 contains an email-like pattern"
    assert not CPF_RE.search(text), "docs/24 contains a CPF-like pattern"


def test_mapping_names_not_published_elements():
    text = _text()
    for marker in ("KM1", "CC1/CC2", "OV1", "LIQ", "Pillar 2", "NOT PUBLISHED"):
        assert marker in text, f"docs/24 mapping missing element: {marker!r}"


def test_roadmap_bullet_references_docs24():
    roadmap = (ROOT / "ROADMAP.md").read_text(encoding="utf-8")
    assert "docs/24-formal-engagement.md" in roadmap, (
        "ROADMAP.md does not reference docs/24-formal-engagement.md"
    )
    assert "material prepared 2026-12-15 (round 283)" in roadmap, (
        "ROADMAP.md formal-engagement bullet not updated for round 283"
    )
