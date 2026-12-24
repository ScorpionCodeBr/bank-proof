/* BankProof canonical encoding v1 core — see bankproof.h.
 * Mirrors src/bankproof/merkle.py and verify.py verify_inclusion
 * byte-for-byte; cross-checked by test_bankproof.c against
 * vectors.h, which is generated from the Python reference. */
#include "bankproof.h"

#include <stdlib.h>
#include <string.h>

#include "sha256.h"

/* Domain separators (be32), canonical encoding v1. */
#define BP_DOMAIN_LEAF 0u
#define BP_DOMAIN_NODE 1u
#define BP_DOMAIN_GROUP 2u
#define BP_DOMAIN_EMPTY 4u

static void put_be32(uint8_t out[4], uint32_t v)
{
    out[0] = (uint8_t)(v >> 24);
    out[1] = (uint8_t)(v >> 16);
    out[2] = (uint8_t)(v >> 8);
    out[3] = (uint8_t)v;
}

static void put_be64(uint8_t out[8], uint64_t v)
{
    size_t i;
    for (i = 0; i < 8; i++) {
        out[i] = (uint8_t)(v >> (56u - 8u * (unsigned)i));
    }
}

static int add_overflows(uint64_t a, uint64_t b)
{
    return a > UINT64_MAX - b;
}

bp_status bp_derive_account_id(const char *ref,
                               const uint8_t salt[BP_SALT_LEN],
                               uint8_t out_id[BP_ID_LEN])
{
    static const char domain[] = "bankproof-id-v1";
    bp_sha256_ctx ctx;
    uint8_t digest[BP_HASH_LEN];

    if (ref == NULL || salt == NULL || out_id == NULL) {
        return BP_ERR_NULL;
    }
    bp_sha256_init(&ctx);
    bp_sha256_update(&ctx, (const uint8_t *)domain, sizeof domain - 1);
    bp_sha256_update(&ctx, salt, BP_SALT_LEN);
    bp_sha256_update(&ctx, (const uint8_t *)ref, strlen(ref));
    bp_sha256_final(&ctx, digest);
    memcpy(out_id, digest, BP_ID_LEN);
    return BP_OK;
}

bp_status bp_leaf_hash(const uint8_t id[BP_ID_LEN], uint64_t balance,
                       uint8_t out[BP_HASH_LEN])
{
    bp_sha256_ctx ctx;
    uint8_t tmp[8];

    if (id == NULL || out == NULL) {
        return BP_ERR_NULL;
    }
    bp_sha256_init(&ctx);
    put_be32(tmp, BP_DOMAIN_LEAF);
    bp_sha256_update(&ctx, tmp, 4);
    bp_sha256_update(&ctx, id, BP_ID_LEN);
    put_be64(tmp, balance);
    bp_sha256_update(&ctx, tmp, 8);
    bp_sha256_final(&ctx, out);
    return BP_OK;
}

bp_status bp_node_hash(const uint8_t left_hash[BP_HASH_LEN],
                       uint64_t left_sum,
                       const uint8_t right_hash[BP_HASH_LEN],
                       uint64_t right_sum,
                       uint8_t out[BP_HASH_LEN])
{
    bp_sha256_ctx ctx;
    uint8_t tmp[8];

    if (left_hash == NULL || right_hash == NULL || out == NULL) {
        return BP_ERR_NULL;
    }
    if (add_overflows(left_sum, right_sum)) {
        return BP_ERR_OVERFLOW;
    }
    bp_sha256_init(&ctx);
    put_be32(tmp, BP_DOMAIN_NODE);
    bp_sha256_update(&ctx, tmp, 4);
    bp_sha256_update(&ctx, left_hash, BP_HASH_LEN);
    put_be64(tmp, left_sum);
    bp_sha256_update(&ctx, tmp, 8);
    bp_sha256_update(&ctx, right_hash, BP_HASH_LEN);
    put_be64(tmp, right_sum);
    bp_sha256_update(&ctx, tmp, 8);
    bp_sha256_final(&ctx, out);
    return BP_OK;
}

