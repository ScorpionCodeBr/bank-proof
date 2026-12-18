// BankProof — second implementation (JavaScript, Node >= 18, zero deps).
//
// Independent reimplementation of canonical encoding v1
// (src/bankproof/merkle.py) and of the standalone inclusion verifier +
// canonical snapshot hash (src/bankproof/verify.py), written from the
// encoding specification in the Python module docstring. Roadmap v0.2
// asks for a second implementation (Rust or Go) so that "same input,
// same output, same hashes; disagreement is a bug, publicly". No Rust
// or Go toolchain was available in the environment where this was
// written (2026-12-15), so this JavaScript version is the interim
// cross-check; a Rust/Go port should reproduce the same vectors.
//
// Sums and balances are BigInt internally (u64 range, as in Python).
// Proof objects emitted here carry sums as decimal strings so values
// above Number.MAX_SAFE_INTEGER survive JSON round-trips; the
// verifier accepts number | string | bigint for every sum/balance.
//
// Honest limits (same as the Python prototype): this checks structure
// and arithmetic, not input honesty or completeness; the bank
// signature is cryptographically verified only when a key log is
// supplied to verifySnapshot (opts.keyLog); synthetic data only —
// do not use for a real bank.
import { createHash } from "node:crypto";
import {
  ed25519Sign, ed25519Verify, snapshotKeyStatus,
} from "./transparency.mjs";

export const ENCODING_VERSION = 1;
export const K_ANONYMITY = 16;
const U64_MAX = 1n << 64n; // exclusive upper bound, as in Python
const ID_DOMAIN_STRING = Buffer.from("bankproof-id-v1", "utf8");
export const DEFAULT_SNAPSHOT_SALT = Buffer.alloc(32);

const sha256 = (buf) => createHash("sha256").update(buf).digest();
const be32 = (n) => { const b = Buffer.alloc(4); b.writeUInt32BE(n); return b; };
const be64 = (n) => { const b = Buffer.alloc(8); b.writeBigUInt64BE(n); return b; };

export function toU64(value, what = "value") {
  let v;
  if (typeof value === "bigint") v = value;
  else if (typeof value === "number" && Number.isSafeInteger(value)) v = BigInt(value);
  else if (typeof value === "string" && /^(0|[1-9][0-9]*)$/.test(value)) v = BigInt(value);
  else throw new TypeError(`${what} must be a u64 (bigint, safe integer, or decimal string)`);
  if (v < 0n || v >= U64_MAX) throw new RangeError(`${what} must fit in u64`);
  return v;
}

function checkSalt(salt) {
  if (!Buffer.isBuffer(salt) || salt.length !== 32)
    throw new RangeError("snapshot_salt must be exactly 32 bytes");
  return salt;
}

/** Canonical 16-byte account id for a snapshot (see merkle.py). */
export function deriveAccountId(accountRef, snapshotSalt = DEFAULT_SNAPSHOT_SALT) {
  checkSalt(snapshotSalt);
  return sha256(Buffer.concat([
    ID_DOMAIN_STRING, snapshotSalt, Buffer.from(accountRef, "utf8"),
  ])).subarray(0, 16);
}

export function leafHash(accountId, balance) {
  if (!Buffer.isBuffer(accountId) || accountId.length !== 16)
    throw new RangeError("account_id must be exactly 16 bytes");
  return sha256(Buffer.concat([be32(0), accountId, be64(toU64(balance, "balance"))]));
}

export function nodeHash(left, leftSum, right, rightSum) {
  if (left.length !== 32 || right.length !== 32)
    throw new RangeError("child hashes must be 32 bytes");
  const ls = toU64(leftSum, "left_sum"), rs = toU64(rightSum, "right_sum");
  if (ls + rs >= U64_MAX) throw new RangeError("node sum overflows u64");
  return sha256(Buffer.concat([be32(1), left, be64(ls), right, be64(rs)]));
}

export function groupRoot(leafHashes, groupSum) {
  if (leafHashes.length < K_ANONYMITY)
    throw new RangeError("group below k-anonymity floor");
  return sha256(Buffer.concat([
    be32(2), be32(leafHashes.length), ...leafHashes,
    be64(toU64(groupSum, "group_sum")),
  ]));
}

export function emptyRoot() {
  return { hash: sha256(Buffer.concat([be32(4), Buffer.from("empty", "utf8")])),
           total: 0n };
}

function nextLevel(level) {
  const nxt = [];
  for (let i = 0; i < level.length; i += 2) {
    if (i + 1 < level.length) {
      const [lh, ls] = level[i], [rh, rs] = level[i + 1];
      nxt.push([nodeHash(lh, ls, rh, rs), ls + rs]);
    } else nxt.push(level[i]); // odd node promoted unchanged
  }
  return nxt;
}

