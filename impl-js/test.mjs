// Cross-implementation tests: node impl-js/test.mjs
// 1) golden vectors (tests/vectors/merkle-vectors.json)
// 2) generated cross-check vectors (impl-js/vectors-crosscheck.json)
// 3) the published example proof object (spec/proof-object.example.json)
// 4) tamper cases must fail verification
// 8) transparency log vs Python transparency.py (section 8 below)
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import {
  MerkleSumTree, verifyInclusion, deriveAccountId, canonicalSnapshotHash,
  signSnapshot, verifySnapshot, groupCount, partitionGroups,
} from "./bankproof.mjs";
import { checkSnapshotV2, parseDecimal } from "./ratios.mjs";
import {
  DEFAULT_POLICY, policyFromDict, classifyAttestation,
  classifyValuation, displayLabel, snapshotLabel,
} from "./freshness.mjs";
import {
  Archivist, KeyTransparencyLog, MirrorKeyRegistry, MirrorReceipt,
  TransparencyLog,
  checkHistoryStatus, declareRoles, ed25519PublicKey, ed25519Sign,
  ed25519Verify, historyVerdict, lintSnapshot, signMirrorReceipt,
  snapshotKeyStatus, verifyMirrorReceipt,
} from "./transparency.mjs";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const readJson = (p) => JSON.parse(readFileSync(join(root, p), "utf8"));
let passed = 0;
const check = (name, fn) => { fn(); passed++; console.log(`ok - ${name}`); };

// 1) Golden vectors pinned by the Python implementation.
const golden = readJson("tests/vectors/merkle-vectors.json");
check("golden empty tree", () => {
  const t = new MerkleSumTree(golden.empty_tree.balances);
  assert.equal(t.rootHex, golden.empty_tree.root_hex);
  assert.equal(t.total, BigInt(golden.empty_tree.total));
});
for (const [i, v] of golden.roots.entries()) {
  check(`golden root ${i} (${Object.keys(v.balances).length} accounts)`, () => {
    assert.equal(new MerkleSumTree(v.balances).rootHex, v.root_hex);
  });
}

// 2) Generated cross-check vectors (grouped mode, salts, boundaries).
const cross = readJson("impl-js/vectors-crosscheck.json");
for (const c of cross.cases) {
  check(`crosscheck ${c.name}`, () => {
    const salt = Buffer.from(c.snapshot_salt_hex, "hex");
    const t = new MerkleSumTree(c.balances, { snapshotSalt: salt });
    assert.equal(t.rootHex, c.root_hex);
    assert.equal(t.total.toString(), c.total);
    assert.equal(t.grouped, c.grouped);
    assert.equal(t.kAnonymity, c.k_anonymity);
    assert.equal(t.privacyFloorMet, c.privacy_floor_met);
    assert.equal(t.treeDepth, c.tree_depth);
    if (c.example_proof) {
      const p = c.example_proof;
      assert.equal(deriveAccountId(p.account_ref, salt).toString("hex"),
                   p.account_id_hex);
      // The JS proof must equal the Python proof byte-for-byte.
      assert.deepEqual(t.inclusionProof(p.account_ref), {
        group_leaf_hashes: p.group_leaf_hashes,
        group_sum: p.group_sum,
        main_proof: p.main_proof,
      });
      assert.equal(verifyInclusion(c.root_hex, c.total,
        Buffer.from(p.account_id_hex, "hex"), p.balance, p), true);
    }
  });
}

// 3) Published example proof object: inclusion proof + canonical hash.
const example = readJson("spec/proof-object.example.json");
check("example proof object inclusion proof verifies", () => {
  const p = example.example_inclusion_proof;
  assert.equal(verifyInclusion(
    example.liabilities_merkle_root, example.liabilities_total_committed,
    Buffer.from(p.account_id, "hex"), p.balance, p,
    { leafCount: example.liabilities_leaf_count }), true);
});
check("example proof object canonical snapshot hash matches Python", () => {
  assert.equal(canonicalSnapshotHash(example),
               cross.example_proof_object_canonical_hash);
});

