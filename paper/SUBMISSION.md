# Submitting the BankProof paper to arXiv

Manuscript: `paper.tex` (LaTeX source — submit this, not a compiled PDF) and
`paper.md` (readable Markdown mirror of the same text). Version 0.1, 6 December 2026.
Title: *BankProof: Publicly Verifiable Bank Accounting via Merkle Sum Trees and
Formal Invariants*. Author as written: "The BankProof Contributors".

> **Status: not yet submitted.** Read the open items in §5 before starting a
> submission. The two blocking decisions — a named corresponding author and
> the endorsement — can only be made by a real person; they are flagged, not
> decided, here.

## 1. Before you start

- [ ] **Decide the corresponding author** (see §5.1). arXiv accounts and
      authorship are per-person, under a real name; a collective author name
      alone is not a substitute for a named submitting author.
- [ ] **Create an ORCID iD** for the submitting author (recommended by arXiv;
      it disambiguates the author across Google Scholar, Semantic Scholar, and
      any later journal submission) and link it to the arXiv account.
- [ ] **Read the manuscript once more for scope.** arXiv is a moderated
      distribution service, not a peer-reviewed journal. Moderators screen for
      scope, scholarly relevance, and policy compliance; a first-time
      submission is more likely to be held for human review, so allow one to
      two weeks of buffer before any external deadline.
- [ ] **Check the current arXiv help pages before relying on any detail here.**
      arXiv's endorsement and submission rules have changed several times in
      2025–2026. The summary below was checked on 6 December 2026 against
      arXiv's own help text and independent 2026 guides; re-check
      `arxiv.org/help/endorsement` and `arxiv.org/help/submit` at submission time.

## 2. Account and endorsement

1. **Register** at https://arxiv.org/user/register — one account per person,
   under your real name, with an email address you will keep. Add an
   institutional (academic/research) email if you have one.
2. **Endorsement.** arXiv requires endorsement before a first submission to a
   category (an "endorsement domain"). There are two paths:
   - *Automatic endorsement*: an institutional email on the account **and**
     authorship of a paper already accepted in the same endorsement domain.
     Since 21 January 2026, an institutional email alone no longer qualifies.
   - *Personal endorsement*: an established arXiv author in the same domain
     agrees to endorse you. Start the submission first — arXiv tells you at
     that point whether endorsement is required and emails you an endorsement
     request (with a code and link) to forward to the endorser. Good
     endorsers are people you know personally who work in the field, or
     authors of papers you cite; never mass-email strangers. At least one
     positive endorsement is required per endorsement domain. arXiv staff
     cannot endorse you or waive the requirement.
   - Endorsement is per domain, not per account: a returning author
     submitting to a *new* subject area for the first time is treated like a
     brand-new submitter for that area.
3. **If no endorser is available**, do not invent one. Alternatives that need
   no endorsement: Zenodo, OSF Preprints, Preprints.org, Research Square
   (each under its own rules). Posting there first does not prevent a later
   arXiv submission, but check the preprint server's licence against §4.

## 3. Submission steps (exact)

1. Go to https://arxiv.org/submit (logged in) and start a new submission.
2. **Primary category: `q-fin.RM` (Risk Management).** This is the best fit:
   the paper is about bank capital, liquidity, and solvency risk.
   Cross-list (if the system allows it for your account — see §2):
   `cs.CR` (Cryptography and Security — the Merkle sum-tree construction).
   A further cross-list to `econ.GN` (General Economics) is defensible for
   the money-creation / monetary-aggregates material, but keep the list
   short: one primary plus at most two cross-lists.
   - *Caution on `cs.*` as primary:* since 31 October 2025 the CS section
     has rejected review/survey and position papers unless already
     peer-reviewed. This paper is a design + theorems paper, not a survey,
     but do not make a CS category the primary — `q-fin.RM` avoids the
     issue entirely. (Verify this policy on arXiv's help pages at
     submission time; it is reported in independent 2026 guides, not in
     arXiv's endorsement documentation.)
3. **Upload files:** `paper.tex` only, plus any figures (there are none in
   v0.1 — the manuscript is text and tables only). arXiv compiles the LaTeX
   itself with pdfLaTeX. Do **not** upload a compiled PDF as the submission.
   The `.tex` uses only standard packages (`amsmath`, `amssymb`, `amsthm`,
   `booktabs`, `geometry`, `hyperref`, `lmodern`, `url`) and the inline
   `thebibliography` environment — no custom `.sty`, no BibTeX file, no
   external fonts — so it should compile on arXiv's TeX Live without extra
   files. Do not upload `paper.md` (it is the human-readable mirror, not
   part of the submission).
4. **Title / authors / abstract:** copy from `paper.tex` exactly. Author
   field: the named submitting author plus "The BankProof Contributors" as
   a collaboration/group author if arXiv's form allows it — see §5.1. Add
   the arXiv identifier back into `paper.tex` / `paper.md` (Appendix B) on
   the next revision after the paper is announced.
5. **Comments field (suggested):** `16 pages, 3 tables. Companion code and
   specification: https://github.com/ScorpionCodeBr/bank-proof` — adjust the
   page count to the compiled PDF arXiv produces.
6. **Licence (§4):** choose **CC BY 4.0**. The choice is irrevocable.
7. **Process the submission** (TeX compilation check, then "Submit").
   arXiv shows a preview PDF — check every table, the bibliography, and
   that all `\cite` / `\ref` resolved (no `[?]`).
8. **Moderation:** volunteer subject moderators screen the paper, typically
   within 1–2 business days. If held, arXiv emails the reason; respond
   factually and promptly.
9. **Announcement:** submissions made before 14:00 Eastern (US) on a weekday
   are normally announced the next weekday evening. Note the arXiv ID
   (format `YYMM.NNNNN`, e.g. `2612.xxxxx`) and update the manuscript,
   the repository README, and the Formal Papers / Formal Conjectures
   follow-up (see §6).

## 4. Licence choice — why CC BY 4.0

arXiv offers: the arXiv perpetual non-exclusive licence, CC BY, CC BY-SA,
CC BY-NC-SA, CC BY-NC-ND, and CC0. The choice is **irrevocable**, so it is
made here deliberately:

- **CC BY 4.0** is recommended. It matches the project's maximally-open
  stance (code MIT, documentation CC0), it requires only attribution, and
  it is a *permissive* licence — which matters for the follow-up goal:
  Google DeepMind's Formal Papers only formalises works under permissive
  licences (CC BY, CC0, MIT, Apache-2.0, public domain). CC BY qualifies;
  a CC BY-NC or CC BY-ND licence would not.
- CC0 would also qualify and is closer to the documentation licence, but
  CC BY keeps an attribution requirement, which is the norm for a research
  preprint and protects the contributors' credit.
- Do **not** choose the arXiv non-exclusive licence if formalisation in
  Formal Papers is a goal: it is more restrictive than the permissive
  licences above.

## 5. What is still missing before submission

### 5.1 Blocking — needs a human decision

1. **Named corresponding author.** The manuscript lists "The BankProof
   Contributors" as the author, deliberately — no personal name was
   invented. arXiv requires a real, named person as the submitting author
   (account, ORCID, affiliation, email). Decide who that is, what
   affiliation to list (if any), and whether to list additional named
   co-authors or keep the collective author line alongside the named
   submitter. This is the user's decision (or the decision of whoever
   volunteers as corresponding author); an agent must not pick a name.