bp_status bp_group_root(const uint8_t *leaf_hashes, size_t m,
                        uint64_t group_sum, uint8_t out[BP_HASH_LEN])
{
    bp_sha256_ctx ctx;
    uint8_t tmp[8];

    if (leaf_hashes == NULL || out == NULL) {
        return BP_ERR_NULL;
    }
    if (m < BP_K_ANONYMITY) {
        return BP_ERR_GROUP_TOO_SMALL;
    }
    if (m > UINT32_MAX || m > SIZE_MAX / BP_HASH_LEN) {
        return BP_ERR_INVALID;
    }
    bp_sha256_init(&ctx);
    put_be32(tmp, BP_DOMAIN_GROUP);
    bp_sha256_update(&ctx, tmp, 4);
    put_be32(tmp, (uint32_t)m);
    bp_sha256_update(&ctx, tmp, 4);
    bp_sha256_update(&ctx, leaf_hashes, m * BP_HASH_LEN);
    put_be64(tmp, group_sum);
    bp_sha256_update(&ctx, tmp, 8);
    bp_sha256_final(&ctx, out);
    return BP_OK;
}

bp_status bp_empty_root(uint8_t out[BP_HASH_LEN], uint64_t *total_out)
{
    bp_sha256_ctx ctx;
    uint8_t tmp[4];

    if (out == NULL) {
        return BP_ERR_NULL;
    }
    bp_sha256_init(&ctx);
    put_be32(tmp, BP_DOMAIN_EMPTY);
    bp_sha256_update(&ctx, tmp, 4);
    bp_sha256_update(&ctx, (const uint8_t *)"empty", 5);
    bp_sha256_final(&ctx, out);
    if (total_out != NULL) {
        *total_out = 0;
    }
    return BP_OK;
}

/* ------------------------------------------------------------------ */
/* Tree internals                                                      */

typedef struct {
    char *ref; /* owned copy */
    uint8_t id[BP_ID_LEN];
    uint64_t balance;
    uint8_t leaf_hash[BP_HASH_LEN];
    uint8_t perm_key[BP_HASH_LEN]; /* SHA-256(salt || id) */
    size_t plain_index;            /* position in sorted leaf order */
    size_t group_index;            /* valid when tree is grouped */
} bp_leaf;

typedef struct {
    uint8_t hash[BP_HASH_LEN];
    uint64_t sum;
} bp_node;

typedef struct {
    size_t *members; /* indexes into tree->leaves, group order */
    size_t count;
    uint64_t sum;
} bp_group;

struct bp_tree {
    uint8_t salt[BP_SALT_LEN]; /* kept so bp_tree_proof can derive
                                * the account id and binary-search
                                * the (id, ref)-sorted leaves */
    uint8_t root[BP_HASH_LEN];
    uint64_t total;
    int grouped;
    size_t k_anonymity;
    bp_leaf *leaves; /* sorted by (id, ref) */
    size_t leaf_count;
    bp_group *groups; /* grouped mode only */
    size_t group_count;
    bp_node **levels; /* main-tree levels; levels[0] is leaves/groups */
    size_t *level_counts;
    size_t level_count; /* 0 for the empty tree */
};

static char *dup_string(const char *s)
{
    size_t len = strlen(s) + 1;
    char *copy = (char *)malloc(len);
    if (copy != NULL) {
        memcpy(copy, s, len);
    }
    return copy;
}

static int cmp_leaf_canonical(const void *pa, const void *pb)
{
    const bp_leaf *a = (const bp_leaf *)pa;
    const bp_leaf *b = (const bp_leaf *)pb;
    int by_id = memcmp(a->id, b->id, BP_ID_LEN);
    if (by_id != 0) {
        return by_id;
    }
    return strcmp(a->ref, b->ref);
}

/* qsort has no context pointer in C11, so the permutation sort
 * works on an array of leaf pointers with a file-scope base.
 * bp_tree_build is therefore not thread-safe against concurrent
 * builds; that is acceptable for this prototype and stated in
 * the README. */
static const bp_leaf *g_perm_base;

static int cmp_perm_index(const void *pa, const void *pb)
{
    size_t ia = *(const size_t *)pa;
    size_t ib = *(const size_t *)pb;
    const bp_leaf *a = &g_perm_base[ia];
    const bp_leaf *b = &g_perm_base[ib];
    int by_key = memcmp(a->perm_key, b->perm_key, BP_HASH_LEN);
    if (by_key != 0) {
        return by_key;
    }
    return memcmp(a->id, b->id, BP_ID_LEN);
}

