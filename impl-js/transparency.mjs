// Transparency log + archivist (R5, v0.2) — JavaScript mirror of
// src/bankproof/transparency.py. Append-only RFC 6962-style log:
// hash-chained entries, signed tree heads (Ed25519), inclusion and
// consistency proofs, role declarations, key transparency
// (2-of-2 publication, 1-of-2 revocation, 90-day rotation),
// mirror-observation history status, pre-publication lint, and the
// archivist (accept / inclusion endpoint / disputes / access
// register). Synthetic data and test keys only; no network.
//
// Ed25519 uses Node's built-in crypto (OpenSSL): a raw 32-byte seed
// is wrapped in the fixed PKCS8 DER prefix, a raw public key in the
// fixed SPKI prefix. Ed25519 is deterministic, so signatures match
// the Python pure-Python RFC 8032 implementation byte-for-byte
// (verified against RFC 8032 section 7.1 TEST 1 in the cross-check
// vectors). Requires Node >= 18 (node:crypto Ed25519).
//
// Published dict-shaped outputs keep the Python snake_case field
// names, and errors carry the Python exception names (ValueError,
// KeyError, IndexError) so the two implementations agree on
// refusals as well as successes.
//
// Mirror receipts (round 269, same as Python): with a
// MirrorKeyRegistry supplied, checkHistoryStatus counts only
// receipts whose Ed25519 signature verifies under the registered
// key, with kind/independence read from the registry. Without a
// registry the receipt fields are trusted as presented and the
// verdict detail says the signature was not checked.
import { createHash, createPrivateKey, createPublicKey, sign, verify }
  from "node:crypto";

// ---------------------------------------------------------------------
// Errors and validation helpers (mirror the Python helpers)
// ---------------------------------------------------------------------

function namedError(name, message) {
  const e = new Error(message);
  e.name = name;
  return e;
}
const valueError = (m) => namedError("ValueError", m);

function isInt(v) {
  return typeof v === "number" && Number.isSafeInteger(v);
}

function checkTimestamp(value, name = "timestamp") {
  if (!isInt(value) || value < 0) {
    throw valueError(`${name} must be an integer in [0, 2^64)`);
  }
  return value;
}

function isHex64(value) {
  return typeof value === "string" && /^[0-9a-fA-F]{64}$/.test(value);
}

function toBuffer(value, name) {
  if (Buffer.isBuffer(value)) return value;
  if (value instanceof Uint8Array) return Buffer.from(value);
  throw valueError(`${name} must be bytes`);
}

// ---------------------------------------------------------------------
// Ed25519 (RFC 8032) via node:crypto, raw seed / raw public key
// ---------------------------------------------------------------------

const PKCS8_PREFIX = Buffer.from("302e020100300506032b657004220420", "hex");
const SPKI_PREFIX = Buffer.from("302a300506032b6570032100", "hex");

function privateKeyFromSeed(seed) {
  const s = toBuffer(seed, "secret_key");
  if (s.length !== 32) {
    throw valueError("secret_key must be 32 bytes (test key)");
  }
  return createPrivateKey({
    key: Buffer.concat([PKCS8_PREFIX, s]), format: "der", type: "pkcs8",
  });
}

export function ed25519PublicKey(secretKey) {
  const spki = createPublicKey(privateKeyFromSeed(secretKey))
    .export({ format: "der", type: "spki" });
  return Buffer.from(spki.subarray(spki.length - 32));
}

// Python's ed25519_sign takes the public key explicitly and hashes
// it into the signature; a wrong public key there yields a
// signature that verifies under neither key. Here a supplied
// public key must match the seed's, or this throws — a deliberate,
// safer divergence (documented in impl-js/README.md).
export function ed25519Sign(message, secretKey, publicKey = null) {
  const derived = ed25519PublicKey(secretKey);
  if (publicKey !== null && publicKey !== undefined &&
      !toBuffer(publicKey, "public_key").equals(derived)) {
    throw valueError("public_key does not match secret_key");
  }
  return sign(null, toBuffer(message, "message"),
              privateKeyFromSeed(secretKey));
}

export function ed25519Verify(signature, message, publicKey) {
  const sig = signature instanceof Uint8Array ? Buffer.from(signature)
                                              : null;
  const pub = publicKey instanceof Uint8Array ? Buffer.from(publicKey)
                                              : null;
  if (!sig || sig.length !== 64 || !pub || pub.length !== 32) return false;
  try {
    const key = createPublicKey({
      key: Buffer.concat([SPKI_PREFIX, pub]), format: "der", type: "spki",
    });
    return verify(null, toBuffer(message, "message"), key, sig);
  } catch {
    return false;
  }
}

// ---------------------------------------------------------------------
// Hash helpers (RFC 6962 Merkle tree hash: 0x00 leaf, 0x01 node)
// ---------------------------------------------------------------------

function hash(data) {
  return createHash("sha256").update(data).digest();
}

function be64(n) {
  const b = Buffer.alloc(8);
  b.writeBigUInt64BE(BigInt(n));
  return b;
}

