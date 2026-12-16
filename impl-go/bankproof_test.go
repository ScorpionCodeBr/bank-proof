package bankproof

import (
	"encoding/hex"
	"encoding/json"
	"os"
	"reflect"
	"testing"
)

type vecProof struct {
	Ref   string `json:"ref"`
	Proof *Proof `json:"proof"`
}

type vecCase struct {
	Name            string     `json:"name"`
	SaltHex         string     `json:"salt_hex"`
	Accounts        []Account  `json:"accounts"`
	RootHex         string     `json:"root_hex"`
	Total           uint64     `json:"total"`
	Grouped         bool       `json:"grouped"`
	KAnonymity      int        `json:"k_anonymity"`
	PrivacyFloorMet bool       `json:"privacy_floor_met"`
	Proofs          []vecProof `json:"proofs"`
}

type vecTamper struct {
	Label        string `json:"label"`
	RootHex      string `json:"root_hex"`
	Total        uint64 `json:"total"`
	AccountIDHex string `json:"account_id_hex"`
	Balance      uint64 `json:"balance"`
	Proof        *Proof `json:"proof"`
}

type vecDoc struct {
	Cases   []vecCase   `json:"cases"`
	Tampers []vecTamper `json:"tampers"`
}

func loadVectors(t *testing.T) vecDoc {
	t.Helper()
	raw, err := os.ReadFile("vectors.json")
	if err != nil {
		t.Fatal(err)
	}
	var doc vecDoc
	if err := json.Unmarshal(raw, &doc); err != nil {
		t.Fatal(err)
	}
	return doc
}

// TestVectorsCrossCheck is the round-285 cross-check: every
// Python-generated case must rebuild to the same root/total in Go,
// generate byte-identical proofs, and verify; every tamper must
// fail.
func TestVectorsCrossCheck(t *testing.T) {
	doc := loadVectors(t)
	if len(doc.Cases) != 16 || len(doc.Tampers) != 8 {
		t.Fatalf("vectors: %d cases, %d tampers; want 16/8",
			len(doc.Cases), len(doc.Tampers))
	}
	checks := 0
	for _, c := range doc.Cases {
		salt, err := hex.DecodeString(c.SaltHex)
		if err != nil {
			t.Fatal(err)
		}
		tree, err := BuildTree(c.Accounts, salt)
		if err != nil {
			t.Fatalf("%s: %v", c.Name, err)
		}
		if tree.RootHex() != c.RootHex || tree.Total != c.Total ||
			tree.Grouped != c.Grouped ||
			tree.KAnonymity != c.KAnonymity ||
			tree.PrivacyFloorMet != c.PrivacyFloorMet {
			t.Errorf("%s: root/total/grouped/k/floor mismatch: %s %d %v %d %v",
				c.Name, tree.RootHex(), tree.Total, tree.Grouped,
				tree.KAnonymity, tree.PrivacyFloorMet)
		}
		checks++
		balances := make(map[string]uint64)
		for _, a := range c.Accounts {
			balances[a.Ref] = a.Balance
		}
		for _, vp := range c.Proofs {
			proof, ok := tree.InclusionProof(vp.Ref)
			if !ok {
				t.Fatalf("%s/%s: no proof", c.Name, vp.Ref)
			}
			if !reflect.DeepEqual(proof, vp.Proof) {
				t.Errorf("%s/%s: generated proof differs from Python",
					c.Name, vp.Ref)
			}
			id, err := DeriveAccountID(vp.Ref, salt)
			if err != nil {
				t.Fatal(err)
			}
			if !VerifyInclusion(c.RootHex, c.Total, id,
				balances[vp.Ref], vp.Proof) {
				t.Errorf("%s/%s: Python proof does not verify in Go",
					c.Name, vp.Ref)
			}
			if !VerifyInclusion(tree.RootHex(), tree.Total, id,
				balances[vp.Ref], proof) {
				t.Errorf("%s/%s: Go proof does not verify",
					c.Name, vp.Ref)
			}
			checks += 3
		}
	}
	for _, tamper := range doc.Tampers {
		raw, err := hex.DecodeString(tamper.AccountIDHex)
		if err != nil || len(raw) != 16 {
			t.Fatalf("%s: bad account id", tamper.Label)
		}
		var id [16]byte
		copy(id[:], raw)
		if VerifyInclusion(tamper.RootHex, tamper.Total, id,
			tamper.Balance, tamper.Proof) {
			t.Errorf("tamper %q verified; must fail", tamper.Label)
		}
		checks++
	}
	t.Logf("impl-go: %d cross-checks passed", checks)
}

func TestFailClosed(t *testing.T) {
	salt := make([]byte, 32)
	if _, err := BuildTree([]Account{{"a", 1}, {"a", 2}}, salt); err == nil {
		t.Error("duplicate ref accepted")
	}
	if _, err := BuildTree([]Account{{"a", ^uint64(0)}, {"b", 1}}, salt); err == nil {
		t.Error("overflowing total accepted")
	}
	if _, err := BuildTree([]Account{{"a", 1}}, make([]byte, 31)); err == nil {
		t.Error("short salt accepted")
	}
	if _, err := DeriveAccountID("a", nil); err == nil {
		t.Error("missing salt accepted")
	}
	tree, err := BuildTree([]Account{{"a", 100}}, salt)
	if err != nil {
		t.Fatal(err)
	}
	if _, ok := tree.InclusionProof("unknown"); ok {
		t.Error("proof for unknown ref")
	}
	id, _ := DeriveAccountID("a", salt)
	if VerifyInclusion("not-hex", 100, id, 100, &Proof{}) {
		t.Error("malformed root verified")
	}
	if VerifyInclusion(tree.RootHex(), tree.Total, id, 100, nil) {
		t.Error("nil proof verified")
	}
}