// 4) Tampering must fail: balance, total, group sum, sibling sum.
const grouped = cross.cases.find((c) => c.name === "n100");
const gp = grouped.example_proof;
const gid = Buffer.from(gp.account_id_hex, "hex");
check("tampered balance fails", () => {
  assert.equal(verifyInclusion(grouped.root_hex, grouped.total, gid,
    BigInt(gp.balance) + 1n, gp), false);
});
check("tampered total fails", () => {
  assert.equal(verifyInclusion(grouped.root_hex,
    BigInt(grouped.total) + 1n, gid, gp.balance, gp), false);
});
check("tampered group_sum fails", () => {
  const bad = { ...gp, group_sum: (BigInt(gp.group_sum) + 1n).toString() };
  assert.equal(verifyInclusion(grouped.root_hex, grouped.total, gid,
    gp.balance, bad), false);
});
check("tampered sibling_sum fails", () => {
  const bad = structuredClone(gp);
  const step = bad.main_proof.find((e) => e !== null);
  step.sibling_sum = (BigInt(step.sibling_sum) + 1n).toString();
  assert.equal(verifyInclusion(grouped.root_hex, grouped.total, gid,
    gp.balance, bad), false);
});
check("unknown account proof is null; malformed proof is false", () => {
  const t = new MerkleSumTree(grouped.balances);
  assert.equal(t.inclusionProof("no-such-account"), null);
  assert.equal(verifyInclusion(grouped.root_hex, grouped.total, gid,
    gp.balance, { group_leaf_hashes: null, group_sum: null,
                  main_proof: "nope" }), false);
});

// 5) Whole proof-object verifier vs Python verify_snapshot:
// verdict AND every per-check status must agree on all 28 cases
// (PASS with leaves / with group roots, INCOMPLETE, FAILED, and
// the round-268 key-log cases: valid/forged/wrong-key/tampered
// Ed25519 bank signature, unknown/revoked/late-published key,
// stale/missing revocation check, malformed evaluation time).
const snap = readJson("impl-js/snapshot-crosscheck.json");
for (const c of snap.cases) {
  check(`verifySnapshot ${c.name} -> ${c.expected_verdict}`, () => {
    let keyLog = null;
    if (c.key_log) {
      keyLog = new KeyTransparencyLog();
      for (const k of c.key_log.keys) {
        keyLog.publishKey(k.key_id, k.public_key, k.published_by,
                          k.published_at);
        if (k.revoked_by)
          keyLog.revokeKey(k.key_id, k.revoked_by,
                           k.revocation_reason, k.revoked_at);
      }
    }
    const r = verifySnapshot(c.proof_object,
      { leaves: c.leaves, groupRoots: c.group_roots,
        keyLog, at: c.at });
    assert.equal(r.verdict, c.expected_verdict);
    const statuses = Object.fromEntries(
      Object.entries(r.checks).map(([k, v]) => [k, v.status]));
    assert.deepEqual(statuses, c.expected_check_statuses);
    assert.equal(r.limitations.length, 3);
  });
}
check("signSnapshot reproduces the Python signature byte-for-byte", () => {
  const c = snap.cases.find((x) => x.name === "signed-valid-key-log");
  // Test-only deterministic seed used by the vector generator.
  assert.equal(signSnapshot(c.proof_object,
                            Buffer.from("11".repeat(32), "hex")),
               c.proof_object.bank_signature);
});
check("verifySnapshot published example is INCOMPLETE (no data/sig/receipt)", () => {
  const r = verifySnapshot(example);
  assert.equal(r.verdict, "INCOMPLETE");
  assert.equal(r.checks.root_recomputation.status, "skipped");
  assert.equal(r.checks.bank_signature.status, "incomplete");
});