function mth(hashes) {
  const n = hashes.length;
  if (n === 0) return hash(Buffer.alloc(0));
  if (n === 1) return hashes[0];
  const k = 1 << (31 - Math.clz32(n - 1)); // largest power of 2 < n
  return hash(Buffer.concat([Buffer.from([0x01]),
                             mth(hashes.slice(0, k)),
                             mth(hashes.slice(k))]));
}

function leafHash(entryBytes) {
  return hash(Buffer.concat([Buffer.from([0x00]), entryBytes]));
}

// ---------------------------------------------------------------------
// Transparency log
// ---------------------------------------------------------------------

export class LogEntry {
  constructor(index, snapshotHash, timestamp, prevHash, verdict) {
    if (!isInt(index) || index < 0) {
      throw valueError("index must be an integer in [0, 2^64)");
    }
    if (!isHex64(snapshotHash)) {
      throw valueError("snapshot_hash must be 64 hex characters");
    }
    const prev = toBuffer(prevHash, "prev_hash");
    if (prev.length !== 32) throw valueError("prev_hash must be 32 bytes");
    if (typeof verdict !== "string" || !verdict) {
      throw valueError("verdict must be a non-empty string");
    }
    this.index = index;
    // Canonical form is lowercase: the same hash in another case
    // is the same snapshot, never a second entry.
    this.snapshot_hash = snapshotHash.toLowerCase();
    this.timestamp = checkTimestamp(timestamp);
    this.prev_hash = Buffer.from(prev);
    this.verdict = verdict; // verdict recorded at publication time
    this.entry_hash = leafHash(this.canonicalBytes());
  }

  canonicalBytes() {
    return Buffer.concat([
      Buffer.from("bankproof-log-entry-v1", "utf8"), be64(this.index),
      Buffer.from(this.snapshot_hash, "hex"), be64(this.timestamp),
      this.prev_hash, Buffer.from(this.verdict, "utf8"),
    ]);
  }

  toDict() {
    return {
      index: this.index, snapshot_hash: this.snapshot_hash,
      timestamp: this.timestamp, prev_hash: this.prev_hash.toString("hex"),
      verdict: this.verdict, entry_hash: this.entry_hash.toString("hex"),
    };
  }
}

export class SignedTreeHead {
  constructor(treeSize, timestamp, rootHash, signature) {
    if (!isInt(treeSize) || treeSize < 0) {
      throw valueError("tree_size must be an integer in [0, 2^64)");
    }
    const root = toBuffer(rootHash, "root_hash");
    if (root.length !== 32) throw valueError("root_hash must be 32 bytes");
    this.tree_size = treeSize;
    this.timestamp = checkTimestamp(timestamp);
    this.root_hash = Buffer.from(root);
    this.signature = Buffer.from(toBuffer(signature, "signature"));
  }

  canonicalBytes() {
    return Buffer.concat([
      Buffer.from("bankproof-sth-v1", "utf8"), be64(this.tree_size),
      be64(this.timestamp), this.root_hash,
    ]);
  }

  verify(publicKey) {
    return ed25519Verify(this.signature, this.canonicalBytes(), publicKey);
  }

  toDict() {
    return {
      tree_size: this.tree_size, timestamp: this.timestamp,
      root_hash: this.root_hash.toString("hex"),
      signature: this.signature.toString("hex"),
    };
  }
}

function expectedSides(index, treeSize) {
  // Sibling-is-left flags for (index, treeSize), leaf to root,
  // derived from the RFC 6962 tree shape alone.
  if (treeSize === 1) return [];
  const k = 1 << (31 - Math.clz32(treeSize - 1));
  if (index < k) return [...expectedSides(index, k), false];
  return [...expectedSides(index - k, treeSize - k), true];
}

function inclusionPath(hashes, index) {
  const n = hashes.length;
  if (n === 1) return [];
  const k = 1 << (31 - Math.clz32(n - 1));
  if (index < k) {
    return [...inclusionPath(hashes.slice(0, k), index),
            [mth(hashes.slice(k)), false]];
  }
  return [...inclusionPath(hashes.slice(k), index - k),
          [mth(hashes.slice(0, k)), true]];
}

function subproof(m, hashes, b) {
  // RFC 6962 SUBPROOF(m, D_n, b).
  const n = hashes.length;
  if (m === n) return b ? [] : [mth(hashes)];
  const k = 1 << (31 - Math.clz32(n - 1));
  if (m <= k) return [...subproof(m, hashes.slice(0, k), b),
                      mth(hashes.slice(k))];
  return [...subproof(m - k, hashes.slice(k), false),
          mth(hashes.slice(0, k))];
}

export class TransparencyLog {
  // Append-only, hash-chained log. Entries are never edited or
  // deleted; correction happens by supersession (see Archivist).
  constructor(secretKey) {
    const seed = toBuffer(secretKey, "secret_key");
    if (seed.length !== 32) {
      throw valueError("log signing key must be 32 bytes (test key)");
    }
    this._secret_key = Buffer.from(seed);
    this.public_key = ed25519PublicKey(seed);
    this.entries = [];
    this.refusals = []; // public lint-refusal events
    this.superseded = {}; // old hash -> supersession
  }

  _root() {
    return mth(this.entries.map((e) => e.entry_hash));
  }

