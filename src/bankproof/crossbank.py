"""Cross-bank comparison dashboard form (emulated institutions).

ROADMAP v1.0: "cross-bank comparison dashboard (same rules, same
format)". This module is that form over two or more exported pilot
bundles (``bankproof-pilot-bundle-v1``), each optionally with the
emulated auditor attestation bound to it: the same KM1-style rows
and ratios as the supervisor report (round 279, reused from
``supervisor.py`` — one definition of every row, linkage and
exception, applied identically to every institution), aligned by
publication date across institutions, with each institution's
exceptions (gaps, reconciliation breaks, open suspense, linkage
failures, minima flags, auditor disputes) carried through under its
own name. Nothing is averaged away between banks.

Alignment honesty: the date axis is the union of publication dates.
A date an institution did not publish is an explicit cell —
``BEFORE_FIRST_PUBLICATION``, ``MISSING_PUBLICATION`` (between its
first and last) or ``AFTER_LAST_PUBLICATION`` — with value ``None``.
Missing cells are never interpolated, carried forward or otherwise
invented; a bank that stops publishing stays visibly stopped.

No ranking, no composite score — deliberately. The only comparisons
a stated rule makes meaningful are already in the form: each ratio
against its regulatory minimum (the minima flags), and the presence
or absence of exceptions. Ordering institutions by, say, CET1 ratio
would hide breaks, gaps, suspense and disputes behind one number,
and a composite solvency score would need weights — a policy
judgement the proof objects do not contain. Inventing either would
make the dashboard claim more than the proofs say, so it does not.

Fail-closed: fewer than two institutions, a duplicate institution
id, the same bundle presented under two ids, mixed currencies, a
bundle whose publications name more than one institution, duplicate
publication dates inside one bundle, or an attestation not bound to
its bundle all raise instead of rendering a comparison.

Honest limits: a *form* over synthetic publications, not a
supervisor filing and not a claim about any real institution; every
institution here is emulated and labelled fictional. Real
institutions publishing in this format, and a supervisor or market
using the comparison, are deployment limits under "só nós e código"
(2026-12-15), recorded — not v1.0 gates.
"""
from .auditor import audit_bundle, bundle_fingerprint
from .pilot import run_and_export
from .supervisor import _ROWS, _fmt, _row_value, build_supervisor_report

COMPARISON_FORMAT = "bankproof-cross-bank-comparison-v1"

_MISSING_LABEL = {
    "BEFORE_FIRST_PUBLICATION": "— not yet publishing",
    "MISSING_PUBLICATION": "— MISSING (no publication)",
    "AFTER_LAST_PUBLICATION": "— no longer publishing",
}


def _cell_state(date, first, last, published):
    if published:
        return "PUBLISHED"
    if date < first:
        return "BEFORE_FIRST_PUBLICATION"
    if date > last:
        return "AFTER_LAST_PUBLICATION"
    return "MISSING_PUBLICATION"


