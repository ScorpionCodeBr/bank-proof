// Package bankproof is the Go implementation of the BankProof
// canonical encoding v1 core (round 285): account-id derivation,
// leaf/node/group/empty hashes, Merkle-sum tree build (plain
// sub-floor mode and Stage 1 grouped mode), inclusion-proof
// generation and the standalone inclusion verifier. It mirrors
// src/bankproof/merkle.py and verify.py byte for byte and is
// cross-checked against Python-generated vectors (vectors.json).
//
// Honest scope: core encoding only. No snapshot verifier, no Basel
// ratios, no Ed25519, no transparency log — those remain Python/JS.
// Standard library only; synthetic data only; not audited.
package bankproof

import (
	"bytes"
	"crypto/sha256"
	"encoding/binary"
	"encoding/hex"
	"errors"
	"sort"
)

const (
	EncodingVersion = 1
	leafDomain      = 0
	nodeDomain      = 1
	groupDomain     = 2
	emptyDomain     = 4

	// KAnonymity is the Stage 1 group floor (groups of 16..31).
	KAnonymity = 16
)

var idDomainString = []byte("bankproof-id-v1")

func hash(parts ...[]byte) [32]byte {
	h := sha256.New()
	for _, p := range parts {
		h.Write(p)
	}
	var out [32]byte
	copy(out[:], h.Sum(nil))
	return out
}

func be32(v uint32) []byte {
	var b [4]byte
	binary.BigEndian.PutUint32(b[:], v)
	return b[:]
}

func be64(v uint64) []byte {
	var b [8]byte
	binary.BigEndian.PutUint64(b[:], v)
	return b[:]
}

// DeriveAccountID returns the canonical 16-byte account id: the
// first 16 bytes of SHA-256("bankproof-id-v1" || salt || ref).
func DeriveAccountID(ref string, salt []byte) ([16]byte, error) {
	var id [16]byte
	if len(salt) != 32 {
		return id, errors.New("snapshot salt must be exactly 32 bytes")
	}
	full := hash(idDomainString, salt, []byte(ref))
	copy(id[:], full[:16])
	return id, nil
}

func leafHash(id [16]byte, balance uint64) [32]byte {
	return hash(be32(leafDomain), id[:], be64(balance))
}

func nodeHash(left [32]byte, leftSum uint64, right [32]byte, rightSum uint64) ([32]byte, error) {
	if leftSum > ^uint64(0)-rightSum {
		return [32]byte{}, errors.New("node sum overflows u64")
	}
	// Python rejects left+right >= 2^64, i.e. a total of exactly
	// 2^64-1 is the maximum representable committed total; the
	// check above already rejects any wrap, and sums are u64.
	return hash(be32(nodeDomain), left[:], be64(leftSum), right[:], be64(rightSum)), nil
}

func groupRoot(leafHashes [][32]byte, groupSum uint64) ([32]byte, error) {
	if len(leafHashes) < KAnonymity {
		return [32]byte{}, errors.New("group below k-anonymity floor")
	}
	parts := [][]byte{be32(groupDomain), be32(uint32(len(leafHashes)))}
	for _, h := range leafHashes {
		hh := h
		parts = append(parts, hh[:])
	}
	parts = append(parts, be64(groupSum))
	return hash(parts...), nil
}

func emptyRoot() [32]byte {
	return hash(be32(emptyDomain), []byte("empty"))
}

// Account is one pseudonymous account ref and its balance in
// minor units (u64).
type Account struct {
	Ref     string `json:"ref"`
	Balance uint64 `json:"balance"`
}

type node struct {
	hash [32]byte
	sum  uint64
}

type leafEntry struct {
	id      [16]byte
	ref     string
	balance uint64
	hash    [32]byte
}

// Tree is a built Merkle-sum tree over liabilities.
type Tree struct {
	Root            [32]byte
	Total           uint64
	Grouped         bool
	KAnonymity      int
	PrivacyFloorMet bool

	ids        map[string][16]byte
	levels     [][]node
	groups     [][]leafEntry
	groupPos   map[string][2]int
	plainIndex map[string]int
}

// RootHex returns the root hash as lowercase hex.
func (t *Tree) RootHex() string { return hex.EncodeToString(t.Root[:]) }

func buildLevels(nodes []node) ([][]node, error) {
	if len(nodes) == 0 {
		return nil, nil
	}
	levels := [][]node{append([]node(nil), nodes...)}
	for len(levels[len(levels)-1]) > 1 {
		level := levels[len(levels)-1]
		var next []node
		for i := 0; i < len(level); i += 2 {
			if i+1 < len(level) {
				h, err := nodeHash(level[i].hash, level[i].sum, level[i+1].hash, level[i+1].sum)
				if err != nil {
					return nil, err
				}
				next = append(next, node{h, level[i].sum + level[i+1].sum})
			} else {
				next = append(next, level[i]) // odd node promoted
			}
		}
		levels = append(levels, next)
	}
	return levels, nil
}