  append(snapshotHash, timestamp, verdict) {
    const prev = this.entries.length
      ? this.entries[this.entries.length - 1].entry_hash
      : Buffer.alloc(32);
    const entry = new LogEntry(this.entries.length, snapshotHash,
                               timestamp, prev, verdict);
    this.entries.push(entry);
    return entry;
  }

  signedTreeHead(timestamp) {
    const sth = new SignedTreeHead(this.entries.length, timestamp,
                                   this._root(), Buffer.alloc(0));
    sth.signature = ed25519Sign(sth.canonicalBytes(), this._secret_key,
                                this.public_key);
    return sth;
  }

  // Audit path for entry `index`: [[sibling_hash_hex,
  // sibling_is_left], ...] from leaf to root. Empty for a
  // single-entry log.
  inclusionProof(index) {
    const hashes = this.entries.map((e) => e.entry_hash);
    if (!isInt(index) || index < 0 || index >= hashes.length) {
      throw namedError("IndexError", "log index out of range");
    }
    return inclusionPath(hashes, index)
      .map(([h, left]) => [h.toString("hex"), left]);
  }

  // Recompute the root from one leaf + its audit path. The sibling
  // sides and proof length are derived from (index, treeSize),
  // never trusted from the proof: a proof for one position must
  // not verify at another.
  static verifyInclusion(leafHashBytes, index, treeSize, proof, rootHash) {
    if (!isInt(index) || !isInt(treeSize)) return false;
    if (index < 0 || index >= treeSize) return false;
    const leaf = leafHashBytes instanceof Uint8Array
      ? Buffer.from(leafHashBytes) : null;
    const root = rootHash instanceof Uint8Array ? Buffer.from(rootHash)
                                                : null;
    if (!leaf || leaf.length !== 32 || !root || root.length !== 32) {
      return false;
    }
    const sides = expectedSides(index, treeSize);
    if (!Array.isArray(proof) || proof.length !== sides.length) return false;
    let h = leaf;
    for (let i = 0; i < proof.length; i++) {
      const [sibHex, siblingIsLeft] = proof[i];
      if (Boolean(siblingIsLeft) !== sides[i]) return false;
      if (!isHex64(sibHex)) return false;
      const sib = Buffer.from(sibHex, "hex");
      h = sides[i]
        ? hash(Buffer.concat([Buffer.from([0x01]), sib, h]))
        : hash(Buffer.concat([Buffer.from([0x01]), h, sib]));
    }
    return h.equals(root);
  }

  // Hashes proving the log of `firstSize` entries is a prefix of
  // the log of `secondSize` entries. firstSize >= 1, <= secondSize.
  consistencyProof(firstSize, secondSize) {
    if (!isInt(firstSize) || !isInt(secondSize) ||
        firstSize < 1 || firstSize > secondSize ||
        secondSize > this.entries.length) {
      throw valueError("invalid sizes for consistency proof");
    }
    const hashes = this.entries.slice(0, secondSize)
      .map((e) => e.entry_hash);
    return subproof(firstSize, hashes, true).map((h) => h.toString("hex"));
  }

  // Verify a consistency proof against two STH roots only — no log
  // access. False on any tampering, including a fork.
  static verifyConsistency(firstRoot, secondRoot, firstSize, secondSize,
                           proof) {
    if (!isInt(firstSize) || !isInt(secondSize)) return false;
    const fr0 = firstRoot instanceof Uint8Array ? Buffer.from(firstRoot)
                                                : null;
    const sr0 = secondRoot instanceof Uint8Array ? Buffer.from(secondRoot)
                                                 : null;
    if (!fr0 || fr0.length !== 32 || !sr0 || sr0.length !== 32) return false;
    if (firstSize === secondSize) {
      return Array.isArray(proof) && proof.length === 0 && fr0.equals(sr0);
    }
    if (firstSize < 1 || firstSize >= secondSize ||
        !Array.isArray(proof) || proof.length === 0) return false;
    if (!proof.every(isHex64)) return false;
    let path = proof.map((h) => Buffer.from(h, "hex"));
    if ((firstSize & (firstSize - 1)) === 0) path = [fr0, ...path];
    let fn = firstSize - 1;
    let sn = secondSize - 1;
    while (fn % 2 === 1) { fn >>= 1; sn >>= 1; }
    let fr = path[0];
    let sr = path[0];
    path = path.slice(1);
    for (const c of path) {
      if (sn === 0) return false;
      if (fn % 2 === 1 || fn === sn) {
        fr = hash(Buffer.concat([Buffer.from([0x01]), c, fr]));
        sr = hash(Buffer.concat([Buffer.from([0x01]), c, sr]));
        while (fn % 2 === 0 && fn !== 0) { fn >>= 1; sn >>= 1; }
      } else {
        sr = hash(Buffer.concat([Buffer.from([0x01]), sr, c]));
      }
      fn >>= 1;
      sn >>= 1;
    }
    return fr.equals(fr0) && sr.equals(sr0);
  }
}

// ---------------------------------------------------------------------
// Roles and conflicts
// ---------------------------------------------------------------------