// 6) Basel ratio checks vs Python check_snapshot_v2: status, flags,
// effective/hard CET1 minima, floored RWA and every per-check
// pass/fail must agree on all 30 cases (PASS / BUFFER_BREACH /
// FAIL / INCOMPLETE, BR parcel floor, exact-decimal boundary).
const ratios = readJson("impl-js/ratios-crosscheck.json");
for (const c of ratios.cases) {
  check(`ratios ${c.name} -> ${c.expected_status}`, () => {
    const r = checkSnapshotV2(c.snapshot);
    assert.equal(r.status, c.expected_status);
    assert.deepEqual(r.flags, c.expected_flags);
    assert.equal(r.effective_cet1_min_bps,
                 c.expected_effective_cet1_min_bps);
    assert.equal(r.cet1_hard_min_bps, c.expected_cet1_hard_min_bps);
    assert.equal(r.floored_rwa, c.expected_floored_rwa);
    assert.deepEqual(r.checks, c.expected_checks);
  });
}
check("ratios rejects binary float amounts (published decimal only)", () => {
  assert.throws(() => parseDecimal(0.07), TypeError);
  assert.throws(() => checkSnapshotV2(
    { ...ratios.cases[0].snapshot, cet1: 62000000.5 }), TypeError);
});

// 7) Freshness policy vs Python freshness.py: label, freshness,
// inherited-from record and reasons agree on all generated cases;
// attestation/valuation boundaries, the full 3x6 display matrix
// (incl. SUPERSEDED never displaying PASS) and the default policy.
const fresh = readJson("impl-js/freshness-crosscheck.json");
for (const c of fresh.cases) {
  check(`freshness ${c.name} -> ${c.expected_label}`, () => {
    const policy = c.policy ? policyFromDict(c.policy) : DEFAULT_POLICY;
    const [label, a] = snapshotLabel(
      c.age_hours, c.verdict, c.dependencies, policy);
    assert.equal(label, c.expected_label);
    assert.equal(a.freshness, c.expected_freshness);
    assert.deepEqual(a.freshness_inherited_from,
                     c.expected_inherited_from);
    assert.deepEqual(a.reasons, c.expected_reasons);
  });
}
check("freshness attestation/valuation boundaries", () => {
  for (const c of fresh.attestation) {
    assert.equal(classifyAttestation(c.age_days), c.expected);
  }
  for (const c of fresh.valuation) {
    assert.equal(classifyValuation(c.age_days), c.expected);
  }
});
check("freshness display matrix 3x6", () => {
  assert.equal(fresh.display_matrix.length, 18);
  for (const c of fresh.display_matrix) {
    assert.equal(displayLabel(c.freshness, c.verdict), c.expected);
  }
  assert.equal(displayLabel("FRESH", "SUPERSEDED"), "SUPERSEDED");
});
check("freshness default policy matches Python", () => {
  assert.deepEqual({ ...DEFAULT_POLICY }, fresh.default_policy);
});
check("freshness rejects negative/NaN/boolean ages", () => {
  for (const bad of [-1, NaN, Infinity, true, "12"]) {
    assert.throws(() => snapshotLabel(bad, "PASS"));
    assert.throws(() => classifyAttestation(bad));
    assert.throws(() => classifyValuation(bad));
  }
  assert.throws(() => displayLabel("FRESH", "MAYBE"));
  assert.throws(() => snapshotLabel(2, "PASS", [["SGS", "OLD"]]));
});