func partitionGroups(n, size int) [][2]int {
	if n < size {
		return nil
	}
	var groups [][2]int
	start, remaining := 0, n
	for remaining > 0 {
		if remaining <= 2*size-1 {
			groups = append(groups, [2]int{start, remaining})
			break
		}
		groups = append(groups, [2]int{start, size})
		start += size
		remaining -= size
	}
	return groups
}

// BuildTree builds the tree over accounts under a 32-byte snapshot
// salt, mirroring MerkleSumTree in the Python reference. Duplicate
// refs or derived ids and any total that would overflow u64 are
// rejected fail-closed.
func BuildTree(accounts []Account, salt []byte) (*Tree, error) {
	if len(salt) != 32 {
		return nil, errors.New("snapshot salt must be exactly 32 bytes")
	}
	t := &Tree{
		ids:        make(map[string][16]byte),
		groupPos:   make(map[string][2]int),
		plainIndex: make(map[string]int),
	}
	seenIDs := make(map[[16]byte]bool)
	var entries []leafEntry
	var total uint64
	for _, a := range accounts {
		if _, dup := t.ids[a.Ref]; dup {
			return nil, errors.New("duplicate account ref")
		}
		id, err := DeriveAccountID(a.Ref, salt)
		if err != nil {
			return nil, err
		}
		if seenIDs[id] {
			return nil, errors.New("duplicate account id")
		}
		seenIDs[id] = true
		t.ids[a.Ref] = id
		if a.Balance > ^uint64(0)-total {
			return nil, errors.New("total overflows u64")
		}
		total += a.Balance
		entries = append(entries, leafEntry{id, a.Ref, a.Balance, leafHash(id, a.Balance)})
	}
	// Canonical leaf order: sorted by (id, ref).
	sort.Slice(entries, func(i, j int) bool {
		if c := bytes.Compare(entries[i].id[:], entries[j].id[:]); c != 0 {
			return c < 0
		}
		return entries[i].ref < entries[j].ref
	})

	if len(entries) == 0 {
		t.Root = emptyRoot()
		t.Total = 0
		t.KAnonymity = 0
		return t, nil
	}
	if len(entries) < KAnonymity {
		nodes := make([]node, len(entries))
		for i, e := range entries {
			nodes[i] = node{e.hash, e.balance}
			t.plainIndex[e.ref] = i
		}
		levels, err := buildLevels(nodes)
		if err != nil {
			return nil, err
		}
		t.levels = levels
		root := levels[len(levels)-1][0]
		t.Root, t.Total = root.hash, root.sum
		t.KAnonymity = len(entries)
		return t, nil
	}
	// Stage 1: permute by H(salt || id), then group 16..31.
	permuted := append([]leafEntry(nil), entries...)
	sort.Slice(permuted, func(i, j int) bool {
		hi := hash(salt, permuted[i].id[:])
		hj := hash(salt, permuted[j].id[:])
		if c := bytes.Compare(hi[:], hj[:]); c != 0 {
			return c < 0
		}
		return bytes.Compare(permuted[i].id[:], permuted[j].id[:]) < 0
	})
	var groupNodes []node
	for _, g := range partitionGroups(len(permuted), KAnonymity) {
		group := permuted[g[0] : g[0]+g[1]]
		gidx := len(t.groups)
		hashes := make([][32]byte, len(group))
		var groupSum uint64
		for pos, e := range group {
			t.groupPos[e.ref] = [2]int{gidx, pos}
			hashes[pos] = e.hash
			groupSum += e.balance // total already checked for overflow
		}
		root, err := groupRoot(hashes, groupSum)
		if err != nil {
			return nil, err
		}
		t.groups = append(t.groups, append([]leafEntry(nil), group...))
		groupNodes = append(groupNodes, node{root, groupSum})
	}
	levels, err := buildLevels(groupNodes)
	if err != nil {
		return nil, err
	}
	t.levels = levels
	root := levels[len(levels)-1][0]
	t.Root, t.Total = root.hash, root.sum
	t.Grouped = true
	t.KAnonymity = KAnonymity
	t.PrivacyFloorMet = true
	return t, nil
}

// ProofEntry is one main-proof level; a nil entry in Proof.Main is
// a promoted level (no sibling).
type ProofEntry struct {
	Direction  string `json:"direction"`
	SiblingHex string `json:"sibling_hex"`
	SiblingSum uint64 `json:"sibling_sum"`
}