export const ROLE_BANK = "bank";
export const ROLE_AUDITOR = "auditor";
export const ROLE_LOG_OPERATOR = "log_operator";
export const ROLE_ARCHIVIST = "archivist";
export const ROLE_SUPERVISOR = "supervisor";
export const ROLE_FUND = "guarantee_fund";

export const KNOWN_ROLES = Object.freeze(
  [ROLE_BANK, ROLE_AUDITOR, ROLE_LOG_OPERATOR, ROLE_ARCHIVIST,
   ROLE_SUPERVISOR, ROLE_FUND]);

// Public role declaration. One institution holds at most two roles;
// bank != archivist, always.
export function declareRoles(institution, roles) {
  if (typeof institution !== "string" || !institution) {
    throw valueError("institution must be a non-empty string");
  }
  const unknown = roles.filter((r) => !KNOWN_ROLES.includes(r));
  if (unknown.length) {
    // A misspelled role ("archvist") must not evade the
    // bank != archivist rule by being unrecognised.
    throw valueError(`unknown role: ${unknown[0]}`);
  }
  if (roles.length > 2) {
    throw valueError("one institution holds at most two roles");
  }
  if (roles.includes(ROLE_BANK) && roles.includes(ROLE_ARCHIVIST)) {
    throw valueError("bank != archivist, always");
  }
  if (new Set(roles).size !== roles.length) {
    throw valueError("duplicate role");
  }
  return {
    institution, roles: [...roles].sort(),
    conflict_declared: roles.length === 2,
  };
}

// ---------------------------------------------------------------------
// Key transparency (2-of-2 publication, 1-of-2 revocation, 90d rotation)
// ---------------------------------------------------------------------

export const ROTATION_DAYS = 90;
export const REVOCATION_MAX_HOURS = 4;

export class KeyTransparencyLog {
  constructor() {
    this.keys = {};
  }

  publishKey(keyId, publicKeyHex, publishedBy, publishedAt) {
    if (typeof keyId !== "string" || !keyId) {
      throw valueError("key_id must be a non-empty string");
    }
    if (Object.hasOwn(this.keys, keyId)) {
      // Re-publishing an existing key_id would silently resurrect
      // a REVOKED key (or swap the public key under a known id).
      // Rotation publishes a NEW key_id.
      throw valueError(`key_id already published: ${keyId}`);
    }
    if (!isHex64(publicKeyHex)) {
      throw valueError("public_key must be 64 hex characters");
    }
    checkTimestamp(publishedAt, "published_at");
    const by = new Set(publishedBy);
    if (by.size !== 2 || !by.has(ROLE_BANK) || !by.has(ROLE_AUDITOR)) {
      throw valueError("key publication is 2-of-2 (bank + auditor)");
    }
    const entry = {
      key_id: keyId, public_key: publicKeyHex.toLowerCase(),
      published_by: [...publishedBy].sort(),
      published_at: publishedAt,
      rotation_due_at: publishedAt + ROTATION_DAYS * 86400,
      status: "ACTIVE", revoked_by: null,
      revoked_at: null, revocation_reason: null,
    };
    this.keys[keyId] = entry;
    return entry;
  }

  revokeKey(keyId, revokedBy, reason, revokedAt) {
    if (!Object.hasOwn(this.keys, keyId)) {
      throw namedError("KeyError", `unknown key_id: ${keyId}`);
    }
    checkTimestamp(revokedAt, "revoked_at");
    if (revokedBy !== ROLE_BANK && revokedBy !== ROLE_AUDITOR) {
      throw valueError("revocation is 1-of-2 (bank or auditor)");
    }
    const entry = this.keys[keyId];
    if (entry.status === "REVOKED") return entry;
    Object.assign(entry, {
      status: "REVOKED", revoked_by: revokedBy,
      revoked_at: revokedAt, revocation_reason: reason,
    });
    return entry;
  }

  // [status, detail]. A snapshot must carry this check's timestamp
  // as key_revocation_checked_at.
  checkKey(keyId, at) {
    checkTimestamp(at, "at");
    const entry = this.keys[keyId];
    if (!entry) return ["UNKNOWN", `key_id ${keyId} never published`];
    if (at < entry.published_at) {
      return ["NOT_YET_PUBLISHED",
              `key_id ${keyId} not published until ${entry.published_at}`];
    }
    if (entry.status === "REVOKED") {
      return ["REVOKED",
              `key_id ${keyId} revoked at ${entry.revoked_at}: ` +
              `${entry.revocation_reason}`];
    }
    if (at > entry.rotation_due_at) {
      return ["ROTATION_OVERDUE",
              `key_id ${keyId} past 90-day rotation due date`];
    }
    return ["ACTIVE", `key_id ${keyId} active`];
  }
}

