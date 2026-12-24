/* Cross-checks for impl-c against vectors.h (generated from the
 * Python reference by generate_c_vectors.py) plus SHA-256
 * known-answer tests from FIPS 180-4 examples.
 *
 * Build/run: see impl-c/README.md, or python3 impl-c/run_crosscheck.py
 * Prints "impl-c: N/N checks passed"; exit 0 iff all pass. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "bankproof.h"
#include "sha256.h"
#include "vectors.h"

static int checks_total = 0;
static int checks_failed = 0;

static void check(int condition, const char *what)
{
    checks_total++;
    if (!condition) {
        checks_failed++;
        printf("FAIL: %s\n", what);
    }
}

static void check_case(int condition, const char *case_name,
                       const char *what)
{
    checks_total++;
    if (!condition) {
        checks_failed++;
        printf("FAIL: case %s: %s\n", case_name, what);
    }
}

static int hex_value(char c)
{
    if (c >= '0' && c <= '9') {
        return c - '0';
    }
    if (c >= 'a' && c <= 'f') {
        return c - 'a' + 10;
    }
    if (c >= 'A' && c <= 'F') {
        return c - 'A' + 10;
    }
    return -1;
}

/* Parse exactly out_len bytes of hex; returns 1 on success. */
static int parse_hex(const char *hex, uint8_t *out, size_t out_len)
{
    size_t i;
    if (hex == NULL || strlen(hex) != out_len * 2) {
        return 0;
    }
    for (i = 0; i < out_len; i++) {
        int hi = hex_value(hex[i * 2]);
        int lo = hex_value(hex[i * 2 + 1]);
        if (hi < 0 || lo < 0) {
            return 0;
        }
        out[i] = (uint8_t)((hi << 4) | lo);
    }
    return 1;
}

static void check_sha256_kat(const uint8_t *data, size_t len,
                             const char *expected_hex, const char *what)
{
    uint8_t digest[BP_SHA256_DIGEST_LEN];
    uint8_t expected[BP_SHA256_DIGEST_LEN];
    bp_sha256(data, len, digest);
    check(parse_hex(expected_hex, expected, sizeof expected)
              && memcmp(digest, expected, sizeof digest) == 0,
          what);
}

static void test_sha256(void)
{
    /* FIPS 180-4 / NIST example digests. */
    check_sha256_kat((const uint8_t *)"", 0,
                     "e3b0c44298fc1c149afbf4c8996fb924"
                     "27ae41e4649b934ca495991b7852b855",
                     "sha256 empty");
    check_sha256_kat((const uint8_t *)"abc", 3,
                     "ba7816bf8f01cfea414140de5dae2223"
                     "b00361a396177a9cb410ff61f20015ad",
                     "sha256 abc");
    check_sha256_kat(
        (const uint8_t *)"abcdbcdecdefdefgefghfghighijhijk"
                         "ijkljklmklmnlmnomnopnopq",
        56,
        "248d6a61d20638b8e5c026930c3e6039"
        "a33ce45964ff2167f6ecedd419db06c1",
        "sha256 56-byte FIPS example");

    /* 1,000,000 repetitions of 'a' (FIPS long-message example),
     * fed in odd-sized chunks to exercise the streaming buffer. */
    {
        bp_sha256_ctx ctx;
        uint8_t digest[BP_SHA256_DIGEST_LEN];
        uint8_t expected[BP_SHA256_DIGEST_LEN];
        uint8_t chunk[997];
        size_t remaining = 1000000;
        memset(chunk, 'a', sizeof chunk);
        bp_sha256_init(&ctx);
        while (remaining > 0) {
            size_t take = remaining < sizeof chunk
                              ? remaining
                              : sizeof chunk;
            bp_sha256_update(&ctx, chunk, take);
            remaining -= take;
        }
        bp_sha256_final(&ctx, digest);
        check(parse_hex("cdc76e5c9914fb9281a1c7e284d73e67"
                        "f1809a48a497200e046d39ccc7112cd0",
                        expected, sizeof expected)
                  && memcmp(digest, expected, sizeof digest) == 0,
              "sha256 million a (streaming)");
    }
}