void bp_tree_free(bp_tree *tree)
{
    size_t i;
    if (tree == NULL) {
        return;
    }
    if (tree->leaves != NULL) {
        for (i = 0; i < tree->leaf_count; i++) {
            free(tree->leaves[i].ref);
        }
        free(tree->leaves);
    }
    if (tree->groups != NULL) {
        for (i = 0; i < tree->group_count; i++) {
            free(tree->groups[i].members);
        }
        free(tree->groups);
    }
    if (tree->levels != NULL) {
        for (i = 0; i < tree->level_count; i++) {
            free(tree->levels[i]);
        }
        free(tree->levels);
    }
    free(tree->level_counts);
    free(tree);
}

/* Fold nodes[0..count) level by level (odd node promoted
 * unchanged), storing every level in the tree for proofs.
 * Takes ownership of `nodes` on success. */
static bp_status build_levels(bp_tree *tree, bp_node *nodes, size_t count)
{
    size_t capacity = 1;
    size_t c = count;

    while (c > 1) {
        c = c / 2 + c % 2;
        capacity++;
    }
    tree->levels = (bp_node **)calloc(capacity, sizeof *tree->levels);
    tree->level_counts = (size_t *)calloc(capacity,
                                          sizeof *tree->level_counts);
    if (tree->levels == NULL || tree->level_counts == NULL) {
        free(nodes);
        return BP_ERR_NOMEM;
    }
    tree->levels[0] = nodes;
    tree->level_counts[0] = count;
    tree->level_count = 1;

    while (tree->level_counts[tree->level_count - 1] > 1) {
        size_t cur_count = tree->level_counts[tree->level_count - 1];
        bp_node *cur = tree->levels[tree->level_count - 1];
        size_t next_count = cur_count / 2 + cur_count % 2;
        bp_node *next = (bp_node *)malloc(next_count * sizeof *next);
        size_t i;
        if (next == NULL) {
            return BP_ERR_NOMEM;
        }
        for (i = 0; i < next_count; i++) {
            size_t left = i * 2;
            if (left + 1 < cur_count) {
                bp_status st = bp_node_hash(
                    cur[left].hash, cur[left].sum,
                    cur[left + 1].hash, cur[left + 1].sum,
                    next[i].hash);
                if (st != BP_OK) {
                    free(next);
                    return st;
                }
                next[i].sum = cur[left].sum + cur[left + 1].sum;
            } else {
                next[i] = cur[left]; /* promoted unchanged */
            }
        }
        tree->levels[tree->level_count] = next;
        tree->level_counts[tree->level_count] = next_count;
        tree->level_count++;
    }
    memcpy(tree->root, tree->levels[tree->level_count - 1][0].hash,
           BP_HASH_LEN);
    tree->total = tree->levels[tree->level_count - 1][0].sum;
    return BP_OK;
}