// 8) Transparency log vs Python transparency.py: RFC 8032 TEST 1,
// entry hashes / STH roots / signatures byte-for-byte over log
// sizes 0..9, inclusion proofs (sizes 1..9) and all consistency
// pairs 1..9, negative proofs, roles, the key-transparency
// scenario (incl. revoked-key resurrection refused), snapshot key
// status (stale/future checked_at), mirror history, lint findings
// and the full archivist scenario (duplicate/supersession refusals
// recorded, never crashes).
const transp = readJson("impl-js/transparency-crosscheck.json");
const outcome = (fn) => {
  try { return { result: fn() }; }
  catch (e) { return { error: e.name, message: e.message }; }
};
check("transparency RFC 8032 TEST 1 (sign/verify/public key)", () => {
  const v = transp.rfc8032_test1;
  const seed = Buffer.from(v.secret_key, "hex");
  assert.equal(ed25519PublicKey(seed).toString("hex"), v.public_key);
  const sig = ed25519Sign(Buffer.from(v.message_hex, "hex"), seed,
                          Buffer.from(v.public_key, "hex"));
  assert.equal(sig.toString("hex"), v.signature);
  assert.equal(ed25519Verify(sig, Buffer.alloc(0),
                             Buffer.from(v.public_key, "hex")), true);
  assert.equal(ed25519Verify(sig, Buffer.from("x"),
                             Buffer.from(v.public_key, "hex")), false);
  assert.equal(ed25519Verify(Buffer.alloc(64), Buffer.alloc(0),
                             Buffer.from(v.public_key, "hex")), false);
  assert.throws(() => ed25519Sign(Buffer.alloc(0), seed,
                                  Buffer.alloc(32)),
                (e) => e.name === "ValueError");
});
check("transparency log entries + STHs byte-for-byte (sizes 0..9)", () => {
  const L = transp.log;
  const log = new TransparencyLog(Buffer.from(L.seed_hex, "hex"));
  assert.equal(log.public_key.toString("hex"), L.public_key);
  assert.deepEqual(log.signedTreeHead(L.sth_timestamps[0]).toDict(),
                   L.sths[0]);
  L.inputs.forEach((input, i) => {
    const entry = log.append(input.snapshot_hash, input.timestamp,
                             input.verdict);
    assert.deepEqual(entry.toDict(), L.entries[i]);
    const sth = log.signedTreeHead(L.sth_timestamps[i + 1]);
    assert.deepEqual(sth.toDict(), L.sths[i + 1]);
    assert.equal(sth.verify(log.public_key), true);
  });
});
for (const c of transp.log.inclusion) {
  check(`transparency inclusion size ${c.tree_size} index ${c.index}`, () => {
    // Regenerate the proof in JS from the same inputs and compare.
    const log = new TransparencyLog(
      Buffer.from(transp.log.seed_hex, "hex"));
    for (let i = 0; i < c.tree_size; i++) {
      const input = transp.log.inputs[i];
      log.append(input.snapshot_hash, input.timestamp, input.verdict);
    }
    assert.deepEqual(log.inclusionProof(c.index), c.proof);
    assert.equal(TransparencyLog.verifyInclusion(
      Buffer.from(c.leaf_hash, "hex"), c.index, c.tree_size, c.proof,
      Buffer.from(c.root_hash, "hex")), c.expected);
  });
}
for (const c of transp.log.inclusion_negatives) {
  check(`transparency inclusion negative ${c.name}`, () => {
    assert.equal(c.expected, false);
    assert.equal(TransparencyLog.verifyInclusion(
      Buffer.from(c.leaf_hash, "hex"), c.index, c.tree_size, c.proof,
      Buffer.from(c.root_hash, "hex")), false);
  });
}
check("transparency consistency proofs all pairs 1..9 + negatives", () => {
  const L = transp.log;
  const log = new TransparencyLog(Buffer.from(L.seed_hex, "hex"));
  for (const input of L.inputs) {
    log.append(input.snapshot_hash, input.timestamp, input.verdict);
  }
  for (const c of L.consistency) {
    assert.deepEqual(log.consistencyProof(c.first_size, c.second_size),
                     c.proof);
    assert.equal(TransparencyLog.verifyConsistency(
      Buffer.from(c.first_root, "hex"), Buffer.from(c.second_root, "hex"),
      c.first_size, c.second_size, c.proof), c.expected);
  }
  for (const c of L.consistency_negatives) {
    assert.equal(c.expected, false, c.name);
    assert.equal(TransparencyLog.verifyConsistency(
      Buffer.from(c.first_root, "hex"), Buffer.from(c.second_root, "hex"),
      c.first_size, c.second_size, c.proof), false, c.name);
  }
});
for (const c of transp.roles) {
  check(`transparency roles ${c.name}`, () => {
    assert.deepEqual(outcome(() => declareRoles(c.institution, c.roles)),
                     c.expected);
  });
}
check("transparency key log scenario (no resurrection)", () => {
  const K = transp.keys;
  const log = new KeyTransparencyLog();
  const base = K.base_ts;
  const steps = {
    publish_not_2of2: () => log.publishKey("key-1", K.public_key,
                                            ["bank"], base),
    publish_ok: () => ({ ...log.publishKey(
      "key-1", K.public_key, ["auditor", "bank"], base) }),
    check_before_publication: () => log.checkKey("key-1", base - 1),
    check_active: () => log.checkKey("key-1", base + 60),
    check_rotation_overdue: () => log.checkKey("key-1",
                                               base + 91 * 86400),
    check_unknown: () => log.checkKey("nope", base),
    republish_active_id: () => log.publishKey(
      "key-1", "cd".repeat(32), ["bank", "auditor"], base + 10),
    revoke_by_supervisor: () => log.revokeKey(
      "key-1", "supervisor", "compromise", base + 100),
    revoke_ok: () => ({ ...log.revokeKey(
      "key-1", "auditor", "compromise suspected", base + 100) }),
    check_revoked: () => log.checkKey("key-1", base + 200),
    republish_revoked_id_resurrection: () => log.publishKey(
      "key-1", K.public_key, ["bank", "auditor"], base + 300),
    revoke_again_idempotent: () => ({ ...log.revokeKey(
      "key-1", "bank", "again", base + 400) }),
    revoke_unknown: () => log.revokeKey("nope", "bank", "x", base),
    publish_bad_public_key: () => log.publishKey(
      "key-2", "not-hex", ["bank", "auditor"], base),
  };
  for (const step of K.steps) {
    assert.deepEqual(outcome(steps[step.name]), step.expected, step.name);
  }
});
check("transparency snapshot key status (stale/future checked_at)", () => {
  const S = transp.snapshot_key_status;
  const base = transp.keys.base_ts;
  const log = new KeyTransparencyLog();
  log.publishKey("key-1", "ab".repeat(32), ["bank", "auditor"], base);
  log.publishKey("key-old", "cd".repeat(32), ["bank", "auditor"],
                 base - 100 * 86400);
  log.publishKey("key-revoked", "ef".repeat(32), ["bank", "auditor"],
                 base);
  log.revokeKey("key-revoked", "bank", "compromise", base + 50);
  for (const c of S.cases) {
    assert.deepEqual(snapshotKeyStatus(c.snapshot, log, S.at),
                     c.expected, c.name);
  }
});
check("transparency mirror history status + verdict", () => {
  const H = transp.history;
  const toReceipt = (r) => new MirrorReceipt(
    r.mirror_id, r.mirror_kind, r.snapshot_hash, r.observed_at,
    r.signature_hex, r.independent_of_supervisor,
    r.independent_of_fund_governor);
  for (const c of H.cases) {
    const receipts = c.receipts.map(toReceipt);
    assert.deepEqual(
      checkHistoryStatus(H.snapshot_hash, receipts, H.now),
      c.expected_status, c.name);
    assert.equal(historyVerdict(H.snapshot_hash, receipts, H.now),
                 c.expected_verdict, c.name);
  }
  for (const c of H.error_cases) {
    assert.deepEqual(outcome(() => toReceipt(c.receipt).mirror_id),
                     c.expected, c.name);
  }
  // Registry cases: verified receipts only, registry authority.
  const R = H.registry;
  const registry = new MirrorKeyRegistry();
  for (const reg of R.registrations) {
    registry.registerMirror(reg.mirror_id, reg.mirror_kind,
                            reg.public_key,
                            reg.independent_of_supervisor,
                            reg.independent_of_fund_governor,
                            reg.registered_at);
  }
  for (const rev of R.revocations) {
    registry.revokeMirror(rev.mirror_id, rev.reason, rev.revoked_at);
  }
  for (const c of R.cases) {
    const receipts = c.receipts.map(toReceipt);
    assert.deepEqual(
      receipts.map((r) => verifyMirrorReceipt(r, registry)),
      c.expected_verify, c.name);
    assert.deepEqual(
      checkHistoryStatus(H.snapshot_hash, receipts, H.now, 24, registry),
      c.expected_status, c.name);
    assert.equal(historyVerdict(H.snapshot_hash, receipts, H.now, 24,
                                registry),
                 c.expected_verdict, c.name);
  }
  const pub = R.registrations[0].public_key;
  const regErrors = {
    reregister: () => registry.registerMirror(
      "ledger-1", "public_ledger", pub, true, true,
      R.registrations[0].registered_at).mirror_id,
    revoke_unknown: () => registry.revokeMirror("ghost", "x", H.now)
      .mirror_id,
    register_bad_kind: () => new MirrorKeyRegistry().registerMirror(
      "m", "Supervisor", pub, true, true,
      R.registrations[0].registered_at).mirror_id,
    register_bad_key: () => new MirrorKeyRegistry().registerMirror(
      "m", "public_ledger", "zz", true, true,
      R.registrations[0].registered_at).mirror_id,
  };
  for (const c of R.error_cases) {
    assert.deepEqual(outcome(regErrors[c.name]), c.expected, c.name);
  }
  // JS signing reproduces the Python signature byte-for-byte.
  const secret = Buffer.from(Array.from({ length: 32 }, (_, i) => i + 32));
  const signedCase = R.cases.find((c) => c.name === "verified_independent");
  const r0 = signedCase.receipts[0];
  assert.equal(
    signMirrorReceipt(r0.mirror_id, r0.mirror_kind, r0.snapshot_hash,
                      r0.observed_at, secret, ed25519PublicKey(secret)),
    r0.signature_hex);
});
check("transparency lint findings", () => {
  const log = new KeyTransparencyLog();
  log.publishKey("key-1", "ab".repeat(32), ["bank", "auditor"],
                 transp.keys.base_ts);
  for (const c of transp.lint.cases) {
    assert.deepEqual(lintSnapshot(c.snapshot, log, transp.lint.at),
                     c.expected_findings, c.name);
  }
});
check("transparency archivist scenario (refusals recorded)", () => {
  const A = transp.archivist;
  const log = new TransparencyLog(Buffer.from(A.seed_hex, "hex"));
  const keyLog = new KeyTransparencyLog();
  keyLog.publishKey("key-1", "ab".repeat(32), ["bank", "auditor"],
                    A.base_ts);
  const arch = new Archivist("archivist-a", log, keyLog);
  // verifySnapshot-shaped stub (round 271): the archivist must
  // pass its own key log and the acceptance timestamp.
  const verifyStub = (snapshot, opts) => {
    assert.strictEqual(opts.keyLog, keyLog);
    assert.strictEqual(opts.at, snapshot.timestamp);
    return { verdict: snapshot.force_fail ? "FAIL" : "PASS" };
  };
  let dispute = null;
  const snap3 = A.steps.find((s) => s.name === "supersede_ok")
    .snapshot.snapshot_hash;
  const at = A.base_ts + 3600;
  const disputeSteps = {
    register_dispute: () => {
      dispute = arch.registerDispute(snap3, "inclusion", "claimant-7",
                                     at + 600);
      return { ...dispute };
    },
    register_unknown_type: () => ({ ...arch.registerDispute(
      snap3, "vibes", "claimant-7", at + 660) }),
    resolve_dispute: () => ({ ...arch.resolveDispute(
      dispute, "Upheld", at + 720) }),
    resolve_again_refused: () => ({ ...arch.resolveDispute(
      dispute, "Dismissed", at + 780) }),
  };
  for (const step of A.steps) {
    let got;
    if (step.kind === "accept") {
      got = outcome(() => arch.acceptSnapshot(
        step.snapshot, step.timestamp,
        step.with_verify === false ? null : verifyStub));
    } else if (step.kind === "inclusion") {
      got = outcome(() => arch.inclusionCheck(
        "acct-00001", 12345, { stub: true }, step.snapshot_hash,
        step.proof_object, () => step.stub_ok));
    } else if (step.kind === "dispute") {
      got = outcome(disputeSteps[step.name]);
    } else if (step.kind === "access") {
      got = outcome(() => arch.recordAccess(
        "guarantee_fund", "creditor_list_commitment", snap3, at + 840));
    }
    assert.deepEqual(got, step.expected, step.name);
  }
  assert.deepEqual(log.entries.map((e) => e.toDict()), A.final.entries);
  assert.deepEqual(log.refusals, A.final.refusals);
  assert.deepEqual(log.superseded, A.final.superseded);
  assert.deepEqual(arch.disputes, A.final.disputes);
  assert.deepEqual(arch.access_register, A.final.access_register);
});


