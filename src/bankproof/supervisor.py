"""Supervisor-facing continuous Pillar 3 report (emulated form).

ROADMAP v1.0: "the supervisor-facing report — same proof,
regulator's view (Pillar 3, continuous)". This module renders that
view from the exported pilot bundle alone
(``bankproof-pilot-bundle-v1``) plus, optionally, the emulated
auditor attestation bound to it: a KM1-style key-metrics table
(latest publication T and the four before it, the continuous
analogue of KM1's T..T-4 quarter-ends — labelled as publications,
never as quarter-ends), the template-linkage equalities a stranger
can recompute (balance-sheet identity, committed liabilities total
vs reported total, demand deposits inside committed liabilities),
ratio-vs-minimum flags using the minima already encoded in
``ratios.py``, and an exceptions list (publication gaps,
reconciliation breaks, open suspense, auditor disputes, linkage
failures, minima breaches). Silence is never the report: an empty
exceptions list is stated explicitly.

Honest limits: this is a *form* over synthetic publications, not a
filing. It does not claim DIS/Resolução BCB 54 template compliance
(no CC1/CC2/OV1/LIQ detail is published by the pilot, so those rows
are listed as NOT PUBLISHED rather than invented), it invents no
Pillar 2 add-on, and a real supervisor receiving/accepting it is a
deployment limit under "só nós e código", not a v1.0 gate.
"""
from decimal import Decimal

from .auditor import bundle_fingerprint, verify_attestation
from .ratios import CET1_MIN_BPS, LCR_MIN, NSFR_MIN, TIER1_MIN, TOTAL_CAPITAL_MIN

REPORT_FORMAT = "bankproof-supervisor-report-v1"

# KM1-style rows: (row id, label, object field or None, kind)
# kind: amount (minor units) | ratio_bps (num, den) | not_published
_ROWS = [
    ("KM1-1", "CET1 capital", "cet1", "amount"),
    ("KM1-2", "Tier 1 capital", "tier1", "amount"),
    ("KM1-3", "Total capital", "total_capital", "amount"),
    ("KM1-4", "Total RWA", "rwa", "amount"),
    ("KM1-5", "CET1 ratio", ("cet1", "rwa"), "ratio_bps"),
    ("KM1-6", "Tier 1 ratio", ("tier1", "rwa"), "ratio_bps"),
    ("KM1-7", "Total capital ratio", ("total_capital", "rwa"), "ratio_bps"),
    ("KM1-14", "Leverage ratio (Tier 1 / total exposure)",
     ("tier1", "total_exposure"), "ratio_bps"),
    ("KM1-15", "HQLA", "hqla", "amount"),
    ("KM1-16", "Net cash outflows (30d)", "net_cash_outflows_30d", "amount"),
    ("KM1-17", "LCR", ("hqla", "net_cash_outflows_30d"), "ratio_bps"),
    ("KM1-18", "Available stable funding", "available_stable_funding",
     "amount"),
    ("KM1-19", "Required stable funding", "required_stable_funding",
     "amount"),
    ("KM1-20", "NSFR", ("available_stable_funding",
                        "required_stable_funding"), "ratio_bps"),
    ("BP-1", "Assets total", "assets_total", "amount"),
    ("BP-2", "Liabilities total (Merkle-committed)", "liabilities_total",
     "amount"),
    ("BP-3", "Equity total", "equity_total", "amount"),
    ("BP-4", "Demand deposits (proven, in committed tree)",
     ("reconciliation", "demand_deposits_total"), "amount"),
    ("BP-5", "Share of system M1 (emulated)", ("reconciliation",
                                                "m1_share_bps"), "bps"),
    ("BP-6", "Suspense balance (unallocated SPI credits)",
     ("reconciliation", "suspense_balance"), "amount"),
]

_NOT_PUBLISHED = [
    ("CC1/CC2", "composition of capital / reconciliation to balance sheet"),
    ("OV1", "RWA overview by risk type and approach"),
    ("LIQ1/LIQ2 detail", "LCR/NSFR component breakdown"),
    ("Pillar 2", "supervisory add-on (never invented by the proof)"),
]


def _field(obj, spec):
    if isinstance(spec, tuple) and spec and spec[0] == "reconciliation":
        rec = obj.get("reconciliation")
        return rec.get(spec[1]) if isinstance(rec, dict) else None
    return obj.get(spec)