/* Build a bp_proof from the expected vector proof. Caller frees
 * with bp_proof_free(). Returns 1 on success. */
static int proof_from_vector(const bp_vec_proof *vec, bp_proof *out)
{
    size_t i;
    memset(out, 0, sizeof *out);
    out->has_group = vec->has_group;
    out->group_count = vec->group_count;
    out->group_sum = vec->group_sum;
    out->main_proof_len = vec->main_proof_len;
    if (vec->group_count > 0) {
        out->group_leaf_hashes = (uint8_t (*)[BP_HASH_LEN])malloc(
            vec->group_count * sizeof *out->group_leaf_hashes);
        if (out->group_leaf_hashes == NULL) {
            return 0;
        }
        for (i = 0; i < vec->group_count; i++) {
            if (!parse_hex(vec->group_hashes_hex[i],
                           out->group_leaf_hashes[i], BP_HASH_LEN)) {
                bp_proof_free(out);
                return 0;
            }
        }
    }
    if (vec->main_proof_len > 0) {
        out->main_proof = (bp_proof_entry *)calloc(
            vec->main_proof_len, sizeof *out->main_proof);
        if (out->main_proof == NULL) {
            bp_proof_free(out);
            return 0;
        }
        for (i = 0; i < vec->main_proof_len; i++) {
            out->main_proof[i].promoted = vec->main_proof[i].promoted;
            out->main_proof[i].direction = vec->main_proof[i].direction;
            out->main_proof[i].sibling_sum = vec->main_proof[i].sibling_sum;
            if (!vec->main_proof[i].promoted
                && !parse_hex(vec->main_proof[i].sibling_hash_hex,
                              out->main_proof[i].sibling_hash,
                              BP_HASH_LEN)) {
                bp_proof_free(out);
                return 0;
            }
        }
    }
    return 1;
}

static int proofs_equal(const bp_proof *got, const bp_vec_proof *vec)
{
    size_t i;
    if (got->has_group != vec->has_group
        || got->group_count != vec->group_count
        || got->group_sum != vec->group_sum
        || got->main_proof_len != vec->main_proof_len) {
        return 0;
    }
    for (i = 0; i < vec->group_count; i++) {
        uint8_t expected[BP_HASH_LEN];
        if (!parse_hex(vec->group_hashes_hex[i], expected, BP_HASH_LEN)
            || memcmp(got->group_leaf_hashes[i], expected,
                      BP_HASH_LEN) != 0) {
            return 0;
        }
    }
    for (i = 0; i < vec->main_proof_len; i++) {
        const bp_proof_entry *entry = &got->main_proof[i];
        const bp_vec_entry *want = &vec->main_proof[i];
        uint8_t expected[BP_HASH_LEN];
        if (entry->promoted != want->promoted) {
            return 0;
        }
        if (want->promoted) {
            continue;
        }
        if (entry->direction != want->direction
            || entry->sibling_sum != want->sibling_sum
            || !parse_hex(want->sibling_hash_hex, expected, BP_HASH_LEN)
            || memcmp(entry->sibling_hash, expected, BP_HASH_LEN) != 0) {
            return 0;
        }
    }
    return 1;
}

