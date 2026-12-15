"""Daily verifiable M1 proxy form (emulated participating system).

ROADMAP v1.0: "Real-time money aggregates: a participating banking
system publishes a daily, verifiable M1 proxy — proven demand
deposits per bank, summed — alongside the BCB's monthly M1–M4, so
the market can see stock and flow together." This module is that
form over one or more exported pilot bundles
(``bankproof-pilot-bundle-v1``), each optionally with the emulated
auditor attestation bound to it.

What is summed, exactly: each publishing institution's proven
demand deposits for that publication date — the supervisor form's
BP-4 row (``reconciliation.demand_deposits_total``, committed in
the canonical snapshot hash and inside the Merkle-committed
liabilities tree), reused from ``supervisor.py`` so the aggregate
has one definition, not a second arithmetic. Amounts are integer
minor units end to end; the only division (coverage/flow basis
points) is exact integer floor arithmetic, never binary float.

Coverage honesty — the rule this slice exists for. The date axis is
the union of publication dates (the cross-bank alignment, round
280). For every date the form states which institutions are
included and which are missing (with the cross-bank cell state:
before first / missing / after last publication). A date where not
every participant published is labelled ``PARTIAL`` and its sum is
a partial sum of the named included institutions — never presented
as a system total. Missing contributions are ``None``: never
interpolated, never carried forward (there is deliberately no
carry-forward field; a stale value dressed as today's stock is
exactly the dishonesty a daily proof must not commit). Even a
``FULL`` date is only the *participating* system's proven demand
deposits: it excludes paper money in the hands of the public and
every non-participating institution, so it is a proxy alongside
the BCB's monthly M1 (docs/10 §10.3), never M1 itself.

Flow honesty: the day-over-day change against the previous aligned
date is computed only when the included set is identical on both
dates (same coverage, so the difference is money movement, not a
change in who showed up). Otherwise the flow is explicitly
``NOT_COMPARABLE`` with the reason. The calendar interval is
stated, so a change spanning a publication gap is not read as one
day's flow.

Reference comparison: an optional monthly reference series may be
supplied as input data (``{"YYYY-MM": minor_units}``) — e.g. the
BCB monthly M1 a deployer transcribed, or, in every fixture here, a
synthetic series labelled synthetic. The coverage ratio
(proxy / reference, bps) is computed only for dates whose month
has a supplied reference value; no reference is fetched, invented
or carried across months. A proxy above its reference is flagged
``PROXY_EXCEEDS_REFERENCE`` (a published inconsistency to explain —
wrong reference month, wrong units, or a proof problem), never
silently capped at 100%.

Exceptions (publication gaps, reconciliation breaks, open suspense,
linkage failures, minima flags, auditor disputes) are carried
through per institution and per date from the supervisor form,
unchanged — a clean-looking aggregate over a broken institution
would be the worst output this module could produce.

Fail-closed: empty input, a duplicate institution id, the same
bundle under two ids, mixed currencies (across or within bundles),
a bundle naming more than one institution, duplicate publication
dates, a missing/non-integer/negative proven-deposits value, an
attestation not bound to its bundle, or a malformed reference
series all raise instead of rendering an aggregate.

Honest limits: a *form* over synthetic publications. Real
institutions publishing daily, a real BCB reference feed, and a
market or supervisor using the series are deployment limits under
"só nós e código" (2026-12-15), recorded — not v1.0 gates. No
claim about any real bank, and no real BCB figure, appears here.
"""
import re
from datetime import date

from .auditor import bundle_fingerprint
from .crossbank import _cell_state, emulated_fixture as _crossbank_fixture
from .supervisor import _ROWS, _row_value, build_supervisor_report

PROXY_FORMAT = "bankproof-m1-proxy-v1"

# The one definition of "proven demand deposits": supervisor row
# BP-4. Looked up, not restated, so the two forms cannot drift.
_BP4 = next(spec for rid, _label, spec, _kind in _ROWS if rid == "BP-4")
_BP4_KIND = next(kind for rid, _label, _spec, kind in _ROWS
                 if rid == "BP-4")

_MONTH_RE = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")


def _bps(num, den):
    """Exact integer floor basis points; None if not computable."""
    if den in (None, 0):
        return None
    return (num * 10000) // den


