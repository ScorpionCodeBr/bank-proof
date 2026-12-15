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
console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