// Key axis of a snapshot verdict: ["OK", ...] or
// ["INCOMPLETE", reason].
export function snapshotKeyStatus(snapshot, keyLog, at) {
  checkTimestamp(at, "at");
  const keyId = snapshot.key_id;
  if (!keyId) return ["INCOMPLETE", "snapshot carries no key_id"];
  const checkedAt = snapshot.key_revocation_checked_at;
  if (checkedAt === null || checkedAt === undefined) {
    return ["INCOMPLETE", "key_revocation_checked_at missing"];
  }
  if (!isInt(checkedAt)) {
    return ["INCOMPLETE",
            "key_revocation_checked_at must be an integer timestamp"];
  }
  if (checkedAt > at) {
    return ["INCOMPLETE", "key_revocation_checked_at is in the future"];
  }
  if (at - checkedAt > REVOCATION_MAX_HOURS * 3600) {
    // A check older than the 4h revocation-propagation bound can
    // miss a revocation that should already be visible.
    return ["INCOMPLETE",
            `key_revocation_checked_at stale (> ${REVOCATION_MAX_HOURS}h ` +
            "before snapshot time)"];
  }
  const [status, detail] = keyLog.checkKey(keyId, at);
  if (status !== "ACTIVE") return ["INCOMPLETE", detail];
  return ["OK", detail];
}

// ---------------------------------------------------------------------
// Anchoring and mirror observation (fused formulation, C4 section 2.2)
// ---------------------------------------------------------------------

export const MIRROR_SUPERVISOR = "supervisor"; // observer, never independent
export const MIRROR_PUBLIC_LEDGER = "public_ledger";
export const MIRROR_INDEPENDENT_ARCHIVIST = "independent_archivist";

export const OBSERVATION_WINDOW_HOURS = 24;

export const MIRROR_KINDS = Object.freeze(
  [MIRROR_SUPERVISOR, MIRROR_PUBLIC_LEDGER, MIRROR_INDEPENDENT_ARCHIVIST]);

export class MirrorKeyRegistry {
  // Published mirror public keys; the registry — not the receipt —
  // is the authority on kind and independence. One-shot per
  // mirror_id (no resurrection / key swap); revocation fail-closed
  // (a revoked mirror verifies nothing, even older receipts).
  constructor() {
    this.mirrors = {};
  }

  registerMirror(mirrorId, mirrorKind, publicKeyHex,
                 independentOfSupervisor, independentOfFundGovernor,
                 registeredAt) {
    if (typeof mirrorId !== "string" || !mirrorId) {
      throw valueError("mirror_id must be a non-empty string");
    }
    if (mirrorId in this.mirrors) {
      throw valueError(`mirror_id already registered: ${mirrorId}`);
    }
    if (!MIRROR_KINDS.includes(mirrorKind)) {
      throw valueError(`unknown mirror_kind: ${mirrorKind}`);
    }
    if (!isHex64(publicKeyHex)) {
      throw valueError("public_key must be 64 hex characters");
    }
    if (typeof independentOfSupervisor !== "boolean" ||
        typeof independentOfFundGovernor !== "boolean") {
      throw valueError("independence declarations must be booleans");
    }
    checkTimestamp(registeredAt, "registered_at");
    const entry = {
      mirror_id: mirrorId, mirror_kind: mirrorKind,
      public_key: publicKeyHex.toLowerCase(),
      independent_of_supervisor: independentOfSupervisor,
      independent_of_fund_governor: independentOfFundGovernor,
      registered_at: registeredAt, status: "ACTIVE",
      revoked_at: null, revocation_reason: null,
    };
    this.mirrors[mirrorId] = entry;
    return entry;
  }

  revokeMirror(mirrorId, reason, revokedAt) {
    if (!(mirrorId in this.mirrors)) {
      throw namedError("KeyError", `unknown mirror_id: ${mirrorId}`);
    }
    checkTimestamp(revokedAt, "revoked_at");
    const entry = this.mirrors[mirrorId];
    if (entry.status === "REVOKED") return entry;
    entry.status = "REVOKED";
    entry.revoked_at = revokedAt;
    entry.revocation_reason = reason;
    return entry;
  }

  checkMirror(mirrorId, at) {
    checkTimestamp(at, "at");
    const entry = this.mirrors[mirrorId];
    if (!entry) {
      return ["UNKNOWN", `mirror_id ${mirrorId} never registered`];
    }
    if (at < entry.registered_at) {
      return ["NOT_YET_REGISTERED",
              `mirror_id ${mirrorId} not registered until ` +
              `${entry.registered_at}`];
    }
    if (entry.status === "REVOKED") {
      return ["REVOKED", `mirror_id ${mirrorId} revoked at ` +
              `${entry.revoked_at}: ${entry.revocation_reason}`];
    }
    return ["ACTIVE", `mirror_id ${mirrorId} active`];
  }

  isIndependent(mirrorId) {
    const entry = this.mirrors[mirrorId];
    if (!entry || entry.mirror_kind === MIRROR_SUPERVISOR) return false;
    return Boolean(entry.independent_of_supervisor &&
                   entry.independent_of_fund_governor);
  }
}

// Exact bytes a mirror signs: domain-separated, length-prefixed.
export function mirrorReceiptPayload(mirrorId, mirrorKind,
                                     snapshotHash, observedAt) {
  const mid = Buffer.from(mirrorId, "utf-8");
  const kind = Buffer.from(mirrorKind, "utf-8");
  return Buffer.concat([
    Buffer.from("bankproof-mirror-receipt-v1:", "utf-8"),
    be64(mid.length), mid, be64(kind.length), kind,
    Buffer.from(snapshotHash, "hex"), be64(observedAt),
  ]);
}