2. **Endorser in `q-fin.RM`.** Unless the submitting author already has an
   accepted arXiv paper in that domain, a personal endorsement is needed
   (§2). Identify the endorser before submitting, or the submission will
   stall at the endorsement step.
3. **Generative-AI disclosure.** The manuscript was drafted with AI
   assistance under human direction. Check arXiv's current policy on
   disclosing AI use at submission time and add whatever disclosure it
   requires — the requirement has been evolving and is not stated here as
   settled fact.

### 5.2 Non-blocking — can be fixed in a v2

- The Lean formalisation (`formal/BankProofChallenge.lean`, Theorems 1–5)
  is a companion task in progress; the paper cites it as a challenge, not
  as completed work. If the proofs are completed before submission, add a
  sentence to §5.4 and Appendix B.
- The v0.1 prototype implements a simplified Merkle root (root hash over
  leaf hashes; total published alongside) rather than the fully
  sum-binding construction of Definition 3. The paper states this honestly
  (§5.3, Remark). Upgrading the prototype before submission would remove
  the need for the remark, but is not required for submission.
- No figures. One architecture diagram and one Merkle-tree diagram would
  help readability; they can be added in a revision (upload as PDF/PNG
  figures with the `.tex`).
- The October 2026 SGS figures (§7.3) will age. Before submitting, check
  whether a newer reference month has been released and update Table 1
  (the SGS codes are listed in the paper so the update is mechanical).
- Independent review: ask one accountant/auditor and one Lean
  formal-methods reader to check §§4–5 for errors before submitting. The
  theorems' proof sketches are sketches, not machine-checked proofs.

## 6. After arXiv: the two follow-ups this paper enables

1. **Google DeepMind Formal Papers** (https://github.com/google-deepmind/formal-papers):
   it only formalises *published* papers under permissive licences. Once
   the arXiv paper is announced, the BankProof theorems can be formalised
   as a paper formalisation: fork `formal-papers-2026`, scaffold a work
   package for the arXiv ID, follow `CONTRIBUTING.md` (Google CLA, no
   `sorry`, `formalization.yaml`), and open a PR. The paper's CC BY 4.0
   licence is what makes this possible.
2. **Google DeepMind Formal Conjectures** (https://github.com/google-deepmind/formal-conjectures):
   it collects formalised statements of conjectures with a citable source.
   The BankProof theorems are *proved* statements (in sketch), not open
   conjectures, so they do not fit as open problems — but the Lean
   challenge file can be announced there (Zulip channel, Discussions) and
   the formalised statements can be contributed as solved/textbook
   material if the maintainers accept that category. Do not submit the
   theorems as open conjectures; that would misrepresent their status.

## 7. Checklist (copy to the submission day)

- [ ] Named corresponding author decided; ORCID created and linked
- [ ] Endorser in `q-fin.RM` identified (or automatic endorsement confirmed)
- [ ] `paper.tex` compiles locally / on arXiv preview with no `[?]` references
- [ ] Licence CC BY 4.0 selected (irrevocable — double-check)
- [ ] SGS figures in Table 1 are the latest available reference month
- [ ] AI-use disclosure added if arXiv currently requires it
- [ ] Submitted before 14:00 Eastern on a weekday; arXiv ID recorded
- [ ] arXiv ID added to `paper.tex`, `paper.md`, and the repository README
