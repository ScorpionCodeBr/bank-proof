# Call for contributors — BankProof needs you

**A bank should be able to prove, every day, in public, that its
numbers add up. Today it cannot — not because the maths is hard,
but because nobody has built the proof. Help us build it.**

## The problem, in 60 seconds

Fractional-reserve banking is lawful everywhere. Banks create
most of the money we use — when a bank makes a loan, it creates
a matching deposit (Bank of England, McLeay, Radia & Thomas,
2014). That is normal. What is not normal is that solvency is
asserted in a quarterly PDF and checked by sampling, behind
closed doors — while history shows banks failing and committing
accounting fraud: Lehman Brothers removed ~US$ 50 billion from
its balance sheet at quarter-end with "Repo 105" (Valukas
Report, 2010); Silicon Valley Bank disclosed US$ 15.2 billion
of unrealised losses — 95% of its equity — in a footnote, and
failed within days of the market noticing (Federal Reserve,
2023). Bitcoin, pseudonymous as it is, proves its total supply
in public. A bank should be able to do at least that much for
its liabilities.

**BankProof is the tool to make that claim checkable:**
formal invariants (in the spirit of Lean), Basel III ratios
computed daily from the same data, liabilities proven by a
Merkle sum tree, assets anchored by signed attestations —
published in real time, re-runnable by anyone.

Read the evidence first: [`docs/09-theoretical-foundations.md`](docs/09-theoretical-foundations.md).
It cites real authors and documents, and it states honestly
what the system *cannot* prove.

## Who we need — four professions, one table

| You are | We need from you | Start here |
|---|---|---|
| **Accountant / auditor** | Define what "adds up" means, precisely. Correct our Basel mapping, our valuation rules, our attestation design. Tell us where a bank could still hide. | `docs/03-basel-iii-mapping.md`, `docs/05-proof-of-assets.md` |
| **Mathematician / formal-methods** | Turn the invariants into machine-checked proofs. Complete the Lean sketch; prove that a valid proof object implies the ratios. | `formal/BankProof.lean`, `docs/02-formal-model.md` |
| **Bank engineer / supervisor** | Tell us what data can actually be attested, and how often, without breaking the bank. What does your core banking system really export? What would your regulator accept? | `docs/06-architecture.md`, `docs/11-cybersecurity.md` |
| **Economist / central banker** | Challenge the money-creation and Pix/M1–M4 analysis. Is our stock/flow account right? What should a real-time M1 look like? | `docs/10-pix-and-money-aggregates-brazil.md` |
| **Security engineer** | Attack the proof system itself. Steal the key (in a test), break the chain, poison the ingestion. Then tell us how to stop it. | `docs/07-threat-model-and-limits.md`, `docs/11-cybersecurity.md` |
| **Developer** | Second implementation (Rust/Go), dashboard, verifier UX. Make a depositor able to check her own inclusion proof in 30 seconds. | `src/bankproof/`, `ROADMAP.md` |
| **Translator / communicator** | The spec must be readable in PT-BR, ES, FR — and by a depositor who never studied accounting. | `README.pt-BR.md`, `docs/08-glossary.md` |

No one is expected to know all four fields. Bring yours.

## What to do in your first week

1. **Read the vision and the threat model** (`docs/01`, `docs/07`).
   If you disagree with a limit we state, open an issue — with a
   source. Disagreement with evidence is the most valuable
   contribution there is.
2. **Pick one "good first" task** (issues labelled `good-first`):
   correct a Basel figure with a BIS citation; add a test for an
   edge case; translate one doc; challenge one assumption.
3. **Do not bring real data.** Synthetic data only, clearly
   labelled. Never paste real customer, account, or
   bank-internal data — not even "anonymised".

## What we promise contributors

- **Honesty about limits.** We will not claim the system proves
  what it cannot prove. If a claim is too strong, we weaken the
  claim.
- **Credit in public.** Contributions are recorded; the
  specification is CC0, the code MIT — nobody owns the proof.
- **A real pilot, not a perpetual paper.** The roadmap ends in a
  cooperative bank publishing daily proofs. Your work is aimed
  at that, not at a shelf.

## What we will not do

- Abolish fractional reserve, issue a currency, hold customer
  funds, or replace auditors, supervisors, or the law.
- Publish any individual depositor's data, ever.
- Present a synthetic demo as evidence about a real bank.

## Join

Open an issue, or a pull request — one idea each, with a source.
Questions welcome in issues; the maintainers answer in public
so the next person learns too.

*BankProof — a world banking system that is more solid, credible
and auditable in real time. Starting now, in the open.*