bp_status bp_tree_build(const bp_account *accounts, size_t n,
                        const uint8_t salt[BP_SALT_LEN], size_t min_group,
                        bp_tree **out)
{
    bp_tree *tree;
    bp_status status = BP_OK;
    size_t i;
    uint64_t total = 0;

    if (out == NULL || salt == NULL || (accounts == NULL && n > 0)) {
        return BP_ERR_NULL;
    }
    *out = NULL;
    if (min_group == 0) {
        min_group = BP_K_ANONYMITY;
    }
    if (min_group < 2) {
        return BP_ERR_INVALID;
    }

    tree = (bp_tree *)calloc(1, sizeof *tree);
    if (tree == NULL) {
        return BP_ERR_NOMEM;
    }
    memcpy(tree->salt, salt, BP_SALT_LEN);
    tree->leaf_count = n;

    if (n == 0) {
        status = bp_empty_root(tree->root, &tree->total);
        tree->grouped = 0;
        tree->k_anonymity = 0;
        if (status == BP_OK) {
            *out = tree;
        } else {
            bp_tree_free(tree);
        }
        return status;
    }

    tree->leaves = (bp_leaf *)calloc(n, sizeof *tree->leaves);
    if (tree->leaves == NULL) {
        bp_tree_free(tree);
        return BP_ERR_NOMEM;
    }

    for (i = 0; i < n; i++) {
        bp_leaf *leaf = &tree->leaves[i];
        bp_sha256_ctx ctx;
        if (accounts[i].ref == NULL) {
            bp_tree_free(tree);
            return BP_ERR_NULL;
        }
        leaf->ref = dup_string(accounts[i].ref);
        if (leaf->ref == NULL) {
            bp_tree_free(tree);
            return BP_ERR_NOMEM;
        }
        leaf->balance = accounts[i].balance;
        status = bp_derive_account_id(leaf->ref, salt, leaf->id);
        if (status != BP_OK) {
            bp_tree_free(tree);
            return status;
        }
        status = bp_leaf_hash(leaf->id, leaf->balance, leaf->leaf_hash);
        if (status != BP_OK) {
            bp_tree_free(tree);
            return status;
        }
        bp_sha256_init(&ctx);
        bp_sha256_update(&ctx, salt, BP_SALT_LEN);
        bp_sha256_update(&ctx, leaf->id, BP_ID_LEN);
        bp_sha256_final(&ctx, leaf->perm_key);
        if (add_overflows(total, leaf->balance)) {
            bp_tree_free(tree);
            return BP_ERR_OVERFLOW;
        }
        total += leaf->balance;
    }

    /* Duplicate refs / ids fail closed (the Python dict cannot
     * hold duplicate refs; a C array can, so reject explicitly).
     * Round 329: the pairwise O(n^2) scan measured in round 328
     * (build ~4 s at 40k leaves) is replaced by an adjacent scan
     * after the canonical sort below: leaves are ordered by
     * (id, ref), so equal ids are adjacent, and equal refs are
     * adjacent too because the id is derived deterministically
     * from (salt, ref). Same BP_ERR_DUPLICATE verdicts; the
     * differential oracle in the round-329 log compares roots,
     * totals and proofs against the pairwise implementation. */
    qsort(tree->leaves, n, sizeof *tree->leaves, cmp_leaf_canonical);
    for (i = 1; i < n; i++) {
        if (memcmp(tree->leaves[i - 1].id, tree->leaves[i].id,
                   BP_ID_LEN) == 0
            || strcmp(tree->leaves[i - 1].ref, tree->leaves[i].ref)
                   == 0) {
            bp_tree_free(tree);
            return BP_ERR_DUPLICATE;
        }
    }
    for (i = 0; i < n; i++) {
        tree->leaves[i].plain_index = i;
    }

    if (n < min_group) {
        /* Sub-floor plain leaf-level tree. */
        bp_node *nodes = (bp_node *)malloc(n * sizeof *nodes);
        if (nodes == NULL) {
            bp_tree_free(tree);
            return BP_ERR_NOMEM;
        }
        for (i = 0; i < n; i++) {
            memcpy(nodes[i].hash, tree->leaves[i].leaf_hash, BP_HASH_LEN);
            nodes[i].sum = tree->leaves[i].balance;
        }
        tree->grouped = 0;
        tree->k_anonymity = n;
        status = build_levels(tree, nodes, n);
    } else {
        /* Stage 1: permute, partition into groups, group roots
         * become the main-tree leaves. */
        size_t *order = (size_t *)malloc(n * sizeof *order);
        size_t group_count = 0;
        size_t remaining = n;
        size_t start = 0;
        size_t g;
        bp_node *group_nodes;

        if (order == NULL) {
            bp_tree_free(tree);
            return BP_ERR_NOMEM;
        }
        for (i = 0; i < n; i++) {
            order[i] = i;
        }
        g_perm_base = tree->leaves;
        qsort(order, n, sizeof *order, cmp_perm_index);
        g_perm_base = NULL;

        /* Partition sizes mirror merkle.py _partition_groups:
         * groups of min_group, last group min_group..2*min_group-1. */
        while (remaining > 0) {
            group_count++;
            if (remaining <= 2 * min_group - 1) {
                break;
            }
            remaining -= min_group;
        }
        tree->groups = (bp_group *)calloc(group_count,
                                          sizeof *tree->groups);
        group_nodes = (bp_node *)malloc(group_count * sizeof *group_nodes);
        if (tree->groups == NULL || group_nodes == NULL) {
            free(order);
            free(group_nodes);
            bp_tree_free(tree);
            return BP_ERR_NOMEM;
        }
        tree->group_count = group_count;
        remaining = n;
        for (g = 0; g < group_count; g++) {
            size_t length = (remaining <= 2 * min_group - 1)
                                ? remaining
                                : min_group;
            bp_group *group = &tree->groups[g];
            uint8_t *hashes;
            uint64_t group_sum = 0;
            size_t p;

            group->members = (size_t *)malloc(length
                                              * sizeof *group->members);
            hashes = (uint8_t *)malloc(length * BP_HASH_LEN);
            if (group->members == NULL || hashes == NULL) {
                free(hashes);
                free(order);
                free(group_nodes);
                bp_tree_free(tree);
                return BP_ERR_NOMEM;
            }
            group->count = length;
            for (p = 0; p < length; p++) {
                size_t leaf_index = order[start + p];
                bp_leaf *leaf = &tree->leaves[leaf_index];
                group->members[p] = leaf_index;
                leaf->group_index = g;
                memcpy(hashes + p * BP_HASH_LEN, leaf->leaf_hash,
                       BP_HASH_LEN);
                group_sum += leaf->balance; /* total pre-checked */
            }
            group->sum = group_sum;
            status = bp_group_root(hashes, length, group_sum,
                                   group_nodes[g].hash);
            free(hashes);
            if (status != BP_OK) {
                free(order);
                free(group_nodes);
                bp_tree_free(tree);
                return status;
            }
            group_nodes[g].sum = group_sum;
            start += length;
            remaining -= length;
        }
        free(order);
        tree->grouped = 1;
        tree->k_anonymity = min_group;
        status = build_levels(tree, group_nodes, group_count);
    }

    if (status != BP_OK) {
        bp_tree_free(tree);
        return status;
    }
    *out = tree;
    return BP_OK;
}

