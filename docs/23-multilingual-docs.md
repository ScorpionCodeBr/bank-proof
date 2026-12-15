# Multilingual documentation — scope, glossary, parity rules

Round 282 (2026-12-15) closed the ROADMAP v1.0 item "Multilingual
docs (PT-BR, ES, FR at minimum)". This document records what that
means, what it does not mean, and the rules that keep the
translations honest. It is itself written in English, the canonical
language (see below).

## Scope: what is translated, what is not

Translated, as of round 282:

| Language | File | Coverage |
|---|---|---|
| English (canonical) | `README.md` | Full project overview |
| Português (Brasil) | `README.pt-BR.md` | Same substance as the English README |
| Español | `README.es.md` | Same substance as the English README |
| Français | `README.fr.md` | Same substance as the English README |

Not translated: the technical documents in `docs/01`–`docs/22`, the
specification in `spec/`, the research log in `docs/research/`, and
the code. Those remain **English-canonical**: English is the
authoritative text, and where a translation and the English text
conflict, **English wins** and the translation is the bug. Each
translated README states this in its own language.

Honest limit: translating the full technical documentation is
ongoing, community-paced work, not a finished state. A reader who
needs the normative detail (invariant definitions, format rules,
threat model) must currently read English or rely on a translation
they trust. This limit is recorded here rather than hidden behind a
claim of full multilingual coverage.

## Parity rules

These rules are enforced mechanically where they can be, by
`tests/test_multilingual_docs.py`:

1. **The honest limit appears in every language.** Every README
   states, in its own language, that only Invariant 8 (the
   Merkle-sum commitment) binds an adversarial reporter and only
   over the liability list supplied; that Invariants 1–7 recheck the
   reporter's own arithmetic; that the asset side is attestation by
   named signatories, not proof; and that a bank that lies at input,
   omits unchecked accounts, or rewrites an unarchived history can
   still publish a PASS. A translation that softens or drops this
   paragraph fails the test suite.
2. **Not a bank, not a guarantee — in every language.** Every README
   states that BankProof is not a bank and not a guarantee that any
   bank is solvent.
3. **Numbers match or are omitted.** A status figure (for example a
   test count) stated in more than one README must be identical in
   all of them; the test suite extracts stated test counts and
   requires equality. A stale number in one language is worse than
   no number: when in doubt, omit rather than carry a figure that
   may have moved.
4. **Emulated stays labelled emulated.** The v0.3 pilot and the
   v1.0 supervisor / cross-bank / M1-proxy forms are described as
   emulated in every language, with real institutions and real
   supervisor acceptance named as deployment limits. No translation
   may upgrade an emulated form into a real deployment.
5. **Licences stated identically.** Code under the MIT Licence
   (`LICENSE`); documentation under CC0 unless a file says
   otherwise — in every language.
6. **Every README links to the other three.** The language switcher
   is part of parity, checked by the tests.

## Maintenance rule

When the English README changes substance (status, limits, numbers,
licence), the same change is made to the PT-BR, ES and FR READMEs in
the same commit, or the affected figure is removed from the
translations until it can be updated. New languages are welcome on
the same terms: full honest-limit paragraph, not-a-bank /
not-a-guarantee statements, switcher links in all READMEs, and the
new file added to `tests/test_multilingual_docs.py` in the same
change. Partial translations that omit the honest limit are not
merged.

## Glossary

Key terms, fixed across languages so the same concept keeps the same
name. Where a language has an established regulatory term, that term
is used; the English term is kept in parentheses on first use in the
translated READMEs where ambiguity is possible (CET1, LCR, NSFR are
kept untranslated everywhere, as in regulatory practice).

| English | Português (Brasil) | Español | Français |
|---|---|---|---|
| proof object | objeto de prova | objeto de prueba | objet de preuve |
| liabilities | passivos | pasivos | passifs |
| assets | ativos | activos | actifs |
| equity | patrimônio | patrimonio | fonds propres |
| balance sheet | balanço | balance | bilan |
| Merkle sum tree | árvore de soma de Merkle | árbol de suma de Merkle | arbre de somme de Merkle |
| cryptographic commitment | compromisso criptográfico | compromiso criptográfico | engagement cryptographique |
| inclusion proof | prova de inclusão | prueba de inclusión | preuve d'inclusion |
| attestation | atestação | atestación | attestation |
| signatory | signatário | firmante | signataire |
| invariant | invariante | invariante | invariant |
| solvency | solvência | solvencia | solvabilité |
| fractional reserve | reserva fracionária | reserva fraccionaria | réserve fractionnaire |
| risk-weighted assets (RWA) | ativos ponderados pelo risco | activos ponderados por riesgo | actifs pondérés par le risque |
| leverage ratio | razão de alavancagem | razón de apalancamiento | ratio de levier |
| supervisor | supervisor | supervisor | superviseur |
| central bank | banco central | banco central | banque centrale |
| reserve requirement | compulsório | encaje | réserves obligatoires |
| deposit guarantee fund | fundo garantidor de depósitos | fondo de garantía de depósitos | fonds de garantie des dépôts |
| deposit insurance | seguro de depósitos | seguro de depósitos | assurance des dépôts |
| depositor | depositante | depositante | déposant |
| demand deposits | depósitos à vista | depósitos a la vista | dépôts à vue |
| money aggregates (M1–M4) | agregados monetários (M1–M4) | agregados monetarios (M1–M4) | agrégats monétaires (M1–M4) |
| insurer / reinsurer | seguradora / resseguradora | aseguradora / reaseguradora | assureur / réassureur |
| underwriting | subscrição de risco | suscripción de riesgos | souscription |
| verdict (PASS/FAIL) | veredito (PASS/FAIL) | veredicto (PASS/FAIL) | verdict (PASS/FAIL) |
| emulated pilot | piloto emulado | piloto emulado | pilote émulé |
| deployment limit | limite de implantação | límite de despliegue | limite de déploiement |
| honest limit | limite honesto | límite honesto | limite honnête |
| canonical text | texto canônico | texto canónico | texte canonique |

Terms deliberately not translated anywhere: BankProof, Invariant 8
numbering, CET1, LCR, NSFR, PASS/FAIL verdicts, Merkle, Basel
(Basileia / Basilea / Bâle in prose, per local usage).
