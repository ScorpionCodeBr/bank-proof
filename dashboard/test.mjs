// Checks for the generated static dashboard (dashboard/index.html).
// Run from the repo root:  node dashboard/test.mjs
// Regenerate first:        PYTHONPATH=src python3 dashboard/generate.py
import { readFileSync } from "node:fs";
import { deriveAccountId, verifyInclusion } from "../impl-js/bankproof.mjs";

const html = readFileSync(new URL("./index.html", import.meta.url), "utf8");
let pass = 0, fail = 0;
const check = (name, ok) => { ok ? pass++ : fail++; console.log(`${ok ? "PASS" : "FAIL"} ${name}`); };

check("self-contained: no external src/href", !/(src|href)\s*=\s*"https?:/i.test(html));
check("labelled not a real bank", /Not a real bank/.test(html));

const m = html.match(/const DATA = (\{.*?\});\nconst \$/s);
check("embedded DATA present", !!m);
const data = JSON.parse(m[1]);
const L = data.liabilities;
check("committed total equals reported liabilities",
      BigInt(L.total_committed) === BigInt(data.snapshot.liabilities_total));
check("all ratio checks pass on synthetic data",
      data.verdict === "PASS" && data.checks.every(c => c.passed));

for (const s of data.samples) {
  const id = deriveAccountId(s.account_ref, Buffer.from(L.snapshot_salt, "hex"));
  check(`inclusion proof verifies: ${s.account_ref}`,
        verifyInclusion(L.merkle_root, L.total_committed, id, s.balance, s.proof,
                        { leafCount: L.leaf_count }));
  check(`tampered balance fails: ${s.account_ref}`,
        !verifyInclusion(L.merkle_root, L.total_committed, id,
                         (BigInt(s.balance) + 1n).toString(), s.proof,
                         { leafCount: L.leaf_count }));
}
// Cross-bank comparison + M1 proxy sections (round 286, docs/21-22).
const cb = data.cross_bank, px = data.m1_proxy;
check("cross-bank data present with >=2 emulated institutions",
      !!cb && cb.format === "bankproof-cross-bank-comparison-v1" &&
      cb.emulated === true && cb.institutions.length >= 2 &&
      cb.institutions.every(i => /FICTIONAL - NOT A REAL BANK/.test(i.label)));
const cbStates = cb.institutions.flatMap(i => i.coverage.map(c => c.state));
check("cross-bank missing cells explicit (MISSING/AFTER_LAST present)",
      cbStates.includes("MISSING_PUBLICATION") &&
      cbStates.includes("AFTER_LAST_PUBLICATION") &&
      cbStates.includes("BEFORE_FIRST_PUBLICATION"));
check("cross-bank missing series values are null, never interpolated",
      cb.institutions.every(i => Object.values(i.series).every(cells =>
        cells.every(c => c.state === "PUBLISHED" || c.value === null))));
check("cross-bank exceptions carried through per institution",
      cb.institutions.some(i => i.exceptions.length > 0) &&
      cb.institutions.every(i =>
        Object.values(i.exception_counts).reduce((a, b) => a + b, 0) ===
        i.exceptions.length));
check("no ranking / no composite score, stated deliberately",
      cb.ranking === null && cb.composite_score === null &&
      /No ranking and no composite score — deliberately/.test(html) &&
      /^No ranking and no composite score/.test(cb.ranking_note));
check("cross-bank honest limits on page (emulated, deployment limit)",
      /Emulated, fictional institutions — not real/.test(html) &&
      /Real institutions publishing in this format is a deployment/.test(html));

check("M1 proxy data present, is_bcb_m1 false, not BCB M1 stated",
      !!px && px.format === "bankproof-m1-proxy-v1" &&
      px.is_bcb_m1 === false && /Not BCB M1/.test(html) &&
      /is_bcb_m1: false/.test(html));
check("M1 proxy participants match cross-bank institutions",
      JSON.stringify(px.participants) ===
      JSON.stringify(cb.institutions.map(i => i.institution_id)));
check("M1 proxy FULL and PARTIAL coverage both present and labelled",
      px.rows.some(r => r.coverage_state === "FULL" && !r.is_partial) &&
      px.rows.some(r => r.coverage_state === "PARTIAL" && r.is_partial));
check("M1 PARTIAL rows name missing, never a system total",
      px.rows.filter(r => r.is_partial).every(r =>
        r.missing.length > 0 &&
        r.missing.every(m => r.contributions[m.institution_id] === null) &&
        /not a system total/.test(r.proxy_label)));
check("M1 proxy sums only the included contributions",
      px.rows.every(r => r.proxy_minor ===
        r.included.reduce((a, id) => a + r.contributions[id], 0)));
check("M1 flow NOT_COMPARABLE where coverage changed",
      px.rows.some(r => r.flow.state === "NOT_COMPARABLE" &&
                         r.flow.change_minor === null) &&
      px.rows.filter(r => r.flow.state === "COMPARABLE")
        .every(r => Number.isInteger(r.flow.change_minor)));
check("M1 reference labelled synthetic, not a BCB figure",
      /SYNTHETIC reference/.test(px.reference.label) &&
      /not a BCB figure/.test(px.reference.label));

console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
