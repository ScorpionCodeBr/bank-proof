"""Generate the static BankProof demo dashboard (roadmap v0.2).

Run from the repo root:

    PYTHONPATH=src python3 dashboard/generate.py

Writes ``dashboard/index.html``: a single self-contained page (no
external requests, no dependencies) embedding the synthetic demo
snapshot, its Basel-ratio checks, and inclusion proofs for a few
sample synthetic accounts. The page re-verifies each inclusion proof
in the visitor's browser (WebCrypto SHA-256, canonical encoding v1),
so a stranger can check the committed liabilities total without
trusting this generator — including a tamper toggle that must fail.

Since round 286 the same page also renders the cross-bank comparison
(docs/21, ``bankproof.crossbank``) and the daily M1 proxy (docs/22,
``bankproof.m1proxy``) over their emulated fixture institutions: the
structured forms are embedded verbatim in the page DATA and rendered
by the page's JavaScript — no second arithmetic, no ranking, no
composite score, missing publication cells explicit, partial M1-proxy
coverage labelled PARTIAL and never a system total.

Synthetic data only. This is NOT a real bank and proves nothing about
any real institution; it checks structure and arithmetic on reported
data, not input honesty or completeness (see docs/07). The cross-bank
and M1-proxy institutions are emulated and fictional; real
institutions publishing in these formats is a deployment limit.
"""
import json
from pathlib import Path

from bankproof import crossbank, m1proxy
from bankproof.demo import SYNTHETIC, load_balances
from bankproof.merkle import MerkleSumTree
from bankproof.ratios import check_snapshot_v2

SAMPLE_REFS = ["acct-00000", "acct-00001", "acct-03100",
               "acct-06200", "acct-09300", "acct-12399"]


def build_data() -> dict:
    balances = load_balances()
    tree = MerkleSumTree(balances)
    result = check_snapshot_v2(SYNTHETIC)
    assert tree.total == int(SYNTHETIC.liabilities_total)
    samples = []
    for ref in SAMPLE_REFS:
        group_hashes, group_sum, main_proof = tree.inclusion_proof(ref)
        assert tree.verify_inclusion(ref, balances[ref],
                                     (group_hashes, group_sum, main_proof))
        samples.append({
            "account_ref": ref,
            "balance": str(balances[ref]),
            "proof": {
                "group_leaf_hashes": group_hashes,
                "group_sum": str(group_sum),
                "main_proof": [
                    None if step is None else {
                        "direction": step[0],
                        "sibling_hash": step[1],
                        "sibling_sum": str(step[2]),
                    } for step in main_proof
                ],
            },
        })
    return {
        "bank": "Synthetic Bank S.A. (EXAMPLE - NOT A REAL BANK)",
        "currency": "USD",
        "snapshot": {
            "assets_total": int(SYNTHETIC.assets_total),
            "liabilities_total": int(SYNTHETIC.liabilities_total),
            "equity_total": int(SYNTHETIC.equity_total),
            "cet1": int(SYNTHETIC.cet1),
            "tier1": int(SYNTHETIC.tier1),
            "total_capital": int(SYNTHETIC.total_capital),
            "rwa": int(SYNTHETIC.rwa),
        },
        "checks": [{
            "name": c.name,
            "value": None if c.value is None else float(c.value),
            "minimum": float(c.minimum),
            "passed": bool(c.passed),
        } for c in result.checks],
        "verdict": result.status,
        "liabilities": {
            "merkle_root": tree.root_hex,
            "total_committed": str(tree.total),
            "leaf_count": len(balances),
            "tree_depth": tree.tree_depth,
            "k_anonymity": 16,
            "encoding_version": 1,
            "hash_function": "SHA-256",
            "snapshot_salt": "00" * 32,
        },
        "samples": samples,
        "cross_bank": _cross_bank_data(),
        "m1_proxy": _m1_proxy_data(),
    }


# The emulated fixture entries are generated once and feed both forms,
# so the comparison and the proxy on the page describe the same
# fictional institutions (the entry shape is shared by design, docs/22).
_FIXTURE_ENTRIES = None


def _fixture_entries():
    global _FIXTURE_ENTRIES
    if _FIXTURE_ENTRIES is None:
        _FIXTURE_ENTRIES = crossbank.emulated_fixture()
    return _FIXTURE_ENTRIES


