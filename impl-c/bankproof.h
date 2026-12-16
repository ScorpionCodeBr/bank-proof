/* BankProof canonical encoding v1 — core, in C11 (round 284).
 *
 * Third implementation of the encoding defined by the Python
 * reference (src/bankproof/merkle.py) and mirrored by impl-js/.
 * Scope is the encoding core only: account-id derivation, leaf /
 * node / group / empty hashes, Merkle-sum tree build (plain
 * sub-floor mode and Stage 1 k-anonymity grouping), inclusion
 * proof generation, and the standalone inclusion verifier
 * (mirroring src/bankproof/verify.py verify_inclusion).
 *
 * NOT in scope here: the whole proof-object (snapshot) verifier,
 * Basel ratio checks, Ed25519 signatures and the transparency
 * log — those remain Python/JS. The ROADMAP v0.2 Rust/Go port
 * also remains open; this C version is an additional
 * compiled-language cross-check, not that port.
 *
 * Canonical encoding v1 (every byte fixed):
 * - Hash: SHA-256, full 32-byte output.
 * - Integers: big-endian unsigned; balances/sums are u64 and any
 *   sum that would overflow u64 is rejected (fail-closed).
 * - Domain separation (be32): leaf 0, node 1, group 2, empty 4.
 *   (Domain 3, holder signature, is not used by this core.)
 * - account_id: first 16 bytes of
 *   SHA-256("bankproof-id-v1" || salt32 || ref_utf8).
 * - Leaf:  SHA-256(be32(0) || id16 || be64(balance)).
 * - Node:  SHA-256(be32(1) || left_hash || be64(left_sum)
 *                  || right_hash || be64(right_sum)).
 * - Group: SHA-256(be32(2) || be32(m) || h_1 || ... || h_m
 *                  || be64(group_sum)), m >= 16.
 * - Empty: SHA-256(be32(4) || "empty"), total 0.
 *
 * Tree build: leaves sorted by (account_id, ref). Fewer than
 * min_group accounts (default 16) build a plain leaf-level tree
 * (odd node promoted unchanged) and report k_anonymity = n.
 * Otherwise leaves are permuted by (SHA-256(salt || id), id),
 * partitioned into groups of min_group (the last group has
 * min_group .. 2*min_group-1 leaves), each group committed by
 * its group root, and the main tree is built over the groups.
 *
 * Ownership:
 * - bp_tree_build() allocates a bp_tree owned by the caller;
 *   release it with bp_tree_free(). Account refs are copied;
 *   the caller's array may be freed/reused after the call.
 * - bp_tree_proof() fills a caller-provided bp_proof with
 *   heap-allocated arrays owned by the caller; release them
 *   with bp_proof_free(). Do not call bp_proof_free() on a
 *   hand-built proof unless its arrays came from malloc().
 * - bp_verify_inclusion() borrows everything; it allocates
 *   nothing and never crashes on malformed input (returns 0).
 *
 * Prototype, synthetic data only, not audited. Do not use for a
 * real bank. Anonymous/pseudonymous authorship:
 * ScorpionCodeBr / The BankProof Contributors.
 */
#ifndef BANKPROOF_H
#define BANKPROOF_H

#include <stddef.h>
#include <stdint.h>

#define BP_ID_LEN 16u
#define BP_HASH_LEN 32u
#define BP_SALT_LEN 32u
#define BP_K_ANONYMITY 16u /* Stage 1 floor; default min_group */

typedef enum {
    BP_OK = 0,
    BP_ERR_NULL = 1,          /* required pointer was NULL */
    BP_ERR_INVALID = 2,       /* bad argument (e.g. min_group < 2) */
    BP_ERR_OVERFLOW = 3,      /* a sum would overflow u64 */
    BP_ERR_DUPLICATE = 4,     /* duplicate account ref or id */
    BP_ERR_GROUP_TOO_SMALL = 5, /* group below the 16-leaf floor */
    BP_ERR_NOT_FOUND = 6,     /* proof requested for unknown ref */
    BP_ERR_NOMEM = 7          /* allocation failure */
} bp_status;

typedef struct {
    const char *ref;   /* pseudonymous account ref, UTF-8, NUL-terminated */
    uint64_t balance;  /* minor units, u64 */
} bp_account;