function buildLevels(nodes) {
  if (nodes.length === 0) return [];
  const levels = [nodes.slice()];
  while (levels[levels.length - 1].length > 1)
    levels.push(nextLevel(levels[levels.length - 1]));
  return levels;
}

/** (start, length) per group; [] when n < size (sub-floor). */
export function partitionGroups(n, size = K_ANONYMITY) {
  if (n < size) return [];
  const groups = [];
  let start = 0, remaining = n;
  while (remaining > 0) {
    if (remaining <= 2 * size - 1) { groups.push([start, remaining]); break; }
    groups.push([start, size]);
    start += size; remaining -= size;
  }
  return groups;
}

/** partitionGroups(n, size).length in O(1), without the list.
 * The verifier's n is DECLARED by an untrusted proof object:
 * materialising the partition for 160M declared leaves cost
 * ~3.6s of CPU and ~900MiB before the count mismatch was
 * reported, and the Python mirror was OOM-killed at 10**12
 * (measured 2026-12-18, round 327). partitionGroups stays for
 * tree building, where n is the real leaf list length. */
export function groupCount(n, size = K_ANONYMITY) {
  if (n < size) return 0;
  return Math.floor((n - size) / size) + 1;
}

// Python compares str by code point; JS "<" compares UTF-16 code
// units, which differs for characters outside the BMP. Compare by
// code point so leaf order matches Python for every account ref.
function compareCodePoints(a, b) {
  const ia = a[Symbol.iterator](), ib = b[Symbol.iterator]();
  for (;;) {
    const na = ia.next(), nb = ib.next();
    if (na.done && nb.done) return 0;
    if (na.done) return -1;
    if (nb.done) return 1;
    const d = na.value.codePointAt(0) - nb.value.codePointAt(0);
    if (d !== 0) return d;
  }
}

function proofForIndex(levels, idx) {
  const proof = [];
  for (const level of levels.slice(0, -1)) {
    const sibling = idx ^ 1;
    if (sibling < level.length) {
      proof.push({
        direction: idx % 2 === 0 ? "R" : "L",
        sibling_hash: level[sibling][0].toString("hex"),
        sibling_sum: level[sibling][1].toString(),
      });
    } else proof.push(null); // promoted level, no sibling
    idx = Math.floor(idx / 2);
  }
  return proof;
}

/**
 * Merkle sum tree over liabilities — mirror of Python MerkleSumTree.
 * balances: Map or plain object, account ref -> balance (minor units).
 */
export class MerkleSumTree {
  constructor(balances, { snapshotSalt = DEFAULT_SNAPSHOT_SALT,
                          minGroup = K_ANONYMITY } = {}) {
    checkSalt(snapshotSalt);
    if (!Number.isInteger(minGroup) || minGroup < 2)
      throw new RangeError("min_group must be at least 2");
    const entries = balances instanceof Map
      ? [...balances.entries()] : Object.entries(balances);
    this.snapshotSalt = snapshotSalt;
    this.minGroup = minGroup;
    this.ids = new Map(entries.map(([ref]) => [ref, deriveAccountId(ref, snapshotSalt)]));
    // Leaves in canonical order: sorted by the 16-byte id, then ref.
    this.leaves = entries
      .map(([ref, bal]) => [ref, toU64(bal, "liability balance")])
      .sort((a, b) => Buffer.compare(this.ids.get(a[0]), this.ids.get(b[0]))
                      || compareCodePoints(a[0], b[0]));
    const leafEntries = this.leaves.map(([ref, bal]) =>
      ({ ref, bal, id: this.ids.get(ref), hash: leafHash(this.ids.get(ref), bal) }));

    this.grouped = false;
    this._groupList = [];
    this._groupPos = new Map();
    this._plainIndex = new Map();

    if (leafEntries.length === 0) {
      const e = emptyRoot();
      this.root = e.hash; this.total = e.total;
      this._levels = [];
      this.kAnonymity = 0; this.privacyFloorMet = false;
    } else if (leafEntries.length < minGroup) {
      this._levels = buildLevels(leafEntries.map((e) => [e.hash, e.bal]));
      [this.root, this.total] = this._levels[this._levels.length - 1][0];
      leafEntries.forEach((e, i) => this._plainIndex.set(e.ref, i));
      this.kAnonymity = leafEntries.length; this.privacyFloorMet = false;
    } else {
      // Stage 1: permute by H(snapshot_salt || account_id), then group.
      // Hash each leaf ONCE before sorting: hashing inside the
      // comparator cost two SHA-256 per comparison (n log n of
      // them) and made a 100k-leaf build ~10x the Python CPU
      // (14.1s vs 1.4s, measured 2026-12-18, round 327). Same
      // keys, same tie-break, stable sort: identical order.
      const permuted = leafEntries
        .map((e) => [sha256(Buffer.concat([snapshotSalt, e.id])), e])
        .sort((a, b) => Buffer.compare(a[0], b[0])
                        || Buffer.compare(a[1].id, b[1].id))
        .map(([, e]) => e);
      const groupNodes = [];
      for (const [start, length] of partitionGroups(permuted.length, minGroup)) {
        const group = permuted.slice(start, start + length);
        const gidx = this._groupList.length;
        group.forEach((e, pos) => this._groupPos.set(e.ref, [gidx, pos]));
        this._groupList.push(group);
        const groupSum = group.reduce((s, e) => s + e.bal, 0n);
        groupNodes.push([groupRoot(group.map((e) => e.hash), groupSum), groupSum]);
      }
      this._levels = buildLevels(groupNodes);
      [this.root, this.total] = this._levels[this._levels.length - 1][0];
      this.grouped = true;
      this.kAnonymity = minGroup; this.privacyFloorMet = true;
    }
  }