void bp_tree_root(const bp_tree *tree, uint8_t out[BP_HASH_LEN])
{
    memcpy(out, tree->root, BP_HASH_LEN);
}

uint64_t bp_tree_total(const bp_tree *tree)
{
    return tree->total;
}

int bp_tree_grouped(const bp_tree *tree)
{
    return tree->grouped;
}

size_t bp_tree_k_anonymity(const bp_tree *tree)
{
    return tree->k_anonymity;
}

size_t bp_tree_leaf_count(const bp_tree *tree)
{
    return tree->leaf_count;
}

void bp_proof_free(bp_proof *proof)
{
    if (proof == NULL) {
        return;
    }
    free(proof->group_leaf_hashes);
    free(proof->main_proof);
    memset(proof, 0, sizeof *proof);
}

bp_status bp_tree_proof(const bp_tree *tree, const char *ref,
                        bp_proof *proof_out)
{
    const bp_leaf *leaf = NULL;
    size_t i, idx, level;

    if (tree == NULL || ref == NULL || proof_out == NULL) {
        return BP_ERR_NULL;
    }
    memset(proof_out, 0, sizeof *proof_out);
    /* Round 329: leaves are sorted by (id, ref); derive the id
     * from (salt, ref) and binary-search instead of the linear
     * ref scan measured in round 328. The strcmp confirmation
     * keeps the verdict identical to the scan: a derived id that
     * collides with a different ref is not a match. */
    {
        uint8_t want_id[BP_ID_LEN];
        size_t lo = 0, hi = tree->leaf_count;
        if (bp_derive_account_id(ref, tree->salt, want_id) != BP_OK) {
            return BP_ERR_NOT_FOUND;
        }
        while (lo < hi) {
            size_t mid = lo + (hi - lo) / 2;
            int by_id = memcmp(tree->leaves[mid].id, want_id,
                               BP_ID_LEN);
            int cmp = (by_id != 0)
                          ? by_id
                          : strcmp(tree->leaves[mid].ref, ref);
            if (cmp == 0) {
                leaf = &tree->leaves[mid];
                break;
            }
            if (cmp < 0) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
    }
    if (leaf == NULL || tree->level_count == 0) {
        return BP_ERR_NOT_FOUND;
    }

    if (tree->grouped) {
        const bp_group *group = &tree->groups[leaf->group_index];
        proof_out->has_group = 1;
        proof_out->group_count = group->count;
        proof_out->group_sum = group->sum;
        proof_out->group_leaf_hashes =
            (uint8_t (*)[BP_HASH_LEN])malloc(
                group->count * sizeof *proof_out->group_leaf_hashes);
        if (proof_out->group_leaf_hashes == NULL) {
            bp_proof_free(proof_out);
            return BP_ERR_NOMEM;
        }
        for (i = 0; i < group->count; i++) {
            memcpy(proof_out->group_leaf_hashes[i],
                   tree->leaves[group->members[i]].leaf_hash,
                   BP_HASH_LEN);
        }
        idx = leaf->group_index;
    } else {
        proof_out->has_group = 0;
        idx = leaf->plain_index;
    }

    proof_out->main_proof_len = tree->level_count - 1;
    if (proof_out->main_proof_len > 0) {
        proof_out->main_proof = (bp_proof_entry *)calloc(
            proof_out->main_proof_len, sizeof *proof_out->main_proof);
        if (proof_out->main_proof == NULL) {
            bp_proof_free(proof_out);
            return BP_ERR_NOMEM;
        }
    }
    for (level = 0; level + 1 < tree->level_count; level++) {
        size_t sibling = idx ^ 1u;
        bp_proof_entry *entry = &proof_out->main_proof[level];
        if (sibling < tree->level_counts[level]) {
            entry->promoted = 0;
            entry->direction = (idx % 2 == 0) ? 'R' : 'L';
            memcpy(entry->sibling_hash,
                   tree->levels[level][sibling].hash, BP_HASH_LEN);
            entry->sibling_sum = tree->levels[level][sibling].sum;
        } else {
            entry->promoted = 1;
            entry->direction = 0;
        }
        idx /= 2;
    }
    return BP_OK;
}

int bp_verify_inclusion(const uint8_t root[BP_HASH_LEN], uint64_t total,
                        const uint8_t id[BP_ID_LEN], uint64_t balance,
                        const bp_proof *proof)
{
    uint8_t h[BP_HASH_LEN];
    uint64_t s;
    size_t i;

    if (root == NULL || id == NULL || proof == NULL) {
        return 0;
    }
    if (bp_leaf_hash(id, balance, h) != BP_OK) {
        return 0;
    }

    if (proof->has_group) {
        int member = 0;
        if (proof->group_leaf_hashes == NULL) {
            return 0;
        }
        /* Asserted group sum must cover the known balance; format v1
         * groups are 16..31 unique leaves (2026-12-17 correction). */
        if (proof->group_sum < balance || proof->group_count < BP_K_ANONYMITY
            || proof->group_count > 2 * BP_K_ANONYMITY - 1) {
            return 0;
        }
        for (i = 0; i < proof->group_count; i++) {
            size_t j;
            for (j = i + 1; j < proof->group_count; j++) {
                if (memcmp(proof->group_leaf_hashes[i],
                           proof->group_leaf_hashes[j], BP_HASH_LEN) == 0) {
                    return 0;
                }
            }
        }
        for (i = 0; i < proof->group_count; i++) {
            if (memcmp(proof->group_leaf_hashes[i], h, BP_HASH_LEN) == 0) {
                member = 1;
                break;
            }
        }
        if (!member) {
            return 0;
        }
        /* bp_group_root enforces the >=16 floor, as in Python. */
        if (bp_group_root((const uint8_t *)proof->group_leaf_hashes,
                          proof->group_count, proof->group_sum,
                          h) != BP_OK) {
            return 0;
        }
        s = proof->group_sum;
    } else {
        /* Plain proof must not carry a group part (Python:
         * group_sum present without group hashes is malformed). */
        if (proof->group_leaf_hashes != NULL || proof->group_count != 0
            || proof->group_sum != 0) {
            return 0;
        }
        s = balance;
    }

    if (proof->main_proof_len > 0 && proof->main_proof == NULL) {
        return 0;
    }
    for (i = 0; i < proof->main_proof_len; i++) {
        const bp_proof_entry *entry = &proof->main_proof[i];
        uint8_t next[BP_HASH_LEN];
        bp_status status;
        if (entry->promoted) {
            continue; /* hash and sum unchanged */
        }
        if (entry->direction == 'R') {
            status = bp_node_hash(h, s, entry->sibling_hash,
                                  entry->sibling_sum, next);
        } else if (entry->direction == 'L') {
            status = bp_node_hash(entry->sibling_hash,
                                  entry->sibling_sum, h, s, next);
        } else {
            return 0;
        }
        if (status != BP_OK) { /* includes u64 sum overflow */
            return 0;
        }
        memcpy(h, next, BP_HASH_LEN);
        s += entry->sibling_sum; /* overflow already rejected */
    }
    return memcmp(h, root, BP_HASH_LEN) == 0 && s == total;
}