check("archivist wires key log into verify; no verifier is INCOMPLETE",
      () => {
  const at = transp.keys.base_ts + 3600;
  const keyLog = new KeyTransparencyLog();
  keyLog.publishKey("key-1", "ab".repeat(32), ["bank", "auditor"],
                    transp.keys.base_ts);
  const log = new TransparencyLog(Buffer.from(transp.archivist.seed_hex,
                                              "hex"));
  const arch = new Archivist("archivist-a", log, keyLog);
  const snap = (hash) => ({
    snapshot_hash: hash, key_id: "key-1",
    key_revocation_checked_at: at,
    liabilities_merkle_root: "12".repeat(32),
    liabilities_total_committed: 920000000,
    timestamp: at, bank: "synthetic-bank",
  });
  let seen = null;
  const ok = arch.acceptSnapshot(snap("aa".repeat(32)), at,
    (snapshot, opts) => { seen = opts; return { verdict: "PASS" }; });
  assert.equal(ok.verdict, "PASS");
  assert.strictEqual(seen.keyLog, keyLog);
  assert.equal(seen.at, at);
  const unverified = arch.acceptSnapshot(snap("bb".repeat(32)), at + 60);
  assert.equal(unverified.accepted, true);
  assert.equal(unverified.verdict, "INCOMPLETE");
  assert.equal(log.entries[1].verdict, "INCOMPLETE");
});