// Proof is the two-part inclusion proof. In sub-floor plain mode
// GroupLeafHashes and GroupSum are nil.
type Proof struct {
	GroupLeafHashes []string      `json:"group_leaf_hashes"`
	GroupSum        *uint64       `json:"group_sum"`
	Main            []*ProofEntry `json:"main_proof"`
}

func (t *Tree) proofForIndex(idx int) []*ProofEntry {
	var proof []*ProofEntry
	for _, level := range t.levels[:len(t.levels)-1] {
		sibling := idx ^ 1
		if sibling < len(level) {
			direction := "L"
			if idx%2 == 0 {
				direction = "R"
			}
			proof = append(proof, &ProofEntry{
				Direction:  direction,
				SiblingHex: hex.EncodeToString(level[sibling].hash[:]),
				SiblingSum: level[sibling].sum,
			})
		} else {
			proof = append(proof, nil)
		}
		idx /= 2
	}
	if proof == nil {
		proof = []*ProofEntry{}
	}
	return proof
}

// InclusionProof returns the proof for ref, or ok=false for an
// unknown ref.
func (t *Tree) InclusionProof(ref string) (*Proof, bool) {
	if _, ok := t.ids[ref]; !ok {
		return nil, false
	}
	if t.Grouped {
		gidx := t.groupPos[ref][0]
		group := t.groups[gidx]
		hashes := make([]string, len(group))
		var groupSum uint64
		for i, e := range group {
			hashes[i] = hex.EncodeToString(e.hash[:])
			groupSum += e.balance
		}
		return &Proof{GroupLeafHashes: hashes, GroupSum: &groupSum,
			Main: t.proofForIndex(gidx)}, true
	}
	if len(t.levels) == 0 {
		return nil, false
	}
	return &Proof{Main: t.proofForIndex(t.plainIndex[ref])}, true
}

func isHex(s string, n int) bool {
	if len(s) != n {
		return false
	}
	_, err := hex.DecodeString(s)
	return err == nil
}

// VerifyInclusion is the standalone verifier mirroring verify.py:
// true iff (id, balance) + proof recompute (rootHex, total).
// Malformed input returns false, never panics.
func VerifyInclusion(rootHex string, total uint64, id [16]byte, balance uint64, proof *Proof) bool {
	if proof == nil || !isHex(rootHex, 64) {
		return false
	}
	h := leafHash(id, balance)
	var s uint64
	if proof.GroupLeafHashes != nil {
		if proof.GroupSum == nil {
			return false
		}
		// Asserted group sum must cover the known balance; format v1
		// groups are 16..31 unique leaves (2026-12-17 correction).
		if *proof.GroupSum < balance || len(proof.GroupLeafHashes) < 16 ||
			len(proof.GroupLeafHashes) > 31 {
			return false
		}
		seen := map[string]bool{}
		for _, x := range proof.GroupLeafHashes {
			if seen[lowerHex(x)] {
				return false
			}
			seen[lowerHex(x)] = true
		}
		var leafHashes [][32]byte
		found := false
		for _, hexHash := range proof.GroupLeafHashes {
			if !isHex(hexHash, 64) {
				return false
			}
			raw, _ := hex.DecodeString(hexHash)
			var lh [32]byte
			copy(lh[:], raw)
			if lh == h {
				found = true
			}
			leafHashes = append(leafHashes, lh)
		}
		if !found {
			return false
		}
		root, err := groupRoot(leafHashes, *proof.GroupSum)
		if err != nil {
			return false
		}
		h = root
		s = *proof.GroupSum
	} else {
		if proof.GroupSum != nil {
			return false
		}
		s = balance
	}
	for _, entry := range proof.Main {
		if entry == nil {
			continue // promoted level
		}
		if !isHex(entry.SiblingHex, 64) {
			return false
		}
		raw, _ := hex.DecodeString(entry.SiblingHex)
		var sh [32]byte
		copy(sh[:], raw)
		var err error
		switch entry.Direction {
		case "R": // sibling on the right: we are the left child
			h, err = nodeHash(h, s, sh, entry.SiblingSum)
		case "L":
			h, err = nodeHash(sh, entry.SiblingSum, h, s)
		default:
			return false
		}
		if err != nil {
			return false
		}
		s += entry.SiblingSum
	}
	return hex.EncodeToString(h[:]) == lowerHex(rootHex) && s == total
}

func lowerHex(s string) string {
	b := []byte(s)
	for i, c := range b {
		if c >= 'A' && c <= 'F' {
			b[i] = c + ('a' - 'A')
		}
	}
	return string(b)
}