  get rootHex() { return this.root.toString("hex"); }
  get treeDepth() { return this._levels.length ? this._levels.length - 1 : 0; }

  /** JSON-form two-part proof, or null for an unknown account. */
  inclusionProof(accountRef) {
    if (!this.ids.has(accountRef)) return null;
    if (this.grouped) {
      const [gidx] = this._groupPos.get(accountRef);
      const group = this._groupList[gidx];
      return {
        group_leaf_hashes: group.map((e) => e.hash.toString("hex")),
        group_sum: group.reduce((s, e) => s + e.bal, 0n).toString(),
        main_proof: proofForIndex(this._levels, gidx),
      };
    }
    if (this._levels.length === 0) return null;
    return { group_leaf_hashes: null, group_sum: null,
             main_proof: proofForIndex(this._levels, this._plainIndex.get(accountRef)) };
  }

  verifyInclusion(accountRef, balance, proof) {
    if (proof === null || !this.ids.has(accountRef)) return false;
    return verifyInclusion(this.rootHex, this.total,
                           this.ids.get(accountRef), balance, proof);
  }
}

const isHex = (s, len) =>
  typeof s === "string" && s.length === len && /^[0-9a-fA-F]+$/.test(s);

/**
 * Standalone verifier — mirror of verify.py verify_inclusion.
 * Recomputes (root, total) from leaf + proof alone; never consults a
 * leaf list. Malformed input returns false, never throws.
 */
export function verifyInclusion(rootHex, total, accountId, balance, proof,
                                { leafCount = null } = {}) {
  try {
    if (!isHex(rootHex, 64)) return false;
    if (!Buffer.isBuffer(accountId) || accountId.length !== 16) return false;
    const bal = toU64(balance, "balance");
    const tot = toU64(total, "total");
    if (leafCount !== null && (!Number.isInteger(leafCount) || leafCount < 1))
      return false;
    if (proof === null || typeof proof !== "object") return false;
    const { group_leaf_hashes: groupLeafHashes, group_sum: groupSumRaw,
            main_proof: mainProof } = proof;
    if (groupLeafHashes !== null && !Array.isArray(groupLeafHashes)) return false;
    if (!Array.isArray(mainProof)) return false;
    if (leafCount !== null) {
      const maxDepth = leafCount > 1 ? Math.ceil(Math.log2(leafCount)) + 1 : 1;
      if (mainProof.length > maxDepth) return false;
      if ((leafCount >= K_ANONYMITY) !== (groupLeafHashes !== null)) return false;
    }

    let h = leafHash(accountId, bal);
    let s;
    if (groupLeafHashes !== null) {
      if (groupSumRaw === null || groupSumRaw === undefined) return false;
      const groupSum = toU64(groupSumRaw, "group_sum");
      // Asserted, not derived: must cover the known balance; format
      // v1 groups are 16..31 unique leaves (2026-12-17 correction).
      if (groupSum < bal) return false;
      if (groupLeafHashes.length < K_ANONYMITY
          || groupLeafHashes.length > 2 * K_ANONYMITY - 1) return false;
      if (new Set(groupLeafHashes.map((x) => String(x).toLowerCase())).size
          !== groupLeafHashes.length) return false;
      const leafHexes = groupLeafHashes.map((x) => {
        if (!isHex(x, 64)) throw new TypeError("bad group leaf hash");
        return Buffer.from(x, "hex");
      });
      if (!leafHexes.some((x) => x.equals(h))) return false;
      h = groupRoot(leafHexes, groupSum);
      s = groupSum;
    } else {
      if (groupSumRaw !== null && groupSumRaw !== undefined) return false;
      s = bal;
    }

    for (const entry of mainProof) {
      if (entry === null) continue; // promoted level
      const { direction, sibling_hash: sibHex, sibling_sum: sibSumRaw } = entry;
      if (direction !== "L" && direction !== "R") return false;
      if (!isHex(sibHex, 64)) return false;
      const sibSum = toU64(sibSumRaw, "sibling_sum");
      const sh = Buffer.from(sibHex, "hex");
      h = direction === "R" ? nodeHash(h, s, sh, sibSum)
                            : nodeHash(sh, sibSum, h, s);
      s += sibSum;
    }
    return h.toString("hex") === rootHex.toLowerCase() && s === tot;
  } catch {
    return false;
  }
}

