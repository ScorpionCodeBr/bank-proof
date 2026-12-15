#!/usr/bin/env bash
# sync-check.sh — synchronisation lock between paper/paper.md and paper/paper.tex.
#
# Fails (exit 1) if the two manuscripts diverge on any synchronised point:
#   1. Merkle root and test count in Appendix A match the demo / test suite.
#   2. Forbidden phrases (old false claims) are absent.
#   3. "real-time" / "continuously" survive only in the allowlisted loci
#      (Pix/SPI settlement flow, §7.1; explicit negations).
#   4. Section titles appear in the same order in both files; appendices
#      A/B/C exist in both; statement count matches (5 in each).
#   5. Key synchronised strings ("It was removed, not deferred", the D12/D13
#      rule, the §5.4 verification table) are present in both.
#
# Usage: scripts/sync-check.sh  (from the repository root)
#   BP_PYTHON may point at a python with the package installed; otherwise
#   PYTHONPATH=src is used.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
MD="$ROOT/paper/paper.md"
TEX="$ROOT/paper/paper.tex"
README="$ROOT/README.md"
FAIL=0

say()  { printf '%s\n' "$*"; }
fail() { say "FAIL: $*"; FAIL=1; }
ok()   { say "ok: $*"; }

[ -f "$MD" ]   || { fail "paper/paper.md missing"; exit 1; }
[ -f "$TEX" ]  || { fail "paper/paper.tex missing"; exit 1; }

PY="${BP_PYTHON:-python3}"
export PYTHONPATH="$ROOT/src${PYTHONPATH:+:$PYTHONPATH}"

# --- 1. Demo root + test count (regenerated, never copied from memory) ---
# pytest may live outside the default sys.path (pip --user installs to
# ~/.local/lib/python3.x/site-packages); make it importable if present.
if ! "$PY" -c "import pytest" 2>/dev/null; then
  for _cand in "$HOME"/.local/lib/python3.*/site-packages; do
    [ -d "$_cand" ] && export PYTHONPATH="$_cand:$PYTHONPATH" && break
  done
fi
DEMO_OUT="$("$PY" -m bankproof.demo 2>/dev/null)"
ROOT_HEX="$(printf '%s' "$DEMO_OUT" | sed -n 's/^Merkle root: \([0-9a-f]*\)$/\1/p')"
[ -n "$ROOT_HEX" ] || { fail "could not run the demo (python: $PY)"; }
TEST_OUT="$("$PY" -m pytest "$ROOT/tests/" -q 2>/dev/null | tail -1)"
NTESTS="$(printf '%s' "$TEST_OUT" | sed -n 's/^\([0-9][0-9]*\) passed.*/\1/p')"
[ -n "$NTESTS" ] || { fail "could not run the test suite"; }

if [ -n "$ROOT_HEX" ]; then
  for f in "$MD" "$TEX" "$README"; do
    grep -q "$ROOT_HEX" "$f" || fail "root $ROOT_HEX missing from $f"
  done
  grep -q "d28d711a" "$MD" "$TEX" "$README" && fail "stale root d28d711a… still present"
  [ "$FAIL" = 0 ] && ok "demo root $ROOT_HEX in paper.md, paper.tex, README.md"
fi
if [ -n "$NTESTS" ]; then
  for f in "$MD" "$TEX"; do
    grep -q "$NTESTS tests passing" "$f" || fail "$NTESTS tests passing missing from $f"
  done
  grep -q "6 tests passing" "$MD" "$TEX" && fail "stale '6 tests passing' still present"
  grep -q "10 tests passing" "$MD" "$TEX" && fail "stale '10 tests passing' still present"
  ok "test count $NTESTS in paper.md and paper.tex"
fi

# --- 2. Forbidden phrases (old false claims) ---
for phrase in "we prove the core theorems" "building on Mathlib" \
              "real-time proof of bank solvency" "continuously verifiable" \
              "in something close to real time" "with no \`sorry\`" \
              "with no \\\\texttt{sorry}" "BankProofChallenge.lean" \
              "lean.yml" "check-sorry.sh"; do
  if grep -qiF "$phrase" "$MD" "$TEX"; then fail "forbidden phrase present: $phrase"; fi
done
[ "$FAIL" = 0 ] && ok "forbidden phrases absent (checked both files)"