def build_cross_bank_comparison(entries):
    """Structured comparison over >=2 institutions.

    ``entries``: [{"institution_id": str, "bundle": bundle,
    "attestation": attestation-or-None}, ...]. Fail-closed as
    described in the module docstring.
    """
    if len(entries) < 2:
        raise ValueError("cross-bank comparison needs at least two "
                         "institutions")
    ids = [e.get("institution_id") for e in entries]
    if any(not isinstance(i, str) or not i for i in ids):
        raise ValueError("every entry needs a non-empty institution_id")
    if len(set(ids)) != len(ids):
        raise ValueError("duplicate institution_id in comparison")
    fingerprints = [bundle_fingerprint(e["bundle"]) for e in entries]
    if len(set(fingerprints)) != len(fingerprints):
        raise ValueError("same bundle presented under two institution ids")

    institutions = []
    all_dates = set()
    currencies = set()
    for entry in entries:
        bundle = entry["bundle"]
        # Reuse the supervisor form per institution: same rows, same
        # linkages, same exceptions, same fail-closed attestation
        # check — "same rules, same format" by construction.
        report = build_supervisor_report(bundle,
                                         entry.get("attestation"))
        by_date = {}
        for pub in bundle["publications"]:
            obj = pub["object"]
            date = obj.get("timestamp", "")[:10]
            if date in by_date:
                raise ValueError(
                    f"{entry['institution_id']}: duplicate publication "
                    f"date {date}")
            by_date[date] = obj
        labels = {o.get("bank") for o in by_date.values()}
        if len(labels) != 1:
            raise ValueError(
                f"{entry['institution_id']}: bundle publications name "
                f"{len(labels)} institutions")
        currencies.add(report["currency"])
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
            "latest_date": max(by_date),
            "exceptions": report["exceptions"],
            "exception_counts": counts,
            "auditor": report["auditor"],
            "_by_date": by_date,
        })
    if len(currencies) != 1:
        raise ValueError(f"mixed currencies in comparison: "
                         f"{sorted(str(c) for c in currencies)}")

    dates = sorted(all_dates)
    for inst in institutions:
        by_date = inst.pop("_by_date")
        first, last = min(by_date), max(by_date)
        inst["coverage"] = [
            {"date": d,
             "state": _cell_state(d, first, last, d in by_date)}
            for d in dates]
        inst["series"] = {
            rid: [{"date": d,
                   "state": _cell_state(d, first, last, d in by_date),
                   "value": (_row_value(by_date[d], spec, kind)
                             if d in by_date else None)}
                  for d in dates]
            for rid, _label, spec, kind in _ROWS}
        latest = by_date[last]
        inst["latest"] = {rid: _row_value(latest, spec, kind)
                          for rid, _label, spec, kind in _ROWS}

    return {
        "format": COMPARISON_FORMAT,
        "emulated": True,
        "currency": currencies.pop(),
        "dates": dates,
        "institutions": institutions,
        "rows": [{"id": rid, "label": label, "kind": kind}
                 for rid, label, _spec, kind in _ROWS],
        # Stated, not implied: see module docstring.
        "ranking": None,
        "composite_score": None,
        "ranking_note": "No ranking and no composite score: ratios are "
                        "compared only against their stated regulatory "
                        "minima, and exceptions are shown per "
                        "institution. Ordering by one ratio would hide "
                        "breaks, gaps, suspense and disputes; composite "
                        "weights are a policy judgement the proofs do "
                        "not contain.",
    }


def render_cross_bank_comparison(comparison):
    """Deterministic Markdown rendering of the comparison."""
    insts = comparison["institutions"]
    lines = [
        "# Cross-bank comparison — same rules, same format (emulated, "
        "fictional institutions, NOT a supervisor filing)",
        "",
        f"Currency: {comparison['currency']} (amounts in minor units). "
        "Every institution is synthetic and labelled fictional; no "
        "claim about any real bank is made or implied.",
        "",
        "## Institutions",
        "",
        "| Id | Institution | Publications | Period | Latest | "
        "Exceptions | Auditor |",
        "|---|---|---|---|---|---|---|",
    ]
    for inst in insts:
        exc = (", ".join(f"{code}×{n}" for code, n in
                         sorted(inst["exception_counts"].items()))
               or "none")
        auditor = ("not attested" if inst["auditor"] is None else
                   f"check {inst['auditor']['attestation_check']}, "
                   f"disputed {inst['auditor']['status_counts']['DISPUTED']}")
        lines.append(
            f"| {inst['institution_id']} | {inst['label']} | "
            f"{inst['publications']} | {inst['period']['from']} to "
            f"{inst['period']['to']} | {inst['latest_date']} | {exc} | "
            f"{auditor} |")
    lines += ["", "## Publication coverage by date", "",
              "A missing cell is explicit and never interpolated or "
              "carried forward.", "",
              "| Date | " + " | ".join(i["institution_id"]
                                        for i in insts) + " |",
              "|---|" + "---|" * len(insts)]
    for idx, date in enumerate(comparison["dates"]):
        cells = []
        for inst in insts:
            state = inst["coverage"][idx]["state"]
            cells.append("published" if state == "PUBLISHED"
                         else _MISSING_LABEL[state])
        lines.append(f"| {date} | " + " | ".join(cells) + " |")
    latest_dates = {i["latest_date"] for i in insts}
    lines += ["", "## Latest publication side by side (KM1-style rows)",
              ""]
    if len(latest_dates) > 1:
        lines += ["Latest dates differ between institutions (see "
                  "column headings): this table compares each "
                  "institution's own latest publication, not a common "
                  "date. The aligned series in the structured form "
                  "carries the per-date cells.", ""]
    lines += ["| Row | Metric | " + " | ".join(
        f"{i['institution_id']} ({i['latest_date']})" for i in insts)
        + " |", "|---|---|" + "---|" * len(insts)]
    for row in comparison["rows"]:
        lines.append(f"| {row['id']} | {row['label']} | " + " | ".join(
            _fmt(inst["latest"][row["id"]], row["kind"])
            for inst in insts) + " |")
    lines += ["", "## Exceptions per institution", ""]
    for inst in insts:
        lines.append(f"### {inst['institution_id']} — {inst['label']}")
        lines.append("")
        if inst["exceptions"]:
            lines += [f"- {e['date']} **{e['code']}**: {e['detail']}"
                      for e in inst["exceptions"]]
        else:
            lines.append("No exceptions in this period. Stated "
                         "explicitly; silence is never the report.")
        lines.append("")
    lines += ["## Ranking", "", comparison["ranking_note"], "",
              "Re-verify from each exported bundle "
              "(`bankproof-pilot-bundle-v1`): recompute each canonical "
              "hash, Merkle-sum root and reconciliation arithmetic, "
              "then this table. Emulated throughout; real institutions "
              "publishing in this format is a deployment limit, not a "
              "claim made here.", ""]
    return "\n".join(lines)