// Fields covered by the canonical snapshot hash — must stay identical
// to CANONICAL_HASH_FIELDS in src/bankproof/verify.py.
export const CANONICAL_HASH_FIELDS = [
  "bank", "timestamp", "currency", "assets_total", "liabilities_total",
  "equity_total", "cet1", "tier1", "total_capital", "rwa",
  "total_exposure", "hqla", "net_cash_outflows_30d",
  "available_stable_funding", "required_stable_funding",
  "liabilities_merkle_root", "liabilities_total_committed",
  "liabilities_leaf_count", "previous_snapshot_hash", "snapshot_id",
  "encoding_version", "hash_function", "tree_depth", "key_id",
  "snapshot_salt", "k_anonymity", "privacy_floor_met",
  // Round 275: pilot reconciliation block is committed (optional;
  // objects without it hash exactly as before).
  "reconciliation",
];

/**
 * SHA-256 over the canonical JSON of the committed snapshot fields:
 * fixed field set, sorted keys, no whitespace — mirror of verify.py.
 * Python json.dumps(ensure_ascii=False) and JSON.stringify agree on
 * strings, booleans, null and integers within the safe range. They
 * disagree on float formatting (Python 1.0 -> "1.0", JS -> "1"), so a
 * non-integer or unsafe number throws instead of silently producing
 * a different hash than the Python implementation.
 */
// Canonical JSON for a committed value: object keys sorted
// recursively (Python json.dumps(sort_keys=True)), arrays in order,
// strings/booleans/null as JSON, numbers only as safe integers —
// anything else throws rather than hashing differently than Python.
function canonicalJson(v, path) {
  if (typeof v === "number") {
    if (!Number.isSafeInteger(v))
      throw new TypeError(
        `canonical hash field ${path}: non-integer/unsafe number ${v} ` +
        "has no agreed cross-implementation encoding");
    return JSON.stringify(v);
  }
  if (v === null || typeof v === "string" || typeof v === "boolean")
    return JSON.stringify(v);
  if (Array.isArray(v))
    return `[${v.map((x, i) => canonicalJson(x, `${path}[${i}]`)).join(",")}]`;
  if (v !== null && typeof v === "object")
    return `{${Object.keys(v).sort().map((k) =>
      `${JSON.stringify(k)}:${canonicalJson(v[k], `${path}.${k}`)}`).join(",")}}`;
  throw new TypeError(`canonical hash field ${path}: unsupported type`);
}

export function canonicalSnapshotHash(proofObject) {
  const parts = [];
  for (const key of [...CANONICAL_HASH_FIELDS].sort()) {
    if (!(key in proofObject)) continue;
    parts.push(`${JSON.stringify(key)}:${canonicalJson(proofObject[key], key)}`);
  }
  return sha256(Buffer.from(`{${parts.join(",")}}`, "utf8")).toString("hex");
}

// Domain separator for the bank signature over a snapshot. The
// signed payload is this prefix + the 32 raw bytes of
// canonicalSnapshotHash(obj); Python and JS must agree byte-for-byte
// (defined round 268; earlier fixtures carried a placeholder).
export const SNAPSHOT_SIGNING_DOMAIN =
  Buffer.from("bankproof-snapshot-v1:", "utf8");

export function snapshotSigningPayload(proofObject) {
  return Buffer.concat([SNAPSHOT_SIGNING_DOMAIN,
    Buffer.from(canonicalSnapshotHash(proofObject), "hex")]);
}

/** Hex Ed25519 bank signature over snapshotSigningPayload.
 * Signing helper for tests/demo with synthetic keys. */
export function signSnapshot(proofObject, secretKey) {
  return ed25519Sign(snapshotSigningPayload(proofObject),
                     secretKey).toString("hex");
}