# --- 3. "real-time" / "continuously": only allowlisted loci may remain ---
"$PY" - "$MD" "$TEX" <<'PYEOF'
import re, sys
# A line is allowed only if it matches one of these (flow, or an explicit negation).
ALLOW = [
    r"in real time, 24/7",                 # §7.1 SPI settlement (flow)
    r"not know, in real time",             # §7.1 stock ignorance (flow)
    r"receives a real-time position",      # §1 negation
    r"real-time positions",                # §8.1 table, Does-not-receive
    r"not a real-time proof",              # §8.1 alert (absence of a proof)
    r"is not real-time",                   # §7.5 stock negation
    r"drops .*real-time.* for the stock",  # §7.5
    r"keeps it only for the flow",         # §7.5
]
bad = 0
for path in sys.argv[1:]:
    for i, line in enumerate(open(path, encoding="utf-8"), 1):
        low = line.lower()
        if "continuously" in low:
            print(f"FAIL: {path}:{i}: 'continuously' survives: {line.strip()[:120]}")
            bad += 1
        if re.search(r"real[- ]time", low):
            if not any(re.search(a, low) for a in ALLOW):
                print(f"FAIL: {path}:{i}: unallowlisted 'real-time': {line.strip()[:120]}")
                bad += 1
sys.exit(1 if bad else 0)
PYEOF
[ $? -ne 0 ] && FAIL=1 || ok "'real-time'/'continuously' only in allowlisted loci"

# --- 4. Section order, appendices, statement counts ---
"$PY" - "$MD" "$TEX" <<'PYEOF'
import re, sys
md, tex = sys.argv[1], sys.argv[2]
md_text = open(md, encoding="utf-8").read()
tex_text = open(tex, encoding="utf-8").read()
def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()
md_secs = [norm(m.group(2)) for m in re.finditer(r"^## (\d+)\. (.+)$", md_text, re.M)]
tex_body = tex_text.split(r"\appendix")[0]
tex_secs = [norm(m.group(1)) for m in re.finditer(r"^\\section\{(.+?)\}", tex_body, re.M)]
bad = 0
if md_secs != tex_secs:
    print(f"FAIL: section titles differ:\n  md:  {md_secs}\n  tex: {tex_secs}")
    bad += 1
else:
    print(f"ok: {len(md_secs)} sections in the same order in both files")
# Appendices: "## Appendix X" in Markdown; sections after \appendix in LaTeX.
md_apps = re.findall(r"^## Appendix ([ABC])\.", md_text, re.M)
tex_apps = re.findall(r"^\\section\{", tex_text.split(r"\appendix")[1], re.M) if r"\appendix" in tex_text else []
if md_apps != ["A", "B", "C"] or len(tex_apps) != 3:
    print(f"FAIL: appendices md={md_apps} tex_sections_after_appendix={len(tex_apps)} (expected A/B/C and 3)")
    bad += 1
else:
    print("ok: Appendices A/B/C in both files")
md_th = len(re.findall(r"^\*\*Statement \d+ ", md_text, re.M))
tex_th = len(re.findall(r"\\begin\{statement\}", tex_text))
if md_th != tex_th or md_th != 5:
    print(f"FAIL: statement count md={md_th} tex={tex_th} (expected 5 each)"); bad += 1
else:
    print("ok: 5 statements in each file")
for name, pat in [("Assumption 1", r"No collision on the values that occur"),
                  ("Definition 4", r"Inclusion proof"),
                  ("verification table", r"how each statement is checked")]:
    if not (re.search(pat, md_text) and re.search(pat, tex_text)):
        print(f"FAIL: {name} missing from one file"); bad += 1
sys.exit(1 if bad else 0)
PYEOF
[ $? -ne 0 ] && FAIL=1

# --- 5. Key synchronised strings ---
for s in "It was removed, not deferred" "Supervision precedence (D12/D13, decided)" \
         "7c65ce54" "hardened Python verifier" ; do
  grep -qF "$s" "$MD" || fail "missing from paper.md: $s"
  grep -qF "$s" "$TEX" || fail "missing from paper.tex: $s"
done
# Precedence: literal in Markdown, LaTeX math in .tex.
grep -qF "MISSING > DISPUTED > FAIL > INCOMPLETE > STALE > BUFFER_BREACH > PASS" "$MD" \
  || fail "precedence string missing from paper.md"
grep -qF 'MISSING $>$ DISPUTED $>$ FAIL $>$ INCOMPLETE $>$ STALE $>$ BUFFER\_BREACH $>$ PASS' "$TEX" \
  || fail "precedence string missing from paper.tex"
[ "$FAIL" = 0 ] && ok "key synchronised strings present in both files"

if [ "$FAIL" = 0 ]; then say "sync-check: PASS"; exit 0; else say "sync-check: FAIL"; exit 1; fi