def emulated_fixture():
    """Three fictional institutions, generated in code (round 280).

    A: clean. B: reconciliation break with suspense left open and a
    CET1 ratio below its minimum. C: starts publishing two days
    later and skips a day. Distinct names, keys, sizes and capital —
    clearly fictional labels, synthetic data only.
    """
    specs = [
        ("emulated-a", dict(
            seed=101, n_accounts=120, break_day=0, resolve_day=0,
            gap_day=0,
            bank_name="Emulated Institution A "
                      "(FICTIONAL - NOT A REAL BANK)",
            key_id="emulated-a-key-1", secret=bytes(range(41, 73)),
            snapshot_id_prefix="emulated-a")),
        ("emulated-b", dict(
            seed=202, n_accounts=80, break_day=5, resolve_day=0,
            gap_day=0,
            bank_name="Emulated Institution B "
                      "(FICTIONAL - NOT A REAL BANK)",
            key_id="emulated-b-key-1", secret=bytes(range(81, 113)),
            snapshot_id_prefix="emulated-b",
            equity=25_000_000_00, cet1=8_000_000_00,
            tier1=10_000_000_00, total_capital=12_000_000_00,
            rwa=200_000_000_00, reserves=60_000_000_00,
            other_liabilities={"liab:time-deposits": 60_000_000_00,
                               "liab:wholesale-funding": 20_000_000_00},
            net_cash_outflows_30d=45_000_000_00,
            required_stable_funding=90_000_000_00)),
        ("emulated-c", dict(
            seed=303, n_accounts=160, break_day=0, resolve_day=0,
            gap_day=6,
            bank_name="Emulated Institution C "
                      "(FICTIONAL - NOT A REAL BANK)",
            key_id="emulated-c-key-1", secret=bytes(range(121, 153)),
            snapshot_id_prefix="emulated-c",
            equity=90_000_000_00, cet1=66_000_000_00,
            tier1=72_000_000_00, total_capital=78_000_000_00,
            rwa=600_000_000_00, reserves=220_000_000_00,
            other_liabilities={"liab:time-deposits": 300_000_000_00,
                               "liab:wholesale-funding": 150_000_000_00},
            net_cash_outflows_30d=140_000_000_00,
            required_stable_funding=380_000_000_00)),
    ]
    from datetime import date, timedelta
    entries = []
    for institution_id, kwargs in specs:
        if institution_id == "emulated-c":
            kwargs["start"] = date(2026, 12, 1) + timedelta(days=2)
        bundle = run_and_export(**kwargs)
        entries.append({"institution_id": institution_id,
                        "bundle": bundle,
                        "attestation": audit_bundle(bundle)})
    return entries


def main():
    print(render_cross_bank_comparison(
        build_cross_bank_comparison(emulated_fixture())))


if __name__ == "__main__":
    main()