// 9) Emulated pilot publications verified by the JS stranger
// (round 275): the bundle Python exported is re-verified end to
// end here — signature under the published key, root/total from
// the leaf list, hash chain, and the reconciliation arithmetic.
// The reconciliation block is inside the canonical hash, so
// hiding the break must break verification, not just the report.
const pilot = readJson("impl-js/pilot-crosscheck.json");
const pilotKeyLog = () => {
  const kl = new KeyTransparencyLog();
  const e = pilot.key_log_entry;
  kl.publishKey(e.key_id, e.public_key, e.published_by, e.published_at);
  return kl;
};
check("pilot bundle: every day PASSes JS stranger verification", () => {
  assert.equal(pilot.format, "bankproof-pilot-bundle-v1");
  assert.equal(pilot.emulated, true);
  assert.equal(pilot.publications.length, 11); // 12 days, 1 gap
  const kl = pilotKeyLog();
  for (const pub of pilot.publications) {
    const v = verifySnapshot(pub.object,
      { leaves: pub.leaves, keyLog: kl });
    assert.equal(v.verdict, "PASS",
      `${pub.object.snapshot_id}: ${v.failures.join("; ")}`);
    assert.equal(canonicalSnapshotHash(pub.object), pub.snapshot_hash);
  }
});
check("pilot bundle: hash chain links across the gap day", () => {
  const pubs = pilot.publications;
  assert.equal(pubs[0].object.previous_snapshot_hash, "00".repeat(32));
  for (let i = 1; i < pubs.length; i++)
    assert.equal(pubs[i].object.previous_snapshot_hash,
                 pubs[i - 1].snapshot_hash);
  const gaps = pubs.filter(
    (p) => p.object.reconciliation.publication_gap_days > 0);
  assert.equal(gaps.length, 1);
  assert.equal(gaps[0].object.reconciliation.publication_gap_days, 1);
});
check("pilot bundle: reconciliation arithmetic holds daily", () => {
  let prevDeposits = null;
  for (const { object: o } of pilot.publications) {
    const r = o.reconciliation;
    assert.equal(r.emulated, true);
    assert.equal(r.unreconciled,
      r.spi_net_settlement - r.demand_deposits_delta
        + r.suspense_resolved);
    assert.equal(r.m1_share_bps,
      Math.floor(r.demand_deposits_total * 10000
                 / r.system_m1_emulated));
    assert.ok(r.demand_deposits_total <= r.system_m1_emulated);
    if (prevDeposits !== null)
      assert.equal(r.demand_deposits_total - prevDeposits,
                   r.demand_deposits_delta);
    prevDeposits = r.demand_deposits_total;
    assert.equal(o.assets_total,
                 o.liabilities_total + o.equity_total);
  }
  const breaks = pilot.publications.filter(
    (p) => p.object.reconciliation.unreconciled !== 0);
  assert.equal(breaks.length, 1);
  assert.equal(breaks[0].object.reconciliation.unreconciled, 1234567);
  assert.equal(
    breaks[0].leaves["liab:suspense-unallocated-spi-credits"], 1234567);
});
check("pilot bundle: hiding the break breaks JS verification", () => {
  const kl = pilotKeyLog();
  const pub = pilot.publications.find(
    (p) => p.object.reconciliation.unreconciled !== 0);
  for (const mutate of [
    (o) => { o.reconciliation.unreconciled = 0; },
    (o) => { o.reconciliation.suspense_balance = 0; },
    (o) => { o.reconciliation.m1_share_bps = 0; },
    (o) => { o.reconciliation.publication_gap_days = 99; },
    (o) => { delete o.reconciliation; },
  ]) {
    const forged = structuredClone(pub.object);
    mutate(forged);
    assert.notEqual(canonicalSnapshotHash(forged), pub.snapshot_hash);
    const v = verifySnapshot(forged, { leaves: pub.leaves, keyLog: kl });
    assert.equal(v.verdict, "FAILED", v.failures.join("; "));
  }
});
check("canonical hash: nested key order does not matter, floats throw", () => {
  const pub = pilot.publications[0];
  const shuffled = structuredClone(pub.object);
  shuffled.reconciliation = Object.fromEntries(
    Object.entries(shuffled.reconciliation).reverse());
  assert.equal(canonicalSnapshotHash(shuffled), pub.snapshot_hash);
  const bad = structuredClone(pub.object);
  bad.reconciliation.unreconciled = 0.5;
  assert.throws(() => canonicalSnapshotHash(bad), TypeError);
});

// Round 327 hostile cost: counting groups must never pay for a
// leaf count an untrusted object merely declares (160M declared
// leaves cost ~3.6s CPU / ~900MiB materialising the partition;
// the Python mirror was OOM-killed at 10**12).
check("groupCount equals partitionGroups length", () => {
  for (const size of [2, 3, 16, 17])
    for (let n = 0; n < 2000; n++)
      assert.equal(groupCount(n, size), partitionGroups(n, size).length);
});
check("declared 10**12 leaves, one group root: fast FAILED", () => {
  const obj = structuredClone(pilot.publications[0].object);
  obj.liabilities_leaf_count = 10 ** 12;
  obj.k_anonymity = 16; obj.privacy_floor_met = true;
  obj.coverage = { coverage_count: 0, coverage_value: 0 };
  const cpu0 = process.cpuUsage();
  const v = verifySnapshot(obj, { groupRoots: [["00".repeat(32), 0]] });
  const cpu = process.cpuUsage(cpu0);
  assert.equal(v.verdict, "FAILED");
  assert.ok((cpu.user + cpu.system) / 1000 < 500, "counting is arithmetic");
});

console.log(`\n${passed} checks passed — JS and Python agree.`);