// ---------------------------------------------------------------------
// Whole proof-object verifier — mirror of verify.py verify_snapshot.
// Same checks, same statuses, same verdict rules: any "fail" ->
// FAILED; any "incomplete"/"skipped" required check -> INCOMPLETE;
// otherwise PASS, with the prototype's limitations listed, never
// hidden. Deliberate JS strictness where JSON/Python typing differs:
// integer fields must be safe integers (a boolean or an unsafe
// number is malformed here, where Python's isinstance(True, int)
// would pass); group-root sums accept number | decimal string |
// bigint via toU64. If the canonical hash cannot be computed in JS
// (float field, see canonicalSnapshotHash), the receipt check is
// "incomplete" with that reason instead of a guessed comparison.
// ---------------------------------------------------------------------
export const HASH_FUNCTION = "SHA-256";
export const REQUIRED_FIELDS = [
  "snapshot_id", "encoding_version", "hash_function", "tree_depth",
  "liabilities_merkle_root", "liabilities_total_committed",
  "liabilities_total", "liabilities_leaf_count",
  "previous_snapshot_hash", "timestamp", "key_id", "snapshot_salt",
  "k_anonymity", "privacy_floor_met", "coverage",
];

const isInt = (v) => Number.isSafeInteger(v);
const isPlainObject = (v) =>
  v !== null && typeof v === "object" && !Array.isArray(v);

/**
 * Verify a proof object without needing the tree object.
 * opts.leaves: published leaf list (object/Map, ref -> balance);
 * opts.groupRoots: published group commitments ([hash, sum] pairs
 * or {hash, sum} dicts). With neither, the root is NOT
 * independently recomputed and the verdict is capped at INCOMPLETE.
 * opts.keyLog: KeyTransparencyLog (transparency.mjs). When supplied,
 * the bank signature is Ed25519-verified under the published public
 * key for key_id and key status is judged by snapshotKeyStatus at
 * opts.at (epoch seconds; default derived from the snapshot
 * timestamp); unknown/revoked/not-yet-published/stale keys and
 * forged signatures FAIL, fail-closed. Without it, signature and
 * revocation are not checked and the result says so.
 * Returns {verdict, snapshot_id, checks, failures, limitations}
 * with the same shape as the Python verifier.
 */