def _cross_bank_data() -> dict:
    return crossbank.build_cross_bank_comparison(_fixture_entries())


def _m1_proxy_data() -> dict:
    return m1proxy.build_m1_proxy(
        _fixture_entries(),
        reference_monthly=dict(m1proxy.SYNTHETIC_REFERENCE_MONTHLY),
        reference_label=m1proxy.SYNTHETIC_REFERENCE_LABEL)


HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>BankProof — synthetic demo dashboard</title>
<style>
 body{font-family:system-ui,sans-serif;max-width:56rem;margin:2rem auto;padding:0 1rem;line-height:1.5}
 table{border-collapse:collapse;width:100%}th,td{border:1px solid #999;padding:.35rem .6rem;text-align:left}
 .pass{color:#067a06;font-weight:600}.fail{color:#b00020;font-weight:600}
 code{word-break:break-all}.warn{border:2px solid #b00020;padding:.6rem 1rem}
 button,select{font-size:1rem;padding:.3rem .7rem}
 .missing{color:#b00020;font-weight:600}.scroll{overflow-x:auto}
 details{margin:.5rem 0}summary{cursor:pointer}
</style>
</head>
<body>
<h1>BankProof — synthetic demo dashboard</h1>
<p class="warn"><strong>Not a real bank.</strong> Every number below is
synthetic demo data. This page checks structure and arithmetic on
<em>reported</em> data; it does not prove input honesty or completeness,
and it says nothing about any real institution.</p>

<h2>Reported snapshot (synthetic)</h2>
<div id="snapshot"></div>

<h2>Basel-ratio checks on the reported data</h2>
<div id="checks"></div>
<p>Verdict: <strong id="verdict"></strong></p>

<h2>Liabilities commitment (Merkle sum tree, encoding v1)</h2>
<div id="liabilities"></div>

<h2>Check an inclusion proof yourself</h2>
<p>Pick a sample synthetic account. Your browser recomputes the leaf,
the k-anonymity group root and the path to the published root
(WebCrypto SHA-256) and checks that the sums add up to the committed
total. Then tick &ldquo;tamper&rdquo; to add 1 to the balance: the same
proof must fail.</p>
<p>
 <select id="account"></select>
 <label><input type="checkbox" id="tamper"> tamper (balance + 1)</label>
 <button id="verify">Verify in my browser</button>
</p>
<p id="result" aria-live="polite"></p>

<h2>Cross-bank comparison — same rules, same format (emulated)</h2>
<p class="warn"><strong>Emulated, fictional institutions — not real
banks.</strong> The institutions below are synthetic fixtures generated
in code (docs/21); no claim about any real institution is made or
implied. Real institutions publishing in this format is a deployment
limit, not something this page proves. Amounts are in minor units.</p>
<div id="crossbank-institutions" class="scroll"></div>
<h3>Publication coverage, aligned by date</h3>
<p>A date an institution did not publish is an explicit cell —
<code>BEFORE_FIRST_PUBLICATION</code>, <code>MISSING_PUBLICATION</code>
or <code>AFTER_LAST_PUBLICATION</code> — never interpolated or carried
forward. A bank that stops publishing stays visibly stopped.</p>
<div id="crossbank-coverage" class="scroll"></div>
<h3>Latest publication side by side (KM1-style rows)</h3>
<p id="crossbank-latest-note"></p>
<div id="crossbank-latest" class="scroll"></div>
<h3>Exceptions per institution</h3>
<p>Carried through under each institution's own name, never averaged
away between banks.</p>
<div id="crossbank-exceptions"></div>
<h3>Ranking</h3>
<p><strong>No ranking and no composite score — deliberately.</strong>
<span id="crossbank-ranking-note"></span></p>

<h2>Daily verifiable M1 proxy — participating system (emulated)</h2>
<p class="warn"><strong>Not BCB M1</strong> (<code>is_bcb_m1: false</code>),
and not real banks: the same emulated, fictional institutions as above
(docs/22). The proxy is the proven demand deposits of the participating
institutions that published that date; it excludes paper money in the
hands of the public and every non-participant. A date where not every
participant published is labelled <strong>PARTIAL</strong> and its sum
is a partial sum of the named included institutions — never a system
total. Missing contributions are never interpolated or carried forward;
flow against the previous aligned date is shown only where the
coverage set is identical, otherwise <code>NOT_COMPARABLE</code>. Real
institutions publishing daily and a real BCB reference feed are
deployment limits. Amounts are in minor units.</p>
<p id="m1proxy-note"></p>
<div id="m1proxy-rows" class="scroll"></div>
<h3>Exceptions by date (carried through, never averaged away)</h3>
<div id="m1proxy-exceptions"></div>

<script>
const DATA = __DATA__;
const $ = id => document.getElementById(id);
const fmt = n => Number(n).toLocaleString("en-US");
$("snapshot").innerHTML = "<table>" + Object.entries(DATA.snapshot)
  .map(([k,v]) => `<tr><th>${k}</th><td>${DATA.currency} ${fmt(v)}</td></tr>`).join("") + "</table>";
$("checks").innerHTML = "<table><tr><th>Check</th><th>Value</th><th>Minimum</th><th></th></tr>" +
  DATA.checks.map(c => `<tr><td>${c.name}</td><td>${c.value===null?"—":(100*c.value).toFixed(2)+"%"}</td>` +
  `<td>${(100*c.minimum).toFixed(2)}%</td><td class="${c.passed?"pass":"fail"}">${c.passed?"PASS":"FAIL"}</td></tr>`).join("") + "</table>";
$("verdict").textContent = DATA.verdict;
const L = DATA.liabilities;
$("liabilities").innerHTML = `<table>
 <tr><th>Merkle root</th><td><code>${L.merkle_root}</code></td></tr>
 <tr><th>Committed total</th><td>${DATA.currency} ${fmt(L.total_committed)}</td></tr>
 <tr><th>Accounts (leaves)</th><td>${fmt(L.leaf_count)}</td></tr>
 <tr><th>Tree depth / k-anonymity</th><td>${L.tree_depth} / ${L.k_anonymity}</td></tr>
 <tr><th>Hash / encoding</th><td>${L.hash_function} / v${L.encoding_version}</td></tr></table>`;
$("account").innerHTML = DATA.samples.map((s,i) =>
  `<option value="${i}">${s.account_ref} — balance ${fmt(s.balance)}</option>`).join("");

// Cross-bank comparison + M1 proxy (docs/21, docs/22): rendered from
// the structured forms embedded verbatim in DATA — no second
// arithmetic here, formatting only.
const esc = s => String(s).replace(/[&<>"']/g,
  c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const fmtVal = (v, kind) => v === null || v === undefined ? "—"
  : (kind === "ratio_bps" || kind === "bps") ? (v / 100).toFixed(2) + "%"
  : fmt(v);
const excSummary = counts => {
  const parts = Object.entries(counts).sort()
    .map(([code, n]) => `${code}×${n}`);
  return parts.length ? parts.join(", ") : "none";
};
const auditorText = a => a === null ? "not attested"
  : `check ${a.attestation_check}, disputed ${a.status_counts.DISPUTED}`;

const CB = DATA.cross_bank;
$("crossbank-institutions").innerHTML =
  `<p>Currency: ${esc(CB.currency)}. Format: <code>${esc(CB.format)}</code>.</p>` +
  "<table><tr><th>Id</th><th>Institution</th><th>Publications</th>" +
  "<th>Period</th><th>Latest</th><th>Exceptions</th><th>Auditor</th></tr>" +
  CB.institutions.map(i =>
    `<tr><td>${esc(i.institution_id)}</td><td>${esc(i.label)}</td>` +
    `<td>${i.publications}</td><td>${i.period.from} to ${i.period.to}</td>` +
    `<td>${i.latest_date}</td><td>${esc(excSummary(i.exception_counts))}</td>` +
    `<td>${esc(auditorText(i.auditor))}</td></tr>`).join("") + "</table>";
$("crossbank-coverage").innerHTML =
  "<table><tr><th>Date</th>" +
  CB.institutions.map(i => `<th>${esc(i.institution_id)}</th>`).join("") +
  "</tr>" + CB.dates.map((date, idx) =>
    `<tr><td>${date}</td>` + CB.institutions.map(i => {
      const state = i.coverage[idx].state;
      return state === "PUBLISHED" ? "<td>published</td>"
        : `<td class="missing">${state}</td>`;
    }).join("") + "</tr>").join("") + "</table>";
const latestDates = new Set(CB.institutions.map(i => i.latest_date));
$("crossbank-latest-note").textContent = latestDates.size > 1
  ? "Latest dates differ between institutions (see column headings): " +
    "this table compares each institution's own latest publication, " +
    "not a common date."
  : "All institutions share the same latest publication date.";
$("crossbank-latest").innerHTML =
  "<table><tr><th>Row</th><th>Metric</th>" +
  CB.institutions.map(i =>
    `<th>${esc(i.institution_id)} (${i.latest_date})</th>`).join("") +
  "</tr>" + CB.rows.map(row =>
    `<tr><td>${row.id}</td><td>${esc(row.label)}</td>` +
    CB.institutions.map(i =>
      `<td>${fmtVal(i.latest[row.id], row.kind)}</td>`).join("") +
    "</tr>").join("") + "</table>";
$("crossbank-exceptions").innerHTML = CB.institutions.map(i =>
  `<details><summary>${esc(i.institution_id)} — ${esc(i.label)}: ` +
  `${i.exceptions.length} exception(s)</summary>` +
  (i.exceptions.length
    ? "<ul>" + i.exceptions.map(e =>
        `<li>${e.date} <strong>${esc(e.code)}</strong>: ${esc(e.detail)}</li>`
      ).join("") + "</ul>"
    : "<p>No exceptions in this period. Stated explicitly; silence " +
      "is never the report.</p>") +
  "</details>").join("");
$("crossbank-ranking-note").textContent = CB.ranking_note;

const PX = DATA.m1_proxy;
$("m1proxy-note").textContent =
  `${PX.proxy_note} Currency: ${PX.currency}. ` +
  `Format: ${PX.format}. is_bcb_m1: ${PX.is_bcb_m1}.` +
  (PX.reference.supplied
    ? ` Monthly reference supplied as input (${PX.reference.label}); ` +
      "coverage = proxy / reference for that month, computed only " +
      "where a reference value was supplied. On PARTIAL dates it is " +
      "the coverage of the partial sum, not of the system."
    : "");
$("m1proxy-rows").innerHTML =
  "<table><tr><th>Date</th><th>Coverage</th><th>Included</th>" +
  "<th>Missing</th><th>Proxy (minor units)</th>" +
  "<th>Flow vs previous aligned date</th><th>Reference coverage</th></tr>" +
  PX.rows.map(row => {
    const missing = row.missing.length
      ? row.missing.map(m =>
          `<span class="missing">${esc(m.institution_id)} (${m.state})</span>`
        ).join(", ")
      : "—";
    const flow = row.flow;
    const flowText = flow.state === "COMPARABLE"
      ? `${flow.change_minor >= 0 ? "+" : ""}${fmt(flow.change_minor)} ` +
        `(${flow.change_bps === null ? "—"
          : (flow.change_bps / 100).toFixed(2) + "%"}) over ` +
        `${flow.interval_days} day(s) since ${flow.previous_date}`
      : flow.state === "NOT_COMPARABLE"
        ? `<span class="missing">NOT_COMPARABLE</span> — coverage set ` +
          `changed since ${flow.previous_date}; the difference would ` +
          "mix money movement with who published"
        : "— (first aligned date)";
    const ref = row.reference;
    const refText = (ref.value_minor === null
        ? `— (no reference supplied for ${ref.month})`
        : `${(ref.coverage_bps / 100).toFixed(2)}% of ${ref.month} reference`) +
      (row.flags.length ? " ⚠ " + row.flags.join(", ") : "");
    return `<tr><td>${row.date}</td>` +
      `<td class="${row.is_partial ? "missing" : "pass"}">` +
      `${row.coverage_state}</td>` +
      `<td>${row.included.map(esc).join(", ")}</td><td>${missing}</td>` +
      `<td>${fmt(row.proxy_minor)}<br><small>${esc(row.proxy_label)}</small></td>` +
      `<td>${flowText}</td><td>${esc(refText)}</td></tr>`;
  }).join("") + "</table>" +
  "<p>Partial rows are partial sums of the included institutions " +
  "only — never a system total. Missing contributions are not " +
  "interpolated or carried forward.</p>";
const pxExceptions = PX.rows.flatMap(row => row.exceptions);
$("m1proxy-exceptions").innerHTML = pxExceptions.length
  ? `<details><summary>${pxExceptions.length} exception(s) carried ` +
    "through</summary><ul>" + pxExceptions.map(e =>
      `<li>${e.date} ${esc(e.institution_id)} ` +
      `<strong>${esc(e.code)}</strong>: ${esc(e.detail)}</li>`
    ).join("") + "</ul></details>"
  : "<p>No exceptions in this period. Stated explicitly; silence " +
    "is never the report.</p>";

// Canonical encoding v1 (src/bankproof/merkle.py), WebCrypto version.
const enc = new TextEncoder();
const hexToBytes = h => Uint8Array.from(h.match(/../g), b => parseInt(b,16));
const bytesToHex = b => [...b].map(x => x.toString(16).padStart(2,"0")).join("");
const be32 = n => { const b = new Uint8Array(4); new DataView(b.buffer).setUint32(0,n); return b; };
const be64 = n => { const b = new Uint8Array(8); new DataView(b.buffer).setBigUint64(0,BigInt(n)); return b; };
const cat = (...parts) => { const b = new Uint8Array(parts.reduce((s,p)=>s+p.length,0));
  let o = 0; for (const p of parts) { b.set(p,o); o += p.length; } return b; };
const sha256 = async data => new Uint8Array(await crypto.subtle.digest("SHA-256", data));

async function verify(sample, balance) {
  const salt = hexToBytes(L.snapshot_salt);
  const id = (await sha256(cat(enc.encode("bankproof-id-v1"), salt,
    enc.encode(sample.account_ref)))).slice(0,16);
  let h = await sha256(cat(be32(0), id, be64(balance)));
  const p = sample.proof;
  const group = p.group_leaf_hashes.map(hexToBytes);
  // Asserted group sum must cover the known balance; 16..31 unique
  // leaves (2026-12-17 correction, mirrors verify.py).
  if (BigInt(p.group_sum) < BigInt(balance) || group.length < 16
      || group.length > 31
      || new Set(p.group_leaf_hashes).size !== group.length) return false;
  if (!group.some(g => bytesToHex(g) === bytesToHex(h))) return false;
  h = await sha256(cat(be32(2), be32(group.length), ...group, be64(p.group_sum)));
  let s = BigInt(p.group_sum);
  for (const step of p.main_proof) {
    if (step === null) continue;
    const sib = hexToBytes(step.sibling_hash), sibSum = BigInt(step.sibling_sum);
    h = step.direction === "R"
      ? await sha256(cat(be32(1), h, be64(s), sib, be64(sibSum)))
      : await sha256(cat(be32(1), sib, be64(sibSum), h, be64(s)));
    s += sibSum;
  }
  return bytesToHex(h) === L.merkle_root && s === BigInt(L.total_committed);
}

$("verify").addEventListener("click", async () => {
  const sample = DATA.samples[Number($("account").value)];
  const balance = BigInt(sample.balance) + ($("tamper").checked ? 1n : 0n);
  const ok = await verify(sample, balance);
  $("result").innerHTML = ok
    ? `<span class="pass">PASS</span> — ${sample.account_ref} with balance ${fmt(balance)} ` +
      `recomputes the published root and the committed total ${fmt(L.total_committed)}.`
    : `<span class="fail">FAIL</span> — proof does not recompute the published root/total ` +
      `for balance ${fmt(balance)}. That is the expected result when tampering.`;
});
</script>
</body>
</html>
"""


def main() -> None:
    data = build_data()
    html = HTML.replace("__DATA__", json.dumps(data))
    out = Path(__file__).resolve().parent / "index.html"
    out.write_text(html, encoding="utf-8")
    print(f"wrote {out} ({len(html):,} bytes); root {data['liabilities']['merkle_root']}; "
          f"{len(data['samples'])} sample proofs; verdict {data['verdict']}")


if __name__ == "__main__":
    main()
