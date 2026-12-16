/* SHA-256 (FIPS 180-4), dependency-free, for BankProof impl-c.
 *
 * Written from the FIPS 180-4 specification for this project
 * (round 284). No external dependencies; C11 only.
 *
 * This is a prototype implementation: it has not been audited.
 * BankProof hashes public proof data, so no constant-time claim
 * is made or needed here; do not reuse this for secret material
 * without an independent review.
 */
#ifndef BANKPROOF_SHA256_H
#define BANKPROOF_SHA256_H

#include <stddef.h>
#include <stdint.h>

#define BP_SHA256_DIGEST_LEN 32u
#define BP_SHA256_BLOCK_LEN 64u

typedef struct {
    uint32_t state[8];
    uint64_t total_len; /* message bytes fed so far */
    uint8_t buffer[BP_SHA256_BLOCK_LEN];
    size_t buffer_len; /* bytes currently in buffer (< 64) */
} bp_sha256_ctx;

/* Initialise a context. ctx must not be NULL. */
void bp_sha256_init(bp_sha256_ctx *ctx);

/* Feed len bytes. data may be NULL only when len == 0. */
void bp_sha256_update(bp_sha256_ctx *ctx, const uint8_t *data, size_t len);

/* Write the 32-byte digest to out and leave ctx unusable until
 * re-initialised. out must not be NULL. */
void bp_sha256_final(bp_sha256_ctx *ctx, uint8_t out[BP_SHA256_DIGEST_LEN]);

/* One-shot helper: SHA-256 of data[0..len) into out. */
void bp_sha256(const uint8_t *data, size_t len,
               uint8_t out[BP_SHA256_DIGEST_LEN]);

#endif /* BANKPROOF_SHA256_H */