export function verifySnapshot(proofObject,
    { leaves = null, groupRoots = null, keyLog = null, at = null } = {}) {
  const checks = {};
  const failures = [];
  const record = (name, status, detail) => {
    checks[name] = { status, detail };
    if (status === "fail") failures.push(`${name}: ${detail}`);
  };
  const obj = isPlainObject(proofObject) ? proofObject : {};
  const snapshotId = typeof obj.snapshot_id === "string" ? obj.snapshot_id : null;

  // (i) Schema: all required fields present and well-typed.
  const missing = REQUIRED_FIELDS.filter((f) => !(f in obj));
  const mistyped = [];
  if (missing.length === 0) {
    if (typeof obj.snapshot_id !== "string" || !obj.snapshot_id) mistyped.push("snapshot_id");
    if (!isInt(obj.encoding_version)) mistyped.push("encoding_version");
    if (typeof obj.hash_function !== "string") mistyped.push("hash_function");
    if (!isInt(obj.tree_depth) || obj.tree_depth < 0) mistyped.push("tree_depth");
    if (!isHex(obj.liabilities_merkle_root, 64)) mistyped.push("liabilities_merkle_root");
    for (const f of ["liabilities_total_committed", "liabilities_total",
                     "liabilities_leaf_count"])
      if (!isInt(obj[f]) || obj[f] < 0) mistyped.push(f);
    if (!isHex(obj.previous_snapshot_hash, 64)) mistyped.push("previous_snapshot_hash");
    if (typeof obj.timestamp !== "string"
        || !/(Z|[+-]\d{2}:?\d{2})$/.test(obj.timestamp)
        || !Number.isFinite(Date.parse(obj.timestamp)))
      mistyped.push("timestamp");
    if (typeof obj.key_id !== "string" || !obj.key_id) mistyped.push("key_id");
    if (!isHex(obj.snapshot_salt, 64)) mistyped.push("snapshot_salt");
    if (!isInt(obj.k_anonymity) || obj.k_anonymity < 0) mistyped.push("k_anonymity");
    if (typeof obj.privacy_floor_met !== "boolean") mistyped.push("privacy_floor_met");
    const cov = obj.coverage;
    if (!isPlainObject(cov) || !isInt(cov.coverage_count)
        || cov.coverage_count < 0 || !isInt(cov.coverage_value)
        || cov.coverage_value < 0) mistyped.push("coverage");
  }
  if (missing.length)
    record("schema", "incomplete", `missing required fields: ${missing.join(", ")}`);
  else if (mistyped.length)
    record("schema", "incomplete", `malformed fields: ${mistyped.join(", ")}`);
  else
    record("schema", "pass", "all required fields present and well-typed");
  const schemaOk = checks.schema.status === "pass";

  // (ii) Committed total equals published total.
  if (schemaOk) {
    if (obj.liabilities_total_committed === obj.liabilities_total)
      record("totals", "pass", "liabilities_total_committed == liabilities_total");
    else
      record("totals", "fail", "liabilities_total_committed != liabilities_total");
  }

  // (ii-bis) Balance-sheet identity (Invariant 1): A = L + E,
  // mirrored from verify.py.
  if (schemaOk) {
    const assets = obj.assets_total, equity = obj.equity_total;
    if (!isInt(assets) || assets < 0 || !isInt(equity))
      record("balance_sheet_identity", "incomplete",
             "assets_total/equity_total missing or malformed: " +
             "the A = L + E identity cannot be checked");
    else if (assets !== obj.liabilities_total + equity)
      record("balance_sheet_identity", "fail",
             "assets_total != liabilities_total + equity_total " +
             `(${assets} != ${obj.liabilities_total} + ${equity})`);
    else
      record("balance_sheet_identity", "pass",
             "assets_total == liabilities_total + equity_total");
  }

  if (schemaOk) {
    if (obj.hash_function === HASH_FUNCTION)
      record("hash_function", "pass", "SHA-256");
    else
      record("hash_function", "incomplete",
             `unsupported hash function: ${JSON.stringify(obj.hash_function)}`);
    if (obj.encoding_version === ENCODING_VERSION)
      record("encoding_version", "pass", `canonical encoding v${ENCODING_VERSION}`);
    else
      record("encoding_version", "incomplete",
             `unsupported encoding_version: ${obj.encoding_version}`);
  }

  // Privacy floor: k_anonymity must be min(leaf_count, 16), flag agrees.
  if (schemaOk) {
    const n = obj.liabilities_leaf_count;
    const expectedK = Math.min(n, K_ANONYMITY);
    const expectedFloor = n >= K_ANONYMITY;
    if (obj.k_anonymity !== expectedK)
      record("privacy_floor", "fail",
             `k_anonymity ${obj.k_anonymity} != min(leaf_count, 16) = ${expectedK}`);
    else if (obj.privacy_floor_met !== expectedFloor)
      record("privacy_floor", "fail",
             `privacy_floor_met contradicts leaf count (n=${n}, k_anonymity=${expectedK})`);
    else if (expectedFloor)
      record("privacy_floor", "pass", `k-anonymity floor met (K=${expectedK})`);
    else
      record("privacy_floor", "pass",
             `floor not reached (n=${n} < 16); K_FLOOR_NOT_REACHED is published honestly`);
  }

  if (schemaOk) {
    const cov = obj.coverage;
    if (cov.coverage_count > obj.liabilities_leaf_count
        || cov.coverage_value > obj.liabilities_total_committed)
      record("coverage", "fail",
             "coverage_count/coverage_value exceed the committed " +
             "leaf count / liabilities total");
    else
      record("coverage", "pass",
             "coverage within committed leaf count and total " +
             "(unsigned metadata; not proof anyone checked)");
  }

  // (iii) Root and total by recomputation from the published data.
  if (schemaOk && obj.hash_function === HASH_FUNCTION
      && obj.encoding_version === ENCODING_VERSION) {
    let recomputed = null;
    if (leaves !== null) {
      try {
        const tree = new MerkleSumTree(leaves,
          { snapshotSalt: Buffer.from(obj.snapshot_salt, "hex") });
        recomputed = { rootHex: tree.rootHex, total: tree.total,
                       depth: tree.treeDepth, kAn: tree.kAnonymity,
                       floor: tree.privacyFloorMet,
                       leafN: Object.keys(leaves).length };
      } catch (exc) {
        record("root_recomputation", "fail",
               `leaf list does not build a valid tree: ${exc.message}`);
      }
    } else if (groupRoots !== null) {
      try {
        if (!Array.isArray(groupRoots)) throw new TypeError("group_roots must be a list");
        const expectedGroups = groupCount(obj.liabilities_leaf_count);
        if (expectedGroups === 0)
          throw new TypeError("group_roots supplied for a sub-floor leaf count");
        if (groupRoots.length !== expectedGroups)
          throw new TypeError(`group_roots count != ${expectedGroups} groups required by liabilities_leaf_count`);
        const nodes = groupRoots.map((entry) => {
          const hash = isPlainObject(entry) ? entry.hash : entry?.[0];
          const sum = isPlainObject(entry) ? entry.sum : entry?.[1];
          if (!isHex(hash, 64)) throw new TypeError("group root hash must be 64 hex");
          return [Buffer.from(hash, "hex"), toU64(sum, "group root sum")];
        });
        if (new Set(nodes.map(([h]) => h.toString("hex"))).size !== nodes.length)
          throw new TypeError("duplicate group roots");
        const levels = buildLevels(nodes);
        if (levels.length === 0)
          record("root_recomputation", "fail",
                 "empty group_roots cannot recompute a root");
        else {
          const [root, total] = levels[levels.length - 1][0];
          recomputed = { rootHex: root.toString("hex"), total,
                         depth: levels.length - 1, kAn: null, floor: null, leafN: null };
        }
      } catch (exc) {
        if (!checks.root_recomputation)
          record("root_recomputation", "fail", `group_roots malformed: ${exc.message}`);
      }
    }
    if (recomputed !== null && !checks.root_recomputation) {
      const problems = [];
      if (recomputed.rootHex !== obj.liabilities_merkle_root.toLowerCase())
        problems.push("root mismatch");
      if (recomputed.total !== BigInt(obj.liabilities_total_committed))
        problems.push("total mismatch");
      if (recomputed.depth !== obj.tree_depth)
        problems.push(`tree_depth mismatch (recomputed ${recomputed.depth})`);
      if (recomputed.kAn !== null && recomputed.kAn !== obj.k_anonymity)
        problems.push(`k_anonymity mismatch (recomputed ${recomputed.kAn})`);
      if (recomputed.floor !== null && recomputed.floor !== obj.privacy_floor_met)
        problems.push("privacy_floor_met mismatch");
      if (recomputed.leafN !== null && recomputed.leafN !== obj.liabilities_leaf_count)
        problems.push(`liabilities_leaf_count mismatch (list has ${recomputed.leafN})`);
      if (problems.length)
        record("root_recomputation", "fail", problems.join("; "));
      else
        record("root_recomputation", "pass",
               "root, total, tree_depth and floor recomputed from the published data and match");
    } else if (!checks.root_recomputation) {
      record("root_recomputation", "skipped",
             "no leaf list or group roots supplied: the root was NOT independently recomputed");
    }
  } else {
    record("root_recomputation", "skipped",
           "schema/hash/encoding check did not pass; root not recomputed");
  }

  // Key status, when a key log is supplied: judged by
  // snapshotKeyStatus (reuse, no forked logic). Any non-OK status
  // FAILS (unknown key included), fail-closed, never throws.
  let keyEntry = null, keyStatus = null, evalAt = null;
  if (keyLog !== null && keyLog !== undefined) {
    if (at !== null && at !== undefined) {
      if (isInt(at) && at >= 0) evalAt = at;
      else keyStatus = ["FAIL",
        "evaluation time at must be an integer epoch timestamp " +
        "in [0, 2^64)"];
    } else if (typeof obj.timestamp === "string" &&
               /(Z|[+-]\d{2}:?\d{2})$/.test(obj.timestamp) &&
               Number.isFinite(Date.parse(obj.timestamp))) {
      evalAt = Math.floor(Date.parse(obj.timestamp) / 1000);
      if (evalAt < 0) evalAt = null;
    }
    if (keyStatus === null && evalAt === null)
      keyStatus = ["FAIL",
        "cannot derive evaluation time from snapshot timestamp " +
        "(ISO with UTC offset required); pass at explicitly"];
    if (keyStatus === null) {
      try {
        keyStatus = snapshotKeyStatus(obj, keyLog, evalAt);
        const entry = (keyLog.keys && typeof obj.key_id === "string")
          ? keyLog.keys[obj.key_id] : null;
        if (isPlainObject(entry)) keyEntry = entry;
      } catch (exc) {
        keyStatus = ["FAIL", `key log could not be consulted: ${exc.message}`];
      }
    }
  }
  const hasKeyLog = keyLog !== null && keyLog !== undefined;

  // (iv) Bank signature. Without a key log: presence and structure
  // only, stated honestly. With one: Ed25519 verification under the
  // published public key over snapshotSigningPayload(obj).
  const sig = obj.bank_signature ?? null;
  if (sig === null)
    record("bank_signature", "incomplete", "no bank signature present");
  else if (!isHex(sig, 128))
    record("bank_signature", "fail",
           "bank_signature malformed (expected 64 bytes, hex)");
  else if (!hasKeyLog)
    record("bank_signature", "incomplete",
           "signature present and well-formed (64 bytes, hex) but " +
           "NOT cryptographically verified because no key log was " +
           "supplied; supply a key log to verify it under the " +
           "key for key_id");
  else if (keyEntry === null || !isHex(keyEntry.public_key, 64))
    record("bank_signature", "fail",
           `cannot verify signature: key_id ${obj.key_id} is not in ` +
           "the supplied key log with a well-formed public key");
  else {
    let verified = false;
    try {
      verified = ed25519Verify(Buffer.from(sig, "hex"),
        snapshotSigningPayload(obj),
        Buffer.from(keyEntry.public_key, "hex"));
    } catch { verified = false; }
    if (verified)
      record("bank_signature", "pass",
             "Ed25519 signature cryptographically verified under " +
             `key_id ${obj.key_id} over the bankproof-snapshot-v1 ` +
             "payload (canonical snapshot hash)");
    else
      record("bank_signature", "fail",
             "Ed25519 signature does not verify under the published " +
             `public key for key_id ${obj.key_id} over the ` +
             "bankproof-snapshot-v1 payload (canonical snapshot hash)");
  }

  // (v) Chaining format (continuity is across snapshots).
  if (schemaOk)
    record("previous_snapshot_hash", "pass",
           "well-formed 64-hex hash (genesis is all zeros); chain " +
           "continuity is checked across snapshots, not from one object");

  // (vi) Archivist receipt and anchor: presence and minimal structure.
  const receipt = obj.archivist_receipt ?? null;
  if (receipt === null)
    record("archivist_receipt", "incomplete", "no archivist receipt present");
  else if (!isPlainObject(receipt) || !("snapshot_hash" in receipt)
           || !("observed_at" in receipt))
    record("archivist_receipt", "fail",
           "archivist receipt malformed (needs snapshot_hash, observed_at)");
  else {
    let canonical = null, canonicalError = null;
    try { canonical = canonicalSnapshotHash(obj); }
    catch (exc) { canonicalError = exc; }
    if (canonicalError)
      record("archivist_receipt", "incomplete",
             `canonical snapshot hash cannot be computed in this ` +
             `implementation: ${canonicalError.message}`);
    else if (receipt.snapshot_hash !== canonical)
      record("archivist_receipt", "fail",
             "receipt snapshot_hash does not match the canonical snapshot hash");
    else
      record("archivist_receipt", "pass",
             "receipt present and bound to the canonical snapshot hash");
  }

  const anchor = obj.anchor ?? null;
  if (anchor === null)
    record("anchor", "incomplete", "no anchor present");
  else if (!isPlainObject(anchor) || !("method" in anchor)
           || !("anchored_at" in anchor))
    record("anchor", "fail", "anchor malformed (needs method, anchored_at)");
  else if (!("snapshot_hash" in anchor))
    record("anchor", "incomplete",
           "anchor is not bound to this snapshot (no snapshot_hash); " +
           "an unbound anchor cannot be checked");
  else {
    let canonical = null;
    try { canonical = canonicalSnapshotHash(obj); } catch { canonical = null; }
    if (canonical === null || anchor.snapshot_hash !== canonical)
      record("anchor", "fail",
             "anchor snapshot_hash does not match the canonical snapshot hash");
    else
      record("anchor", "pass",
             `anchor bound to the canonical snapshot hash (method ${JSON.stringify(anchor.method)}; the external ledger entry itself is checked deployment-side)`);
  }

  // (vii) key_id present; revocation judged against the supplied
  // key log, or honestly not_checked when none was supplied.
  if (schemaOk) {
    record("key_id", "pass", `key_id ${JSON.stringify(obj.key_id)} present`);
    if (!hasKeyLog)
      record("key_revocation", "not_checked",
             "no key log supplied, so key revocation was not " +
             "checked; this check does not affect the verdict");
    else if (keyStatus !== null && keyStatus[0] === "OK")
      record("key_revocation", "pass",
             `key status OK at evaluation time ${evalAt}: ${keyStatus[1]}`);
    else {
      const detail = keyStatus ? keyStatus[1] : "key status unknown";
      const when = evalAt !== null ? ` at evaluation time ${evalAt}` : "";
      record("key_revocation", "fail",
             `key status check failed${when}: ${detail}`);
    }
  } else if (hasKeyLog) {
    record("key_revocation", "fail",
           "key status cannot be judged: snapshot schema did not pass");
  }

  const statuses = new Set(Object.values(checks).map((c) => c.status));
  const verdict = statuses.has("fail") ? "FAILED"
    : (statuses.has("incomplete") || statuses.has("skipped")) ? "INCOMPLETE"
    : "PASS";
  const limitations = !hasKeyLog ? [
    "bank signature is checked for presence and structure only, " +
    "not cryptographically verified, because no key log was supplied",
    "key revocation is not checked, because no key log was supplied",
    "chain continuity is checked across snapshots, not from a " +
    "single proof object",
  ] : [
    "the supplied key log is trusted as presented; its own " +
    "distribution/anchoring (that it is the real, current, " +
    "unforked log) is not verified here",
    "mirror receipt signatures are verified separately by " +
    "check_history_status with a mirror key registry, " +
    "not by this verifier",
    "chain continuity is checked across snapshots, not from a " +
    "single proof object",
  ];
  return { verdict, snapshot_id: snapshotId, checks, failures, limitations };
}