static void test_vector_cases(void)
{
    size_t ci, pi;
    for (ci = 0; ci < BP_VEC_CASE_COUNT; ci++) {
        const bp_vec_case *vec = &bp_vec_cases[ci];
        bp_account *accounts = NULL;
        uint8_t salt[BP_SALT_LEN];
        uint8_t root[BP_HASH_LEN];
        uint8_t expected_root[BP_HASH_LEN];
        bp_tree *tree = NULL;
        bp_status status;
        size_t i;

        check_case(parse_hex(vec->salt_hex, salt, BP_SALT_LEN)
                       && parse_hex(vec->root_hex, expected_root,
                                    BP_HASH_LEN),
                   vec->name, "vector hex parses");
        if (vec->account_count > 0) {
            accounts = (bp_account *)malloc(vec->account_count
                                            * sizeof *accounts);
            check_case(accounts != NULL, vec->name, "alloc accounts");
            if (accounts == NULL) {
                continue;
            }
            for (i = 0; i < vec->account_count; i++) {
                accounts[i].ref = vec->accounts[i].ref;
                accounts[i].balance = vec->accounts[i].balance;
            }
        }
        status = bp_tree_build(accounts, vec->account_count, salt, 0,
                               &tree);
        free(accounts);
        check_case(status == BP_OK && tree != NULL, vec->name,
                   "tree builds");
        if (tree == NULL) {
            continue;
        }
        bp_tree_root(tree, root);
        check_case(memcmp(root, expected_root, BP_HASH_LEN) == 0,
                   vec->name, "root matches Python");
        check_case(bp_tree_total(tree) == vec->total, vec->name,
                   "total matches Python");
        check_case(bp_tree_grouped(tree) == vec->grouped, vec->name,
                   "grouped flag matches Python");
        check_case(bp_tree_k_anonymity(tree) == vec->k_anonymity,
                   vec->name, "k_anonymity matches Python");
        check_case(bp_tree_leaf_count(tree) == vec->account_count,
                   vec->name, "leaf count matches");

        for (pi = 0; pi < vec->proof_count; pi++) {
            const bp_vec_proof *vec_proof = &vec->proofs[pi];
            bp_proof generated;
            bp_proof expected;
            uint8_t id[BP_ID_LEN];
            uint8_t expected_id[BP_ID_LEN];

            check_case(bp_derive_account_id(vec_proof->ref, salt, id)
                               == BP_OK
                           && parse_hex(vec_proof->id_hex, expected_id,
                                        BP_ID_LEN)
                           && memcmp(id, expected_id, BP_ID_LEN) == 0,
                       vec->name, "account id matches Python");

            status = bp_tree_proof(tree, vec_proof->ref, &generated);
            check_case(status == BP_OK, vec->name,
                       "proof generation succeeds");
            if (status == BP_OK) {
                check_case(proofs_equal(&generated, vec_proof),
                           vec->name,
                           "generated proof matches Python bytes");
                check_case(bp_verify_inclusion(
                               root, vec->total, id, vec_proof->balance,
                               &generated)
                               == 1,
                           vec->name, "generated proof verifies");
                bp_proof_free(&generated);
            }
            check_case(proof_from_vector(vec_proof, &expected),
                       vec->name, "expected proof materialises");
            check_case(bp_verify_inclusion(root, vec->total, id,
                                           vec_proof->balance,
                                           &expected)
                           == 1,
                       vec->name, "Python proof verifies in C");
            bp_proof_free(&expected);
        }
        bp_tree_free(tree);
    }
}

/* Tamper kinds mirror generate_c_vectors.py TAMPER_*. */
enum {
    TAMPER_WRONG_BALANCE = 0,
    TAMPER_WRONG_ROOT = 1,
    TAMPER_FLIPPED_DIRECTION = 2,
    TAMPER_ALTERED_SIBLING_SUM = 3,
    TAMPER_ALTERED_GROUP_SUM = 4
};

