"""Mechanical parity checks for the multilingual READMEs (round 282).

The rules these tests enforce are stated in
docs/23-multilingual-docs.md: the honest-limit paragraph, the
not-a-bank / not-a-guarantee statements and the licence statements
must appear in every language; every README links to the other
three; a test count stated in more than one README must agree
across all of them (a stale number in one language fails here).

Mutation check (by construction): deleting any README fails
test_all_four_readmes_exist; removing the honest-limit paragraph
from any README fails test_each_readme_has_honest_limit_markers;
changing the stated test count in one README only fails
test_stated_test_counts_agree_across_readmes.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

READMES = {
    "en": "README.md",
    "pt-BR": "README.pt-BR.md",
    "es": "README.es.md",
    "fr": "README.fr.md",
}

# Language-specific key phrases of the honest-limit paragraph:
# only Invariant 8 binds an adversarial reporter; the asset side is
# attestation, not proof; a lying/omitting/rewriting bank can still
# publish a PASS.
HONEST_LIMIT_MARKERS = {
    "en": ["only Invariant 8", "not proof", "can still publish a PASS"],
    "pt-BR": ["só o Invariante 8", "não é prova", "ainda pode publicar um PASS"],
    "es": ["solo el Invariante 8", "no es una prueba", "aún puede publicar un PASS"],
    "fr": ["seul l'Invariant 8", "n'est pas une preuve", "peut encore publier un PASS"],
}

NOT_A_BANK_MARKERS = {
    "en": ["It is not a bank", "not a guarantee"],
    "pt-BR": ["Não é um banco", "não é uma garantia"],
    "es": ["No es un banco", "no es una garantía"],
    "fr": ["Ce n'est pas une banque", "n'est pas une garantie"],
}

# Phrase stating the technical docs are in English / English is
# canonical, required in each translated README.
ENGLISH_CANONICAL_MARKERS = {
    "pt-BR": "documentação técnica completa está em inglês",
    "es": "documentación técnica completa está en inglés",
    "fr": "documentation technique complète est en anglais",
}

# Stated test counts, per language: "219 tests passing",
# "219 testes passando", "219 pruebas superadas", "219 tests réussis".
TEST_COUNT_RE = re.compile(
    r"(\d+)\s+(?:tests passing|testes passando|pruebas superadas|tests réussis)"
)


def _read(lang):
    return (ROOT / READMES[lang]).read_text(encoding="utf-8")


def test_all_four_readmes_exist():
    for lang, name in READMES.items():
        assert (ROOT / name).is_file(), f"missing README for {lang}: {name}"


def test_each_readme_links_to_other_three():
    for lang in READMES:
        text = _read(lang)
        for other_lang, other_name in READMES.items():
            if other_lang == lang:
                continue
            assert f"]({other_name})" in text, (
                f"{READMES[lang]} does not link to {other_name}"
            )


def test_each_readme_has_honest_limit_markers():
    for lang, markers in HONEST_LIMIT_MARKERS.items():
        text = _read(lang)
        for marker in markers:
            assert marker in text, f"{READMES[lang]} missing: {marker!r}"


def test_each_readme_states_not_a_bank_not_a_guarantee():
    for lang, markers in NOT_A_BANK_MARKERS.items():
        text = _read(lang)
        for marker in markers:
            assert marker in text, f"{READMES[lang]} missing: {marker!r}"


def test_each_readme_mentions_licences():
    for lang in READMES:
        text = _read(lang)
        assert "MIT" in text, f"{READMES[lang]} does not mention MIT"
        assert "CC0" in text, f"{READMES[lang]} does not mention CC0"


def test_stated_test_counts_agree_across_readmes():
    counts = {}
    for lang in READMES:
        found = TEST_COUNT_RE.findall(_read(lang))
        if found:
            counts[lang] = {int(n) for n in found}
    stated = set().union(*counts.values()) if counts else set()
    assert len(stated) <= 1, f"stale/mismatched test counts: {counts}"


def test_translated_readmes_state_english_canonical():
    for lang, marker in ENGLISH_CANONICAL_MARKERS.items():
        assert marker in _read(lang), f"{READMES[lang]} missing: {marker!r}"


def test_docs23_exists_and_lists_all_languages():
    path = ROOT / "docs" / "23-multilingual-docs.md"
    assert path.is_file(), "docs/23-multilingual-docs.md missing"
    text = path.read_text(encoding="utf-8")
    for name in READMES.values():
        assert name in text, f"docs/23 does not list {name}"
    for lang in ("English", "Português", "Español", "Français"):
        assert lang in text, f"docs/23 does not list language {lang}"