def _bps(num, den):
    if num is None or den in (None, 0):
        return None
    return int(Decimal(num) * 10000 // Decimal(den))


def _row_value(obj, spec, kind):
    if kind == "ratio_bps":
        return _bps(obj.get(spec[0]), obj.get(spec[1]))
    return _field(obj, spec)


def _linkages(obj):
    """Equalities a stranger recomputes; returns [(name, ok, detail)]."""
    out = []
    a, l, e = (obj.get("assets_total"), obj.get("liabilities_total"),
               obj.get("equity_total"))
    out.append(("assets = liabilities + equity",
                None not in (a, l, e) and a == l + e,
                f"{a} vs {l} + {e}"))
    out.append(("liabilities_total_committed = liabilities_total",
                obj.get("liabilities_total_committed") == l,
                f"{obj.get('liabilities_total_committed')} vs {l}"))
    rec = obj.get("reconciliation") or {}
    dep = rec.get("demand_deposits_total")
    out.append(("demand deposits <= committed liabilities",
                dep is not None and l is not None and dep <= l,
                f"{dep} vs {l}"))
    out.append(("cet1 <= tier1 <= total capital",
                None not in (obj.get("cet1"), obj.get("tier1"),
                             obj.get("total_capital"))
                and obj["cet1"] <= obj["tier1"] <= obj["total_capital"],
                f"{obj.get('cet1')} / {obj.get('tier1')} / "
                f"{obj.get('total_capital')}"))
    return out


def _minima_flags(obj):
    flags = []
    checks = [
        ("CET1 ratio", _bps(obj.get("cet1"), obj.get("rwa")), CET1_MIN_BPS),
        ("Tier 1 ratio", _bps(obj.get("tier1"), obj.get("rwa")),
         int(TIER1_MIN * 10000)),
        ("Total capital ratio",
         _bps(obj.get("total_capital"), obj.get("rwa")),
         int(TOTAL_CAPITAL_MIN * 10000)),
        ("LCR", _bps(obj.get("hqla"), obj.get("net_cash_outflows_30d")),
         int(LCR_MIN * 10000)),
        ("NSFR", _bps(obj.get("available_stable_funding"),
                      obj.get("required_stable_funding")),
         int(NSFR_MIN * 10000)),
    ]
    for name, value, minimum in checks:
        if value is None:
            flags.append(f"{name}: NOT COMPUTABLE from published fields")
        elif value < minimum:
            flags.append(f"{name}: {value} bps below minimum {minimum} bps")
    return flags


def build_supervisor_report(bundle, attestation=None):
    """Structured supervisor report over a pilot bundle. Fail-closed
    on a wrong bundle format or an attestation not bound to it."""
    if bundle.get("format") != "bankproof-pilot-bundle-v1":
        raise ValueError("expected bankproof-pilot-bundle-v1 bundle")
    pubs = bundle["publications"]
    if not pubs:
        raise ValueError("bundle has no publications")
    att_check = None
    auditor_days = {}
    if attestation is not None:
        att_check = verify_attestation(attestation, bundle)
        if att_check["verdict"] != "PASS":
            raise ValueError("attestation does not verify against bundle: "
                             + "; ".join(att_check["failures"]))
        auditor_days = {d["snapshot_hash"]: d for d in attestation["days"]}
    window = pubs[-5:]  # T-4 .. T, continuous analogue of KM1 columns
    columns = [{"snapshot_id": p["object"].get("snapshot_id"),
                "date": p["object"].get("timestamp", "")[:10],
                "snapshot_hash": p["snapshot_hash"]} for p in window]
    rows = [{"id": rid, "label": label, "kind": kind,
             "values": [_row_value(p["object"], spec, kind) for p in window]}
            for rid, label, spec, kind in _ROWS]
    exceptions = []
    for p in pubs:
        obj = p["object"]
        date = obj.get("timestamp", "")[:10]
        rec = obj.get("reconciliation") or {}
        if rec.get("publication_gap_days"):
            exceptions.append({"date": date, "code": "PUBLICATION_GAP",
                               "detail": f"{rec['publication_gap_days']} "
                                         "day(s) unpublished before this"})
        if rec.get("unreconciled"):
            exceptions.append({"date": date, "code": "RECONCILIATION_BREAK",
                               "detail": f"unreconciled {rec['unreconciled']} "
                                         "minor units"})
        if rec.get("suspense_balance"):
            exceptions.append({"date": date, "code": "SUSPENSE_OPEN",
                               "detail": f"suspense {rec['suspense_balance']} "
                                         "minor units"})
        for name, ok, detail in _linkages(obj):
            if not ok:
                exceptions.append({"date": date, "code": "LINKAGE_FAILED",
                                   "detail": f"{name}: {detail}"})
        for flag in _minima_flags(obj):
            exceptions.append({"date": date, "code": "MINIMUM_FLAG",
                               "detail": flag})
        day = auditor_days.get(p["snapshot_hash"])
        if day and day["status"] == "DISPUTED":
            exceptions.append({"date": date, "code": "AUDITOR_DISPUTED",
                               "detail": "; ".join(f["code"] for f in
                                                   day["findings"])})
    return {
        "format": REPORT_FORMAT,
        "emulated": True,
        "institution": pubs[-1]["object"].get("bank"),
        "currency": pubs[-1]["object"].get("currency"),
        "bundle_fingerprint": bundle_fingerprint(bundle),
        "publications": len(pubs),
        "period": {"from": pubs[0]["object"].get("timestamp", "")[:10],
                   "to": pubs[-1]["object"].get("timestamp", "")[:10]},
        "columns": columns,  # oldest..latest; latest is T
        "rows": rows,
        "not_published": [{"template": t, "what": w}
                          for t, w in _NOT_PUBLISHED],
        "exceptions": exceptions,
        "auditor": ({"status_counts": attestation["summary"],
                     "attestation_check": att_check["verdict"]}
                    if attestation is not None else None),
    }


def _fmt(value, kind):
    if value is None:
        return "NOT PUBLISHED"
    if kind in ("ratio_bps", "bps"):
        return f"{value / 100:.2f}%"
    return f"{value:,}"


def render_supervisor_report(report):
    """Deterministic Markdown rendering of build_supervisor_report."""
    cols = report["columns"]
    labels = [f"T-{len(cols) - 1 - i}" if i < len(cols) - 1 else "T"
              for i in range(len(cols))]
    lines = [
        "# Supervisor report — continuous Pillar 3 form (emulated, "
        "synthetic institution, NOT a filing)",
        "",
        f"Institution: {report['institution']}  ",
        f"Currency: {report['currency']} (amounts in minor units)  ",
        f"Period: {report['period']['from']} to {report['period']['to']} "
        f"({report['publications']} publications)  ",
        f"Bundle fingerprint: `{report['bundle_fingerprint']}`",
        "",
        "Columns are the five latest *publications* (T = latest), the "
        "continuous analogue of KM1's T..T-4 quarter-ends — not "
        "quarter-ends, and not a DIS / Resolução BCB 54 filing.",
        "",
        "| Row | Metric | " + " | ".join(
            f"{lab} ({c['date']})" for lab, c in zip(labels, cols, strict=True)) + " |",
        "|---|---|" + "---|" * len(cols),
    ]
    for row in report["rows"]:
        lines.append(f"| {row['id']} | {row['label']} | " + " | ".join(
            _fmt(v, row["kind"]) for v in row["values"]) + " |")
    lines += ["", "## Not published by the pilot (never invented)", ""]
    lines += [f"- **{n['template']}** — {n['what']}"
              for n in report["not_published"]]
    lines += ["", "## Exceptions", ""]
    if report["exceptions"]:
        lines += [f"- {e['date']} **{e['code']}**: {e['detail']}"
                  for e in report["exceptions"]]
    else:
        lines.append("No exceptions in this period: no gaps, breaks, "
                     "open suspense, linkage failures, minima flags or "
                     "auditor disputes. Stated explicitly; silence is "
                     "never the report.")
    if report["auditor"]:
        s = report["auditor"]["status_counts"]
        lines += ["", "## Auditor (emulated role)", "",
                  f"Attestation stranger-check: "
                  f"**{report['auditor']['attestation_check']}**; "
                  f"co-signed {s['CO_SIGNED']}, with findings "
                  f"{s['CO_SIGNED_WITH_FINDINGS']}, disputed {s['DISPUTED']}."]
    lines += ["", "Re-verify from the exported bundle "
              "(`bankproof-pilot-bundle-v1`): recompute each canonical "
              "hash, Merkle-sum root and reconciliation arithmetic, "
              "then this table. Emulated throughout; a real supervisor "
              "receiving or accepting this form is a deployment limit, "
              "not a claim made here.", ""]
    return "\n".join(lines)


def main():
    from .auditor import audit_bundle
    from .pilot import run_and_export
    bundle = run_and_export()
    print(render_supervisor_report(
        build_supervisor_report(bundle, audit_bundle(bundle))))


if __name__ == "__main__":
    main()