static void test_tampers(void)
{
    size_t ti;
    for (ti = 0; ti < BP_VEC_TAMPER_COUNT; ti++) {
        const bp_vec_tamper *tamper = &bp_vec_tampers[ti];
        const bp_vec_case *vec = &bp_vec_cases[tamper->case_index];
        const bp_vec_proof *vec_proof = &vec->proofs[tamper->proof_index];
        bp_proof proof;
        uint8_t root[BP_HASH_LEN];
        uint8_t id[BP_ID_LEN];
        uint64_t balance = vec_proof->balance;
        size_t i;
        int applied = 1;

        if (!proof_from_vector(vec_proof, &proof)
            || !parse_hex(vec->root_hex, root, BP_HASH_LEN)
            || !parse_hex(vec_proof->id_hex, id, BP_ID_LEN)) {
            check(0, tamper->label);
            bp_proof_free(&proof);
            continue;
        }
        switch (tamper->kind) {
        case TAMPER_WRONG_BALANCE:
            balance += 1;
            break;
        case TAMPER_WRONG_ROOT:
            root[0] ^= 0x01u;
            break;
        case TAMPER_FLIPPED_DIRECTION:
            applied = 0;
            for (i = 0; i < proof.main_proof_len; i++) {
                if (!proof.main_proof[i].promoted) {
                    proof.main_proof[i].direction =
                        proof.main_proof[i].direction == 'R' ? 'L' : 'R';
                    applied = 1;
                    break;
                }
            }
            break;
        case TAMPER_ALTERED_SIBLING_SUM:
            applied = 0;
            for (i = 0; i < proof.main_proof_len; i++) {
                if (!proof.main_proof[i].promoted) {
                    proof.main_proof[i].sibling_sum += 1;
                    applied = 1;
                    break;
                }
            }
            break;
        case TAMPER_ALTERED_GROUP_SUM:
            proof.group_sum += 1;
            break;
        default:
            applied = 0;
            break;
        }
        check(applied
                  && bp_verify_inclusion(root, vec->total, id, balance,
                                         &proof)
                         == 0,
              tamper->label);
        bp_proof_free(&proof);
    }
}

static void test_rejections(void)
{
    uint8_t salt[BP_SALT_LEN];
    uint8_t hash[BP_HASH_LEN];
    uint8_t id[BP_ID_LEN];
    bp_tree *tree = NULL;
    bp_proof proof;
    memset(salt, 0, sizeof salt);
    memset(hash, 0xAB, sizeof hash);
    memset(id, 0x01, sizeof id);

    /* Node sum overflow fails closed. */
    check(bp_node_hash(hash, UINT64_MAX, hash, 1, hash)
              == BP_ERR_OVERFLOW,
          "node sum overflow rejected");
    check(bp_node_hash(hash, UINT64_MAX, hash, 0, hash) == BP_OK,
          "node sum at u64 max accepted");

    /* Group below the 16-leaf floor is rejected. */
    {
        uint8_t hashes[15 * BP_HASH_LEN];
        memset(hashes, 0x02, sizeof hashes);
        check(bp_group_root(hashes, 15, 0, hash)
                  == BP_ERR_GROUP_TOO_SMALL,
              "group of 15 rejected");
    }

    /* Total overflow at build time is rejected. */
    {
        bp_account accounts[2] = {{"x1", UINT64_MAX}, {"x2", 1}};
        check(bp_tree_build(accounts, 2, salt, 0, &tree)
                      == BP_ERR_OVERFLOW
                  && tree == NULL,
              "total overflow rejected");
    }

    /* Duplicate refs are rejected (Python dict cannot hold them;
     * a C array can, so the C API must say no). */
    {
        bp_account accounts[2] = {{"dup", 1}, {"dup", 2}};
        check(bp_tree_build(accounts, 2, salt, 0, &tree)
                      == BP_ERR_DUPLICATE
                  && tree == NULL,
              "duplicate ref rejected");
    }

    /* min_group below 2 is invalid; NULL arguments fail closed. */
    {
        bp_account accounts[1] = {{"solo", 7}};
        check(bp_tree_build(accounts, 1, salt, 1, &tree)
                  == BP_ERR_INVALID,
              "min_group 1 rejected");
        check(bp_tree_build(NULL, 1, salt, 0, &tree) == BP_ERR_NULL,
              "NULL accounts with n>0 rejected");
        check(bp_derive_account_id(NULL, salt, id) == BP_ERR_NULL,
              "NULL ref rejected");
    }

    /* Unknown ref proof; malformed proofs verify as false. */
    {
        bp_account accounts[1] = {{"solo", 7}};
        uint8_t root[BP_HASH_LEN];
        bp_proof empty_proof;
        memset(&empty_proof, 0, sizeof empty_proof);
        check(bp_tree_build(accounts, 1, salt, 0, &tree) == BP_OK
                  && tree != NULL,
              "single-account tree builds for rejection tests");
        if (tree != NULL) {
            bp_tree_root(tree, root);
            check(bp_tree_proof(tree, "missing", &proof)
                      == BP_ERR_NOT_FOUND,
                  "unknown ref proof rejected");
            check(bp_verify_inclusion(NULL, 7, id, 7, &empty_proof) == 0,
                  "NULL root verifies false");
            check(bp_verify_inclusion(root, 7, id, 7, NULL) == 0,
                  "NULL proof verifies false");
            /* Plain proof carrying a group sum is malformed. */
            empty_proof.group_sum = 1;
            check(bp_derive_account_id("solo", salt, id) == BP_OK
                      && bp_verify_inclusion(root, 7, id, 7,
                                             &empty_proof)
                             == 0,
                  "plain proof with group sum verifies false");
            bp_tree_free(tree);
            tree = NULL;
        }
    }
}