typedef struct bp_tree bp_tree; /* opaque; see ownership above */

typedef struct {
    int promoted; /* nonzero: odd node promoted, no sibling;
                     sibling fields are ignored */
    int direction; /* 'R': sibling on the right (we are the left
                      child); 'L': sibling on the left */
    uint8_t sibling_hash[BP_HASH_LEN];
    uint64_t sibling_sum;
} bp_proof_entry;

typedef struct {
    int has_group; /* nonzero: grouped proof (group part present);
                      zero: plain sub-floor proof */
    uint8_t (*group_leaf_hashes)[BP_HASH_LEN]; /* group_count hashes */
    size_t group_count;
    uint64_t group_sum;
    bp_proof_entry *main_proof; /* main_proof_len entries, leaf to root */
    size_t main_proof_len;
} bp_proof;

/* first16(SHA-256("bankproof-id-v1" || salt || ref_utf8)).
 * ref is taken as its NUL-terminated bytes (UTF-8 by contract). */
bp_status bp_derive_account_id(const char *ref,
                               const uint8_t salt[BP_SALT_LEN],
                               uint8_t out_id[BP_ID_LEN]);

bp_status bp_leaf_hash(const uint8_t id[BP_ID_LEN], uint64_t balance,
                       uint8_t out[BP_HASH_LEN]);

/* Rejects left_sum + right_sum overflowing u64 (BP_ERR_OVERFLOW). */
bp_status bp_node_hash(const uint8_t left_hash[BP_HASH_LEN],
                       uint64_t left_sum,
                       const uint8_t right_hash[BP_HASH_LEN],
                       uint64_t right_sum,
                       uint8_t out[BP_HASH_LEN]);

/* leaf_hashes is a flat array of m hashes, m >= 16 required. */
bp_status bp_group_root(const uint8_t *leaf_hashes, size_t m,
                        uint64_t group_sum, uint8_t out[BP_HASH_LEN]);

/* Empty-tree root; *total_out (if non-NULL) is set to 0. */
bp_status bp_empty_root(uint8_t out[BP_HASH_LEN], uint64_t *total_out);

/* Build a tree over accounts[0..n). salt is the public 32-byte
 * per-snapshot salt. min_group is the k-anonymity floor; pass 0
 * for the default (16), otherwise it must be >= 2. Duplicate
 * refs, duplicate derived ids and a total overflowing u64 are
 * rejected fail-closed. On success *out owns the tree; on
 * failure *out is NULL. accounts may be NULL only when n == 0. */
bp_status bp_tree_build(const bp_account *accounts, size_t n,
                        const uint8_t salt[BP_SALT_LEN], size_t min_group,
                        bp_tree **out);

void bp_tree_free(bp_tree *tree); /* NULL-safe */

/* Accessors; tree must be a live tree from bp_tree_build(). */
void bp_tree_root(const bp_tree *tree, uint8_t out[BP_HASH_LEN]);
uint64_t bp_tree_total(const bp_tree *tree);
int bp_tree_grouped(const bp_tree *tree);
size_t bp_tree_k_anonymity(const bp_tree *tree);
size_t bp_tree_leaf_count(const bp_tree *tree);

/* Inclusion proof for ref. On success proof_out owns heap arrays
 * (release with bp_proof_free()); on failure proof_out is zeroed.
 * Unknown ref returns BP_ERR_NOT_FOUND. */
bp_status bp_tree_proof(const bp_tree *tree, const char *ref,
                        bp_proof *proof_out);

void bp_proof_free(bp_proof *proof); /* NULL-safe; zeroes *proof */

/* Standalone verifier mirroring verify.py verify_inclusion:
 * returns 1 iff (id, balance) + proof recompute (root, total).
 * Malformed input (NULLs, inconsistent group part, bad direction,
 * group below the floor, leaf hash absent from its group, sum
 * overflow) returns 0, never crashes. */
int bp_verify_inclusion(const uint8_t root[BP_HASH_LEN], uint64_t total,
                        const uint8_t id[BP_ID_LEN], uint64_t balance,
                        const bp_proof *proof);

#endif /* BANKPROOF_H */
