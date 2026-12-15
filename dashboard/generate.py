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

Synthetic data only. This is NOT a real bank and proves nothing about
any real institution; it checks structure and arithmetic on reported
data, not input honesty or completeness (see docs/07).
"""
import json
from pathlib import Path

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
    }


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