// Signature hex for a receipt. Test keys only.
export function signMirrorReceipt(mirrorId, mirrorKind, snapshotHash,
                                  observedAt, secretKey, publicKey) {
  return ed25519Sign(
    mirrorReceiptPayload(mirrorId, mirrorKind, snapshotHash, observedAt),
    secretKey, publicKey).toString("hex");
}

export class MirrorReceipt {
  // A mirror's signed statement: "I hold a copy of this snapshot
  // hash, observed at this time." Independence is declared by the
  // deployment, not assumed by this code. signature_hex is
  // verified by verifyMirrorReceipt against a MirrorKeyRegistry.
  constructor(mirrorId, mirrorKind, snapshotHash, observedAt,
              signatureHex, independentOfSupervisor,
              independentOfFundGovernor) {
    if (!MIRROR_KINDS.includes(mirrorKind)) {
      // "Supervisor" or "supervisor " must not count as independent
      // by failing to match the supervisor kind.
      throw valueError(`unknown mirror_kind: ${mirrorKind}`);
    }
    if (!isHex64(snapshotHash)) {
      throw valueError("snapshot_hash must be 64 hex characters");
    }
    checkTimestamp(observedAt, "observed_at");
    if (typeof signatureHex !== "string" || !signatureHex) {
      throw valueError("signature_hex must be a non-empty string");
    }
    this.mirror_id = mirrorId;
    this.mirror_kind = mirrorKind;
    this.snapshot_hash = snapshotHash.toLowerCase();
    this.observed_at = observedAt;
    this.signature_hex = signatureHex;
    this.independent_of_supervisor = independentOfSupervisor;
    this.independent_of_fund_governor = independentOfFundGovernor;
  }

  // Independent of the supervisor AND of the fund governor. A
  // supervisor mirror is an observer, never independent.
  get is_independent() {
    if (this.mirror_kind === MIRROR_SUPERVISOR) return false;
    return Boolean(this.independent_of_supervisor &&
                   this.independent_of_fund_governor);
  }
}

// Cryptographically verify one receipt against the registry.
// Fails closed; never throws. Registry is the authority on kind
// and independence.
export function verifyMirrorReceipt(receipt, registry) {
  try {
    const entry = registry.mirrors[receipt.mirror_id];
    if (!entry) {
      return [false, `mirror_id ${receipt.mirror_id} never registered`];
    }
    if (receipt.mirror_kind !== entry.mirror_kind) {
      return [false,
              `receipt kind ${receipt.mirror_kind} does not match ` +
              `registered kind ${entry.mirror_kind} for ` +
              `${receipt.mirror_id}`];
    }
    if (receipt.independent_of_supervisor !==
          entry.independent_of_supervisor ||
        receipt.independent_of_fund_governor !==
          entry.independent_of_fund_governor) {
      return [false,
              "receipt independence claims do not match the " +
              `registry declaration for ${receipt.mirror_id}`];
    }
    const [status, detail] = registry.checkMirror(
      receipt.mirror_id, receipt.observed_at);
    if (status !== "ACTIVE") return [false, detail];
    if (typeof receipt.signature_hex !== "string") {
      return [false, "signature_hex must be a hex string"];
    }
    if (!/^[0-9a-fA-F]*$/.test(receipt.signature_hex) ||
        receipt.signature_hex.length % 2 !== 0) {
      return [false, "signature_hex is not valid hex"];
    }
    const payload = mirrorReceiptPayload(
      receipt.mirror_id, receipt.mirror_kind,
      receipt.snapshot_hash, receipt.observed_at);
    if (!ed25519Verify(Buffer.from(receipt.signature_hex, "hex"),
                       payload,
                       Buffer.from(entry.public_key, "hex"))) {
      return [false,
              "Ed25519 signature does not verify for mirror " +
              `${receipt.mirror_id}`];
    }
    return [true,
            "receipt signature verified for mirror " +
            `${receipt.mirror_id} (${receipt.mirror_kind})`];
  } catch {
    return [false, "malformed receipt or registry"];
  }
}

// History axis: ["VERIFIED", ...] iff >= 1 independent mirror
// observed this exact snapshot hash within the window; otherwise
// ["UNVERIFIED", reason]. A supervisor mirror alone does not count.
// With a registry, only cryptographically verified receipts count
// and independence comes from the registry; without one, receipt
// fields are trusted and the detail says so.
export function checkHistoryStatus(snapshotHash, receipts, now,
                                   windowHours = OBSERVATION_WINDOW_HOURS,
                                   registry = null) {
  checkTimestamp(now, "now");
  const windowStart = now - windowHours * 3600;
  const wanted = typeof snapshotHash === "string"
    ? snapshotHash.toLowerCase() : snapshotHash;
  for (const r of receipts) {
    if (r.snapshot_hash !== wanted) continue;
    if (r.observed_at < windowStart || r.observed_at > now) continue;
    if (registry !== null && registry !== undefined) {
      const [ok] = verifyMirrorReceipt(r, registry);
      if (ok && registry.isIndependent(r.mirror_id)) {
        return ["VERIFIED",
                `observed by independent mirror ${r.mirror_id} ` +
                `(${r.mirror_kind}) at ${r.observed_at}; ` +
                "receipt signature verified against the " +
                "mirror key registry"];
      }
    } else if (r.is_independent) {
      return ["VERIFIED",
              `observed by independent mirror ${r.mirror_id} ` +
              `(${r.mirror_kind}) at ${r.observed_at} ` +
              "(signature not checked: no mirror key registry " +
              "supplied)"];
    }
  }
  return ["UNVERIFIED",
          "no independent mirror observed this snapshot hash within " +
          `${windowHours}h (a supervisor mirror alone does not count)`];
}