def _check_reference(reference_monthly):
    if reference_monthly is None:
        return {}
    if not isinstance(reference_monthly, dict):
        raise ValueError("reference_monthly must be a dict "
                         "{'YYYY-MM': minor_units} or None")
    for month, value in reference_monthly.items():
        if not isinstance(month, str) or not _MONTH_RE.match(month):
            raise ValueError(f"reference month {month!r} is not "
                             "'YYYY-MM'")
        if isinstance(value, bool) or not isinstance(value, int) \
                or value <= 0:
            raise ValueError(f"reference for {month} must be a "
                             "positive integer of minor units")
    return dict(reference_monthly)


def build_m1_proxy(entries, reference_monthly=None,
                   reference_label=None):
    """Structured daily M1 proxy over >=1 institutions.

    ``entries``: [{"institution_id": str, "bundle": bundle,
    "attestation": attestation-or-None}, ...] — the cross-bank
    entry shape, so the same fixture feeds both forms.
    ``reference_monthly``: optional supplied monthly reference
    series {"YYYY-MM": minor_units}; ``reference_label`` states
    its provenance (fixtures pass a synthetic label). Fail-closed
    as described in the module docstring.
    """
    if not entries:
        raise ValueError("M1 proxy needs at least one institution")
    ids = [e.get("institution_id") for e in entries]
    if any(not isinstance(i, str) or not i for i in ids):
        raise ValueError("every entry needs a non-empty institution_id")
    if len(set(ids)) != len(ids):
        raise ValueError("duplicate institution_id in proxy")
    fingerprints = [bundle_fingerprint(e["bundle"]) for e in entries]
    if len(set(fingerprints)) != len(fingerprints):
        raise ValueError("same bundle presented under two institution ids")
    reference = _check_reference(reference_monthly)

    institutions = []
    all_dates = set()
    currencies = set()
    for entry in entries:
        bundle = entry["bundle"]
        # Reuse the supervisor form per institution: same linkages,
        # minima flags, exceptions and fail-closed attestation
        # check — one definition, applied identically.
        report = build_supervisor_report(bundle,
                                         entry.get("attestation"))
        by_date = {}
        for pub in bundle["publications"]:
            obj = pub["object"]
            day = obj.get("timestamp", "")[:10]
            try:
                date.fromisoformat(day)
            except ValueError:
                raise ValueError(
                    f"{entry['institution_id']}: publication date "
                    f"{day!r} is not an ISO date") from None
            if day in by_date:
                raise ValueError(
                    f"{entry['institution_id']}: duplicate publication "
                    f"date {day}")
            deposits = _row_value(obj, _BP4, _BP4_KIND)
            if isinstance(deposits, bool) \
                    or not isinstance(deposits, int) or deposits < 0:
                raise ValueError(
                    f"{entry['institution_id']}: proven demand "
                    f"deposits on {day} missing or not a "
                    "non-negative integer of minor units")
            by_date[day] = deposits
            currencies.add(obj.get("currency"))
        labels = {p["object"].get("bank")
                  for p in bundle["publications"]}
        if len(labels) != 1:
            raise ValueError(
                f"{entry['institution_id']}: bundle publications name "
                f"{len(labels)} institutions")
        all_dates |= set(by_date)
        counts = {}
        for exc in report["exceptions"]:
            counts[exc["code"]] = counts.get(exc["code"], 0) + 1
        institutions.append({
            "institution_id": entry["institution_id"],
            "label": report["institution"],
            "currency": report["currency"],
            "bundle_fingerprint": report["bundle_fingerprint"],
            "publications": report["publications"],
            "period": report["period"],
            "exceptions": report["exceptions"],
            "exception_counts": counts,
            "auditor": report["auditor"],
            "_by_date": by_date,
        })
    if len(currencies) != 1:
        raise ValueError(f"mixed currencies in proxy: "
                         f"{sorted(str(c) for c in currencies)}")

    dates = sorted(all_dates)
    rows = []
    previous = None
    for day in dates:
        contributions = {}
        included, missing = [], []
        for inst in institutions:
            by_date = inst["_by_date"]
            if day in by_date:
                contributions[inst["institution_id"]] = by_date[day]
                included.append(inst["institution_id"])
            else:
                contributions[inst["institution_id"]] = None
                missing.append({
                    "institution_id": inst["institution_id"],
                    "state": _cell_state(day, min(by_date),
                                         max(by_date), False),
                })
        proxy = sum(contributions[i] for i in included)
        full = not missing
        interval = None if previous is None else (
            date.fromisoformat(day)
            - date.fromisoformat(previous["date"])).days
        if previous is None:
            flow = {"state": "NO_PREVIOUS_DATE", "change_minor": None,
                    "change_bps": None, "previous_date": None,
                    "interval_days": None,
                    "reason": "first aligned date; no previous date "
                              "to compare against"}
        elif set(included) != set(previous["included"]):
            flow = {"state": "NOT_COMPARABLE", "change_minor": None,
                    "change_bps": None,
                    "previous_date": previous["date"],
                    "interval_days": interval,
                    "reason": "coverage set changed "
                              f"({previous['included']} -> {included}); "
                              "the difference would mix money "
                              "movement with who published"}
        else:
            change = proxy - previous["proxy_minor"]
            flow = {"state": "COMPARABLE", "change_minor": change,
                    "change_bps": _bps(change, previous["proxy_minor"]),
                    "previous_date": previous["date"],
                    "interval_days": interval,
                    "reason": None}
        month = day[:7]
        ref_value = reference.get(month)
        flags = []
        if ref_value is not None and proxy > ref_value:
            flags.append("PROXY_EXCEEDS_REFERENCE")
        row = {
            "date": day,
            "contributions": contributions,
            "included": included,
            "missing": missing,
            "coverage_state": "FULL" if full else "PARTIAL",
            "is_partial": not full,
            "proxy_minor": proxy,
            "proxy_label": (
                "participating-system proven demand deposits "
                "(full coverage of participants)"
                if full else
                "PARTIAL sum of included institutions only — "
                "not a system total"),
            "flow": flow,
            "reference": {
                "month": month,
                "value_minor": ref_value,
                "coverage_bps": _bps(proxy, ref_value),
                "label": reference_label if ref_value is not None
                         else None,
            },
            "flags": flags,
            "exceptions": [
                {"institution_id": inst["institution_id"], **exc}
                for inst in institutions
                for exc in inst["exceptions"] if exc["date"] == day],
        }
        rows.append(row)
        previous = row

    for inst in institutions:
        del inst["_by_date"]
    return {
        "format": PROXY_FORMAT,
        "emulated": True,
        "currency": currencies.pop(),
        "participants": ids,
        "dates": dates,
        "rows": rows,
        "institutions": institutions,
        "reference": {
            "supplied": bool(reference),
            "label": reference_label,
            "months": sorted(reference),
        },
        # Stated, not implied: see module docstring.
        "is_bcb_m1": False,
        "proxy_note": "Daily verifiable proxy = proven demand "
                      "deposits of the participating institutions "
                      "that published that date. It excludes paper "
                      "money in the hands of the public and every "
                      "non-participant, so it is not the BCB's M1; "
                      "partial-coverage dates are labelled PARTIAL "
                      "and never presented as a system total; "
                      "missing contributions are never interpolated "
                      "or carried forward.",
    }