/* Round 329 regression: duplicate detection is an adjacent scan
 * after the canonical sort and proof lookup is a binary search
 * over the (id, ref)-sorted leaves. A duplicate hidden at the
 * end of a large array must still be rejected, and a proof must
 * be found and verify for EVERY position of a large tree (the
 * pairwise/linear implementations are the oracle, via the
 * round-329 differential log). No clock assertions. */
static void test_round329_scale(void)
{
    uint8_t salt[BP_SALT_LEN];
    bp_tree *tree = NULL;
    size_t n = 2000, i;
    bp_account *accounts;
    char (*refs)[32];
    memset(salt, 3, sizeof salt);
    accounts = (bp_account *)malloc(n * sizeof *accounts);
    refs = (char (*)[32])malloc(n * sizeof *refs);
    check(accounts != NULL && refs != NULL, "r329 allocations");
    if (accounts == NULL || refs == NULL) {
        free(accounts);
        free(refs);
        return;
    }
    for (i = 0; i < n; i++) {
        snprintf(refs[i], 32, "r329-%zu", i);
        accounts[i].ref = refs[i];
        accounts[i].balance = 100 + i;
    }
    check(bp_tree_build(accounts, n, salt, 0, &tree) == BP_OK
              && tree != NULL,
          "r329 2000-leaf tree builds");
    if (tree != NULL) {
        uint8_t root[BP_HASH_LEN];
        int all_ok = 1;
        bp_tree_root(tree, root);
        for (i = 0; i < n; i++) {
            bp_proof proof;
            uint8_t id[BP_ID_LEN];
            if (bp_tree_proof(tree, refs[i], &proof) != BP_OK
                || bp_derive_account_id(refs[i], salt, id) != BP_OK
                || bp_verify_inclusion(root, bp_tree_total(tree), id,
                                       accounts[i].balance, &proof)
                       != 1) {
                all_ok = 0;
            }
            bp_proof_free(&proof);
            if (!all_ok) {
                break;
            }
        }
        check(all_ok, "r329 proof found+verified at every position");
        {
            bp_proof proof;
            check(bp_tree_proof(tree, "r329-absent", &proof)
                      == BP_ERR_NOT_FOUND,
                  "r329 absent ref not found in large tree");
        }
        bp_tree_free(tree);
        tree = NULL;
    }
    /* Duplicate of the first ref, hidden in the last slot. */
    snprintf(refs[n - 1], 32, "r329-0");
    check(bp_tree_build(accounts, n, salt, 0, &tree)
                  == BP_ERR_DUPLICATE
              && tree == NULL,
          "r329 duplicate at last slot rejected");
    free(accounts);
    free(refs);
}

int main(void)
{
    test_sha256();
    test_vector_cases();
    test_tampers();
    test_rejections();
    test_round329_scale();
    printf("impl-c: %d/%d checks passed\n",
           checks_total - checks_failed, checks_total);
    return checks_failed == 0 ? 0 : 1;
}