// "INCOMPLETE" when history is UNVERIFIED, else null (no objection
// from this axis). Without a verified secondary anchor the
// snapshot is INCOMPLETE, not PASS.
export function historyVerdict(snapshotHash, receipts, now,
                               windowHours = OBSERVATION_WINDOW_HOURS,
                               registry = null) {
  const [status] = checkHistoryStatus(snapshotHash, receipts, now,
                                      windowHours, registry);
  return status === "UNVERIFIED" ? "INCOMPLETE" : null;
}

// ---------------------------------------------------------------------
// Lint (ex ante) — structural checks before publication
// ---------------------------------------------------------------------

// Structural findings, each naming rule, field and value. Empty
// list = may enter the log. Content verdicts (ratios) are NOT
// lint: a snapshot that passes lint but fails on ratios is
// published with verdict FAIL.
export function lintSnapshot(snapshot, keyLog, at) {
  const findings = [];
  if (!isHex64(snapshot.snapshot_hash)) {
    // Without this, acceptSnapshot crashed instead of recording a
    // public refusal.
    findings.push({
      rule: "required-field", field: "snapshot_hash",
      value: snapshot.snapshot_hash ?? null,
      detail: "snapshot_hash must be 64 hex characters",
    });
  }
  if (snapshot.supersedes && !isHex64(snapshot.supersedes)) {
    findings.push({
      rule: "supersession", field: "supersedes",
      value: snapshot.supersedes,
      detail: "supersedes must be 64 hex characters",
    });
  }
  const [keyStatus, keyDetail] = snapshotKeyStatus(snapshot, keyLog, at);
  if (keyStatus !== "OK") {
    findings.push({
      rule: "key-transparency", field: "key_id",
      value: snapshot.key_id ?? null, detail: keyDetail,
    });
  }
  if ("supersedes" in snapshot && !snapshot.correction_reason) {
    findings.push({
      rule: "supersession", field: "correction_reason", value: null,
      detail: "a superseding snapshot must state correction_reason",
    });
  }
  if ("correction_reason" in snapshot && !snapshot.supersedes) {
    findings.push({
      rule: "supersession", field: "supersedes", value: null,
      detail: "correction_reason without supersedes",
    });
  }
  for (const field of ["liabilities_merkle_root",
                       "liabilities_total_committed",
                       "timestamp", "bank"]) {
    if (!(field in snapshot)) {
      findings.push({
        rule: "required-field", field, value: null,
        detail: `missing required field ${field}`,
      });
    }
  }
  return findings;
}

// ---------------------------------------------------------------------
// Archivist
// ---------------------------------------------------------------------

export const DISPUTE_JUDGE_BY_TYPE = Object.freeze({
  list_vs_public_root: "guarantee_fund",
  snapshot_vs_supervisor_report: "supervisor",
  inclusion: "archivist (named per deployment)",
  series_rewrite: "the log itself (consistency proofs, no human judge)",
});

export const DISPUTE_OPEN = "Open";
export const DISPUTE_ANSWERED = "Answered";
export const DISPUTE_UPHELD = "Upheld";
export const DISPUTE_DISMISSED = "Dismissed";

export class Archivist {
  // Accepts snapshots into the log, serves the inclusion endpoint
  // and records disputes. Holds no bank role; every reference is
  // the log, never the bank's server.
  constructor(name, log, keyLog) {
    this.name = name;
    this.log = log;
    this.key_log = keyLog;
    this.disputes = [];
    this.access_register = []; // append-only access record
  }