def _fmt_bps(value):
    return "—" if value is None else f"{value / 100:.2f}%"


def render_m1_proxy(proxy):
    """Deterministic Markdown rendering of build_m1_proxy."""
    lines = [
        "# Daily verifiable M1 proxy — participating system "
        "(emulated, fictional institutions, NOT BCB M1)",
        "",
        f"Currency: {proxy['currency']} (amounts in minor units). "
        "Every institution is synthetic and labelled fictional; no "
        "claim about any real bank is made or implied, and no real "
        "BCB figure appears here.",
        "",
        proxy["proxy_note"],
        "",
        "## Participants",
        "",
        "| Id | Institution | Publications | Period | Exceptions | "
        "Auditor |",
        "|---|---|---|---|---|---|",
    ]
    for inst in proxy["institutions"]:
        exc = (", ".join(f"{code}×{n}" for code, n in
                         sorted(inst["exception_counts"].items()))
               or "none")
        auditor = ("not attested" if inst["auditor"] is None else
                   f"check {inst['auditor']['attestation_check']}, "
                   f"disputed {inst['auditor']['status_counts']['DISPUTED']}")
        lines.append(
            f"| {inst['institution_id']} | {inst['label']} | "
            f"{inst['publications']} | {inst['period']['from']} to "
            f"{inst['period']['to']} | {exc} | {auditor} |")
    if proxy["reference"]["supplied"]:
        lines += ["", f"Monthly reference supplied as input "
                      f"({proxy['reference']['label']}); coverage = "
                      "proxy / reference for that month, computed "
                      "only where a reference value was supplied. On "
                      "PARTIAL dates it is the coverage of the "
                      "partial sum, not of the system."]
    lines += ["", "## Daily proxy (stock) and flow", "",
              "| Date | Coverage | Included | Missing | Proxy "
              "(minor units) | Flow vs previous aligned date | "
              "Reference coverage |",
              "|---|---|---|---|---|---|---|"]
    for row in proxy["rows"]:
        missing = (", ".join(f"{m['institution_id']} ({m['state']})"
                             for m in row["missing"]) or "—")
        flow = row["flow"]
        if flow["state"] == "COMPARABLE":
            flow_text = (f"{flow['change_minor']:+,} "
                         f"({_fmt_bps(flow['change_bps'])}) over "
                         f"{flow['interval_days']} day(s) since "
                         f"{flow['previous_date']}")
        elif flow["state"] == "NOT_COMPARABLE":
            flow_text = "NOT COMPARABLE — coverage set changed"
        else:
            flow_text = "— (first aligned date)"
        ref = row["reference"]
        ref_text = ("— (no reference supplied for "
                    f"{ref['month']})" if ref["value_minor"] is None
                    else f"{_fmt_bps(ref['coverage_bps'])} of "
                         f"{ref['month']} reference")
        if row["flags"]:
            ref_text += " ⚠ " + ", ".join(row["flags"])
        lines.append(
            f"| {row['date']} | {row['coverage_state']} | "
            f"{', '.join(row['included'])} | {missing} | "
            f"{row['proxy_minor']:,} | {flow_text} | {ref_text} |")
    lines += ["", "Partial rows are partial sums of the included "
                  "institutions only — never a system total. "
                  "Missing contributions are not interpolated or "
                  "carried forward.", "",
              "## Exceptions by date (carried through, never "
              "averaged away)", ""]
    any_exc = False
    for row in proxy["rows"]:
        for exc in row["exceptions"]:
            any_exc = True
            lines.append(f"- {row['date']} {exc['institution_id']} "
                         f"**{exc['code']}**: {exc['detail']}")
    if not any_exc:
        lines.append("No exceptions in this period. Stated "
                     "explicitly; silence is never the report.")
    lines += ["", "Re-verify from each exported bundle "
              "(`bankproof-pilot-bundle-v1`): recompute each "
              "canonical hash, Merkle-sum root and reconciliation "
              "arithmetic, take each institution's proven demand "
              "deposits (supervisor row BP-4), then this table. "
              "Emulated throughout; real institutions publishing "
              "daily and a real BCB reference feed are deployment "
              "limits, not claims made here.", ""]
    return "\n".join(lines)


# Synthetic monthly reference for the fixture only — invented for
# form rehearsal, labelled synthetic wherever it appears, and NOT
# a BCB figure (no real BCB value is fetched or stated here).
SYNTHETIC_REFERENCE_MONTHLY = {"2026-12": 120_000_000_00}
SYNTHETIC_REFERENCE_LABEL = ("SYNTHETIC reference invented for form "
                             "rehearsal — not a BCB figure")


def emulated_fixture():
    """Cross-bank fixture (round 280) + synthetic reference.

    A clean, B break/suspense/below-minimum, C late start + skipped
    day — so the proxy exercises full and partial coverage, a
    not-comparable flow and carried-through exceptions. Returns
    (entries, reference_monthly, reference_label).
    """
    return (_crossbank_fixture(), dict(SYNTHETIC_REFERENCE_MONTHLY),
            SYNTHETIC_REFERENCE_LABEL)


def main():
    entries, reference, label = emulated_fixture()
    print(render_m1_proxy(build_m1_proxy(
        entries, reference_monthly=reference, reference_label=label)))


if __name__ == "__main__":
    main()
