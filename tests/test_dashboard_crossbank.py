"""Static dashboard cross-bank + M1-proxy sections (round 286).

The dashboard generator embeds the structured cross-bank comparison
(docs/21) and M1 proxy (docs/22) forms verbatim in the page DATA and
the page renders them — no second arithmetic. These tests pin that:
the embedded sections equal a fresh build from the emulated fixtures,
missing/partial/not-comparable honesty states survive into the page
data, the honest-limit markers are on the generated page, and the
page stays self-contained (no external URLs).

Mutation check (by construction): dropping either section from
``build_data`` fails the fresh-build equality test; interpolating a
missing cell fails the null-value test; presenting a partial proxy
as a system total fails the PARTIAL test; adding an external
src/href fails the self-contained test.
"""

import importlib.util
import json
import re
from pathlib import Path

import pytest

from bankproof import crossbank, m1proxy

ROOT = Path(__file__).resolve().parent.parent


def _load_generator():
    spec = importlib.util.spec_from_file_location(
        "dashboard_generate", ROOT / "dashboard" / "generate.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def dashboard_data():
    return _load_generator().build_data()


@pytest.fixture(scope="module")
def page_html():
    return (ROOT / "dashboard" / "index.html").read_text(encoding="utf-8")


def test_data_matches_fresh_fixture_build(dashboard_data):
    entries = crossbank.emulated_fixture()
    assert dashboard_data["cross_bank"] == \
        crossbank.build_cross_bank_comparison(entries)
    assert dashboard_data["m1_proxy"] == m1proxy.build_m1_proxy(
        entries,
        reference_monthly=dict(m1proxy.SYNTHETIC_REFERENCE_MONTHLY),
        reference_label=m1proxy.SYNTHETIC_REFERENCE_LABEL)


def test_embedded_page_data_matches_generator(dashboard_data, page_html):
    match = re.search(r"const DATA = (\{.*?\});\nconst \$",
                      page_html, re.S)
    assert match, "embedded DATA not found in dashboard/index.html"
    embedded = json.loads(match.group(1))
    assert embedded["cross_bank"] == dashboard_data["cross_bank"]
    assert embedded["m1_proxy"] == dashboard_data["m1_proxy"]


def test_crossbank_missing_cells_and_no_ranking(dashboard_data):
    cb = dashboard_data["cross_bank"]
    assert cb["emulated"] is True
    assert len(cb["institutions"]) >= 2
    states = {cell["state"] for inst in cb["institutions"]
              for cell in inst["coverage"]}
    assert {"MISSING_PUBLICATION", "AFTER_LAST_PUBLICATION",
            "BEFORE_FIRST_PUBLICATION"} <= states
    for inst in cb["institutions"]:
        assert "FICTIONAL - NOT A REAL BANK" in inst["label"]
        for cells in inst["series"].values():
            for cell in cells:
                if cell["state"] != "PUBLISHED":
                    assert cell["value"] is None  # never interpolated
        assert sum(inst["exception_counts"].values()) == \
            len(inst["exceptions"])
    assert any(inst["exceptions"] for inst in cb["institutions"])
    assert cb["ranking"] is None
    assert cb["composite_score"] is None
    assert cb["ranking_note"].startswith(
        "No ranking and no composite score")


def test_m1proxy_coverage_honesty(dashboard_data):
    px = dashboard_data["m1_proxy"]
    cb = dashboard_data["cross_bank"]
    assert px["is_bcb_m1"] is False
    assert px["participants"] == [inst["institution_id"]
                                  for inst in cb["institutions"]]
    coverage = {row["coverage_state"] for row in px["rows"]}
    assert coverage == {"FULL", "PARTIAL"}
    for row in px["rows"]:
        assert row["proxy_minor"] == sum(
            row["contributions"][i] for i in row["included"])
        if row["is_partial"]:
            assert row["missing"]
            assert "not a system total" in row["proxy_label"]
            for missing in row["missing"]:
                assert row["contributions"][
                    missing["institution_id"]] is None
    assert any(row["flow"]["state"] == "NOT_COMPARABLE"
               and row["flow"]["change_minor"] is None
               for row in px["rows"])
    assert "SYNTHETIC reference" in px["reference"]["label"]
    assert "not a BCB figure" in px["reference"]["label"]


def test_page_sections_and_honest_limit_markers(page_html):
    for marker in (
            "Cross-bank comparison — same rules, same format (emulated)",
            "Daily verifiable M1 proxy",
            "Emulated, fictional institutions — not real",
            "no claim about any real institution",
            "Real institutions publishing in this format is a deployment",
            "No ranking and no composite score — deliberately",
            "MISSING_PUBLICATION",
            "AFTER_LAST_PUBLICATION",
            "Not BCB M1",
            "is_bcb_m1: false",
            "PARTIAL",
            "never a system",
            "NOT_COMPARABLE",
            'id="crossbank-coverage"',
            'id="crossbank-latest"',
            'id="crossbank-exceptions"',
            'id="m1proxy-rows"',
            'id="m1proxy-exceptions"',
    ):
        assert marker in page_html, marker


def test_page_is_self_contained_no_external_urls(page_html):
    assert not re.search(r'(src|href)\s*=\s*"https?:', page_html, re.I)
    assert "http://" not in page_html
    assert "https://" not in page_html