  // Lint, then append. `verifyFn` is the injected standalone
  // verifier, verifySnapshot-shaped: called as
  // verifyFn(snapshot, { keyLog: this.key_log, at: timestamp }) so
  // the bank signature is Ed25519-checked against this archivist's
  // key log at acceptance time. A wrapper may add leaves/groupRoots
  // for root recomputation; the archivist holds neither, so a bare
  // verifySnapshot caps the recorded verdict at INCOMPLETE. With no
  // verifier injected the recorded verdict is INCOMPLETE — an
  // unverified snapshot is never recorded as PASS. A lint failure
  // is refused and recorded as a public log event; a snapshot that
  // passes lint is appended with its verdict — including FAIL:
  // lint never suppresses a FAIL verdict.
  acceptSnapshot(snapshot, timestamp, verifyFn = null) {
    checkTimestamp(timestamp);
    const findings = lintSnapshot(snapshot, this.key_log, timestamp);
    if (findings.length === 0) {
      const snapHash = snapshot.snapshot_hash.toLowerCase();
      const logged = new Set(this.log.entries.map((e) => e.snapshot_hash));
      if (logged.has(snapHash)) {
        findings.push({
          rule: "duplicate-snapshot", field: "snapshot_hash",
          value: snapshot.snapshot_hash,
          detail: "snapshot_hash already in log; correction " +
                  "is by supersession with a new snapshot",
        });
      } else if (snapshot.supersedes) {
        const old = snapshot.supersedes.toLowerCase();
        if (!logged.has(old)) {
          findings.push({
            rule: "supersession", field: "supersedes",
            value: snapshot.supersedes,
            detail: "superseded snapshot is not in the log",
          });
        } else if (Object.hasOwn(this.log.superseded, old)) {
          findings.push({
            rule: "supersession", field: "supersedes",
            value: snapshot.supersedes,
            detail: "superseded snapshot already superseded; " +
                    "supersede the current entry instead",
          });
        }
      }
    }
    if (findings.length) {
      const refusal = {
        event: "lint_refusal", archivist: this.name,
        timestamp, snapshot_hash: snapshot.snapshot_hash ?? null,
        findings,
      };
      this.log.refusals.push(refusal);
      return { accepted: false, refusal };
    }
    let verdict = "INCOMPLETE";
    if (verifyFn !== null && verifyFn !== undefined) {
      verdict = verifyFn(snapshot, { keyLog: this.key_log,
                                     at: timestamp }).verdict
        ?? "INCOMPLETE";
    }
    const entry = this.log.append(snapshot.snapshot_hash, timestamp,
                                  verdict);
    if (snapshot.supersedes) {
      this.log.superseded[snapshot.supersedes.toLowerCase()] = {
        superseded_by: snapshot.snapshot_hash.toLowerCase(),
        correction_reason: snapshot.correction_reason,
        timestamp,
      };
    }
    return { accepted: true, entry: entry.toDict(), verdict };
  }

  // R9 inclusion endpoint (interface + reference wiring). Root and
  // total come from the proof object the ARCHIVIST holds for the
  // logged snapshot — never from the bank's server.
  // verifyInclusionFn receives (rootHex, total, accountId, balance,
  // proof).
  inclusionCheck(accountId, balance, proof, snapshotHash, proofObject,
                 verifyInclusionFn) {
    const wanted = typeof snapshotHash === "string"
      ? snapshotHash.toLowerCase() : snapshotHash;
    const entry = this.log.entries.find((e) => e.snapshot_hash === wanted);
    if (!entry) {
      return { included: false, reason: "snapshot not in log",
               snapshot_hash: snapshotHash };
    }
    const objHash = proofObject.snapshot_hash;
    if (typeof objHash !== "string" || objHash.toLowerCase() !== wanted) {
      return {
        included: false,
        reason: "proof object does not match the logged snapshot",
        snapshot_hash: snapshotHash,
      };
    }
    if (!("liabilities_merkle_root" in proofObject) ||
        !("liabilities_total_committed" in proofObject)) {
      return {
        included: false,
        reason: "proof object missing liabilities root/total",
        snapshot_hash: snapshotHash,
      };
    }
    const rootHex = proofObject.liabilities_merkle_root;
    const total = proofObject.liabilities_total_committed;
    const ok = verifyInclusionFn(rootHex, total, accountId, balance, proof);
    return {
      included: Boolean(ok), log_index: entry.index,
      snapshot_hash: snapshotHash, root_hex: rootHex, total,
    };
  }

  registerDispute(snapshotHash, disputeType, claimantRef, timestamp) {
    checkTimestamp(timestamp);
    if (!Object.hasOwn(DISPUTE_JUDGE_BY_TYPE, disputeType)) {
      throw valueError(`unknown dispute type: ${disputeType}`);
    }
    const dispute = {
      snapshot_hash: snapshotHash, type: disputeType,
      judge: DISPUTE_JUDGE_BY_TYPE[disputeType],
      claimant_ref: claimantRef, status: DISPUTE_OPEN,
      opened_at: timestamp, resolved_at: null, outcome: null,
    };
    this.disputes.push(dispute);
    return dispute;
  }

  resolveDispute(dispute, outcome, timestamp) {
    checkTimestamp(timestamp);
    if (![DISPUTE_ANSWERED, DISPUTE_UPHELD, DISPUTE_DISMISSED]
          .includes(outcome)) {
      throw valueError(`unknown dispute outcome: ${outcome}`);
    }
    if (dispute.status !== DISPUTE_OPEN) {
      throw valueError("dispute already resolved");
    }
    Object.assign(dispute, {
      status: outcome, resolved_at: timestamp, outcome,
    });
    return dispute;
  }

  // Append-only access register for restricted views. The list
  // itself is never published in the log — only its commitment
  // (the root) and the fact of delivery.
  recordAccess(who, what, snapshotHash, timestamp) {
    checkTimestamp(timestamp);
    const record = {
      who, what, snapshot_hash: snapshotHash, timestamp,
    };
    this.access_register.push(record);
    return record;
  }
}
