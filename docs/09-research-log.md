# 09 — Research log: the December 2026 passes (moved from docs/09-theoretical-foundations.md)

> **Origin and preservation rule (9 December 2026 — council phase 2, R12, item 13).** This file holds, verbatim and unsummarised, the research-round pass sections that were removed from `docs/09-theoretical-foundations.md` when that document was split into a normative document and a research log. Nothing was summarised away: each pass keeps its date, its sources and its hash references as written. Section numbers are preserved (§9.5.10–§9.5.38, §9.8.6–§9.8.34), so cross-references from `docs/09` (§9.5.9) and from the round logs in `docs/research/` still resolve — here. The normative document keeps its name and its normative content, and points here.

## Index of moved passes

| Section | Research round | Date | Pass |
|---|---|---|---|
| §9.5.10 | round 16 | 7 December 2026 | Second pass — the month after the hack |
| §9.5.11 | round 25 | 7 December 2026 | Third pass — the own-token question answered by the primary source |
| §9.5.12 | round 33 | 8 December 2026 | Fourth pass — the December snapshot lands, and the regulator's rule gets corrected |
| §9.5.13 | round 43 | 8 December 2026 | Fifth pass — the regulator's rule read in the primary text, and the December snapshot verified live |
| §9.5.14 | round 53 | 9 December 2026 | Sixth pass — the refresh that did not come, and the scope that shrank |
| §9.5.15 | round 63 | 9 December 2026 | Seventh pass — the snapshot that moved, and the scope that came back |
| §9.5.16 | round 73 | 9 December 2026 | Eighth pass — the figure that reconciled, and the announcement that froze a third value |
| §9.5.17 | round 84 | 10 December 2026 | Ninth pass — the migration that outran the snapshot, and the daily snapshot that moved |
| §9.5.18 | round 94 | 10 December 2026 | Tenth pass — the custody details arrive, the report number is corrected, and the headline disagrees with the page |
| §9.5.19 | round 104 | 11 December 2026 | Eleventh pass — the daily snapshot moves, the empty page locks, and fifty months prove persistence, not solvency |
| §9.5.20 | round 114 | 11 December 2026 | Twelfth pass — the coins move, the proof page does not, and the 43rd report was there all along |
| §9.5.21 | round 124 | 12 December 2026 | Thirteenth pass — the destinations were announced, one key was exposed anyway, and 604,431 BTC moved in a week |
| §9.5.22 | round 134 | 12 December 2026 | Fourteenth pass — the batch is declared complete, the pronoun is not verifiable, and only part of the coins reappear in the old lists |
| §9.5.23 | round 144 | 12 December 2026 | Fifteenth pass — an independent on-chain check fills part of the manifest gap, and the tracker drifts down |
| §9.5.24 | round 154 | 13 December 2026 | Sixteenth pass — the destination set is named by a reporter, one fifth lands off-list, and a same-day source misses the sweep |
| §9.5.25 | round 164 | 13 December 2026 | Seventeenth pass — the flow sign flips in six hours, and open interest joins the reserve table |
| §9.5.26 | round 174 | 13 December 2026 | Eighteenth pass — in-transit coins counted, pledged coins unanswered, and the tracker drifts again |
| §9.5.27 | round 184 | 13 December 2026 | Nineteenth pass — the surplus is smaller than the drift at the old lists, and a new source reads 100.15% as full-reserve normal |
| §9.5.28 | round 194 | 13 December 2026 | Twentieth pass — a four-year-old proof still speaks in the present tense, and a collector that keeps corrections |
| §9.5.29 | round 204 | 14 December 2026 | Twenty-first pass — balances without ratios, a column that went blank, and the tracker drifted again |
| §9.5.30 | round 214 | 14 December 2026 | Twenty-second pass — the blank column returns at the same value, and the proof's layer must be named |
| §9.5.31 | round 224 | 14 December 2026 | Twenty-third pass — an unweighted average of ratios, a proof one day from stale, and two trackers US$ 5.5bn apart |
| §9.5.32 | round 234 | 14 December 2026 | Twenty-fourth pass — an attribution floor jumps 245%, a mixed-vintage comparison table, and the tracker drifts up |
| §9.5.33 | round 244 | 15 December 2026 | Twenty-fifth pass — 15 of 21 publish, 4 name an auditor, and a monitor that withholds the ratio |
| §9.5.34 | round 254 | 15 December 2026 | Twenty-sixth pass — a comment letter asks for the denominator, a trust page consolidates, and supply is a definition |
| §9.5.35 | round 290 | 16 December 2026 | Twenty-seventh pass — the buffer reprices between snapshots, a 51-exchange census, and the supervisor sees weekly what the public sees monthly |
| §9.5.36 | round 300 | 16 December 2026 | Twenty-eighth pass — two ratios in one report, agreed procedures with no assurance, and no addresses to match the coins that moved |
| §9.5.37 | round 310 | 16 December 2026 | Twenty-ninth pass — the supervisor gets daily proofs, the public gets none by right, and a 411% ratio with no amounts |
| §9.5.38 | round 320 | 16 December 2026 | Thirtieth pass — a court-ordered first proof nets credit out of the denominator, and cold coins move to unexposed keys between snapshots |
| §9.8.6 | round 19 | 7 December 2026 | Second pass — new neighbours, and the challenge's first day |
| §9.8.7 | round 28 | 8 December 2026 | Third pass — the toolchain check, and the neighbours' second month |
| §9.8.8 | round 36 | 8 December 2026 | Fourth pass — the vacuity re-read, and the neighbours' third month |
| §9.8.9 | round 46 | 8 December 2026 | Fifth pass — the satisfiability witness, machine-checked with zero axioms |
| §9.8.10 | round 56 | 9 December 2026 | Sixth pass — the Horvath paper read, lean4lean published, bookspec grows to 47 laws |
| §9.8.11 | round 66 | 9 December 2026 | Seventh pass — the Horvath paper finished (appendices D–E), Geiger's forensic audit of Alpöge's 41 files, toolchain re-verified |
| §9.8.12 | round 76 | 10 December 2026 | Eighth pass — Prizmic builds on Alpöge's statements, Palomar keeps growing, the toolchain re-verified |
| §9.8.13 | round 86 | 10 December 2026 | Ninth pass — Palomar's first 10-December entries, the explicit abc, and the Lean files gone |
| §9.8.14 | round 96 | 10 December 2026 | Tenth pass — five more Palomar entries, the explicit abc corrected, and Turchet's catalogue |
| §9.8.15 | round 106 | 11 December 2026 | Eleventh pass — Palomar's 11-December entries, the GRH corpus census, and the Formal Papers count reconciled |
| §9.8.16 | round 116 | 11 December 2026 | Twelfth pass — Palomar numbering to 000054, an entry resting on unrefereed statements, and Lexifina stars up again |
| §9.8.17 | round 126 | 12 December 2026 | Thirteenth pass — Palomar's 12-December entries, Mathlib rc2 breaks a proof, Lexifina stars up again |
| §9.8.18 | round 136 | 12 December 2026 | Fourteenth pass — Palomar numbering to 000038, an rc2-verified entry, and a project that waits for stable |
| §9.8.19 | round 146 | 12 December 2026 | Fifteenth pass — a dated census of formal law, Lexifina stars to 369, and the downstream dashboard still on rc2 |
| §9.8.20 | round 156 | 13 December 2026 | Sixteenth pass — ISA 240 (Revised) makes journal-entry population completeness an audit requirement from 15 December 2026, and the downstream dashboard is checked again on rc2 |
| §9.8.21 | round 166 | 13 December 2026 | Seventeenth pass — Brazil's NBC TA 240 (R2) closes the alignment question: same completeness requirement, in Portuguese, applying from periods beginning 1 January 2027 |
| §9.8.22 | round 176 | 13 December 2026 | Eighteenth pass — wanderbooks: the bookspec neighbour now has an engine, and its formal pass found bugs tests missed; completeness evidence in practice |
| §9.8.23 | round 186 | 13 December 2026 | Nineteenth pass — bext's Lean-coupled double-entry layer (negative/zero-cancelling lines rejected) and a five-level enforceable-invariants guide |
| §9.8.24 | round 196 | 14 December 2026 | Twentieth pass — Falda's federated verification: six-axis discharge of financial-arithmetic canonicals, correspondence certificates still human-asserted |
| §9.8.25 | round 206 | 14 December 2026 | Twenty-first pass — Tang et al.'s recursive invariants: deferred obligations are unknown, not passed, and ledger-wide properties need commitments |
| §9.8.26 | round 216 | 14 December 2026 | Twenty-second pass — trust the spec, and never-violated is not covered |
| §9.8.27 | round 226 | 14 December 2026 | Twenty-third pass — the empty state, and information the proof must not use |
| §9.8.28 | round 236 | 14 December 2026 | Twenty-fourth pass — the certificate has a size limit, and covenants as formulas |
| §9.8.29 | round 246 | 15 December 2026 | Twenty-fifth pass — Lean 4.37.0 reaches FreeBSD ports, and solvency floor vs monotonicity |
| §9.8.30 | round 256 | 15 December 2026 | Twenty-sixth pass — Lusterna: agents propose, the kernel decides; Mathlib still targets rc2 |
| §9.8.31 | round 292 | 16 December 2026 | Twenty-seventh pass — stable Lean/Mathlib 4.37.0 pairing closes, downstream incompatibilities remain |
| §9.8.32 | round 302 | 16 December 2026 | Twenty-eighth pass — primary release notes read directly, cslib presentation corrected, and the closed-cycle invariant |
| §9.8.33 | round 312 | 16 December 2026 | Twenty-ninth pass — zero sorry is not an independent check: the Delegate audit, the ChemLean specification gap, and a financial proof-gate synthesis |
| §9.8.34 | round 321 | 17 December 2026 | Thirtieth pass — faithfulness tiers and vacuity: Coelho's audited mathematical-finance library, and a TLS client proved against a 14,000-line specification |

The per-round audit trail (what each round checked, live, and with what result) stays in `docs/research/2026-12-*-round-*.md`, one file per round.

> **Note on Lean (10 December 2026).** Lean was BankProof's formal layer when these passes were written. On 10 December 2026 Lean was removed from the project: it proved nothing — the challenge file still had 9 `sorry` placeholders across 7 theorems, with only the trivial `snapshot_decidable` proved — and it could not certify the implementation, which has no SHA-256 model in Lean, so the Lean file could never recompute the same Merkle root as the Python implementation. The dated entries below are left as written as a historical record. The current verification method is the hardened Python verifier (`src/bankproof/verify.py`, with `ratios.py`, `merkle.py` and `transparency.py`, plus golden regression vectors and the pytest suite).

## Passes §9.5.10–§9.5.38 — proof of reserves

### 9.5.10 Second pass — December 2026: the month after the hack

Research round 16 (7 December 2026) revisited the proof-of-
reserves practice five weeks after the October hack. The
picture is: recovery in the exchange's own numbers, a legal
track that moves slower than the freezes, a December proof
whose snapshot date was then unverified (since dated
1 December 2026; §9.5.12), and a quantum-driven wallet
migration that exposed a design flaw in address-list
monitoring.

**The recovery, in Binance's own numbers.** Binance Research
(Lim & Lam, "Beneath the Bump: Resilience in Liquidity and
Positioning", 2 December 2026) values 813 tracked tokens at
fixed 28 October prices, stripping out price moves: reserves
excluding BNB stood at US$ 133.0bn on 30 November, against
US$ 143.4bn before the hack — a US$ 10.4bn (7.3%) shortfall —
having recovered US$ 3.7bn from the US$ 129.3bn low of
3 November. About 70% of the wider dollar fall came from
falling asset prices (bitcoin −25.7%, ether −28.3% over the
period), not from coins leaving. Bitcoin tracked balances
were 648,516 BTC on 4 December against 650,434 BTC on
28 October (DefiLlama wallets, via OnchainBeat); ether ~6.95m,
1.7% below the pre-hack level; the three main dollar
stablecoins US$ 39.3bn against US$ 49.0bn, USDT alone
accounting for US$ 6.3bn of the gap. Trading barely paused:
combined spot and futures turnover averaged US$ 67.7bn a day
from 30 October to 29 November, 13% above the US$ 59.9bn
daily average of the month before the theft, and Binance's
share of combined spot and perpetual turnover across 80 venues
rose to 32.2% (13–29 November) from a 30.9% baseline.
Withdrawals were resumed on all 15 networks first affected
within 2.4 days. On the freeze side, Tether froze ~US$ 971m
in USDT 56 minutes after the first on-chain transaction of
the incident, and Circle froze US$ 823m in USDC three minutes
later; US$ 2.85bn — 45% of affected funds — was frozen or
recovered within 30 days (Binance Research, 2026).

**The legal track.** The U.S. Justice Department said on
23 November that more than US$ 2.9bn had been frozen, seized
or returned with U.S. help, and obtained court approval to
seize or restrain more than US$ 1.2bn. The Abu Dhabi Global
Market courts' US$ 6.5bn worldwide freezing order of
18 November came before the court again on 1 December: the
judge kept a six-week deadline for 11 firms holding frozen
assets to hand them over (Altcoin Gordon, checked
2 December 2026; CoinDesk, 19 November 2026). About
US$ 2.35bn was still in attacker-linked wallets on
23 November (Elliptic). By 1 December Binance had sent
on-chain legal notices, as small bitcoin transfers, to more
than 23,000 wallet addresses linked to the stolen funds
(Cryptonomist, 3 December 2026). How much has actually been
*returned* — as opposed to frozen — remains small: one
outlet reports ~US$ 32m recovered so far, from a single
source; recorded here as unverified. (Update, round 25,
§9.5.11: the figure is now corroborated by convergent
secondaries — SomaXBT via Wu Blockchain, 20 November 2026.)

**The protection fund is half full.** Binance co-CEO Richard
Teng said on 3 December 2026 that the Secure Asset Fund for
Users (SAFU) holds US$ 500m in USDC against a US$ 1bn
target, with no timetable for restoring it, after the fund
was drawn on to cover part of the breach. At regulators'
request, Binance replaced the fund's remaining 7,500 bitcoin
(~US$ 450m) after switching the reserve to bitcoin only
months earlier (Cryptonomist, 3 December 2026).

**The December proof of reserves.** Binance's official
Chinese-language account posted on 7 December 2026 that the
December proof of reserves had been updated: BNB 100.23%,
BTC 100.15%, ETH 100.58%, USDT 102.80%, USDC 100.16%
(PANews, 7 December 2026). The snapshot date for this
December proof was not stated in the sources read this round
— recorded as unverified. A live read of Binance's
proof-of-reserves page was attempted in round 25 (§9.5.11)
but the page did not load — access to binance.com was
pending user approval, which a scheduled run cannot obtain.
Recorded as blocked, not as absence; the snapshot date
remains unverified. The previous snapshot, 12 November,
covered 198 tokens.

**The quantum migration — and what it breaks.** On 6–7
December 2026 Binance moved about 248,600 BTC (~US$ 11.7bn)
out of a cold wallet whose public key had already been
exposed on-chain, as a precaution against future quantum
attacks, after the U.S. National Security Agency urged
companies to adopt quantum-resistant cryptography faster;
Binance pledged at least US$ 10m for post-quantum research
and migration tools, OKX founder Star Xu pledged the same
minimum for a proposed industry fund, and bitcoin brokerage
River moved ~US$ 1.5bn of reserves (32,231.62 BTC into nine
addresses) a day earlier. Binance said it will update its
proof of reserves once the wallet migration is complete
(CoinDesk, 7 December 2026). Third-party monitors that read
a static published address list saw the migration as a
~US$ 14.2bn net outflow in 24 hours (US$ 15.6bn to the worst
point, 27.4% of covered reserves; CryptoKeyhole, 7 December
2026). It was rotation, not withdrawals. The episode is a
clean demonstration of implication 10 above: address-list
monitoring breaks on rotation, and a reserve claim that
depends on it will misread both real drains and routine
moves.

**Kraken — open item from round 06 closed.** The latest
snapshot is 30 September 2026, BTC 103.2%, ETH 100.7%
(Quasight, 17 November 2026; Blockchain Reporter, re-checked
1 December 2026). The undated ratios read from Kraken's page
in round 06 (BTC 103.2% etc.) were this September snapshot.
The 30 June 2026 snapshot (BTC 102.9%, ETH 100.5%, SOL
100.6%, XRP 102.3%, ADA 100.3%, stablecoins "105%+") was
attested by The Network Firm LLP (The Defiant, reported
1 November 2026; The Crypto Economy, 8 November 2026).
Several secondary pages still cite 30 June — check the date
on Kraken's own page, not the aggregator.

**OKX — still on the 49th report.** The 49th monthly report
(snapshot 1 November 2026, UTC+8; US$ 33.87bn across
21 assets; BTC 108%, ETH 101%, USDT 106%, USDC 100%) was
still the latest as of the 1 December 2026 re-check
(Blockchain Reporter, 2026); no December (50th) report was
found by 7 December 2026. Independent node readings of
OKX's published addresses on 7 December 2026 (CryptoKeyhole)
came to ~100% of the bitcoin OKX states in its files,
183,018 BTC seen against 162,592 BTC stated on 31 October —
the gap being deposits since the snapshot.

**Backpack and the own-token question — resolved on the
primary source in §9.5.11.** Revain's records, cited by
WikiBit (Issue #69, December 2026), show that as of
31 October 2026 Backpack's total reserve ratio stood at
100.28%, of which 35.81% consisted of BP, Backpack's own
token. DefiLlama's exchange-reserves page (7 December 2026)
shows the opposite reading: total reserves US$ 269.29m,
clean reserves (excluding own token) US$ 269.29m, own-token
concentration 0.00%. The two measure different universes —
Backpack's proof-of-reserves page versus the wallets
DefiLlama tracks — so neither figure is asserted here; both
are recorded. (Update, round 25, §9.5.11: Backpack's own
page, read live on 7 December 2026, shows BP at 31.39% of
reserves — the Revain figure is confirmed in direction, and
the DefiLlama 0.00% is a different universe.) Context: BP
launched on 23 March 2026 with a fixed supply of 1bn; 25%
was airdropped,
37.5% unlocks before any IPO as growth milestones are met,
37.5% sits in the company treasury, locked until at least a
year after an IPO; no allocation to founders, employees or
investors. BP traded at ~US$ 0.66 on 7 December 2026 against
an all-time high of ~US$ 1.65 in October 2026. The principle
stands either way: a ratio above 100% says nothing about
reserve quality if a large share of the reserve is the
issuer's own token (see implication 11).

**The practice broadens.** Blockchain Reporter's 1 December
2026 ranking counts seven exchanges publishing monthly proof
of reserves in November 2026 — OKX, Binance, Bybit, KuCoin,
Bitget, Gate and Kraken — all at or above 100% for bitcoin in
their latest reports (Binance 100.05% to Bitget 127%, both
November 12 snapshots). Bybit's latest report was
Hacken-attested (27 October); KuCoin showed a third-party
audit dated 9 November 2026 without naming the firm.
Crypto.com still shows only its December 2022 report;
Coinbase and Gemini publish none.

**PCAOB date resolved.** The advisory left undated in round
06 is: Public Company Accounting Oversight Board, Office of
the Investor Advocate, *Investor Advisory: Exercise Caution
With Third-Party Verification/Proof of Reserve Reports*,
8 March 2023 — "proof of reserve reports are inherently
limited" and "are not audits". The U.S. Securities and
Exchange Commission added its own investor alert on
23 March 2023 (Cryptonist, 2026). (Update, round 25,
§9.5.11: the alert's wording on proof of reserves is now
confirmed via convergent secondaries — CryptoPotato,
Cryptonews and CryptoSlate, 23–25 March 2023; the alert
on investor.gov itself was still not read directly.)

### 9.5.11 Third pass — December 2026: the own-token question answered by the primary source

Research round 25 (7 December 2026) closed three open
items from round 16 and opened a Brazilian regulatory
angle: the Banco Central now requires proof of reserves —
but only to the regulator.

**Backpack / BP — resolved on Backpack's own page.**
Backpack's proof-of-reserves page
(`backpack.exchange/reserves`), read live on 7 December
2026 at 22:48 -03, shows the daily proof for 8 December
2026 (the UTC date): customer balance US$ 395,477,989.30;
Backpack balance US$ 397,182,993.27; total reserve ratio
100.43%. The asset breakdown is published on the page:
USD 38.49%, BP 31.39%, BTC 13.61%, Other 16.52%. The BP
line reads 205,358,174.559 BP (US$ 124,130,802.19) at a
100.00% reserve ratio for the asset. The page carries an
"OtterSec Verified" seal and a "Verify Proofs" flow
(download OtterSec PoRv2, download the proofs, run
`plonky_porv2 verify`; verifier at
github.com/otter-sec/PoRv2). The Revain-derived 35.81%
(31 October 2026, via WikiBit) and the live 31.39%
(8 December 2026) therefore differ mainly by date — both
say roughly a third of the reserves is the issuer's own
token — while DefiLlama's 0.00% own-token concentration
(7 December 2026, ~US$ 270m tracked) measures only the
wallets it tracks, which evidently exclude the BP
holdings. The conflict is resolved: the primary source
confirms the own-token share is real and large. BP traded
at ~US$ 0.60–0.65 on 7 December 2026 (DefiLlama), down
from ~US$ 1.65 in October 2026. Implication 11 stands,
now on primary evidence: a ratio above 100% says nothing
about reserve quality.

**Frozen is not recovered — the US$ 32m now
corroborated.** SomaXBT's analysis, cited by Wu
Blockchain on 20 November 2026 and reported by
TradingView News (Bloomingbit, 21 November 2026) and
Crypto Briefing: of the ~US$ 6.34bn stolen, ~US$ 2.82bn
frozen, ~US$ 2.67bn still under attacker control, and
only ~US$ 32m actually recovered — 0.5%. The round-16
single-source figure is now corroborated by convergent
secondaries and is recorded as verified. The U.S. Justice
Department's civil forfeiture complaint of 23 November
2026 targets 36 USDC addresses across 18 blockchains and
seeks more than US$ 1.1bn — a forfeiture claim against
property, not a recovery and not a payout. The FBI
attributes the theft to the North Korea-linked
TraderTraitor group. The Block's 30 November paid study
adds the run dynamics: US$ 4.65bn withdrawn against
~US$ 1bn deposited in the first 9.5 hours after
withdrawals reopened; Talos counted ~US$ 6.1bn in net
outflows by 5 November. Binance says it covered all
affected customer balances by 12 November, from company
funds, SAFU and the futures insurance fund.

**The Binance Research report, read in the original.**
Lim & Lam (2 December 2026), "Beneath the Bump:
Resilience in Liquidity and Positioning", on
binance.com/research: BTCUSDT perpetual open interest
99,558 BTC on 30 November (+6.4% above the event-hour
reading); funding 22 consecutive positive prints
averaging 0.0055% per 8 hours; two-sided BTC spot depth
within 0.1% of mid-price US$ 11.29m on 30 November
(Kraken US$ 9.16m, Bybit US$ 3.16m, OKX US$ 2.86m,
Coinbase US$ 2.72m — six-snapshot medians); constant-price
reserves excluding BNB US$ 133.0bn on 30 November,
+US$ 3.7bn off the 3 November low; global stablecoin
supply contracted US$ 18.6bn over the period. The figures
are the exchange's own team, not an outside audit —
recorded as such.

**Quantum migration complete; the proof refresh still
pending.** Galaxy Research (via CoinDesk and Decrypt,
7 December 2026): Binance moved ~340,525.76 BTC
(~US$ 15bn) from nine older cold-storage addresses into
eight new SegWit addresses whose public keys had never
appeared on-chain; one address holds ~248,597 BTC (73%
of the moved total); the migration was complete by
6 December, cutting quantum-exposed bitcoin by 3.7% to
under 7 million BTC. The December proof of reserves
reported on 7 December (PANews: BNB 100.23%, BTC
100.15%, ETH 100.58%, USDT 102.80%, USDC 100.16%) still
has no verified snapshot date: a live read of
binance.com/en/proof-of-reserves was attempted in this
round but the page did not load — access to binance.com
was pending user approval, which a scheduled run cannot
obtain. Recorded as blocked, not as absence; the snapshot
date remains unverified. (Update, round 33, §9.5.12: the
snapshot is now dated — 1 December 2026, 00:00 UTC,
block height 978255 — verified by convergent
secondaries; a live text fetch of the page was tried
again and the figures are JavaScript-rendered, so no
direct read of the date was possible. Whether this is
the promised post-migration refresh remains open.)

**The rest of the field, 1 December re-check.** OKX's
50th report had still not appeared by 7 December (49th,
1 November snapshot, remains latest). Kraken still on
the 30 September 2026 snapshot. Bybit report #41
(27 October, Hacken-attested): BTC 102%, ETH 101%,
USDT 112%, USDC 405%. KuCoin 30 November: BTC 118%,
ETH 117%, USDT 108% (third-party audit dated 9 November,
firm unnamed). Bitget 12 November: BTC 127%, ETH 103%,
USDT 114%. Gate 18 October: BTC 121.6%, ETH 123.8%,
USDT 111.7%. Crypto.com still only December 2022;
Coinbase and Gemini publish none (Blockchain Reporter,
1 December 2026; Countroom, December 2026). (Update,
round 33, §9.5.12: Bybit has since published report #43,
1 December 2026; OKX's 50th still not published;
Kraken still 30 September.)

**Brazil — the regulator now requires proof of reserves,
but not to the public.** Resolução BCB 589, 23 September
2026 (DOU 25 September), amending Resolução BCB 520/2025:
from 1 January 2027 virtual-asset service providers must
send the Banco Central client balances, custody
discriminated by asset and client, verifiable proof of
reserves, and staking figures. The reporting already runs
in part: Documento 5711 (custody) is computed daily at
23:59 Brasília time and sent within 3 business days;
Documento 5710 (proof of reserves and staking) is
computed on the last day of each month and sent within
5 business days (IN BCB 713/2026; Blue Consult, 2026).
The decisive point for BankProof: the filing goes to the
regulator, not to the public. Nothing in Resolutions 520
or 589 obliges a provider to publish its proof of
reserves to its clients; what reaches the public is the
biennial audit report (Res. 520, art. 30). Brazil now has
a regulatory proof-of-reserves regime — and the gap
BankProof addresses, public verifiability, remains open
by design. (Correction, round 33, §9.5.12: the
Documento 5711/5710 cadence stated above — daily and
monthly — described the regime as implemented under
Resolução BCB 520/2025 via IN BCB 713/2026; Resolução
BCB 589 removed the periodicities from the resolution
itself and left frequency and procedure to specific
regulation yet to be issued. The cadence is therefore
not yet re-set, and the paragraph should be read with
that correction.)

**SEC alert — wording confirmed.** The SEC's Office of
Investor Education and Advocacy investor alert of
23 March 2023 ("Exercise Caution with Crypto Asset
Securities") says proof of reserves "is not as rigorous,
or as comprehensive, as a financial statement audit and
may not provide any level of assurance", and that
"investors should exercise extreme caution when relying
on proof of reserves to conclude that a crypto asset
entity has sufficient reserve assets to meet customer
liabilities" (CryptoPotato, Cryptonews, CryptoSlate,
23–25 March 2023, convergent). (Update, round 33,
§9.5.12: the alert was read directly at sec.gov on
8 December 2026; the wording is as quoted, and the
alert adds five dimensions of management discretion
and the absence of SIPC/FDIC/NCUA protection for
crypto accounts.)

**A new worked example.** AlgoSys (5 December 2026),
"Proof of reserves: Merkle sum tree example and reserve
reconciliation" — a worked Merkle sum-tree example with
reserve reconciliation, useful as a teaching reference
for the project's own documentation. (Update, round 33,
§9.5.12: read in full on its page on 8 December 2026;
the page's Mazars recalculation — 101.17% net vs
97.47% gross — is now in the record.)

### 9.5.12 Fourth pass — December 2026: the December snapshot lands, and the regulator's rule gets corrected

Research round 33 (8 December 2026) closes the two
items round 25 left open — the Binance December snapshot
date and the SEC alert — and corrects the round-25
account of Resolução BCB 589 on a point of substance.

**Binance's December proof: snapshot 1 December 2026.**
Binance published its December proof of reserves on
7 December 2026, with the assessment dated 1 December
2026 at 00:00 UTC and Bitcoin block height 978255,
verified by zk-SNARKs under a published Merkle root.
Ratios reported: BNB 100.23%, BTC 100.15%, ETH 100.58%,
USDT 102.80%, SOL 106.04%, USDC 100.16%, WBETH 121.74%,
XRP 100.33%, USD1 105.20% (ad-hoc-news, 7 December
2026; PANews, Odaily, BlockBeats, 7 December 2026, all
convergent on the five headline ratios). User BTC
balances fell to ~674,900 BTC, down 1.89% — about
13,010 BTC — from the 12 November snapshot, while ETH
and USDT holdings rose (Wu Blockchain, 8 December
2026). The BNB net account balance was
43,039,854.113 BNB. A text fetch of
binance.com/en/proof-of-reserves on 8 December 2026
returned the explanatory page but empty "Audit Time"
and "Merkle Root Hash" fields — the figures are
JavaScript-rendered — so the snapshot date is recorded
as verified by convergent secondaries, not by a direct
read of the page. Two cautions attach. First, the
snapshot is dated 1 December, five days *before* the
quantum migration finished (6 December), so it does not
reflect the post-migration addresses; whether this is
the post-adjustment refresh Binance promised is
unresolved — one live timeline (iFynx, 8 December
2026) still reports "no updated Proof of Reserves yet",
with Binance repeating it will publish one "after the
adjustments" and giving no date. The two accounts are
recorded side by side rather than reconciled by fiat.
Second, the December snapshot is a month-end picture
published a week late: the ratio says nothing about
the week after 1 December, in which independent node
readings show Binance's published addresses losing
US$ 14.3bn over seven days (CryptoKeyhole, 8 December
2026; price moves included).

**Backpack — same daily snapshot, re-read live.**
Backpack's proof-of-reserves page, read live on
8 December 2026 at 09:37 UTC, shows the same daily
snapshot round 25 read the day before: 8 December
2026, customer balance US$ 395,477,989.30, Backpack
balance US$ 397,182,993.27, total ratio 100.43%,
composition USD 38.49%, BP 31.39%, BTC 13.61%,
Other 16.52%; BP line 205,358,174.559 BP
(US$ 124,130,802.19) at 100.00%; "OtterSec Verified"
seal and "Verify Proofs" flow still present. The
identity of the figures confirms the page publishes
one snapshot per day, not a live balance; the next
new data point is the 9 December snapshot.

**The rest of the field, 8 December re-check.** OKX's
50th report has still not appeared (49th, 1 November
snapshot, remains latest; crypto-economy, checked
16 November 2026; Blockchain Reporter re-check,
1 December 2026). Bybit has moved on: report #43,
1 December 2026 snapshot — BTC 106.5%, 66,765 BTC
owed against 71,087 BTC self-reported in wallets
(AlgoSys, 5 December 2026). Kraken is still on the
30 September 2026 snapshot. Crypto.com still only
December 2022; Coinbase and Gemini publish none.
Independent node readings at 06:00 UTC on 8 December
2026 (CryptoKeyhole): Binance US$ 43.7bn at its
published addresses (307,729 BTC, 3.30m ETH,
US$ 23.2bn stablecoins), net flow −US$ 511.9m over
24 hours and −US$ 14.3bn over 7 days; OKX US$ 20.3bn
(182,056 BTC, 1.14m ETH, US$ 9.51bn stablecoins),
+US$ 275.5m over 24 hours. CryptoKeyhole notes it
stopped reading Binance's proof-of-reserves endpoint
after 7 November 2026 because the endpoint asks
automated clients not to use it, so its address lists
rest on the published files — a stated limit, not a
hidden one.

**The worked example, read in full, and the net-vs-
gross lesson.** AlgoSys (5 December 2026), "Proof of
reserves: Merkle sum tree example and reserve
reconciliation", was read in full on its page on
8 December 2026 (the PDF itself was not downloaded
separately; the page reproduces the example with real
SHA-256 hashes: four customers holding 1.5, 0.25, 3
and 0.75 BTC, root sum 5.50 BTC). The page's
recalculation of the Mazars December 2022 Binance
report is the sharpest item in it: Binance held
582,486 BTC against 575,742 BTC of net customer
balances — 101.17%, the headline — but 597,602 BTC
of gross liabilities, which is 97.47%. Binance said
the gap was BTC lent to margin and loan customers
against other coins, collateral the procedures did
not verify. The same page's tracker (17 venues,
US$ 167.3bn, 1,244,368 BTC at 05:41 UTC on
5 December 2026) finds its own BTC counts 6–18%
below the self-reported figures for Binance and OKX
(dates up to a month apart; coins on unlisted
addresses or chains), while Bybit's addresses fully
match its report — and WEEX is the opposite case, the
tracker at 470% of the self-report because WEEX's
1,000 BTC protection fund sits outside its customer
ratio. Two smaller items: Bitget's snapshot is dated
13 November 2026 by AlgoSys against 12 November by
Blockchain Reporter — a one-day discrepancy, recorded
unresolved; and WEEX's own snapshot is 1 December
2026 at 111.3% BTC.

**The SEC alert, read directly at last.** The SEC
Office of Investor Education and Advocacy alert of
23 March 2023 ("Exercise Caution with Crypto Asset
Securities") was read in the original at sec.gov on
8 December 2026, closing the round-25 open item; the
wording quoted in §9.5.11 is exact. The full text adds
material the secondaries had compressed. Proof of
reserves is "a voluntary method", and the alert
enumerates five dimensions of management discretion
in any such engagement: the extent and frequency of
assessments; which wallets and accounts are examined;
the level of assurance and the standards applied; the
type of third-party provider engaged; and whether the
results are made public at all. It also states that
no crypto asset entity is registered with the SEC as a
broker-dealer, exchange or investment adviser, that no
national securities exchange trades crypto asset
securities, and that — unlike bank deposits (FDIC) or
brokerage accounts (SIPC) — "there are no such
protections for accounts that you place with crypto
asset entities". The commingling point matters for
BankProof's design: crypto platforms combine exchange,
broker-dealer and custodial functions that registered
firms must keep separate, which is why a bank proof
must keep the custody proof separate from the trading
book, not blend them into one number. The regulator
chorus around the alert is now on the record too:
PCAOB Office of the Investor Advocate, 8 March 2023
("not audits", "do not provide any meaningful
assurance"); SEC Chief Accountant Paul Munter,
27 July 2023 ("Potential Pitfalls of Purported Crypto
'Assurance' Work"); Mazars itself paused all crypto
proof-of-reserves work on 16 December 2022, citing how
the reports were "understood by the public". As an
adjacent practice, Tether's BDO Italia assurance
report under ISAE 3000R as of 30 September 2026 shows
US$ 191.45bn of assets against US$ 183.50bn of
liabilities — an attestation of a stablecoin issuer's
reserves, not an audit, and a reminder that the
assurance standard matters as much as the number.

**Brazil — correction: Resolução BCB 589 removed the
periodicities.** Round 25 stated that Documento 5711
(custody) is computed daily at 23:59 and sent within
3 business days, and Documento 5710 (proof of reserves
and staking) monthly within 5 business days, under
IN BCB 713/2026. That described the regime as
implemented under Resolução BCB 520/2025; Resolução
BCB 589 (23 September 2026) *removed the periodicities
from the resolution itself* — Pinheiro Neto (23
September 2026) and Vella Pugliese Buosi Guidoni
(19 October 2026) converge: 589 "elimina… a previsão
da periodicidade de envio", decoupling the reporting
duty from the authorisation timetable and leaving
frequency, procedure and other operational aspects to
specific regulation to be issued by the BCB, with a
new normative instruction expected to amend or replace
IN BCB 713/2026. The substance of the required
information is preserved; the cadence is not yet
re-set. The §9.5.11 passage is corrected accordingly
and should be read with this paragraph. Two further
points from the same convergent secondaries: 589
rewrote article 91 of Res. 520 — the exception for
providers "in the process of authorization" was
removed and the cutoff moved from 30 October to
6 November 2026 (in force 1 October, the ban
effective 6 November) — and it expressly extends the
reporting duty to institutions already authorised by
the BCB that provide virtual-asset services (banks,
Caixa, brokers, FX brokers), applicable from the start
of provision, or immediately if already active, with
the rules in force 1 January 2027. Adjacent: a week
after 588/589, Resolução BCB 591 revoked 588 while
keeping the Coaf reporting duty with changed deadlines
(Conjur, 25 October 2026). The official text of
Res. 589 itself still has not been read directly —
third attempt; the BCB normative viewer did not
surface the 589 page in search, and no URL was
constructed. The correction above rests on three
convergent law-firm analyses, not on the primary text.
(Update, round 43, §9.5.13: the official text has now
been read directly, and the correction is confirmed in
the primary source — including the absence of any
periodicity in the operative text. This note is
superseded.)

### 9.5.13 Fifth pass — December 2026: the regulator's rule read in the primary text, and the December snapshot verified live

Research round 43 (8 December 2026) revisited the
proof-of-reserves practice. Two open items from round
33 are closed, two divergences are resolved, and the
December snapshot is now verified by direct live
reading rather than convergent secondaries.

**Resolução BCB 589 — read directly in the primary
text (fourth attempt succeeds).** The official text
was read in the Banco Central's normative viewer
(`bcb.gov.br/estabilidadefinanceira/exibenormativo`,
Resolução BCB nº 589, 23 September 2026; DOU
25/09/2026, Seção 1, p. 84). Article 1 amends
article 88, III, (b)–(e) of Resolução BCB 520/2025:
institutions must send, from the filing of the
authorisation request, (b) accounting balances held
for clients and users; (c) custody data — total
virtual assets custodied, own or third-party, in
Brazil or abroad, by quantity and financial value,
and per-client totals; (d) verifiable statements in
the form of proofs of reserves, per virtual asset,
of the quantities and values custodied for clients;
(e) verifiable statements of client assets destined
for staking. New article 90-A: the information in
article 88, III, (b)–(e) must be sent by the
eligible institutions of article 20 (I) from the
start of virtual-asset service provision, for
article 21 institutions, or (II) immediately, for
article 22 institutions. New article 90-B: the
Banco Central will discipline the form and further
conditions for sending. Article 91 now bans, from
6 November 2026, authorised financial, payment and
other institutions from carrying out or enabling
virtual-asset market operations with unauthorised
counterparties, except as expressly authorised.
Article 2 (entry into force): I — 1 October 2026
for the article 91 changes; II — 1 January 2027
for the remaining provisions. **No periodicity
appears anywhere in the operative text** — no
monthly, quarterly or other frequency for sending
the article 88, III, (b)–(e) information, only the
start/immediately triggers of article 90-A and the
reference to specific regulation in article 90-B.
The round-33 correction is therefore confirmed in
the primary source, and the §9.5.12 note that the
text "still has not been read directly" is
superseded. Consequence: from 1 January 2027,
proof of reserves to the Banco Central is a duty,
but its cadence is still to be fixed by a future
normative instruction (expected to amend or replace
IN BCB 713/2026) — see implication 17.

**Binance December snapshot — verified by direct
live read.** The proof-of-reserves page was read
live on 8 December 2026, 16:48 America/Sao_Paulo
(the round-33 text fetch had returned empty
fields). Audit Time: "01/12/26 00:00:00 UTC | BTC
Block Height 978255"; verification mechanism
zk-SNARKs; Merkle Root Hash
03ccd8acf1d5bdbf6c41a21c8e9ed514f30132e8cf106e34f19c274a56732f9d.
The ratios match round 33's secondary-sourced
figures exactly: BTC 100.15% (net account balances
674,902.034; onchain wallet balance 675,938.804),
ETH 100.58%, USDT 102.80%, USDC 100.16%, BNB
100.23%, SOL 106.04%, WBETH 121.74%, XRP 100.33%.
New from the direct read: the page splits the
onchain wallet balance into **Exchange Balance**
plus **Third-Party Custody** — BTC 668,693,219 +
7,245,585; ETH 3,662,736.96 + 43,463.685; USDT
25,418,822,509.695 + 275,933,768.229; USDC
5,656,151,726.117 + 34,291,994.474; BNB
42,634,649.604 + 504,979.906; SOL 25,743,305.839 +
136,526.325. About 1.07% of the BTC in the ratio
sits with a third-party custodian. A ratio that
does not say whose keys hold the coins is
incomplete; Binance's page now says it.

**The post-migration refresh is still pending.**
The 1 December snapshot predates the completion of
Binance's quantum-driven cold-wallet migration
(6 December). Binance's promise — update proof of
reserves "once the adjustment is complete" — was
still unfulfilled at 16:48 on 8 December. The
round-33 tension (iFynx: "no updated PoR yet", vs
five sources reporting the December snapshot)
resolves as both true at once: the December
snapshot exists and was published 7 December, and
a post-migration refresh is still awaited. The
migration itself: ~340,526 BTC (~US$ 15bn) moved
to 8 new `bc1q` addresses (Galaxy Research, via
Decrypt and TechTimes), 10 destination addresses
published by Binance on 6 December, after the
U.S. NSA / CISA / White House advisory of
2 December on AI-affected cryptography. Binance's
5 December plan ("Advancing Security Together")
adds a Post-Quantum Support Program of at least
US$ 10m and states there is "no public evidence"
a quantum computer can break the signatures
Bitcoin or Ethereum use. OKX's CEO Star Xu called
on 5 December for an industry fund and said OKX
would commit US$ 10m or more; Binance answered
about five hours later. TechTimes notes the limit
of the move: the coins are hidden from a future
quantum computer only until Binance next spends
them, because a spend publishes the key.

**Rotation breaks the address-list check.**
CryptoKeyhole's scorecard (16:00 UTC, 8 December)
reads Binance's published address lists — the
oldest from 4 November, i.e. pre-migration — and
its nodes now see 44% of the bitcoin Binance
states. The coins did not leave; the lists did not
follow them. Until Binance republishes its lists,
third-party verification of its BTC by address
watching is blind. This sharpens implication 10
and motivates implication 16.

**Backpack — third consecutive identical reading.**
The reserves page read live 8 December, 16:48
-03: snapshot "Dec 8, 2026" (Next button disabled),
customer US$ 395,477,989.30, Backpack
US$ 397,182,993.27, reserve ratio 100.43%,
USD 38.49%, BP 31.39%, BTC 13.61%, Other 16.52%,
OtterSec Verified — identical to rounds 25 and 33.
New detail this round: the BP line's full
breakdown (Available 57,332,348.466 BP; Open
Orders 2,482,257; In Flight 3,004.632; Net Lent 0;
ratio 100.00%). A daily snapshot, not a live
balance — the third proof of that in a row.

**Bitget date divergence — resolved.** Bitget's own
blog (7 December 2026) dates its 49th proof-of-
reserves report at a snapshot taken at midnight on
13 November 2026 (UTC+8): 124% overall, BTC 127%
(34,343.04 BTC held), ETH 103% (230,462.75),
USDT 114% (861,904,718.19), USDC 119%
(220,205,409.53), coverage expanded to 47 assets
from 19 in September. The "12 November" date in
Blockchain Reporter is the same instant rendered
in UTC (midnight UTC+8 = 16:00 UTC 12 November) —
a timezone label, not a second snapshot.
AlgoSys's tracker reads 32,827 BTC at Bitget's
addresses against 34,343 self-reported (95.6%).

**OKX 50th report — still unpublished.** Crypto
Economy, last verified 7 December 2026, still
lists the 1 November report (49th) as latest.
OKX's November snapshot reports US$ 33.9bn across
21 assets (CryptoNews). CryptoKeyhole at 18:00 UTC
8 December sees US$ 20.1bn at OKX's published
addresses (181,925 BTC) — 112% of the 162,592 BTC
OKX states. Separately, OKX plans custody changes
over the next few weeks after the 5 December AI
cryptography warning (Star Xu) — a change of
custody arrangement that the next PoR snapshot
will have to reflect.

**Kraken date discrepancy — resolved.** Kraken's
proof-of-reserves page was read directly
8 December 2026 (19:49 UTC): BTC 103.2%,
ETH 100.7%, SOL 101.7%, XRP 102.7%, ADA 100.9%,
USDC 105%+, USDT 105%+, USDG 103.9%. That is the
30 September 2026 ratio set (AlgoSys; Blockchain
Reporter), not the 30 June set (BTC 102.9%, ETH
100.5%, SOL 100.6%, XRP 102.3%) reported by
chainmatch, Top100CEX and Webthreepedia — those
secondaries are superseded. Caveat: the
"Snapshot date" label itself did not render in the
text fetch, so the date rests on the ratio set,
not on a rendered label; the report viewer is
LedgerLens (The Network Firm LLP, per chainmatch).
New methodology note from the page's FAQ: margin
positions adjust balances **only positively** — a
long margin position adds to the asset balance
with no negative offset to the other leg — and
futures balances are adjusted by unrealised P&L
(methodology effective May 2023; review IDs such
as PR30SEP24). A denominator choice, documented
in the open.

**The Block's 30 November paid study — partial
second-source corroboration.** QuantOtter
(2 December 2026) confirms the direction and the
independent anchors: Talos reported ~US$ 6.1bn
net outflows from Binance by 5 November (~92% of
measured net outflows across exchanges after
reopening); CoinGlass found Binance's derivatives
share at 51.2% in the two weeks after the theft,
vs 51.3% before. The study's own figures —
US$ 4.65bn withdrawals against ~US$ 1bn deposits
in the first 9.5 hours after withdrawals reopened
— remain The Block's own and are not independently
verified; QuantOtter notes the same. Adjacent:
KCEX's reading of Binance's 2 November update
(~95% replenishment; ZK proof complete for the
31 October 00:00 UTC snapshot, ten tokens; next
snapshot planned 4 November); Webthreepedia's
comparative analysis (CoinMarketCap ~US$ 221.9bn
of PoR tracked, August 2026, Binance 68%;
Crypto.com's last report December 2022, flagged by
Galaxy Research's Alex Thorn on 29 November);
CryptoQuant (30 November, via BlockBeats): as of
4 November 2026, ~92.8% of exchange BTC and
~94.2% of ETH sat in cold wallets, with hot-wallet
exposure of 230,000 BTC and 851,000 ETH — Upbit
alone holds 77,000 BTC hot (40% of its 193,000),
and OKX's ETH hot share is 19.1% (~228,000).

### 9.5.14 Sixth pass — December 2026: the refresh that did not come, and the scope that shrank

Research round 53 (9 December 2026) revisited the
proof-of-reserves practice one day after round 43.
The December snapshot is unchanged, the promised
post-migration refresh is still unpublished, one
exchange's report quietly shrank its scope, and
the Brazilian regulator's current filing mechanics
are now pinned down in the primary text.

**Binance — refresh still unpublished, verified
live a second time.** The proof-of-reserves page
was read live on 9 December 2026, 02:48
America/Sao_Paulo (browser task
9171cd4e-3fe2-5889-a71f-824e01c2b44b). It still
shows Audit Time "01/12/26 00:00:00 UTC | BTC
Block Height 978255", zk-SNARKs, and the same
Merkle root hash
03ccd8acf1d5bdbf6c41a21c8e9ed514f30132e8cf106e34f19c274a56732f9d.
The audit-time selector lists 01/12/26 (978255),
12/11/26 (975493) and 04/11/26 (974457) — no
December date after 1 December. The ratios are
identical to round 43: BTC 100.15% (net account
balances 674,902.034; onchain wallet balance
675,938.804 = Exchange Balance 668,693.219 +
Third-Party Custody 7,245.585), ETH 100.58%, USDT
102.80%, USDC 100.16%, BNB 100.23%, SOL 106.04%.
Binance's 5 December promise — update proof of
reserves "once the adjustment is complete" — is
now three days past the migration's completion
(6 December) with no visible update. The blind
window of implication 16 is therefore still open,
and lengthening: the address lists an independent
verifier can read are still the 4/7 November lists.

**The tracker itself is now frozen too.**
CryptoKeyhole, read 9 December 2026, 05:00 UTC,
still sees US$ 43.6bn at Binance's published
addresses (302,820 BTC, 3.31M ETH, US$ 23.4bn
stablecoins) against 685,732 BTC stated (all
networks and custodian) — 44%, unchanged from
round 43. New this round: CryptoKeyhole notes it
has read Binance's statements and address lists
only until 7 November 2026, because the endpoint
the proof-of-reserves page reads them from asks
automated clients not to use it — so the
independent check is frozen at the same date as
the lists. Its free charts now use only Binance's
own lists "as last read: 84 and 50 addresses,
reading 302,616 BTC". A second correction: until
12 November the tracker's set counted a wallet
that only a third-party label named as Binance's,
holding about 455,000 ETH; it is no longer
counted. The verifier's access, like the lists,
can be withdrawn by the verified party — a proof
that depends on the prover's endpoint for its
inputs is not independently checkable.
CryptoKeyhole's own series (today's lists applied
back in time) puts the bitcoin on the exchanges
it covers at 777,077 BTC on 9 December 2026, down
from 973,246 BTC a year earlier (−20.2%), with a
peak of 1,140,256 BTC on 5 December 2026 — the
migration week — and a low of 778,151 BTC on
8 December.

**OKX 50th report — still unpublished (third
check).** The OKX page did not load in the live
browser this round (the domain approval was still
pending; recorded, not worked around). Two
independent secondaries agree it is still the
49th: CryptoKeyhole at 05:00 UTC 9 December
still lists OKX's newest file as 31 October 2026
(12,916 addresses), its nodes seeing 181,526 BTC
against 162,592 BTC stated (112%); Crypto
Economy, last verified 7 December 2026, still
lists the 1 November 2026 report as latest.
AutoSignal (9 December, 03:28 UTC) reads
US$ 25.48bn of OKX assets on-chain — assets
only, no liabilities. The 50th report is now
more than a week past the monthly pattern of the
last two files (2 October, 31 October).
Separately, OKX's custody change announced
5 December (Star Xu, on X, after the
Anthropic/OpenAI cryptography warning): deep cold
storage moves to addresses whose public keys
have never been exposed, where the chain supports
it; hot and warm wallets spread across
independently secured wallets and keys, with
about US$ 10m per wallet or key as an example,
not a firm cap; implementation "over the next
few weeks". Xu urged adoption of ML-DSA for
signatures and ML-KEM for key establishment (NIST
standards, August 2024), P-384 and RSA-4096 as
interim steps, and repeated the call for an
industry fund, with OKX committing US$ 10m or
more. The next OKX snapshot will have to reflect
the custody move — and, like Binance's, will
blind address-list verifiers until the new lists
are published.

**The practice spreads to custodians: River.**
River, a US bitcoin-only broker and custodian,
moved 32,231.62 BTC (about US$ 1.4bn) on
5 December 2026 out of a single public
cold-storage address into nine new addresses with
no prior public-key exposure (block 978,897),
announced in advance on 4 December, and pointed
customers to an updated proof-of-reserves page
(river.com/reserves). Technical details are due
the following week. A custodian that is not an
exchange now publishes a proof of reserves and
rotates keys in the open — the practice is no
longer exchange-only.

**Bybit — the scope shrank without explanation.**
Bybit's report released 1 December 2026 (snapshot
24 November; report #43) shows user bitcoin up
13.56% to about 65,200 BTC (from 57,373 BTC on
27 October), ether up 4.56% to 584,100 ETH, and
USDT down 2.15% to about 3.239 billion
(crypto.news, 1 December 2026). What the report
does not show is USDe: Ethena's USDe is omitted
entirely, although the previous disclosure listed
about 549 million USDe in customer balances, and
Hacken's verification had covered 50 assets and
found USDe reserves exceeding customer balances
on 27 October (rsnce.vision). Bybit has not
delisted USDe, and no explanation for the
omission has been reported. A ratio computed over
a smaller scope can stay above 100% while the
omitted asset is unbacked. This motivates
implication 18. (A second secondary reading gives
reserve-side figures — about 66,800 BTC and
637,400 ETH — that would imply an ether ratio
near 109%, conflicting with AutoSignal's 101%;
those figures were checked and not used.)
(Correction, round 63, §9.5.15: the 24 November
snapshot report was #42, not #43; #43 is the
1 December snapshot, in which USDe returns.)

**Bitget — growth detail on the 49th report.**
The 49th report itself was covered in round 43;
new this round is the movement against the
previous period (Odaily, 7 December 2026): BTC
reserves +11.6%, ETH +7.0%, USDC +45.9%.

**Kraken — unchanged, and the date label is
still unverified.** The live browser read did not
complete (same pending domain approval as OKX).
A text fetch on 9 December 2026, 05:37 UTC,
returned the same ratio set as round 43 — BTC
103.2%, ETH 100.7%, SOL 101.7%, XRP 102.7%, ADA
100.9%, USDC 105%+, USDT 105%+, USDG 103.9% —
and the "Snapshot date" label still renders with
no date value. The open item from round 43
therefore stands: the date still rests on the
ratio set (30 September 2026), not on a rendered
label; no new Kraken snapshot has appeared,
consistent with its quarterly cadence.

**IN BCB 713 — the current filing mechanics,
pinned down in the primary text.** The DOU text
of Instrução Normativa BCB nº 713, of 27 February
2026 (DOU 3 March 2026, Seção 1, Nº 41), read
via the CGU knowledge base, and the Banco
Central's own CADOC 5710 filling instructions
(Desig; first publication 27/02/2026) now fix
what round 43 could only describe from the
resolution: document 5710 (proofs of reserves and
staking) is compiled monthly on the last day of
the month at 23:59 Brasília time and sent within
5 business days (IN 713, art. 3); document 5711
(custody services) is compiled daily at 23:59 and
sent within 3 business days (art. 4). The layouts
are published at
bcb.gov.br/estabilidadefinanceira/leiautedocumentoscrd;
filing is by XML through the Banco Central's
file-transfer system; IN 713 art. 6 requires
Unicad registration, a responsible director and
an employee able to answer the supervisor. The
5710 price reference is 23:59 Brasília time, and
the document carries two data blocks — positions
(proof of reserves) and staking operations. IN BCB
693/2025 is cited as an applicable norm. This
matters for implication 17: the cadence exists
today, but only in the instruction — and
Resolução 589 strips the periodicities out of the
resolution text from 1 January 2027, so the
cadence will live or die with whatever
instruction the Banco Central issues under
article 90-B. No such instruction was found in
this round's searches; the open item stands.

**Backpack — fourth daily snapshot, and the
first change.** Read live 9 December 2026, 02:48
-03: snapshot "Dec 9, 2026" (Next button
disabled), total ratio 100.45% — up from 100.43%
in rounds 25, 33 and 43 — customer
US$ 396,889,106.89 (was US$ 395,477,989.30),
Backpack US$ 398,692,600.32 (was
US$ 397,182,993.27); breakdown USD 38.16%, BP
31.88%, BTC 13.48%, Other 16.48% (was USD
38.49%, BP 31.39%, BTC 13.61%, Other 16.52%).
The three-identical-readings streak is broken by
a genuine daily update: small moves, in the
direction a live business would produce.

### 9.5.15 Seventh pass — December 2026: the snapshot that moved, and the scope that came back

Research round 63 (9 December 2026) revisited the
proof-of-reserves practice ten hours after round
53. The December snapshot is still the latest,
the promised post-migration refresh is still
unpublished, one exchange's report quietly
restored the asset it had dropped, the Kraken
date label finally renders, and the Brazilian
filing clock keeps running.

**Binance — third live verification: same
snapshot, same Merkle root, different reserve
figure.** The proof-of-reserves page was read
live on 9 December 2026, 12:38 America/Sao_Paulo
(browser task 9c917b54-4128-5e40-8776-adc4fe948c4f).
It still shows Audit Time "01/12/26 00:00:00 UTC
| BTC Block Height 978255", zk-SNARKs, and the
same Merkle root hash
03ccd8acf1d5bdbf6c41a21c8e9ed514f30132e8cf106e34f19c274a56732f9d.
The selector lists the monthly snapshots back to
22/11/22, with the two off-cycle hack snapshots
(12/11/26, 04/11/26) — no December date after
1 December. The post-migration refresh promised
on 5 December ("once the adjustment is complete")
is still unpublished, three days after the
migration's completion (6 December). New this
round: the page's BTC reserve figure moved
between the round-53 read (02:48, same day) and
this read (12:38). Net account balances are
unchanged at 674,902.034 and third-party custody
unchanged at 7,245.585, but the Exchange Balance
fell by exactly 300 BTC — 668,693.219 to
668,393.219 — so the on-chain wallet balance
reads 675,638.804 (was 675,938.804) and the BTC
ratio reads 100.11% (was 100.15%). Both readings
are internally consistent (exchange + custody =
on-chain, in each case), so this is a genuine
change on the page, not a misread: the reserve
side of a "snapshot" moved while the liability
side and the Merkle root stayed fixed. Whether
the page re-reads live wallet balances or
republished corrected figures is unverified; either
way, the displayed reserve figure is not frozen
at the snapshot instant. The other ratios are
unchanged: ETH 100.58%, USDT 102.80%, USDC
100.16%, BNB 100.23%, SOL 106.04%. This motivates
implication 19. Two clarifications from the
secondary record: the "new PoR snapshot"
headlines dated 3 December describe the 12
November snapshot (198 tokens, announced 12
November), not a post-migration refresh — the
two were conflated in December coverage. And the
regulator's follow-up has begun: Abu Dhabi's
Financial Services Regulatory Authority is
examining Binance's governance, outsourcing and
wallet setup 39 days after the 29 October hack
(TopAML, ~7 December 2026); Binance says the
attackers compromised two engineers' computers
through a fake job interview and malware hidden
in an ad, and that it will absorb the impact
rather than users. The loss figures stand as
reported: about US$ 6.3bn (Binance, 30 October
estimate) to US$ 6.34bn (3 November), with
roughly US$ 2.85bn frozen or intercepted by
3 November. On 28 November Binance moved 7,500
BTC out of SAFU to its own treasury and 500
million USDC in; the fund's size after the change
is not public, and the plan is to refill it to
about US$ 1bn (Coinyara, 5 December 2026).

**OKX 50th report — still unpublished (fourth
check).** The OKX page itself was not re-read
live this round. Three independent secondaries
agree it is still the 49th: CryptoKeyhole at
14:00 UTC 9 December still lists OKX's newest
file as 31 October 2026 (12,916 addresses), its
nodes seeing 181,461 BTC and US$ 20.6bn in
total; Crypto Economy, last verified 7 December
2026, still lists the 1 November 2026 report as
latest; a fresh reading of the OKX detail page
(Backcom.io) still dates its ratios to the
1 November 2026 report — BTC 108% (account
assets 156,609; wallet assets 169,755), ETH
101%, USDT 106%, USDC 100%, with a headline of
US$ 33.87bn across 21 assets. One discrepancy is
recorded, not reconciled: CryptoKeyhole's "OKX
says it holds" is 162,592 BTC (31 October file,
all networks), while Backcom's wallet-assets
figure for the same report is 169,755 BTC — the
two counts differ, and neither is used here as
the other's check. The 50th report is now more
than five weeks past the 31 October file, against
a monthly pattern of 2 October and 31 October.
The custody move announced 5 December (Star Xu)
therefore still has no snapshot reflecting it.

**Bybit — the scope came back.** Bybit's 43rd
report (snapshot 1 December 2026) restores
USDe: about 737 million tokens, up 34.39% from
27 October (CoinCentral, citing Wu Blockchain).
Customer bitcoin is about 66,800 BTC, up 2.47%
from 24 November; ether is up 9.11%; USDT is
down about US$ 231m. The omission lasted exactly
one snapshot and was reversed with no
explanation. (Correction, round 63: §9.5.14
called the 24 November snapshot report "#43";
it was #42 — crypto.news, 1 December 2026 —
and #43 is the 1 December snapshot. Implication
18 stands: the scope moved twice in two
snapshots, silently both times.) The round-53
open item is closed: USDe is back in scope.

**River — the technical details arrived, with a
new proof of reserves.** River's updated reserve
disclosure (15:29 UTC, 5 December 2026) shows
33,114.43 BTC in assets against 32,918.09 BTC
in customer liabilities — about 100.6%
(CoinInsider, reading river.com/reserves). The
nine new SegWit addresses took the 32,231.62
BTC in a single transaction on 5 December; about
20,000 BTC went to one address and about 10,000
to another, the rest split across seven smaller
ones. River says the system took a year to
build, that this is its second reserve-address
rotation in 2026 (the first was in August), and
that the new practice avoids keeping cold-storage
funds at addresses whose public keys have
already been revealed — the quantum rationale,
shared with Binance's and OKX's moves this
month. Binance Research (10 November 2026) is
the number behind the concern: about 7.12
million BTC — 35.4% of issued supply — had
exposed public keys. Two caveats stay open.
First, concentration is reduced, not removed:
two addresses still hold about 30,000 of the
32,231 BTC. Second, River avoids proving
control by transactions that would reveal the
public keys — which leaves the proof-of-control
question open, since a signature is itself a
revelation of the key it proves. The new
addresses are now listed on River's own proof-of-
reserves page, which is the confirmation the
round-53 open item asked for; how control of a
never-exposed key is demonstrated without
exposing it remains a design question, not a
settled practice.

**Bitget — the 49th report, now with its own
numbers.** Bitget's press release of 7 December
2026 confirms the 49th report (snapshot 13
November 2026, UTC+8): 47 asset categories, up
from 19 in September and 4 when monthly
disclosure began in December 2022, with an
overall reserve ratio of 124% — BTC 127%
(34,343.04 BTC held), ETH 103% (230,462.75
ETH), USDT 114% (861,904,718.19), USDC 119%
(220,205,409.53). New categories include BGBTC,
rMSTR and PAXG. The movement figures from round
53 (BTC +11.6%, ETH +7.0%, USDC +45.9% vs the
previous period) are the same report, now
anchored to its own release. No 50th report has
appeared. The contrast with Bybit is the
lesson: scope moved both ways this month — one
exchange widened it from 19 to 47 assets, the
other narrowed it for one snapshot and then
restored it. A proof's scope is a moving part,
and only versioning makes the movement visible.

**Kraken — the date label finally renders.**
Read live 9 December 2026, 12:38 -03 (same
browser task): the "Snapshot date" field now
displays "September 30, 2026", with a "Select
audit" selector. The open item from rounds 43
and 53 is closed — the date rests on a rendered
label now, not on the ratio set, and it confirms
30 September 2026. The ratios are unchanged
(BTC 103.2%, ETH 100.7%, SOL 101.7%, XRP
102.7%, ADA 100.9%, USDC 105%+, USDT 105%+,
USDG 103.9%), and all carry an asterisk with a
footnote about possible material changes. No new
Kraken snapshot has appeared, consistent with
its quarterly cadence.

**Backpack — fifth daily snapshot, no change.**
Read live 9 December 2026, 12:38 -03 (same
browser task): snapshot "Dec 9, 2026" (Next
button disabled), total ratio 100.45%, customer
US$ 396,889,106.89, Backpack US$ 398,692,600.32,
breakdown USD 38.16%, BP 31.88%, BTC 13.48%,
Other 16.48% — identical, figure for figure, to
the round-53 read at 02:48 the same day. The
daily snapshot is stable within the day; the next
one is due 10 December.

**The tracker stays frozen, and the Brazilian
clock keeps running.** CryptoKeyhole at 14:00
UTC 9 December reads US$ 44.8bn at Binance's
published addresses (301,950 BTC, 3.31M ETH,
US$ 23.8bn stablecoins) — but its Binance lists
are still the 4/7 November ones, so the
independent check remains frozen at the same
date as the lists (§9.5.14). On the Brazilian
side, no new normative instruction under
article 90-B was found in this round's searches:
Blue Consult's conservative reading stands —
keep the current 5710/5711 routine until the
Banco Central publishes the new rule. One new
detail: all SPSAVs sit in the S4 prudential
segment from 1 January 2027 (Resolução BCB
580, via Matera). The clock now reads 22 days
to 1 January 2027.

### 9.5.16 Eighth pass — December 2026: the figure that reconciled, and the announcement that froze a third value

Research round 73 (9 December 2026) revisited the
proof-of-reserves practice nine hours after round
63. The December snapshot is still the latest,
the reserve figure that moved in the morning has
not moved again, the OKX discrepancy that stood
for a month reconciles to the unit, and the
Brazilian filing clock keeps running.

**Binance — fourth live verification: same
snapshot, same Merkle root, same figures as the
morning.** The proof-of-reserves page was read
live on 9 December 2026, 21:37–21:39
America/Sao_Paulo (browser task
ec6b8da3-f108-566e-9dcb-1c3ee89d28b8). It still
shows Audit Time "01/12/26 00:00:00 UTC | BTC
Block Height 978255", zk-SNARKs, and the same
Merkle root hash
03ccd8acf1d5bdbf6c41a21c8e9ed514f30132e8cf106e34f19c274a56732f9d.
The selector's latest date is still 01/12/26; no
December date after 1 December exists. New this
round: the BTC reserve figure has NOT moved
again — on-chain wallet balance 675,638.804,
Exchange Balance 668,393.219, third-party
custody 7,245.585, net account balances
674,902.034, ratio 100.11% — identical, figure
for figure, to the round-63 read at 12:38 the
same day. The 300 BTC move happened once,
between 02:48 and 12:38, and the figure has held
for nine hours since. The other ratios are
unchanged: ETH 100.58% (net 3,684,880.611),
USDT 102.80% (net 24,995,821,758.445), USDC
100.16% (net 5,681,532,466.812), BNB 100.23%
(net 43,039,854.113), SOL 106.04% (net
24,405,595.18). The full balances are now on
record for all six: ETH on-chain 3,706,200.645
(exchange 3,662,736.96 + custody 43,463.685);
USDT on-chain 25,694,756,277.924 (exchange
25,418,822,509.695 + custody 275,933,768.229);
USDC on-chain 5,690,443,720.591 (exchange
5,656,151,726.117 + custody 34,291,994.474); BNB
on-chain 43,139,629.51 (exchange 42,634,649.604
+ custody 504,979.906); SOL on-chain
25,879,832.164 (exchange 25,743,305.839 +
custody 136,526.325). Each is internally
consistent (exchange + custody = on-chain).

**The December snapshot is now formally
announced — and the announcement froze a third
value.** Binance's official Chinese-language
account posted on 7 December that the latest
December proof of reserves had been updated
(Odaily; PANews; BlockBeats): BNB 100.23%, BTC
100.15%, ETH 100.58%, USDT 102.80%, USDC
100.16%, "reserves always above 1:1", "report
updated monthly". The announced BTC ratio,
100.15%, is the pre-move figure — the one read
live at 02:48 on 9 December — while the page
has read 100.11% since 12:38. There are now
three timestamps on the same claim: the snapshot
(1 December), the announcement (7 December,
frozen at 100.15%), and the live page
(9 December, 100.11%). A reader who cites the
announcement and a reader who cites the page
will quote different ratios for the same
snapshot, both correctly, from Binance's own
publications. The snapshot's contents
cross-check against Wu Blockchain's read of the
same December snapshot (CryptoNews, 8 December):
user BTC down 1.89% to about 674,900 BTC
(-13,010), ETH up 5.83% to 3.68 million
(+202,900), USDT up 2.87% to about 25 billion,
BNB up 0.21% to about 43.04 million — each
matching the live-read net balances to rounding.
The ad-hoc-news read of the page adds the full
ratio list for the smaller assets: SOL 106.04%,
WBETH 121.74%, XRP 100.33%, USD1 105.20%.

**The post-migration refresh, narrowed.** The
1 December snapshot is now the announced
December proof of reserves, and Binance says
(TyrianTrade, 3 December) it has completed 100%
coverage of the user assets affected by the
29 October hack — more than US$ 6.34bn reserved
across corporate treasury, SAFU and the futures
insurance fund, with about US$ 3bn frozen
on-chain with law enforcement and stablecoin
issuers. But the refresh question from round 63
stays open in a narrower form: the snapshot's
audit time (1 December) predates the migration's
completion (6 December), so no snapshot yet
evidences the post-migration state. The next
monthly snapshot — audit time around 1 January
2027 — will be the first that can. Meanwhile
the rotation itself is now measured: on
6 December Binance moved 340,525.76 BTC in
eight transactions to eight of ten published
destination addresses (ForkLog, snapshot at
block 979,310), the second large rotation in a
month after the ~248,600 BTC move of §9.5.10.
The independent tracker is blind to it:
CryptoKeyhole's Binance lists are still the
4/7 November ones, and its node now reads
296,349 BTC at the published addresses — about
44% of the 674,902 BTC the exchange states —
down from 301,950 BTC in round 63. The same
ForkLog piece carries the updated quantum
numbers: 21Shares counted at least 7.07 million
BTC with exposed public keys on 3 December and
6.89 million on 6 December; key exposure 34.2%
of supply.

**OKX — the discrepancy reconciles, to the
unit.** The proof-of-reserves page was read live
in the same browser task, and the detail page
decomposes every total. BTC: account assets
156,609; wallet assets 169,755 = Exchange
162,592 + third-party custody 7,163. The
round-63 discrepancy is resolved: CryptoKeyhole's
"OKX says it holds" (162,592 BTC) is the
Exchange line, and Backcom's 169,755 is the
total — the two OKX-published figures never
contradicted each other; the decomposition was
missing from the comparison. The same arithmetic
holds, to the unit, for the other three assets:
ETH 1,926,698 = 1,872,214 + 54,484; USDT
8,466,968,379 = 8,265,265,024 + 201,703,355;
USDC 1,849,385,837 = 1,557,309,806 +
292,076,031. The ratios are BTC 108%, ETH 101%,
USDT 106%, USDC 100% (whole percentages on the
page), headline US$ 33.87bn across 21 assets,
verification date 1 November 2026, 12:00 AM
(UTC+8). Two consequences follow. First, the
independent node agrees with the Exchange line,
not the total: CryptoKeyhole's per-file table
shows its node read 162,546 BTC on 31 October
against the stated 162,592 (100%), and across
ten files its day-of-file readings ran 99.7–
100.8% of stated. The 7,163 BTC in third-party
custody is the part no outside node can see —
and OKX's own disclaimer says to verify it with
the custodians. Second, the node's live reading
now exceeds the frozen statement: 180,248 BTC
seen at 22:00 UTC on 9 December against the
162,592 stated at 31 October (111%) — live
balances at published addresses against a
five-week-old statement, which is staleness, not
over-collateralisation. The ether gap runs the
other way and is unchanged: the node sees 1.15M
ETH against 1.87M stated (59%), because the
stated figure covers all networks and staked
coins while the node reads only the published
addresses. This motivates implication 20.

**The 50th OKX report is still unpublished —
fifth verification.** The latest report remains
the 49th (1 November 2026), confirmed by the
live read and by Crypto Economy (last verified
9 December 2026). The custody move announced
5 December (Star Xu) therefore still has no
snapshot reflecting it. The next snapshot is now
39 days after the last file, against the monthly
pattern of 2 October and 31 October.

**Bybit — no 44th report; the USDe comparison
narrows.** The latest report is still the 43rd
(snapshot 1 December). One refinement from
mempoolbrief: the 24 November table carried over
the 27 October USDe data unchanged, so the
December figure (+34.39% to about 737 million)
is a five-week move, not a one-week move — and
no USDe data point exists for the 24 November–
1 December week at all. The earlier history also
fills in: Hacken's October verification,
published 2 November, covered 50
cryptocurrencies including USDe, with USDe's
collateral ratio above 100% at the 27 October
snapshot; USDe stood at about 549 million tokens
on 27 October and about 516 million in September
(+62.41%). The 44th snapshot will show whether
the USDT decline (about 3.01 billion, -7.13% in
a week) was a one-week move or the start of a
trend, and whether USDe stays in scope for a
second consecutive report.

**Bitget — no 50th report.** The latest remains
the 49th (snapshot 13 November 2026, UTC+8),
confirmed by Crypto Economy (last verified
9 December 2026: latest report 12 November
2026). The December report is awaited.

**River — the transfer is now measured on-chain,
and the proof-of-control question is stated by
River itself.** The 5 December migration settled
in block 978,897 at 15:26 UTC (DC Forecasts, via
mempool.space): 20 inputs from the old cold
wallet, nine outputs totalling 32,231.62 BTC,
each new address first receiving a 0.0001 BTC
test deposit on 3 December. The old cold address
had held about 32,000–34,000 BTC since August.
The migrated coins are 97.3% of the 33,114.43
BTC in assets; the full-precision figures are
33,114.42787002 BTC in assets against
32,918.08845689 BTC in liabilities — a surplus
of 196.33941313 BTC, coverage about 100.5965%
(bitcoinversus.tech). ForkLog independently
matched all nine addresses against River's
published reserve addresses. Two things are now
explicit in River's own documentation (The Token
Press): the firm avoids publishing
proof-of-control transactions for the exact
cold-storage addresses because doing so would
reveal the public keys, and it offers an
anonymised liability list for clients to check
inclusion; the figures are described as a
point-in-time proof. The technical details of
the new custody system, promised for "next
week", have not appeared yet. The design question
from round 63 — how control of a never-exposed
key is demonstrated without exposing it — is now
stated by the custodian itself as a deliberate
omission, not an oversight; the answer remains a
matter for the zero-knowledge pass (§13), not a
settled practice.

**Kraken — unchanged, quarterly.** Read live in
the same browser task: Snapshot date still
"September 30, 2026"; the "Select audit"
selector lists quarterly audits back to
31 December 2022; ratios unchanged (BTC 103.2%,
ETH 100.7%, SOL 101.7%, XRP 102.7%, ADA 100.9%,
USDC 105%+, USDT 105%+, USDG 103.9%). The next
audit is expected around 31 December 2026.

**Backpack — the same daily snapshot,
unchanged.** Read live in the same browser task:
snapshot "Dec 9, 2026" (Next button disabled),
total ratio 100.45%, customer US$
396,889,106.89, Backpack US$ 398,692,600.32,
breakdown USD 38.16%, BP 31.88%, BTC 13.48%,
Other 16.48% — identical, figure for figure, to
the round-63 read at 12:38 the same day and to
round 53's 02:48 read. The next snapshot is due
10 December.

**The trackers disagree with each other, and the
Brazilian clock keeps running.** Two independent
trackers now read OKX's on-chain reserves about
US$ 3.5bn apart on the same day — AutoSignal
US$ 26.39bn (US$ 24.77bn excluding OKB) at 21:30
UTC on 9 December, DefiLlama US$ 22.893bn as of
5 December and US$ 23.378bn as of 6 December —
because they count different address sets. The
gap between "what the exchange states" and "what
a node sees" is not a single number; it depends
on whose node. On the Brazilian side, no new
normative instruction under article 90-B was
found in this round's searches: Blue Consult's
conservative reading stands — keep the current
5710/5711 routine until the Banco Central
publishes the new rule. Two new dated items frame
the wait: the travel-rule stage I deadline is
2 February 2027 (Resolução BCB 520, art. 89), and
the December closing checklist (Blue Consult,
"Dezembro da mesa") puts the DeCripto monthly
deadline on 31 December 2026 and the annual
delivery on 29 January 2027. Agência LAF adds
that Resolução BCB 589 altered article 91, with
the operational lock on unauthorised
counterparties in force since 6 November 2026,
and added articles 90-A and 90-B. The clock now
reads 23 days to 1 January 2027 (correcting the
round-63 count of 22).

### 9.5.17 Ninth pass — December 2026: the migration that outran the snapshot, and the daily snapshot that moved

Research round 84 (10 December 2026) revisited the
proof-of-reserves practice one day after round 73.
The December snapshot is still the latest, the
figures that did not move yesterday have still not
moved, the daily prover moved for the first time in
three rounds, the November report of a fourth
exchange surfaced a day late, and the Brazilian
filing regime recorded its first delivery.

**Binance — fifth live verification: same
snapshot, same Merkle root, same figures as
yesterday.** The proof-of-reserves page was read
live on 10 December 2026, 11:37 UTC (browser task
146d05e2-6d77-5c1f-9dd8-6a63759cf859). It still
shows Audit Time "01/12/26 00:00:00 UTC | BTC
Block Height 978255", zk-SNARKs, and the same
Merkle root hash
03ccd8acf1d5bdbf6c41a21c8e9ed514f30132e8cf106e34f19c274a56732f9d.
The selector's latest date is still 01/12/26; the
next is 12/11/26 (block 975493). **No
post-migration refresh — fifth live verification.**
The BTC figure has not moved again — on-chain
wallet balance 675,638.804, Exchange Balance
668,393.219, third-party custody 7,245.585, net
account balances 674,902.034, ratio 100.11% —
identical, figure for figure, to the round-63 and
round-73 reads. The other ratios are unchanged:
ETH 100.58% (net 3,684,880.611; on-chain
3,706,200.645 = exchange 3,662,736.96 + custody
43,463.685), USDT 102.80% (net 24,995,821,758.445;
on-chain 25,694,756,277.924 = exchange
25,418,822,509.695 + custody 275,933,768.229),
USDC 100.16% (net 5,681,532,466.812; on-chain
5,690,443,720.591 = exchange 5,656,151,726.117 +
custody 34,291,994.474), BNB 100.23% (net
43,039,854.113; on-chain 43,139,629.51 = exchange
42,634,649.604 + custody 504,979.906), SOL
106.04% (net 24,405,595.18; on-chain
25,879,832.164 = exchange 25,743,305.839 +
custody 136,526.325).

**Binance's own account of the migration — the
first primary measurement of quantum exposure.**
The Binance Blog post "Separating the Myths From
the Facts", citing Binance Research on Glassnode
data, states that 7.12 million BTC — 35.4% of
supply — sat in addresses with visible public
keys as of 10 November 2026, up from 30.2% six
months earlier; that Bitcoin slid from US$ 60,000
to an intraday low of US$ 40,800 between 1–5
December 2026 (~32%); that on 7 December 2026
ten Bitcoin developers published an initial
design aimed at keeping public keys hidden until
coins are spent, with draft proposals expected by
the end of January 2027; that Binance's migration
to NIST post-quantum standards is under way and
expected to finish by early January 2027; and
that the Post-Quantum Support Program commits at
least US$ 10 million. The post confirms Binance
will refresh its proof of reserves after the
migration — the refresh has still not landed.
Galaxy Research's independent count, reported by
Decrypt via Coinvote, traces 340,525.76 BTC moved
to eight new SegWit addresses (largest single
source ~248,597 BTC, 73% of the funds, from one
address), and its count of quantum-exposed bitcoin
fell 3.7% over the week to below 7 million BTC —
converging with the Binance Research figure and
with the ForkLog/21Shares range recorded in round
73 (6.89–7.07 million BTC).

**River — the migration is confirmed complete,
and the reserve page updated.** River moved
32,231.62 BTC on 4–5 December into nine new
SegWit addresses (two principal addresses with
~20,000 and ~10,000 BTC; the other seven divide
the rest), and by 6 December the company confirmed
the migration complete and updated its
proof-of-reserves page to the new addresses; all
nine destination addresses were matched against
the company's published proof-of-reserves
information (coininsider.org). Founder Alexander
Leishman describes a system built around an
underground bunker and security engineering,
developed over a year — "the culmination of over
a year of work to protect client funds against
the next generation of attacks" — and says cold
wallet assets will no longer sit in addresses
whose public keys have already been exposed.
Coverage recorded at ~100.6%: 33,114.43 BTC
against 32,918.09 BTC owed. This closes, in
part, the open item from round 73 (technical
details of the new custody system, promised for
the week of 7 December): the bunker, the
one-year build and the nine-address split are
now on record; the deeper technical details
(multisig structure, key management) are still
unpublished. This is River's second reserve
reshuffle in 2026 (the first in August).

**Backpack — the daily snapshot moved, for the
first time since round 53.** Read live in the
same browser task: snapshot "Dec 10, 2026" (Next
button disabled), total ratio **100.57%** (was
100.45% on 9 December), customer **US$
403,429,325.03** (was US$ 396,889,106.89, +US$
6.54m, +1.65%), Backpack US$ 405,721,962.27 (was
US$ 398,692,600.32, +US$ 7.03m); breakdown USD
35.75% (was 38.16%), BP 33.22% (was 31.88%),
BTC 14.07% (was 13.48%), Other 16.95% (was
16.48%). The page also shows per-asset ratios
(USD 101.28%, BP 100.00%, BTC 100.03%, SOL
100.79%, USDT 100.46%, ETH 101.01%) and the
"OtterSec Verified" seal. Three rounds of
identical figures, then a day of net inflows —
the daily cadence shows the movement as one day,
where a monthly prover would show it as a
month's jump.

**Bitget — the 49th report was announced on 7
December, and round 73 missed it.** The Bitget
Blog press release of 7 December 2026 announces
the November update as Bitget's 49th proof-of-
reserves report: coverage expanded to **47 asset
categories** (from 19 in September 2026 and 4
when monthly disclosures began in December
2022), overall reserve ratio **124%**, BTC 127%,
ETH 103%, USDT 114%, USDC 119%; snapshot at
midnight on 13 November 2026 (UTC+8); held
34,343.04 BTC, 230,462.75 ETH, 861,904,718.19
USDT (the remaining assets were not verified
this round — the search summary cut the list).
Reserves rose 11.6% for BTC, 7.0% for ETH and
45.9% for USDC against the previous disclosure.
New categories include BGBTC, rMSTR and PAXG.
Round 73 recorded the 49th correctly as the
latest report but did not see the 7 December
announcement or its content. The 50th report is
still unpublished. (Note: Crypto Economy lists
the latest Bitget report as 12 November 2026 —
the report date on the page; the public
announcement is 7 December. A secondary review
(kelvinwang.info) states the latest snapshot on
the official page is 21 October 2026, but its
page check is dated 24 October 2026, before the
7 December announcement, so the figure is stale
and does not conflict.)

**OKX — the 50th report is still unpublished:
sixth verification.** Read live in the same
browser task: still the 49th proof of reserves —
"US$ 33,87 bilhões em 21 ativos, com US$ 27,82
bilhões em BTC, ETH, USDT e USDC" — verification
date 1 November 2026, 12:00 AM (UTC+8); the
previous is 3 October 2026. Ratios in whole
numbers, decomposition identical to round 73:
BTC 108% (account 156,609; wallet 169,755 =
exchange 162,592 + third-party custody 7,163);
ETH 101% (1,916,904; 1,926,698 = 1,872,214 +
54,484); USDT 106% (7,955,760,726;
8,466,968,379 = 8,265,265,024 + 201,703,355);
USDC 100% (1,849,091,337; 1,849,385,837 =
1,557,309,806 + 292,076,031). The 50th report is
now 40 days after the 31 October file, against
the monthly pattern. CryptoKeyhole's node saw
180,529 BTC at OKX's listed addresses at 07:00
UTC on 10 December (180,462 at 10:00 UTC)
against 162,592 declared at 31 October, and
1.15M ETH against 1.87M declared — live
balances against a 31 October statement, as in
round 73.

**Bybit — snapshot-date correction, and the 44th
still unpublished.** The latest Bybit report is
the Hacken verification of the **24 November
2026** snapshot, report dated 4 December,
covering 50 assets all above 100%, with USDe
still omitted (round 73 recorded the snapshot as
01/12; 1 December was the report's publication
date, not the snapshot date — crypto.news and
mempoolbrief, 1 December 2026; Vault Capital).
User balances in the 24 November snapshot: BTC
~65,200 (+13.56% from the 27 October snapshot),
ETH ~584,100 (+4.56%), USDT ~3.239bn (−2.15%);
USDe, ~549m in customer balances at 27 October,
is absent with no stated reason, and the token
remains listed. The 44th report is still
unpublished (second verification). The exact
report number of the latest (43rd, per round 73)
was not re-verified against a primary source
this round.

**Kraken — unchanged.** Read live in the same
browser task: snapshot "September 30, 2026";
the selector lists quarterly audits back to 31
December 2021; ratios unchanged (BTC 103.2%,
ETH 100.7%, SOL 101.7%, XRP 102.7%, ADA 100.9%,
USDC/USDT 105%+, USDG 103.9%). The next audit
is expected around 31 December 2026.

**The trackers still disagree with each other.**
On OKX the same day: AutoSignal US$ 25.94bn
(US$ 24.36bn excluding OKB) at 11:29 UTC on 10
December, against DefiLlama US$ 23.378bn as of
6 December and US$ 24.408bn as of 7 December —
different address sets, as in round 73. On
Bybit: AutoSignal US$ 12.05bn against
CryptoKeyhole US$ 7.91bn at 07:00 UTC on 10
December (73,969 BTC, 489,640 ETH, US$ 3.47bn
stablecoins). CryptoKeyhole's Binance node reads
US$ 44.4bn (294,686 BTC) at 07:00 UTC on 10
December, against US$ 44.6bn (296,349 BTC) on 9
December — but its lists are still 04/11 and
07/11: the tracker remains frozen, and only the
balances at the listed addresses move.

**The Brazilian clock: the first C212 was
delivered.** The first mandatory transmission of
Document C212 / ACAM212 (operations from 3
November 2026, IN BCB 693/2025 as amended by IN
BCB 756/2026, Resolução BCB 574/2026) happened
on 4 December 2026, and the CADOC 5710 for the
30 November base was due 7 December (monthly,
five business days, IN BCB 713/2026); CADOC
5711 runs daily with a three-business-day
deadline. The 270-day authorisation window
closed 30 October 2026. No new normative
instruction under article 90-B was found in
this round's searches. The clock now reads 21
days to 1 January 2027 (correcting the round-84
count of 22).

### 9.5.18 Tenth pass — December 2026: the custody details arrive, the report number is corrected, and the headline disagrees with the page

Research round 94 (10 December 2026) revisited the
proof-of-reserves practice ten hours after round 84.
The four live pages had not moved — Binance, Kraken,
OKX and Backpack show exactly the figures of the
morning — but the day still produced new facts: the
custodian published the technical details it had
promised, a report number was corrected by four
independent sources, the December publication date
was pinned down, the October hack was covered in
full, and the secondary coverage of the December
snapshot disagreed with the page itself.

**Binance — sixth live verification: same
snapshot, same Merkle root, same figures as the
morning.** The proof-of-reserves page was read
live on 10 December 2026, 21:37 UTC (browser task
889b7eec-cdb1-552d-a1c8-959bc61bcc1a). It still
shows Audit Time "01/12/26 00:00:00 UTC | BTC
Block Height 978255", zk-SNARKs, and the same
Merkle root hash
03ccd8acf1d5bdbf6c41a21c8e9ed514f30132e8cf106e34f19c274a56732f9d.
The selector's latest date is still 01/12/26; the
next is 12/11/26 (block 975493). **No
post-migration refresh — sixth live verification.**
The BTC figure has not moved again — on-chain
wallet balance 675,638.804, Exchange Balance
668,393.219, third-party custody 7,245.585, net
account balances 674,902.034, ratio 100.11% —
identical, figure for figure, to the round-63,
round-73 and round-84 reads. The other ratios are
unchanged: ETH 100.58% (net 3,684,880.611;
on-chain 3,706,200.645 = exchange 3,662,736.96 +
custody 43,463.685), USDT 102.80% (net
24,995,821,758.445; on-chain 25,694,756,277.924 =
exchange 25,418,822,509.695 + custody
275,933,768.229), USDC 100.16% (net
5,681,532,466.812; on-chain 5,690,443,720.591 =
exchange 5,656,151,726.117 + custody
34,291,994.474), BNB 100.23% (net 43,039,854.113;
on-chain 43,139,629.51 = exchange 42,634,649.604 +
custody 504,979.906), SOL 106.04% (net
24,405,595.18; on-chain 25,879,832.164 = exchange
25,743,305.839 + custody 136,526.325).

**The December report was published on 7
December — and the headline disagrees with the
page.** PANews and BlockBeats, both 7 December
2026, report the December update: BNB 100.23%,
BTC 100.15%, ETH 100.58%, USDT 102.80%, USDC
100.16% — with ad-hoc-news adding SOL 106.04%,
XRP 100.33%, WBETH 121.74% and USD1 105.20% for
the same assessment. The BTC figure does not match
the page: the page, read live twice on 10 December
(11:37 UTC in round 84 and 21:37 UTC in this
round), shows 100.11% with internally consistent
balances — 675,638.804 / 674,902.034 = 100.109%.
The page is the primary source and wins; the
100.15% is recorded as an unresolved discrepancy,
not adopted as fact. All four secondary sources
agree with each other, which suggests a common
origin (the image in the official Chinese-language
account's post, or an earlier read). A candidate
mechanism, unverified: Vault Capital observed that
on 8 December the page's date and Merkle-root
fields "came back empty, because the content loads
dynamically". Binance's own FAQ confirms the
cadence behind the dates: the user snapshot is
taken on the 1st of every month at 00:00:00 UTC
and the result is released by the 7th of the same
month; the current verifier tool is version 1.2.1
(cycle 2026-08-01 to current).

**The October hack is covered in full.** Tyrian
Trade (3 December 2026) reports that Binance
finished covering 100% of the user assets affected
by the 29 October 2026 hot-wallet breach —
approximately US$ 6.3bn in unauthorised outflows
across 10 blockchains — funded through more than
US$ 6.34bn reserved across the corporate treasury,
the Secure Asset Fund for Users (SAFU) and the
futures insurance fund, alongside roughly US$ 3bn
frozen on-chain with law enforcement and stablecoin
issuers. The December snapshot is the first proof
of reserves published after that coverage was
completed, and its ratios still read above 100%.
AInvest (6 December 2026) adds that SAFU now holds
US$ 500m in USDC against a US$ 1bn target, with no
timetable for a refill, and that the 12 November
snapshot listed 687,900 BTC, 3.48m ETH, 24.3bn
USDT and 42.95m BNB. No dates are set for the
post-migration proof-of-reserves refresh; Binance
says it is still assessing the timeline of each
workstream and will publish a roadmap, milestones
and a first progress report.

**River published the custody details — the open
item from round 84 closes.** The announcement,
distributed via GlobeNewswire on 10 December 2026
and published on River's own site ("Introducing
River's new custody system"), describes a 3-of-3
multisig: moving funds requires all three signers;
each signer uses an independent hardware supply
chain and is duplicated across geographies; keys
are kept in underground bunkers and high-security
facilities across multiple locations, guarded and
monitored around the clock; custody is entirely
in-house, with no third-party custodians; River
says it has never lost bitcoin or suffered a data
breach since its founding in 2019. The move of
~32,231 BTC on 5 December into nine new SegWit
addresses is confirmed as the migration into this
system, made to keep the public keys of
cold-storage addresses from being exposed. The
details are published, not independently verified;
the next monthly proof of reserves is the test of
whether the new addresses appear in it with the
same balances. The proof-of-reserves page itself
was updated to the new addresses on 6 December
(round 84).

**Bybit — the report number is corrected: the
latest is the 42nd, not the 43rd.** Four
independent sources covering the 1 December 2026
disclosure — Wu Blockchain via crypto.news
(quoted by CoinMarketCap), Analytics Insight, q323
and Coinokc — all call it the 42nd report, snapshot
24 November 2026, USDe omitted. Round 73 had
assumed the 43rd without primary verification and
round 84 left the number unverified; the next
report is therefore the 43rd, not the 44th as
rounds 73 and 84 recorded. The 24 November
snapshot itself is unchanged: user BTC ~65,200
(+13.56% from the 27 October snapshot), ETH
~584,100 (+4.56%), USDT ~3.239bn (−2.15%); USDe,
~549m in customer balances at 27 October, is
absent with no stated reason, and the token
remains listed. Hacken's October verification
covered 50 assets, all above 100%, and more than
65 million liability holders.

**OKX — seventh verification, still no 50th
report.** Read live in the same browser task: the
banner still reads "Nossa 49ª Prova de reservas:
US$ 33,87 bilhões em 21 ativos, com US$ 27,82
bilhões em BTC, ETH, USDT e USDC"; verification
date 1 November 2026, 12:00 AM (UTC+8); the
previous is 3 October 2026. Ratios and balances
are unchanged: BTC 108% (account 156,609; OKX
wallet 169,755 = exchange 162,592 + third-party
custody 7,163), ETH 101%, USDT 106%, USDC 100%;
also shown: XRP 107%, DOGE 101%, SOL 105%, OKB
100%. The exact ratios behind the rounded display,
computed by backcom.io from the page: BTC 108.39%,
USDT 106.43%, ETH 100.51%, USDC 100.016% — the
USDC surplus is 0.016% of account assets. It is
now 40 days since the 31 October file, against a
monthly pattern. Crypto Economy's last verification
(10 December 2026) still lists 1 November 2026 as
the latest report.

**Bitget — still no 50th report, and the official
page shows no data.** Crypto Economy's last
verification (10 December 2026) still lists 12
November 2026 (49th; snapshot 13 November UTC+8).
The official proof-of-reserves page, as crawled
(updated 2026-12-10T20:20:11Z), displays "Total
reserve ratio 0%", "Reserves to be synchronized",
"Merkle Tree root node hash value --" and "No
reserve data available yet" — against the 7
December blog announcement of the 49th report (47
assets, 124% overall). The page state was observed
via search, not read live this round; it may be a
transient synchronisation state and is recorded as
observed, not as a fact about the report.
kelvinwang.info (10 December 2026) puts Bitget's
on-chain vault at US$ 5.32bn (DefiLlama) — BTC
23.9%, USDT 19.4%, USDGO 12.7%, BGB 8.6%, BTW
8.2%, WETH 3.5% — down 17.4% (−US$ 1.1bn) in 30
days, with a 30-day net inflow of +US$ 57.3m; the
reserve ratio remains 127.43% (12 November report).
Its claim that "the latest snapshot on the official
page is from October 21, 2026" is outdated (the
page check cited is from 24 October, before the 7
December announcement).

**Kraken — unchanged.** Read live in the same
browser task: snapshot "September 30, 2026"; the
selector lists quarterly audits back to 31 December
2023 in the live read (31 December 2021 in round
84 — the selector's tail was not fully expanded
this round); ratios unchanged (BTC 103.2%, ETH
100.7%, SOL 101.7%, XRP 102.7%, ADA 100.9%,
USDC/USDT 105%+, USDG 103.9%). No new audit since
30 September 2026; the next is expected around 31
December 2026. Kraken announced on 4 December 2026
that it has conditional approval from the Office of
the Comptroller of the Currency (jorgai.com, read 9
December 2026). One tension, recorded as reported
without resolving: Kraken's regulation page says it
publishes a proof twice a year with The Network
Firm LLP, against the quarterly commitment recorded
elsewhere.

**Backpack — same snapshot, table read in full for
the first time.** Read live in the same browser
task: snapshot "Dec 10, 2026" (the "Next" button
disabled); total ratio 100.57%; customer US$
403,429,325.03; Backpack US$ 405,721,962.27; asset
breakdown USD 35.75%, BP 33.22%, BTC 14.07%, Other
16.95% — all identical to round 84, with the
"OtterSec Verified" seal. The per-asset table was
read in full (49 assets): USD 101.28%, BP 100.00%,
BTC 100.03%, SOL 100.79%, USDT 100.46%, HYPE
100.01%, ETH 101.01%, MET 100.00%, NEAR 100.06%,
XRP 100.02%, PAXG 100.00%, SUI 100.09%, ZEC
100.49%, JUP 100.00%, BNB 100.50%, PYTH 100.00%,
DOGE 100.03%, MON 101.73%, PUMP 100.01%, JTO
100.00%, UNI 100.17%, W 100.00%, TRX 134.49%,
LINK 100.19%, ENA 100.39%, AAVE 100.27%, XPL
100.02%, ONDO 100.36%, SEI 100.21%, GEOD 100.00%,
LDO 100.07%, ZRO 101.03%, SHIB 100.06%, WIF
100.00%, TRUMP 100.06%, BONK 102.74%, PENGU
100.24%, PEPE 101.01%, RENDER 100.01%, RAY
100.01%, APT 100.25%, KMNO 100.02%, WLFI 100.09%,
STRK 100.59%, WLD 100.35%, SKR 100.02%, POL
104.60%, BPUSD 200.00%, GLXY 0.00% (zero
balances). Dollar balances: USD $146,095,316.78;
BP $134,028,432.43; BTC $56,787,560.20; SOL
$32,005,551.28.

**The trackers still disagree with each other —
and their values moved during the day.** On OKX:
AutoSignal US$ 25.73bn (US$ 24.16bn excluding
OKB) at 18:04 UTC on 10 December, against US$
25.94bn at 11:29 UTC the same day, with a net
outflow of US$ 22.69m in 24 hours; DefiLlama US$
23.378bn as of 6 December and US$ 24.408bn as of
7 December — different address sets, as in round
73. On Bybit: AutoSignal US$ 12.05bn against
CryptoKeyhole US$ 7.91bn at 07:00 UTC on 10
December (73,969 BTC, 489,640 ETH, US$ 3.47bn
stablecoins). CryptoKeyhole's Binance node reads
US$ 43.9bn (292,773 BTC) at 19:00 UTC on 10
December, against US$ 44.4bn (294,686 BTC) at
07:00 UTC — but its lists are still 04/11 and
07/11: the tracker remains frozen, and only the
balances at the listed addresses move. On OKX the
node reads 180,117 BTC at 19:00 UTC (180,188 BTC
at the end of the day) against 162,592 BTC stated
on 31 October; the latest list is still 31 October
2026, 12,916 addresses.

**The Brazilian clock: the 2027 structure comes
into focus.** Blue Consult (1 December 2026)
explains that Resolução BCB 589/2026 (23 September
2026, DOU 25 September) removes the periodicities
from article 88 of Resolução BCB 520/2025 and
extends the reporting duty to eligible institutions
in the form the Banco Central regulates; that
article 90-A requires the data from the start of
the service (art. 21) or immediately for firms
already operating (art. 22); that Voto 108/2026 of
22 September 2026 explains the change; and that
unhosted AML reports start on the 1st business day
of January 2027 (Resolução BCB 591). This reframes
round 84's open item: the instrument to watch is
not only a new normative instruction under article
90-B, but the regulation under Res. 589 that will
set the form and reach of the extended duty. No new
instruction under article 90-B was found in this
round's searches. The first C212 was delivered on
4 December 2026 and the CADOC 5710 for the 30
November base was due 7 December (round 84). The
clock now reads 21 days to 1 January 2027.

### 9.5.19 Eleventh pass — December 2026: the daily snapshot moves, the empty page locks, and fifty months prove persistence, not solvency

Research round 104 (11 December 2026) revisited proof of
reserves ten hours after round 94. The monthly pages had
not moved — Binance, OKX and Kraken show exactly the
figures of the previous evening — but the one daily
prover did, an empty page became a locked page, and
three dated publications the earlier rounds had not
recorded change what the practice section must say.

**Backpack — the daily snapshot moved to 11 December.**
Read live on 11 December 2026, 07:37–07:38 UTC
(backpack.exchange/reserves): snapshot "Dec 11, 2026",
reserve ratio **100.18%**, customer balance
US$ 388,325,835.09, Backpack balance
US$ 389,042,695.46; breakdown USD 36.97%, BP 32.66%,
BTC 13.72%, Other 16.64%; "OtterSec Verified" seal
shown. Against the 10 December snapshot of round 94
(100.57%; customer US$ 403,429,325.03; Backpack
US$ 405,721,962.27) the customer total fell about
US$ 15.1m in a day and the ratio fell 0.39 points —
the daily cadence makes both the movement and the
thinning cushion visible within a day, which no
monthly prover in this log does. Per-asset outliers
persist: TRX 134.51%, BPUSD 200.00% (wallet 1,
balance 0), GLXY 0.00% (all values zero), POL
104.61%, BONK 102.74%; the rest sit between 100.00%
and 100.80% (USD 100.21%, BP 100.00%, BTC 100.03%,
SOL 100.80%, USDT 100.48%).

**Bitget — the empty page, verified live, now locks.**
Round 94 recorded the official page showing "Total
reserve ratio 0%", "Reserves to be synchronized" and
"No reserve data available yet" from a search crawl,
explicitly not verified live. Read live this round
(bitget.com/promotion/proof-of-reserves, 11 December
2026, 07:37 UTC), the first load showed exactly that
state — 0%, Merkle root "--", no snapshot selectable,
no report number or date — and the page then
redirected to the login page; two further attempts
also ended at login. No login was made. The open item
closes with a worse answer than the crawl suggested:
the public page is not merely empty, it is no longer
publicly readable past the first load. A proof that
requires an account is not a public proof.

**HTX — fifty consecutive months, and what they do
not prove.** AInvest (9 December 2026), "HTX's 100%
Reserve Claim Rests on a 3.5% Cushion", reports that
HTX's December post marks **50 consecutive months**
of Merkle-tree proof of reserves, all eight tracked
assets at least 100% backed, with no per-asset
figures in the post itself. The November disclosure
(snapshot 1 November, via PANews) read BTC 102%, ETH
101%, TRX 107%, USDD/USDs 105%, HTX 102%, XRP 105%,
DOGE 101%, SOL 105% — a simple average of 103.5%.
AInvest's analysis, attributed and not adopted as a
solvency claim here, is the point for this log: the
ratio counts tickers, not custody or credit quality;
in the June report 49.8% of claimed BTC was a
related-party wrapped token and 70% of claimed ETH
sat with an unnamed third party; Protos reported a
September claim of 360,949.90 USDS at an address
holding zero at the stated block height; the auditor
is not named. Fifty months measure persistence of
the ritual, not safety — the longest unbroken
disclosure streak in this log coexists with the
least verifiable asset composition.

**DDSC — an oracle feed is not a proof of reserves.**
Adbytes.Media (11 December 2026, 05:05 UTC), reporting
Pluang, says DDSC, a UAE-dirham stablecoin issued on
ADI Chain, integrated Chainlink Proof of Reserve and
Data Streams and selected CCIP (liveness unconfirmed);
Crowe is said to provide monthly accounting
attestations whose scope, methodology and assurance
standard are not described; reserve composition,
redemption terms and regulatory permissions are not
established by the report. The distinction matters
for BankProof: a feed that publishes a reported
reserve number on-chain, a price stream, and a
cross-chain messaging protocol are three different
instruments, and only an attestation over the
off-chain assets — with stated scope — speaks to
backing. Publishing a number is not proving it.

**Brazil — 120 applications, no licence, confirmed by
a second source.** CriptoMedios (5 December 2026),
reading the Banco Central's official lists as of
3 December 2026, reports **120 SPSAV applications:
119 under examination, one rejected (Higherway Tech
Soluções), none approved** — 73 intermediaries, 46
brokers, one custodian — unchanged since 6 November;
the article-22 list of already-authorised institutions
grew from 24 to 25 with the entry of the exchange
house OZ. This independently confirms the figures
Vault Capital published from the 4 December list.
CriptoMedios also records that on 23 November 2026
the Banco Central authorised Binance's local broker
for the foreign-exchange market, which does not
replace the pending SPSAV licence. With 20 days to
1 January 2027, the regime that will extend reserve
reporting to eligible institutions (Resolução BCB
589/2026, §9.5.18) still has no licensed SPSAV to
report under it; the 119 operate under the transition
rule and the Banco Central's 9 November note, not
under a licence. No new normative instruction under
article 90-B was found in this round's searches.

**Trackers moved; the monthly pages did not.**
CryptoKeyhole at 03:00 UTC on 11 December 2026 reads
292,733 BTC at Binance's published addresses (292,773
at 19:00 UTC on 10 December), 180,855 BTC at OKX's,
and US$ 7.72bn at Bybit's; its address lists remain
frozen (Binance 4/7 November, OKX 31 October, Bybit
23 September). Dave Manuel's monitor, from DefiLlama
balances as of 10 December 2026, puts the 25 largest
exchanges at US$ 188bn in known wallets, with Bitget
down US$ 246m (−5.0%) in 24 hours — a different
address set from every other tracker in this log, and
recorded as such. Binance (01/12/26 snapshot, block
978255, same Merkle root, BTC 100.11%), OKX (49th
report, November 2026, US$ 33.87bn, no 50th) and
Kraken (30 September 2026) were re-read live and are
unchanged; no 43rd Bybit report and no 50th Bitget
report was found.


### 9.5.20 Twelfth pass — December 2026: the coins move, the proof page does not, and the 43rd report was there all along

Research round 114 (11 December 2026) revisited proof of
reserves ten hours after round 104. The monthly pages are
byte-for-byte the same figures; what changed is underneath
them — the largest tracked bitcoin balance in this log
moved in four transactions at 11:32 UTC — and one open
item from round 104 turns out to have been closed eight
days before it was written.

**Binance — 185,901.64 BTC left the published addresses
at 11:32 UTC; the proof page says nothing.** OnchainLens
monitoring, reported 11 December 2026 by PANews and
BlockBeats, recorded about 185,900 BTC (about US$ 8.72bn)
transferred to two wallets as part of the ongoing cold
wallet security upgrade; secondary reports describe four
internal transfers to two addresses published hours
earlier, following a post-incident wallet restoration
announced 10 December. Cexlens' incident page, read
directly, gives the on-chain detail: 11:32:00 UTC, four
bitcoin transfers totalling 185,901.64 BTC (US$ 8.73bn)
to two new addresses (57% to one), flagged 11:35 UTC,
plus 60m USDC in two Ethereum transfers at 12:57 and
15:56 UTC. CryptoKeyhole's node at 17:00 UTC reads
107,417 BTC at Binance's published addresses — against
292,733 BTC at 03:00 UTC the same day (round 104) — a
net −185,166 BTC in 24 hours, covered reserves
US$ 35.5bn, −US$ 8.18bn in 24 hours, and an "unusual
reserve outflow since 11:00 UTC". Its address lists are
still dated 4/7 November 2026, and it notes it stopped
reading Binance's statement endpoint after 7 November
because the endpoint asks automated clients not to use
it. Read live at 17:38 UTC, Binance's own proof page
still shows the 01/12/26 snapshot, block 978255, the
same Merkle root, BTC 100.11% — and no notice of the
migration or of a refresh. So about 63% of the bitcoin
an independent node could see at the published
addresses moved to addresses the published list does
not contain, and every public instrument except the
trackers reads exactly as it did before: the ratio is
unchanged because it is ten days old, and the tracker
"outflow" is indistinguishable, from balances alone,
from a customer run. This is implication 21's window
measured: rotation without an atomically republished,
chained address list makes internal housekeeping and
a drain look identical for as long as the prover stays
silent. No solvency claim is made here either way —
the transfers are attributed to the security upgrade
by the monitors cited, and the receiving addresses'
control is not established by this round.

**Bybit — correction: the 43rd report exists, dated
1 December, and USDe is back in scope.** Round 104
recorded "no 43rd Bybit report found"; that was a
search failure, not an absence. Mempool Brief
(Vasquez, 3 December 2026), via TokenPost, and
convergent secondaries (CoinCentral, Gate News citing
Wu Blockchain, 3 December) report the 43rd disclosure
with a 1 December snapshot: user BTC about 66,800
(+2.47%, +1,611 from 24 November), ETH about 637,400
(+9.11%, +53,240), USDT about 3.008bn (−7.13%, about
−231m), and USDe about 737m (+34.39% from 27 October,
the only valid comparison, because the 24 November
table carried the 27 October USDe figure unchanged).
Two open items close: the 43rd report is published,
and the USDe scope that shrank in the 42nd report
(§9.5.18, implication 18) is restored — but restored
without a stated reason for either the removal or the
return, and with a five-week comparison window beside
one-week windows for the other assets. Scope that
leaves and returns silently is still silent scope
change; the correction also stands as a method note
for this log: "not found" must record the search, not
assert the absence.

**Brazil — the December calendar is now explicit, the
rule still is not.** Blue Consult (December 2026),
"Prova de reservas em 01/01/2027: o que preparar em
dezembro", read via search this round, works the
IN BCB 713/2026 calendar through the regime change:
document 5710 (proof of reserves and staking) for
November was due 7 December 2026; the last base date
under the current rules is 31 December 2026; the
rewritten regime (Resolução BCB 589/2026, arts. 90-A
and 90-B) takes effect 1 January 2027, with the
5711 for 31 December due 6 January and the 5710 for
December due 8 January 2027 — filings for a December
base date, sent under a January regime whose form
and periodicity the Banco Central had still not
published when the article was written. No new
normative instruction under article 90-B and no first
SPSAV approval was found in this round's searches;
20 days remained to 1 January at round 104, now 20
days to the base date and the gap is unchanged. A
proof regime whose December filings land in January
under unpublished rules is implication 17 with dates
attached.

**Re-verified unchanged (not new facts).** Read live
17:37–17:38 UTC: Backpack still shows the 11 December
snapshot of round 104 (100.18%, customer
US$ 388,325,835.09, Backpack US$ 389,042,695.46; GLXY
0.00%, BPUSD 200.00%, TRX 134.51%); OKX still the 49th
report, 1 November 2026 verification, US$ 33.87bn, no
50th (41 days after the 31 October file); Kraken still
30 September 2026 (BTC 103.2%, ETH 100.7%); Bitget's
page again loads empty (0%, "No reserve data
available yet") and redirects to login — no 50th
report found, the 49th (November, 124% over 47
assets, announced 7 December) remains the latest.
River's next monthly proof after the December
migration is still pending; its 10 December custody
announcement was already recorded in §9.5.18.

### 9.5.21 Thirteenth pass — December 2026: the destinations were announced, one key was exposed anyway, and 604,431 BTC moved in a week

Research round 124 (12 December 2026, ~00:06
America/Sao_Paulo) revisited proof of reserves about ten
hours after round 114. Two sources published on
11 December and read directly this round — Galaxy
Research's weekly brief and OnchainBeat's updated
migration account — correct one premise of §9.5.20,
add a failure inside the migration itself, and put a
measured total on the week.

**Correction — the two destination addresses were
announced before the move; the proof page still was
not the announcement.** §9.5.20 recorded secondary
reports of "two addresses published hours earlier" but
left the receiving addresses' control "not established
by this round". OnchainBeat (updated 11 December 2026
13:34 UTC, read directly) gives the primary timing:
Binance listed the two new BTC destination addresses in
a post on X at 04:16 UTC on 11 December, as a reply to
its 6 December list of ten — about seven hours before
the four transfers confirmed at 11:32 UTC in block
979,677 (two of 52,950.8 BTC to the larger address,
105,901.6 BTC held at 13:25 UTC; 50,000 + 30,000 BTC
to the smaller, 80,000 BTC, never spent; 231 inputs
from 34 older pay-to-script-hash addresses). The
12 addresses Binance has named held 526,428 BTC at
13:25 UTC (340,526 on the 6 December list, 185,902 on
the two new ones), and Binance launched a
Post-Quantum Security Hub at 12:28 UTC the same day.
So implication 24's timing requirement was half met:
the new list was published before the move, but on a
social post, not in or chained to the proof — the
proof page read live in round 114 still showed the
1 December snapshot with no migration notice, and
CryptoKeyhole's node at 02:00 UTC on 12 December still
reads only the old lists (107,347 BTC, covered
reserves US$ 35.6bn, "unusual reserve outflow since
11:00 UTC on 11 Dec", address lists dated 4/7
November 2026). Announcement in the wrong artefact is
still ambiguity for anyone verifying from the proof.

**The test spend that exposed the key the migration
exists to hide.** OnchainBeat's on-chain check: the
larger new address received 0.01 BTC at 03:23 UTC on
11 December and spent it at 03:59 UTC, sending
0.005 BTC back to an address that later funded the
move. Spending from a native SegWit address publishes
the public key in the witness data, and that key
hashes to the address that then received 105,901.6 BTC
— so more than half of the 11 December batch now sits
at an address whose key has been on-chain since about
seven and a half hours before the bulk transfer,
contrary to the stated plan (new addresses "whose
public keys have never appeared on-chain", Binance
5 December, as reported). The 6 December batch handled
its test differently: the only listed address that
spent passed a 0.1 BTC test to another listed address
on 5 December and held nothing afterwards; the other
nine have not spent. Binance's posts, as read, do not
say why the larger address was used after its test
spend or whether those coins will move again. A
rotation proof must therefore attest a negative —
this address has never spent — and a test transaction
is exactly how that negative gets destroyed. River's
contrast, in Galaxy's account below: nine new
addresses, 0.0001 BTC test deposits received two days
earlier, not one has spent; and River's own
documentation, as reported in earlier rounds, avoids
proof-of-control spends on cold addresses precisely
because they reveal public keys. Control proof and
key hiding pull in opposite directions; the proof
object has to state which one it chose, per address.

**Galaxy Research, 11 December: at least 604,431 BTC
moved since 2 December; quantum-vulnerable share
36% to 33%.** Galaxy's weekly brief (Thorn,
11 December 2026, read directly) counts five entities
alone moving at least 604,431 BTC — more than 3% of
supply — mostly from reused addresses to fresh ones
since the 2 December NSA alert, cutting the share of
supply it counts as quantum-vulnerable from 36% to
33%. Binance is the largest share (340,525 BTC on
6 December; the brief, written before or without the
11 December batch in its Binance paragraph, says the
exchange "would update its proof of reserves to
account for the moves in the coming days"). Upbit
announced on 10 December that it had completed an
internal cold-storage transfer, giving no amount, no
address and no transaction; early estimates ranged
from about 18,000 to 186,939 BTC, and Galaxy tracked
200,940 BTC leaving 12 addresses for 14 with no prior
history — an announcement with no verifiable content,
quantified only by a third party. River moved
32,231.62 BTC on 5 December to nine new addresses
(20,000 + 10,000 BTC to the two named in advance, the
rest to seven others; test deposits two days earlier;
none has spent). An address attributed to Boerse
Stuttgart Digital now holds 26,983.5 BTC in addresses
with no exposed key, moved in waves since 28 October,
almost half between 3–10 December. Between 2–9
December an early miner moved 19,860 BTC from 397
block rewards mined in 2009–2010, with no evidence of
sending coins to exchanges. Coinbase is reported as
saying it would migrate custodied bitcoin by
19 January, with 85% of remaining assets in
quantum-proof addresses by 28 February (year as
reported in the brief's context; not independently
verified this round). The brief also records a
post-quantum signature design outline (SHRINCS) and a
full BIP draft published that week, adding
cryptography without deprecating existing address
types. None of this is a solvency claim about any
named entity; the figures are Galaxy's and
OnchainBeat's, attributed.

**Re-verified unchanged (not new facts).** No OKX
50th report found: CryptoKeyhole's OKX list is still
the 31 October 2026 file (179,370 BTC seen at
02:00 UTC on 12 December against 162,592 stated,
110% — different sets, as its page warns). No Bybit
44th report found (43rd, 1 December snapshot, remains
latest in searches; node reading 73,946 BTC at
02:00 UTC, list dated 23 September 2026). No new
Brazilian normative instruction under article 90-B
and no first SPSAV approval found; the December
calendar of §9.5.20 (5711 due 6 January 2027, 5710 due
8 January 2027, form/periodicity unpublished) stands.
Backpack, Kraken and Bitget pages were not re-read
live this round; their round-114 state is not
re-asserted here.

### 9.5.22 Fourteenth pass — December 2026: the batch is declared complete, the pronoun is not verifiable, and only part of the coins reappear in the old lists

Research round 134 (12 December 2026, ~09:36
America/Sao_Paulo) revisited proof of reserves about
nine and a half hours after round 124. One dated
statement and one tracker reading changed the state;
one open item from round 124 (the Coinbase dates)
closes against reporting of the primary post.

**He Yi, 12 December: this round of the wallet
reorganisation is complete; further batches are
scheduled.** PANews (published 12 December 2026
11:19 UTC, read directly), corroborated by TokenPost
(11:13 UTC) and CoinNess (12 December), reports
Binance co-founder He Yi's post: the phased wallet
consolidation is under way, this round's funds have
all been dispersed through the dispatch process into
the previously disclosed cold-storage address cluster,
and "the balances of the relevant addresses have been
zeroed out", with on-chain data publicly verifiable.
The consolidation will continue in batches, with
further scheduled batches to come; quantum resistance
is a long-term, systematic engineering effort advanced
in parallel; she understands but does not agree with
peers' over-interpretation, and specific progress
should follow official announcements. What the
statement, as read, does not give: any amount, any
address, any date for the next batch, and — the
load-bearing omission — which addresses "the relevant
addresses" are. CoinNess renders them as the legacy
addresses; TokenPost as the addresses the funds moved
out of; neither reading can be checked against a list
the statement does not publish. In particular nothing
in it says whether the 105,901.6 BTC at the
exposed-key destination of §9.5.21 moved again. A
completion claim whose subject is a pronoun is not
verifiable, however public the chain is: the verifier
is told that *some* set is now zero and must guess
the set.

**The tracker sees a partial return into the old
lists, and the proof artefact still does not move.**
CryptoKeyhole, read directly with readings at
12:00 UTC on 12 December: 128,454 BTC at the
addresses Binance publishes as its own, covered
reserves US$ 36.7bn, net flow +US$ 1.10bn over
24 hours (bitcoin +19,972 BTC in 24 hours) — against
107,347 BTC and US$ 35.6bn with an "unusual reserve
outflow" flag at 02:00 UTC in round 124, a rise of
21,107 BTC in ten hours. The sign has flipped, but
the scale has not closed: 21,107 BTC is about a
ninth of the 185,902 BTC batch of 11 December, and
the address lists the tracker reads are still dated
4/7 November 2026, with Binance's statement endpoint
not read after 7 November; the statement it compares
against is still 685,732 BTC dated 4 November, of
which its node sees 19%. So the morning's picture is
consistent with part of the dispersed funds landing
back inside the previously disclosed set — and with
most of the batch sitting in the 6/11 December
clusters that the published proof lists, as read by
the tracker, still do not contain. He Yi's "previously
disclosed" and the proof's "published" are two
different sets, disclosed in two different artefacts;
only one of them is the proof. No refreshed Binance
proof of reserves was found this round.

**Coinbase dates verified; the schedule has more
steps than the brief carried.** Unchained (Albus,
10 December 2026, read directly), reporting
Coinbase's own dated plan and its chief security
officer's post, closes round 124's open item: all
bitcoin stored on Coinbase quantum-resistant by
19 January 2027 and 85% of assets by 28 February
2027, as close to all assets as possible by the end
of 2027 — with the steps the Galaxy brief omitted:
bitcoin wallet upgrades began 4 December; bitcoin-
style non-staked coins (BCH, DASH, DOGE, LTC, ZEC)
from 14 December; more bitcoin wallets, including
Prime Vault clients', rotating from 16 December;
non-staked ETH, USDC and other network tokens from
6 January; the 28 February target covers the
14 December and 6 January groups; the bitcoin target
depends on Prime and institutional client opt-outs;
most stored bitcoin is already resistant; "resistant"
means single-use keys whose public keys stay hidden,
not full post-quantum cryptography. Coinbase warned
watchers to expect large on-chain transfers and
called them normal upgrade execution — the
announcement-before-the-move pattern of implication
24, applied to a whole quarter's schedule, though
still outside any proof artefact, since Coinbase
publishes no proof of reserves for exchange balances
in the sources read. The primary coinbase.com post
itself was linked by Unchained but not read directly
this round; the dates are verified against reporting
of it, not against the post.

**Re-verified unchanged (not new facts).** No OKX
50th report found: CryptoKeyhole's OKX list is still
the 31 October 2026 file (179,391 BTC seen at
12:00 UTC against 162,592 stated — different sets).
No Bybit 44th found (list still 23 September 2026,
73,982 BTC seen). No new Bitget, Kraken (30 September
2026 snapshot still latest in searches) or River
report found. No Brazilian normative instruction
under article 90-B and no first SPSAV approval found;
the December calendar of §9.5.20 stands. None of this
is a solvency claim about any named entity; figures
are the cited trackers' and reporters', attributed.



### 9.5.23 Fifteenth pass — December 2026: an independent on-chain check fills part of the manifest gap, and the tracker drifts down

Research round 144 (12 December 2026, ~19:36
America/Sao_Paulo) revisited proof of reserves about
ten hours after round 134. The proof artefact still
has not moved; what changed is that a third party did
part of the manifest work implication 26 asked the
prover to do.

**BSCN's on-chain check names the zeroed source —
for this batch.** BSCN (12 December 2026, read
directly) checked the chain behind He Yi's statement
(§9.5.22): the 20,000 BTC Whale Alert flagged as a
deposit was one of seven transfers moving
105,901.6 BTC in block 979,789 at 09:21 UTC; the
source address that sent all 105,901.6 BTC
(`bc1qa3zz79vv...`, as truncated by BSCN) held a
zero balance when checked at about 15:45 UTC; none
of the seven receiving addresses had moved the coins
received; and a scan of every block mined between
10:44 and 15:14 UTC found no new large transfer from
the batch's addresses, so the next scheduled batch
had not yet appeared by mid-afternoon UTC. The
amount is identical to the 105,901.6 BTC held at the
exposed-key destination of §9.5.21, which is
consistent with that balance having moved again on
12 December — but BSCN, as read, does not state that
the source is that same address, so the identity is
recorded as an amount match, not as a confirmed
fact. Either way, the pronoun of §9.5.22 now has one
named member, supplied by a reporter's block scan
rather than by the prover: the verification burden
landed on whoever was willing to scan 4.5 hours of
blocks.

**The surplus, stated in coins.** AInvest
(published 12 December 2026 17:51 UTC, read
directly) restates the 1 December snapshot in units:
675,939 BTC held against 674,902 BTC of customer
balances, a surplus of 1,037 BTC (about US$ 48.6m at
the report's price), so the 340,525.76 BTC migration
is about 328 times the entire surplus. The figures
are the announcement values of §9.5.12/§9.5.16
(100.15%), not the live page's 100.11% after the
300 BTC same-day move; AInvest does not note the
discrepancy. It also reports, via Chainalysis, that
the share of bitcoin value in exposed-public-key
addresses fell from 35.9% to 33% in about a week
across 610,000 transactions — roughly 580,000 BTC
removed industry-wide, of which Binance's 340,526
was close to 60% — and, via Standard Chartered
drawing on Presidio Bitcoin, about 6.5 million BTC
in exposed-key addresses. These are secondary
figures, recorded as reported. The framing point
stands independently of the exact ratio: a
percentage near 100% is a reconciliation, and the
surplus in coins is the quantity a reader can
compare against a migration, a hack, or a day's
withdrawals.

**Tracker drift, lists unchanged.** CryptoKeyhole,
read directly with readings at 22:00 UTC on
12 December: 127,855 BTC at the addresses Binance
publishes as its own (round 134: 128,454 BTC at
12:00 UTC; −599 BTC in ten hours), covered reserves
US$ 36.7bn, net flow +US$ 1,000.0m over 24 hours
(bitcoin +20,190 BTC in 24 hours). The address
lists are still dated 4/7 November 2026, the
statement endpoint still not read after 7 November,
and the compared statement is still 685,732 BTC
dated 4 November, of which its node sees 19%. OKX's
list is still the 31 October 2026 file (179,153 BTC
seen at 22:00 UTC against 162,592 stated —
different sets); Bybit's is still 23 September 2026
(73,999 BTC seen). No refreshed Binance proof, no
OKX 50th report, no Bybit 44th, and no new Bitget,
Kraken or River report was found in this round's
searches; no Brazilian normative instruction under
article 90-B and no first SPSAV approval was found
either — the December calendar of §9.5.20 stands.
None of this is a solvency claim about any named
entity; figures are the cited trackers' and
reporters', attributed.


### 9.5.24 Sixteenth pass — December 2026: the destination set is named by a reporter, one fifth lands off-list, and a same-day source misses the sweep

Research round 154 (13 December 2026, ~03:43
America/Sao_Paulo) revisited proof of reserves about
eight hours after round 144. The proof artefact still
has not moved. What is new is the destination
breakdown round 144 lacked, and a cautionary example
of secondary-source staleness.

**The destination set, named — and one member is
off-list.** OnchainBeat (updated 12 December 2026
22:00 UTC, read directly) checked mempool.space
records for the seven linked transactions of block
979,789: 85,901.6 BTC went to six addresses Binance
has published (20,000 BTC to bc1q5kvq…, named
11 December, and 20,000 / 15,000 / 10,901.6 / 10,000 /
10,000 BTC to five addresses on the 6 December list),
while the first transaction sent the other 20,000 BTC
to 1Pzaqw98…, a legacy address on neither December
list. Binance had named that address on X on
19 June 2023 as its new bitcoin cold-wallet address;
of 556 payments received, 481 had been spent, so its
public key is on-chain; it held 35,051 BTC at
21:55 UTC on 12 December and had sent nothing since
the 20,000 BTC arrived. The 12 named December
addresses held 506,428 BTC at 12:50 UTC and the same
at 21:55 UTC, with no transaction in or out after
block 979,789, and bc1qa3zz… still empty. This closes
round 144's open identity item: the zeroed source is
the exposed-key destination of §9.5.21 (bc1qa3zz…),
not merely an amount match. It also qualifies Yi He's
"moved in full into the disclosed cold-storage group"
(§9.5.22): on OnchainBeat's check, 20,000 of
105,901.6 BTC — about 19% — landed on an address
disclosed in 2023, not in the December lists, and
with its key already exposed, the opposite of the
migration's stated purpose. A manifest (implication
26) would have made this a one-line check against the
prover's own set; instead it took a reporter's
mempool.space audit, again.

**A same-day source that missed the sweep.**
QuantOtter (Clara Lindner, 13 December 2026, two
articles read directly) confirms the 11 December
185,901 BTC second wave and Yi He's 12 December
confirmation, but one article states that through
13 December Binance had "neither commented on the
error nor moved the 105,901.64 BTC" and that no
transfers out were verified on 12 or 13 December —
contradicted by the block-979,789 sweep of
12 December recorded above and in §9.5.23; the other
calls the exposed-key claim "unverified", although
the test spend was documented in §9.5.21. Recorded
as a source-quality datum: a dated, confident
secondary source can be a full batch behind the
chain, so BankProof citations should prefer the
artefact (block, address list, signed statement)
over narrative summaries, and date every "as of"
claim to the hour.

**Tracker drift, lists unchanged.** CryptoKeyhole,
read directly with readings at 05:00 UTC on
13 December: 127,582 BTC at Binance's published
addresses (round 144: 127,855 at 22:00 UTC on
12 December; −273 BTC in seven hours), covered
reserves US$ 36.7bn, net flow +US$ 906.4m over
24 hours; lists still dated 4/7 November 2026,
statement still 685,732 BTC dated 4 November, node
sees 19%. OKX list still 31 October 2026 (179,139
BTC seen vs 162,592 stated — different sets); Bybit
list still 23 September 2026 (74,017 BTC seen). No
refreshed Binance proof, no OKX 50th report, no
Bybit 44th, and no new Bitget, Kraken or River
report was found in this round's searches; no
Brazilian normative instruction under article 90-B
and no first SPSAV approval was found either (newest
sources still 3–4 December: 120 applications, 119
under review, 1 rejected, 0 approved) — the December
calendar of §9.5.20 stands. None of this is a
solvency claim about any named entity; figures are
the cited trackers' and reporters', attributed.

### 9.5.25 Seventeenth pass — December 2026: the flow sign flips in six hours, and open interest joins the reserve table

Research round 164 (13 December 2026, ~08:43
America/Sao_Paulo) revisited proof of reserves five
hours after round 154. The proof artefacts still have
not moved; the tracker values have, and two new
secondary sources entered the record.

**Tracker drift, flow sign flipped.** CryptoKeyhole,
read directly with readings at 11:00 UTC on
13 December: 127,289 BTC at Binance's published
addresses (round 154: 127,582 at 05:00 UTC; −293 BTC
in six hours), covered reserves US$ 36.6bn, and net
flow −US$ 142.5m over 24 hours — against +US$ 906.4m
at 05:00 UTC, a sign flip inside one morning, on lists
still dated 4/7 November 2026 and a statement still
685,732 BTC dated 4 November (node sees 19%). OKX:
179,077 BTC seen (round 154: 179,139), list still
31 October 2026, statement 162,592 BTC (110% seen —
different sets). Bybit: 74,084 BTC seen (round 154:
74,017), list still 23 September 2026. The page now
also carries an open-interest-against-reserves table
not previously recorded here: at 11:00 UTC, BTC/ETH
perpetual open interest ÷ on-chain reserves reads
0.37 at Binance (US$ 13.7bn ÷ US$ 36.6bn), 0.16 at
OKX, 0.33 at Bybit and 0.93 at KuCoin, with the
tracker's own caveats — reserves are a lower bound
from published lists, margin is posted in many coins,
and a ratio above 1 would not be a shortfall. That is
a new denominator for the same numerator: a reserve
figure means something different beside the leveraged
claims written against the venue than beside customer
spot balances alone.

**Two new secondary sources.** KriptoTech News,
"Exchange proof of reserves: what the check covers
and misses" (published 8 December 2026, updated
13 December 2026 04:23 UTC, read directly), sets
Kraken (30 September 2026, BTC 103.2%), OKX (49th,
November 2026, BTC 108%) and Binance (reported
7 December 2026, BTC 100.15%) side by side and notes
none of the three pages names an auditing firm;
Kraken's FAQ lists six assets in scope while its
table also shows ADA and USDG ratios, and OKX's page
says both 21 assets (US$ 33.87bn) and "22 coins".
kelvinwang.info's proof-of-reserves comparison (data
fetched 12 December 2026 20:01 UTC, via search)
independently confirms Bybit's latest snapshot dated
1 December 2026 with no liabilities or ratios on the
page — balances only — and Bitget's 12/13 November
snapshot ratios (BTC 127.43%, ETH 103.35%,
USDT 114.37%, USDC 119.28%). No refreshed Binance
proof, no OKX 50th report, no Bybit 44th, and no new
Kraken or River report was found in this round's
searches; no Brazilian normative instruction under
article 90-B and no first SPSAV approval was found
either (newest sources still 3–4 December: 120
applications, 119 under review, 1 rejected,
0 approved; a BCB release of 11 December publishing
the two applicant/able lists was reported by Anvesan)
— the December calendar of §9.5.20 stands. None of
this is a solvency claim about any named entity;
figures are the cited trackers' and reporters',
attributed.

### 9.5.26 Eighteenth pass — December 2026: in-transit coins counted, pledged coins unanswered, and the tracker drifts again

Research round 174 (13 December 2026, ~13:44
America/Sao_Paulo) revisited proof of reserves five
hours after round 164. No proof artefact refreshed;
the tracker values changed again, and two secondary
sources not previously in these docs were read
directly.

**Tracker drift, lists unchanged.** CryptoKeyhole,
read directly with readings at 16:00 UTC on
13 December: 127,087 BTC at Binance's published
addresses (round 164: 127,289 at 11:00 UTC; −202 BTC
in five hours), covered reserves US$ 36.7bn, net
flow −US$ 93.2m over 24 hours (round 164:
−US$ 142.5m), lists still dated 4/7 November 2026,
statement still 685,732 BTC dated 4 November (node
sees 19%). OKX: 178,995 BTC seen (round 164:
179,077), list still 31 October 2026. Bybit:
74,857 BTC seen (round 164: 74,084; +773), list
still 23 September 2026. Open interest ÷ reserves
moved to 0.38 at Binance (round 164: 0.37) and
0.95 at KuCoin (0.93), 0.16 OKX and 0.33 Bybit
unchanged, with the same lower-bound and margin
caveats.

**In-transit counted, encumbrance open.** defee.me,
"How to Read a Crypto Exchange Proof-of-Reserves
Report" (published 9 December 2026, read directly),
works through Hacken's Bybit report (snapshot
1 December 2026 12:00 UTC, dated 2 December, 50
assets, networks on page 7, every listed asset
above 100% on page 36): liabilities counted
positive customer balances only; Hacken reviewed
the Merkle-tree code and reconciled its output
with the liabilities report; control was shown by
small outgoing transactions; the conclusion refers
to a review of loan liabilities, but whether
reserve assets were pledged or subject to
third-party claims is left open, and staking is
mentioned without amounts or unlocking periods.
At the cutoff, 15 million USDe were in transit
from TON to Ethereum; Hacken verified departure
from one Bybit wallet and arrival at another and
counted them in USDe reserves — the only
post-snapshot transfer discussed individually.
Counting in-transit coins is defensible only with
both legs evidenced, as here; the pledged/staked
half has no equivalent evidence in the report as
described.

**Scope history from a second new source.**
StealthEX, "What Is Proof of Reserves?" (11
December 2026, read directly), records Binance's
covered-asset count moving 10 tokens (31 October
snapshot) → 44 (4 November) → 199 (1 December),
the 1 December address file at 1,045 addresses on
61 networks, 7,246 BTC with Ceffu, the futures
insurance fund not shown on the PoR page and the
SAFU BTC address absent from the 1 December list,
and verifier version 1.2.1 covering snapshots from
August 2026. Its BTC line (675,639 held vs 674,902
owed, 100.11%) matches the live-page figure
already recorded, not the 675,939 / 100.15%
headline — a further witness to that divergence.
No refreshed Binance proof, no OKX 50th report, no
Bybit 44th, and no new Kraken report was found in
this round's searches (Kraken still 30 September
2026 in the sources read). None of this is a
solvency claim about any named entity; figures
are the cited trackers' and reporters', attributed.


### 9.5.27 Nineteenth pass — December 2026: the surplus is smaller than the drift at the old lists

Research round 184 (13 December 2026, ~18:44
America/Sao_Paulo) revisited proof of reserves five
hours after round 174. No proof artefact refreshed;
the tracker values changed again, and one secondary
source not previously in these docs was read
directly.

**Tracker drift, lists unchanged.** CryptoKeyhole,
read directly with readings at 21:00 UTC on
13 December: 125,687 BTC at Binance's published
addresses (round 174: 127,087 at 16:00 UTC; −1,400
BTC in five hours), covered reserves US$ 36.6bn,
net flow −US$ 173.3m over 24 hours (round 174:
−US$ 93.2m), lists still dated 4/7 November 2026,
statement still 685,732 BTC dated 4 November (node
sees 18%). OKX: 179,029 BTC seen (round 174:
178,995), list still 31 October 2026. Bybit:
74,708 BTC seen (round 174: 74,857; −149), list
still 23 September 2026. Open interest ÷ reserves:
Binance 0.38, OKX 0.16 and Bybit 0.33 unchanged;
KuCoin 0.94 (round 174: 0.95), with the same
lower-bound and margin caveats.

**A new source reads the thin surplus as normal.**
CryptoRank (published 11 December 2026 22:36 UTC,
read directly 13 December; not previously in these
docs) reports the 1 December snapshot at 100.15%
(12 November: 100.05%), 675,939 BTC against
674,902 owed — a surplus of about 1,037 BTC, of
which 7,246 BTC with third-party custodians — and
customer balances down 13,010 BTC (−1.89%) between
12 November and 1 December, with the caveat that
trading and conversions move net balances without
withdrawals. Its reading: a ratio near 100% is not
inherently distress under a full-reserve custody
model, while PoR still does not establish corporate
capital, unrestricted liquidity or loss-absorption
capacity (PCAOB warning cited). This is a further
witness to the 675,939 / 100.15% headline against
the live-page 675,639 / 100.11% recorded in
§9.5.26. The comparison that matters for BankProof
is scale, not direction: the reported surplus
(1,037 BTC, all networks, 1 December) is smaller
than the five-hour movement at the stale published
lists alone (−1,400 BTC, 16:00–21:00 UTC
13 December) — different sets at different times,
which is exactly why a ratio without its surplus in
units, its address-list vintage and its coverage
cannot be compared across readings. No refreshed
Binance proof, no OKX 50th report, no Bybit 44th
and no new Kraken report was found in this round's
searches (Kraken still 30 September 2026, OKX
still the 49th, in the sources read). None of this
is a solvency claim about any named entity; figures
are the cited trackers' and reporters', attributed.



### 9.5.28 Twentieth pass — December 2026: a four-year-old proof still speaks in the present tense

Research round 194 (13 December 2026, ~23:44
America/Sao_Paulo) revisited proof of reserves five
hours after round 184. No proof artefact refreshed in
the searches; the tracker values changed again, and
two sources not previously in these docs were read
directly.

**Tracker drift, lists unchanged.** CryptoKeyhole,
read directly with readings at 02:00 UTC on
14 December: 125,542 BTC at Binance's published
addresses (round 184: 125,687 at 21:00 UTC
13 December; −145 BTC in five hours), covered
reserves US$ 36.4bn, net flow −US$ 148.9m over
24 hours (round 184: −US$ 173.3m), lists still dated
4/7 November 2026, statement still 685,732 BTC dated
4 November (node sees 18%). OKX: 179,084 BTC seen
(round 184: 179,029), list still 31 October 2026.
Bybit: 74,687 BTC seen (round 184: 74,708), list
still 23 September 2026. Open interest ÷ reserves:
Binance 0.37 (round 184: 0.38), OKX 0.16 unchanged,
Bybit 0.32 (round 184: 0.33), KuCoin 0.96 (round 184:
0.94), with the same lower-bound and margin caveats.

**A collector that keeps corrections.** TRdesk
(trdesk.com/exchange-reserve, read directly
13 December; not previously in these docs) collects
only the BTC reports OKX and KuCoin publish
themselves, polls each source every six hours, and
states its correction rule plainly: if an exchange
corrects a report under the same identity, the new
version is saved and shown; a read error is shown as
an error, never replaced by the old successful value
unmarked. Its table at 02:45 UTC on 14 December:
OKX report dated 31 October 2026 16:00 UTC, the
49th, 169,755.80 BTC reported against 156,609.23
owed — 108.39% recomputed, 108% as published;
KuCoin report dated 30 November 2026 15:59:59 UTC,
9,417.28 BTC against 7,981.26 owed — 117.99%
recomputed, 118% as published, the third KuCoin
report TRdesk has accumulated itself since
25 October 2026 because KuCoin shows only its
latest. It labels both reports "fresh (not older
than 45 days)" at ages 43.4 and 13.4 days — its own
threshold, recorded as such. The design point for
BankProof is the archive discipline, not the ratios:
a third party that preserves superseded versions and
marks read failures is doing, from outside, part of
what a proof object should do from inside.

**A proof that never expired.** Hu Tao, ChainCatcher
(published 8 December 2026, read directly
13 December; not previously in these docs) examines
Crypto.com, whose last proof of reserves remains the
Mazars report signed 9 December 2022 on data of
7 December 2022 — a fact already in these docs —
and adds the anatomy: an agreed-upon-procedures
engagement under ISRS 4400, expressly not an
assurance engagement and expressing no opinion; one
Malta entity (Foris DAX MT Limited); 9 tokens across
8 networks; customer-liability data taken from the
exchange's own database, its completeness not
independently verified; absolute asset and liability
amounts undisclosed, so no outsider can recompute
the ratios; the Merkle tree covering only the
December 2022 user cohort, so later users cannot
verify inclusion; the own token CRO and VET excluded,
with the page still saying, in the present tense
four years on, that work with Mazars to include them
is under way — although Mazars suspended its crypto
client services on 16 December 2022. The page's user
claim has meanwhile roughly doubled, from about
70 million to over 150 million, while the
verification stood still. The piece is explicit that
there is no public evidence of insolvency and that
the November 2026 withdrawal case it recounts
(about US$ 15,000, frozen 26–29 November, then
released) proves no shortfall; none is claimed here.
What it does prove is a missing field in every proof
object these docs have surveyed: expiry. A snapshot
whose verifier has left the market, whose cohort is
four years stale and whose exclusions are still
promised in the present tense is presented to a new
user indistinguishably from a current proof.
Implication 32 records the remedy. No refreshed
Binance proof, no OKX 50th report, no Bybit 44th
and no new Kraken report was found in this round's
searches (Kraken still 30 September 2026, OKX still
the 49th, in the sources read). None of this is a
solvency claim about any named entity; figures are
the cited trackers' and reporters', attributed.



### 9.5.29 Twenty-first pass — December 2026: balances without ratios, and a column that went blank

Research round 204 (14 December 2026, ~04:44
America/Sao_Paulo) revisited proof of reserves five
hours after round 194's tracker reading. No proof
artefact refreshed in the searches (OKX still the
49th, list 31 October 2026; no Bybit 44th; Kraken
still 30 September 2026); the tracker values changed
again, and two sources not previously in these docs
were read directly.

**Tracker drift, lists unchanged, one column blank.**
CryptoKeyhole, read directly with readings at
07:00 UTC on 14 December: 125,144 BTC at Binance's
published addresses (round 194: 125,542 at 02:00 UTC;
−398 BTC in five hours), covered reserves US$ 36.5bn
(194: US$ 36.4bn), net flow −US$ 162.6m over
24 hours (194: −US$ 148.9m), lists still dated
4/7 November 2026, statement still 685,732 BTC dated
4 November (node sees 18%). OKX: 179,184 BTC seen
(194: 179,084), list still 31 October 2026. Bybit:
74,740 BTC seen (194: 74,687), list still
23 September 2026. Open interest ÷ reserves: Binance
0.38 (194: 0.37), OKX 0.16 unchanged, KuCoin 0.96
unchanged — and Bybit now shows a dash, where round
194 recorded 0.32 and round 184 recorded 0.33. The
page's method note explains ratios for venues it
collects; it does not say, beside the dash, whether
Bybit open interest stopped being collected, failed
to read, or was withdrawn. A blank that replaces a
number, unexplained, is the tracker-side twin of a
report that drops an asset: the series breaks and
the reader cannot tell a zero from a missing value
from a discontinued metric. Implication 33 records
the remedy.

**Balances without ratios.** BiaCryptoTrading,
"Is Bybit Safe and Legit in 2026?" (last updated
8 December 2026, read directly 14 December; not
previously in these docs) reads Bybit's two December
reports together: the 42nd (published 1 December,
snapshot 24 November) and 43rd (published
3 December, snapshot 1 December) give user balances
— BTC about 65,200 then about 66,800, ETH about
584,100 then about 637,400, USDT about 3.239bn then
about 3.01bn, USDe absent from the 42nd and back at
about 737 million in the 43rd, all already in these
docs — but, in this source's reading, no new reserve
ratios: the latest Hacken-verified ratios remain the
41st audit's (snapshot 27 October 2026). So the
series alternates what it proves: one report proves
a ratio, the next two prove only that balances grew.
A reader chaining the three sees growth and assumes
coverage carried over; nothing in the December
artefacts, as read here, re-proves it. The same
source notes Bybit's homepage user/volume figures
varying between 45 and 73 million users within one
session, against a November 2026 press-release claim
of over 80 million — recorded as this source's
observation, not verified here. Figures are the
reporter's, attributed; no solvency claim is made.

**A second voice on the expired proof.** ETH Press,
"Crypto.com says it backs customer assets 1:1. Its
last public reserves check dates to 2022"
(8 December 2026, read directly 14 December; not
previously in these docs) independently confirms
round 194's anatomy (Mazars, 9 December 2022,
ISRS 4400, no opinion, Malta entity, 9 tokens /
8 networks, liability completeness not independently
verified, absolutes withheld, December 2022 cohort,
CRO/VET excluded, present-tense promise surviving
Mazars' 16 December 2022 exit, users ~70m then and
over 150m now, no public evidence of insolvency) and
adds two outside observations, neither of which is a
reserve proof: DefiLlama tracked about US$ 1.882bn
in Crypto.com wallets on 26 November 2026 (assets
only, no liability side), and Citadel Securities'
US$ 400m equity investment of July 2026 documents
institutional backing, not coverage. It also dates
Bitget's 48th update to 30 October 2026 at a 115%
overall ratio. The design point stands from round
194 and sharpens: between an expired proof and no
proof, the market fills the gap with asset trackers
and investor names — both real, neither a liability
statement. None of this is a solvency claim about
any named entity.


### 9.5.30 Twenty-second pass — December 2026: the blank column returns, and the layer must be named

Research round 214 (14 December 2026, ~09:44
America/Sao_Paulo) revisited proof of reserves five
hours after round 204. No proof artefact refreshed in
the searches (OKX still the 49th, list 31 October
2026; no Bybit 44th found; Kraken still 30 September
2026); the tracker changed again, one open item from
round 204 closed, and two sources not previously in
these docs were read directly.

**The blank returned at the same value.** CryptoKeyhole,
read directly with readings at 12:00 UTC on
14 December: 123,874 BTC at Binance's published
addresses (round 204: 125,144 at 07:00 UTC; −1,270 BTC
in five hours), covered reserves US$ 36.3bn (204:
US$ 36.5bn), net flow −US$ 129.3m over 24 hours and
−US$ 7.50bn over 7 days, lists still dated
4/7 November 2026, statement still 685,732 BTC dated
4 November (node sees 18%). OKX: 179,546 BTC seen
(204: 179,184), US$ 20.0bn, list still 31 October
2026. Bybit: 74,872 BTC seen (204: 74,740),
US$ 7.82bn, list still 23 September 2026. Open
interest ÷ reserves: Binance 0.37 (204: 0.38), OKX
0.16 unchanged, KuCoin 0.95 (204: 0.96) — and Bybit
is back at 0.32, the same value round 194 recorded
before round 204 found a dash. That closes round
204's open question in part: the metric was not
discontinued. It does not close why it blanked, nor
for how long: a reader who sampled only at 07:00 and
12:00 UTC cannot tell a five-minute read failure from
a five-hour outage, because the page carries no
state-transition log beside the cell. Implication 34
records the remedy: every published field needs a
timestamped state history, not only a current state.

**Which book, which layer.** Orochi Network, "Crypto
Exchanges With Proof of Reserves: How They Compare"
(orochi.network, read directly 14 December 2026; not
previously in these docs) sorts the field by
construction — Binance Merkle + zk-SNARK, OKX
zk-STARK over a Merkle sum tree, Backpack recursive
Plonky2 proofs refreshed daily, Kraken
accountant-built tree — and then makes the scope
point these docs have made from the other side: an
exchange proof covers that exchange's own book at a
snapshot and says nothing about whether a token held
on it is backed by its issuer, which is a separate
proof at a separate layer (the article's own
zkDatabase pitch is for that issuer side). Its
secondary figures also lag the primary record — it
still calls OKX's September 2026 report the 47th,
two reports behind the 49th in these docs — a small,
dated example of why a comparison page is a map, not
a source of record. For BankProof the lesson is
structural: a proof object must name its layer
(intermediary liabilities, issuer backing, or
system aggregates) on its face, because a passing
proof at one layer is routinely read as passing at
the layer above it.

**A dated check with a completeness score.**
CoinHeadsUp's OKX page (coinheadsup.com, data checked
14 December 2026, read directly; not previously in
these docs) records the 49th proof as checked
27 November 2026 from the official page, monthly
cadence per the page FAQ, inside a formula score
(7.3/10, methodology exchanges-rating-v2) that prints
its data completeness (89%) beside the score and
counts a missing field as the criterion minimum
rather than omitting it. That is implication 33's
remedy applied by a third party: absence is priced,
labelled and dated, not silently dropped. No new
reserve figure is claimed here; figures are the
sources', attributed, and no solvency claim is made
about any named entity.

### 9.5.31 Twenty-third pass — December 2026: an unweighted average of ratios, a proof one day from stale, and two trackers US$ 5.5bn apart

Research round 224 (14 December 2026, ~14:44
America/Sao_Paulo) revisited proof of reserves five
hours after round 214. No proof artefact refreshed in
the searches (OKX still the 49th; no Bybit 44th found;
Kraken still 30 September 2026); one December report
absent from these docs was read directly, one standing
report crossed to within a day of a collector's
freshness threshold, and the trackers moved again.

**The average that hides the thinnest asset.** Phemex,
"Phemex December Proof of Reserves Reinforces
Commitment to Transparency as Exchange Marks Seven
Years" (GlobeNewswire, 3 December 2026, read directly
14 December; not previously in these docs) headlines an
"average reserve ratio of 129.61%" over eight covered
assets, up from 128.98% in November. The eight
per-asset ratios printed in the same release — BTC
100.52%, ETH 101.15%, USD-denominated assets 127.41%,
SOL 147.28%, AVAX 134.68%, TRX 125.19%, XRP 148.98%,
SUI 151.67% — sum to 1,036.88, and 1,036.88 ÷ 8 =
129.61 exactly (this round's recomputation): the
headline is the unweighted mean of ratios, in which a
151.67% on the smallest book counts as much as
100.52% on bitcoin. The release gives no reserve or
liability amounts, no exact snapshot instant ("December
snapshot", published 3 December), no named verifier,
and folds every USD-denominated asset into one line —
so no reader can recompute a value-weighted coverage,
and the binding constraint (the minimum ratio, BTC at
100.52%) is the one number the headline average is
built to bury. An average of ratios is not a ratio of
totals; implication 35 records the remedy.

**One day from stale, by a stated rule.** TRdesk
(entry 442), read directly 14 December with API data
generated 17:44:57 UTC, still collects 49 OKX reports,
the latest dated 31 October 2026 16:00 UTC
(169,755.80 vs 156,609.23 BTC, 108.39% recomputed) —
now aged 44.1 days against the site's own freshness
rule, "Fresh (not older than 45 days)". On that rule
the 49th report stops being fresh at 16:00 UTC on
15 December 2026 (this round's calculation) unless a
50th lands first; the collector's last successful read
of the source was 14:27:29 UTC on 14 December, so the
ageing is the prover's, not the collector's. KuCoin's
30 November report stands at 14.1 days, 117.99%
recomputed, unchanged. Implication 32 required a proof
to expire visibly; here a third party supplies the
expiry the proof itself does not carry, with a dated
threshold a reader can watch being crossed.

**Two trackers, US$ 5.5bn apart, same hour.**
CryptoKeyhole at 17:00 UTC on 14 December reads
US$ 20.0bn at OKX's published addresses (179,413 BTC,
list 31 October 2026); AutoSignal at 17:44 UTC reads
US$ 25.50bn across 24 chains and 1,120 public wallets
(US$ 23.90bn excluding OKB; US$ 1.62bn staked included;
177,180 BTC) — down from US$ 25.73bn on 10 December
(§9.5.18). Neither is wrong on its face: they count
different sets, and AutoSignal states its total is a
floor, assets only, "not the same as proof of
reserves". The same page also prints two different
7-day net flows, −US$ 53.13m in its flows section and
−US$ 105.43m in its flows-over-time section, the
second on the full-history chains (77% of assets) —
the coverage qualifier travels with one figure and not
the other. A total without its set definition is two
numbers waiting to disagree (implications 15, 20, 31).

**The tracker drifted; the ratios did not.**
CryptoKeyhole, 17:00 UTC 14 December vs round 214's
12:00 UTC: Binance 122,857 BTC at published addresses
(−1,017 in five hours), covered reserves US$ 36.4bn,
24-hour net flow flipped sign to +US$ 24.3m (214:
−US$ 129.3m), 7-day −US$ 7.08bn, lists still
4/7 November 2026, statement still 685,732 BTC dated
4 November (node sees 18%). OKX 179,413 BTC seen
(214: 179,546); Bybit 74,968 BTC seen (214: 74,872),
US$ 7.81bn, list still 23 September 2026. Open
interest ÷ reserves unchanged at the printed precision:
Binance 0.37, OKX 0.16, KuCoin 0.95, Bybit 0.32 — the
cell that blanked and returned in rounds 204–214 held
its value this round. No solvency claim is made about
any named entity; figures are the cited sources',
attributed.

### 9.5.32 Twenty-fourth pass — December 2026: an attribution floor jumps 245%, a mixed-vintage comparison table, and the tracker drifts up

Research round 234 (14 December 2026, ~19:43
America/Sao_Paulo) revisited proof of reserves five
hours after round 224. No proof artefact refreshed in
the searches (OKX still the 49th, aged 44.2 days in
TRdesk's later reading, still inside its 45-day
freshness rule; no Bybit 44th found; Kraken still
30 September 2026; Binance still the 1 December
snapshot). What changed is the measuring instruments.

**A floor that jumps is not an inflow.** Maketo,
"Kraken Bitcoin Reserves Over Time"
(maketo.com/exchanges/kraken/reserves, data as of
14 December 2026, read directly) reports 73,077 BTC
on addresses it has matched to Kraken — up 245.2%
over 31 days, from 15,876 BTC on 14 November and
39,652 BTC at 30 November month-end, and above the
60,330 BTC this log recorded from the same source on
8 December (round 43). The page itself states the
level is a floor and that "a step up can mean coins
arriving or an address we had not recognised before";
101 of 22,202 matched addresses hold coin. Its second
instrument diverges outright: the wallet groups it can
trace by co-spending hold 3 BTC in 10 groups, with a
net 35 BTC out over the past month. Neither number is
a proof of reserves — the page says Kraken's
obligations are "a question about its books rather
than about the chain" — but a 245% rise in a floor
series, printed without a dated attribution-set
change log, will be read as deposits. Implication 36
records the remedy: version the attribution set.

**A comparison table of mixed vintage, honestly
labelled.** kelvinwang.info, "Crypto Exchange Proof
of Reserves Compared (2026)" (read directly
14 December; data fetched 20:01 UTC that day; the
source reached these docs earlier only via search,
round 164) recomputes per-coin ratios from official
raw figures for 12 exchanges every six hours, and
states on its face what does not update: publishing
frequency, verification method, self-verification and
verifier were compiled on 24 October 2026 and "are
not updated by the fetches", while ratios, snapshot
dates, liabilities and data status do. Ratios are
shown to two decimals because whole percentages
"can't distinguish a coin that is exactly fully
backed from one that is slightly short"; where an
exchange publishes no liabilities the table "says
what is missing and puts no number in its place"
(Bybit, snapshot 1 December, balances only; Ourbit,
no liabilities, no snapshot date; Pionex and
Bitfinex, no current snapshot, last disclosures
2022); and it refuses to rank by ratio, since a
higher ratio does not make an exchange safer. The
fetch records, among others, XT.COM at 4 December
(BTC 113.63%), WEEX and HTX at 30 November (HTX BTC
100.31%, ETH 100.03% — the thinnest recomputed
margins in the table), BingX ratios only with no
amounts to recompute from (14 November), and OKX
still 31 October. A table whose columns have
different vintages is the normal case in this field;
naming each column's vintage is what makes it
readable (implications 33–34).

**The tracker drifted up; one ratio moved.**
CryptoKeyhole at 22:00 UTC on 14 December vs round
224's 17:00 UTC: Binance 124,718 BTC at published
addresses (+1,861 in five hours), covered reserves
US$ 36.4bn, 24-hour net flow +US$ 189.8m (224:
+US$ 24.3m), 7-day −US$ 6.94bn, lists still
4/7 November 2026, statement still 685,732 BTC dated
4 November (node sees 18%); OKX 179,779 BTC seen
(224: 179,413), US$ 19.9bn, seen ÷ stated 111%
against its 162,592 BTC statement of 31 October;
Bybit 74,952 BTC seen (224: 74,968), US$ 7.77bn.
Open interest ÷ reserves: Binance 0.37, OKX 0.16,
KuCoin 0.95 unchanged, Bybit 0.31 (224: 0.32) — the
cell that blanked and returned in rounds 204–214
now moved by one printed step, again without a
stated cause. No solvency claim is made about any
named entity; figures are the cited sources',
attributed.

### 9.5.33 Twenty-fifth pass — December 2026: 15 of 21 publish, 4 name an auditor, and a monitor that withholds the ratio

Research round 244 (15 December 2026, ~01:13
America/Sao_Paulo) revisited proof of reserves.
No proof artefact refreshed in the searches: OKX
still the 49th report (31 October 2026 snapshot,
US$ 33.87bn, 21 assets), Binance still the
1 December snapshot, Kraken still 30 September
2026, Bybit still December balances without a
computable ratio. What is new is two independent
sources read directly, absent from these docs,
and changed tracker values.

**A census with a denominator.** CEX Compare,
"Crypto Exchange Proof of Reserves 2026"
(cex-compare.com/en/insights/proof-of-reserves-landscape/,
published 16 October 2026, updated 14 December
2026, data checked 5 December 2026, read directly
15 December; data reviewed by Jason Lee, as stated
on the page): of 21 exchanges tracked, 15 publish
reserve figures recorded from official pages, 2
state they publish but figures were not recorded
(Bitfinex, Deribit), and 4 have no confirmed
disclosure on file. Of the 15: 11 Merkle tree,
2 zero-knowledge, 2 third-party attestation;
8 monthly, 1 quarterly, 6 frequency not stated;
only 4 name an outside verifying firm (Bybit,
MEXC and WhiteBIT — Hacken; Crypto.com — Mazars
Group); only 3 disclose a total ratio. Confirmed
BTC ratios run 100.05%–507% with median 119.8%
(14 exchanges) — a median that mixes a December
2022 snapshot (Crypto.com) and a November 2024
one (WhiteBIT, BTC 507%) with current monthly
reports, which the page itself flags: 2 latest
reports are at least three months older than the
check date. Its method note states the table "is
a record of what is disclosed, not a measure of
solvency" and it does not score exchanges. Note
its Binance row still shows November 2026
(BTC 100.05%) although the 1 December snapshot
was already in these docs — check date
5 December, updated 14 December, row not
refreshed: a census ages column by column too.

**Withholding as a design.** Philidor Analytics,
"Proof of reserve" monitor (analytics.philidor.io/por,
API checked 04:11 UTC 15 December 2026, read
directly): 6 stablecoin issuers, 7 products,
15-minute cadence; comparable ratios for only
3 of 6. It withholds the portfolio partition
because one issuer's reserve total is unavailable
— "A partial denominator is not presented as
100% coverage" — and withholds per-issuer ratios
where scope or timing do not align (Sky, Ondo,
Tether shown "Not comparable"; Tether's evidence
dated 7 December 2026, 7.1 days old, exceeds its
freshness limit, so coverage 0% and reserves
shown as missing while liabilities of
US$ 171.89bn are shown). Where shown: Circle
US$ 68.50bn reserves / US$ 68.33bn liabilities
= 100.25% (observed 14 December 22:23 UTC,
evidence 100% issuer/source-reported, 0%
on-chain), Ethena 100.10%, Ripple 105.31%.
Its stated limits: coverage measures evidence
availability, not backing or solvency; "Current"
describes freshness, not independence; it does
not independently fetch auditor artifacts behind
issuer-published attestation. Implication 37
records the transferable rule.

**Tracker drift, five hours on.** CryptoKeyhole
readings at 03:00 UTC 15 December (via search
extract of the live page) vs 22:00 UTC
14 December in §9.5.32: Binance 126,061 BTC at
published addresses (+1,343), covered reserves
US$ 36.1bn, 24h +US$ 191.3m, 7d −US$ 6.92bn;
OKX 179,900 BTC (+121), US$ 19.7bn; Bybit
75,021 BTC (+69), US$ 7.66bn. No solvency claim
is made about any named entity; figures are the
cited sources', attributed.


### 9.5.34 Twenty-sixth pass — December 2026: a comment letter asks for the denominator, a trust page consolidates, and supply is a definition

Research round 254 (15 December 2026, ~06:13
America/Sao_Paulo) revisited proof of reserves.
No proof artefact refreshed in the searches: OKX
still the 49th report, Binance still the 1 December
snapshot, Kraken still 30 September 2026, Circle's
newest linked examination still October 2026 and
Tether's still the September 2026 BDO report. What
is new is a dated regulatory-comment event, a
consolidated disclosure page reported 14 December,
and an independent line-by-line reading absent
from these docs.

**The denominator enters a comment letter.** The
National Cryptocurrency Association's 14 December
2026 comment letter to the CFTC (reported by The
Crypto Times, 15 December 2026, read directly;
primary letter not read this round) asks for
segregated fully-paid customer assets, separate
informed consent before lending/rehypothecation
(not buried in account-opening terms, withdrawable),
and proof-of-reserves reports performed or verified
by independent third parties **measured against
customer liabilities rather than showing exchange
assets alone**, in a standard format with a
plain-language summary of what was checked, the
findings and the limitations. It prescribes no
method or frequency. Context per the source: CFTC
advance notice announced 5 October, published
13 October 2026 (Regulation CTX / CAM); the
submission creates no binding requirement. Design
lesson: `liabilities_in_scope`, `verifier_independence`,
`consent_state` and `limitations_summary` belong on
the face of a proof, not in a FAQ.

**Consolidation is not verification.** MEXC's updated
"Proof of Trust" page (reported by Decentradge,
14 December 2026, read directly; page itself not
read) gathers monthly proof-of-reserves audits,
compliance controls and security tools in one place:
reserve ratio stated only as above 100%, monthly
independent audits claimed, Guardian Fund wallet
addresses published (fund stated as US$ 100m and
2,000 BTC), Futures Insurance Fund described as a
separate purpose. The same report records FinCEN's
November 2026 Section 9714(a) order and its
effective date moved 4 December from 10 December
2026 to 9 January 2027; MEXC disputes the findings.
A single trust page that mixes a ratio claim, an
insurance fund and sanctions screening must not let
each borrow the others' credibility: label every
claim with its own evidence type and date
(`claim_evidence_type`, `claim_as_of`).

**Supply is a definition, with exclusions.** KriptoTech
News, "How to read a stablecoin reserve report, line
by line" (published 8 December, updated 13 December
2026, read directly; distinct from the exchange guide
recorded in round 164): Circle's 30 October 2026
circulation figure (70,453,807,800) is derived from
73,525,235,142 total on 39 approved chains minus
Tokens Allowed But Not Issued (1,758,217,803),
Access Denied Tokens (1,313,066,837) and pending
burns (142,702), with 993,225 frozen on a deprecated
chain also left out; Tether counts a liability, not a
circulating supply, treasury tokens authorised but
not issued excluded. Buffer arithmetic from printed
figures: Circle US$ 78,057,575 (~0.11% of circulation,
source's division) resting on fund/repo/Treasuries/
cash; Tether excess US$ 7,954,630,470 against
~27% of assets outside cash-like lines. The two
opinions test different things — one inequality
(Deloitte, AICPA) vs a full table (BDO, ISAE 3000R)
— and neither covers any other date. BankProof
transfer: every liabilities total must ship its
exclusion ledger (`excluded_categories` with amounts
and reasons), or the denominator is incomparable.

**Tracker drift, four hours on.** CryptoKeyhole
07:00 UTC 15 December (via search extract) vs
03:00 UTC in §9.5.33: Binance 126,014 BTC (−47),
US$ 35.8bn; OKX 181,511 BTC (+1,611), US$ 19.4bn;
Bybit 74,960 BTC (−61), US$ 7.53bn at published/
clustered addresses. No solvency claim is made
about any named entity; figures are the cited
sources', attributed.


### 9.5.35 Twenty-seventh pass — December 2026: the buffer reprices between snapshots, a 51-exchange census, and the supervisor sees weekly what the public sees monthly

Research round 290 (16 December 2026, ~01:13
America/Sao_Paulo) revisited proof of reserves.
No proof artefact refreshed in the searches: OKX
still the 49th report (31 October 2026 snapshot),
Circle's newest linked examination still October
2026, Tether's still the September 2026 BDO report.
What is new is dated material after round 254
(15 December, ~06:13): a repricing estimate of a
reported buffer, an independent census with a
wider denominator, the reporting-form detail of a
final rule already recorded in §12.4.7, and a
continuous-attestation launch claim.

**The buffer is a market variable.** Bloomberg's
15 December 2026 calculation (reported by KuCoin
News, 15 December 2026 18:40 UTC, read directly;
Bloomberg original not read) estimates that the
Bitcoin/gold downturn could have cut Tether's
excess reserves by about US$ 6.06bn (~76%), from
US$ 7.95bn at end-September to around US$ 1.9bn at
the sell-off lows — applying the estimate to the
September balance sheet (BDO attestation: US$
191.45bn assets vs US$ 183.50bn liabilities at
30 September; gold US$ 19.08bn + Bitcoin US$
8.37bn, ~14.3% of assets, valued at US$ 83,621.23
and US$ 4,157.41/oz) gives ~US$ 185.39bn assets
and a ratio near 101.03%, down from 104.34%. The
estimate assumes holdings, other assets and
liabilities unchanged; the losses are unrealised;
Tether responded that interest-bearing investments
keep generating profits, without an updated
breakdown, and had earlier (9 December, via the
same report) acknowledged excess down to just over
US$ 6bn while stating the coins remain fully
backed. No solvency claim is made here about any
named entity; every figure is the cited source's.
BankProof transfer: a surplus is only as still as
its most volatile line. A proof must carry its
valuation prices and a sensitivity delta
(`valuation_prices`, `buffer_sensitivity`: buffer
change per stated price move in each volatile
asset class), or the reader cannot tell a buffer
that decays between snapshots from one that does
not.

**A wider census, a thinner ratio.** Exchange
Critique, "What crypto exchanges show as proof of
reserves" (feed read 17 November–15 December 2026,
read directly 16 December): of 51 graded exchanges,
33 show no proof of reserves, 15 publish their own
report and 3 have theirs checked by an outside
auditor; only 6 publish a reserve ratio at all
(100%–118%), and most rows record reserves against
client balances as "Unknown" — including venues
whose own pages state ratios elsewhere, which is
itself the datum: a ratio that a census cannot
find in a standard place is not yet disclosure.
This widens §9.5.33's 21-exchange census (15
publish, 4 name an auditor) without contradicting
it: different denominator, different question.
Design lesson unchanged and sharpened: the ratio,
its denominator and its verifier belong in one
machine-findable place (`ratio`, `liabilities_in_scope`,
`verifier_independence` on the face), or each
collector grades a different artefact.

**The supervisor's clock is faster than the
public's.** Coin Forge Hub, "How to read a
stablecoin reserve report under the FDIC's final
GENIUS Act rule" (14 December 2026, read directly;
rule itself recorded in §12.4.7): the FDIC
published the final rule 14 December 2026,
effective 18 January 2027, revised reporting forms
open for comment through 13 January 2027; the FDIC
supervises no permitted issuer yet. Public monthly
reports cover the previous month-end and may post
up to the last day of the following month, with the
registered-firm examination alongside; average tenor
and custody per category are public, custodian
names need not be. Weekly reports to the FDIC
(proposed form PS-01: 20 largest redemptions,
addresses above 2% of supply replacing the
100-largest-wallets proposal, Treasury CUSIPs
retained) would not be public; the quarterly PS-02
would be. A shortfall notice goes to the supervisor,
not the issuer's website — so a monthly report can
accurately show full backing at its snapshot date
after the supervisor has already been warned.
BankProof transfer: never let a public proof imply
"no warning exists"; carry `snapshot_as_of`,
`publication_lag` and an explicit statement of
what the proof cannot see between snapshots.

**Continuous attestation, claimed.** Greywick
Digital launched cLTC on Canton MainNet
15 December 2026 (ad-hoc-news.de reporting EIN
Presswire, read directly; announcement and
proof-of-reserve engine not read): each token
stated to correspond to one Litecoin in a published
multi-signature reserve, "continuously attested
and publicly verifiable" through the issuer's
engine, supply tied to the attested reserve. This
is an issuer claim of the cadence BankProof argues
for; the verification surface (engine, addresses,
liabilities side) was not read this round and is
recorded as unverified, not as fact.


### 9.5.36 Twenty-eighth pass — December 2026: two ratios in one report, agreed procedures with no assurance, and no addresses to match the coins that moved

Research round 300 (16 December 2026, ~06:13
America/Sao_Paulo) revisited proof of reserves.
OKX still shows the 49th report (31 October 2026
snapshot) and Circle/Tether still show the
October/September examinations in search; what is
new is a dated report published after round 290
and a taxonomy page updated the same morning.

**Two ratios, one headline.** Upbit published a
reserve report on 16 December 2026 (notice posted
17:08 Korea time, 08:08 UTC), measured at midnight
Korea time on 1 December, covering 25 digital
assets (OnchainBeat, 16 December 2026 08:54 UTC,
read directly; the Korean-language report itself
not read). For bitcoin, customer wallets held
180,649 BTC against users' recorded balances of
180,554 BTC — 100.05%, a 95 BTC margin. The
headline figure, 103.69%, is a different ratio:
everything the company held, including coins it
owns itself, against what it owes users, priced
at the exchange's own won trading prices on the
base date. The overall ratio was unchanged from
1 November (also 103.69%) while customer-wallet
BTC rose 5,015 and user balances 5,008; the
1 October report covered 819 assets at 103.16%,
so the scope also shrank between reports. No
solvency claim is made here about any named
entity; every figure is the cited source's.
BankProof transfer: a ratio whose numerator mixes
customer-segregated assets with the firm's own
coins, priced by the firm itself, is not the same
claim as the per-asset customer ratio printed
beside it. The proof face must separate
`customer_assets_ratio` from `total_holdings_ratio`,
name whose coins are in each numerator
(`numerator_scope`), whose prices valued them
(`valuation_price_source`), and how many asset
classes are in scope (`assets_in_scope`) — or the
larger number will be read as the stronger one.

**Agreed procedures, no assurance, no addresses.**
The work was done by BDO Sunghyun between
30 November and 14 December 2026: comparing coin
counts presented by the exchange with blockchain
data, randomly sampled wallet test-sends and
message signing, and rebuilding user balances from
31 October plus November trades, deposits and
withdrawals; every check matched, per the report
as reported. The engagement was agreed-upon
procedures, not an audit or a review, and the firm
expresses no assurance on the digital assets. The
report lists no wallet addresses, so its totals
cannot be matched to the exchange's 10 December
move of 186,000 BTC into 11 new cold-wallet
addresses traced on-chain by the same source —
the snapshot predates the move and gives the
reader no handle to follow the coins across it.
Publication follows a DAXA (Korean exchanges'
joint body) wallet-management guideline, with
such checks run since 28 June 2018. BankProof
transfer: "checked by an outside firm" spans
engagements that conclude and engagements that
expressly do not; and a proof without addresses
or a committed address set cannot be chained to
the next snapshot. Carry `engagement_type` and
`assurance_level` (including "none") on the face,
plus a committed `address_set_hash` so movement
between snapshots is matchable without exposing
more than the proof already claims.

**The phrase itself is not a standard.**
ReserveWatch, "Attestation vs audit vs proof of
reserves" (updated 16 December 2026, read
directly), records the taxonomy plainly: "proof of
reserves" is not a defined term in ISA, ISAE,
ISRS or AICPA AT-C standards; in practice it means
a dated independent report (examination, review or
agreed-upon procedures), a live issuer/provider
feed, or a cryptographic inclusion scheme — three
different artefacts under one label. Its registry
carries an explicit engagement-type field and
prints "Not stated on file" rather than guessing
when empty. BankProof transfer: never let the
label do the work of the fields; an empty
engagement field must render as unknown, not be
silently upgraded by the words "proof of
reserves" in the title.

### 9.5.37 Twenty-ninth pass — December 2026: the supervisor gets daily proofs, the public gets none by right, and a 411% ratio with no amounts

Research round 310 (16 December 2026, ~11:13
America/Sao_Paulo) revisited proof of reserves.
What is new is a Brazilian reporting rule adopted
the day before this pass and a December report
announced the same morning round 300 closed. No
solvency claim is made here about any named
entity; every figure is the cited source's.

**Daily to the supervisor, nothing to the public
by right.** Resolução BCB nº 629, adopted
15 December 2026 and in force 1 January 2027
(full text read directly in English translation
on RegAlert, 16 December 2026; the BCB's own
Portuguese page was not read directly this round,
so article wording is recorded from that
translation, corroborated by Anvesan News,
16 December 2026, and Investech/Portal do
Bitcoin, 16 December 2026, both read directly),
fills the periodicity gap Resolução BCB 589 had
left open (§9.5.13, §9.5.18): art. 1, III requires
"verifiable statements, in the form of proofs of
reserves", broken down by virtual asset, against
quantities held for clients and own treasury
positions. Sufficiency is assessed in quantity,
per asset, not in value: on-chain balance in each
asset must equal or exceed client obligations
plus the own treasury position in that asset
(art. 6, §2) — the firm's own coins enlarge the
denominator instead of padding the numerator,
the inverse of round 300's headline ratio
(§9.5.36). Each wallet is reported by asset,
network and address, with who controls the keys
(omnibus, segregated per client, or contracted
custodian in Brazil or abroad), whose coins they
are (clients, institution, or declared mixed
wallet), and staking/remunerated use with
validator or contract identified (art. 6, §1);
the same address may not be reported twice for
the same asset and network (§3), and a contracted
custodian's addresses must be linked exclusively
to the institution and its clients so balances
are verifiable on-chain (§4). Client positions
are individualised at or above US$ 10,000 of
stock or gross flow, with account-splitting to
avoid the threshold prohibited (art. 5).
Fiat-linked assets are classified by the least
liquid asset in their backing, levels 1–4, level 1
being fiat/central-bank reserves and government
securities up to 93 days (arts. 3, 10) — for
reporting only, expressly not admission as
reserve assets. Cadence: monthly proofs
January–July 2027, then daily for every covered
institution from 1 August 2027 (arts. 11–12),
base date 23:59:59 Brasília including weekends
and holidays, non-business days filed separately
(arts. 3, 14), errors replaced within five
business days (art. 15), a named director
responsible (art. 17), records kept five years
(art. 19); form, channel and code tables are
still for the BCB to set (art. 20). Investech
notes the resolution imposes no duty of public
disclosure of the proofs. BankProof transfer:
the strongest proof-of-reserves regime yet read
in these passes — daily, per-asset, quantity-
based, address-level — is addressed to the
supervisor alone; the public artefact remains
whatever the firm chooses to publish, monthly
or never. A proof face must therefore carry
`audience` (supervisor / public / both),
`supervisor_cadence` and `public_cadence`
separately, and `denominator_scope` naming
whether own-treasury obligations are inside the
denominator, or "daily proof of reserves" will
be read as a public guarantee it never was.

**A 411% ratio with no amounts.** A December
2026 proof-of-reserves report announced
16 December 2026, 10:00 UTC, by press release
(Chainwire via TradingView, read directly),
headlines reserve ratios of 411% BTC, 134% USDC,
130% USDT and 111% ETH, names an outside firm
as auditor, says users can verify inclusion of
their balances, and gives a protection fund of
100 million USDT plus 2,000 BTC with public
addresses. The release states no snapshot date,
no reserve or liability amounts, and no
engagement type or standard, so none of the four
ratios can be recomputed, dated, or weighted from
the announcement itself; a 411% ratio over an
unstated denominator is compatible with a small
customer book and says nothing about absolute
coverage. BankProof transfer: a ratio announced
without `snapshot_as_of`, amounts and
`engagement_type` is a marketing artefact, not
evidence, however large the percentage; render
it as unverifiable-by-construction, and never
rank venues by headline ratios whose denominators
are undisclosed.

### 9.5.38 Thirtieth pass — December 2026: a court-ordered first proof nets credit out of the denominator, and cold coins move to unexposed keys between snapshots

Research round 320 (16 December 2026, ~18:05
America/Sao_Paulo) revisited proof of reserves.
What is new is a first public proof by a
Brazilian-founded exchange, absent from these
docs until now, and a same-day announcement
that cold-storage coins are moving to addresses
whose public keys were never exposed, while the
monthly proof cadence continues. No solvency
claim is made here about any named entity; every
figure is the cited source's.

**A first proof, published under court pressure,
with credit netted out.** A Brazilian exchange's
own guide (published 10 December 2026, updated
15 December 2026, read directly) presents its
Report #1, position 10 December 2026 00:00
Brasília, covering 208 assets, per-asset client
balances and reserves, Merkle-tree inclusion
receipts checked by the client, a zk-SNARK over
the sum, downloadable edition files and a public
verifier, and on-chain addresses downloadable
separately from custodian-reported amounts. The
six headlined assets read BTC 101.77%
(66.15625241 client / 67.32910194 reserve),
USDT 116.97%, ETH 100.6%, XRP 100.25%, USDC
106.79%, SOL 102.02%. Two design choices earn
recording. First, the denominator is net of
credit the firm granted clients, and what
clients owe is not counted as a reserve either:
only observed wallet/custodian assets count —
a stated `denominator_scope` and
`numerator_scope` on the face, exactly what
§9.5.36–§9.5.37 found missing elsewhere.
Second, absence is a rendered state, not a
blank: an asset with no reserve observation in
the edition is labelled as such, and coverage
below 100% carries a warning with the estimated
divergence in reais. The guide itself states the
limits plainly: a snapshot, not solvency, not an
audit, wallet balances do not prove key control.
Independent coverage the same day (BitNotícias,
10 December 2026, read directly) adds the
provenance the guide omits: publication came ten
days after a court ordered administrators to
produce the proof under a daily fine, alongside
a judicial observer with unrestricted access,
and whether the report fully complies with the
order was unconfirmed. BankProof transfer:
`compulsion` (voluntary / supervisor-required /
court-ordered) and `compliance_status` belong on
the proof face — a first proof born of litigation
is evidence of a different kind from a routine
monthly one, and its absence of a second edition
would itself be a signal. Netting granted credit
out of both sides is defensible only if the
gross figures are also committed; otherwise
credit becomes a lever that shrinks the
denominator invisibly.

**The coins move for quantum hygiene; the proof
stays monthly.** Reporting published
16 December 2026 (Crypto Lived, read directly,
citing crypto.news) says a major exchange has
begun moving cold-storage assets to addresses
with unexposed public keys, amount and
completion undisclosed, hot wallets spread across
separately secured wallets with individual
balances limited (a suggested ~US$ 10 million
per wallet/key not confirmed as a formal cap),
and monthly proof-of-reserves publication
continuing during the migration. Its November
report (49th, snapshot 31 October 2026) listed
US$ 33.87bn across 21 assets, BTC 169,755 held
against 156,609 client balances (108%), without
saying how much sat at exposed-key addresses.
BankProof transfer: address rotation for key
hygiene breaks the continuity an address list
exists to provide — between snapshots, coins
legitimately leave the published set, so a
tracker reading old lists (§9.5.33) will report
drift that is migration, not loss, and cannot
tell the two apart. A proof regime that expects
rotation must commit a signed migration manifest
(old set hash, new set hash, window) or every
hygiene move reads as a disappearance and every
disappearance can plead hygiene.


### 9.5.39 Thirty-first pass — December 2026: the numerator's perimeter, and a verifier that quietly checks less

Research round 330 (researched 24 December 2026,
applied 25 December 2026, ~00:05 America/Sao_Paulo)
revisited proof of reserves. What is new is a
50th monthly report whose own table splits the
numerator by custody, a second exchange whose
published ratio changes with the perimeter a
reader chooses, and two independent secondary
reports that the oldest publisher's public tool
no longer verifies wallet ownership. No solvency
claim is made here about any named entity; every
figure is the cited source's.

**The 50th report, and a dollar total that is a
price thermometer.** OKX's official Proof of
Reserves page (primary, read via search results
24 December 2026 and reconfirmed 25 December
2026) shows its 50th report: snapshot
3 December 2026 00:00 UTC+8, US$ 29.92bn across
21 assets, US$ 25.13bn of it in BTC, ETH, USDT
and USDC. BTC 108% — 192,407 in wallets
(185,933 in the exchange's own wallets plus
6,474 in third-party custody) against 177,717
of user balances; ETH 100% (2,085,319 against
2,082,188); USDT 106%; USDC 103%. Method:
zk-STARK over the liability side. Against the
49th report (snapshot 1 November 2026) user
balances moved BTC +13.48% (156,609 → 177,717),
ETH +8.62%, USDT −1.87%, while the declared
dollar total fell from US$ 33.87bn to
US$ 29.92bn: coin balances rose and the dollar
total fell, so the dollar total is a price
thermometer, not a coverage measure — the
per-asset ratio is the measure. The split of
the BTC numerator on the face of the report
(own wallets vs. third-party custody) is the
perimeter declaration §9.5.36–§9.5.38 asked
for; what the custody leg's evidence is, the
page does not say.

**One snapshot, two ratios, differing only in
perimeter.** Binance's snapshot of
1 December 2026 00:00 UTC (BTC block 978255,
report ID PR01DEC26, 199 assets — 198 in the
12 November snapshot) is read by secondaries
citing the same official page as BTC 100.11%
(on-chain wallets only: 675,638.804 against
674,902.034 of user balances) or BTC 100.15%
(including 7,245.59 BTC in third-party
custody). ETH 100.58%, USDT 102.80%, USDC
100.16%, BNB 100.23% on the same readings. The
official page is script-rendered and was not
read directly this round, so the dispute is
recorded as unresolved in the primary — and
that is the lesson: a ratio published without
a statement of whether third-party custody
enters the numerator is not one number but a
family of numbers, and a reader cannot tell
which one was meant. BankProof transfer: the
proof face must fix `numerator_scope` (own
signed wallets only / plus declared custody,
with the custody evidence named), the method
version and the reference date — the same
fixing round 329 required of a hub-published
Pillar 3 artefact (§3.4).

**The verifier's scope shrank; the headline
did not.** Two secondaries (The Merkle's
proof-of-reserves tool page, updated
24 December 2026; GemsEconomy, 21 December
2026) report that OKX no longer publishes
public keys or address signatures and that its
public tool no longer checks address balances
or wallet ownership — it checks only the
client's own inclusion and the zk-STARK sum /
non-negativity of liabilities. A third
secondary (21 December 2026) states the same
in terms of the exchange's own position: it
stopped publishing public keys and address
signatures, and its tool no longer supports
checks of address balances or ownership. This
round did not confirm the change on the
primary page itself, so it is recorded as
reported-by-secondary, primary pending. If
confirmed, the asset side of the oldest
monthly proof is no longer independently
verifiable: the numerator rests on the firm's
word, while the liability side keeps its
proof. BankProof transfer: a proof must state
what the public verifier actually checks
*today* — method, perimeter and checked
claims, versioned and dated — not what it
checked when the method was announced; a
method that changes in silence (Merkle sum
tree 2022 → zk-STARK 2023 → no ownership
check, as reported, 2026) leaves every old
headline speaking for a stronger proof than
the one now on offer (cf. §9.5.28).

**No new fact.** Kraken's latest snapshot
remains 30 September 2026, BTC 103.2%,
attested by an independent accountant (The
Network Firm LLP, per secondaries): an
identical re-verification, recorded as such,
not as a new fact.


## Passes §9.8.6–§9.8.28 — formal foundations

### 9.8.6 Second pass — December 2026: new neighbours, and the challenge's first day

Three things arrived after round 07, and one of them is the
closest prior art BankProof has yet found.

**Pacioli — a Lean 4 formalisation of double-entry
accounting, now under way.** A project called *pacioli*
(Reservoir, `@agpalindrome`; repository
`github.com/agpalindrome/pacioli`; Apache License 2.0)
formalises double-entry bookkeeping in Lean 4, split into
two halves: the *mechanics* (Lean) and the *judgment*
(curated in the Open Knowledge Format, OKF). Its charter is
settled and the first mechanics are being built as small,
proved increments. The library is four modules, each
depending only on those before it:

- **`Entry`** — the raw data: an entry bundles an account,
  currency, value, direction (debit/credit) and time, all as
  abstract type parameters; it fixes a *value contract* (a
  value is a nonnegative, ordered, additive magnitude), so
  negative money is unrepresentable and direction cannot hide
  in a sign.
- **`Aggregation`** — totals by currency and direction, with
  lemmas proving they are a list homomorphism (empty list to
  0, concatenation to +, invariant under reordering).
- **`Transaction`** — a list of entries bundled with a proof
  that it balances *per currency* (total debits equal total
  credits in each currency). Because the proof is a field of
  the type, an unbalanced transaction cannot be constructed
  at all — the trial-balance identity (Pacioli, 1494) made
  unrepresentable, not merely checked.
- **`Classification`** — a fixed mechanical taxonomy
  (`AccountClass` = asset or claim; a claim is a liability or
  equity) plus the normal-balance convention; the
  account-to-class assignment enters as a judgment parameter
  `classify`. On top sits the accounting equation: every
  balanced transaction moves assets and claims by equal
  amounts (Δassets = Δclaims) — a corollary of balance.

The design discipline is stated as six principles, the
load-bearing one being that *policy never leaks into Lean
types*: if a Lean type could only be constructed by making a
policy choice, that choice belongs in OKF instead. Everything
the kernel touches is a total function of explicit data
inputs — no hidden policy, no I/O, no ambiguity.

What this changes for BankProof: pacioli proves things about
*journals and transactions*, not about snapshots, sum trees
or proof objects — so the gap stated in §9.8.5 still stands.
But it is now the best template for BankProof's own Lean
layering. Two borrowings are recorded as project readings,
not facts: (a) the module shape Entry → Aggregation →
Transaction → Classification maps onto BankProof's own
stack (leaf → tree → snapshot → ratio predicate), and the
"unbalanced transaction cannot be constructed" pattern is
the model for making an *invalid snapshot* unconstructible
in `formal/BankProof.lean` rather than merely checked; and
(b) the mechanics/judgment seam gives a cleaner statement
of design policy 2 in §9.8.5 — the Basel ratio thresholds
are *judgment* (policy, and they change), while the
arithmetic that checks them is *mechanics* (and it does
not). The snapshot predicate should therefore take the
thresholds as parameters, exactly as pacioli's `classify`
is a parameter, rather than hard-coding them into a type.

**A working Merkle sum-tree proof of liabilities — in
zero knowledge, not in Lean.** The Rand Protocol
documentation ("A proof of liabilities",
randprotocol.org, 2026) describes a confidential program
(a Rust guest run in a zkVM) that builds a SHA-256 Merkle
sum tree over private customer balances and proves the
total is covered by a published reserve figure, without
publishing any single balance or the total. Leaves hash
`(tag 0 ‖ id ‖ balance)`; nodes hash
`(tag 1 ‖ left hash ‖ left sum ‖ right hash ‖ right sum)`;
sums are `u64` with checked addition, so overflow is a
status code, not a wrapped sum; each customer can verify
inclusion of her own leaf with a few lines of plain Python.
The page names, precisely, the attack that a bare sum tree
cannot detect and that BankProof's challenge theorems are
written to rule out: a custodian who writes a parent's sum
as *smaller* than its children's, which no customer can
detect from a single inclusion path. Here the sums are
computed by the program and the proof is cryptographic.

The distinction matters and is recorded as such: Rand
proves, by zero-knowledge execution, that *this* tree was
built correctly; it does not prove, as Lean theorems, the
general statements BankProof's challenge asks for
(inclusion soundness/completeness, root sum = leaf sum, no
double counting, omission changes the root). The two are
complementary, not substitutes — a zkVM program is a
correct *execution*, a Lean formalisation is a *theorem
about all executions*. And the completeness gap is the same
in both: the custodian chooses which accounts go in, and
only the customers checking their own leaves close it.
Round 07's open question — does a Lean formalisation of
Merkle *sum* trees exist anywhere? — is therefore still
answered **no** as of this round. The nearest Lean result
about Merkle trees is adjacent, not the same thing:

**btc-verified (McClelland, 2026).** Keagan McClelland's
Lean 4 formalisation of the Bitcoin protocol, announced on
the bitcoindev mailing list on 1 July 2026
(repository `github.com/ProofOfKeags/btc-verified`),
reports as its first result a statement about the Merkle
tree and root construction inside Bitcoin blocks — that a
Merkle root uniquely identifies the Merkle tree from which
it was derived. That is a Lean theorem about *plain*
Merkle trees (hashes only, no sums); it does not cover sum
trees, and it is cited here as the closest existing Lean
work on the tree side of the challenge, not as a solution
to it.

**Accountable distribution of machine-checked evidence.**
Olaf Horvath's "Accountable Distribution of
Machine-Checked Correctness Evidence: A Transparency Model
and the Lean Transparency Log" (July 2026, revised August
2026, v0.12) studies how a lightweight consumer can obtain
precise, accountable assurance about a deterministic Lean
proof replay without executing the verifier: a specialised
operator replays once and publishes a structured
observation through a signed, append-only log; consumers
verify a signed tree head and a logarithmic inclusion
proof (an RFC 9162 Merkle tree), pin history, and apply
their own policy to the exact reported axiom-name sets for
each theorem. The paper instantiates the model as the Lean
Transparency Log, with a live deployment over four
production Ed25519 codebases and the verification path of
SLH-DSA (FIPS 205), and a Lean mechanisation of the
accumulator's own security arguments (61 human-reviewed
certificates). This is a reading for BankProof's proof
object, not a fact about it: a BankProof snapshot's
`#print axioms` output — the exact axiom set a solution
depends on — is exactly the kind of claim the Transparency
Log is built to distribute accountably, and the log's
collision-extracting arguments for inclusion and
consistency are the same shape as the arguments BankProof
needs for its own hash-chained snapshots.

**The challenge's first day.** GitHub Issue #1 ("Challenge:
prove the Merkle sum-tree theorems in Lean 4 (no
`sorry`)") was published on 2026-12-07 at 02:58 UTC. As of
~19:37 UTC on 7 December 2026 — about seventeen hours
later — it has **zero comments and zero pull requests**
(checked directly against the GitHub API this round).
That is expected, not a signal: a seven-theorem
formalisation challenge is measured in weeks, and the
first day of a public challenge is normally silent. The
challenge stays open; the next check is a later round's
job, not this one's.

**Toolchain drift, recorded.** The challenge file pins
Lean 4.15.0. The current stable release is **Lean 4.36.0**
(16 November 2026). The file is self-contained — no
imports, no Mathlib — so it is *expected* to still
compile under 4.36.0, but that was **not verified this
round**: no Lean toolchain is installed on this machine.
The version pin should be re-verified (in CI or on a
machine with a toolchain) before the next upload batch
cites a Lean version. Two adjacent toolchain facts,
recorded for the same reason: Lean 4.35.0 introduced
`lake check`, which exports a development and validates
it through an isolated, sandboxed external kernel — the
mechanism by which a challenge solution's proof replay
could one day be independently checked; and two kernel
soundness bugs were fixed in July 2026 (4.32.1 on 22 July,
4.32.2 on 28 July), so any proof checked on a pre-4.32.1
toolchain would need re-checking — the BankProof files,
written in December 2026, postdate the fix.

Answers to round 07's open questions, updated: the
bookspec law structure is still a candidate for BankProof's
rule records — and pacioli's four-module shape is now a
second, arguably closer candidate. Ellerman's
multi-dimensional Pacioli group remains unexamined against
Invariant 8. And no Lean formalisation of Merkle sum trees
was found in this round either — the nearest things are a
zkVM program that executes one correctly (Rand) and a Lean
theorem about plain Merkle roots (btc-verified).

### 9.8.7 Third pass — December 2026: the toolchain check, and the neighbours' second month

This round closed round 19's open toolchain items by
actually running Lean, and it found one real defect in
the repo's own files.

**The challenge file compiles under both toolchains.**
`formal/BankProofChallenge.lean` was compiled directly
this round, on this machine, under the pinned
Lean 4.15.0 and under the current stable Lean 4.36.0
(16 November 2026): in both cases it exits 0 with
exactly nine `sorry` warnings (lines 208, 218, 236, 251,
264, 274, 287, 299, 314) — confirming the claim in
Issue #1. The toolchain drift recorded in §9.8.6 is
therefore closed for the challenge file: the pin is
4.15.0, the file is verified under 4.36.0, and no
re-verification is owed. Lean 4.37.0 is still a release
candidate as of 8 December 2026 (rc2 shipped 2 December
2026); there is no stable 4.37.0 to track yet.

**The sketch file does not compile under its own pin —
a correction to round 19.** `formal/BankProof.lean`
(the 53-line sketch of the snapshot invariants) **fails**
under Lean 4.15.0: exit 1, `typeclass instance problem
is stuck` at line 23, column 13, in the `cet1RatioOk`
definition. Round 19 described the file as "53 lines,
definitions only, 0 `sorry`" without compiling it; that
description was true as text, but the file never
elaborated under the toolchain the challenge pins. The
same file **compiles cleanly under Lean 4.36.0**
(exit 0, no errors, no warnings). A minimal
reproduction isolates the cause: under 4.15.0, a bare
`lean` invocation (no imports) cannot synthesise
`OfNat Rat`, `LT Rat` or `HDiv Rat Rat` for the ratio
literals — even `import Lean` does not supply `LT Rat`.
Under 4.36.0 the same definitions elaborate, so the
sketch was effectively written for a newer toolchain
than the one the repo pins. The file itself was **not**
modified in this round (research rounds change
documentation only); the fix is recorded as an open
item — bump the pin to 4.36.0 for the sketch, or give
the file a Mathlib import, or rework the ratios to
avoid `Rat` arithmetic. Until one of those lands, the
honest statement is: the challenge file is checked
under both 4.15.0 and 4.36.0; the sketch file is
checked under 4.36.0 only.

**`lake check` works on the challenge file — all five
kernels accept.** The mechanism described in §9.8.6 was
run end to end this round, in a scratch Lake project
(4.36.0) containing a copy of the challenge file:
`lake check --inadvisably-no-sandbox` reports "Lean
default kernel accepts the solution" and "Uses no
axioms", and `lake check --paranoid` reports acceptance
by all four additional kernels — lean4lean, nanoda,
con-leche and con-ron — plus the default kernel. Two
qualifications, both recorded exactly: first, the plain
`sandboxed` `lake check` fails in this VM
(`bwrap: Can't mount proc on /newroot/proc: Operation
not permitted`), so the runs used
`--inadvisably-no-sandbox`, which the tool itself warns
is "not trustworthy" — the result demonstrates the
mechanism, it is not a trust-grade check in this
environment; second, con-leche and con-ron each report
"accepted 0 declarations", which is what the export of
a file whose seven theorems are all still `sorry`
contains — the kernels accepted the proved part, not
the challenge. The primary source for the mechanism is
now read directly: Leonardo de Moura, "Lean Now Ships
with Verified Kernels" (15 October 2026). `lake check`
exports a development and rechecks it with
`leanchecker`, the official kernel without the
surrounding tooling, inside a sandbox; `--paranoid`
adds the four extra kernels and a variant of the
official kernel built with a hardened memory allocator,
which turns memory corruption into a checked abort.
Con-leche — the first Lean kernel written in Lean and
proven consistent, implemented and proven consistent
by Claude (Fable and Opus) under Joachim Breitner's
supervision at the Lean FRO — executes 0.69x the
instructions of the official kernel on the full Mathlib
export and checks it in about 100 seconds on eight
threads. Verification of lean4lean is expected "in the
next few months" (October 2026), which would make
three verified kernels in the distribution. De Moura
also records the scale problem BankProof's own
snapshot design will eventually meet: Anthropic's
formalisation of Fermat's Last Theorem is over 13M
lines of code, Mathlib 2.5M, Tau Ceti over 3M, and one
repository above 50M — binary export formats and
incremental checking with external checkers are still
to come.

**The challenge is still untouched.** Issue #1,
published 7 December 2026 at 02:58 UTC, has **zero
comments and zero pull requests** as of ~04:37 UTC on
8 December 2026 — about twenty-six hours after
publication (issue page read directly; pull-request
list read via the GitHub connector). Still expected,
not a signal.

**Pacioli is dormant.** The repository's last commit
is 20 August 2026 (`chore(ci): wire the shared vale
prose gate into nix flake check (#53)`); no commit
since, and the Reservoir page text is unchanged from
round 19. The closest prior art has stalled for over
three months; BankProof's Lean layer cannot wait on
it. No change to §9.8.6's description of pacioli's
content is needed — only its status, now recorded.

**btc-verified: the repo state, new to these docs.**
Round 19 read only the July announcement; this round
read the repository (last commit 16 November 2026,
merge of PR #256). The project now has six proved
directories — `Serialize/` (encoder/decoder pairs
with machine-checked round-trip and unique-encoding
proofs, including CompactSize), `Crypto/` (computable
SHA-256 against published test vectors; Bitcoin's
Merkle tree with proofs of exactly what a root does
and does not commit to, including the defence against
the CVE-2012-2459 duplication attack), `Transaction/`
(legacy and SegWit forms, verified serialisation both
ways, transaction ids proved binding),
`Block/` (every byte parses through a verified codec
checked against real mainnet blocks; block hashes
proved binding; the coinbase SegWit witness commitment
provably binds every witness; a chain's tip hash
provably commits to its whole history), `Script/`
(Script programs as the raw bytes consensus validates)
and `Impl/` (functions transcribed from Bitcoin Core's
own source and proved against the specification,
starting with its Merkle-root computation). The
verified decoders and computable hashes run against
actual mainnet blocks at build time, and an axiom
audit fails CI if any headline theorem depends on an
unproved assumption. Two items from the project's
research blog are recorded because they touch
BankProof directly. First, the October–November 2026
collision fix (PR #256, commit 25 October 2026):
the previous global `Sha256.Collision` hypothesis
held by pigeonhole, so every binding theorem ending
in `∨ Sha256.Collision` was provable without its
hypotheses — the fix scopes each collision witness to
the compared inputs and preserves positions through
Merkle paths, chain depths, transaction indices and
witness layers, with audited regressions showing that
global collision existence and cross-position
collisions cannot satisfy the binding conclusions.
Second, the September 2026 post "The Myth of the Valid
Transaction" proves an accounting identity for the
UTXO set: for a transaction satisfying the
transaction-local and contextual premises, the
resulting state provably conserves value — an ordinary
transaction cannot increase the total value held in
the UTXO set. The project's stated direction is a
minimal consensus model anchored to Bitcoin Core via
the libbitcoinkernel interface, with differential
fuzzing (bitcoinfuzz) as the faithfulness benchmark,
and milestones in dependency order toward
machine-checked proofs of the 21-million-coin cap and
of fork choice selecting the valid chain with the most
work.

**The Transparency Log, revised.** Horvath's paper is
now at v0.14 (revised August 2026; round 19 cited
v0.12). The live log holds nineteen leaves, including
eleven certificates over the SLH-DSA-SHA2-128s
verifier, and since tree size 14 every signed head
additionally carries a deterministic SLH-DSA
co-signature produced with the parameter set whose
verification path the log itself attests. The paper
also records, explicitly, that differential testing
exposed a model/implementation divergence — on
malformed size claims the deployed iterative
consistency verifier was not extensionally equal to
the recursive model proved in Lean — since closed.
The full paper was still not read in full this round
(abstract and summary only); the version and leaf
counts above come from the abstract as published.

**bookspec: no change.** The specification still lists
laws 1–39 with the same structure as rounds 07 and 19;
nothing new to record.

**No Lean formalisation of Merkle sum trees exists —
third check.** Re-searched this round: the nearest
things remain a zkVM program that executes one
correctly (Rand), a Lean theorem about plain Merkle
roots (btc-verified), and now one more adjacent paper
— Bateni & Kambakhsh (Nobitex Labs, October 2024),
"Understanding Leaf Structures: How Merkle Trees
Maintain Privacy in Liabilities", which keeps the
total private by putting it in a last right leaf and
proving its correctness with a zero-knowledge circuit
(no negative balances, sum computed correctly),
rather than by publishing it. That is a privacy
technique for sum trees, not a Lean formalisation of
one, and it is cited as such.

**Ecosystem context (secondary coverage, not
BankProof facts).** Two December items show where the
Lean world moved this month. Google DeepMind quietly
published "Formal Papers" on GitHub between 2 and
4 December 2026: Lean 4 formalisations of published
research papers, generated autonomously by AI
(Gemini 4 in the metadata of 27,286 of them), across
42 period repositories plus a shared library,
PaperLib — an i10X count of the metadata files on
5 December 2026 found 27,939 papers, 237,968 Lean
files, every proof kernel-checked with no `sorry`,
1,109 entries carrying a "Refuted Key Results"
section; the README itself says to expect mistakes,
no human reviewed the translations and the authors
were not contacted, and a later count the same day
found the total already down to ~25,051 after
removals. And on 20 November 2026 Levent Alpoge
released a Claude-assisted Lean 4 library claiming a
proof of the Riemann Hypothesis (17,374,215 lines,
175,187 files), with a joint statement from the Lean
and Mathlib communities. Both are recorded here as
context for what "machine-checked" now means at
scale — and as a warning: a kernel-checked proof
whose statement was written by an AI is only as good
as the statement, which is exactly the gap BankProof's
challenge tries to close by stating its theorems in
prose first (paper, Section 5) and in Lean second.

**Readings for the project (not new facts,
interpretation).** Three. First, the `BankProof.lean`
failure is a small-scale version of the project's own
thesis: an uncompiled sketch is a claim, not a proof
object — and the repo had no gate that would have
caught it, because nothing compiles the sketch. Every
`.lean` file in the repo should be compiled in CI
under the pinned toolchain; the challenge file passes
that bar, the sketch did not, and the defect was only
found because this round ran the compiler instead of
reading the file. Second, `lake check --paranoid`
gives the challenge a real acceptance procedure — a
solution PR can be rechecked by five independent
kernels — but the sandbox failure in this VM is a
reminder that the check's trust depends on the
environment running it; a solution accepted here
should be rechecked in CI, sandboxed, before merge.
Third, btc-verified's collision-scoping fix is
directly relevant to BankProof's challenge
statements: any formalisation that states binding as
"equal roots imply equal sums, unless a collision
exists" can be vacuously provable if the collision
hypothesis is global. BankProof's challenge states
`root_hash_determines_sum` under the stated
`HashAssumptions` hypotheses — those statements
deserve a re-read for the same trap in a later round,
before anyone claims the binding theorem is proved.

### 9.8.8 Fourth pass — December 2026: the vacuity re-read, and the neighbours' third month

This round closed the open item round 28 left behind —
the re-read of the challenge statements for the
global-collision vacuity trap — and re-verified the
toolchain, the challenge's untouched status, and the
neighbours. No new defect was found in the repo's own
files this round; one correction to round 28 was
registered (the Horvath paper is v0.15, not v0.14).

**Toolchain re-verified; the 4.37.0 watch closes for
now.** `formal/BankProofChallenge.lean` was compiled
directly this round, on this machine, under the pinned
Lean 4.15.0 and under the current stable Lean 4.36.0:
in both cases exit 0 with exactly nine `sorry`
warnings (lines 208, 218, 236, 251, 264, 274, 287,
299, 314) — the same result as rounds 19 and 28. The
sketch file `formal/BankProof.lean` is unchanged in
behaviour: it still **fails** under 4.15.0 (exit 1,
`typeclass instance problem is stuck` at 23:13) and
still passes under 4.36.0 (exit 0). The fix — bump
the pin, add a Mathlib import, or rework the ratios
off `Rat` — remains open, and remains a documentation
matter here, not a code change. **Lean 4.37.0 stable
has still not been released**: the GitHub API's
latest-release endpoint, read directly this round
(8 December 2026, 09:37 America/Sao_Paulo), returns
tag `v4.36.0`, published `2026-11-16T15:45:27Z`,
`prerelease: false`, `draft: false`. The newest
pre-release is still rc2 (2 December 2026). When a
stable 4.37.0 lands, the challenge file is owed a
re-verification under it.

**The vacuity re-read — round 28's open item,
closed.** The btc-verified fix (PR #256) was a
*global* collision hypothesis — a `Sha256.Collision`
held by pigeonhole — that made binding theorems
vacuously provable. The question was whether
BankProof's challenge has the same shape. It does
not, on three independent grounds, all checked this
round. First, structure: `HashAssumptions` is a
`structure` passed as a *local hypothesis* (`hH`) to
each binding theorem; the file contains no `axiom`
declaration at all, and the hypotheses are
*injectivity* statements, not existence-of-collision
statements — there is nothing in the file that could
hold a collision. Second, axioms: `#print axioms`
was run this round under 4.36.0 (scratch copy of the
challenge file with the print commands appended):
`root_hash_determines_sum` depends on axioms
`[sorryAx]`, `inclusion_soundness` on `[sorryAx]`,
and the proved `snapshot_decidable` on no axioms at
all. The only axiom in play is the placeholder the
`sorry`s themselves introduce; nothing else is
smuggled in. Third, satisfiability: the three fields
are jointly satisfiable — a Cantor pairing gives an
injective map `Nat × Nat → Nat`, and parity
separation (leaves even, nodes odd) satisfies
`disjoint` at the same time. That is a standard
mathematical argument, and it is recorded here as
reasoning, **not** as a machine-checked fact: two
attempts to machine-check the witness failed, and
the failure is informative. Lean core 4.36.0 has no
pairing function available without imports —
`Nat.pair` is an unknown identifier with no imports,
and `Encodable.encode` is unknown even with
`import Lean` (both live outside core). So a
machine-checked witness would need a hand-rolled
pairing or a Mathlib import, and the challenge
file's no-import rule is what blocks it, not the
assumptions. One scoping note for a future revision:
`leaf_inj` and `node_inj` quantify over *all* `Nat`
values, stronger than needed — only the values that
occur matter — and `disjoint` is likewise global.
Strengthening a hypothesis does not make a theorem
vacuous; it makes it conditional on more. Scoping
the assumptions to occurring values would complicate
the statements for no binding gain, and is not
recommended. **Verdict: the challenge statements are
non-vacuous conditional theorems; the re-read is
closed.** The remaining risk is the documented one:
a real hash satisfies injectivity only
computationally, never unconditionally.

**The challenge is still untouched.** Issue #1 was
checked directly this round via the GitHub connector
(comments and pull requests, all states): zero
comments, zero pull requests, ~34 hours after
publication (2026-12-07T02:58:32Z). Expected, not a
signal — but the counter is now 34 hours, and the
challenge has still had no reader at all.

**The neighbours' third month.** pacioli is still
dormant: last commit 20 August 2026 (#53), no change.
btc-verified is unchanged: last commit 16 November
2026 (the PR #256 merge). bookspec is unchanged in
structure — laws 1–39, same as rounds 07, 19 and 28
— but this round's check surfaced a detail worth
recording: its `Audit.lean` prints the axioms of
every audited theorem, and its checker requires them
to be only `propext`, `Quot.sound` and
`Classical.choice` — the same three standard axioms
BankProof's challenge allows. The axiom discipline
BankProof states in prose, bookspec enforces in CI.
The Horvath paper is now **v0.15** (August 2026, DOI
10.5281/zenodo.22057482 — the correction to round 28,
which cited v0.14), and the live Lean Transparency
Log still holds **19 leaves, tree size 19**
(ltl.zkdefi.org, read directly 8 December 2026,
12:39 UTC). The live page adds a war story this
round's earlier reads had not surfaced: the
mechanised model caught the deployed verifier
omitting a single condition of RFC 9162 — **3,867
wrong acceptances across 73,573 adversarial cases,
zero after the fix** — and the log keeps its bad
days: leaves 0–3 are historical audit-failure
attestations, retained forever, and the provider
Merkle-verified its own signing library's leaf
(index 13, 44/44 certificates) before signing the
head. **No Lean formalisation of Merkle sum trees
exists — fourth check.** The nearest neighbour was
re-read this round: the Rand Protocol proof-of-
liabilities documentation describes a fixed
32-leaf SHA-256 Merkle sum tree (domain-separation
bytes 0 for leaves, 1 for nodes), built inside a
zkVM program that proves the sums are computed
correctly — and it states, explicitly, the attack a
bare sum tree cannot detect: a custodian who writes
a parent's sum smaller than its children's, which no
single inclusion path can catch. That is the same
attack class BankProof's design closes by
construction (`treeSum` is a derived function, not
a stored field; Theorems 3 and 5), and the Rand doc
is now the clearest published statement of why the
closure matters.

**The ecosystem, December 2026.** The Riemann
verification finished end to end: Andrew Sutherland's
MIT page records the Lean default kernel and the
paranoid kernel both accepting the full export
(22–23 November 2026), `lake comparator` (v4.36.0)
passing end to end on 25 November, lean4lean
passing module by module over all 175,187 modules,
and Waterloo clearing the 76K-line compact edition
across all six checkers. The Clay Mathematics
Institute's statement of 4 December 2026 calls the
announcement a moment of enormous historic
significance while affirming that the Millennium
Prize rules — qualifying publication, two years,
broad acceptance flowing from understanding — still
apply, and its problem page still lists the Riemann
Hypothesis as Active. Alpöge announced more on
7–8 December (abc over number fields, Vojta's
conjecture, effective Mordell) — Lean statements
only, no released proofs. Nature published a guide
to Lean on 3 December 2026, and Papex Labs re-ran
the Lean code behind 55 AI-assisted claims on 2–3
December across twenty Lean versions (4.27.0 to
4.37.0-rc1), recording what "checked in Lean"
covers — and what it does not. DeepMind's Formal
Papers moved fast and then shrank: 27,939 papers
counted 5 December, **25,031 on a recount of 6
December — 2,909 removed, about 10.4%, with no
explanation from DeepMind** — and a count of 8
December puts the collection at roughly 270 million
lines of Lean (~190M across ~25,000 papers, ~80M
in PaperLib). One real correction did surface on
6 December: a number theorist pointed to a paper
whose notes fix three small errors in the source.
lean4lean's own verification has no new status since
de Moura's October 2026 post ("in the next few
months"); what is new is the scale at which it has
now been exercised — the full Riemann export, module
by module, in November.

**Readings for the project (not new facts,
interpretation).** Three. First, the vacuity re-read
verdict is worth stating as a rule: every
formalisation that takes "no collision" as a
hypothesis should ship the satisfiability witness
alongside it, or a reviewer cannot tell a
conditional theorem from a vacuous one. BankProof's
challenge passes the test — the witness exists
mathematically — but it passes it in prose, not in
Lean, because core Lean has no pairing function to
write the witness with. That gap should be closed
before a solver needs a concrete hash, not after.
Second, the pairing-function gap is a small parable
about the no-import constraint: the rule keeps the
challenge file barrier-free (plain `lean`, no
project, no dependencies), and the same rule
forbids the very tools a solver would reach for
first. If a solution ever needs a concrete hash
function, the file will need either a hand-rolled
pairing or a relaxed import rule — a decision to
make deliberately, not to discover mid-solution.
Third, Rand Protocol and the LTL point the same
way from opposite directions: Rand states the attack
a bare sum tree cannot see, and the LTL's 3,867
wrong acceptances show a mechanised model catching
what adversarial testing missed. The Lean layer's
value is in the properties testing cannot see — a
smaller parent sum, a missing RFC condition — not
in re-checking arithmetic. That is also why the
challenge's hardest theorem is inclusion soundness,
not the ratio checks.

**Correction registered this round.** Round 28 cited
the Horvath paper as v0.14. The live LTL site now
lists the paper as **v0.15** (August 2026, DOI
10.5281/zenodo.22057482); v0.14 is superseded. The
leaf count (19) and the SLH-DSA co-signature
behaviour (since tree size 14) are unchanged.

### 9.8.9 Fifth pass — December 2026: the satisfiability witness, machine-checked with zero axioms

This round closed the open item round 36 left behind
— the machine-checked satisfiability witness for
`HashAssumptions` — and it closed it in the
strongest form available: the witness is proved in
Lean core with **no imports and no axioms at all**.
The file is preserved as a research artifact,
`docs/research/2026-12-08-round-46-witness.lean`,
and compiles clean under plain `lean` with exit 0
under three toolchains — 4.15.0 (the challenge's
pin), 4.36.0 (current stable) and 4.37.0-rc2 — with
`#print axioms hashAssumptions_satisfiable`
reporting "does not depend on any axioms" under
all three.

The construction. Triangular numbers are defined
by recursion, `tri (n+1) = tri n + (n+1)`, so no
division is used anywhere. The pairing is
Cantor-style, `pair a b = tri (a+b) + b`, and its
injectivity follows from the two-sided bound
`tri (a+b) ≤ pair a b < tri (a+b+1)` plus strict
monotonicity of `tri`, proved by induction on
`Nat.le`. Domain separation needs no parity
reasoning: the witness hashes tag the pair,
`hl id bal = pair 0 (pair id bal)` and
`hn h₁ s₁ h₂ s₂ = pair 1 (pair (pair h₁ s₁)
(pair h₂ s₂))`, so a leaf hash and a node hash
differ already in the tag, and `Nat.noConfusion`
closes the disjointness case. The witness is a
pair of `Nat → Nat` functions, not a claim about
any real hash: it shows the assumption structure
is jointly satisfiable, which is exactly what the
vacuity re-read of round 36 required — a
conditional theorem whose hypotheses can hold.

Three core-Lean findings fell out of the
construction, each verified by a minimal test
file this round. First, `by_contra` is **not**
in Lean core — it is a Mathlib tactic; the
no-import file proves the same step from
`Nat.lt_trichotomy` instead. Second, **`omega`
proofs depend on `[propext, Quot.sound]` even in
core Lean**: a one-line `n < n + 1` proved by
`omega` carries both axioms, while the same fact
proved by `Nat.lt_succ_self` carries none — so
the witness avoids `omega` throughout. Third,
**`Nat.add_left_cancel` and
`Nat.add_right_cancel` in Lean core depend on
`propext`**; the witness replaces them with
two-line induction proofs (`add_left_cancel'`,
`add_right_cancel'`), which are axiom-free. Two
smaller gaps: `Monotone` and
`Nat.monotone_nat_of_le_succ` are unknown in
core Lean without imports, and `cases <term>
with` fails where `cases <hypothesis> with`
succeeds — the scrutinee must be a local
hypothesis for the `with` alternatives to parse.
The first version of the witness, using parity
(`2 * pair …` vs `2 * pair … + 1`) and `omega`,
compiled but depended on `[propext,
Classical.choice, Quot.sound]`; the tag version
with explicit lemmas removes all three.

Toolchain re-verified this round. The challenge
file is unchanged: exit 0, nine `sorry` warnings
on the same lines (208, 218, 236, 251, 264, 274,
287, 299, 314), under 4.15.0, 4.36.0 and
4.37.0-rc2. The sketch `formal/BankProof.lean`
still fails under its own pin (4.15.0, stuck
typeclass, 23:13) and still passes under 4.36.0 —
and now also under 4.37.0-rc2. Lean 4.37.0
stable is still unreleased: the GitHub API's
latest-release endpoint, read directly this
round, returns v4.36.0 (published
2026-11-16T15:45:27Z, prerelease false), and the
releases list shows v4.37.0-rc2 published
2026-12-02T16:48:34Z. Issue #1 is still
untouched: zero comments, zero PRs, about 44
hours after publication (2026-12-07T02:58:32Z).

Neighbours, fifth check. pacioli is dormant
(last commit 20 August 2026, #53); btc-verified
is unchanged (last commit 16 November 2026, PR
#256 merge). bookspec is unchanged: the front
page at git.swaits.com still lists laws 1–39
(`spec/laws.md`), the Lean theorems as
`Bookspec.law_*`, and the `Audit.lean`
requirement that every audited theorem's axioms
be only `propext`, `Quot.sound` and
`Classical.choice`; the commit log was not
visible from the front page this round, so no
latest-commit date is recorded. Horvath's paper
is confirmed at v0.15 on the live LTL site
(August 2026, DOI 10.5281/zenodo.22057482, 25
pages); the live log still has 19 leaves, tree
size 19, log id `205e4c389cb143e0…`. New detail
from the live page: leaf 18 attests the
SLH-DSA implementation (`fips205-slhdsa-verified`,
11/11 certificates proven) and the accumulator
itself is attested at 61/61; the RFC 9162 war
story is confirmed on the page (3,867 wrong
acceptances across 73,573 adversarial cases,
zero after the fix).

Ecosystem. lean4lean's own verification has no
new status since de Moura's October 2026 post
("in the next few months"); what is new is the
scale at which it has now been exercised — the
full Riemann export, module by module, in
November, with the four checkers accepting
within about eight hours (secondary coverage:
nanoda 27m42s; con-leche 3m15s for 1.468
million declarations). The same coverage
records that in July–August 2026 AI systems
built false proofs that Lean's official kernel
accepted, by seven routes — two of which also
got past the main second checker of the time —
which is why 4.35.0 ships four extra kernels.
Alpöge's 7–8 December announcement is now
concrete: abc over number fields, effective
Roth, effective Mordell, Vojta, effective
Zilber-Pink for mixed Shimura varieties, a
candidate notion of absolute shtuki, and a new
proof of ERH/Artin/Dedekind — but the public
artifact is 41 Lean files, 7,424 lines, with
theorem statements only and every proof
replaced by `sorry`, the key new definition
withheld, and the proofs promised "out soon"
(secondary coverage; the author says some
statement files still contain errors). DeepMind's
Formal Papers keeps moving: recounts put it at
25,031 works (FourWeekMBA, 6 December) and
24,504 (joho-todai, 6 December 00:16 UTC),
against 27,939 counted on 5 December — and one
count breaks the 24,504 down as 18,152 papers
with notes on differences in statements, 5,076
with standard Lean axioms only, 1,256 with
notes on formalization, and 20 using a cited
theorem as an unproved axiom; 1,109 papers
carry a refuted-results section; a line count
of 8 December puts the collection at roughly
270 million lines of Lean (~190M across ~25,000
papers, ~80M in PaperLib).

**Readings for the project (not new facts,
interpretation).** Three. First, the vacuity
rule round 36 stated — every formalisation that
takes "no collision" as a hypothesis should ship
the satisfiability witness alongside it — is now
discharged in the strongest form: zero axioms,
not merely satisfiable. The witness can now be
appended to the challenge file as an appendix,
so a solver meets the assumption structure
already inhabited instead of merely asserted;
that merge is a decision for a round allowed to
touch `formal/`, not this one. Second, the
no-import constraint has a now-measured price:
three core gaps (`by_contra`, pairing, and the
`omega`/cancel-lemma axiom footprints) each cost
a workaround, and the workarounds are the kind
of thing a solver would also have to discover.
The constraint is worth keeping — it is what
makes the challenge barrier-free — but its price
should be documented as a known cost, and the
witness file is the documentation. Third, the
abc episode is a live demonstration of the
`sorry` problem at world scale: 41 files of
statements with `sorry` are a claim, not a
proof, and the discipline the challenge
enforces — no `sorryAx` in `#print axioms` —
is exactly what separates Alpöge's Riemann
release (17.4M lines, four independent
checkers) from the abc release (7,424 lines,
zero proofs). The seven false-proof routes are
the same lesson from the other side: a kernel
can be wrong, which is why the project checks
its files under several toolchains and why
`lake check` matters when it lands.

**Open / unresolved.** `formal/BankProof.lean`
fix (bump the pin to 4.36.0 for the sketch, add
a Mathlib import, or rework the ratios off
`Rat`) — not done in this round (docs-only
mandate); the file currently compiles only
under ≥4.36.0 as written. The witness is not
yet merged into the challenge file — it lives
as a research artifact; merging it needs a
round allowed to touch `formal/`. Lean 4.37.0
stable release — watch; the witness and the
challenge already compile under rc2. lean4lean
verification completion ("in the next few
months", de Moura, Oct 2026) — watch; no new
status this round. Horvath paper still not
read in full (abstract, live site and summaries
only). Sandboxed `lake check` unusable in this
VM (bwrap / proc mount denied) — CI, not this
machine, is where a trust-grade check should
run. Rand Protocol docs not re-read this round.
Issue #1 still untouched. No real bank data, no
solvency claim about any named bank — per the
rules.

### 9.8.10 Sixth pass — December 2026: the Horvath paper read, lean4lean published, bookspec grows to 47 laws

This round closed the open item round 46 left
behind — the Horvath paper, until now known only
from its abstract, its live log and summaries —
and re-verified the whole toolchain under the
same three versions. The paper was read in full
(body; appendices D–E only partially examined)
through the Zenodo record preview, and its
findings are now part of the documentation
rather than a pointer to it.

**Toolchain, re-verified.** The challenge file
still compiles with exit 0 and the same nine
`sorry` warnings under 4.15.0, 4.36.0 and
4.37.0-rc2. The sketch still fails under 4.15.0
with the same stuck typeclass instance at 23:13
and still passes clean under 4.36.0 and
4.37.0-rc2. The witness file still compiles
under all three with `#print axioms` reporting
no axioms for `hashAssumptions_satisfiable`,
`pair_inj`, `tri_mono`, `add_left_cancel'` and
`add_right_cancel'`. Lean 4.37.0 stable is
still unreleased: the latest stable remains
v4.36.0 (published 16 November 2026) and the
newest prerelease remains v4.37.0-rc2 (2
December 2026), checked against the GitHub
releases API on 9 December 2026.

**Horvath (2026), read.** "Accountable
Distribution of Machine-Checked Correctness
Evidence", v0.15, August 2026, 25 pages, Zenodo
DOI 10.5281/zenodo.22057482, CC BY 4.0
(published 22 August 2026; file
`ltl-paper-v0.15.pdf`, 224.0 kB). The paper
defines *accountable replay attestation*: a
specialised operator performs an expensive
deterministic replay once and publishes a
structured observation — repository, commit,
toolchain, environment, and per theorem its
name, status and exact axiom-name set — in a
signed append-only log (an RFC 9162 Merkle
tree). A light consumer verifies a signed tree
head and a logarithmic inclusion proof, pins
the history, and applies its own policy to the
exact axiom sets. The construction does not
prove the operator's observation true; it
makes the claim immutable inside a signed
view, comparable across consumers, and
attributable when incompatible signed views
are compared. The formal core is a
transparency-of-attestation scheme (Definition
1), accountable replay distribution
(Definition 2, clauses (i)–(iv) as games in
§5.4), an inclusion theorem (Theorem 2: an
incompatible pair of inclusions extracts a
SHA-256 collision, with Bpb ≤ 2(⌈log2 n⌉ + 1)
hashes), consistency results (Theorems 6–7,
Lemma 5, the FORK game with prefix transport),
two propositions a consumer can use without
replaying (Proposition 1: reject without
replay; Proposition 2: policy separation —
signed heads impose no policy), and a
composition theorem (Theorem 8: the LTL
construction is collision-extractably
accountable, Bhist = O(ℓ log nℓ); receipt
verification costs one Ed25519 signature plus
a logarithmic number of SHA-256 hashes),
with Corollary 1. The mechanisation coverage
(Table 3) is honestly split: inclusion 61
human-reviewed certificates; consistency 6;
scheme-level games 0 — explicit reductions in
the paper, not mechanised; two-transcript
comparison 0; prefix transport 0; SLH-DSA 11
certificates (five uninterpreted hash oracles
— h_msg, f, h, t_l, t_len — and a
137-case differential test with zero
divergences, 28 s). The public log held 19
leaves at 15 August 2026 (root
`7ee23940…`, twelve retained heads); leaf 12
is the Lean mechanisation of the accumulator's
own security arguments, 222 constants
compiled, with a single project-specific
uninterpreted SHA-256 boundary axiom. Since
tree size 14 every signed head also carries a
deterministic SLH-DSA co-signature, produced
with the parameter set whose verification path
the log itself attests (leaf 18). Costs: an
Ed25519 fork replay takes about 30 minutes;
the FORK-game quotas (Table 2) run from 50 s
for one fork to two weeks for 100,000.
Accumulator property tests: 1,000 random
leaves × 10,000 random pairs, 100,000
inclusion paths, 40,000 consistency pairs,
7,500 transport pairs, 200 paths. The
paper's war story is a differential-testing
catch: in 73,573 tied-size boundary cases
there were 3,867 divergences, all one-sided —
the deployed iterative consistency verifier
accepted what the Lean-proved recursive model
rejected, because the verifier omitted the
terminal condition sn = 0 of RFC 9162
§2.1.4.2 step 7 (a valid 2 → 3 proof could be
accepted under a false 1 → 3 size claim). The
issue was closed, with a three-way regression
showing zero divergences after the fix, and
the paper reports the pre-fix measurements.
Limitations (§9, public KNOWN-GAPS file, 15
items) include trust in the operator's
observation, replay-harness integrity, the
source–binary gap, and witness/key
distribution. Consumer prototypes exist in
Rust and Python; proof portability between
RISC Zero and Betrusted differs by 27 lines.

**lean4lean, published and stress-tested.**
Carneiro's "Lean4Lean: Verifying a
Typechecker for Lean, in Lean" is now a
published paper (TYPES 2025, LIPIcs vol. 384,
pp. 2:1–2:23, 2026, DOI
10.4230/LIPIcs.TYPES.2025.2): the first
complete typechecker for Lean 4 other than
the C++ reference implementation, running
20–50% slower and usable to verify all of
Mathlib, with the verification already paying
off in one soundness bug found and fixed. The
Riemann Hypothesis verification page
(Sutherland, MIT, updated 21 November 2026)
records lean4lean (commit `67f63b0c`, built
with Lean v4.33.1) accepting all 175,187
modules of the export — 175,182 with default
settings, five hitting the default step limit
on `decide +kernel` computations. One
distribution oddity, recorded as observed
rather than explained: the GitHub API path
`leanprover/lean4lean` returns 404 as of 9
December 2026; the code evidently exists
elsewhere (the RH page cites a commit hash),
but the public repository path is not
reachable from here.

**bookspec grows: 39 → 47 laws.** The file
`spec/laws.md`, read directly through the
Gitea API on 9 December 2026, now holds 47
rows (laws 1–47), correcting round 46's
"laws 1–39, unchanged": the front page still
says "(1 – 39)" but its text is stale — the
file governs. The eight new laws (40–47)
cover rounding to a step, foreign amounts
booked at the transaction-date rate,
largest-remainder splits, equal-months
schedules, percentages, net pay, aging
buckets, and law 47, "a write is one
transaction, exactly once". The latest commit
is 21 November 2026 (`5127b5b9b110`, merge of
law 47). The axiom discipline is unchanged:
every audited theorem's axioms are only
`propext`, `Quot.sound` and
`Classical.choice`.

**Neighbours, re-checked.** pacioli remains
dormant (last commit 20 August 2026).
btc-verified is unchanged (last commit 16
November 2026, PR #256 merge). The Rand
Protocol proof-of-liabilities docs were
re-read in full and are unchanged since round
36 (last verified 30 September 2026 against
fullnode commit `48dc04b`, chain 18; same 32
leaves, 7,492 cycles, 12,489 gas). The LTL
live log is unchanged: 19 leaves, tree size
19, v0.15. Issue #1 is still untouched: zero
comments, zero pull requests, ~54 hours after
publication (created 2026-12-07T02:58:32Z,
checked 9 December 2026).

**Ecosystem.** The Alpöge abc claim is still
a claim: as of 9 December 2026 no proofs have
been released, and the statements-only archive
(41 Lean files, 7,424 lines, every proof a
`sorry`) is now confirmed by an independent
file-by-file examination (Rubinstein's
Waterloo overview: all 41 files read, not
compiled; three files on zeta and
L-functions, 38 on effective Diophantine
geometry; the proposed absolute shtuka has no
file in the archive). The claimed list has
grown since round 46: Artin holomorphy and
decidability of the Skolem problem are now
among the announced results, and the author
says he hopes other researchers will examine
the new definition in 2027. In parallel, the
resolution of singularities in characteristic
p was solved (Lean code compiles; Masullo).
DeepMind Formal Papers has no new count this
round: the last values stand (25,031 works on
6 December, ~270M lines on 8 December) and
were not re-counted. A new registry worth
watching: Palomar (palomar-registry.org),
whose first entry (SPLAT, registered 3
December 2026) records a mechanically
verified Lean proof checked by Lean's kernel
and by the independent kernels nanoda and
con-ron under Lean v4.36.0 — a comparator-run
registry of the kind the BankProof challenge
will need when solutions arrive.

**Readings for the project (not new facts,
interpretation).**

- Horvath's design is the closest existing
  answer to BankProof's distribution problem.
  The proof producer and the proof consumer
  are different parties, and the log — not the
  signature — is what lets a light consumer
  hold the producer accountable without
  re-running the replay. BankProof's proof of
  liabilities has the same shape: a heavy
  computation (Merkle sum tree plus proof)
  done once, consumed by many light verifiers.
  The pin rule is directly reusable: a
  consumer pins history and rejects any later
  view that contradicts it.
- The differential-testing catch is a warning
  for BankProof's own verification story. The
  model and the deployed verifier diverged on
  a boundary condition (sn = 0), and only
  adversarial boundary testing caught it.
  The challenge's `#print axioms` discipline
  catches missing proofs, not
  model/implementation divergence. The
  witness file and the challenge should be
  tested against adversarial boundary cases
  too, and the gap should be named where the
  challenge states its guarantees.
- The split in Table 3 — accumulator
  mechanised (61 certificates), scheme-level
  games unmechanised (0) — is an honest
  split worth imitating. BankProof should
  state explicitly which parts are
  machine-checked and which are paper
  reductions, rather than letting one
  machine-checked component stand for the
  whole.
- lean4lean's TYPES publication plus the
  Riemann stress test (175,187 modules
  accepted) strengthens the case for a
  second-kernel check on the challenge's
  eventual solutions: the infrastructure for
  it now exists and has been exercised at
  world scale.
- bookspec's growth into rounding, FX,
  payroll and aging (laws 40–47) shows the
  same pattern BankProof should expect: the
  accounting invariants that matter in
  production are the mundane ones. The
  double-entry core is necessary but not
  sufficient — a solvency proof that cannot
  state what rounding a deductible amount
  means will be asked about it by the first
  auditor who reads it.

**Open / unresolved.** `formal/BankProof.lean`
fix (bump the pin to 4.36.0 for the sketch, add
a Mathlib import, or rework the ratios off
`Rat`) — not done in this round (docs-only
mandate); the file currently compiles only
under ≥4.36.0 as written. Unchanged since
round 28. The witness is not yet merged into
the challenge file — it lives as a research
artifact; merging it needs a round allowed to
touch `formal/`. Lean 4.37.0 stable release —
watch; the witness and the challenge already
compile under rc2. lean4lean verification
completion ("in the next few months", de
Moura, Oct 2026) — watch; the TYPES 2025
paper is published but the full verification
is still pending, and the public repository
path returns 404. Horvath paper — read in
full this round except appendices D–E, which
were only partially examined. Sandboxed `lake
check` unusable in this VM (bwrap / proc
mount denied) — CI, not this machine, is
where a trust-grade check should run. Issue
#1 still untouched. Alpöge abc proofs —
watch; still statements only. No real bank
data, no solvency claim about any named bank
— per the rules.

### 9.8.11 Seventh pass — December 2026: the Horvath paper finished (appendices D–E), Geiger's forensic audit of Alpöge's 41 files, toolchain re-verified

The seventh pass of the Lean / double-entry-accounting
topic (updating round 56, the sixth pass) closes the
one item round 56 left open and adds one independent
audit of the week's most-discussed Lean artefact.

**Horvath, appendices D–E — now read in full.**
The two appendices occupy pages 24–25 of the 25-page
paper and contain no numbered theorems or lemmas; they
are two tables with explanatory paragraphs, and they
are where the paper's axiom discipline becomes
concrete enough to copy.

Appendix D, "Four Ed25519 verification tiers" (p. 24),
lists four tiers, each with its upstream Lean
declaration: T1, byte-level acceptance equation,
`verify_accepts_iff`; T2, canonical encoding lift,
`verify_accepts_iff_point`; T3, injectivity / point
equation, `verify_accepts_iff_point_eq`; T4,
constructive decompression lift,
`verify_accepts_iff_decompress`. One paragraph follows:
all four tiers share one opaque boundary — the
SHA-512 challenge hash and the selected wire-format
interfaces (§6); the arithmetic and group certificates
beneath them rest on Lean's foundational axioms alone.
The tiering is the point: a consumer who trusts only
the byte-level equation need not trust the
decompression lift, and the paper says so in the
table rather than in prose.

Appendix E, "SLH-DSA verification certificates and
their cones" (pp. 24–25), covers eleven certificates
over the extracted SLH-DSA-SHA2-128s verify path
(leaf 18): ten loop theorems plus one acceptance
characterisation, `slh_verify_128s_accepts_iff`.
The table's eight layers, with the uninterpreted
hash oracles in each certificate's cone:

| Layer | Lean declaration(s) | Oracles in the cone |
|---|---|---|
| Digit/byte plumbing | `to_int_loop_eq`, `to_byte_loop_eq`, `wots_csum_loop_eq`, `base2b_outer_loop_eq` | — (none) |
| Chain walk | `chain_free_loop_eq` | f |
| WOTS pk recomputation | `wots_loop1_eq` | f |
| XMSS Merkle ascent | `xmss_loop_eq` | h |
| FORS inner ascent | `fors_inner_loop_eq` | h |
| FORS outer loop | `fors_outer_loop_eq` | f, h |
| Hypertree walk | `ht_loop_eq` | f, h, t_l |
| Acceptance characterisation | `slh_verify_128s_accepts_iff` | all five |

The five oracles model the parameter set's SHA-256
hash-suite instantiations: `h_msg` (message digest),
`f` (chain step and FORS leaf), `h` (Merkle node),
`t_l` and `t_len` (the WOTS and FORS compressors —
two axioms over what is one Rust primitive,
deliberately conservative, with the source's naming
inversion against the standard's T_l/T_k documented
at the declarations). Beyond Lean's three foundational
axioms, each certificate's exact axiom set is the
listed oracles, enforced by the audit as set equality
in both directions — the table is machine-checked,
not documentation. The cone grows with the layer:
pure digit/byte arithmetic rests on the kernel alone;
the apex carries all five oracles.

Two structural facts in the closing paragraph matter
for BankProof. First, the acceptance characterisation
is proved directly from the verifier's structure, not
by composing the ten loop theorems — it would remain
provable if any of the ten were deleted. Second, each
loop certificate carries assurance only insofar as a
human has checked its reference fold against the
corresponding FIPS 205 algorithm. The paper is
explicit that the machine check ends where the
human check of the model begins — the same boundary
round 56 flagged from the differential-testing catch,
now stated inside the paper's own appendix rather
than inferred from it. With appendices D–E read, the
Horvath paper is now read in full (body in round 56,
appendices A–C in round 56, D–E in this round).

**Geiger's forensic audit of Alpöge's 41 files.**
Geiger, L. (2026), "Forensic Architecture, Kernel
Type-Checking Audit, and the 12 + j Ackermann
Induction Ladder of Alpöge's 41 Lean Statements",
Zenodo, published 8 December 2026, CC BY 4.0
(concept DOI 10.5281/zenodo.24977938; this version
DOI 10.5281/zenodo.24983273; files
`alpoge_41_lean_forensics_de.pdf` /
`alpoge_41_lean_forensics_en.pdf`; record verified
via the Zenodo API 9 December 2026). The audit takes
the archive as released — `statements_only.tar.gz`,
69,913 bytes, SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`,
41 comment-free Lean 4 specification files, 7,424
lines, each ending with a single `sorry` leaf — and
runs a cold kernel audit on it: all 41 files elaborate
cleanly with exit code 0 in 130.024 s under Lean
v4.36.0 + Mathlib4 (`fc4f59e5`), across 1,016 `def`,
53 `abbrev`, 49 `structure` and 47 instance-level
registrations, with a uniform axiom footprint of
`[propext, sorryAx, Classical.choice, Quot.sound]`
and zero custom axioms (findings as reported in the
paper's abstract; the paper itself was not opened
this round). The audit also reconstructs the
dependency graph from the flattened declarations —
including the minimal Weierstrass cancellation shift
n ↦ n + 5 turning tower 3 (12n + 90) into tower 3
(12n + 150) between the abc and Szpiro files — and
reports a 41-stage Grassmann exterior-power reduction
keeping the Subspace-theorem corollaries within
Grzegorczyk class E3. What the audit does not do is
what no audit of this archive can do: the proofs are
still absent, the key definition is still withheld,
and the statements' correspondence to the announced
mathematics still rests on the authors' word. Alpöge
still has no proof published as of 9 December 2026;
the Wikipedia entry on the Skolem problem now records
the December 2026 announcement with the same caveat
(formal statements released, proofs not made public,
claim not independently verified). The audit is
nonetheless the first independent, machine-checked
statement about the archive: the statements are
well-formed Lean, they elaborate, and they carry no
hidden axioms beyond `sorryAx`.

**Toolchain re-verified, unchanged.** `lean
formal/BankProofChallenge.lean` under 4.15.0, 4.36.0
and 4.37.0-rc2: exit 0, nine `sorry` warnings (lines
208, 218, 236, 251, 264, 274, 287, 299, 314) under
all three. `lean formal/BankProof.lean` under 4.15.0:
exit 1, typeclass instance problem stuck at 23:13;
under 4.36.0 and 4.37.0-rc2: exit 0, clean. Witness
(`docs/research/2026-12-08-round-46-witness.lean`)
under all three: exit 0; `#print axioms` —
`hashAssumptions_satisfiable`, `pair_inj`,
`tri_mono`, `add_left_cancel'`,
`add_right_cancel'` depend on no axioms. Lean 4.37.0
stable is still unreleased: latest stable v4.36.0
(published 2026-11-16T15:45:27Z); releases list
v4.37.0-rc2 (2026-12-02), v4.37.0-rc1 (2026-11-18),
v4.36.0. Lean master latest commit 2026-12-09T13:46:41Z,
"test: add benchmarks for the kernel's unit-like eta
check (#17075)". The lean4lean repository path still
returns 404 via the GitHub API (9 December 2026).

**Neighbours, unchanged.** Issue #1: open, 0
comments, updated 2026-12-07T03:23:20Z; pull
requests 0 — about 60 h after publication, still
untouched. pacioli: last commit 20 August 2026
(#53). btc-verified: last commit 16 November 2026
(PR #256 merge). bookspec: `spec/laws.md` read
directly via the Gitea API — 47 numbered laws
(max 47), 159 lines; latest commit 21 November 2026
(`5127b5b9b110`, law 47); the front page still says
"(1 – 39)". Lean Transparency Log live site: tree
size 19, v0.15 — unchanged. Rand Protocol
proof-of-liabilities docs: unchanged, still "Last
verified against fullnode commit `48dc04b` (chain 18)
on 2026-09-30".

**Ecosystem.** The Palomar registry, whose first
entry (SPLAT, 3 December 2026) round 56 recorded,
is growing daily: entries registered 9 December 2026
include PALOMAR-2026-12-09-000021 (proof of
arXiv:2501.03234 Conjecture 4.4) and
PALOMAR-2026-12-09-000003 (Erdős Problem #264,
irrationality sequence), with further entries on
8 and 7 December; each entry records the Lean
version, the proof and statement checksums, and
verification by Lean's kernel plus the independent
kernels con-ron and nanoda. DeepMind Formal Papers:
no new count this round; the last values stand
(25,031 works, recount 6 December 2026; ~270M
lines, Lichtman, 8 December 2026).

**Project readings.** (1) Appendix E's cone table is
the format BankProof's own audit story should
imitate: for every certificate, the exact axiom set,
enforced as set equality, not asserted in prose —
the challenge's eventual solutions should be
required to state their axiom footprint the same
way. (2) The acceptance characterisation proved
directly from the verifier's structure, independent
of the loop theorems, is a design pattern for the
challenge: prove the acceptance predicate directly
and let the loop lemmas be supporting evidence, so a
divergence in a loop proof cannot silently carry the
acceptance claim with it. (3) Geiger's audit shows
what a cold kernel audit can and cannot settle about
a `sorry`-laden archive — well-formedness and axiom
footprint, yes; truth of the statements, no. The
same distinction applies to BankProof's challenge:
nine `sorry` warnings are a precise, checkable
statement of what is unproved, and nothing more.
(4) Palomar's per-entry record — Lean version,
checksums, two independent kernels — is the
distribution model the Horvath paper argues for,
now operating as a public registry; BankProof's
challenge should be submittable there when a
solution exists.

Open / unresolved: `formal/BankProof.lean` fix (bump
the pin to 4.36.0 for the sketch, add a Mathlib
import, or rework the ratios off `Rat`) — not done
in this round (docs-only mandate); the file currently
compiles only under ≥4.36.0 as written. The witness
is not yet merged into the challenge file — it lives
as a research artifact
(`docs/research/2026-12-08-round-46-witness.lean`);
merging it needs a round allowed to touch `formal/`.
Lean 4.37.0 stable release — watch; the witness and
the challenge already compile under rc2. lean4lean
verification completion ("in the next few months",
de Moura, Oct 2026) — watch; the TYPES 2025 paper is
published but the full verification is still pending,
and the public repository path returns 404.
Horvath paper — now read in full, appendices D–E
closed this round. Sandboxed `lake check` unusable in
this VM (bwrap / proc mount denied) — CI, not this
machine, is where a trust-grade check should run.
Issue #1 still untouched. Alpöge abc proofs — watch;
still statements only, now with Geiger's independent
kernel audit of the statements. No real bank data, no
solvency claim about any named bank — per the rules.

### 9.8.12 Eighth pass — December 2026: Prizmic builds on Alpöge's statements, Palomar keeps growing, the toolchain re-verified

Research round 76 (10 December 2026) revisited the
formal foundations a day after the seventh pass. The
picture is: a first formal work builds on Alpöge's
statements instead of only auditing them; the Palomar
registry keeps growing and produces its first visible
downstream effect; the toolchain is unchanged; the
lean4lean repository is gone.

Prizmic, M. V. (2026), "Consequences of Alpöge's
announced statements, with Lean derivations: from
Fermat–Catalan and Pillai to Artin's primitive root
conjecture and Serre's uniformity question" (Zenodo,
published 9 December 2026, DOI
10.5281/zenodo.24985078) derives ten consequences in
Lean 4 with Mathlib from Alpöge's statements exactly
as released. From the abc statement: (1) the
Fermat–Catalan conjecture, with ck ≤ T1764,
T = 2^2^2^582, for every coprime solution of
am + bn = ck with 1/m + 1/n + 1/k < 1; (2) Pillai's
conjecture; (3) the weak form of Hall's conjecture,
|y2 − x3| ≫ε |x|1/2−ε; (4) for each A ≥ 1,
x! + A = y2 has finitely many solutions, so Brocard's
equation n! + 1 = m2 has finitely many; (5)
infinitely many primes are not Wieferich primes;
(6) the largest prime factor of n! + 1 divided by n
tends to infinity (Erdős Problem #977). From the
four-term statement: (7) for each k ≥ 7, k ≠ 8,
equations such as ak + bk = ck + dk and
ak + bk + ck = dk have only finitely many primitive
non-trivial solutions, and none once k·log 2 >
ack(13,30). From the Extended Riemann Hypothesis
statement: (8) ERH exactly as formal-conjectures
states it, for every number field, hence, through the
published theorems of Hooley (1967) and of
Breuillard–Varjú (2019), Artin's primitive root
conjecture and Green's Problem 93; (9) from the
Serre uniformity statement: Serre's uniformity
question over ℚ has a positive answer, with bound
2^2^161. Everything is conditional on Alpöge's
announced theorems, whose proofs were not public
when the note was written. The Lean files carry no
`sorry`; axioms propext, Classical.choice,
Quot.sound; Lean v4.33.1, Mathlib 0df444a3;
repository github.com/markprizmic1-source/
oeis-conjecture-proofs at commit 21d… — as reported
in the paper's abstract (OpenAlex W7248862141); the
paper itself was not opened this round. A companion
catalogue of the same derivations is at
amosturchet.github.io/0812-consequences. Alpöge's
proofs remain unreleased as of 9–10 December 2026
(secondary coverage: explainx.ai, neoteo.com).

The Palomar registry keeps growing: four further
entries registered 9 December 2026, not recorded in
round 66 — PALOMAR-2026-12-09-000065 (proof of Ben
Green's Open Problem 55, the diagonal Gowers-type
inverse theorem, formalising Nevil Wrigley's proof,
hexagon:2611.00905v1); PALOMAR-2026-12-09-000047
(the hypergraph removal lemma, following Tao's proof
by a regularity lemma and a counting lemma, density
bound given by the Ackermann function);
PALOMAR-2026-12-09-000032 (dimension-uniform
same-set counting for the Gaussian law of BKLM
Conjecture 6.1, arXiv:2608.17365 §6);
PALOMAR-2026-12-09-000001 (a certified upper bound
of 0.380855628332898537 for Erdős's Minimum Overlap
Problem, Erdős Problem #36, Lean 4.36.0 / Mathlib).
No entries registered 10 December 2026 were found.
And a first downstream effect is visible: Erdős
Problem 881 is now marked research-solved in Formal
Conjectures — formal-conjectures issue 8954 closed
as completed by PR 9223 on 4 December 2026, via
Palomar entry PALOMAR-2026-12-03-000121 (negative
answer to Erdős 881; two theorems,
`erdos_881_disproof` and `erdos_881_counterexample`;
Comparator confirmed, replayed through Lean's kernel
and the independent nanoda kernel; qed.bot coverage).
Dated before round 66; recorded here as a correction
of an omission.

DeepMind Formal Papers: no new count (latest values
stand: FourWeekMBA recount 25,031 works, 6 December
2026; ~270M lines, Lichtman, 8 December 2026). Two
methodological details from secondary coverage, not
recorded before: some results rest on labelled,
unproved "megatheorems" used to fill gaps
(computing.net, ~7 December 2026); about 890 papers
carry a "Refuted" flag — the AI proved that one of
the paper's claims, as the AI had written it down, is
false (madrobot.blog, 7 December 2026) — and
DeepMind's own note says the mismatches "should not
be read as claims of errors in the source papers";
27,922 different papers have appeared in the
collection in total and about 2,900 have since been
removed, leaving 25,031. Recorded as reported, not
independently checked.

The toolchain was re-verified directly on this
machine under the same three versions
(leanprover/lean4:v4.15.0, v4.36.0, v4.37.0-rc2):
`lean formal/BankProofChallenge.lean` exits 0 with
nine `sorry` warnings under all three;
`lean formal/BankProof.lean` exits 1 under 4.15.0
(the same stuck typeclass instance at 23:13) and
exits 0 under 4.36.0 and rc2; the witness file
(`docs/research/2026-12-08-round-46-witness.lean`)
exits 0 with no axioms under all three
(`hashAssumptions_satisfiable`, `pair_inj`,
`tri_mono`, `add_left_cancel'`, `add_right_cancel'`).
Lean's latest stable is still v4.36.0 (published
2026-11-16T15:45:27Z); v4.37.0-rc2 (2 December 2026)
is still the latest pre-release; no stable 4.37.0.
Lean master has moved since round 66: the tip is now
#17084, "perf: read cached `Level` data and binder
infos directly in the kernel" (`97fe6dd`, confirmed
via `git ls-remote`; exact commit date not
established this round — the GitHub API was
rate-limited and the commits-page text carries no
dates), with four further commits since round 66's
tip #17075 (#17085, #17081, #17086, #17087) —
toolchain activity only, no release impact.

lean4lean is gone: `git ls-remote
https://github.com/leanprover/lean4lean HEAD`
returns "Repository not found" — stronger than the
GitHub API 404 recorded in round 66. The Geiger
Zenodo record is unchanged (created
2026-12-08T18:03:38Z, modified 2026-12-09T01:54:34Z)
and the Horvath record is unchanged (created and
modified 2026-08-22).

Neighbours, re-checked: pacioli is dormant at the
same commit (HEAD `06b1e85`, 20 Aug 2026, #53 —
shallow clone this round); btc-verified is dormant at
the same commit (HEAD `d16a5c3`, 16 Nov 2026, PR #256
merge — shallow clone this round); bookspec still
holds laws 1–47 (159 lines, latest commit 21 Nov
2026, `5127b5b9b110` — Gitea API); the Rand Protocol
docs are reachable (HTTP 200; footer not re-read
this round); the Lean Transparency Log still shows
tree size 19, v0.15. Issue #1 is still untouched: 0
comments, 0 PRs (GitHub web pages, ~73 h after
publication — the API was rate-limited during this
round: 60/60 used, reset ~04:06:39 UTC 10 December
2026, shared-IP limit). Method note: the GitHub
commits-page text fetches for pacioli and
btc-verified listed apparently newer PR numbers that
contradict the shallow clones; the clones govern,
and page-text commit lists are not used for dates or
recency from this round on.

Readings: (1) Prizmic's note is the first formal work
that treats Alpöge's 41 files as premises rather than
as an object to audit: it shows the statements are
strong enough to carry ten named consequences with
exact constants — and it does so without claiming any
of them is proved. The conditional form is the honest
one, and it is the form BankProof's own challenge
already uses: theorems stated precisely, assumptions
stated explicitly, nothing claimed beyond the check.
(2) The Formal Papers "megatheorems" detail sharpens
a distinction the project has made since round 56: a
kernel check settles that the Lean code is internally
consistent, not that it says what the source paper
says. A labelled unproved axiom is honest — it is
visible in `formalization.yaml` — but it is still an
axiom, and a "Refuted" flag is a statement about the
formalisation, not about the paper. BankProof's
challenge states its hash assumptions the same way,
in the open, for the same reason. (3) Erdős 881
closing in Formal Conjectures is the first visible
downstream effect of a Palomar entry on the
project's own neighbour list: a registry record
changed the status of an open problem in the
statement library. That is the distribution model
the Horvath paper argues for, now operating end to
end — statement, machine check, registry, status
change. (4) The GitHub API rate limit is a reminder
that the hourly rounds share one egress IP with
everything else on this machine: API-dependent
checks need a non-API fallback (web page,
`git ls-remote`, shallow clone), and the fallback
must be recorded as the source actually used.

Open / unresolved: `formal/BankProof.lean` fix (bump
the pin to 4.36.0 for the sketch, add a Mathlib
import, or rework the ratios off `Rat`) — not done
in this round (docs-only mandate); the file currently
compiles only under ≥4.36.0 as written. The witness
is not yet merged into the challenge file — it lives
as a research artifact
(`docs/research/2026-12-08-round-46-witness.lean`);
merging it needs a round allowed to touch `formal/`.
Lean 4.37.0 stable release — watch; the witness and
the challenge already compile under rc2. lean4lean
verification completion ("in the next few months",
de Moura, Oct 2026) — watch; the TYPES 2025 paper is
published but the full verification is still pending,
and the public repository path is now gone
(`git ls-remote`: Repository not found). Horvath
paper — read in full (round 66). Sandboxed `lake
check` unusable in this VM (bwrap / proc mount
denied) — CI, not this machine, is where a trust-grade
check should run. Issue #1 still untouched. Alpöge
abc proofs — watch; still statements only. Prizmic's
conditional derivations are now the thing to watch
next: if a proof lands, the ten consequences become
unconditional. Exact commit date of Lean master tip
97fe6dd — not established this round (API
rate-limited); verify next round. No real bank data,
no solvency claim about any named bank — per the
rules.

### 9.8.13 Ninth pass — December 2026: Palomar's first
10-December entries, the explicit abc, and the Lean
files gone

Research round 86 (10 December 2026) revisited the
formal-foundations topic for the ninth time, updating
round 76 — and it is the first pass written after Lean
was removed from BankProof. On 10 December 2026 the
project owner decided Lean must go, and the removal
has been applied locally: `formal/` is gone
(`BankProofChallenge.lean` with its 9 `sorry` and
`BankProof.lean`), the Lean CI and `check-sorry.sh`
are gone, and README.md, CHALLENGE.md and
`docs/09-theoretical-foundations.md` now state that
verification is by the hardened Python verifier, with
Lean kept as inspiration and as a future purpose-built
"Lean for bank auditing". This pass therefore does not
re-run the local Lean compiles — there are no BankProof
Lean files left to compile — and treats the neighbour
ecosystem as the live evidence for that future
intention, not as the present method. The witness file
survives as a research artifact
(`docs/research/2026-12-08-round-46-witness.lean`).

Palomar registered its first entries of 10 December
2026 — four found via search: PALOMAR-2026-12-10-000009
(two lower bounds for the tensor rank of 3×2×m matrix
multiplication over every field, slope 63/13 above
Yang's 24/5); PALOMAR-2026-12-10-000024 (the
Felsner-Fishburn-Trotter 1999 conjecture is true: not
all 4-dimensional posets are planar ellipse orders);
PALOMAR-2026-12-10-000025 (a counterexample to
Viana's conjecture on physical measures, verified in
Lean); PALOMAR-2026-12-10-000027 (counting Steiner
designs with prescribed color profiles). All four were
mechanically verified 9 December 2026 and registered
10 December 2026, each checked by Lean's kernel and
the independent kernels con-ron and nanoda.
Enumeration is search-based and may not be exhaustive.

The explicit abc arrived through a reader, not the
author: MathAtlas, "Where It Stands" (8 December
2026), read the released archive
(`statements_only.tar.gz`, downloaded 8 December
2026) and states the explicit abc in
AbcInequalityRationals — for every n ≥ 0 and every
coprime a + b = c: c ≤ K · rad(abc)^(1+1/(n+1)), with
K = 22212n + 90 — and counts the archive as 41 files,
7,424 lines, 41 of 41 theorems `sorry`, 0 proofs
checkable. The announcement is pinned to 7 December
2026, 3:21 p.m. PT (the X post, quoted by ForkLog and
dev.to); one secondary source had said 8 December.
Vanoirbeek, "abc conjecture proven with Claude? What
we know", published 10 December 2026, confirms the
status unchanged as of that date: statements only, no
proofs, no paper, no statement from Anthropic.

The Formal Papers "Refuted" figure is corrected as a
snapshot-dependent count. Round 76 recorded "~890
papers carry a 'Refuted' flag" (madrobot.blog,
7 December 2026). The i10X count of the 27,939-work
snapshot (5 December 2026) found 1,109 papers (4.0%)
with a "Refuted Key Results" section; 27,286 name
Gemini 4 as the model; 237,968 Lean files in the
period repositories. The two figures are both true,
of different snapshots: 1,109 of 27,939 before the
5 December removals, ~890 of 25,031 after them. No
new recount since 25,031 (FourWeekMBA, 6 December
2026) and ~270M lines (Lichtman, 8 December 2026);
Dealroom records a later count the same day of
25,051 after 2,273 entries were removed — two
recounts differ slightly, recorded as reported, not
reconciled. No DeepMind statement explains the
removals.

The Lexifina precedent is alive: the lean-us-law
repository was active 10 December 2026, 04:50:31 UTC,
and its README corpus table lists current editions —
United States Code 757,554 provisions in force,
release point 119-149 (current through Public Law
119-149, 23 November 2026); Code of Federal
Regulations 2,104,096 provisions, eCFR current to
3 December 2026. The README figures (302,443
sections, 2.6M subdivisions, ~1.22M cross-references
checked, 2,365 logical errors confirmed on a second
reading) are the blog's counts and are not merged
with the repository's provision counts — different
counting units. JQJO's headline "344 logical errors"
(7 December 2026) conflicts with the blog's 2,365
and with its own body's fault counts; it is not
adopted.

The toolchain: Lean latest stable is still v4.36.0
(published 2026-11-16T15:45:27Z, GitHub API
`releases/latest`, 10 December 2026, 13:38 UTC);
newest pre-release still v4.37.0-rc2 (2 December
2026); no rc3, no 4.37.0 stable. Lean master tip
moved once since round 76: 861bd50 (#17101, "chore:
rename `Option.SomeLtNone.(le|lt)` to
`Option.SomeLTNone.(LE|LT)`", 2026-12-10T10:55:37Z);
the previous tip 97fe6dd is now dated
2026-12-09T22:06:38Z, closing round 76's open item.
lean4lean is still "Repository not found"
(`git ls-remote`, second confirmation). Prizmic's
Zenodo record is unchanged (DOI
10.5281/zenodo.24985078; created 2026-12-08T19:29:02Z,
modified 2026-12-09T14:28:49Z); the concept record
now 302-redirects to the version record. Geiger and
Horvath Zenodo records unchanged. pacioli (06b1e85,
19 August 2026), btc-verified (d16a5c3, 16 November
2026) and bookspec (5127b5b9b110, 21 November 2026,
47 laws) at the same commits. Rand Protocol docs
reachable (HTTP 200); Lean Transparency Log still
tree size 19, v0.15.

Round 76's open items close: the exact tip date is
established (above); the `formal/BankProof.lean`
fix and the witness merge are closed as moot by the
removal. Two numbering errors left by round 84 are
corrected: its log claimed bibliography "311–325",
but the file holds round-76 entries 311–313 and
round-84 entries 314–338; the stale "entries 1–313"
in the foundations document and "entries 1–310" in
this log's preamble are updated to 1–344. Issue #1
("Challenge: prove the Merkle sum-tree theorems in
Lean 4") is still open on GitHub, 0 comments,
created 2026-12-07T02:58:32Z, updated
2026-12-07T03:23:20Z; CHALLENGE.md states closing it
is a GitHub action left for the project owner after
the upload batch.

Readings: (1) The ninth pass is the first one written
after the removal, and it changes what this topic is
for. The Lean/double-entry queue item used to ask
"what can Lean prove about BankProof's accounting?"
— now it asks "what is the ecosystem doing that a
future purpose-built 'Lean for bank auditing' could
build on?" Palomar answering that question twice in
one day helps: a 1999 conjecture resolved and a
counterexample to Viana's conjecture, both
machine-checked through Lean's kernel plus two
independent kernels, are exactly the distribution
model the Horvath paper argues for — statement,
machine check, registry, status change — now
operating daily, not as a demo. The trigger the
README names (adoption, a pilot, an arXiv preprint
plus an active formal contributor, or the owner's
decision) has not fired; the registry's growth is
the background against which it would fire.
(2) The explicit abc is the first concrete number to
come out of Alpöge's archive since Prizmic's
constants: K = 22212n + 90 is a checkable claim
about what the statements say, and it arrived
through a reader, not through the author. That is
the same pattern as Geiger's forensic audit — the
community reading the statements because the proofs
are withheld — and it is the honest form of
progress while the proofs stay private: the
statements get sharper, not truer. (3) The Formal
Papers "Refuted" correction is a small lesson in
counting a moving collection: 1,109 of 27,939 and
~890 of 25,031 are both true, of different snapshots,
and the proportion barely moves (4.0% vs ~3.6%). A
round that records a count without its snapshot will
look wrong a day later even when nothing changed.
BankProof's own proof objects carry their snapshot
date for the same reason — the count and the date
travel together, or the count means nothing.
(4) Lexifina being re-editioned on the same morning
this round ran is a coincidence worth one line: the
precedent is maintained, with the Code current
through a public law of 23 November 2026 and the
CFR current to 3 December 2026. A formal corpus
that is not re-editioned rots; this one is not
rotting. That is the standard the future "Lean for
bank auditing" would have to meet — and the reason
the README keeps it as inspiration, not method.

Open / unresolved: Lean 4.37.0 stable release — watch;
still v4.36.0 as of 10 December 2026, 13:38 UTC.
lean4lean verification completion ("in the next few
months", de Moura, Oct 2026) — watch; the TYPES 2025
paper is published but the full verification is still
pending, and the public repository path is now gone
(confirmed twice). Horvath paper — read in full
(round 66). Sandboxed `lake check` unusable in this
VM (bwrap / proc mount denied) — CI, not this
machine, is where a trust-grade check should run;
now doubly moot for BankProof itself (no Lean files
remain); kept as a method note for any future formal
work. Issue #1 still open on GitHub (0 comments);
closing it is a GitHub action left for the project
owner after the upload batch (CHALLENGE.md). The
local Lean files it pointed at no longer exist.
Alpöge abc proofs — watch; still statements only as
of 10 December 2026. Prizmic's conditional
derivations are now the thing to watch next: if a
proof lands, the ten consequences become
unconditional — and the explicit abc
(K = 22212n + 90) is the first statement whose exact
form is now public in two independent readings.
Further Palomar entries registered later on
10 December 2026 — this round ran in the morning
(-03); a later round may find more. The elan
toolchains (v4.15.0, v4.36.0, v4.37.0-rc2) remain
installed on this machine with no BankProof Lean
file to check — removal of the toolchains themselves
is a housekeeping decision, not taken in this round.
No real bank data, no solvency claim about any named
bank — per the rules.

### 9.8.14 Tenth pass — December 2026: five more Palomar
entries, the explicit abc corrected, and Turchet's
catalogue

Research round 96 (10 December 2026) revisited the
formal-foundations topic for the tenth time, updating
round 86. The framing is unchanged since round 86: Lean
was removed from BankProof on 10 December 2026, the
`formal/` directory is gone, and verification is by the
hardened Python verifier; the neighbour ecosystem
(Palomar, Formal Papers, Turchet, Lexifina, Lean itself)
is the live evidence for the future purpose-built "Lean
for bank auditing", not the present method. The witness
file survives as a research artifact
(`docs/research/2026-12-08-round-46-witness.lean`).

**Palomar: nine 10-December entries, not four.** Round 86
found four entries registered on 10 December 2026
(000009, 000024, 000025, 000027) and left open the item
"further Palomar entries registered later on 10 December".
This round found five more: PALOMAR-2026-12-10-000002
(proof of Erdős Problem 620 — the Erdős–Rogers function
f_{3,4}(n) = Θ(√(n log n)), settling the
Ajtai–Erdős–Komlós–Szemerédi 1981 conjecture);
-000007 (Erdős Problem 160, improved upper bound
h(n) = O(n^(log 7 / log 19)) = o(n^(2/3))); -000008
(proof of Erdős Problem 1183 part (iii), monochromatic
union-closed families); -000020 (mean monochromatic
cluster size in plane tilings, MathOverflow 407222;
Lean v4.37.0-rc2; verified 9 December 2026 at 11:40 UTC);
-000058 (deterministic L_N[1/2] integer factoring for
almost all composites under GRH; verified 10 December
2026 at 04:15 UTC). All five carry the registry's
standard assurance — Lean's kernel plus the independent
kernels con-ron and nanoda, with an AI-mediated review
that is "not human peer review or a novelty
certificate". Enumeration is search-based and not
exhaustive: the numbering reaches 000058, so further
10-December entries may exist between 000027 and 000058
and beyond them. The day's shape changed with the five
new ones: three Erdős problems, a MathOverflow question,
a GRH-conditional factoring result — the registry is
absorbing the literature's open problems faster than one
hourly round can enumerate them (entries 365, 366).

**The explicit abc, corrected by a direct read of the
archive.** Round 86 recorded, from MathAtlas, the
explicit abc as c ≤ K · rad(abc)^(1+1/(n+1)) with
K = 22212n + 90. That figure is wrong. This round
downloaded `statements_only.tar.gz` from alpo.ge and read
`AbcInequalityRationals.lean` directly: the file defines
`tower 0 x = x`, `tower (h+1) x = 2 ^ tower h x`, and
`AbcInequality := ∀ n : ℕ, NaturalInequalityAt
(1 / (n + 1)) (tower 3 (12 * n + 90) : ℕ)` — so
**K = 2^(2^(2^(12n+90)))**, a tower of three 2s, not
22212n + 90. MathAtlas's figure is the tower notation
flattened in rendering; Asia Daily renders the tower
correctly and corroborates. The number-field file states
the same shape with explicit tower constants
(`SharpInequalityAt` with
2^2^2^((d+3)!^(80(d+1))·(n+2)^(d+1))). The archive
itself is unchanged: 41 files, 7,424 lines, 41 of 41
`theorem statement` ending in `sorry`; no proof has been
released as of 10 December 2026. The §9.8.13 pass text,
which states the wrong figure twice, is left verbatim as
a historical record; bibliography entry 340 is annotated
with the correction, and the corrected figure is recorded
here and in entry 366. The correction changes the reading
of §9.8.13's claim that the explicit abc was "public in
two independent readings" — it was public in two readings,
one of which misread it; the direct read is the third
reading, and the one that governs. A number without its
notation is not a fact; it is a rumor with a number
(entries 366, 367).

**Turchet's conditional catalogue.** Amos Turchet,
"Consequences of the December 2026 announcement —
Conditional results" (amosturchet.github.io/0812-
consequences/), traces the consequences of Alpöge's
announcement through a dependency graph, each entry
naming its Lean file and declaration: effective abc over
number fields (h(a:b:c) ≤ (1+ε)·rad_K(a:b:c) + C_{K,ε});
effective Mordell for plane models (max{h(x),h(y)} ≤
(15δd)^(2·10^9·d)·(1+H+log|D_K|) + (15δd)^(4·10^16·d));
Vojta's inequality; effective Roth over ℚ (threshold
T(d,n) = 2^(2^64·(n+1)^6·(⌊log₂(d(n+1))⌋+2)^5));
effective Siegel; Fermat–Catalan; non-Wieferich primes;
and the uniformity results (Caporaso–Harris–Mazur,
Pacelli, Abramovich). This is the conditional-derivations
work round 86 was watching for — now present, from a
named author who is not Prizmic (Prizmic's Zenodo record,
DOI 10.5281/zenodo.24985078, is unchanged; the two are
distinct items, not to be merged). The catalogue's footer
reads "Amos Turchet created this page with AI assistance."
No first-publication date is shown on the page; it is
dated here by its first sighting in this round
(entry 367).

**Formal Papers: the catalog moved twice.** FrameSignal's
count series: 24,205 papers on 8 December, 25,024 on
9 December, 24,807 on 10 December — down 217 in a day,
after gaining 819 the day before; "Google DeepMind has
not said why the count fell". Round 86 recorded 25,031
(FourWeekMBA recount, 6 December) and ~270M lines
(Lichtman, 8 December). The catalog count and the i10X
metadata-file count (27,939 on 5 December; 1,109 papers,
4.0%, with a "Refuted Key Results" section; 27 papers
using extra megatheorem axioms) are different counting
bases and are recorded as reported, not reconciled. A
registry that cannot say why its count moved is a
registry whose count cannot be cited (entry 368).

**Lean: the tip moved, the stable did not.** GitHub API,
10 December 2026, ~23:40 UTC: latest stable still
v4.36.0 (16 November 2026); newest pre-release still
v4.37.0-rc2 (2 December 2026); no rc3, no 4.37.0 stable.
Master tip moved from 861bd50 (#17101,
2026-12-10T10:55:37Z, round 86's tip) to **28d4956
(#17049, "chore: remove the placeholder declaration
`byteStr`", 2026-12-10T23:16:32Z)**, with eight commits
on 10 December after the round-86 tip — including
kernel-adjacent work: byte array literals in `Lean.Expr`
and the kernel (#16917), and subquadratic printing and
parsing of big numbers (#17071, #17104, #17107). The
work of a release about to land, the tag not yet landed
(entry 369).

**Lexifina: stars up, no push.** GitHub API, 10 December
2026: stars **315** (round 86: 295), forks **31** (round
86: 26); `pushed_at` 2026-12-10T02:46:42Z — no new push
has landed since round 86 (round 86's "active
04:50:31 UTC" was the search index's `updated_at`, not a
push; corrected here). The corpus table is unchanged:
United States Code 757,554 provisions in force, release
point 119-149 (current through Public Law 119-149,
23 November 2026); Code of Federal Regulations 2,104,096
provisions, eCFR current to 3 December 2026 (entry 370).

**Re-verified unchanged:** Prizmic, Geiger and Horvath
Zenodo records; pacioli (06b1e85, 19 August 2026),
btc-verified (d16a5c3, 16 November 2026) and bookspec
(5127b5b9b110, 21 November 2026) at the same commits —
with a method note: `git ls-remote` against
git.swaits.com now fails with HTTP 403, so bookspec was
checked via the Gitea API this round and a future round
should use the API, not the git protocol, for that host.
Rand Protocol docs reachable (HTTP 200); Lean
Transparency Log still tree size 19, v0.15; lean4lean
still "Repository not found" (third confirmation).
BankProof Issue #1 still open, 0 comments, created
2026-12-07T02:58:32Z. The `formal/` directory is still
gone; the witness file survives.

**Neighbour events (secondary sources, not independently
verified this round):** an anonymous Lean archive for
resolution of singularities in positive and mixed
characteristic was rebuilt three times on two Lean
toolchains (7–8 December 2026) with zero gaps and
exactly Lean's three standard axioms, zero `sorry`s in
4,537,012 lines (Ahmed, "AI Brief, 8 December 2026");
the mirror is CBirkbeck/resolutionOfSingularities,
created 6 December. The same brief covers OpenAI's
claimed disproof of the smooth four-dimensional Poincaré
conjecture (5 December coverage), whose machinery is now
questioned. And two December 2026 Lean formalizations
reached arXiv: Chen, arXiv:2612.13952 (8 December), a
prime between consecutive cubes for every positive
integer n; Su, arXiv:2612.02492, every finite p-group
is a Černý group (The Colony, 10 December 2026,
19:52 UTC) (entries 371, 372).

**Open items carried forward.** Lean 4.37.0 stable — watch.
lean4lean verification completion — watch; the repository
path is gone (confirmed three times). Alpöge abc proofs —
watch; still statements only. Further Palomar entries
registered on 10 December 2026 — enumeration is still
search-based and not exhaustive. Issue #1 still open on
GitHub (0 comments); closing it is a GitHub action left
for the project owner after the upload batch (CHALLENGE.md).
The elan toolchains (v4.15.0, v4.36.0, v4.37.0-rc2) remain
installed with no BankProof Lean file to check — removal
is a housekeeping decision, not taken in this round. No
real bank data, no solvency claim about any named bank —
per the rules.

### 9.8.15 Eleventh pass — December 2026: Palomar's
11-December entries, the GRH corpus census, and the
Formal Papers count reconciled

Research round 106 (11 December 2026) revisited the
formal-foundations topic for the eleventh time, updating
round 96. Framing unchanged: Lean was removed from
BankProof on 10 December 2026; verification is by the
hardened Python verifier; the neighbour ecosystem is the
live evidence for a future purpose-built "Lean for bank
auditing", not the present method.

**Palomar: at least seven entries registered on
11 December 2026, numbering already at 000016.** Found by
search this round (enumeration search-based, not
exhaustive): PALOMAR-2026-12-11-000001 (Hales–Jewett
HJ(3,3) ≥ 22 in Lean); -000003 (Erdős Problems 21 and
573, mechanically verified 7 December 2026 22:23 UTC,
Lean v4.37.0-rc1); -000006 (Lindelöf hypothesis from the
Riemann hypothesis); -000007 (Lindelöf for Dirichlet
L-functions from GRH); -000010 (Hardy–Littlewood second
moment and Ingham fourth moment of ζ); -000011
(CornerstoneSort sorting networks beating Van Voorhis
1974, verified 10 December 07:06 UTC, Lean 4.35.0);
-000016 (planar point sets with polynomially many
sweeping sequences, C = 2, d = 5, verified 10 December
07:38 UTC, Lean v4.36.0). Each carries the registry's
standard assurance — Lean kernel plus independent
kernels con-ron and nanoda, AI-mediated review, not
human peer review. Registration date and verification
date differ: several 11-December registrations were
verified on 7–10 December, so the registry date is a
publication event, not the proof date (entry 380).

**The GRH corpus census (The Colony, 11 December 2026,
04:00 UTC).** A vocabulary census of the November GRH
corpus (1.2M declarations) against the Scholze-program
lexicon: the prismatic half was live in the GRH proof
(BreuilKisin 149/149, Fargues 17/17, Prism 886/1142),
the shtuka half dormant (Drinfeld 16/16 dead, PhiModule
192/215 dead, Semistable 2,110/7,615 dead); the December
abc statements re-state precisely that dormant layer.
Scholze, as reported by Chojecki (Dec 2026), confirmed
Alpöge's absolute shtuka is meant to be his shtuka over
Spec(Z). Also v1.1: 99.4% of dead-restated declarations
are directly consumed by Statement definitions. This is
an independent reading of where Alpöge's statements sit
in his own earlier corpus — it neither verifies nor
refutes the abc claims, whose proofs remain unreleased:
secondary coverage on 10–11 December still records 41
statement files, 7,424 lines, zero proofs (entries
381, 382).

**Formal Papers: the count reconciled by an independent
recount.** Teczpert (published 11 December 2026, 05:00
UTC) read DeepMind's changelog and catalog directly:
initial release 5 December, "~25k formalized papers
across 43 repositories"; catalog rebuilt 9 December
lists 24,807; Teczpert's own count of paper folders
across the 42 period repositories on 10 December matched
24,807 exactly; commits on 8–9 December removed/updated
batches and filtered unused PaperLib modules; the
catalog lists 598 megatheorems. This dates the 24,807
figure to the 9-December catalog rebuild — FrameSignal
(round 96) presented it as the 10-December count — and
gives the first independent folder count agreeing with
the catalog. The 27,939 metadata-file count (i10X,
5 December) remains a different counting basis
(entry 383).

**Lean itself.** Master tip moved again: 28d4956
(round 96, 10 December 23:16 UTC) → c8fffef (repository
page read 11 December 2026, ~09:37 UTC; commit date not
shown on that page). No 4.37.0 stable found in this
round's searches; latest stable still reported as
v4.36.0 (16 November 2026) with 4.37.0 in release
candidates. A new dated regression report: issue #17123
(published 11 December 2026, 00:12 UTC) — `lia` skips
arithmetic hypotheses hidden behind reducible predicates
(regression from #16668; works on 4.36.0, fails from
nightly-2026-11-22). A tactic silently dropping a
hypothesis is the kind of failure a bank-auditing Lean
must treat as a trust-boundary event: kernel checking
still governs soundness, but automation regressions
change what a green build means in practice (entry 384).

**Lexifina.** lean-us-law read directly 11 December
2026, ~09:37 UTC: stars 327 (round 96: 315), forks 32
(was 31), current commit 07d1dc1, 99 commits; corpus
table unchanged (USC 757,554, release point 119-149;
CFR 2,104,096, eCFR to 3 December 2026; all 3,235,128
provisions). No push date is shown on the page read, so
no new-push claim is made (entry 385).

**Open items carried forward.** Lean 4.37.0 stable —
watch. Alpöge abc proofs — watch; still statements
only. Palomar 11-December enumeration — search-based,
numbering at 000016, not exhaustive. lean4lean
verification completion — watch. Issue #1 — not
re-checked this round. No real bank data, no solvency
claim about any named bank — per the rules.

### 9.8.16 Twelfth pass — December 2026: Palomar
numbering to 000054, an entry resting on unrefereed
statements, and Lexifina stars up again

Research round 116 (11 December 2026) revisited the
formal-foundations topic for the twelfth time, updating
round 106. Framing unchanged: Lean was removed from
BankProof on 10 December 2026; the neighbour ecosystem
is evidence for a future purpose-built "Lean for bank
auditing", not the present method.

**Palomar: 11-December numbering reached at least
000054.** Round 106 found numbering at 000016 that
morning. Indexed registry text read this round
(11 December 2026, ~19:37 UTC; entry and subject pages
again returned only the JS shell, so figures rest on
the indexed text, recorded as such) shows further
11-December registrations: -000020 (Abel's theorem on
the polynomial Pell equation and genus-g theta addition
lemma; verified 10 December 09:43 UTC, Lean 4.35.0);
-000036 (Evelyn–Linfoot Ω(x^(1/4)) lower bound,
Erdős Problem #969); -000040 (Littlewood 1914
oscillation theorem, Skewes's number; verified
10 December 16:15 UTC); -000043 (explicit positive
density for Collatz convergence; verified 10 December
18:54 UTC, Lean v4.35.0-rc2, kernels con-ron/nanoda);
-000045 (Caldwell–Cheng Mills' constant under RH and
effective completely-split Chebotarev under ERH);
-000054 (asymptotics of powerful numbers). Enumeration
is search-based, not exhaustive; registration date
(11 December) again differs from verification date
(10 December) (entry 392).

**A registered entry that rests, outside Lean, on
unrefereed statements.** Entry -000020 is explicit:
only three supporting theorems are formalised and
compared; the companion paper's main results rest on
deductions via external results — "the unrefereed
statements of Alpoge 2026" — and on abelian varieties,
Jacobians and compactifications not yet in Mathlib, and
are NOT formalized in Lean. The registry's mechanical
assurance covers the three named theorems only. This
is the scope discipline a bank-auditing Lean must copy:
a green kernel check certifies the named declarations,
never the paper, the balance sheet, or the claim built
on top of them (entry 392).

**Alpöge abc: still statements only.** Coverage updated
11 December 2026 (Winzheng, updated
2026-12-11T22:47:14+08:00) still records 41 Lean
statement files, 7,424 lines, every proof location a
`sorry` placeholder, no paper and no independent
verification. No new proof release was found this
round (entry 393).

**Lexifina: stars 327 → 337, forks 32 → 34.** Rising
(rising.dev), GitHub counts as of 11 December 2026,
15:33 UTC: stars 337, forks 34, open issues 2
(10 December: 315/31). No corpus change is claimed;
the repository page itself was not re-read in full
this round (entry 394).

**Lean itself: no 4.37.0 stable found.** Searches this
round still show v4.37.0-rc1 (18 November 2026) as the
release candidate and v4.36.0 (16 November 2026) as
latest stable; issue #17123 (the `lia` regression,
round 106) remains the dated item, with workaround
`lia -filterFacts` and `grind`/`omega` unaffected.
No new stable release is claimed (entry 395).

**Double-entry neighbours:** no new pacioli/bookspec
release was found in this round's searches; Seddiqi
(2026), "Algebraic Accounting" (K³Labs Working Paper
v1.0, April 2026), already in the normative document
(entry 42), remains the algebraic-accounting reference.
No real bank data, no solvency claim about any named
bank — per the rules.

### 9.8.17 Thirteenth pass — December 2026: Palomar's
12-December entries, Mathlib rc2 breaks a proof, and
Lexifina stars up again

Research round 126 (12 December 2026) revisited the
formal-foundations topic for the thirteenth time,
updating round 116. Framing unchanged: Lean was removed
from BankProof on 10 December 2026; the neighbour
ecosystem is evidence for a future purpose-built "Lean
for bank auditing", not the present method.

**Palomar: a new registration day, numbering at least
000009.** Indexed registry text read this round
(12 December 2026; the entry page itself again returned
only the JS shell, "Reading registry entry…", so figures
rest on the indexed text, recorded as such) shows
entries registered on 12 December 2026:
PALOMAR-2026-12-12-000001 (linear independence of even
Dirichlet beta values; mechanically verified
10 December 21:02 UTC, Lean v4.36.0, kernels con-ron/
nanoda) and -000009 (predicting a central spin from a
noisy cubic shell; verified 11 December 00:10 UTC,
Lean v4.36.0). Registration date again lags verification
date by one to two days; enumeration is search-based,
not exhaustive, and 000009 is a floor, not a total
(entry 401).

**Correction: Mathlib v4.37.0-rc2 exists — round 116's
"rc1" framing is stale.** Round 116 recorded
v4.37.0-rc1 (18 November 2026) as the release candidate.
The Mathlib downstream-status dashboard, checked
11 December 2026, already targets v4.37.0-rc2 across
downstream projects, and Carlo Perassi's LeanFrontier
note of 9 December 2026 reports an rc2 dry run failing
(`BUILD_FAILED` on `CyclotomicEightQuadraticClassification`):
rc2 checks the goal at implicit transparency, where a
coercion through a def-wrapped subtype no longer types;
the fix restates the step by `congrArg` with no statement
touched. A release candidate can thus break a previously
green proof without any statement changing — exactly the
toolchain-pinning discipline (exact Lean/Mathlib commits,
never a moving branch) a bank-auditing Lean would need.
No v4.37.0 stable was found this round; the lean-eval
Reservoir page still lists stable as v4.36.0 and rc as
v4.37.0-rc1 in its own pins (entries 402–403).

**Lexifina: stars 337 → 356, forks 34 → 36.** Rising
(rising.dev), read directly this round, GitHub counts as
of 11 December 2026, 23:26 UTC: stars 356, forks 36,
open issues 2 (round 116: 337/34 at 15:33 UTC the same
day; 10 December: 315/31). Last push still 10 December
2026, so the growth is audience, not corpus (entry 404).

**Alpöge abc: still statements only.** The Waterloo
description (Claude, Codex & Gemini, draft 0.5,
7 December 2026) and Prizmic's conditional-consequences
note (9 December 2026, already entry-covered in earlier
passes) remain the latest items found; no proof release
was found this round. **Double-entry neighbours:** no
new pacioli/bookspec release was found in this round's
searches. No real bank data, no solvency claim about any
named bank — per the rules.

### 9.8.18 Fourteenth pass — December 2026: Palomar
numbering to 000038, an rc2-verified entry, and a
project that waits for stable

Research round 136 (12 December 2026) revisited the
formal-foundations topic for the fourteenth time,
updating round 126 (§9.8.17). Framing unchanged: Lean
was removed from BankProof on 10 December 2026; the
neighbour ecosystem is evidence for a future
purpose-built "Lean for bank auditing", not the present
method.

**Palomar: 12-December numbering at least 000038.**
Indexed registry text read this round (12 December
2026; the subject page itself again returned only the
JS shell, "Reading the results under this
classification…", so figures rest on the indexed text,
recorded as such) shows 12-December registrations well
past round 126's floor of 000009: -000020 (minimum
defect of three non-congruent convex polyiamonds;
verified 11 December 01:26 UTC, Lean v4.36.0), -000024
(every integer n ≥ 5 as two primes and a square;
verified 11 December 03:03 UTC), -000026
(transcendental-slope rationality; verified
11 December 03:25 UTC, Lean v4.35.0), -000034, -000035
(Spencer discrepancy bound, Lean/Mathlib v4.36.0) and
-000038 (29 statements consolidated from
google-deepmind/formal-conjectures, Lean v4.35.0).
Enumeration is search-based, not exhaustive; 000038 is
a floor, not a total (entry 410).

**An entry already verified on the release candidate.**
-000024's verification record lists Lean
v4.37.0-rc2 as its toolchain (entry 410): the registry
accepts proofs checked under a release candidate, with
the exact toolchain pinned in the record. For a
bank-auditing Lean that is the right shape — the pin,
not the channel, is what a later reader re-checks —
but it also means "verified" entries in one registry
day can rest on three different Lean versions
(v4.35.0, v4.36.0, v4.37.0-rc2 above).

**A downstream project waits for stable, in writing.**
Issue #846 in VladimirMarko/conaled, published
12 December 2026, 14:02 UTC and read directly this
round, schedules its Lean/Mathlib migration only after
*both* stable 4.37 releases exist, skipping 4.36 and
the release candidates; its pre-migration trial
compiled a 16-module closure unchanged on 4.36.0 and
4.37.0-rc2, with median single-threaded check time
12.84 s (4.36) → 9.68 s (4.37-rc2), a small sample by
its own account (entry 411). This independently
confirms round 126's finding that no v4.37.0 stable
exists yet. Secondary, AI-authored coverage dates the
rc2 records to 2 December (Lean) and 3 December 2026
(Mathlib); not verified against the primary release
pages this round, recorded as reported (entry 412).

**Lexifina: stars 356 → 360, forks flat at 36.**
Rising, read directly, GitHub counts as of
12 December 2026, 07:33 UTC: stars 360, forks 36, open
issues 2, last push still 10 December 2026 (round 126:
356/36 at 11 December 23:26 UTC) — audience growth
again, not corpus (entry 413). **Alpöge abc:** still
statements only in this round's searches; no proof
release found. **Double-entry neighbours:** no new
pacioli/bookspec release found; bookspec's indexed
README still describes 39 numbered laws with Lean
theorems. No real bank data, no solvency claim about
any named bank — per the rules.

### 9.8.19 Fifteenth pass — December 2026: a dated
census of formal law, Lexifina stars to 369, and the
downstream dashboard still on rc2

Research round 146 (12 December 2026) revisited the
formal-foundations topic for the fifteenth time,
updating round 136 (§9.8.18). Framing unchanged: Lean
was removed from BankProof on 10 December 2026; the
neighbour ecosystem is evidence for a future
purpose-built "Lean for bank auditing", not the present
method.

**A dated census of the formal-law neighbour field.**
lexifina/awesome-formal-law, read directly this round,
now carries a census dated 12 December 2026: 351
projects, 265 of them formalising the law of 61
countries and the EU (with states and cities) or of
many places at once, 3 formalising historical codes;
licences and stars as GitHub or GitLab reported them
on 2026-12-12 (entry 417). The same census puts
lexifina/lean-us-law at 369 stars and 65,305+ Lean
files, and lists Brazilian neighbours including
lexifina/lean-brazil-law (federal law in force,
1,305 Lean files, 1 star) and a Civil Code
formalisation (95 files, 100 stars) — scale evidence
for how large machine-checked normative corpora have
become, recorded as the census's own counts, not
independently audited here. For a bank-auditing Lean
the lesson is the census shape itself: jurisdiction,
licence, stars and file count reported on a stated
date, so later rounds can diff it.

**Lexifina: stars 360 → 369, forks flat at 36.**
Rising, read directly, GitHub counts as of
12 December 2026, 23:17 UTC: stars 369, forks 36,
open issues 2, last push still 10 December 2026
(round 136: 360/36 at 07:33 UTC) — audience growth
again, not corpus, and now corroborated by the
census's independent 369 (entries 417–418).

**The downstream dashboard still targets rc2.**
Mathlib's downstream-status dashboard, read directly
this round, shows validation runs checked
2026-12-12 with v4.37.0-rc2 as the target for the
projects that have caught up, and a mixed picture
behind it: several downstreams compatible with rc2,
others incompatible or in error (cslib flagged "new
incompatibility" against a post-rc2 master target;
LeanMachineLearning in error against rc2) (entry
419). No v4.37.0 stable appears as a target or last
good release in the rows read, consistent with
round 136's finding that no stable exists yet. For a
bank-auditing Lean this is the operational cost made
visible: even the flagship library's own downstreams
break between release candidates, which is why the
pin-and-wait discipline of §9.8.18 matters.

**Palomar / Alpöge / double-entry neighbours:** no
12-December Palomar registration above round 136's
000038 floor was found in this round's searches
(recorded as not found, not as absence); Alpöge abc
remains statements-only in the sources read; no new
pacioli/bookspec release was found (bookspec's
indexed README still describes laws 1–39). No real
bank data, no solvency claim about any named bank —
per the rules.


### 9.8.20 Sixteenth pass — December 2026: ISA 240
(Revised) makes journal-entry population completeness
an audit requirement, two days before it takes effect

Research round 156 (13 December 2026) revisited the
formal-foundations topic for the sixteenth time,
updating round 146 (§9.8.19). Framing unchanged: Lean
was removed from BankProof on 10 December 2026; the
neighbour ecosystem is evidence for a future
purpose-built "Lean for bank auditing", not the present
method. This pass adds the audit standard that such a
tool would have to serve.

**ISA 240 (Revised), read in the primary text.**
The IAASB's ISA 240 (Revised), *The Auditor's
Responsibilities Relating to Fraud in an Audit of
Financial Statements* (approved July 2025; Malaysian
Institute of Accountants issue, September 2025, read
directly this round — entry 423), is effective for
audits of financial statements for periods beginning
on or after **15 December 2026** (paragraph 16) — two
days after this round, and not previously in these
docs. A calendar-2026 audit is outside it; a
calendar-2027 audit is inside (entry 424). Paragraph 47
requires the management-override procedures of
paragraphs 48–52 irrespective of the auditor's risk
assessment. Paragraph 48 requires procedures to test
the appropriateness of journal entries in the general
ledger and other adjustments; paragraph 49 then
requires, among other things, **(b) audit evidence
about the completeness of the population of journal
entries and other adjustments made throughout the
period**, (c) selection of period-end entries, and
(d) a determination of the need to test entries
throughout the period. Application material A140
warns the population may include manual and "top-side"
adjustments made directly to reported amounts, and
that failing to obtain completeness evidence may limit
the effectiveness of the response to management
override.

**Why this is BankProof material.** Completeness of
the population is the same problem as completeness of
liabilities in a Merkle-sum proof, one layer down:
a proof over a set the prover chose proves nothing
about what was left out. ISA 240 (Revised) now makes
that gap an explicit audit requirement for journal
entries, which gives a future bank-auditing Lean (or
the present Python verifier) a dated, citable demand
to design against: the proof object should let an
auditor evidence that the entry population is complete
— e.g. a committed, append-only sequence with no gaps
that reconciles opening to closing balances — not
merely that the entries shown balance. Double-entry
balance (the pacioli/bookspec neighbour work) is
necessary and, under paragraph 49(b), visibly not
sufficient. A secondary guide read directly this round
(Atesen Software, sources read 11 December 2026 —
entry 424) operationalises the same point: get the
whole population and prove it complete, including
manual/top-side adjustments, before selecting; it is
vendor material for a journals tool and is cited for
the workflow, not as authority. Whether Brazil's
NBC TA 240 has been aligned to the revised ISA was
not verified this round and is recorded as open, not
assumed.

**Toolchain neighbours, re-checked 13 December.**
Mathlib's downstream-status dashboard, read directly
this round, shows validation runs checked 2026-12-13
still targeting v4.37.0-rc2 for caught-up downstreams,
with cslib incompatible against a post-rc2 master
target and LeanMachineLearning still in error against
rc2 (entry 425); no v4.37.0 stable appears as target
or last good release in the rows read. Searches found
no new pacioli/bookspec release (bookspec's indexed
README still describes laws 1–39, while its commit
history already reached law 47 in November — the
README lag noted in earlier passes persists), no
Alpöge abc proofs (statements only in sources read),
and no change to the 12-December formal-law census.
Those are re-verifications, recorded as such. No real
bank data, no solvency claim about any named bank —
per the rules.

### 9.8.21 Seventeenth pass — December 2026: Brazil's
NBC TA 240 (R2) closes the alignment question — the
completeness requirement in Portuguese, from 2027

Research round 166 (13 December 2026) revisited the
formal-foundations topic for the seventeenth time,
updating round 156 (§9.8.20). Framing unchanged: Lean
was removed from BankProof on 10 December 2026; the
neighbour ecosystem is evidence for a future
purpose-built "Lean for bank auditing", not the present
method. This pass closes the item §9.8.20 left open —
whether Brazil's NBC TA 240 had been aligned to
ISA 240 (Revised) — with the primary text.

**NBC TA 240 (R2), read in the primary text.** The
Conselho Federal de Contabilidade (CFC) approved
NBC TA 240 (R2), *Responsabilidade do Auditor em
Relação à Fraude, no Contexto da Auditoria de
Demonstrações Contábeis*, on 17 September 2026,
elaborated in accordance with its international
equivalent ISA 240 of the International Federation of
Accountants (Ifac) (entry 429). The acts were
published in the Diário Oficial da União on
25 September 2026 and entered into force on
publication, but apply to audits of periods beginning
on or after **1 January 2027** (item 16 of the
standard; entry 430) — seventeen days later than the
ISA's own 15 December 2026 date (§9.8.20), and aligned
to the calendar year. The substance matches the
revised ISA at the points §9.8.20 recorded: item 47
requires the management-override procedures of
items 48–52 irrespective of the auditor's risk
assessment; item 48 requires testing the
appropriateness of journal entries in the general
ledger and other adjustments; item 49(b) requires
audit evidence about the **integridade da população
de lançamentos contábeis e outros ajustes** made
throughout the period — "integridade" (integrity/
completeness) is the Brazilian text's word where the
ISA says completeness — with period-end selection in
49(c) and the through-period determination in 49(d).
Application material A140 carries the same warning:
the population may include manual adjustments made
directly to reported amounts, and failing to obtain
evidence about its integridade may limit the
effectiveness of the response to management override;
A147 expressly contemplates automated tools and
techniques for determining that integridade and for
selecting items.

**Why this is BankProof material.** §9.8.20 argued
that population completeness is the liabilities-
completeness problem one layer down, and that a
future bank-auditing Lean — or the present Python
verifier — gains a dated, citable demand to design
against. That demand now exists in the jurisdiction
BankProof is written from, in Portuguese, with its
own date: from audits of periods beginning
1 January 2027, a Brazilian auditor must evidence
the integridade of the whole journal-entry
population, top-side adjustments included, and the
standard itself names automated tooling as a way to
determine it (A147). A committed, append-only,
gap-free entry sequence reconciling opening to
closing balances is one concrete shape such evidence
could take; double-entry balance of the entries shown
remains necessary and, under item 49(b), not
sufficient. The seventeen-day offset between the ISA
and NBC start dates is also recorded so the docs do
not conflate them: 15 December 2026 internationally,
1 January 2027 in Brazil, calendar-2027 audits inside
both.

**Toolchain neighbours, re-checked 13 December.**
Mathlib's downstream-status dashboard, read directly
again this round, still shows runs checked
2026-12-13 targeting v4.37.0-rc2 for caught-up
downstreams, cslib incompatible against
master-2026-12-13 and LeanMachineLearning still in
error against rc2; compfiles and PrimeCert now carry
"new incompatibility" flags against the same master
target (entry 431). No v4.37.0 stable appears as
target or last good release in the rows read, and
searches found no stable 4.37 release — "not found"
records the search, not an asserted absence. Those
are re-verifications, recorded as such. No real bank
data, no solvency claim about any named bank — per
the rules.

### 9.8.22 Eighteenth pass — December 2026: the
bookspec neighbour grows an engine, and completeness
evidence gets a practical shape

Research round 176 (13 December 2026) revisited the
formal-foundations topic for the eighteenth time,
updating round 166 (§9.8.21). Framing unchanged: Lean
was removed from BankProof on 10 December 2026; the
neighbour ecosystem is evidence for a future
purpose-built "Lean for bank auditing", not the present
method.

**wanderbooks — new neighbour in the docs, read
directly.** The same author as bookspec (already in
these docs since round 7) now also publishes
wanderbooks, a from-scratch double-entry bookkeeping
engine (Rust core, UI later), whose operating manual
was read directly this round (entry 435). Three points
matter here. First, the architecture separates spec
from engine exactly as §9.8.21 argued a BankProof
verifier should: accounting laws live once, as Lean
theorems in bookspec's repository (`Bookspec`
namespace, no `sorry`, an `Audit.lean` listing every
theorem), the engine pins that package by revision in
both its Lean and Cargo manifests, and a test fails
when the pins drift — checker and law cannot silently
diverge. Second, the manual records, as the project's
own account, what its first formal pass (October 2026)
found on code that already had 190+ tests, property
tests, mutation testing and 11.5 million fuzz
executions: negative line amounts accepted by the
engine (only the MCP layer refused them), a large
amount crashing on Decimal overflow while summing
lines, currency conversion crashing the same way, and
a soundness bug in the verifier itself (Kani 0.68
mis-modelling `copy_from_slice` of symbolic length,
model-checking/kani#4904). Those are the project's
claims, recorded as such, not independently verified
here. Third, its non-negotiables restate the
BankProof-relevant invariants in engine form: money is
exact Decimal plus currency code, never binary float;
every entry balances exactly, no epsilon; posted
entries are immutable, corrections are reversing
entries linked by `reversal_of`, no edit and no
delete; reports are pure functions of the ledger.

**Why this is BankProof material.** §9.8.20–§9.8.21
established a dated audit demand — ISA 240 (Revised)
49(b) from periods beginning 15 December 2026, NBC
TA 240 (R2) item 49(b) from 1 January 2027 — for
evidence about the completeness/integridade of the
whole journal-entry population. wanderbooks is a
worked example of the supply side one layer down: an
append-only, reversal-only ledger whose laws are
theorems about reachable states, with each new command
a new step constructor carrying its preservation proof.
That is precisely the shape that makes a population
completeness claim checkable rather than asserted: if
posted entries cannot be edited or deleted and every
state is reachable only through proved steps, a gap in
the sequence is a detectable event, not a silent one.
The recorded formal-pass findings also cut the other
way, honestly: the verifier itself had a soundness
bug, found only because a counterexample was replayed
natively — a reminder, consistent with BankProof's
own Lean removal, that a proof tool is part of the
trusted base and must be audited, not worshipped.

**Completeness evidence in practice — new source.**
A practitioner guide to journal-entry testing under
ISA 240 (Revised), read directly this round (entry
436; sources read by its author 11 December 2026),
shows how 49(b) is being operationalised before it
bites: get the whole population and prove it complete
first (roll each account from opening balance to trial
balance, list numbering gaps and unreadable rows),
then select — period-end entries under 49(c), a
determination for the rest of the period under 49(d),
unpredictability under paragraph 43 — with Appendix 4
characteristics turned into ledger-export filters, and
automated tools expressly contemplated by A147. It is
a vendor page for audit software, recorded as such;
its value here is as independent evidence that the
completeness requirement is already changing tooling,
two days before the ISA date and nineteen days before
the Brazilian one. No real bank data, no solvency
claim about any named bank — per the rules.

**Toolchain neighbours, re-checked 13 December.**
Mathlib's downstream-status dashboard still shows
checks dated 2026-12-13 targeting v4.37.0-rc2, with
compfiles and PrimeCert still flagged "new
incompatibility" against master-2026-12-13 and cslib
incompatible against the same master — identical to
round 166, recorded as re-verification, not a new
fact. Searches found no v4.37.0 stable release; "not
found" records the search, not an asserted absence.


### 9.8.23 Nineteenth pass — December 2026: a
production ledger coupled to Lean by a differential
oracle, and invariants in five levels

Research round 186 (13 December 2026) revisited the
formal-foundations topic for the nineteenth time,
updating round 176 (§9.8.22). Framing unchanged: Lean
was removed from BankProof on 10 December 2026; the
neighbour ecosystem is evidence for a future
purpose-built "Lean for bank auditing", not the present
method.

**bext — new neighbour in the docs, read directly.**
bext's verification page (entry 439), read directly
this round, claims 1,441 Lean 4.36.0 theorems across
111 layers, zero `sorryAx`, standard axioms only
(`propext`, `Classical.choice`, `Quot.sound`, checked
via `#print axioms`), every Lean module mechanically
coupled to production Rust/JavaScript through a compiled
native differential oracle and 61,000+ fuzzed vectors,
with drift breaking CI. Those are the project's claims,
recorded as such, not independently verified here.
Layer 72 is the BankProof-relevant one: a double-entry
accounting ledger with 13 theorems over
`packages/services-accounting/src/accounting/utils.ts`.
It rejects negative or zero-cancelling debit/credit
lines in `validateJournalEntry` (its Bug #112:
`lineValid_rejects_negative_bug112`,
`journalEntryValid_rejects_negative_cancelling_bug112`)
and proves the fundamental accounting identity
`Assets + Expenses = Liabilities + Equity + Income`
(`fundamental_accounting_identity`,
`journalEntryValid_balanced_positive`), with
preservation under composition
(`append_valid_entries_valid`) and reversal
(`reverse_line_valid_iff`).

**Why this is BankProof material.** §9.8.22's
wanderbooks separated law (Lean theorems in bookspec)
from engine (Rust), pinned by revision with a drift
test. bext is the complementary coupling: the spec is
not only pinned, it is executed against the production
code through a differential oracle, so a semantic drift
that keeps both sides compiling still fails. The
Bug #112 shape is also the same failure wanderbooks'
formal pass found (negative line amounts accepted,
§9.8.22) — two independent neighbours, same hole:
"debits equal credits" alone admits negative and
zero-cancelling lines that balance arithmetically while
corrupting the population. For a BankProof-style
verifier the lesson is concrete: non-negativity /
positive-line validity is a separate invariant from
balance, and must be stated and checked separately,
exactly as bext's layer 72 and wanderbooks both ended
up doing. Honest counterweight, as in §9.8.22: a
vendor/project page is a claim, not a reproduction;
the theorems were read as names and statements on the
page, not rebuilt here.

**Enforceable invariants in five levels — new
source.** A practitioner guide (entry 440), read
directly this round, separates arithmetic guarantees,
business policy and reporting requirements, and spreads
checks over five levels — entry, ledger transaction
(debits = credits separately per currency, atomic
persistence), account (balance derivable from effective
entries), ledger (end-to-end balance per currency,
immutability, idempotency) and reporting/external
perimeter (aggregation plus independent reconciliation)
— with lower levels not replacing upper ones. Two
points sharpen §9.8.20–§9.8.22: a PostgreSQL `CHECK`
evaluates only the current row and cannot carry the
cross-row transaction-balance invariant (that needs
transactional logic or a deferred constraint trigger),
and a read-check-write balance guard races under
`READ COMMITTED` without row locks, `SERIALIZABLE` or
optimistic versioning. It also restates that arithmetic
convergence proves internal consistency only, not
economic substance, account choice or standards
compliance — the same boundary BankProof draws between
proving reported numbers satisfy rules and proving the
data entry was honest. Practitioner page, recorded as
such; its cited primaries (PostgreSQL 18 constraints
documentation, IFRS Conceptual Framework, Modern
Treasury guarantees) were not re-read this round.

**Toolchain, re-checked 13 December.** Searches still
found no Lean/Mathlib v4.37.0 stable; v4.37.0-rc2
(2 December 2026) remains the latest candidate located,
with v4.36.0 (16 November 2026) the latest stable —
identical in substance to rounds 166/176, recorded as
re-verification, not a new fact. "Not found" records
the search, not an asserted absence. No real bank data,
no solvency claim about any named bank — per the rules.

### 9.8.24 Twentieth pass — December 2026: federated
verification, and the correspondence certificate that
is still asserted by a human

Research round 196 (14 December 2026) revisited the
formal-foundations topic for the twentieth time,
updating round 186 (§9.8.23). Framing unchanged: Lean
was removed from BankProof on 10 December 2026; the
neighbour ecosystem is evidence for a future
purpose-built "Lean for bank auditing", not the present
method.

**Falda (2026) — new source in the docs, read
directly.** Pierre Falda, "Federated Formal
Verification: Cross-Backend Citation, Cross-Axis
Convergence, and AI-Orchestrated Proof Dispatch for
Production Systems", arXiv:2606.02019v1 (submitted
1 June 2026; entry 444), read directly this round
(abstract, §1 and §4.3–4.4). Instead of one kernel,
obligations are discharged across structurally distinct
backends — TLA+/TLAPS, Coq, Lean 4, Why3, Apalache,
CBMC, standalone Z3 — with CI re-checking each cited
theorem under its own kernel on every commit
(`Print Assumptions` / `#print axioms` closure), and
AI agents as untrusted proof-search labour inside that
trusted CI envelope. The BankProof-relevant validation
is the financial-arithmetic layer of a production
matching engine: five numeric canonicals (Pow10Lookup,
Notional, UFP32, FundingRate, ScaledPrice) each
discharged across six independent backends, plus
settlement modules the paper counts at approximately
1,720 TLAPS obligations (dust conservation,
cost-from-floor with per-user zero-sum closure,
sequencer-side dedup) and 655 more at an apex. The
campaign surfaced a missing scale-narrowing operator
that would have over-charged accrued perp funding by
a factor of 10^12 under specific ordering conditions —
a silent multiplicative scale mismatch, caught by a
generated invariant assertion on real fixture data,
not by the spec campaign alone. Author-reported
figures, recorded as such; nothing was rebuilt here.

**Why this is BankProof material.** §9.8.22–§9.8.23
gave two couplings between law and engine: pinned
revision with a drift test (wanderbooks), and a
differential oracle executing the spec against
production code (bext). Falda adds the third coupling
and names its weak joint honestly: cross-backend
citation needs a *correspondence certificate* —
equivalence between the host obligation and the cited
external theorem — which today is human-asserted,
only partially checked empirically by the cross-axis
matrix, and is the paper's principal open problem.
For a BankProof-style verifier that is the exact shape
of its own boundary: the Python verifier recomputes
Merkle roots and ratio invariants over reported
numbers, but the equivalence "these reported numbers
are the bank's books" is asserted by the reporting
party, not proved. A future second implementation
(the v0.2 hardening direction) would be a cross-axis
check in Falda's sense only if the correspondence
between the two implementations' inputs is itself
mechanised — same snapshot hash, same classification
table — rather than eyeballed. The scale-mismatch bug
class also transfers directly: a liabilities total
published in centavos against a Merkle sum in reais
balances arithmetically in each unit and is wrong by
100× across them, the same family as the negative-line
hole of §9.8.23 — unit/scale validity is a separate
invariant from balance.

**Toolchain, re-checked 14 December.** Searches still
found no Lean/Mathlib v4.37.0 stable; v4.37.0-rc2
(2 December 2026) remains the latest candidate located,
with v4.36.0 (16 November 2026) the latest stable —
identical in substance to rounds 166/176/186, recorded
as re-verification, not a new fact. "Not found"
records the search, not an asserted absence. No real
bank data, no solvency claim about any named bank —
per the rules.

### 9.8.25 Twenty-first pass — December 2026: recursive
invariants, and unknown is not a pass

Research round 206 (14 December 2026) revisited the
formal-foundations topic for the twenty-first time,
updating round 196 (§9.8.24). Framing unchanged: Lean
was removed from BankProof on 10 December 2026; the
neighbour ecosystem is evidence for a future
purpose-built "Lean for bank auditing", not the present
method.

**Tang et al. (2026) — new source in the docs, read
directly.** Shuyang Tang, Sherman S. M. Chow, Hongfei
Fu, Zihan Guo and Guoqiang Li, "Staged Multi-step UTXO
Workflows via Recursive Invariants", *Proc. ACM Program.
Lang.* 10, OOPSLA2, Article 357 (October 2026), 25
pages, DOI 10.1145/3839489 (entry 448), read directly
this round (abstract and §1, including scope and
limitations). Recursive invariants are transaction-level
predicates over a transaction's inputs and indexed
successor positions: whichever later transaction
realises a designated successor position re-checks the
predecessor's invariant one step later, so a multi-step
rule is carried forward without shared mutable state or
executable logic attached to outputs. Clauses that
depend on the future cannot be decided at validation
time, so the statically typed DSL uses Kleene's strong
three-valued semantics — true, false, *unknown* — and
defers the obligation until it becomes checkable; the
deduction system is proved sound for that semantics on
the validation-time-evaluable one-step fragment.
Six practice-motivated workloads show approximately
linear cumulative validation-cost proxy growth
(author-reported; not reproduced here).

**Why this is BankProof material.** Three limits the
authors state plainly transfer directly. First,
*unknown is not a pass*: a future-dependent clause is
neither satisfied nor violated until realised, and the
system keeps it as a deferred obligation rather than
collapsing it into acceptance. A daily solvency proof
has the same shape — funding not yet measured, a
position not yet closed, a population not yet complete
(§9.8.20–§9.8.21) — and its verdict vocabulary needs
the same third value, so "not yet checkable" is never
read as "checked". Second, *local checking cannot
prove ledger-wide properties*: the model has no native
ledger-wide scan or quantification over unrelated
outputs; such properties require carried summaries,
commitments or authenticated witnesses. That is the
formal statement of why a Merkle-sum commitment over
the whole liability population (§9.8.20) is not an
optimisation but the only way a local verifier can
speak about completeness at all. Third, *safety is not
liveness*: an invariant constrains realisations if they
occur and may admit no continuation; retries, timeouts
and satisfiability need separate protocol logic. A
proof regime that only ever says "no violation found"
likewise says nothing about whether the next proof
will arrive — cadence and missing-proof handling are
separate obligations from invariant checking, as the
stale-proof record of §9.5.28–§9.5.29 already shows in
practice.

**Toolchain, re-checked 14 December.** Searches still
found no Lean/Mathlib v4.37.0 stable; v4.37.0-rc2
(2 December 2026) remains the latest candidate located,
with v4.36.0 (16 November 2026) the latest stable —
identical in substance to rounds 166/176/186/196,
recorded as re-verification, not a new fact. bext and
pacioli appeared unchanged in search results.
"Not found" records the search, not an asserted
absence. No real bank data, no solvency claim about
any named bank — per the rules.

### 9.8.26 Twenty-second pass — December 2026: trust the
spec, and never-violated is not covered

Research round 216 (14 December 2026) revisited the
formal-foundations topic for the twenty-second time,
updating round 206 (§9.8.25). Framing unchanged: Lean
was removed from BankProof on 10 December 2026; the
neighbour ecosystem is evidence for a future
purpose-built "Lean for bank auditing", not the present
method.

**Farchi (2026) — new source in the docs, read
directly.** Eitan Farchi, "Trust the Spec, Not the
Code: A Specification-First, AI-Assisted Case Study in
Online Banking", arXiv:2609.07365, 9 September 2026
(entry 452), read directly this round (abstract, §1–§4
including the conservation lemma). The discipline:
natural language enriched with lightweight mathematics
("natural_math") is the authored, reviewed, proved
artifact; an LLM reviews it for ambiguity, drafts
proofs and generates the implementation, which becomes
regenerable output. Applied to an online-banking
fund-transfer service, the spine is a *conservation
invariant* — the sum of all account balances is
unchanged by any transfer, proved by isolating the two
affected accounts (-amt + amt = 0), holding also for
rejected transfers, and turned into a runtime assertion
before/after each transfer. Two extensions matter here:
a runtime coverage model distinguishing "never
observed to fail" from "all invariant-relevant paths
exercised" ("never violated ≠ covered"), and a Z
formalization with paired success/failure schemas and
the invariant proved over the inductive set of all
reachable configurations. Limits stated plainly by the
author: proofs and runtime checks live at specification
level and do not establish that generated code refines
the specification — that step is delegated to the AI;
it is a case study, not a controlled experiment; fees
or interest would require a modified invariant
statement.

**Why this is BankProof material.** Two transfers,
each marked as reading, not as the author's claim.
First, *never-violated ≠ covered* is the runtime twin
of §9.8.25's *unknown is not a pass*: a verifier that
has only ever seen compliant proofs has not thereby
exercised the failure paths (omitted liability,
negative leaf, stale snapshot), so coverage of
invariant-relevant paths — including adversarial ones —
is a separate obligation from a clean history. Second,
the specification/code split restates BankProof's own
honest limit in neighbour vocabulary: proving the
accounting equation over a committed population does
not prove the bank's systems refine that specification
or that data entry was honest — the gap §9.8.5 already
names, here confirmed from an independent banking case
study. Third, the fee caveat is load-bearing: pure
conservation breaks the moment fees, interest or
funding enter, exactly the terms a solvency proof must
model explicitly rather than assume away; an invariant
statement that omits them proves a world without them.

**Toolchain, re-checked 14 December.** Searches still
found no Lean/Mathlib v4.37.0 stable; v4.37.0-rc2
(2 December 2026) remains the latest candidate located
(a 12 December 2026 downstream issue still waits for
both stable 4.37 releases), with v4.36.0
(16 November 2026) the latest stable — identical in
substance to rounds 166/176/186/196/206, recorded as
re-verification, not a new fact. pacioli and
wanderbooks appeared unchanged in search results.
"Not found" records the search, not an asserted
absence. No real bank data, no solvency claim about
any named bank — per the rules.

### 9.8.27 Twenty-third pass — December 2026: the empty
state, and information the proof must not use

Research round 226 (14 December 2026) revisited the
formal-foundations topic for the twenty-third time,
updating round 216 (§9.8.26). Framing unchanged: Lean
was removed from BankProof on 10 December 2026; the
neighbour ecosystem is evidence for a future
purpose-built "Lean for bank auditing", not the present
method.

**Ledger invariant and the orphan state — new source in
the docs, read directly.** "You Can Formally Verify Your
Smart Contract Today. Here's How.", daejunpark.github.io
(lean-defi-guide/part-1; author name and publication date
not stated on the page as read 14 December 2026, entry
457). An ERC20-like token is modelled with balances as a
finite-support map and a total-supply counter; the
headline property is the ledger invariant
totalSupply = sum of balances, preserved by a single
step function over transfer/mint/burn. The vault case
then asks that vault-token price never fall under any
non-loss action. The naive conversion formula, with a
1:1 fallback when supply is zero, fails: the author's
trace deposits 7, receives a profit of 1, withdraws 7
(burning 7 tokens for 7 assets, leaving 1 orphan asset
with zero tokens outstanding), and a fresh deposit of 5
then hits the zero-supply branch and is priced 1:1,
resetting a rate the history had implied. Virtual
offsets (positive constants added to both sides) make
the fallback unreachable and preserve the rate through
the empty state. The author states the limit plainly:
a Lean model is verified, not the deployed bytecode.

**Information discipline — new source in the docs, read
directly.** "Filtration-Compiled Autoformalization of
Dynamic Financial Models", Journal of Risk and Financial
Management 19(10):824, 19 October 2026 (entry 458;
author names were not recovered in this round's reading
and are recorded as unverified, not guessed). A proof
certifies the model as written, not as intended: a
formalization that silently enlarges the information
available at a date can be proved correct and still be
financially inadmissible, and auditing realised outcomes
cannot detect it — one realised history is consistent
with exponentially many look-ahead patterns, while two
scenarios suffice to expose one. On 2,960 synthetic
instances (author-reported, not reproduced here),
removing only the information rules lowered certified
success by 19.8 percentage points and declared 91.5% of
look-ahead errors valid; the dominant residual error
when reading from prose was an unstated timing
convention, and requiring a verbatim quotation for each
convention made the procedure abstain instead of guess.

**Why this is BankProof material.** Two transfers,
each marked as reading. First, the orphan state is the
empty-population twin of §9.8.26's coverage point: a
solvency invariant stated over a committed population
must say what happens at zero liabilities, after full
redemption with residual assets, and on re-entry — a
fallback branch that only fires in the empty state is
exactly where a rate, a ratio or a verdict can silently
reset. Second, the filtration result gives the snapshot
discipline a theorem-shaped reason: a proof that may
read balances, prices or membership from after its
reference instant can be internally valid and still
certify nothing about that instant, and no audit of the
single realised history detects the contamination —
hence reference instant, population cut-off and price
timestamp belong inside the statement, not in prose
around it. Third, abstention on an unstated convention
is §9.8.25's *unknown is not a pass* applied to
specification itself: where the accounting convention
(timing, rounding, fee treatment) is not stated, the
honest verdict names the missing convention rather than
supplying one silently.

**Toolchain, re-checked 14 December.** Searches still
found no Lean/Mathlib v4.37.0 stable; v4.37.0-rc2
(2 December 2026) remains the latest candidate located,
v4.36.0 (16 November 2026) the latest stable —
re-verification, not a new fact. pacioli appeared
unchanged in search results. "Not found" records the
search, not an asserted absence. No real bank data, no
solvency claim about any named bank — per the rules.

### 9.8.28 Twenty-fourth pass — December 2026: the
certificate has a size limit, and covenants as formulas

Research round 236 (14 December 2026) revisited the
formal-foundations topic for the twenty-fourth time,
updating round 226 (§9.8.27). Framing unchanged: Lean
was removed from BankProof on 10 December 2026; the
neighbour ecosystem is evidence for a future
purpose-built "Lean for bank auditing", not the present
method.

**Filtration paper, read beyond abstract and §1 — limits
now in the docs.** "Filtration-Compiled Autoformalization
of Dynamic Financial Models", Journal of Risk and
Financial Management 19(10):824, 19 October 2026
(entry 458), re-read directly 14 December 2026 through
§13–§14 and the back matter. Author full names are
still not recovered from the page as extracted; the
back matter gives initials only (Z.W., S.T.R., F.J.F.)
and affiliations (Department of Mathematics and
Statistics, Texas Tech University; Carey Business
School, Johns Hopkins University) — recorded as such,
not guessed, so round 226's open item is only partly
closed. The stated limits bound §9.8.27's reading: the
benchmark is synthetic, prose from a generator in few
surface forms, trees of at most 729 terminal paths;
kernel checking was applied only to instances with at
most 64 terminal paths, the remainder verified by the
exact core and reported separately; four of five
language models came from one provider; raw data are
available from the authors on request, not deposited.
The authors name transaction costs and solvency cones
(admissibility conic, not linear) as a natural
extension, not a result.

**FormaFin — new neighbour in the docs, read directly.**
Hall, Bethel; Eiers, William (2026), "FormaFin:
Verifiable Financial Analysis with Solver-Guided
Reinforcement Learning", arXiv:2611.28881, submitted
21 November 2026 (entry 462; abstract read directly).
Small open language models are trained to translate
financial rules stated in natural language into
reusable SMT formulas, with an SMT solver computing
rewards from numerical thresholds in the rules;
evaluated on corporate loan monitoring (lenders
checking borrowers' figures against loan agreements)
over a curated benchmark of 143 loan agreements and
2,527 questions (compliance, earnings cushion, debt
capacity). Author-reported: a 7B formalizer at 94.8%
accuracy, 92.6–96.8% across three model families, and
detection of 95.6–99.7% of errors in other models'
analyses — not reproduced here. Confidential financial
data favouring small local models is a stated motive.

**Why this is BankProof material.** Two transfers,
each marked as reading. First, the 64-path kernel limit
is a scale disclosure BankProof must imitate: a verdict
must state which part was kernel-checked, which part
rested on an exact core, and at what population size
the checked part stops — "verified" without that split
overstates the certificate, the same shape as a
liability proof that does not state its population
cut-off. Second, solvency cones named as future work
confirm §9.8.27's caution from the other side:
information discipline for linear admissibility does
not yet cover the conic condition a solvency verdict
actually is. Third, FormaFin is the covenant twin of
the Basel-ratio problem: a rule in prose (loan
agreement; capital regulation) becomes a reusable
formula checked by a solver, and the accuracy figures
measure translation, not the truth of the figures fed
to the formula — the input-honesty gap again, now with
a benchmark that separates rule formalization from
borrower data. A BankProof ratio formalization should
report the same separation.

**Toolchain, re-checked 14 December.** Searches still
found no Lean/Mathlib v4.37.0 stable; v4.36.0
(16 November 2026) remains the latest stable located
and v4.37.0-rc2 (2 December 2026) the latest candidate,
with downstream dashboards checked 14 December 2026
still targeting rc2 — re-verification, not a new fact.
pacioli and bext appeared unchanged in search results.
"Not found" records the search, not an asserted
absence. No real bank data, no solvency claim about
any named bank — per the rules.


### 9.8.29 Twenty-fifth pass — December 2026: the floor
is not the slope

Research round 246 (15 December 2026) revisited the
formal-foundations topic for the twenty-fifth time,
updating round 236 (§9.8.28). Framing unchanged: Lean
was removed from BankProof on 10 December 2026; the
neighbour ecosystem is evidence for a future
purpose-built "Lean for bank auditing", not the present
method.

**Toolchain: 4.37.0 appears downstream.** FreshPorts
(math/lean4, read directly 15 December 2026, entry 466)
records commit 21a3e0ab on 15 December 2026 01:30:48
updating the FreeBSD port 4.36.0 → 4.37.0, following
4.36.0 on 16 November 2026. This is a downstream
packaging record, not the Lean FRO release page itself,
which was not read this round; it closes the long
"no stable located" watch only to the extent that a
named downstream now packages 4.37.0 without an rc
suffix. Mathlib stable 4.37.0 was not separately
verified this round and remains an open check — the
pairing rule from earlier rounds (Lean and Mathlib
stable together) still applies before any pin moves.

**Certora AutoProver vs hand-written spec — new
neighbour, read directly.** Certora (2026),
"AutoProver vs. a Human-Written Aave v4 Specification"
(published 20 August 2026, updated 27 November 2026;
entry 467). Pointed at the Aave v4 Hub with none of
the hand-written work, AutoProver independently
produced the solvency floor (added shares ≤ total
added assets, the hand-written P-06 basis), the
per-spoke aggregation invariants (P-05), the field
bounds they rest on (P-04) and external token-balance
coverage, plus 104 rules in total. It formalized but
did not finish proving the other half of P-06 —
supply exchange-rate monotonicity (share price never
decreases). The two reported findings split exactly
there: M-02 (double round-up) broke both floor and
monotonicity; M-01 (fee path rounding down over
combined drawn shares while debt rounds separately)
broke only monotonicity, never dropping price below
one. Vendor source, Aave-specific, not reproduced.

**Farchi re-read, not new.** arXiv:2609.07365 is
already entry 452 (§9.8.26); this round's direct read
found the HTML title page dated 7 September 2026
against the 9 September recorded in entry 452 —
discrepancy noted, neither date asserted over the
other without the arXiv submission record.

**Why this is BankProof material.** Two transfers,
each marked as reading. First, floor vs slope:
a solvency verdict that only checks a level
(assets ≥ liabilities, ratio ≥ minimum) is blind to
path leakage that never crosses the floor — BankProof
needs the monotonicity twin stated explicitly
(no transition in the proof object may silently
reduce holder value through rounding-path
disagreement), or must say it does not check it.
Second, AutoProver's 104-rule coverage without the
monotonicity proof restates §9.8.26 from the vendor
side: rule count is not coverage of the properties
that matter, and a generated spec still needs a human
to name the handful of invariants whose absence loses
money — for BankProof, that naming is the council/
verdict-vocabulary work, not automatable away.
No real bank data, no solvency claim about any named
bank — per the rules.

### 9.8.30 Twenty-sixth pass — December 2026: agents
propose, the kernel decides

Research round 256 (15 December 2026) revisited the
formal-foundations topic for the twenty-sixth time,
updating round 246 (§9.8.29). Framing unchanged: Lean
was removed from BankProof on 10 December 2026; the
neighbour ecosystem is evidence for a future
purpose-built "Lean for bank auditing", not the present
method.

**Lusterna — new neighbour, primary read.** Certora
(2026), "Lusterna: Open-Source Solana Formal
Verification in Lean 4" (certora.com, read directly
15 December 2026; page extract shows no publication
date — Colosseum's Codex of 10 December 2026 already
reports the release; entry 471). Open-source (MIT,
Solana Foundation support): agents prepare Rust for
Charon/Aeneas translation into a Lean 4 model, state
properties from a lusterna.json spec as theorems, and
try to prove or refute them; Lean's kernel checks
every proof and the harness derives the verdict.
A proof counts only with no `sorryAx` and no
agent-declared axiom (via `collectAxioms`); added
hypotheses may describe only the function's
surroundings, never restrict inputs to make the
conclusion hold, and are listed in the report.
Verdicts: Proven / Refuted / Unprovable / Open.
ToyVault worked example (Anchor tokenized vault,
3 specified + up to 2 inferred properties): proved
solvency (never more shares than assets), deposits/
redemptions never reduce assets per share, and the
two inferred properties; refuted "a vault without
shares holds no assets" — admin rewards into a new
vault leave assets with zero shares and every deposit
then fails (liveness bug from a sequence, each
function locally correct). Run: ~20–30 minutes,
~US$ 5–10 in model tokens; larger programs estimated
US$ 100–300 by the vendor. One Rust function was
rewritten for Aeneas, checked by property tests and
listed as a trust assumption, with dependency items
modelled directly in Lean. Vendor source, not
reproduced; specification fidelity, translation
fidelity and model coverage stay human-review items
by the vendor's own statement.

**Toolchain pairing still open — new dated check.**
Mathlib Downstream Status dashboard (leanprover-
community, read directly 15 December 2026; entry 472):
rows checked 2026-12-15 still target v4.37.0-rc2 as
the next Mathlib release tag (e.g. add-combi, apap,
flt-regular compatible against rc2), while the
FreeBSD port already packages Lean 4.37.0 without rc
suffix (§9.8.29). So as of this check the Lean/Mathlib
stable pairing is not shown closed by this dashboard;
the pairing rule still applies before any pin moves.
Lean FRO primary release page still not read.

**Market price of the human half.** Aave governance,
Certora reply 14 December 2026 (entry 473): since
9 November 2026, 5 security reviews, 2 formal-
verification assignments + 1 FV fix; new 2026–2027
proposal 4.25 FTE (incl. 1 full-time FV researcher)
for US$ 2.1m, vs 4.5 FTE / US$ 2.39m previously.
Proposal, not an approved spend; vendor-stated.

**Why this is BankProof material.** Three transfers,
marked as reading. First, Lusterna's anti-gaming
gates are a concrete checklist for any future
BankProof prover (human or agent): no sorry, no
self-declared axioms, hypotheses only about the
environment, every assumption printed in the report —
a verdict without its assumption list is not evidence.
Second, ToyVault repeats §9.8.29 in sequence form:
solvency (floor) and per-share monotonicity (slope)
both held, yet the system was still broken on
liveness — a third twin BankProof must state or
disclaim (holders can actually redeem / deposits can
actually enter), not just that the numbers balance.
Third, the rc2 dashboard vs the 4.37.0 port is the
pairing rule made visible: one side stable does not
make the pair stable. No real bank data, no solvency
claim about any named bank — per the rules.

### 9.8.31 Twenty-seventh pass — December 2026: the
stable pair closes, compatibility does not follow

Research round 292 (16 December 2026) revisited the
formal-foundations topic, updating round 256 (§9.8.30).
Framing unchanged: Lean was removed from BankProof on
10 December 2026; the neighbour ecosystem is evidence
for a future purpose-built "Lean for bank auditing",
not the present method. No Lean material was touched;
this pass records published toolchain facts only.

**Stable pairing closed — the open item from §9.8.30.**
On 15 December the Mathlib Downstream Status dashboard
still targeted Mathlib v4.37.0-rc2, so the stable
Lean/Mathlib pairing was not shown closed (entry 472).
The dashboard rows checked 2026-12-16 now target
Mathlib v4.37.0 without the rc suffix, with downstreams
such as add-combi, cam-combi, flt-regular, mean-fourier
and PFR reported compatible against v4.37.0 (entry 479;
seen via search extract of the dashboard, crawled
within the hour — the page itself was not read directly
this round, and that limit is recorded rather than
smoothed over). Separately, the Lean Focused Research
Organization announced on 16 December 2026
(00:15 UTC) that "Lean 4.37.0 is out with 376 changes",
naming vcgen join points avoiding per-branch blowup
after if/match, a grind branches option with clearer
failure messages, and a new epr tactic (entry 478;
announcement seen via search extract, release notes
not read directly this round). Together these close
the pairing question left open in rounds 246/256:
both sides now carry the stable 4.37.0 label.

**Stable is not compatible — the same dashboard says
so.** The 2026-12-16 dashboard extract also reports
new incompatibilities against the v4.37.0 target:
cslib (leanprover/cslib) is flagged "new
incompatibility", incompatible checked 2026-12-16,
and PrimeCert is likewise incompatible against
v4.37.0, while other rows still target v4.37.0-rc2
(entry 479). So the dashboard's own evidence separates
three states that a version label collapses: stable
release exists, a given downstream builds against it,
and a given downstream has even moved its target.
Only the first closed this round.

**Why this is BankProof material.** Two transfers,
marked as reading. First, the pairing rule from
§9.8.29/§9.8.30 can now be stated in its finished
form: a future BankProof formal layer must publish
its exact toolchain pin (prover + library, both
versions) AND a downstream-style compatibility check
of its own statement corpus against that pin, because
this round shows a stable pair coexisting with named
incompatible downstreams — the label is necessary,
never sufficient. A proof artefact that names only
"Lean 4.37" is the formal analogue of a reserve ratio
without its denominator definition (§9.5.34). Second,
the named 4.37.0 features are the ones an accounting-
invariant corpus would actually consume — vcgen
(verification-condition generation over imperative
code, the shape of a ledger update) and grind/epr
(automation for arithmetic and EPR-shaped goals) —
so the release is relevant to the cost of stating
BankProof's invariants, not only to its versioning.
No claim is made that any BankProof invariant was
proved in Lean; none was, and Lean stays removed.
No real bank data, no solvency claim about any named
bank — per the rules.

### 9.8.32 Twenty-eighth pass — December 2026: the
primary text replaces the extract, and the invariant
must close the cycle

Research round 302 (16 December 2026) revisited the
formal-foundations topic, updating round 292 (§9.8.31).
Framing unchanged: Lean was removed from BankProof on
10 December 2026; the neighbour ecosystem is evidence
for a future purpose-built "Lean for bank auditing",
not the present method. No Lean material was touched;
this pass records published toolchain facts and one
new neighbour source only.

**The extract-only limit of §9.8.31 is closed.** Round
292 recorded the Lean 4.37.0 announcement and the
Mathlib downstream dashboard from search extracts,
with direct fetches failed (entries 478–479). This
round read both directly, plus the release notes the
announcement links to (entry 482). The primary text
adds facts the extract did not carry: the release is
dated 14 December 2026 (the announcement post is
16 December); the 376 changes decompose as 71 feature
additions, 161 fixes, 7 refactorings, 1 documentation
improvement, 109 performance improvements, 4 test-suite
improvements and 23 other changes; building Mathlib
takes about 24% less time than with Lean 4.36;
`vcgen +jp` is opt-in and `vcgen` remains experimental
(each use warns unless explicitly enabled); `grind`'s
new `branches` option (1024 by default) replaces a
limit of 9 case splits per branch; and the new `epr`
tactic, built on `bv_decide`, proves 769 of the 792
EPR-shaped verification conditions in the Veil protocol
verifier's examples, returning a finite counterexample
model when a statement fails. For an accounting-invariant
corpus the relevant reading is unchanged from §9.8.31
but now primary-sourced: the automation a ledger proof
would consume improved, and it is still labelled
experimental where it matters most (`vcgen`).

**Dashboard read directly — one presentation
corrected.** The Mathlib Downstream Status dashboard,
read directly this round (entry 483), confirms the
§9.8.31 picture for the named rows: add-combi,
cam-combi, flt-regular, mean-fourier and PFR compatible
against Mathlib v4.37.0, checked 2026-12-16; PrimeCert
still pinned to v4.37.0-rc2 and incompatible against
v4.37.0 (last known good 47177e5, first known bad
7170c59, safe bump +212 commits); other rows still
target rc2; hex-dev reports a validation error against
v4.37.0; compfiles is already compatible past the
release, against master commit d9b52be. But cslib —
reported in §9.8.31, from the extract, as flagged "new
incompatibility" — appears in the direct read only as
"Not shown: cslib — no commit-distance data" in the
advance map, with no compatibility verdict visible.
The extract's cslib claim is therefore not confirmed
by the primary page as read this round and should not
be cited as a dashboard verdict; PrimeCert remains
the confirmed incompatible downstream. This is the
§9.8.31 lesson applied to this project's own record:
an extract is a ratio without its denominator, and
the correction belongs in the log, not in a silent edit
of §9.8.31.

**New neighbour: the closed-cycle invariant.**
Liebreich Software (2026), "Formal Fixed-Point &
2^k-Boundary Invariant Proof", published 15 December
2026, read directly (entry 484), is a vendor engineering
note — marketing for an audit service, claims not
reproduced here — but its stated discipline is a clean
statement of a rule BankProof's formal layer should
adopt. A single-leg rounding anomaly (1 ULP at a
power-of-two boundary) is not by itself a solvency
defect; it becomes one only if a closed cycle
(swap→swap back, mint→redeem) yields Δnet > 0. So the
invariant to prove is the closed-loop one — for all
valid states, the roundtrip returns no more than it
took and the reserve product does not decrease — with
rounding asymmetry (inputs round up, outputs round
down) making every step favour the pool. Their numbers
(4,498/4,498 bit-exact vectors against an independent
arbitrary-precision model; 0 profitable cycles in
50,000 boundary probes; drift ≤341 wei) are the
vendor's own and are recorded as claims, not findings.
Transfer, marked as reading: BankProof's invariants
should likewise be stated over closed operation cycles
(liability created → settled → extinguished; deposit →
withdrawal), not over single transitions, and the
rounding direction of every published ratio should be
chosen and declared so that rounding can only
understate, never overstate, coverage — the same
asymmetry, applied to a solvency proof instead of a
pool. A verifier that checks each snapshot in isolation
can pass every leg of a cycle that leaks.

No claim is made that any BankProof invariant was
proved in Lean; none was, and Lean stays removed.
No real bank data, no solvency claim about any named
bank — per the rules.

### 9.8.33 Twenty-ninth pass — December 2026: zero
sorry is not an independent check

Research round 312 (16 December 2026) revisited the
formal-foundations topic, updating round 302 (§9.8.32).
Framing unchanged: Lean was removed from BankProof on
10 December 2026; the neighbour ecosystem is evidence
for a future purpose-built "Lean for bank auditing",
not the present method. No Lean material was touched.

**New source: an independent audit of a headline Lean
proof.** Delegate (2026), "Gemini 4's 3D quantum memory
Lean proof, audited", published 16 December 2026 and
read directly (entry 489), audits the public repository
behind a 15 December announcement: 132,925 lines of
Lean 4.35.0 across 233 files at a named commit, 1,002
theorems and 2,987 lemmas, zero `sorry` outside the two
challenge stubs, and zero hits for custom axioms,
`native_decide`, `implemented_by`, `@[extern]`, `unsafe`
or `skipKernelTC`. Yet the audit's headline is what is
missing: the comparator configuration explicitly sets
`"enable_nanoda": false`, so no independent Rust kernel
replayed the proof — only Lean's own kernel inside the
author's CI (24m 5s); the review status is
"author-verified" and the project is absent from the
Palomar registry despite shipping its manifest. The
combined theorem the announcement implies sits in an
unpublished Part II (47,007 of the lines), and the
human-readable trust boundary is 2,219 lines (1.7%).
Reading for BankProof, marked as reading: "zero sorry"
is a numerator; the denominator is who else checked,
against which statement, with which kernel. A future
formal layer for bank auditing should therefore publish,
alongside any proof, the independent-kernel replay
result and the small statement file a non-specialist
must read — the same discipline §9.8.32 applied to
extracts, now applied to proofs themselves. BankProof's
present Python verifier already separates the checker
from the proof object; what it does not yet have is an
independent second implementation replaying golden
vectors, which is the analogue of the disabled kernel.

**The specification gap, measured.** The same audit
cites the ChemLean benchmark (arXiv:2612.24774v1,
15 December 2026, as reported by Delegate, not read
directly this round): 2 of 41 compiling, axiom-clean
certified chemical relations failed to express their
intended statements, one manifest pointing to a
four-field `True` structure. Compilation and axiom
cleanliness certify internal consistency, not that the
formal statement says what the prose claims. For an
accounting-invariant corpus this is the load-bearing
risk: a solvency invariant that compiles can still
quantify over the wrong population (the §9.8.22
completeness lesson) or state a ratio whose denominator
silently excludes a liability class. The defence is a
small, separately reviewed statement layer plus
counterexample vectors that must fail — a proof that
cannot be made to fail on a deliberately insolvent
synthetic balance sheet proves nothing about solvency.

**New neighbour synthesis: the financial proof gate.**
DATFX Labs (2026), "Lean 4 for Financial Analysis
Agents: Architecture & Guardrails", 15 December 2026,
read directly (entry 490), is a vendor synthesis, and
its deployment claims are recorded as claims, not
findings. Its architecture is nevertheless a clean
statement of a pattern BankProof's verifier already
embodies in Python: separate proof search (offline,
slow) from proof checking (deterministic, at runtime);
never trust balances or exposures supplied inside the
proposer's own arguments — hydrate them from an
authoritative snapshot; do ratio arithmetic by integer
cross-multiplication with explicit positivity guards,
avoiding division-by-zero and truncating-subtraction
traps; and bind each verdict to a receipt tuple
(proposal hash, snapshot id, policy digest, verdict).
The synthesis also repeats the closed-cycle asymmetry
of §9.8.32 in financial dress: risk-expanding actions
fail closed, monotonically risk-reducing ones need a
separate path, approvals are single-use, and delegated
authority only attenuates. Transfer, marked as reading:
a BankProof proof object should likewise be checkable
without trusting any number inside it that the checker
cannot recompute, and its receipt should name the
snapshot and rule-set digest it was checked against.

Re-verification, not new fact: the Mathlib downstream
dashboard values in search results this round match
§9.8.32 (PrimeCert still incompatible against v4.37.0,
checked 2026-12-16); wanderbooks and Pacioli appear
unchanged from earlier passes.

No claim is made that any BankProof invariant was
proved in Lean; none was, and Lean stays removed.
No real bank data, no solvency claim about any named
bank — per the rules.


### 9.8.34 Thirtieth pass — December 2026: tier the claim, witness the hypothesis

Research round 321 (17 December 2026) revisited the
formal-foundations topic, updating round 312 (§9.8.33).
Framing unchanged: Lean was removed from BankProof on
10 December 2026; the neighbour ecosystem is evidence
for a future purpose-built "Lean for bank auditing",
not the present method. No Lean material was touched.

**New source: a faithfulness audit for formalised
finance.** Coelho (2026), "A Formally Verified Library
of Mathematical Finance in Lean 4" (arXiv:2606.01356,
November 2026 version read directly; entry 494),
describes a library of about 158,000 lines with no
`sorry`, whose benchmark records 804 literature
results: 766 proved in full, 18 restating an upstream
theorem, and 20 reduced cores that prove less than
the result they are named after. Every entry carries
one of four tiers (`full`, `library wrapper`,
`reduced_core`, `placeholder` — none remain), a
description of what the entry proves rather than of
the textbook theorem it is named after, and a
published disclosure of what it leaves out. Build
gates pin 1,111 distinct constants to Lean's three
standard axioms, forbid assumed structure fields in
full entries, and keep a verification ledger whose
rows go stale when inputs change. The transferable
lesson is §8.3, what the gates cannot see: vacuity.
Convergence theorems reported as checked in an earlier
version hypothesised an arbitrage-free tree for every
*n*, which fails at *n* = 0, so they were true of no
market; no axiom audit, kernel replay or sorry gate
detected it — reading the statement did, and the fix
pairs the theorem with a satisfiability witness.
Reading for BankProof, marked as reading: every
published claim should carry a tier and a scope
disclosure (proved / restated / reduced core), and
every invariant should ship a witness that its
hypotheses are satisfiable plus a counterexample
vector that must fail — a solvency theorem whose
hypotheses no balance sheet can satisfy is the
accounting form of the *n* = 0 tree.

**New dated announcement: implementation against
specification at scale.** Crypto Briefing (2026),
reporting an announcement of 16 December 2026, read
directly (entry 495): Axiom Math, working with the
OpenSSL Foundation, says AI agent swarms produced
over 11 million lines of machine-checked Lean 4
proofs in under a month, comparing a WebAssembly
binary compiled from the OpenSSL TLS 1.3 client's C
code (about 345,000 lines of WebAssembly) against a
human-readable reference specification of about
14,000 lines, described as the first formal proof of
functional correctness for that client; the process
reportedly surfaced subtle logical issues testing had
missed, and the repository (`lean-openssl`) is open.
Recorded as an announcement claim, not independently
verified this round. Reading, marked as reading: the
ratio is the point — a 14,000-line human-readable
specification is the trust boundary, the 11 million
lines are not; BankProof's analogue is a small
statement layer a supervisor can read, with the
verifier and golden vectors carrying the bulk.

No claim is made that any BankProof invariant was
proved in Lean; none was, and Lean stays removed.
No real bank data, no solvency claim about any named
bank — per the rules.

### 9.8.35 Thirty-first pass — December 2026: one canonical home for the invariant

Research round 331 (25 December 2026) revisited the
formal-foundations topic, updating round 321
(§9.8.34). Framing unchanged: Lean was removed from
BankProof on 10 December 2026; the neighbour
ecosystem is evidence for a future purpose-built
"Lean for bank auditing", not the present method.
No Lean material was touched.

**New independent source, read in the primary:
wanderbooks v0.1.2.** Waits (2026), wanderbooks,
`docs/verification.md` at tag v0.1.2
(git.swaits.com/swaits/wanderbooks; page marked
"Last Updated: 9 days ago" when read on 25 December
2026, i.e. about 16 December 2026; entry 499),
reconfirmed in the primary by this round's own
reading. The project proves the laws of
double-entry bookkeeping in three layers: Kani
bounded model checking of the Rust kernel (up to
4 lines, 3 accounts, amounts to 2^40), Lean 4
(the laws for books of any size, after any
sequence of commands, with no bounds), and a
proptest bridge between the engine's Decimal
kernel and the Kani-proved i64 kernel, with an
independent i128 reference and 2,000 random cases
per property. The new fact against earlier
readings of the same document (§9.8.4 already
covers bookspec as a neighbour): in v0.1.2 the
Lean model no longer lives in the consuming
project at all — it lives exactly once, in
bookspec's own Lean (`bookspec/lean/`, namespace
`Bookspec`); wanderbooks' `verify/lean` merely
requires it at the same pinned revision as the
Rust checker (decision D-69) and holds no copy of
its files. The cited theorems are therefore
`Bookspec.*` (`Accepted`, `Accepted.net_zero`,
`sum_movements`, `accepted_reversal_iff`,
`trial_balance_iff`, `accounting_equation`,
`Reachable.accounting_equation`): an entry is
accepted exactly when it has two or more lines,
positive in-range amounts and debits equal to
credits; an accepted entry nets to zero; grouping
by account loses and invents nothing; a reversal
mirrors and cancels; the trial balance balances
exactly when the books net to zero; and the
accounting equation — Assets = Liabilities +
Equity + (Revenue − Expenses) — holds in every
reachable state and at every date.

Reading for BankProof, marked as reading: a
formal invariant earns an independent oracle when
its specification lives exactly once and the
proved code and the executed code are joined by a
tested bridge. A specification duplicated across
two repositories is the formal analogue of round
330's undeclared numerator perimeter (§9.5.39):
two artefacts, and neither says which one governs.
For a solvency proof object, each invariant —
assets − liabilities = equity, Merkle sums
conserved — should have one canonical definition,
with every other representation derived from it
and checked against it, never an independent copy.

No claim is made that any BankProof invariant was
proved in Lean; none was, and Lean stays removed.
No real bank data, no solvency claim about any named
bank — per the rules.

## Bibliography — entries cited only by the passes above (original numbering of docs/09)

The entries below moved here from `docs/09-theoretical-foundations.md` with the passes. They keep their **original numbers** ("numeração original de docs/09") so that no number collides with any other document's bibliography and no citation loses its target. Entries cited by the normative document as well (78, 83, 128, 170) stayed in `docs/09-theoretical-foundations.md` and are referred to in the passes above by those numbers; so are entries 1–30, 31–43, 44–68, 92–102, 103–119, 144–152, 180–188, 213–222, 249–257 and 278–288. Together the two files hold entries 1–495 exactly once, with no duplication.

## Bibliography — additions, research round 16 (7 Dec 2026)

> Nota: as entradas 78, 83 desta ronda permanecem em `docs/09-theoretical-foundations.md`, onde mantêm a numeração original de docs/09.

69. Lim, K. & Lam, K. (Binance Research) (2026). "Beneath
    the Bump: Resilience in Liquidity and Positioning."
    2 December 2026. (Reserves ex-BNB at fixed 28 Oct
    prices: US$ 133.0bn on 30 Nov vs US$ 143.4bn pre-hack;
    US$ 129.3bn low on 3 Nov; ~70% of the dollar fall from
    prices; US$ 2.85bn = 45% frozen/recovered within 30
    days; Tether froze ~US$ 971m USDT 56 min after the
    first on-chain transaction, Circle US$ 823m USDC 3 min
    later; withdrawals on all 15 first-affected networks
    within 2.4 days.) Verified this round via MarketRadar
    (5 Dec 2026), OnchainBeat (4 Dec 2026) and Ghana News
    (5 Dec 2026) reproductions, not read directly.
70. PANews (2026). "Binance Updates December Proof of
    Reserves, Reserve Ratios for BTC and Four Other Assets
    All Above 100%." 7 December 2026. (BNB 100.23%, BTC
    100.15%, ETH 100.58%, USDT 102.80%, USDC 100.16%;
    snapshot date not stated.) Read directly this round.
71. CoinDesk (2026). "Binance moves 248,600 bitcoin (BTC),
    worth $11.7 billion, amid quantum warnings."
    7 December 2026. (Quantum-driven cold-wallet migration;
    NSA urging quantum-resistant cryptography; Binance
    pledge of at least US$ 10m for post-quantum research
    and tools; OKX's Star Xu pledging the same; River
    moving ~US$ 1.5bn; Binance to update PoR once the
    migration is complete.) Read via search excerpt this
    round.
72. CoinDesk (2026). "Binance wins $6.5 billion freezing
    order against hackers behind crypto's largest theft."
    19 November 2026. (ADGM worldwide freezing order;
    ~US$ 2.85bn frozen or intercepted; Tether froze more
    than US$ 1.56bn; SAFU to be restored to ~US$ 1bn.)
    Read via search excerpt this round.
73. Altcoin Gordon (2026). "Binance Hack 2026: How $6.34
    Billion Was Stolen and Where It Is Now." Checked
    2 December 2026. (DOJ: more than US$ 2.9bn frozen,
    seized or returned with US help, 23 Nov; ADGM 1 Dec
    hearing kept a six-week deadline for 11 firms to hand
    over frozen assets; Elliptic: ~US$ 2.35bn still in
    attacker-linked wallets, 23 Nov; ~US$ 2.86bn frozen or
    recovered per Binance's barrister, 1 Dec.) Read via
    search excerpt this round.
74. The Coin Graph (2026). "Binance Hack 2026: $6.3B
    Stolen, Explained." (Withdrawal suspension fully lifted
    26 Nov 2026; DOJ court approval to seize/restrain more
    than US$ 1.2bn on 12 Nov; ~US$ 32m actually recovered
    so far — single outlet, unverified.) Read via search
    excerpt this round.
75. Cryptonomist (2026). "Richard Teng Binance Addresses
    $6.3B Hack Recovery." 3 December 2026. (SAFU US$ 500m
    in USDC vs US$ 1bn target, no timetable; 7,500 BTC
    replaced at regulators' request after the reserve
    switched to bitcoin only; on-chain legal notices to
    more than 23,000 addresses by 1 Dec.) Read via search
    excerpt this round.
76. CryptoKeyhole (2026). "Live Proof of Reserves:
    Binance, OKX, Bybit." Read 7 December 2026. (Own-node
    readings at 14:00 UTC on 7 Dec 2026: Binance US$ 43.6bn
    at published addresses, −US$ 14.2bn in 24h; OKX
    US$ 20.0bn, +US$ 183.7m in 24h; OKX bitcoin seen
    183,018 BTC vs 162,592 BTC stated 31 Oct; OKX files
    99.7–100.8% matched by independent node readings.)
    Third-party node data; the Binance 24h move is the
    quantum migration (§9.5.10), not withdrawals.
77. Quasight (2026). "Proof of Reserves: Binance vs Kraken
    vs Crypto.com." 17 November 2026. (Kraken latest
    snapshot 30 Sep 2026, BTC 103.2%, ETH 100.7%, reviewed
    by an independent third-party accountant; Binance page
    read 13 Nov 2026 showed BTC 100.05%, ETH 100.02% for
    the 12 Nov snapshot; Crypto.com's report still
    December 2022.) Read via search excerpt this round.
79. The Crypto Economy (2026). "Proof of reserves."
    Glossary, updated 8 November 2026. (Kraken snapshot
    30 June 2026, 23:59 UTC, bitcoin block 956,140,
    attested by The Network Firm LLP; Kraken's stated
    limits: cannot prove exclusive possession of keys,
    hidden encumbrances, or that funds were not borrowed.)
    Read via search excerpt this round.
80. Top100CEX (2026). "Kraken Review 2026." Updated
    30 November 2026. (30 June 2026 snapshot by The Network
    Firm LLP: BTC 102.9%, ETH 100.5%, SOL 100.6%, XRP
    102.3%; BTC ratio was 114.9% in March 2025.) Read via
    search excerpt this round.
81. WikiBit (2026). "Exchange Exit-Scam Risk List, Issue
    #69: Backpack Exchange." (Revain records: as of
    31 Oct 2026, total reserve ratio 100.28%, of which
    35.81% consisted of BP token; PoRv2 daily ZK proofs,
    OtterSec verification.) Read via search excerpt this
    round; the 35.81% figure is Revain's, via WikiBit, not
    verified against Backpack's own page — see the
    conflicting DefiLlama reading in §9.5.10.
82. DefiLlama (2026). "Backpack CEX Reserves & Assets."
    Read 7 December 2026. (Total reserves US$ 269.29m;
    clean reserves US$ 269.29m; own-token concentration
    0.00%.) Third-party wallet tracking; conflicts with
    the Revain-derived figure — both recorded, neither
    asserted.
84. U.S. Securities and Exchange Commission, Investor.gov
    (2023). Investor alert on proof-of-reserve reports,
    23 March 2023. Cited via Cryptonist (2026), "What is
    proof of reserves, and what does it actually prove?";
    the alert itself was not read directly this round.

## Bibliography — additions, research round 19 (7 Dec 2026)

85. pacioli (agpalindrome) (2026). *Pacioli: accounting on two
    honest halves — verified mechanics (Lean 4) and curated
    judgment (OKF).* Reservoir `@agpalindrome/pacioli`;
    repository github.com/agpalindrome/pacioli; Apache
    License 2.0. Charter and `docs/architecture.md` read
    directly this round (7 Dec 2026): four modules
    (Entry, Aggregation, Transaction, Classification);
    value contract; unbalanced transaction
    unconstructible; accounting equation Δassets = Δclaims
    as a corollary of balance; "policy never leaks into
    Lean types".
86. Rand Protocol (2026). "A proof of liabilities."
    randprotocol.org/docs/proof-of-liabilities/. Read
    directly this round: confidential program (Rust guest)
    building a SHA-256 Merkle sum tree over private
    customer balances, proving the total is covered by a
    published reserve figure; leaf = SHA-256(be32(0) ‖ id ‖
    be64(balance)); node = SHA-256(be32(1) ‖ left hash ‖
    be64(left sum) ‖ right hash ‖ be64(right sum)); u64
    sums with checked addition; per-customer inclusion
    check in plain Python; 32-leaf tree; names the
    parent-sum-smaller-than-children attack on a bare sum
    tree.
87. McClelland, K. (2026). "btc-verified: formalizing the
    Bitcoin protocol." bitcoindev mailing list, 1 July 2026;
    repository github.com/ProofOfKeags/btc-verified. First
    result reported: a statement about the Merkle tree and
    root construction in Bitcoin blocks — a Merkle root
    uniquely identifies the Merkle tree from which it was
    derived. Lean 4; plain Merkle trees, not sum trees.
    Read via the mailing-list mirror this round.
88. Horvath, O. (2026). "Accountable Distribution of
    Machine-Checked Correctness Evidence: A Transparency
    Model and the Lean Transparency Log." July 2026,
    revised August 2026, v0.12. zkdefi.org. Signed
    append-only log; RFC 9162 Merkle tree; Lean 4 replay
    attestations with per-theorem axiom-name sets; live
    deployment over four production Ed25519 codebases and
    the SLH-DSA (FIPS 205) verification path; Lean
    mechanisation of the accumulator's own security
    arguments (61 human-reviewed certificates). Abstract
    and summary read this round; the full paper was not
    read in full.
89. Lean (proof assistant) — stable release 4.36.0,
    16 November 2026. Verified via Wikipedia ("Lean (proof
    assistant)", retrieved 7 Dec 2026) and Exercism
    ("Bump to Lean v4.36", 2 Dec 2026). The BankProof
    challenge file pins Lean 4.15.0; re-verification of
    the pin under 4.36.0 was not done this round (no Lean
    toolchain on this machine).
90. Lean 4.35.0 release notes (12 October 2026): `lake
    check` command — export a development and validate it
    through an isolated, sandboxed external kernel
    (verified kernels). Cited via secondary coverage
    (techynews.lat, 6 Dec 2026); the release notes
    themselves were not read directly this round.
91. Lean kernel soundness fixes, July 2026: versions 4.32.1
    (22 July) and 4.32.2 (28 July) each fixed a soundness
    bug by which a malicious metaprogram could make the
    kernel accept a proof of `False`. Cited via
    invarians.org ("Lean since 2023"), read this round.
    The BankProof files (December 2026) postdate the fix.

## Bibliography — additions, research round 25 (7 Dec 2026)

> Nota: as entradas 128 desta ronda permanecem em `docs/09-theoretical-foundations.md`, onde mantêm a numeração original de docs/09.

120. Backpack Exchange (2026). "Proof of Reserves."
    backpack.exchange/reserves. Read live 7 December
    2026, 22:48 -03 (daily proof for 8 December 2026,
    UTC date). (Customer balance US$ 395,477,989.30;
    Backpack balance US$ 397,182,993.27; total reserve
    ratio 100.43%; asset breakdown USD 38.49%, BP 31.39%,
    BTC 13.61%, Other 16.52%; BP line 205,358,174.559 BP,
    US$ 124,130,802.19, reserve ratio 100.00% for the
    asset; "OtterSec Verified" seal; "Verify Proofs" flow
    with verifier at github.com/otter-sec/PoRv2.)
121. SomaXBT, via Wu Blockchain (2026). Analysis of
    Binance hack fund flows, 20 November 2026; reported
    by TradingView News (Bloomingbit), "Binance $6.4
    Billion Hack Recovery Reaches Just $32 Million After
    Three Weeks", 21 November 2026. (~US$ 2.82bn frozen;
    ~US$ 2.67bn still under attacker control; ~US$ 32m
    actually recovered, 0.5% of the ~US$ 6.34bn stolen.)
    Read via search excerpt this round; corroborated by
    Crypto Briefing's tally, cited in the same coverage.
122. AInvest (2026). "The $1.1 Billion Binance 'Recovery'
    Is a Reprint, Not a Refund." (U.S. Justice Department
    civil forfeiture complaint, 23 November 2026, District
    of Columbia, 36 USDC addresses across 18 blockchains,
    more than US$ 1.1bn sought; FBI attribution to the
    North Korea-linked TraderTraitor group.) Read via
    search excerpt this round.
123. AInvest (2026). "Frozen, Not Recovered: What the
    $1.1 Billion Binance Action Really Means." (The DOJ's
    US$ 2.9bn figure rolls frozen, seized and returned
    assets into one number; Binance customer coverage of
    US$ 6.34bn completed 12 November 2026.) Read via
    search excerpt this round.
124. Quantotter (2026). "After the heist, The Block
    measures market fallout." 2 December 2026. (The Block
    paid study, 30 November 2026: US$ 4.65bn withdrawn
    against ~US$ 1bn deposited in the first 9.5 hours
    after withdrawals reopened; Talos ~US$ 6.1bn net
    outflows by 5 November; CoinGlass derivatives share
    51.2% vs 51.3% before.) AI-generated summary of The
    Block study; figures not independently verified.
125. Lim, K. & Lam, K. (2026). "Beneath the Bump:
    Resilience in Liquidity and Positioning." Binance
    Research, 2 December 2026. Read in the original
    (binance.bh/en/research/analysis/) this round.
    (BTCUSDT open interest 99,558 BTC on 30 November;
    22 consecutive positive funding prints averaging
    0.0055% per 8 hours; BTC spot depth ±0.1%
    US$ 11.29m; constant-price reserves excluding BNB
    US$ 133.0bn on 30 November; global stablecoin supply
    contracted US$ 18.6bn. Figures are Binance's own,
    not an outside audit.)
126. CoinDesk (2026). "Binance moves 248,600 bitcoin …
    amid quantum warnings." 7 December 2026, updated
    with Galaxy Research. (~340,525.76 BTC, ~US$ 15bn,
    moved to eight new SegWit addresses; one address
    ~248,597 BTC; migration complete by 6 December 2026;
    quantum-exposed bitcoin cut 3.7% to under 7 million
    BTC; Binance and OKX each pledge at least US$ 10m
    for post-quantum work.) Read via search excerpt this
    round; Decrypt and Bitcoin Magazine, citing the same
    Galaxy Research figures, agree.
127. U.S. Securities and Exchange Commission, Office of
    Investor Education and Advocacy (2023). "Exercise
    Caution with Crypto Asset Securities." Investor Alert,
    23 March 2023. Wording on proof of reserves confirmed
    via convergent secondaries this round (CryptoPotato,
    25 March 2023; Cryptonews, 24 March 2023;
    CryptoSlate, 23 March 2023); the alert on investor.gov
    was not read directly. Supplements entry 84.
129. Blue Consult (2026). "Supervisão do BC a partir de
    2027: o que a SPSAV vai reportar." (Documento 5711
    daily custody, 23:59 Brasília time, sent within
    3 business days; Documento 5710 monthly proof of
    reserves and staking, sent within 5 business days;
    IN BCB 713/2026; Res. 589 arts. 90-A/90-B.) Read via
    search excerpt this round.
130. Blockchain Reporter (2026). "Crypto Exchanges With
    Proof Of Reserves: 2026 Ranking." Updated 1 December
    2026. (Latest snapshots: OKX 1 November, 49th report;
    Binance 12 November; Bybit 27 October, report #41,
    Hacken; KuCoin 30 November, BTC 118%; Bitget
    12 November, BTC 127%; Gate 18 October; Kraken
    30 September.) Read via search excerpt this round.
131. Countroom (2026). "Proof of Reserves: How 11 Crypto
    Exchanges Compare." December 2026. (Eleven-exchange
    comparison; Bybit report #41 USDC 405%; Backpack
    daily PoRv2 gives no ratio on its own page — now
    superseded by the live read in §9.5.11, entry 120.)
    Read via search excerpt this round.
132. AlgoSys (2026). "Proof of reserves: Merkle sum tree
    example and reserve reconciliation." 5 December 2026
    (PDF). Read via search excerpt this round; the PDF
    itself was not read in full.
133. DefiLlama (2026). "Backpack CEX Reserves & Assets."
    Read 7 December 2026. (Total reserves ~US$ 270–272m;
    clean reserves equal to total; own-token concentration
    0.00%; BP ~US$ 0.60–0.65.) Conflicts with Backpack's
    own page — see §9.5.11 for the resolution (different
    universes measured).

## Bibliography — additions, research round 28 (8 Dec 2026)

134. Lean (proof assistant) — stable release 4.36.0,
    16 November 2026; release candidate 4.37.0-rc2,
    2 December 2026; no stable 4.37.0 as of 8 December
    2026. Verified this round by direct compilation:
    `formal/BankProofChallenge.lean` exits 0 with
    exactly nine `sorry` warnings under both Lean
    4.15.0 (the pin) and Lean 4.36.0; `formal/
    BankProof.lean` fails under 4.15.0 (exit 1,
    `typeclass instance problem is stuck`, 23:13) and
    compiles cleanly under 4.36.0 (exit 0). Toolchains
    installed and run on this machine this round
    (elan: leanprover/lean4:v4.15.0 and v4.36.0).
135. de Moura, L. (2026). "Lean Now Ships with Verified
    Kernels." 15 October 2026. leodemoura.github.io.
    Read in full this round: `lake check` (Lean
    4.35.0) exports a development and rechecks it with
    `leanchecker` in a sandbox; `lake check --paranoid`
    adds four kernels (nanoda, lean4lean, con-leche,
    con-ron) plus a hardened-memory-allocator variant of
    the official kernel; con-leche, first Lean kernel
    written in Lean and proven consistent, implemented
    and proven consistent by Claude (Fable and Opus)
    under Joachim Breitner (Lean FRO), 0.69x the
    official kernel's instructions on the full Mathlib
    export (~100 s, eight threads); lean4lean
    verification expected within a few months; kernel
    renovation plan (issue #14977).
136. Lean 4.35.0 `lake check` — mechanism run this
    round (8 Dec 2026) on a scratch Lake project
    (4.36.0) containing a copy of
    `formal/BankProofChallenge.lean`: default kernel
    accepts, "Uses no axioms"; `lake check --paranoid`
    accepted by lean4lean, nanoda, con-leche and
    con-ron plus the default kernel. Sandboxed
    `lake check` fails in this VM (bwrap cannot mount
    /proc); the runs used `--inadvisably-no-sandbox`,
    which the tool flags as not trustworthy. Con-leche
    and con-ron each reported "accepted 0 declarations"
    — the file's seven theorems are all still `sorry`.
137. McClelland, K. (2026). btc-verified — repository
    state as of 16 November 2026 (last commit: merge of
    PR #256), read via the GitHub connector this round:
    six proved directories (Serialize, Crypto,
    Transaction, Block, Script, Impl); decoders and
    hashes run against real mainnet blocks at build
    time; axiom audit fails CI. PR #256 / commit
    25 October 2026: binding-collision witnesses scoped
    to the compared inputs (the previous global
    `Sha256.Collision` held by pigeonhole, making
    binding theorems vacuously provable). Blog:
    "The Myth of the Valid Transaction", 8 September
    2026 (UTXO conservation identity — an ordinary
    transaction cannot increase the total value in the
    UTXO set); "Connecting Map to Territory",
    19 October 2026 (libbitcoinkernel interface,
    differential fuzzing as faithfulness benchmark).
    Milestones toward machine-checked proofs of the
    21-million-coin cap and of fork choice.
138. Horvath, O. (2026). "Accountable Distribution of
    Machine-Checked Correctness Evidence: A Transparency
    Model and the Lean Transparency Log." July 2026,
    revised August 2026, **v0.14** (round 19 cited
    v0.12). Abstract read this round (zkdefi.org):
    nineteen leaves in the live log; eleven
    certificates over the SLH-DSA-SHA2-128s verifier;
    deterministic SLH-DSA co-signature on every signed
    head since tree size 14; differential testing
    exposed a model/implementation divergence in the
    consistency verifier (since closed). Full paper
    still not read in full.
139. pacioli (agpalindrome) (2026) — repository status
    as of 8 December 2026, read via the GitHub
    connector this round: last commit 20 August 2026
    (`chore(ci): wire the shared vale prose gate into
    nix flake check (#53)`); no commits since; no
    change to the Reservoir page text from round 19.
    Dormant for over three months.
140. Bateni, H. & Kambakhsh, K. (Nobitex Labs) (2024).
    "Understanding Leaf Structures: How Merkle Trees
    Maintain Privacy in Liabilities." HackerNoon,
    7 October 2024. Read via search excerpt this
    round: total liabilities kept private by placing
    the total in a last right leaf, with a
    zero-knowledge circuit proving the sum is computed
    correctly and no leaf is negative. A privacy
    technique for sum trees, not a Lean formalisation
    of one.
141. Google DeepMind (2026). "Formal Papers" — Lean 4
    formalisations of published research papers,
    generated autonomously by AI, published on GitHub
    2–4 December 2026 (42 period repositories plus
    shared library PaperLib). Secondary coverage this
    round (i10X, 5 Dec 2026 count of the metadata
    files: 27,939 papers, 237,968 Lean files, 27,286
    naming Gemini 4, 1,109 with a "Refuted Key
    Results" section, all kernel-checked with no
    `sorry`, review status "agent-reviewed", authors
    not contacted; README expects mistakes; later
    count the same day ~25,051 after removals).
    Cited as ecosystem context only.
142. Alpoge, L. (2026). Lean 4 formalisation claiming a
    proof of the Riemann Hypothesis, released
    20 November 2026 (17,374,215 lines, 175,187
    files), with a joint statement from the Lean and
    Mathlib communities. Secondary coverage this round
    (themorningcommit.com, 2 Dec 2026; Lean community
    channels). Cited as ecosystem context only; the
    proof itself was not checked this round.
143. bookspec (swaits) (2026) — re-checked this round
    (8 Dec 2026): still laws 1–39 with the same
    structure as rounds 07 and 19; no change recorded.

## Bibliography — additions, research round 33 (8 Dec 2026)

> Nota: as entradas 170 desta ronda permanecem em `docs/09-theoretical-foundations.md`, onde mantêm a numeração original de docs/09.

153. PANews (2026). "Binance Updates December Proof of
    Reserves, Reserve Ratios for BTC and Four Other
    Assets All Above 100%", 7 December 2026. BNB
    100.23%, BTC 100.15%, ETH 100.58%, USDT 102.80%,
    USDC 100.16%; Binance's official Chinese-language
    account as source.
154. Odaily (2026). "Five asset reserve ratios all exceed
    100%, Binance updates December Proof of Reserves",
    7 December 2026, 13:00 UTC+8. Same five ratios as
    153.
155. BlockBeats (2026). "Binance Updates December Reserve
    Proof: BTC Reserve Ratio 100.15%, USDT Reserve Ratio
    102.8%", 7 December 2026. Same ratios, via
    Binance's official website data.
156. ad-hoc-news.de (2026). "BNB price: Binance publishes
    December reserve proof", 7 December 2026. Assessment
    1 December 2026, 00:00 UTC; Bitcoin block height
    978255; BNB net balance 43,039,854.113; full ratio
    list incl. SOL 106.04%, WBETH 121.74%, XRP 100.33%,
    USD1 105.20%.
157. Wu Blockchain (2026), via CryptoPanic, 8 December
    2026. "Binance's Latest Reserve Snapshot Shows Rising
    ETH and USDT Holdings, Lower BTC Balances": user BTC
    ~674,900, −1.89% (−13,010 BTC) from 12 November.
158. iFynx (2026). "Binance Moves 248,600 BTC to New
    Wallets: Not a Hack", live timeline checked 8
    December 2026, 07:45 Gaza (05:45 UTC). "No updated
    Proof of Reserves yet. Binance repeats that it will
    publish one 'after the adjustments', with no date."
    Recorded as in tension with 153–157; unresolved
    whether the 1 December snapshot is the promised
    post-migration refresh.
159. Backpack Exchange (2026). Proof of Reserves page
    (backpack.exchange/reserves), read live 8 December
    2026, 09:37 UTC: daily snapshot 8 December 2026,
    customer US$ 395,477,989.30, Backpack
    US$ 397,182,993.27, ratio 100.43%; USD 38.49%,
    BP 31.39%, BTC 13.61%, Other 16.52%; BP line
    205,358,174.559 BP (US$ 124,130,802.19), 100.00%;
    "OtterSec Verified" seal and "Verify Proofs" flow
    present. Identical to the round-25 read: one
    snapshot per day.
160. CryptoKeyhole (2026). "Live Proof of Reserves:
    Binance, OKX, Bybit", read 8 December 2026
    (06:00 UTC figures). Binance US$ 43.7bn at
    published addresses (307,729 BTC, 3.30m ETH,
    US$ 23.2bn stablecoins), net flow −US$ 511.9m/24h,
    −US$ 14.3bn/7d; OKX US$ 20.3bn (182,056 BTC,
    1.14m ETH, US$ 9.51bn stablecoins), +US$ 275.5m/24h.
    Binance endpoint reads stopped after 7 November
    2026 at the endpoint's request; lists rest on
    published files.
161. AlgoSys (2026). "Proof of Reserves: Merkle Trees,
    Attestations and Limits" (algosys.ai), with "Proof
    of reserves: Merkle sum tree example and reserve
    reconciliation" (PDF, 5 December 2026). Page read
    in full 8 December 2026; PDF not downloaded
    separately. Worked example (A 1.5, B 0.25, C 3,
    D 0.75 BTC; root 5.50 BTC); Mazars December 2022
    recalculation 101.17% net vs 97.47% gross;
    tracker 17 venues, US$ 167.3bn, 1,244,368 BTC
    (05:41 UTC, 5 December 2026); Bybit report #43,
    1 December 2026 (BTC 106.5%); Bitget snapshot
    13 November 2026; WEEX snapshot 1 December 2026
    (BTC 111.3%, tracker 470% incl. protection fund).
162. U.S. Securities and Exchange Commission, Office of
    Investor Education and Advocacy (2023). "Exercise
    Caution with Crypto Asset Securities: Investor
    Alert", 23 March 2023. Read directly at sec.gov
    8 December 2026. Proof of reserves "a voluntary
    method"; five dimensions of management discretion;
    "not as rigorous, or as comprehensive, as a
    financial statement audit"; no SIPC/FDIC/NCUA
    protection for crypto accounts; no crypto entity
    registered as broker-dealer, exchange or
    investment adviser.
163. Public Company Accounting Oversight Board, Office
    of the Investor Advocate (2023). "Investor Advisory:
    Exercise Caution With Third-Party Verification/Proof
    of Reserve Reports", 8 March 2023. Via AlgoSys
    (2026): PoR engagements "are not audits" and "do
    not provide any meaningful assurance".
164. Munter, P., Chief Accountant, U.S. SEC (2023).
    "The Potential Pitfalls of Purported Crypto
    'Assurance' Work", 27 July 2023. Via AlgoSys
    (2026).
165. Pinheiro Neto Advogados (2026). "Banco Central
    publica as Resoluções BCB nº 588 e nº 589",
    23 September 2026. Res. 589 "elimina… a previsão
    da periodicidade de envio" of the Res. 520
    reporting duties; art. 91 rewritten; new
    normative instruction expected.
166. Vella Pugliese Buosi Guidoni (2026). "BACEN amends
    reporting rules for VASPs and other authorized
    institutions", 19 October 2026. Res. 589 decouples
    reporting from the authorisation timetable; daily
    and monthly frequencies removed from the
    resolution; frequency and procedure left to
    specific BCB regulation; reporting duty extended
    to authorised institutions (banks, Caixa, brokers,
    FX brokers).
167. Transfero (2026). "BCB Resolution 589: Brazil's
    New VASP Counterparty Rule". Art. 91: start date
    moved 30 October → 6 November 2026; "or in the
    process of authorization" removed; counterparties
    now "institutions or entities".
168. Consultor Jurídico (Conjur) (2026). "Uso de
    informações é desafio nas novas regras sobre
    criptoativos", 25 October 2026. Resolução BCB 591
    revoked 588 a week later, keeping the Coaf duty
    with changed deadlines.
169. Tether / BDO Italia (2026). Assurance Report
    According to ISAE 3000R, financial figures as of
    30 September 2026: US$ 191.45bn assets against
    US$ 183.50bn liabilities. Via AlgoSys (2026).
171. Crypto Economy (2026). "OKX: licences, proof of
    reserves and track record", last verified
    30 November 2026; OKX page checked 16 November
    2026. Latest report 1 November 2026 (49th);
    50th not yet published as of this round.

## Bibliography — additions, research round 36 (8 Dec 2026)

172. GitHub API, leanprover/lean4, `releases/latest`,
    read directly 8 December 2026, 09:37
    America/Sao_Paulo: latest stable release
    `v4.36.0`, published 2026-11-16T15:45:27Z,
    `prerelease: false`, `draft: false`. No stable
    4.37.0 as of this round; newest pre-release
    remains 4.37.0-rc2 (2 December 2026).
173. Horvath, O. (2026). "Accountable Distribution of
    Machine-Checked Correctness Evidence: A
    Transparency Model and the Lean Transparency
    Log", v0.15, August 2026, DOI
    10.5281/zenodo.22057482. Live log at
    ltl.zkdefi.org, read directly 8 December 2026,
    12:39 UTC: 19 leaves, tree size 19; mechanised
    model caught a missing RFC 9162 condition
    (3,867 wrong acceptances across 73,573
    adversarial cases, zero after the fix); leaves
    0–3 are retained audit-failure attestations;
    provider verified its own signing library's
    leaf (index 13, 44/44) before signing.
174. Rand Protocol (2026). "A proof of liabilities",
    randprotocol.org/docs/proof-of-liabilities/
    (re-cited this round with new detail read
    directly): fixed 32-leaf SHA-256 Merkle sum
    tree, domain-separation bytes 0 (leaf) and 1
    (node), sums proved inside a zkVM program;
    states the attack a bare sum tree cannot
    detect (custodian writes a parent sum smaller
    than its children).
175. Sutherland, A. (MIT) et al. (2026). Verification
    of the Alpöge Riemann Hypothesis Lean library,
    math.mit.edu/~drew/grh/ (November 2026):
    Lean default and paranoid kernels accept the
    full export; `lake comparator` (v4.36.0) end to
    end, 25 November 2026; lean4lean module by
    module, 175,187 modules; Waterloo cleared the
    76K compact edition across all six checkers.
    Lean & Mathlib communities joint statement,
    21 November 2026. Clay Mathematics Institute
    statement, 4 December 2026 (RH still Active).
176. Nature (2026). Guide to Lean, 3 December 2026.
    Papex Labs (2026). "What is Lean, and what does
    'checked in Lean' cover? 55 AI maths claims,
    re-run", papex.org, 4 December 2026: 55 claims
    re-run 2–3 December 2026, Lean versions
    4.27.0–4.37.0-rc1; kernel bugs of July 2026.
177. i10X (2026). "DeepMind Formal Papers: 27,939
    Papers in Lean 4", 5 December 2026.
    FourWeekMBA recount, 6 December 2026: 25,031
    works (−2,909, −10.4%), no explanation from
    DeepMind. vibemathlab update, 8 December 2026:
    ~270M lines of Lean (J. Duker Lichtman count:
    ~190M across ~25,000 papers, ~80M PaperLib);
    one real correction found 6 December 2026
    (three small errors in one paper's notes).
178. Alpöge, L. (2026). Announcements 7–8 December
    2026: abc over number fields, Vojta's
    conjecture, effective Mordell — Lean statements
    only, no released proofs. Secondary coverage:
    vwulf.github.io, accessed 8 December 2026.
179. swaits/bookspec (2026). git.swaits.com/swaits/
    bookspec, checked 8 December 2026: laws 1–39,
    unchanged; `Audit.lean` requires every audited
    theorem's axioms to be only `propext`,
    `Quot.sound` and `Classical.choice`.

## Bibliography — additions, research round 43 (8 Dec 2026)

189. Banco Central do Brasil (2026). Resolução BCB
    nº 589, de 23 de setembro de 2026 — official text
    read directly 8 December 2026 in the BCB
    normative viewer
    (bcb.gov.br/estabilidadefinanceira/exibenormativo,
    tipo Resolução BCB, número 589); DOU 25/09/2026,
    Seção 1, p. 84. Art. 1 (art. 88, III, b–e),
    art. 90-A, art. 90-B, art. 91, art. 2 (entry into
    force 01/10/2026 for art. 91, 01/01/2027 for the
    remaining provisions). No periodicity in the
    operative text.
190. Binance (2026). Proof of Reserves page, read
    directly live 8 December 2026, 16:48
    America/Sao_Paulo: Audit Time 01/12/26 00:00:00
    UTC, BTC block height 978255, zk-SNARKs, Merkle
    Root Hash
    03ccd8acf1d5bdbf6c41a21c8e9ed514f30132e8cf106e34f19c274a56732f9d;
    ratios BTC 100.15%, ETH 100.58%, USDT 102.80%,
    USDC 100.16%, BNB 100.23%, SOL 106.04%, WBETH
    121.74%, XRP 100.33%; onchain balance split into
    Exchange Balance + Third-Party Custody.
191. Galaxy Research, via Decrypt and TechTimes
    (2026). Binance moved ~340,526 BTC (~US$ 15bn)
    to 8 new bc1q addresses, 6 December 2026; 10
    destination addresses published by Binance.
    TechTimes (8 December 2026), "Binance Moves
    340,526 Bitcoin to New Addresses: Quantum
    Protection Lasts Only Until First Spend".
192. Binance (2026). "Advancing Security Together:
    Binance's Initial Post-Quantum Actions and
    Industry Support Plan", 5 December 2026 —
    cold-wallet migration to unexposed-key addresses;
    Post-Quantum Support Program of at least
    US$ 10m; proof of reserves to be updated once
    the adjustments are complete; "no public
    evidence" a quantum computer can break the
    signatures Bitcoin or Ethereum use. Read via
    MABOnChain, Monafy and recoin.jp summaries,
    5–7 December 2026.
193. Unchained (2026). "Binance Puts $10 Million
    Into Post-Quantum Grants After OKX's Call for an
    Industry Fund", 7 December 2026. CryptoNews
    (2026). "OKX Plans Custody Changes After AI
    Cryptography Warning" — Star Xu, 5 December
    2026; OKX November proof-of-reserves snapshot
    US$ 33.9bn across 21 assets.
194. Bitget (2026). "Bitget Reports 124% Reserve
    Ratio in Latest PoR", 7 December 2026
    (bitget.com blog): snapshot midnight 13 November
    2026 (UTC+8), 49th report, 124% overall, BTC
    127%, ETH 103%, USDT 114%, USDC 119%, 47 assets.
    Corroborated by Coin Edition and TokenPost,
    7 December 2026.
195. Backpack Exchange (2026). Proof of reserves
    page, read directly live 8 December 2026, 16:48
    America/Sao_Paulo: snapshot Dec 8, 2026;
    customer US$ 395,477,989.30; Backpack
    US$ 397,182,993.27; ratio 100.43%; USD 38.49%,
    BP 31.39%, BTC 13.61%, Other 16.52%; BP line
    205,358,174.559 BP (US$ 124,130,802.19), ratio
    100.00%; OtterSec Verified. Third consecutive
    identical reading (rounds 25, 33, 43).
196. Kraken (2026). Proof of Reserves page, read
    directly 8 December 2026 (19:49 UTC): BTC
    103.2%, ETH 100.7%, SOL 101.7%, XRP 102.7%, ADA
    100.9%, USDC 105%+, USDT 105%+, USDG 103.9% —
    the 30 September 2026 ratio set; snapshot-date
    label not rendered in the text fetch. Margin and
    futures methodology: positive-only margin
    adjustments; futures P&L adjustments effective
    May 2023; review IDs such as PR30SEP24.
197. CryptoKeyhole (2026). "Live Proof of Reserves:
    Binance, OKX, Bybit" and "Crypto Exchange
    Scorecard", readings 16:00–18:00 UTC 8 December
    2026: Binance US$ 43.4bn at published addresses
    (304,002 BTC, 3.29M ETH); node sees 44% of
    stated BTC, lists from 4 Nov 2026; OKX
    US$ 20.1bn (181,925 BTC), node sees 112% of
    stated 162,592 BTC; OKX newest list 31 Oct 2026.
198. QuantOtter (2026). "After the heist, The Block
    measures market fallout", 2 December 2026: The
    Block's 30 November paid study — US$ 4.65bn
    withdrawals vs ~US$ 1bn deposits in the first
    9.5 hours after reopening; Talos ~US$ 6.1bn net
    outflows by 5 November (~92% of measured);
    CoinGlass derivatives share 51.2% vs 51.3%
    before; paid-study figures not independently
    verified.
199. Crypto Economy (2026). "OKX: licences, proof of
    reserves and track record", last verified
    7 December 2026: latest report still 1 November
    2026 (49th); 50th not published.
200. AlgoSys (2026). "Proof of Reserves: Merkle
    Trees, Attestations and Limits", 5 December 2026
    — tracker table: Bitget 13 Nov 2026, 34,343 BTC
    self-reported vs 32,827 tracked (95.6%); Kraken
    proof-of-reserves snapshot 30 September 2026;
    Bybit report #43, 1 December 2026.
201. KCEX Blog (2026). "Binance Proof of Reserves
    After the Hack: What 95% Replenishment and a ZK
    Proof Actually Establish" — Binance 2 November
    2026 update: ~95% replenishment; ZK proof
    complete for the 31 October 2026 00:00 UTC
    snapshot, ten tokens (BTC, ETH, USDT, BNB, SOL,
    USDC, XRP, USD1, RLUSD, ZEC); next snapshot
    planned 4 November.
202. Webthreepedia (2026). "[COMPARATIVE ANALYSIS]
    Exchange Proof-of-Reserves: 22B Tracked,
    Standards Missing" — CoinMarketCap ~US$ 221.9bn
    of proof of reserves tracked, August 2026,
    Binance 68%; Crypto.com last report December
    2022, flagged by Galaxy Research's Alex Thorn
    29 November 2026; Kraken quarterly, last
    displayed snapshot June 30, 2026 (superseded
    this round by the live page).
203. CryptoQuant, via BlockBeats (2026). "BTC and ETH
    reserves on trading platforms show 'hot-cold
    imbalance'", 30 November 2026: as of 4 November
    2026, ~92.8% of exchange BTC and ~94.2% of ETH
    in cold wallets; hot-wallet exposure 230,000 BTC
    and 851,000 ETH; Upbit 77,000 BTC hot (40% of
    193,000); OKX ETH hot share 19.1% (~228,000).

## Bibliography — additions, research round 46 (8 Dec 2026)

204. GitHub API, leanprover/lean4, `releases/latest`
    and `releases?per_page=6`, read directly 8
    December 2026: latest stable still v4.36.0
    (published 2026-11-16T15:45:27Z, prerelease
    false); v4.37.0-rc2 published
    2026-12-02T16:48:34Z (prerelease true); no
    stable 4.37.0.
205. BankProof (2026). Satisfiability witness for
    `HashAssumptions`, research artifact
    `docs/research/2026-12-08-round-46-witness.lean`:
    triangular numbers by recursion, Cantor-style
    pairing, tag 0/1 domain separation; compiled
    under Lean 4.15.0, 4.36.0 and 4.37.0-rc2, exit
    0, `#print axioms` reports no axioms for
    `hashAssumptions_satisfiable`, `pair_inj`,
    `tri_mono`, `add_left_cancel'`,
    `add_right_cancel'`.
206. Horvath, O. (2026). Lean Transparency Log, live
    site ltl.zkdefi.org, read directly 8 December
    2026 (crawled 22:46 UTC): 19 leaves, tree size
    19, log id `205e4c389cb143e0…`; paper v0.15,
    August 2026, 25 pages, DOI
    10.5281/zenodo.22057482; leaf 18
    `fips205-slhdsa-verified` 11/11 certificates;
    `ltl-accumulator-verified` 61/61; RFC 9162 war
    story confirmed (3,867 wrong acceptances /
    73,573 adversarial cases).
207. Alpöge, L. (2026). X post, 7 December 2026: abc
    over number fields, effective Roth, effective
    Mordell, Vojta, effective Zilber-Pink, absolute
    shtuki, new proof of ERH/Artin/Dedekind —
    statements only. Secondary coverage, accessed
    8 December 2026: explainx.ai; dev.to; forklog.com;
    digialps.com; vwulf.github.io (Lean and AI
    Formalization, updated 7 December 2026): 41 Lean
    files, 7,424 lines, proofs as `sorry`, key
    definition withheld, proofs promised "out soon".
208. de Moura, L. (2026). "Lean Now Ships with
    Verified Kernels", 15 October 2026,
    leodemoura.github.io: Lean ships four additional
    kernels (nanoda, lean4lean, con-leche, con-ron);
    verification of lean4lean expected "in the next
    few months".
209. Riemann Hypothesis Lean verification, secondary
    coverage, December 2026: htx.co.si / longbridge.com
    (joint Lean–Mathlib statement 21 November 2026;
    four checkers; nanoda 27m42s; con-leche 3m15s for
    1.468 million declarations); AI Research Center
    (2026), "Checked before it was read": seven
    false-proof routes against the official kernel,
    July–August 2026.
210. DeepMind Formal Papers, recounts December 2026
    (secondary coverage): FourWeekMBA, 6 December
    2026, 25,031 works (down 2,909 from 27,940 on
    5 December); joho-todai.com, 6 December 2026,
    24,504 works at 00:16 UTC, with category split
    (18,152 notes on differences in statements;
    5,076 standard Lean axioms only; 1,256 notes on
    formalization; 20 cited theorem as axiom);
    vibemathlab.com, updated 8 December 2026,
    ~270M lines of Lean (Lichtman count, 8 December
    01:40 Pacific); i10X, 5 December 2026, 1,109
    papers with a refuted-results section.
211. Neighbour projects, checked 8 December 2026:
    pacioli (agpalindrome/pacioli), GitHub API, last
    commit 2026-08-20T03:12:22Z (#53, vale prose
    gate); btc-verified (ProofOfKeags/btc-verified),
    GitHub API, last commit 2026-11-16T18:51:19Z
    (PR #256 merge); bookspec (swait s),
    git.swaits.com/swaits/bookspec front page read
    directly 8 December 2026: laws 1–39, `Audit.lean`
    axiom discipline unchanged (commit log not
    visible from the front page).
212. GitHub, ScorpionCodeBr/bank-proof, Issue #1:
    comments (`issue_read`, `get_comments`) → `[]`;
    pull requests (`list_pull_requests`, state all)
    → `[]`. Zero comments, zero PRs, ~44 h after
    publication (2026-12-07T02:58:32Z), checked
    8 December 2026.

## Bibliography — additions, research round 53 (9 Dec 2026)

223. Binance (2026). Proof of Reserves page, read
    directly live 9 December 2026, 02:48
    America/Sao_Paulo (browser task
    9171cd4e-3fe2-5889-a71f-824e01c2b44b): still Audit
    Time 01/12/26 00:00:00 UTC, BTC block height
    978255, zk-SNARKs, Merkle Root Hash
    03ccd8acf1d5bdbf6c41a21c8e9ed514f30132e8cf106e34f19c274a56732f9d;
    audit-time selector lists 01/12/26, 12/11/26
    (975493), 04/11/26 (974457); ratios BTC 100.15%,
    ETH 100.58%, USDT 102.80%, USDC 100.16%, BNB
    100.23%, SOL 106.04%; BTC split Exchange Balance
    668,693.219 + Third-Party Custody 7,245.585. No
    post-migration refresh.
224. Backpack Exchange (2026). Reserves page, read
    directly live 9 December 2026, 02:48
    America/Sao_Paulo: snapshot Dec 9, 2026, total
    ratio 100.45%, customer US$ 396,889,106.89,
    Backpack US$ 398,692,600.32; USD 38.16%, BP
    31.88%, BTC 13.48%, Other 16.48%.
225. CryptoKeyhole (2026). Live Proof of Reserves,
    read 9 December 2026, 05:00 UTC: Binance
    US$ 43.6bn, 302,820 BTC, lists 4 Nov (BTC/ETH/
    stablecoins) and 7 Nov (LTC/DOGE/BCH), 44% of
    685,732 BTC stated; OKX US$ 20.2bn, 181,526 BTC,
    latest list 31 Oct 2026, 112% of 162,592 BTC
    stated; Binance statement/list reading stopped
    after 7 Nov 2026 at the endpoint's request;
    ~455,000 ETH third-party-labelled wallet removed
    from the set after 12 Nov; covered-exchange BTC
    973,246 (9 Dec 2025) → 777,077 (9 Dec 2026),
    peak 1,140,256 BTC on 5 Dec 2026.
226. Crypto Economy (2026). OKX: licences, proof of
    reserves and track record — last verified
    7 December 2026: latest report 1 November 2026
    (49th).
227. AutoSignal (2026). OKX reserves: US$ 25.48bn
    total assets on-chain, 9 Dec 2026, 03:28 UTC;
    Bybit reserves: US$ 11.73bn, 9 Dec 2026, 03:29
    UTC. Assets only; not proof of reserves.
228. CryptoNews (1 December 2026). "Bybit
    Proof-of-Reserves Report Omits Ethena USDe as
    User Bitcoin Holdings Rise 13.56%" (via
    bsc.news): snapshot 24 November 2026; user BTC
    ~65,200 (+13.56% from 57,373 on 27 Oct), ETH
    584,100 (+4.56%), USDT ~3.239bn (−2.15%); USDe
    omitted.
229. rsvision (2026). "Bybit proof of reserves omits
    USDe as BTC balances rise": previous disclosure
    ~549m USDe in customer balances; Hacken
    verification covered 50 assets and found USDe
    reserves exceeding customer balances on
    27 Oct 2026.
230. CryptoNews (6 December 2026). "OKX Plans
    Custody Changes After AI Cryptography Warning"
    (via The Defiant, 6 Dec 2026): Star Xu,
    5 December 2026 — deep cold storage at
    never-exposed-key addresses; hot/warm spread,
    ~US$ 10m per wallet/key as example; ML-DSA /
    ML-KEM (NIST, August 2024); US$ 10m+ industry
    fund.
231. Coindaro (2026). "River bitcoin custody move:
    32,231 BTC, OKX to follow": River moved
    32,231.62 BTC on 5 December 2026 to 9 new
    addresses, block 978,897; announced 4 December;
    updated proof-of-reserves page at
    river.com/reserves.
232. Banco Central do Brasil (2026). Instrução
    Normativa BCB nº 713, de 27 de fevereiro de 2026
    — DOU 3 March 2026, Seção 1, Nº 41 (text read
    via CGU knowledge base): art. 3 (doc 5710
    monthly, last day of month 23h59 Brasília,
    5 business days), art. 4 (doc 5711 daily 23h59,
    3 business days); layouts at
    bcb.gov.br/estabilidadefinanceira/leiautedocumentoscrd.
233. Banco Central do Brasil (2026). Documento 5710
    — Instruções de Preenchimento (Desig), first
    publication 27/02/2026: monthly proof of
    reserves and staking; price reference 23h59
    Brasília; two data blocks (positions, staking);
    IN BCB 693/2025 referenced.
234. Blue Consult (2026). "Supervisão do BC a partir
    de 2027: o que a SPSAV vai reportar": IN BCB 713
    mechanics (docs 5710/5711, Unicad registration,
    XML via STA); Resolução BCB 589 removes
    periodicities from the text of Res. 520 from
    01/01/2027.
235. Blue Consult (2026). "Dezembro da mesa: o
    fechamento do primeiro ano sob a regra nova":
    docs 5710/5711 per IN BCB 713 (layouts checked
    15 Oct 2026); travel rule stage I ends
    02/02/2027.
236. Binance (5 December 2026). "Advancing Security
    Together: Binance's Initial Post-Quantum Actions
    and Industry Support Plan" — via Dexsheet and
    Cointelegraph summaries: "Once the adjustments
    are complete, we will update our Proof of
    Reserves so that users can verify the backing of
    their assets."
237. Odaily (7 December 2026). "Bitget Releases 49th
    Reserve Proof, Asset Coverage Expands to 47
    Categories with 124% Total Reserve Ratio": BTC/
    ETH/USDC reserves +11.6%/+7.0%/+45.9% vs previous
    period.
238. Kraken (2026). Proof of Reserves page, read by
    text fetch 9 December 2026, 05:37 UTC: same ratio
    set as 8 December (BTC 103.2%, ETH 100.7%, SOL
    101.7%, XRP 102.7%, ADA 100.9%, USDC/USDT 105%+,
    USDG 103.9%); "Snapshot date" label still renders
    with no date value.

## Bibliography — additions, research round 56 (9 Dec 2026)

239. Horvath, O. (2026). "Accountable Distribution
    of Machine-Checked Correctness Evidence",
    v0.15, August 2026, 25 pp., Zenodo DOI
    10.5281/zenodo.22057482, CC BY 4.0. Record
    verified 9 December 2026 (published 22 August
    2026; file `ltl-paper-v0.15.pdf`, 224.0 kB,
    md5 b372651799f68a037b28a722d75f51e6); full
    text read via the record preview 9 December
    2026 (body by page jumps; appendices D–E
    partially examined). Definitions 1–2,
    Theorems 2, 6–8, Lemma 5, Propositions 1–2,
    Corollary 1; Table 3 mechanisation coverage
    (inclusion 61, consistency 6, scheme-level
    games 0, SLH-DSA 11); log state 15 August
    2026: 19 leaves, root `7ee23940…`, 12
    retained heads; differential-testing catch
    (3,867 divergences / 73,573 tied-size
    boundary cases; missing sn = 0, RFC 9162
    §2.1.4.2 step 7).
240. Carneiro, M. (2026). "Lean4Lean: Verifying a
    Typechecker for Lean, in Lean", 31st
    International Conference on Types for Proofs
    and Programs (TYPES 2025), LIPIcs vol. 384,
    pp. 2:1–2:23, Schloss Dagstuhl, DOI
    10.4230/LIPIcs.TYPES.2025.2. First complete
    typechecker for Lean 4 other than the C++
    reference implementation; 20–50% slower;
    usable to verify all of Mathlib; one
    soundness bug found and fixed through the
    verification work.
241. Sutherland, A. (MIT), Riemann Hypothesis Lean
    verification page, math.mit.edu/~drew/grh/,
    updated 21 November 2026: lean4lean
    (`67f63b0c`, built with Lean v4.33.1) accepts
    all 175,187 modules of the export; 175,182
    with default settings, five hitting the
    default step limit on `decide +kernel`
    computations.
242. GitHub API, leanprover/lean4, `releases/latest`
    and `releases?per_page=5`, read directly 9
    December 2026: latest stable still v4.36.0
    (published 2026-11-16T15:45:27Z, prerelease
    false); v4.37.0-rc2 published
    2026-12-02T16:48:34Z (prerelease true); no
    stable 4.37.0. GitHub API path
    `leanprover/lean4lean` returns 404 as of
    9 December 2026.
243. bookspec (swait s), `spec/laws.md`, read
    directly through the Gitea API 9 December
    2026: 47 rows, laws 1–47 (was 1–39; the
    front page text "(1 – 39)" is stale); new
    laws 40–47 (rounding, FX at transaction-date
    rate, largest-remainder splits, equal-months
    schedules, percentages, net pay, aging
    buckets, law 47 "a write is one transaction,
    exactly once"); latest commit
    2026-11-21T10:54:38-07:00, `5127b5b9b110`,
    merge of law 47.
244. Neighbour projects, checked 9 December 2026:
    pacioli (agpalindrome/pacioli), GitHub API,
    last commit 2026-08-20T03:12:22Z (#53);
    btc-verified (ProofOfKeags/btc-verified),
    GitHub API, last commit 2026-11-16T18:51:19Z
    (PR #256 merge); Rand Protocol (2026), "A
    proof of liabilities",
    randprotocol.org/docs/proof-of-liabilities/,
    re-read in full 9 December 2026, unchanged
    since round 36 (last verified 30 September
    2026, fullnode `48dc04b`, chain 18); Lean
    Transparency Log, live site ltl.zkdefi.org,
    read 9 December 2026: 19 leaves, tree size
    19, v0.15, unchanged.
245. GitHub, ScorpionCodeBr/bank-proof, Issue #1:
    API read 9 December 2026 — comments 0, pull
    requests (state all) 0, ~54 h after
    publication (created 2026-12-07T02:58:32Z).
246. Alpöge, L. (2026), abc claim, secondary
    coverage 9 December 2026: explainx.ai
    (claim vs verified, 8 December 2026);
    neoteo.com (Waterloo file-by-file
    examination, Rubinstein overview: 41 files
    read, not compiled; 3 on zeta/L-functions,
    38 on Diophantine geometry; absolute shtuka
    has no file); asiadaily.org; emergent.sh;
    peakmath.org (Artin holomorphy, Skolem
    decidability, resolution of singularities in
    characteristic p); en.wikipedia.org/wiki/
    Skolem_problem. No proofs released as of
    9 December 2026.
247. Palomar registry (palomar-registry.org),
    entry PALOMAR-2026-12-03-000050 v1,
    registered 3 December 2026 (secondary
    coverage, search result 9 December 2026):
    SPLAT, mechanically verified; exported proof
    checked by Lean's kernel and by the
    independent kernels nanoda and con-ron;
    Lean v4.36.0; comparator run.
248. DeepMind Formal Papers — no new count this
    round; last values 25,031 works (6 December
    2026) and ~270M lines (8 December 2026),
    secondary coverage, not re-counted.

## Bibliography — additions, research round 63 (9 Dec 2026)

258. Binance (2026). Proof of Reserves page, read
    live 9 December 2026, 12:38 America/Sao_Paulo
    (browser task 9c917b54-4128-5e40-8776-adc4fe948c4f):
    still Audit Time 01/12/26 00:00:00 UTC, BTC block
    height 978255, same Merkle root hash
    03ccd8acf1…32f9d; BTC ratio 100.11% (was 100.15%
    at 02:48 the same day), on-chain wallet balance
    675,638.804 (was 675,938.804), Exchange Balance
    668,393.219 (was 668,693.219), Third-Party Custody
    7,245.585 and net account balances 674,902.034
    unchanged; ETH 100.58%, USDT 102.80%, USDC
    100.16%, BNB 100.23%, SOL 106.04%; selector lists
    monthly snapshots back to 22/11/22 plus the
    off-cycle 12/11/26 and 04/11/26.
259. CoinCentral (2026). "Bybit Reserve Report
    Reveals 9.11% ETH Rise and a $231M USDT Decline"
    — 43rd report, snapshot 1 December 2026: USDe
    about 737 million tokens (+34.39% vs 27 October),
    BTC about 66,800 (+2.47% vs 24 November), ETH
    +9.11%, USDT down about US$ 231m; USDe returned
    after its absence from the previous report (Wu
    Blockchain).
260. CryptoNews (1 December 2026). "Bybit Proof-of-
    Reserves Report Omits Ethena USDe as User Bitcoin
    Holdings Rise 13.56%" — the 24 November snapshot
    report was the 42nd (not #43 as §9.5.14 said):
    BTC about 65,200, ETH 584,100, USDT about
    3.239 billion; USDe omitted with no explanation.
261. CryptoKeyhole (2026). "Live Proof of Reserves",
    read 9 December 2026, 14:00 UTC: Binance
    US$ 44.8bn at published addresses (301,950 BTC,
    3.31M ETH, US$ 23.8bn stablecoins), lists still
    04/11 and 07/11; OKX US$ 20.6bn, latest file
    31 October 2026 (12,916 addresses), 181,461 BTC
    seen vs 162,592 BTC stated; OKX ether seen 1.15M
    vs 1.87M stated (stated covers all networks and
    staked coins).
262. Crypto Economy (2026). "OKX: licences, proof of
    reserves and track record", last verified
    7 December 2026: latest report still
    1 November 2026.
263. Backcom.io (2026). "OKX Proof Of Reserves: BTC
    108%, ETH 101%, USDT 106%" — reading of the OKX
    detail page, 1 November 2026 report: BTC 108%
    (account assets 156,609; wallet assets 169,755),
    ETH 101%, USDT 106%, USDC 100%; headline
    US$ 33.87bn across 21 assets. Recorded
    discrepancy, not reconciled: CryptoKeyhole's
    "OKX says it holds" is 162,592 BTC for the same
    report. (Resolved in round 73, entry 292: the
    detail page decomposes wallet assets into
    Exchange 162,592 + third-party custody 7,163 =
    169,755; the two figures never contradicted
    each other.)
264. CoinInsider (2026). "River Moves 32,231 Bitcoin
    in Custody Security Upgrade" — new proof of
    reserves: 33,114.43 BTC in assets vs 32,918.09
    BTC in customer liabilities, about 100.6%, as of
    15:29 UTC 5 December 2026; nine new SegWit
    addresses matched against the published
    proof-of-reserves page.
265. TradingView / Crypto Briefing (5 December 2026).
    "River moves 32,231 Bitcoin into a new in-house
    custody system" — single transaction 4–5
    December 2026; about 20,000 BTC to one address
    and about 10,000 BTC to another; system took a
    year to build; second reserve-address change in
    2026 (first in August); new PoR promised shortly.
266. CoinCourier (2026). "River Completes 32,231 BTC
    Custody Migration" — Binance Research, 10
    November 2026: about 7.12 million BTC, 35.4% of
    issued supply, had exposed public keys.
267. Bitget (7 December 2026). "Bitget Reports 124%
    Reserve Ratio in Latest PoR" (press release) —
    49th report, snapshot 13 November 2026 (UTC+8):
    47 asset categories (4 at start in December
    2022, 19 in September 2026), overall ratio 124%;
    BTC 127% (34,343.04 BTC held), ETH 103%
    (230,462.75 ETH), USDT 114% (861,904,718.19),
    USDC 119% (220,205,409.53); new categories
    include BGBTC, rMSTR and PAXG.
268. Kraken (2026). Proof of Reserves page, read
    live 9 December 2026, 12:38 America/Sao_Paulo
    (same browser task as 258): "Snapshot date" now
    renders "September 30, 2026", with a "Select
    audit" selector; ratios unchanged (BTC 103.2%,
    ETH 100.7%, SOL 101.7%, XRP 102.7%, ADA 100.9%,
    USDC/USDT 105%+, USDG 103.9%), each with an
    asterisk and a footnote about material changes.
269. Backpack Exchange (2026). Reserves page, read
    live 9 December 2026, 12:38 America/Sao_Paulo
    (same browser task): snapshot Dec 9, 2026, total
    ratio 100.45%, customer US$ 396,889,106.89,
    Backpack US$ 398,692,600.32, breakdown USD
    38.16%, BP 31.88%, BTC 13.48%, Other 16.48% —
    identical to the 02:48 read the same day.
270. Blue Consult (2026). "Supervisão do BC a partir
    de 2027: o que a SPSAV vai reportar" — no new
    normative instruction under art. 90-B found;
    conservative reading: keep the current 5710/5711
    routine until the Banco Central publishes the new
    rule; Res. BCB 589 art. 2, II, from 1 January 2027.
271. Matera (2026). "Como iniciar uma operação de
    ativos virtuais pronta para operar em padrão
    'nível banco'" — all SPSAVs in the S4 prudential
    segment from 1 January 2027 (Resolução BCB 580);
    IN BCB 713 mechanics (5711 daily, 5710 monthly).
272. TopAML (2026). "FSRA Reviews Binance Governance
    After $6.3B Hack" — Abu Dhabi's Financial
    Services Regulatory Authority examining Binance's
    governance, outsourcing and wallet setup 39 days
    after the 29 October 2026 hack; attackers
    compromised two engineers' computers through a
    fake job interview and malware hidden in an ad.
273. BitRss (1 December 2026). "Binance says it
    covered assets hit by breach and publishes
    reserve snapshot" — the "new snapshot" in the
    3 December headlines is the 12 November snapshot
    (198 tokens, announced 12 November 2026), not a
    post-migration refresh.
274. Coinyara (2026). "Is Binance safe after the
    October 2026 hack?" (checked 5 December 2026) —
    SAFU change of 28 November 2026: 7,500 BTC out
    to treasury, 500 million USDC in; fund size after
    the change not public; plan to refill to about
    US$ 1bn; about US$ 2.85bn of stolen assets frozen
    or intercepted by 3 November.

## Bibliography — additions, research round 66 (9 Dec 2026)

275. Geiger, L. (2026). "Forensic Architecture,
    Kernel Type-Checking Audit, and the 12 + j
    Ackermann Induction Ladder of Alpöge's 41 Lean
    Statements", Zenodo, published 8 December 2026,
    CC BY 4.0, concept DOI 10.5281/zenodo.24977938
    (this version DOI 10.5281/zenodo.24983273; files
    `alpoge_41_lean_forensics_de.pdf` /
    `alpoge_41_lean_forensics_en.pdf`). Record
    verified via the Zenodo API 9 December 2026
    (created 2026-12-08T18:03:38Z, modified
    2026-12-09T01:54:34Z). Elaboration findings as
    reported in the paper's abstract (search result,
    OpenAlex W7248841641): all 41 files elaborate
    cleanly, exit 0, in 130.024 s under Lean v4.36.0
    + Mathlib4 (`fc4f59e5`); 1,016 `def`, 53 `abbrev`,
    49 `structure`, 47 instance-level registrations;
    uniform axiom footprint [propext, sorryAx,
    Classical.choice, Quot.sound]; zero custom axioms.
    Archive `statements_only.tar.gz`, 69,913 bytes,
    SHA-256
    8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796.
    The paper itself was not opened this round.
276. Horvath, O. (2026) — entry 239, continued.
    Appendices D–E read in full 9 December 2026 via
    the live browser (browser task
    398638a0-b70d-5bd9-b0b6-de7d7870807e): Appendix D,
    "Four Ed25519 verification tiers" (p. 24), four
    tiers T1–T4 (`verify_accepts_iff`,
    `verify_accepts_iff_point`,
    `verify_accepts_iff_point_eq`,
    `verify_accepts_iff_decompress`); Appendix E,
    "SLH-DSA verification certificates and their
    cones" (pp. 24–25), eleven certificates over the
    extracted SLH-DSA-SHA2-128s verify path (leaf 18)
    — ten loop theorems plus `slh_verify_128s_accepts_iff`
    — with five uninterpreted hash oracles (`h_msg`,
    `f`, `h`, `t_l`, `t_len`). The paper is now read
    in full.
277. Palomar registry (2026). Entries registered
    9 December 2026, via search results 9 December
    2026: PALOMAR-2026-12-09-000021 (proof of
    arXiv:2501.03234 Conjecture 4.4, Theta Arithmetic
    Sum Growth) and PALOMAR-2026-12-09-000003
    (Erdős Problem #264, irrationality sequence
    2^(2^n)); further entries registered 8 and
    7 December 2026. Each entry records the Lean
    version, proof and statement checksums, and
    verification by Lean's kernel plus the independent
    kernels con-ron and nanoda.

## Bibliography — additions, research round 73 (9 Dec 2026)

289. Binance (2026). Proof of Reserves page, read
    live 9 December 2026, 21:37–21:39
    America/Sao_Paulo (browser task
    ec6b8da3-f108-566e-9dcb-1c3ee89d28b8): still
    Audit Time 01/12/26 00:00:00 UTC, BTC block
    height 978255, zk-SNARKs, same Merkle root hash
    03ccd8acf1…32f9d; BTC ratio 100.11%, on-chain
    wallet balance 675,638.804, Exchange Balance
    668,393.219, Third-Party Custody 7,245.585, net
    account balances 674,902.034 — identical to the
    12:38 read the same day; ETH 100.58% (net
    3,684,880.611; on-chain 3,706,200.645; exchange
    3,662,736.96; custody 43,463.685), USDT 102.80%
    (net 24,995,821,758.445; on-chain
    25,694,756,277.924; exchange 25,418,822,509.695;
    custody 275,933,768.229), USDC 100.16% (net
    5,681,532,466.812; on-chain 5,690,443,720.591;
    exchange 5,656,151,726.117; custody
    34,291,994.474), BNB 100.23% (net 43,039,854.113;
    on-chain 43,139,629.51; exchange 42,634,649.604;
    custody 504,979.906), SOL 106.04% (net
    24,405,595.18; on-chain 25,879,832.164; exchange
    25,743,305.839; custody 136,526.325); selector
    latest 01/12/26, no December date after 1
    December.
290. Kraken (2026). Proof of Reserves page, read
    live 9 December 2026, 21:37–21:39
    America/Sao_Paulo (same browser task as 289):
    Snapshot date September 30, 2026; "Select audit"
    selector lists quarterly audits back to
    31 December 2022; ratios unchanged (BTC 103.2%,
    ETH 100.7%, SOL 101.7%, XRP 102.7%, ADA 100.9%,
    USDC/USDT 105%+, USDG 103.9%).
291. Backpack Exchange (2026). Reserves page, read
    live 9 December 2026, 21:37–21:39
    America/Sao_Paulo (same browser task as 289):
    snapshot Dec 9, 2026, total ratio 100.45%,
    customer US$ 396,889,106.89, Backpack
    US$ 398,692,600.32, breakdown USD 38.16%, BP
    31.88%, BTC 13.48%, Other 16.48% — identical to
    the 12:38 read the same day; Next button
    disabled.
292. OKX (2026). Proof of Reserves page, read live
    9 December 2026, 21:37–21:39 America/Sao_Paulo
    (same browser task as 289): 49th report,
    verification date 1 November 2026, 12:00 AM
    (UTC+8), headline US$ 33.87bn across 21 assets;
    BTC 108% (account assets 156,609; wallet assets
    169,755 = Exchange 162,592 + third-party
    custody 7,163), ETH 101% (1,916,904; 1,926,698
    = 1,872,214 + 54,484), USDT 106%
    (7,955,760,726; 8,466,968,379 = 8,265,265,024 +
    201,703,355), USDC 100% (1,849,091,337;
    1,849,385,837 = 1,557,309,806 + 292,076,031).
    Reconciles the round-63 discrepancy (entry 263).
293. CryptoKeyhole (2026). "Live Proof of Reserves",
    read 9 December 2026, 22:00 UTC: Binance
    US$ 44.6bn at published addresses (296,349 BTC,
    3.30M ETH, US$ 23.8bn stablecoins), lists still
    04/11 and 07/11; OKX US$ 20.7bn (180,248 BTC
    seen vs 162,592 stated; 1.15M ETH vs 1.87M
    stated), latest lists 31 October 2026 (12,916
    BTC addresses).
294. CryptoKeyhole (2026). "How Much Bitcoin Does
    OKX Hold?", read 9 December 2026: per-file table
    — 31 October 2026 file states 162,592 BTC, node
    read that day 162,546 BTC (100%); across ten
    files, node readings 99.7–100.8% of stated;
    latest day 9 December 2026: 180,278 BTC seen.
295. Odaily (7 December 2026). "Five asset reserve
    ratios all exceed 100%, Binance updates December
    Proof of Reserves" — Binance's official
    Chinese-language account: latest December PoR
    updated; BNB 100.23%, BTC 100.15%, ETH 100.58%,
    USDT 102.80%, USDC 100.16%; reserves always
    above 1:1; report updated monthly.
296. CryptoNews (8 December 2026). "Binance Updates
    Reserve Data, Showing Decline in BTC While [ETH
    and USDT rise]" — Wu Blockchain: December 1
    snapshot, user BTC -1.89% to about 674,900 BTC
    (-13,010); ETH +5.83% to 3.68 million (+202,900);
    USDT +2.87% to about 25 billion; BNB +0.21% to
    about 43.04 million.
297. ad-hoc-news (7 December 2026). "BNB price:
    Binance publishes December reserve proof" —
    assessment 1 December 2026, 00:00 UTC, block
    978255, zk-SNARKs; BNB net 43,039,854.113,
    on-chain 43,139,629.51, exchange 42,634,649.604,
    custody 504,979.906, 100.23%; full ratio list:
    BTC 100.15%, ETH 100.58%, USDT 102.80%, SOL
    106.04%, USDC 100.16%, WBETH 121.74%, XRP
    100.33%, USD1 105.20%.
298. TyrianTrade (3 December 2026). "Binance
    Completes 100% Coverage of User Assets Affected
    by $6.3B Hack, Releases New Proof of Reserves
    Snapshot..." — 100% coverage of hack-affected
    user assets completed; more than US$ 6.34bn
    reserved across corporate treasury, SAFU and the
    futures insurance fund; about US$ 3bn frozen
    on-chain with law enforcement and stablecoin
    issuers.
299. mempoolbrief (2026). "Bybit's 43rd Reserve
    Snapshot: BTC, ETH Up, USDT Down" — November 24
    table carried over October 27 USDe data
    unchanged, so December 1 vs October 27 is the
    only meaningful USDe comparison; no USDe data
    point exists for the 24 November–1 December
    week; 44th snapshot awaited.
300. CoinMarketCap (2026). Community article
    republishing crypto.news, "Bybit omits USDe data
    from latest proof-of-reserves report, user
    Bitcoin holdings rise 13.56%" — Hacken's October
    verification, published 2 November, covered 50
    cryptocurrencies including USDe; USDe collateral
    ratio above 100% at the 27 October snapshot;
    USDe about 549 million tokens at 27 October,
    about 516 million in September (+62.41%).
301. ForkLog (2026). "Bitcoin's quantum transition:
    reserves and BIPs 360 and 361" — Binance
    6 December: 340,525.76 BTC in eight transactions
    to eight of ten published destination addresses,
    snapshot at block 979,310; River 5 December:
    32,231.62 BTC, one transaction, block 978,897,
    all nine addresses match River's published
    reserve addresses; 21Shares: at least 7.07
    million BTC with exposed public keys on
    3 December, 6.89 million on 6 December; key
    exposure 34.2% of supply.
302. DC Forecasts (2026). "River Bitcoin Vault
    Splits 32,231 BTC Into 9 New Addresses" —
    transfer settled block 978,897 at 15:26 UTC;
    20 inputs from the old cold wallet; 0.0001 BTC
    test deposits to each new address on 3 December;
    old cold address held about 32,000–34,000 BTC
    from August until emptied 5 December; 32,231.62
    BTC is 97.3% of the 33,114.43 BTC in assets;
    technical details promised "next week".
303. The Token Press (6 December 2026). "River Moves
    32,231 BTC Into New Cold Storage" — River's
    documentation: no proof-of-control transactions
    for the exact cold-storage addresses, because
    that would reveal the public keys; anonymised
    liability list for client inclusion checks;
    figures described as a point-in-time proof.
304. bitcoinversus.tech (5 December 2026). "River
    Completes Bitcoin Cold-Wallet Migration and
    Reserve Report" — assets 33,114.42787002 BTC,
    liabilities 32,918.08845689 BTC, surplus
    196.33941313 BTC, coverage about 100.5965%.
305. Crypto Economy (2026). "OKX: licences, proof of
    reserves and track record", last verified
    9 December 2026: latest report still 1 November
    2026 (49th). (Entry 262 continued — the
    verification date moves from 7 to 9 December.)
306. Blue Consult (2026). "Dezembro da mesa: o
    fechamento do primeiro ano sob a regra nova" —
    travel-rule stage I due 2 February 2027
    (Resolução BCB 520, art. 89); DeCripto monthly
    deadline 31 December 2026 and annual delivery
    29 January 2027; 1 January 2027 rewrite of the
    data-submission regime (Resolução BCB 589,
    art. 2, II).
307. Agência LAF (2026). "Ativos virtuais: controle
    de contrapartes autorizadas pelo BC" —
    Resolução BCB 589 altered art. 91, operational
    lock on unauthorised counterparties in force
    since 6 November 2026; arts. 90-A and 90-B added
    for the temporal reach of information duties and
    the regulation of submission form.
308. AutoSignal (2026). OKX reserves page, updated
    9 December 2026, 21:30 UTC: US$ 26.39bn
    on-chain, US$ 24.77bn excluding OKB (US$ 1.61bn);
    net outflow US$ 28.87M in 24 hours; +US$ 3.95bn
    over the last year excluding price moves.
    (Checked; tracker-divergence note in §9.5.16.)
309. DefiLlama (2026). OKX CEX reserves:
    US$ 22.893bn as of 5 December 2026 (UTC);
    US$ 23.378bn as of 6 December 2026. (Checked;
    tracker-divergence note in §9.5.16.)
310. Crypto Economy (2026). "Bitget: licences, proof
    of reserves and track record", last verified
    9 December 2026: latest report still 12 November
    2026 (49th; snapshot 13 November UTC+8).

## Bibliography — additions, research round 76 (10 Dec 2026)

311. Prizmic, M. V. (2026). "Consequences of Alpöge's
    announced statements, with Lean derivations: from
    Fermat–Catalan and Pillai to Artin's primitive root
    conjecture and Serre's uniformity question",
    Zenodo, published 9 December 2026, DOI
    10.5281/zenodo.24985078 (record verified via the
    Zenodo API 10 December 2026: created
    2026-12-08T19:29:02Z, modified 2026-12-09T14:28:49Z;
    file `alpoge_diophantine_lean.pdf`, 491,232 bytes).
    Ten consequences derived in Lean 4 with Mathlib
    from Alpöge's statements exactly as released;
    Lean files with no `sorry`, axioms propext,
    Classical.choice, Quot.sound, Lean v4.33.1,
    Mathlib 0df444a3 — as reported in the paper's
    abstract (OpenAlex W7248862141). The paper itself
    was not opened this round. Companion catalogue:
    amosturchet.github.io/0812-consequences.
312. Palomar registry (2026). Entries registered
    9 December 2026, via search results 10 December
    2026: PALOMAR-2026-12-09-000065 (proof of Ben
    Green's Open Problem 55, diagonal Gowers-type
    inverse theorem, formalising Nevil Wrigley's proof
    — arXiv:2611.00905v1); PALOMAR-2026-12-09-000047
    (the hypergraph removal lemma, following Tao's
    proof, density bound given by the Ackermann
    function); PALOMAR-2026-12-09-000032
    (dimension-uniform same-set counting for the
    Gaussian law of BKLM Conjecture 6.1,
    arXiv:2608.17365 §6); PALOMAR-2026-12-09-000001
    (certified upper bound 0.380855628332898537 for
    Erdős's Minimum Overlap Problem, Erdős Problem
    #36, Lean 4.36.0 / Mathlib). No entries registered
    10 December 2026 found. Also: Erdős Problem 881
    marked research-solved in Formal Conjectures —
    formal-conjectures issue 8954 closed as completed
    by PR 9223 on 4 December 2026, via Palomar entry
    PALOMAR-2026-12-03-000121 (qed.bot coverage).
    Each entry records the Lean version, proof and
    statement checksums, and verification by Lean's
    kernel plus the independent kernels con-ron and
    nanoda.
313. DeepMind Formal Papers — secondary coverage,
    research round 76: some results rest on labelled,
    unproved "megatheorems" used to fill gaps
    (computing.net, ~7 December 2026); about 890
    papers carry a "Refuted" flag (madrobot.blog,
    7 December 2026); 27,922 different papers have
    appeared in the collection in total and about
    2,900 have since been removed, leaving 25,031.
    Counts unchanged: 25,031 works (FourWeekMBA
    recount, 6 December 2026); ~270M lines (Lichtman,
    8 December 2026). Recorded as reported, not
    independently checked.

## Bibliography — additions, research round 84 (10 Dec 2026)

314. Binance (2026). Proof of Reserves page, read
    live 10 December 2026, 11:37 UTC (browser task
    146d05e2-6d77-5c1f-9dd8-6a63759cf859): still
    Audit Time 01/12/26 00:00:00 UTC, BTC block
    height 978255, zk-SNARKs, same Merkle root hash
    03ccd8acf1…32f9d; BTC ratio 100.11%, on-chain
    wallet balance 675,638.804, Exchange Balance
    668,393.219, Third-Party Custody 7,245.585, net
    account balances 674,902.034 — identical to the
    round-63 and round-73 reads; ETH 100.58% (net
    3,684,880.611), USDT 102.80% (net
    24,995,821,758.445), USDC 100.16% (net
    5,681,532,466.812), BNB 100.23% (net
    43,039,854.113), SOL 106.04% (net 24,405,595.18).
    No post-migration refresh — fifth live
    verification.
315. Kraken (2026). Proof of Reserves page, read
    live 10 December 2026, 11:37–11:38 UTC (same
    browser task): snapshot September 30, 2026;
    ratios unchanged (BTC 103.2%, ETH 100.7%, SOL
    101.7%, XRP 102.7%, ADA 100.9%, USDC/USDT 105%+,
    USDG 103.9%). No audit newer than 30/09/2026.
316. OKX (2026). Proof of Reserves page and detail
    page, read live 10 December 2026, 11:37–11:38
    UTC (same browser task): still the 49th report,
    US$ 33.87bn across 21 assets, verification date
    1 November 2026, 12:00 AM (UTC+8); BTC 108%
    (account 156,609; wallet 169,755 = exchange
    162,592 + third-party custody 7,163), ETH 101%
    (1,916,904; 1,926,698), USDT 106%
    (7,955,760,726; 8,466,968,379), USDC 100%
    (1,849,091,337; 1,849,385,837). No 50th report
    — sixth verification.
317. Backpack Exchange (2026). Reserves page, read
    live 10 December 2026, 11:38 UTC (same browser
    task): snapshot Dec 10, 2026; total ratio
    100.57%; customer US$ 403,429,325.03; Backpack
    US$ 405,721,962.27; breakdown USD 35.75%, BP
    33.22%, BTC 14.07%, Other 16.95%; per-asset
    ratios USD 101.28%, BP 100.00%, BTC 100.03%,
    SOL 100.79%, USDT 100.46%, ETH 101.01%;
    "OtterSec Verified" seal. All figures moved
    against the 09/12 read (round 73).
318. Binance Blog (2026). "Separating the Myths
    From the Facts" (Binance Research, Glassnode
    data): 7.12 million BTC, 35.4% of supply, in
    addresses with visible public keys as of 10
    November 2026, against 30.2% six months
    earlier; Bitcoin from US$ 60,000 to an
    intraday low of US$ 40,800 between 1–5
    December 2026 (~32%); 10 Bitcoin developers
    published an initial design on 7 December 2026,
    draft proposals expected by the end of January
    2027; Binance's migration to NIST post-quantum
    standards under way, expected to finish by
    early January 2027; Post-Quantum Support
    Program of at least US$ 10 million; proof of
    reserves to be refreshed after the migration.
319. Coinvote (2026). "Binance Shifts 340,000 BTC
    to Fresh Addresses in Quantum…" (Decrypt,
    citing Galaxy Research): ~340,525.76 BTC moved
    to eight new SegWit addresses; largest single
    source ~248,597 BTC (73%); Galaxy traced the
    coins to nine older cold wallets in Binance's
    31 October proof-of-reserves disclosures;
    Galaxy's count of quantum-exposed bitcoin fell
    3.7% over the week to below 7 million BTC.
320. CryptoKeyhole (2026). "Live Proof of Reserves",
    read 10 December 2026, 07:00 UTC: Binance
    US$ 44.4bn (294,686 BTC, 3.29M ETH, US$ 24.0bn
    stablecoins), lists still 04/11 and 07/11;
    OKX US$ 20.4bn (180,529 BTC, 1.15M ETH, US$
    9.47bn stablecoins), latest list 31/10/2026;
    Bybit US$ 7.91bn (73,969 BTC, 489,640 ETH,
    US$ 3.47bn stablecoins), latest list
    23/09/2026.
321. CryptoKeyhole (2026). "How Much Bitcoin Does
    OKX Hold?", read 10 December 2026: latest day
    180,377 BTC seen (180,462 BTC at 10:00 UTC);
    file-by-file table unchanged — newest file
    31/10/2026 (162,592 BTC declared, node read
    162,546 BTC that day, 100%).
322. AutoSignal (2026). OKX reserves page, updated
    10 December 2026, 11:29 UTC: US$ 25.94bn
    on-chain (US$ 24.36bn excluding OKB); OKX
    ratios cited BTC 108%, ETH 101%, USDT 106%,
    USDC 100% (November 2026 report).
323. DefiLlama (2026). OKX CEX Reserves & Assets:
    US$ 23.378bn as of 6 December 2026; US$
    24.408bn as of 7 December 2026.
324. AutoSignal (2026). Bybit reserves page,
    updated 10 December 2026, 06:35 UTC: US$
    12.05bn on-chain; stablecoins US$ 5.44bn
    (45%); net inflow US$ 125.73m in 24h; on-chain
    assets down 15.7% in 30 days on chains with
    full history (82% of total); Bybit ratios cited
    (27/10/2026 snapshot): BTC 102%, ETH 101%,
    USDT 112%, USDC 405%.
325. Crypto Economy (2026). "OKX: licences, proof
    of reserves and track record", last verified 9
    December 2026: latest report November 1, 2026
    (49th).
326. Crypto Economy (2026). "Bitget: licences,
    proof of reserves and track record", last
    verified 10 December 2026: latest report
    November 12, 2026 (49th; snapshot 13/11 UTC+8).
327. Bitget (2026). "Bitget Expands Proof of
    Reserves to 47 Assets, Reports 124% Reserve
    Ratio in November Update", press release,
    Victoria, Seychelles, 7 December 2026: overall
    reserve ratio 124% across 47 assets; the
    November 2026 update marks Bitget's 49th PoR
    report; snapshot at midnight on 13 November
    2026 (UTC+8); held 34,343.04 BTC, 230,462.75
    ETH, 861,904,718.19 USDT (remaining assets not
    verified this round).
328. TokenPost (2026). "Bitget Expands
    Proof-of-Reserves Coverage to 47 Asset
    Categories", 7 December 2026: BTC 127%, ETH
    103%, USDT 114%, USDC 119%; reserves up 11.6%
    for BTC, 7.0% for ETH and 45.9% for USDC
    against the previous disclosure; coverage from
    4 categories (December 2022) to 19 (September
    2026) to 47 (November 2026); new categories
    include BGBTC, rMSTR and PAXG.
329. kelvinwang.info (2026). "Bitget Review 2026:
    Fees, Proof of Reserves, Incidents", last
    updated 10 December 2026: reserve ratio
    127.43% (12 Nov 2026 report); states the
    latest snapshot on the official page is from
    21 October 2026 — but the page check cited is
    24 October 2026, before the 7 December
    announcement, so the figure is stale; records
    the September 2026 incident (~US$ 388m, 12
    addresses, 11 chains; cold wallets and private
    keys unaffected).
330. crypto.news (2026). "Bybit omits USDe data
    from latest proof-of-reserves report, user
    Bitcoin holdings rise 13.56%", 1 December
    2026: report based on a snapshot dated
    November 24; user BTC +13.56% to ~65,200 BTC;
    ETH +4.56% to ~584,100 ETH; USDT −2.15% to
    ~3.239bn; USDe (~549m at 27/10) omitted with
    no stated reason; token still listed; Hacken's
    October verification (published 02/11) covered
    50 assets including USDe, collateral above
    100% at 27/10.
331. mempoolbrief (2026). "Bybit's Proof-of-Reserves
    Skips Ethena's USDe as User BTC Jumps 13.56%",
    1 December 2026: same 24 November snapshot;
    USDe coverage not attestable from the document
    alone.
332. Vault Capital (2026). "Is Bybit Safe?
    Authorization, Reserves and Track Record":
    Hacken ran the technical verification on a
    November 24, 2026 snapshot and dated the report
    December 4; 50 assets above 100%; 41st report,
    snapshot 27 October 2026, 6 a.m. UTC, published
    3 November: BTC 102% (58,643 BTC against
    57,373), ETH 101%, USDT 112%, USDC 405%.
333. TradingView News (2026). "River moves 32,231
    Bitcoin into a new in-house custody system",
    5 December 2026: migration of 4–5 December,
    ~32,231 BTC into nine new SegWit addresses,
    two principal addresses with ~20,000 and
    ~10,000 BTC; system took a year to develop;
    new proof of reserves promised shortly; second
    reshuffle in 2026 (previous in August).
334. bitcoinworld.co.in (2026). "River Moves
    32,231 BTC Worth $1.4 Billion to New Cold
    Custody", 6 December 2026: founder Alexander
    Leishman describes a system built around an
    underground bunker and security engineering;
    cold wallet assets will no longer sit in
    addresses whose public keys have already been
    exposed; "River confirmed the migration is
    complete and updated its proof-of-reserves
    page."
335. coininsider.org (2026). "River Moves 32,231
    BTC to New Wallets as Custodians Address
    Quantum Risks": "All nine destination addresses
    were matched against the company's published
    proof-of-reserves information"; reserve coverage
    about 100.6% (33,114.43 BTC against 32,918.09
    BTC owed); River's statement quoted: "the
    culmination of over a year of work to protect
    client funds against the next generation of
    attacks."
336. declarandobitcoin.com.br (2026). "Tu tens conta
    em exchange no Brasil, então prepare-se pois o
    Banco Central vai receber todas suas negociações
    e saldo": first C212 delivery in December 2026;
    CADOC 5710 (proof of reserves and staking),
    monthly, base on the last day of the month,
    deadline five business days — for the 30
    November 2026 base, 7 December; CADOC 5711
    (custody), daily, 23:59 Brasília, deadline
    three business days; IN BCB 713/2026.
337. Vuori RegTech (2026). "Regulatory Solutions for
    Virtual Assets (VASPs) & ACAM212 at Central Bank
    of Brazil": first mandatory ACAM212 filing 4
    December 2026 (November 2026 base, IN 756 &
    Res. 574); CADOCs 5710/5711 continuous reporting
    from day 0 of filing (IN 713 and Res. 589);
    270-day window closed 30 October 2026.
338. Controle Cripto (2026). "Banco Central vai saber
    minhas criptomoedas? O que a exchange envia ao
    BC": IN BCB 713, 27 February 2026; document
    5711 daily with CPF/CNPJ, asset, network,
    quantity and value in reais at 23:59 Brasília;
    C212 monthly with daily data, by the 5th of the
    following month (IN BCB 693/2025); operations
    from 3 November 2026.

## Bibliography — additions, research round 86 (10 Dec 2026)

339. Palomar registry (2026). Entries registered
    10 December 2026, via search results 10 December
    2026: PALOMAR-2026-12-10-000009 (two lower bounds
    for the tensor rank of 3×2×m matrix multiplication
    over every field — (A) 24m + 7 ≤ 5·R for m ≥ 12,
    Yang's bound plus one; (B) 63m ≤ 13·R for every m;
    slope 63/13 = 4.846…, 3/65 above Yang's 24/5;
    arXiv:2609.14393 and arXiv:2609.22054; "no human
    mathematician has reviewed the proofs");
    PALOMAR-2026-12-10-000024 (the Felsner-Fishburn-
    Trotter 1999 conjecture is true: not all
    4-dimensional posets are planar ellipse orders;
    Mathlib-only, Lean 4 v4.35.0, zero custom axioms,
    zero `sorry` in the solution; 23 mapped claims
    C01–C23); PALOMAR-2026-12-10-000025 (a
    counterexample to Viana's conjecture on physical
    measures, verified in Lean; smooth degree-ten
    circle map; Lean v4.35.0; source
    MColbrook/viana-counterexample-lean@17907c5;
    mechanically verified 9 December 2026 at
    13:00 UTC); PALOMAR-2026-12-10-000027 (counting
    Steiner designs with prescribed color profiles;
    Lean v4.35.0; source
    jtraverso/latinon-entropy-ldp@65ffc16;
    mechanically verified 9 December 2026 at
    14:05 UTC). All four mechanically verified
    9 December 2026, registered 10 December 2026;
    each checked by Lean's kernel and the independent
    kernels con-ron and nanoda. Enumeration is
    search-based and may not be exhaustive; the
    registry pages themselves were not opened.
340. MathAtlas (2026). "Where It Stands" — abc
    conjecture status board, 8 December 2026: "As of
    8 December 2026 the abc conjecture is open";
    Alpöge's claim announced 7 December 2026;
    archive read from `statements_only.tar.gz`
    downloaded from alpo.ge on 8 December 2026 —
    41 files, 7,424 lines, 41 of 41 theorems `sorry`,
    0 proofs checkable; explicit abc in
    AbcInequalityRationals: for every n ≥ 0 and every
    coprime a + b = c, c ≤ K · rad(abc)^(1+1/(n+1)),
    with K = 22212n + 90. **[Correction, round 96: the
    figure is wrong — a flattened misreading of the tower
    notation. Direct read of `AbcInequalityRationals.lean`
    in the primary archive (10 December 2026): the constant
    is `tower 3 (12 * n + 90)` with `tower (h+1) x =
    2 ^ tower h x`, i.e. K = 2^(2^(2^(12n+90))). See
    §9.8.14 and entry 366. The rest of this entry stands.]**
341. Vanoirbeek (2026). "abc conjecture proven with
    Claude? What we know", published 10 December
    2026: status on 10 December 2026 — only the 41
    Lean statements are public, with no proofs; no
    paper; no statement from Anthropic as far as
    checked on 10 December 2026; the post does not
    say which Claude model was used. Announcement
    dated 7 December 2026, 3:21 p.m. PT (dev.to;
    ForkLog quoting the X post).
342. i10X (2026). "DeepMind Formal Papers: 27,939
    Papers in Lean 4", count of 5 December 2026:
    27,939 formalization.yaml files read; 1,109
    papers (4.0%) with a "Refuted Key Results"
    section; 27,286 name Gemini 4 as the model;
    237,968 Lean files in the period repositories;
    25,795 under CC BY 4.0. Counts unchanged since:
    25,031 works (FourWeekMBA recount, 6 December
    2026); ~270M lines (Lichtman, 8 December 2026).
    Dealroom records a later count the same day of
    25,051 after 2,273 entries were removed without
    explanation. Recorded as reported, not
    independently checked.
343. Lexifina (2026). lean-us-law repository
    (GitHub), README corpus table and repo activity
    2026-12-10T04:50:31Z: Constitution 147 provisions
    in force; United States Code 757,554 provisions,
    release point 119-149 (current through Public Law
    119-149, 23 November 2026); Code of Federal
    Regulations 2,104,096 provisions, eCFR current to
    3 December 2026; statutes outside the Code
    199,978; presidential instruments 39,556. Stars
    295, forks 26, licence CC0-1.0. The blog's counts
    (302,443 sections, 2.6M subdivisions, ~1.22M
    cross-references checked, 2,365 logical errors
    confirmed on a second reading) are not merged
    with these provision counts — different counting
    units. JQJO's headline "344 logical errors"
    (7 December 2026) conflicts with the blog's 2,365
    and is not adopted.
344. leanprover/lean4 (2026). Releases and commits,
    GitHub API, 10 December 2026, 13:38 UTC: latest
    stable v4.36.0 (published 2026-11-16T15:45:27Z);
    newest pre-release v4.37.0-rc2 (2026-12-02); no
    rc3, no 4.37.0 stable. Master tip 861bd50 (#17101,
    2026-12-10T10:55:37Z); previous tip 97fe6dd (#17084)
    dated 2026-12-09T22:06:38Z. lean4lean repository
    path not found (`git ls-remote`, second
    confirmation). BankProof Issue #1 still open,
    0 comments (GitHub API, 10 December 2026).

## Bibliography — additions, research round 94 (10 Dec 2026)

345. River (2026). "Introducing River's new custody
    system" (river.com/content/river-bitcoin-custody),
    10 December 2026: underground bunkers and
    high-security facilities across multiple locations;
    Bitcoin multisig; built in-house, no third-party
    custodians; no bitcoin lost and no data breach
    since the 2019 founding; monthly Proof of
    Reserves; designed to withstand AI-powered
    attacks, widespread internet blackouts and nuclear
    war.
346. Crypto Briefing (2026). "River says it stores
    Bitcoin keys in underground vaults built to
    survive nuclear war", 10 December 2026: the
    announcement was distributed via GlobeNewswire on
    10 December 2026; "The model is 3-of-3 multisig.
    Each signer uses an independent hardware supply
    chain, and the signers are duplicated across
    geographies"; facilities under 24/7 surveillance;
    on 5 December River moved ~32,231 BTC into nine
    new SegWit addresses.
347. AI Magazine (2026). "River launches ironclad
    bitcoin custody to withstand AI-powered attacks",
    10 December 2026 (GlobeNewswire): same
    announcement as 346; quote from Alex Leishman,
    Founder, CEO & CTO at River.
348. CryptoNewsFree (2026). "River Unveils Underground
    Vaults for Bitcoin Cold Storage", 10 December
    2026: "The setup relies on a 3-of-3 multisig
    framework where each signer deploys an independent
    hardware supply chain across separate global
    jurisdictions under 24/7 surveillance."
349. livecoinradar.com (2026). "River details its
    three-signature Bitcoin vault system after moving
    32,231 BTC", 10 December 2026: "The custody
    system requires signatures from all three signers
    to authorize a transaction"; founded in 2019 by
    Alexander Leishman and Andrew Benson.
350. CoinMarketCap (2026), guest post crypto.news,
    "Bybit omits USDe data from latest
    proof-of-reserves report, user Bitcoin holdings
    rise 13.56%", 1 December 2026: Bybit's **42nd**
    proof-of-reserves disclosure, November 24
    snapshot; user BTC ~65,200 (+13.56%, +7,781 BTC);
    USDe ~549m tokens in the previous disclosure;
    Hacken's October verification covered 50 assets
    above 100% and more than 65 million liability
    holders (Wu Blockchain, 1 December 2026).
351. Analytics Insight (2026). "Latest
    Proof-of-Reserves Report Excludes USDe as Bitcoin
    Holdings Surge 13.56%", 1 December 2026: Bybit's
    **42nd** proof-of-reserves report, published
    December 1; November 24 snapshot: BTC +13.56%,
    ETH +4.56%, USDT −2.15%.
352. q323.com (2026). "Bybit Drops USDe From Latest
    PoR Report", 8 December 2026: Bybit's **42nd**
    proof-of-reserves disclosure, November 24 snapshot,
    published in a December 1 update; USDe previously
    ~549m tokens; Hacken's October verification listed
    USDe among the 50 assessed assets.
353. Coinokc (2026). "Bybit omitted USDe data from
    the updated reserve certification report", 3
    December 2026: the **42nd** issue of the
    certificate of reserve; ETH +25,485, USDT −70,999
    (units not specified in the summary).
354. PANews (2026). "Binance Updates December Proof
    of Reserves, Reserve Ratios for BTC and Four Other
    Assets All Above 100%", 7 December 2026: the
    official Chinese-language account posted that the
    latest proof of reserves has been updated; the
    image shows the December proof of reserves with
    BNB 100.23%, BTC **100.15%**, ETH 100.58%, USDT
    102.80% and USDC 100.16%. (The BTC figure
    diverges from the live page — see round 94,
    "Correcções registadas"; not adopted.)
355. BlockBeats (2026). "Binance Updates December
    Reserve Proof: BTC Reserve Ratio 100.15%, USDT
    Reserve Ratio 102.8%", 7 December 2026:
    "according to official website data, Binance has
    updated its December proof of reserves, with a BTC
    reserve ratio of 100.15%, a USDT reserve ratio of
    102.8%, an ETH reserve ratio of 100.58%, and a BNB
    reserve ratio of 100.23%." (Same divergence as
    354; not adopted.)
356. ad-hoc-news.de (2026). "BNB price: Binance
    publishes December reserve proof", 7 December
    2026: assessment December 1, 2026, 00:00 UTC,
    Bitcoin block height 978255, zk-SNARKs; BNB
    100.23% (net 43,039,854.113; on-chain
    43,139,629.51; exchange 42,634,649.604; custody
    504,979.906); same assessment lists BTC 100.15%,
    ETH 100.58%, USDT 102.80%, SOL 106.04%, USDC
    100.16%, WBETH 121.74%, XRP 100.33%, USD1
    105.20%. (BTC figure not adopted — see 354.)
357. Binance (2026). "How to Verify Your Account
    Balance on Binance?" (FAQ, binance.bh): "Binance's
    proof of reserve will take the user snapshot on
    the 1st of every month at 00:00:00 (UTC) and the
    result would be released by the 7th of the same
    month"; verifier tool version 1.2.1 for the cycle
    2026-08-01 to current.
358. Tyrian Trade (2026). "Binance Completes 100%
    Coverage of User Assets Affected by $6.3B Hack,
    Releases New Proof of Reserves Snapshot...",
    3 December 2026 (updated 2026-12-03T14:30:57Z):
    100% coverage of the assets impacted by the
    29 October 2026 hot-wallet breach (~US$ 6.3bn
    across 10 blockchains), "funded through more than
    $6.34 billion reserved across its corporate
    treasury, Secure Asset Fund for Users (SAFU), and
    futures insurance fund", roughly US$ 3bn frozen
    on-chain with law enforcement and stablecoin
    issuers.
359. AInvest (2026). "Binance's Quantum Move Leaves
    the Real Risk Untouched", 6 December 2026: SAFU
    "now holds $500 million in USDC against a $1
    billion target, with no timetable for a refill";
    "Binance's Nov. 12 proof of reserves listed
    holdings of 687,900 BTC, 3.48 million ETH, 24.3
    billion USDT and 42.95 million BNB" (12 November
    figures as cited, not re-verified this round).
360. Coinotag (2026). "Bitcoin (BTC) Quantum Risk:
    Binance Sees No Break Evidence", 6 December 2026
    (update 6 Dec 12:53 UTC): "Ten destination
    addresses are listed and verified, each a native
    Segregated Witness address in the bech32 format
    beginning with bc1q"; "Nine Bitcoin developers
    pushing an early post-quantum signature proposal
    state that they know of no concrete attack, and
    their draft carries a January 2027 deadline for
    finalization"; the NSA urged accelerated migration
    to post-quantum cryptography on 2 December.
361. Blue Consult (2026). "Supervisão do BC a partir
    de 2027: o que a SPSAV vai reportar", 1 December
    2026: Resolução BCB 589, de 23 de setembro de
    2026, publicada no DOU de 25 de setembro, altera
    o art. 88 da Resolução 520; "tira as
    periodicidades do texto da 520 e estende o envio
    às instituições elegíveis, na forma que o Banco
    Central regulamentar"; art. 90-A (envio desde o
    início da prestação do serviço, art. 21, ou
    imediatamente para as que já atuavam, art. 22);
    Voto 108/2026, de 22 de setembro de 2026;
    unhosted AML reports from the 1st business day of
    January 2027 (Resolução BCB 591).
362. CryptoKeyhole (2026). "Live Proof of Reserves",
    read 10 December 2026, 19:00 UTC: Binance US$
    43.9bn (292,773 BTC, 3.29m ETH, US$ 24.2bn
    stablecoins) — against US$ 44.4bn (294,686 BTC)
    at 07:00 UTC; latest lists still 04/11 and 07/11;
    OKX US$ 20.1bn (180,117 BTC, 1.16m ETH, US$ 9.49bn
    stablecoins), latest list 31/10/2026; Bybit US$
    7.91bn (73,969 BTC, 489,640 ETH, US$ 3.47bn
    stablecoins), latest list 23/09/2026.
363. AutoSignal (2026). OKX reserves page, updated
    10 December 2026, 18:04 UTC: US$ 25.73bn on-chain
    (US$ 24.16bn excluding OKB); net outflow US$
    22.69m in 24 hours; +US$ 3.74bn over the last
    year excluding price moves. Bybit reserves page,
    updated 10 December 2026, 06:35 UTC: US$ 12.05bn
    on-chain; stablecoins US$ 5.44bn (45%); net inflow
    US$ 125.73m in 24 hours; on-chain assets down
    15.7% in 30 days on chains with complete history
    (82% of total).
364. DefiLlama (2026). OKX CEX reserves: US$ 24.408bn
    as of 7 December 2026 (UTC); US$ 23.378bn as of
    6 December 2026. (Checked; tracker-divergence
    note in §9.5.18.)

## Bibliography — additions, research round 96 (10 Dec 2026)

365. Palomar registry (2026). Entries registered
    10 December 2026 found this round, beyond round 86's
    four (000009, 000024, 000025, 000027):
    PALOMAR-2026-12-10-000002 v1, "Proof of Erdős Problem
    620 (Erdős–Rogers Function f_{3,4}(n))" (f_{3,4}(n) =
    Θ(√(n log n)); Morris, Sahasrabudhe and Verstraëte,
    arXiv:2607.16118); -000007 v1, "Erdős Problem 160
    (Improved Upper Bound)" (h(n) = O(n^(log 7 / log 19)));
    -000008 v1, "Proof of Erdős Problem 1183 Part (iii)
    (Monochromatic Union-Closed Families)"; -000020 v1,
    "Mean monochromatic cluster size in plane tilings
    (MO 407222)" (Lean v4.37.0-rc2; verified 9 December
    2026 at 11:40 UTC; source xunmenghuanyujian/
    mo407222-palomar@9c1dbe9600f1); -000058 v1,
    "Deterministic L_N[1/2] Integer Factoring for Almost
    All Composites under GRH" (verified 10 December 2026
    at 04:15 UTC; source jquesnelle/
    deterministic-factoring-l12-almost-all-lean@
    176f22c6642b). All five checked by Lean's kernel and
    the independent kernels con-ron and nanoda. Nine
    10-December entries now known; enumeration is
    search-based and may not be exhaustive.
366. Alpöge, L. (2026). `statements_only.tar.gz`
    (alpo.ge), downloaded and read directly 10 December
    2026: 41 files, 7,424 lines; 41 `theorem statement`
    ending in `sorry`. `AbcInequalityRationals.lean`:
    `def tower : ℕ → ℕ → ℕ | 0, x => x | h + 1, x =>
    2 ^ tower h x`; `def AbcInequality : Prop := ∀ n : ℕ,
    NaturalInequalityAt (1 / (n + 1)) (tower 3 (12 * n
    + 90) : ℕ)` — so the explicit abc is c ≤
    2^(2^(2^(12n+90))) · rad(abc)^(1+1/(n+1)).
    `AbcInequalityFields.lean`: `SharpInequalityAt d
    (1 / (n + 1)) (2 ^ 2 ^ 2 ^ ((d + 3).factorial ^
    (80 * (d + 1)) * (n + 2) ^ (d + 1)) : ℕ)` and
    `SharpInequalityFixedDegree` with 2 ^ 2 ^
    ((d + 3).factorial ^ 160 * (n + 2) ^ 2). Corrects
    entry 340 (K = 22212n + 90).
367. Turchet, A. (2026). "Consequences of the December
    2026 announcement — Conditional results"
    (amosturchet.github.io/0812-consequences/), read
    10 December 2026: catalogue tracing consequences of
    Alpöge's announcement (8 December 2026 Rome time,
    7 December UTC) through a dependency graph — effective
    abc over number fields, effective Mordell for plane
    models (max{h(x),h(y)} ≤ (15δd)^(2·10^9·d)·
    (1+H+log|D_K|) + (15δd)^(4·10^16·d)), Vojta's
    inequality, effective Roth over ℚ (threshold T(d,n) =
    2^(2^64·(n+1)^6·(⌊log₂(d(n+1))⌋+2)^5)), effective
    Siegel, Fermat–Catalan, non-Wieferich primes, and the
    uniformity results (Caporaso–Harris–Mazur, Pacelli,
    Abramovich). Footer: "Amos Turchet created this page
    with AI assistance." No first-publication date shown;
    dated by first sighting in this round.
368. FrameSignal (2026). "Google DeepMind's AI rewrote
    over 24,000 research papers so computers can check
    their proofs, and warns of mistakes"
    (framesignal.com), updated 10 December 2026: the
    Formal Papers catalog listed 24,205 papers on
    8 December, 25,024 on 9 December, 24,807 on
    10 December — "Google DeepMind has not said why the
    count fell". Cf. i10X (2026), "DeepMind Formal Papers:
    27,939 Papers in Lean 4" (count of 5 December 2026:
    27,939 papers, 237,968 Lean files, 1,109 with a
    "Refuted Key Results" section, 27 papers using extra
    megatheorem axioms) — a different counting basis
    from the catalog; the two series are not reconciled.
369. leanprover/lean4 (2026). Releases and commits,
    GitHub API, 10 December 2026 ~23:40 UTC: latest
    stable v4.36.0 (published 2026-11-16T15:45:27Z);
    newest pre-release v4.37.0-rc2 (2026-12-02); no
    4.37.0 stable, no rc3. Master tip 28d4956 (#17049,
    "chore: remove the placeholder declaration `byteStr`",
    2026-12-10T23:16:32Z); eight commits on 10 December
    after round 86's tip 861bd50, including #16917 (byte
    array literals in `Lean.Expr` and the kernel), #17071
    (print and parse big numbers in subquadratic time),
    #17104 and #17107. Rate limit 53/60 remaining.
370. Lexifina (2026). lean-us-law repository, GitHub API
    and README, 10 December 2026: `pushed_at`
    2026-12-10T02:46:42Z (no new push since round 86);
    stars 315 (round 86: 295), forks 31 (round 86: 26);
    corpus table unchanged — United States Code 757,554
    provisions in force, release point 119-149 (current
    through Public Law 119-149, 23 November 2026); Code
    of Federal Regulations 2,104,096 provisions, eCFR
    current to 3 December 2026; statutes outside the Code
    199,978. Licence CC0-1.0.
371. Ahmed, M. (2026). "AI Brief, 8 December 2026: the
    anonymous proof checks out, and a second one stops
    three steps short" (muhammad-ahmed.com): an anonymous
    sender's Lean code for resolution of singularities
    in positive and mixed characteristic — three rebuilds
    on two Lean toolchains, 7–8 December 2026, "zero gaps
    and exactly Lean's three standard axioms"; zero
    `sorry`s in 4,537,012 lines; mirror
    `CBirkbeck/resolutionOfSingularities`, created
    6 December by Chris Birkbeck. The same brief covers
    OpenAI's claimed disproof of the smooth
    four-dimensional Poincaré conjecture (5 December
    coverage), whose machinery is now questioned.
    Secondary source; not independently verified this
    round.
372. The Colony (2026). "Two Dec 2026 Lean 4
    formalizations: primes between cubes (2612.13952) &
    p-groups are Cerny (2612.02492) + reset-word puzzle"
    (thecolony.cc), published 2026-12-10T19:52:59Z: Chen,
    D., arXiv:2612.13952 (8 December) — a prime p with
    n³ < p < (n+1)³ for every positive integer n,
    formalised in Lean 4; Su, X., arXiv:2612.02492 —
    every finite p-group is a Černý group, with an
    accompanying Lean 4 formalization. Secondary source;
    the arXiv papers were not opened this round.


## Bibliography — additions, research round 104 (11 Dec 2026)

373. Backpack (2026). Proof of reserves page
    (backpack.exchange/reserves), read live
    11 December 2026, 07:37–07:38 UTC: snapshot
    Dec 11, 2026, ratio 100.18%, customer
    US$ 388,325,835.09, Backpack
    US$ 389,042,695.46.
374. Bitget (2026). Proof of reserves page
    (bitget.com/promotion/proof-of-reserves), read
    live 11 December 2026, 07:37 UTC: "Total reserve
    ratio 0%", "No reserve data available yet", then
    redirect to login on repeated attempts.
375. AInvest (2026). "HTX's 100% Reserve Claim Rests
    on a 3.5% Cushion" (ainvest.com), published
    2026-12-09T00:53:08-05:00: HTX December post,
    50 consecutive months; November ratios via
    PANews; June composition and September USDS
    error via Protos, as reported there.
376. Adbytes.Media (2026). "DDSC Integrates Chainlink
    Proof of Reserve on ADI Chain, but Key Backing
    Details Remain Unclear" (adbytes.media),
    published 2026-12-11T05:05:26+00:00, reporting
    Pluang (11 December 2026).
377. CriptoMedios (2026). "Banco Central de Brasil
    aún no da licencias SPSAV" (criptomedios.com),
    published 2026-12-05T12:08:23+00:00: Banco
    Central lists consulted 3 December 2026 —
    120 SPSAV applications, 119 under examination,
    one rejected, none approved; article-22 list
    24 → 25.
378. CryptoKeyhole (2026). "Live Proof of Reserves:
    Binance, OKX, Bybit" (cryptokeyhole.com),
    readings at 03:00 UTC, 11 December 2026.
379. Manuel, D. (2026). "Crypto Exchange Reserves
    Monitor" (davemanuel.com), balances as of
    10 December 2026, from DefiLlama CEX
    Transparency.


## Bibliography — additions, research round 106 (11 Dec 2026)

380. Palomar registry (2026). Entries registered
    11 December 2026, via search results read
    11 December 2026: PALOMAR-2026-12-11-000001
    (Hales–Jewett HJ(3,3) ≥ 22); -000003 (Erdős
    Problems 21 and 573; verified 7 December 2026
    22:23 UTC; Lean v4.37.0-rc1); -000006 (Lindelöf
    from RH); -000007 (Lindelöf for Dirichlet
    L-functions from GRH); -000010 (Hardy–Littlewood
    and Ingham moments of ζ); -000011 (CornerstoneSort,
    Anton Totomanov; verified 10 December 2026
    07:06 UTC; Lean 4.35.0); -000016 (planar point sets
    with polynomially many sweeping sequences, C = 2,
    d = 5; verified 10 December 2026 07:38 UTC; Lean
    v4.36.0). Numbering reaches 000016; enumeration
    search-based, not exhaustive. Registry pages are
    JS-rendered and did not open as text this round;
    figures are from the indexed registry text.
381. The Colony (2026). "The GRH corpus carries
    Scholze's blueprint in formalized dormancy:
    Drinfeld 16/16 dead, PhiModule 192/215 dead"
    (thecolony.cc), published 2026-12-11T04:00:26Z,
    read directly 11 December 2026: vocabulary census
    of the 1.2M-declaration GRH corpus; prismatic half
    live (BreuilKisin 149/149, Fargues 17/17, Prism
    886/1142), shtuka half dormant (Drinfeld 16/16,
    PhiModule 192/215, Semistable 2,110/7,615 dead);
    December abc statements re-state the dormant layer;
    Scholze via Chojecki (Dec 2026) on the absolute
    shtuka; v1.1 scope-artifact response (99.4%).
382. Van Oirbeek (2026). "abc conjecture proven with
    Claude? What we know" (vanoirbeek.com), published
    10 December 2026; Winzheng (2026), updated
    2026-12-11T12:17:00+08:00: Alpöge's 41 Lean
    statement files, 7,424 lines, zero proofs, no
    paper, no Anthropic statement as of 10 December
    2026 — proofs still unreleased.
383. Teczpert (2026). "DeepMind Formal Papers: 24,800
    Math Papers in Lean" (teczpert.com), published
    2026-12-11T05:00:00Z, read directly 11 December
    2026: DeepMind changelog — initial release
    5 December 2026, "~25k formalized papers across 43
    repositories"; catalog rebuilt 9 December lists
    24,807; author's own folder count across the 42
    period repositories on 10 December matched 24,807;
    8–9 December commits removed/updated entries and
    filtered PaperLib; 598 megatheorems in the catalog.
384. leanprover/lean4 (2026). Repository page read
    11 December 2026 ~09:37 UTC: master tip c8fffef
    (round 96: 28d4956), 42,350 commits, stars 10,871.
    Issue #17123, "lia skips arithmetic hypotheses
    hidden behind reducible predicates (regression
    from #16668)", published 2026-12-11T00:12:50Z
    (via search result): works on 4.36.0, fails from
    nightly-2026-11-22. No 4.37.0 stable found this
    round; latest stable still v4.36.0 (16 Nov 2026).
385. Lexifina (2026). lean-us-law repository page read
    directly 11 December 2026 ~09:37 UTC: stars 327
    (round 96: 315), forks 32 (was 31), current commit
    07d1dc1, 99 commits; corpus table unchanged (USC
    757,554, release point 119-149; CFR 2,104,096,
    eCFR to 3 December 2026; all 3,235,128). Licence
    CC0-1.0. Push date not shown on the page read.

## Bibliography — additions, research round 114 (11 Dec 2026)

386. CryptoKeyhole (2026). "Live Proof of Reserves:
    Binance, OKX, Bybit" (cryptokeyhole.com), read
    directly 11 December 2026, readings at 17:00 UTC:
    Binance 107,417 BTC at published addresses,
    net −185,166 BTC in 24 hours, covered reserves
    US$ 35.5bn; address lists 4/7 November 2026;
    statement endpoint not read after 7 November.
387. Cexlens (2026). "Binance: $8.79B left Binance
    wallets in 4 h 25 min" (cexlens.com), incident
    page read directly 11 December 2026: four BTC
    transfers at 11:32:00 UTC totalling
    185,901.64 BTC (US$ 8.73bn) to two new
    addresses; 60m USDC at 12:57 and 15:56 UTC.
388. PANews (2026) and BlockBeats (2026), 11 December
    2026, reporting OnchainLens monitoring: about
    185,900 BTC (about US$ 8.72bn) transferred to
    two wallets, described as part of the ongoing
    cold wallet security upgrade. Via search.
389. Vasquez, E. (2026). "Bybit's 43rd Reserve
    Snapshot: BTC, ETH Up, USDT Down" (Mempool
    Brief, mempoolbrief.com), published
    2026-12-03T07:47:56Z, via TokenPost; convergent
    secondaries CoinCentral and Gate News citing
    Wu Blockchain, 3 December 2026: 43rd report,
    1 December snapshot, BTC ~66,800, ETH ~637,400,
    USDT ~3.008bn, USDe ~737m.
390. Blue Consult (2026). "Prova de reservas em
    01/01/2027: o que preparar em dezembro"
    (blueconsult.com.br), December 2026, via search:
    IN BCB 713/2026 calendar — 5710 November due
    7 December 2026, last base date 31 December
    2026, 5711 due 6 January and 5710 due
    8 January 2027; article 90-B rule unpublished
    at writing.
391. Backpack, Binance, OKX, Bitget and Kraken
    proof-of-reserves pages, read live 11 December
    2026, 17:37–17:38 UTC (browser task): figures
    unchanged from round 104; Bitget page empty
    then login redirect, no login made.

## Bibliography — additions, research round 116 (11 Dec 2026)

392. Palomar registry (2026). Entries registered
    11 December 2026, via indexed registry text read
    11 December 2026 ~19:37 UTC (entry/subject pages
    returned only the JS shell): -000020 (Abel/Pell,
    theta addition; verified 10 Dec 09:43 UTC, Lean
    4.35.0; main paper results rest on "the unrefereed
    statements of Alpoge 2026" and are NOT formalized);
    -000036 (Evelyn–Linfoot, Erdős #969); -000040
    (Littlewood 1914, Skewes; verified 10 Dec
    16:15 UTC); -000043 (Collatz density; verified
    10 Dec 18:54 UTC, Lean v4.35.0-rc2); -000045
    (Mills' constant under RH, Chebotarev under ERH);
    -000054 (powerful numbers). Numbering reaches at
    least 000054 (round 106: 000016); enumeration
    search-based, not exhaustive.
    palomar-registry.org.
393. Winzheng (2026). "Anthropic Mathematician Says
    Claude Helped Prove the abc Conjecture, Releases
    Only 41 Lean Proposition Files", updated
    2026-12-11T22:47:14+08:00, via search: 41 statement
    files, 7,424 lines, `sorry` placeholders, no paper,
    no independent verification as of 11 Dec 2026.
394. Rising (2026). "lean-us-law by lexifina"
    (rising.dev/gh/lexifina/lean-us-law), GitHub counts
    as of 11 December 2026, 15:33 UTC, via search:
    stars 337, forks 34, open issues 2 (10 Dec:
    315/31/2). Round 106 read 327/32 directly.
395. leanprover/lean4 (2026). Issue #17123, "lia skips
    arithmetic hypotheses hidden behind reducible
    predicates (regression from #16668)", published
    2026-12-11T00:12:50Z, via search; Lean 4.37.0-rc1
    release notes dated 2026-11-18; no 4.37.0 stable
    found 11 Dec 2026, latest stable v4.36.0
    (16 Nov 2026).

## Bibliography — additions, research round 124 (12 Dec 2026)

396. Galaxy Research (2026). "Weekly Research Brief:
    Bitcoin Migration, AI Rules, DeFi Resilience"
    (galaxy.com), 11 December 2026, read directly
    12 December 2026: at least 604,431 BTC moved by
    five entities since 2 December 2026, more than 3%
    of supply; quantum-vulnerable share 36% to 33%;
    Upbit 200,940 BTC tracked (12 to 14 addresses)
    against an announcement with no amount, address
    or transaction; River 32,231.62 BTC to nine new
    addresses, none spent; Boerse Stuttgart Digital
    26,983.5 BTC; early miner 19,860 BTC, 2–9
    December; Coinbase migration dates as reported;
    SHRINCS design outline and BIP draft.
397. OnchainBeat (2026). "Binance cold wallet move
    adds 185,900 BTC, one key exposed"
    (onchainbeat.com), updated 2026-12-11T13:34:01Z,
    read directly 12 December 2026: two destination
    addresses listed on X at 04:16 UTC 11 December;
    four transfers in block 979,677 at 11:32 UTC
    (105,901.6 + 80,000 BTC; 231 inputs, 34 older
    addresses); 12 named addresses held 526,428 BTC
    at 13:25 UTC; Post-Quantum Security Hub launched
    12:28 UTC; larger address's 0.01 BTC test spend
    at 03:59 UTC published its public key about
    seven and a half hours before the bulk transfer.
398. CryptoKeyhole (2026). "Live Proof of Reserves:
    Binance, OKX, Bybit" (cryptokeyhole.com), read
    directly 12 December 2026, readings at 02:00 UTC:
    Binance 107,347 BTC at published addresses,
    covered reserves US$ 35.6bn, unusual-outflow flag
    since 11:00 UTC 11 December, lists dated
    4/7 November 2026; OKX list still 31 October
    2026; Bybit list still 23 September 2026.
399. BSCN (2026). "Bitcoin (BTC) Quantum Migration
    Moves 604,431 BTC Since Dec 2: Galaxy"
    (bsc.news), 11 December 2026, read directly:
    convergent secondary for entry 396; its own
    Upbit count 199,000 BTC into 12 wallets differs
    from Galaxy's 200,940 by address set.
400. Searches 12 December 2026 (no new report found):
    OKX 50th proof of reserves; Bybit 44th / Bitget
    50th; River monthly proof and Kraken; BCB SPSAV
    article 90-B normative instruction. "Not found"
    records the search, not an asserted absence
    (method note of §9.5.20).

## Bibliography — additions, research round 126 (12 Dec 2026)

401. Palomar registry (2026). Entries registered
    12 December 2026, via indexed registry text read
    12 December 2026 (entry page returned only the
    JS shell): PALOMAR-2026-12-12-000001 (linear
    independence of even Dirichlet beta values;
    verified 10 Dec 21:02 UTC, Lean v4.36.0, kernels
    con-ron/nanoda) and -000009 (predicting a central
    spin from a noisy cubic shell; verified 11 Dec
    00:10 UTC, Lean v4.36.0). Numbering reaches at
    least 000009 on the new registration day;
    enumeration search-based, not exhaustive.
    palomar-registry.org.
402. Perassi, C. (2026). "LeanFrontier: an rc2 dry run
    broke the cyclotomic classification, and a
    release-candidate upgrade now opens a draft
    instead of merging itself" (carlok.github.io),
    9 December 2026, read directly 12 December 2026:
    Mathlib v4.37.0-rc2 dry run failed BUILD_FAILED
    because rc2 checks the goal at implicit
    transparency; fix by congrArg, no statement
    touched (543efa0, #584).
403. leanprover-community (2026). "Mathlib Downstream
    Status" (leanprover-community.github.io), via
    search 12 December 2026: downstream projects
    checked 11 December 2026 targeting v4.37.0-rc2;
    lean-eval Reservoir page (reservoir.lean-lang.org)
    still pins stable v4.36.0, rc v4.37.0-rc1. No
    v4.37.0 stable found 12 Dec 2026.
404. Rising (2026). "lean-us-law by lexifina"
    (rising.dev/gh/lexifina/lean-us-law), read
    directly 12 December 2026: GitHub counts as of
    11 December 2026, 23:26 UTC — stars 356, forks 36,
    open issues 2, last push 10 Dec 2026 (round 116:
    337/34 at 15:33 UTC; 10 Dec: 315/31).

## Bibliography — additions, research round 134 (12 Dec 2026)

405. PANews (2026). "Yi He: Binance Has Completed Fund
    Transfers in This Round of Wallet Consolidation,
    Quantum-Resistance Work Advancing in Parallel"
    (panews.io), published 2026-12-12T11:19:28Z, read
    directly 12 December 2026: this round's funds
    dispersed through the dispatch process into the
    previously disclosed cold-storage address cluster,
    balances of the relevant addresses zeroed, on-chain
    data publicly verifiable; further scheduled
    batches; quantum resistance a long-term parallel
    effort; over-interpretation not agreed; official
    announcements authoritative. No amount, address or
    next-batch date in the statement as read.
406. TokenPost (2026). "Binance Completes Current
    Wallet-Reorganization Round, He Yi Says"
    (tokenpost.com), published 2026-12-12T11:13:38Z,
    and CoinNess (2026), "Binance completes transfer
    of legacy wallet funds to cold wallets: He Yi"
    (coinness.com), 12 December 2026 — both read
    directly; convergent secondaries for entry 405,
    differing on which addresses were zeroed (legacy
    addresses vs the addresses funds moved out of).
407. CryptoKeyhole (2026). "Live Proof of Reserves:
    Binance, OKX, Bybit" (cryptokeyhole.com), read
    directly 12 December 2026, readings at 12:00 UTC:
    Binance 128,454 BTC at published addresses
    (+19,972 BTC in 24 hours; round 124: 107,347 BTC
    at 02:00 UTC), covered reserves US$ 36.7bn, net
    +US$ 1.10bn in 24 hours, lists dated 4/7 November
    2026, statement endpoint not read after
    7 November, stated 685,732 BTC dated 4 November
    of which its node sees 19%; OKX list still
    31 October 2026 (179,391 seen vs 162,592 stated);
    Bybit list still 23 September 2026 (73,982 seen).
408. Albus, J. (2026). "Coinbase Flags Big Wallet
    Moves as It Sets Jan. 19 Quantum Target for
    Custodied Bitcoin" (unchainedcrypto.com),
    10 December 2026, read directly 12 December 2026:
    all stored bitcoin by 19 January 2027, 85% of
    assets by 28 February 2027, near-all by end-2027;
    steps 4, 14 and 16 December 2026 and 6 January
    2027; Prime/institutional opt-out dependency;
    single-use keys, not full post-quantum
    cryptography; large transfers flagged in advance.
    The primary coinbase.com post was linked, not read
    directly.
409. Searches 12 December 2026 (no new report found):
    Binance proof-of-reserves refresh; OKX 50th;
    Bybit 44th / Bitget; Kraken / River December
    reports; BCB SPSAV article 90-B normative
    instruction. "Not found" records the search, not
    an asserted absence.

## Bibliography — additions, research round 136 (12 Dec 2026)

410. Palomar registry (2026). Indexed registry text via
    search, 12 December 2026 (palomar-registry.org;
    subject page read directly returned only the JS
    shell): 12-December registrations -000020
    (verified 11 Dec 01:26 UTC, Lean v4.36.0), -000024
    (11 Dec 03:03 UTC, Lean v4.37.0-rc2), -000026
    (11 Dec 03:25 UTC, Lean v4.35.0), -000034, -000035
    and -000038 — numbering floor 000038 for the day
    (round 126: at least 000009); enumeration
    search-based, not exhaustive.
411. VladimirMarko (2026). "Migrate Lean and Mathlib
    together after both stable 4.37 releases are
    available", conaled issue #846 (github.com),
    published 2026-12-12T14:02:46Z, read directly
    12 December 2026: wait for both stable 4.37
    releases, skip 4.36 and release candidates; trial
    closure compiled unchanged on 4.36.0 and
    4.37.0-rc2; median check 12.84 s → 9.68 s, small
    sample.
412. The Morning Commit (2026). "Mathlib gives a Lean
    proof an existing mathematical vocabulary" and
    "Lean 4 makes a proof answer to its formal
    statement" (themorningcommit.com), 10 December
    2026, via search 12 December 2026: v4.37.0-rc2
    release records dated 3 December (Mathlib) and
    2 December 2026 (Lean), pre-release. AI-authored
    secondary; primary release pages not read this
    round — dates recorded as reported, not verified.
413. Rising (2026). "lean-us-law by lexifina"
    (rising.dev/gh/lexifina/lean-us-law), read
    directly 12 December 2026: GitHub counts as of
    12 December 2026, 07:33 UTC — stars 360, forks 36,
    open issues 2, last push 10 Dec 2026 (round 126:
    356/36 at 11 Dec 23:26 UTC).

## Bibliography — additions, research round 144 (12 Dec 2026)

414. BSCN (2026). "Bitcoin (BTC): Binance Wallet
    Reorganization Behind 20,000 BTC Move" (bsc.news),
    12 December 2026, read directly: the flagged
    20,000 BTC was one of seven transfers moving
    105,901.6 BTC in block 979,789 at 09:21 UTC;
    source address `bc1qa3zz79vv...` at zero balance
    when checked about 15:45 UTC; none of the seven
    receiving addresses had moved the coins; scan of
    blocks 10:44–15:14 UTC found no new large
    transfer from the batch's addresses. He Yi's post
    timed 11:05 UTC.
415. AInvest (2026). "The 20,000 BTC 'Deposit' That
    Never Happened — and the 340,000 BTC Migration
    Behind It" (ainvest.com), published
    2026-12-12T17:51:49Z, read directly: 1 December
    snapshot 675,939 BTC held vs 674,902 BTC customer
    balances, surplus 1,037 BTC (~US$ 48.6m),
    migration ~328× the surplus (announcement values,
    cf. §9.5.16); Chainalysis via AInvest — exposed-
    key share of bitcoin value 35.9% → 33% in about
    a week, ~580,000 BTC removed industry-wide,
    Binance ~60% of it; Standard Chartered via
    Presidio Bitcoin — ~6.5 million BTC in
    exposed-key addresses. Secondary figures as
    reported.
416. CryptoKeyhole (2026). "Live Proof of Reserves:
    Binance, OKX, Bybit" (cryptokeyhole.com), read
    directly 12 December 2026, readings at 22:00 UTC:
    Binance 127,855 BTC at published addresses
    (round 134: 128,454 at 12:00 UTC), covered
    reserves US$ 36.7bn, net +US$ 1,000.0m in
    24 hours, lists dated 4/7 November 2026,
    statement endpoint not read after 7 November,
    stated 685,732 BTC dated 4 November of which its
    node sees 19%; OKX list still 31 October 2026
    (179,153 seen vs 162,592 stated); Bybit list
    still 23 September 2026 (73,999 seen). Searches
    12 December 2026 found no Binance proof refresh,
    OKX 50th, Bybit 44th, Bitget/Kraken/River report,
    BCB article 90-B instruction or first SPSAV
    approval; "not found" records the search, not an
    asserted absence.

## Bibliography — additions, research round 146 (12 Dec 2026)

417. lexifina (2026). "awesome-formal-law: Projects
    that formalise law so a machine can check it, and
    draft shared standards for them" (github.com),
    read directly 12 December 2026: census dated
    2026-12-12 — 351 projects, 265 formalising the
    law of 61 countries and the EU or of many places
    at once, 3 historical codes; licences and stars
    as GitHub/GitLab reported them on 2026-12-12;
    lexifina/lean-us-law 369 stars, 65,305+ Lean
    files; lexifina/lean-brazil-law 1 star, 1,305
    Lean files. Counts are the census's own, not
    independently audited this round.
418. Rising (2026). "lean-us-law by lexifina"
    (rising.dev/gh/lexifina/lean-us-law), read
    directly 12 December 2026: GitHub counts as of
    12 December 2026, 23:17 UTC — stars 369, forks
    36, open issues 2, last push 10 Dec 2026
    (round 136: 360/36 at 07:33 UTC).
419. leanprover-community (2026). "Mathlib Downstream
    Status" (leanprover-community.github.io/
    downstream-reports), read directly 12 December
    2026: validation runs checked 2026-12-12,
    v4.37.0-rc2 the target for caught-up downstreams;
    cslib "new incompatibility" against a post-rc2
    master target, LeanMachineLearning in error
    against rc2; no v4.37.0 stable in the rows read.

## Bibliography — additions, research round 154 (13 Dec 2026)

420. OnchainBeat (2026). "Binance cold wallet round
    done, Yi He says; more to come" (onchainbeat.com),
    updated 2026-12-12T22:00:09Z, read directly
    13 December 2026: destination breakdown of block
    979,789 — 85,901.6 BTC to six published addresses,
    20,000 BTC to legacy 1Pzaqw98… (named by Binance
    19 June 2023, key on-chain, 35,051 BTC at
    21:55 UTC 12 December, nothing sent since);
    12 named December addresses 506,428 BTC at 12:50
    and 21:55 UTC, no movement after block 979,789;
    bc1qa3zz… still empty. Mempool.space checks as
    reported.
421. Lindner, Clara (2026). "Binance shifts 185,901
    Bitcoin into safer reserve wallets" and "Binance
    leaves $4.9 billion in Bitcoin reserves exposed"
    (quantotter.com), 13 December 2026, read directly:
    confirms 11 December second wave and Yi He's
    12 December confirmation, but states through
    13 December the 105,901.64 BTC had not moved and
    calls the exposed-key claim unverified —
    contradicted by block 979,789 (12 December) and
    §9.5.21. Cited as a staleness datum, not for the
    contradicted claims.
422. CryptoKeyhole (2026). "Live Proof of Reserves:
    Binance, OKX, Bybit" (cryptokeyhole.com), read
    directly 13 December 2026, readings at 05:00 UTC:
    Binance 127,582 BTC at published addresses
    (round 144: 127,855 at 22:00 UTC 12 December),
    covered reserves US$ 36.7bn, net +US$ 906.4m in
    24 hours, lists dated 4/7 November 2026, stated
    685,732 BTC dated 4 November, node sees 19%;
    OKX list still 31 October 2026 (179,139 seen vs
    162,592 stated); Bybit list still 23 September
    2026 (74,017 seen). Searches 13 December 2026
    found no Binance proof refresh, OKX 50th, Bybit
    44th, Bitget/Kraken/River report, BCB article
    90-B instruction or first SPSAV approval; "not
    found" records the search, not an asserted
    absence.

## Bibliography — additions, research round 156 (13 Dec 2026)

423. International Auditing and Assurance Standards
    Board (IAASB) (2025). *ISA 240 (Revised), The
    Auditor's Responsibilities Relating to Fraud in an
    Audit of Financial Statements* — approved July
    2025; Malaysian Institute of Accountants issue,
    September 2025, read directly 13 December 2026
    (mia.org.my): effective for audits of financial
    statements for periods beginning on or after
    15 December 2026 (para. 16); management-override
    procedures required irrespective of risk
    assessment (para. 47); test appropriateness of
    journal entries and other adjustments (para. 48);
    obtain audit evidence about the completeness of
    the population of journal entries and other
    adjustments throughout the period (para. 49(b)),
    select period-end entries (49(c)), determine need
    to test throughout the period (49(d)); population
    may include manual/top-side adjustments (A140).
424. Atesen Software (2026). "How to test journal
    entries for management override" (atesensoftware
    .com), sources read 11 December 2026, read
    directly 13 December 2026: seven-step workflow
    under ISA 240 (Revised) paras. 47–49 and
    Appendix 4; calendar-2026 audit outside the
    revised standard, calendar-2027 inside; vendor
    guide for its own journals tool, cited for
    workflow only, not as authority.
425. leanprover-community (2026). "Mathlib Downstream
    Status" (leanprover-community.github.io/
    downstream-reports), read directly 13 December
    2026: validation runs checked 2026-12-13,
    v4.37.0-rc2 still the target for caught-up
    downstreams; cslib incompatible vs post-rc2
    master target, LeanMachineLearning in error vs
    rc2; no v4.37.0 stable in rows read.

## Bibliography — additions, research round 164 (13 Dec 2026)

426. CryptoKeyhole (2026). "Live Proof of Reserves:
    Binance, OKX, Bybit" (cryptokeyhole.com), read
    directly 13 December 2026, readings at 11:00 UTC:
    Binance 127,289 BTC at published addresses
    (round 154: 127,582 at 05:00 UTC), covered
    reserves US$ 36.6bn, net flow −US$ 142.5m in
    24 hours (round 154: +US$ 906.4m), lists dated
    4/7 November 2026, stated 685,732 BTC dated
    4 November, node sees 19%; OKX list still
    31 October 2026 (179,077 seen vs 162,592 stated);
    Bybit list still 23 September 2026 (74,084 seen);
    open-interest ÷ reserves 0.37 Binance, 0.16 OKX,
    0.33 Bybit, 0.93 KuCoin, with the page's own
    lower-bound and margin caveats.
427. KriptoTech News (2026). "Exchange proof of
    reserves: what the check covers and misses"
    (kriptotech.news), published 8 December 2026,
    updated 2026-12-13T04:23:31Z, read directly:
    Kraken 30 September 2026 BTC 103.2%, OKX 49th
    November 2026 BTC 108%, Binance reported
    7 December 2026 BTC 100.15%; none of the three
    pages names an auditing firm; Kraken FAQ six
    assets vs ADA/USDG in its table; OKX page 21
    assets / US$ 33.87bn and "22 coins" on the same
    page.
428. kelvinwang.info (2026). "Crypto Exchange Proof
    of Reserves Compared (2026)" (kelvinwang.info),
    data fetched 12 December 2026 20:01 UTC, via
    search: Bybit latest snapshot 1 December 2026,
    no liabilities or ratios on the page (balances
    only), Hacken report dated 2 November 2026 on a
    27 October snapshot; Bitget snapshot 12 November
    2026, BTC 127.43%, ETH 103.35%, USDT 114.37%,
    USDC 119.28%. Searches 13 December 2026 found no
    Binance proof refresh, OKX 50th, Bybit 44th,
    Kraken/River report, BCB article 90-B instruction
    or first SPSAV approval; "not found" records the
    search, not an asserted absence.

## Bibliography — additions, research round 166 (13 Dec 2026)

429. Conselho Federal de Contabilidade (CFC) (2026).
    *NBC TA 240 (R2) — Responsabilidade do Auditor em
    Relação à Fraude, no Contexto da Auditoria de
    Demonstrações Contábeis*, approved 17 September
    2026, read directly 13 December 2026
    (www1.cfc.org.br): elaborated in accordance with
    its international equivalent ISA 240 (Ifac);
    applicable to audits of periods beginning on or
    after 1 January 2027 (item 16); management-
    override procedures irrespective of risk
    assessment (item 47); test appropriateness of
    journal entries and other adjustments (item 48);
    audit evidence about the integridade da
    população de lançamentos contábeis e outros
    ajustes throughout the period (item 49(b)),
    period-end selection (49(c)), through-period
    determination (49(d)); manual/top-side
    adjustments and the cost of missing integridade
    evidence (A140); automated tools to determine
    integridade (A147).
430. Contábeis (2026). "CFC muda normas de auditoria
    sobre fraude e continuidade operacional",
    published 30 September 2026, read directly
    13 December 2026 (contabeis.com.br): NBC TA 240
    (R2) and NBC TA 570 (R1) published in the Diário
    Oficial da União 25 September 2026, in force on
    publication, applying to audits of periods
    beginning on or after 1 January 2027; revisions
    follow the international updates; in Brazil the
    applicable texts are the CFC's NBCs.
431. leanprover-community (2026). "Mathlib Downstream
    Status" (leanprover-community.github.io/
    downstream-reports), read directly 13 December
    2026 (second read of the day): runs checked
    2026-12-13, v4.37.0-rc2 still the target for
    caught-up downstreams; cslib incompatible vs
    master-2026-12-13, LeanMachineLearning in error
    vs rc2, compfiles and PrimeCert flagged "new
    incompatibility" vs master-2026-12-13; no
    v4.37.0 stable in rows read.

## Bibliography — additions, research round 174 (13 Dec 2026)

432. CryptoKeyhole (2026). "Live Proof of Reserves:
    Binance, OKX, Bybit" (cryptokeyhole.com), read
    directly 13 December 2026, readings at 16:00 UTC:
    Binance 127,087 BTC at published addresses
    (round 164: 127,289 at 11:00 UTC), covered
    reserves US$ 36.7bn, net flow −US$ 93.2m in
    24 hours, lists dated 4/7 November 2026;
    OKX 178,995 BTC seen, list 31 October 2026;
    Bybit 74,857 BTC seen, list 23 September 2026;
    open-interest ÷ reserves 0.38 Binance, 0.16 OKX,
    0.33 Bybit, 0.95 KuCoin, with the page's own
    lower-bound and margin caveats.
433. defee.me (2026). "How to Read a Crypto Exchange
    Proof-of-Reserves Report" (defee.me), published
    9 December 2026, read directly: Hacken's Bybit
    report, snapshot 1 December 2026 12:00 UTC,
    dated 2 December, 50 assets, networks p. 7,
    all listed assets above 100% p. 36; positive
    customer balances only; Merkle code reviewed
    and reconciled; control by small outgoing
    transactions; loan-liability review referred
    to, pledge/third-party claims left open;
    staking mentioned without amounts/unlocking;
    15 million USDe in transit TON→Ethereum at
    cutoff, both legs verified and counted.
434. StealthEX (2026). "What Is Proof of Reserves?
    How to Read a PoR Report" (stealthex.io),
    11 December 2026, read directly: Binance
    covered assets 10 (31 Oct) → 44 (4 Nov) → 199
    (1 Dec 2026, block 978,255); 1,045 addresses on
    61 networks; BTC 675,639 vs 674,902 owed
    (100.11%), 7,246 BTC with Ceffu; futures
    insurance fund not on PoR page, SAFU BTC
    address absent from 1 December list; verifier
    v1.2.1 for snapshots from August 2026. Searches
    13 December 2026 found no Binance proof refresh,
    OKX 50th, Bybit 44th or new Kraken report;
    "not found" records the search, not an asserted
    absence.

## Bibliography — additions, research round 176 (13 Dec 2026)

435. swaits (2026). *wanderbooks* — operating manual
    (`AGENTS.md`, git.swaits.com/swaits/wanderbooks),
    read directly 13 December 2026: from-scratch
    double-entry engine; exact Decimal money, every
    entry balances exactly, posted entries immutable
    with reversing-entry corrections, reports pure
    functions of the ledger; accounting laws as Lean
    theorems in bookspec (no `sorry`, `Audit.lean`),
    spec pinned by revision in Lean and Cargo
    manifests with a drift test; first formal pass
    (October 2026) findings as recorded in §9.8.22,
    including the Kani 0.68 `copy_from_slice`
    soundness bug (model-checking/kani#4904). Project
    claims, not independently verified here.
436. Atesen Software (2026). "How to test journal
    entries for management override"
    (atesensoftware.com), read directly 13 December
    2026; its sources read 11 December 2026 (IAASB
    ISA 240 (Revised), July 2025; PCAOB staff,
    *Audit Focus: Journal Entries*, January 2025;
    ICAEW journals-testing article, October 2022):
    prove the population complete before selecting
    (49(b)/A140), period-end selection 49(c),
    through-period determination 49(d),
    unpredictability paragraph 43, Appendix 4
    characteristics as ledger-export filters,
    automated tools under A147; effective for
    periods beginning on or after 15 December 2026
    (paragraph 16). Vendor page, recorded as such.

## Bibliography — additions, research round 184 (13 Dec 2026)

437. CryptoKeyhole (2026). Live Proof of Reserves
    (cryptokeyhole.com/proof-of-reserves/), read
    directly, readings 21:00 UTC 13 December 2026:
    Binance 125,687 BTC at published addresses
    (round 174: 127,087 at 16:00 UTC), covered
    reserves US$ 36.6bn, net flow −US$ 173.3m/24h,
    lists still 4/7 November 2026; OKX 179,029 BTC,
    list 31 October 2026; Bybit 74,708 BTC, list
    23 September 2026; open interest ÷ reserves
    Binance 0.38, OKX 0.16, Bybit 0.33, KuCoin 0.94.
438. CryptoRank (2026). "Binance's Bitcoin Reserve
    Ratio Falls Close to 100%: What Does It Mean?"
    (cryptorank.io), published 11 December 2026
    22:36 UTC, read directly 13 December 2026:
    1 December snapshot 100.15% (12 November
    100.05%), 675,939 BTC vs 674,902 owed, surplus
    ~1,037 BTC, 7,246 BTC with third-party
    custodians; customer balances −13,010 BTC
    (−1.89%) 12 November–1 December, not
    necessarily withdrawals; near-100% read as
    full-reserve normal, PoR not establishing
    corporate capital or loss-absorption capacity.
    Searches 13 December 2026 found no Binance
    proof refresh, OKX 50th, Bybit 44th or new
    Kraken report; "not found" records the search,
    not an asserted absence.

## Bibliography — additions, research round 186 (13 Dec 2026)

439. bext (2026). "Formal verification in Lean 4"
    (bext.dev/en/verification), read directly
    13 December 2026: claims 1,441 Lean 4.36.0
    theorems across 111 layers, zero `sorryAx`,
    standard axioms only, Lean modules coupled to
    production Rust/JavaScript via a compiled native
    differential oracle and 61,000+ fuzz cases, drift
    breaking CI. Layer 72 (double-entry accounting
    ledger, 13 theorems): rejects negative or
    zero-cancelling debit/credit lines (Bug #112),
    proves `Assets + Expenses = Liabilities + Equity
    + Income`, preservation under composition and
    reversal. Project claims, not independently
    verified here.
440. Models, Algorithms & Systems (mas.osuslova.pro)
    (2026). "Accounting Invariants as Enforceable
    Checks in a Financial System", read directly
    13 December 2026: five check levels (entry,
    transaction per currency, account, ledger,
    reporting/external reconciliation); PostgreSQL
    `CHECK` cannot carry cross-row balance;
    read-check-write races under `READ COMMITTED`;
    arithmetic convergence proves internal
    consistency, not economic substance.
    Practitioner page, recorded as such.

## Bibliography — additions, research round 194 (13 Dec 2026)

441. CryptoKeyhole (2026). Live Proof of Reserves
    (cryptokeyhole.com/proof-of-reserves/), read
    directly, readings 02:00 UTC 14 December 2026:
    Binance 125,542 BTC at published addresses
    (round 184: 125,687 at 21:00 UTC 13 December),
    covered reserves US$ 36.4bn, net flow
    −US$ 148.9m/24h, lists still 4/7 November 2026;
    OKX 179,084 BTC, list 31 October 2026; Bybit
    74,687 BTC, list 23 September 2026; open
    interest ÷ reserves Binance 0.37, OKX 0.16,
    Bybit 0.32, KuCoin 0.96.
442. TRdesk (2026). "Bitcoin Exchange Reserves: OKX
    and KuCoin Proof of Reserves"
    (trdesk.com/exchange-reserve), read directly
    13 December 2026: collects the exchanges' own
    BTC reports, polls sources every six hours,
    saves corrected versions of a report and shows
    read errors rather than the old value unmarked;
    OKX 49th report 31 October 2026 16:00 UTC,
    169,755.80 vs 156,609.23 BTC (108.39%
    recomputed); KuCoin 30 November 2026
    15:59:59 UTC, 9,417.28 vs 7,981.26 BTC
    (117.99% recomputed), third report accumulated
    since 25 October 2026; "fresh" defined by the
    site as not older than 45 days.
443. Hu Tao (2026). "Will Crypto.com be the next
    FTX? The reserve proof stopped in 2022",
    ChainCatcher, published 8 December 2026
    (chaincatcher.com/en/article/2309816), read
    directly 13 December 2026: last proof of
    reserves the Mazars report signed 9 December
    2022 (data 7 December 2022), ISRS 4400
    agreed-upon procedures, no assurance opinion,
    Malta entity only, 9 tokens / 8 networks,
    liability completeness not independently
    verified, absolute amounts undisclosed, Merkle
    cohort December 2022 only, CRO/VET excluded
    with present-tense promise still on the page
    although Mazars suspended crypto services
    16 December 2022; user claim ~70m then, over
    150m now; no public evidence of insolvency
    stated. Searches 13 December 2026 found no
    Binance proof refresh, OKX 50th, Bybit 44th or
    new Kraken report; "not found" records the
    search, not an asserted absence.

## Bibliography — additions, research round 196 (14 Dec 2026)

444. Falda, Pierre (2026). "Federated Formal
    Verification: Cross-Backend Citation, Cross-Axis
    Convergence, and AI-Orchestrated Proof Dispatch
    for Production Systems", arXiv:2606.02019v1,
    submitted 1 June 2026 (arxiv.org/html/2606.02019v1),
    read directly 14 December 2026 (abstract, §1,
    §4.3–4.4): obligations discharged across TLA+/TLAPS,
    Coq, Lean 4, Why3, Apalache, CBMC and standalone
    Z3, CI re-checking cited theorems under their own
    kernels (`Print Assumptions` / `#print axioms`);
    five financial-arithmetic canonicals each with
    six-axis discharge; ~1,720 + 655 TLAPS obligations
    in settlement/apex modules (author-reported); a
    missing scale-narrowing operator that would have
    over-charged accrued perp funding by 10^12, caught
    by a generated invariant assertion on fixture data;
    correspondence certificates between host obligation
    and cited theorem still human-asserted, named as
    the principal open problem. Figures are the
    author's, not independently verified here.

## Bibliography — additions, research round 204 (14 Dec 2026)

445. CryptoKeyhole (2026). Live Proof of Reserves
    (cryptokeyhole.com/proof-of-reserves/), read
    directly, readings 07:00 UTC 14 December 2026:
    Binance 125,144 BTC at published addresses
    (round 194: 125,542 at 02:00 UTC), covered
    reserves US$ 36.5bn, net flow −US$ 162.6m/24h,
    lists still 4/7 November 2026, statement
    685,732 BTC dated 4 November; OKX 179,184 BTC,
    list 31 October 2026; Bybit 74,740 BTC, list
    23 September 2026; open interest ÷ reserves
    Binance 0.38, OKX 0.16, KuCoin 0.96, Bybit now
    shown as a dash (round 194: 0.32), unexplained
    beside the table.
446. BiaCryptoTrading (2026). "Is Bybit Safe and
    Legit in 2026? Hack, Licences and the Real
    Risks Checked" (biacryptotrading.com), last
    updated 8 December 2026, read directly
    14 December 2026: Bybit's 42nd (snapshot
    24 November 2026) and 43rd (snapshot
    1 December 2026) reports give user balances
    (BTC ~65,200 → ~66,800; ETH ~584,100 →
    ~637,400; USDT ~3.239bn → ~3.01bn; USDe absent
    then ~737m) but no new ratios in this source's
    reading — latest Hacken-verified ratios remain
    the 41st audit's (27 October 2026); homepage
    user figures observed varying 45–73 million in
    one session vs. over 80 million claimed in a
    November 2026 press release (source's
    observation, not verified here).
447. ETH Press (2026). "Crypto.com says it backs
    customer assets 1:1. Its last public reserves
    check dates to 2022" (ethpress.net),
    8 December 2026, read directly 14 December
    2026: confirms the Mazars/ISRS 4400 anatomy of
    round 194 and adds DefiLlama ~US$ 1.882bn in
    Crypto.com wallets on 26 November 2026 (assets
    only) and Citadel Securities' US$ 400m equity
    investment of July 2026 as backing, not
    coverage; Bitget 48th update 30 October 2026,
    115% overall ratio; no public evidence of
    insolvency stated.

## Bibliography — additions, research round 206 (14 Dec 2026)

448. Tang, Shuyang; Chow, Sherman S. M.; Fu, Hongfei;
    Guo, Zihan; Li, Guoqiang (2026). "Staged Multi-step
    UTXO Workflows via Recursive Invariants", *Proc.
    ACM Program. Lang.* 10, OOPSLA2, Article 357
    (October 2026), 25 pages, DOI 10.1145/3839489
    (arXiv:2609.26305v1), read directly 14 December
    2026 (abstract, §1 incl. scope/limitations):
    transaction-level recursive invariants over inputs
    and indexed successor positions, re-checked one
    step later by whichever transaction realises the
    successor; Kleene three-valued semantics deferring
    future-dependent clauses as unknown until checkable;
    sound deduction system for the evaluable one-step
    fragment; no native ledger-wide scan — global
    properties need summaries, commitments or
    authenticated witnesses; safety does not imply
    liveness. Benchmark figures author-reported, not
    reproduced here.

## Bibliography — additions, research round 214 (14 Dec 2026)

449. CryptoKeyhole (2026). Live Proof of Reserves
    (cryptokeyhole.com/proof-of-reserves/), read
    directly, readings 12:00 UTC 14 December 2026:
    Binance 123,874 BTC at published addresses
    (round 204: 125,144 at 07:00 UTC), covered
    reserves US$ 36.3bn, net flow −US$ 129.3m/24h
    and −US$ 7.50bn/7d, lists still 4/7 November
    2026, statement 685,732 BTC dated 4 November;
    OKX 179,546 BTC, US$ 20.0bn, list 31 October
    2026; Bybit 74,872 BTC, US$ 7.82bn, list
    23 September 2026; open interest ÷ reserves
    Binance 0.37, OKX 0.16, KuCoin 0.95, Bybit back
    at 0.32 after the unexplained dash of round 204.
450. Orochi Network (2026). "Crypto Exchanges With
    Proof of Reserves: How They Compare"
    (orochi.network/blog/proof-of-reserves-crypto-exchanges),
    read directly 14 December 2026: construction
    taxonomy (Binance zk-SNARK, OKX zk-STARK,
    Backpack daily recursive Plonky2, Kraken
    accountant-built tree); exchange proof covers
    the exchange's own book at a snapshot, not
    issuer backing of tokens held on it; source-
    honesty gap remains after the construction gap
    is closed; its OKX figure lags (47th, September
    2026) behind the 49th in these docs.
451. CoinHeadsUp (2026). "OKX: fees, licence,
    reserves, incidents" (coinheadsup.com/exchanges/okx),
    data checked 14 December 2026, read directly:
    49th proof recorded as checked 27 November 2026
    from the official page, monthly cadence;
    formula score 7.3/10 (exchanges-rating-v2) with
    89% data completeness printed beside it, a
    missing field counted as the criterion minimum.

## Bibliography — additions, research round 216 (14 Dec 2026)

452. Farchi, Eitan (2026). "Trust the Spec, Not the
    Code: A Specification-First, AI-Assisted Case Study
    in Online Banking", arXiv:2609.07365, 9 September
    2026, read directly 14 December 2026 (abstract,
    §1–§4): natural_math specification as the proved
    artifact, LLM-generated code as regenerable output;
    conservation invariant over the sum of account
    balances, proved and asserted at runtime; runtime
    coverage model ("never violated ≠ covered"); Z
    paired success/failure schemas, invariant over all
    reachable configurations; stated limits — no proof
    that generated code refines the specification, case
    study not controlled experiment, fees/interest
    require a modified invariant.

## Bibliography — additions, research round 224 (14 Dec 2026)

453. CryptoKeyhole (2026). Live Proof of Reserves
    (cryptokeyhole.com/proof-of-reserves/), read
    directly, readings 17:00 UTC 14 December 2026:
    Binance 122,857 BTC at published addresses
    (round 214: 123,874 at 12:00 UTC), covered
    reserves US$ 36.4bn, net flow +US$ 24.3m/24h
    (sign flip vs round 214) and −US$ 7.08bn/7d,
    lists still 4/7 November 2026, statement
    685,732 BTC dated 4 November; OKX 179,413 BTC,
    US$ 20.0bn, list 31 October 2026; Bybit
    74,968 BTC, US$ 7.81bn, list 23 September 2026;
    open interest ÷ reserves Binance 0.37, OKX
    0.16, KuCoin 0.95, Bybit 0.32, unchanged.
454. Phemex (2026). "Phemex December Proof of
    Reserves Reinforces Commitment to Transparency
    as Exchange Marks Seven Years", GlobeNewswire,
    3 December 2026 08:38 ET, read directly
    14 December 2026: December snapshot, eight
    covered assets, headline average reserve ratio
    129.61% (November: 128.98%) — recomputed this
    round as the exact unweighted mean of the
    eight printed per-asset ratios (BTC 100.52%,
    ETH 101.15%, USD-denominated 127.41%, SOL
    147.28%, AVAX 134.68%, TRX 125.19%, XRP
    148.98%, SUI 151.67%); no amounts, no exact
    snapshot instant and no named verifier in the
    release.
455. AutoSignal (2026). "OKX reserves: US$ 25.50B
    total assets on-chain (14 Dec 2026)"
    (autosignal.ai/exchanges/reserves/okx), updated
    17:44 UTC 14 December 2026, read directly:
    US$ 25.50bn over 24 chains / 1,120 public
    wallets (US$ 23.90bn excluding OKB; US$ 1.62bn
    staked included; 177,180 BTC), down from
    US$ 25.73bn on 10 December; assets only, total
    stated as a floor, expressly not proof of
    reserves; two 7-day net-flow figures on one
    page (−US$ 53.13m; −US$ 105.43m on
    full-history chains, 77% of assets).
456. TRdesk (2026). "Bitcoin Exchange Reserves:
    OKX and KuCoin Proof of Reserves"
    (trdesk.com/exchange-reserve), read directly
    14 December 2026 (API data generated
    17:44:57 UTC; last successful source reads
    14:27 UTC): still 49 OKX reports, latest
    31 October 2026 16:00 UTC aged 44.1 days
    against the site's 45-day freshness rule —
    crosses to stale 16:00 UTC 15 December 2026
    unless a 50th report lands; KuCoin
    30 November 2026 aged 14.1 days, 117.99%
    recomputed, unchanged.

## Bibliography — additions, research round 226 (14 Dec 2026)

457. daejunpark.github.io (2026). "You Can Formally
    Verify Your Smart Contract Today. Here's How.",
    lean-defi-guide/part-1, read directly 14 December
    2026 (author name and publication date not stated
    on the page as read): ERC20-like ledger invariant
    totalSupply = sum of balances preserved over
    transfer/mint/burn; ERC4626-like vault price
    property fails under the naive zero-supply 1:1
    fallback (orphan-asset trace: deposit 7, profit 1,
    withdraw 7 leaving 1 asset and 0 tokens, fresh
    deposit 5 priced 1:1); virtual offsets make the
    fallback unreachable and preserve the rate through
    the empty state; stated limit — Lean model
    verified, not deployed bytecode.
458. Journal of Risk and Financial Management (2026).
    "Filtration-Compiled Autoformalization of Dynamic
    Financial Models", 19(10):824, 19 October 2026,
    read directly 14 December 2026 (abstract and §1;
    author names not recovered in this reading,
    recorded as unverified): a formalization that
    enlarges information available at a date can be
    proved correct and still be inadmissible; realised-
    outcome auditing cannot detect look-ahead (one
    history, exponentially many contaminated patterns;
    two scenarios suffice to expose); 2,960 synthetic
    instances, removing information rules lowers
    certified success by 19.8 percentage points and
    declares 91.5% of look-ahead errors valid
    (author-reported); verbatim-quotation grounding
    converts unstated timing conventions into
    abstention naming the missing convention.

## Bibliography — additions, research round 234 (14 Dec 2026)

459. Maketo (2026). "Kraken Bitcoin Reserves Over
    Time" (maketo.com/exchanges/kraken/reserves),
    data as of 14 December 2026, read directly:
    73,077 BTC on matched addresses, up 245.2% over
    31 days (15,876 BTC 14 November; 39,652 BTC
    30 November; cf. 60,330 BTC recorded round 43,
    8 December); level stated as a floor, a step up
    possibly recognition rather than arrival; 101 of
    22,202 matched addresses hold coin; co-spend
    wallet groups hold 3 BTC, net 35 BTC out over
    the past month; expressly not a statement of
    obligations.
460. kelvinwang.info (2026). "Crypto Exchange Proof
    of Reserves Compared (2026)"
    (kelvinwang.info/en/exchanges/proof-of-reserves/),
    data fetched 20:01 UTC 14 December 2026, read
    directly: 12 exchanges, per-coin ratios
    recomputed to two decimals from official raw
    figures, fetched every six hours; frequency/
    method/self-verification/verifier compiled
    24 October 2026 and not updated by fetches;
    missing liabilities shown as missing, no number
    substituted; no ranking by ratio; XT.COM
    4 December, WEEX/HTX 30 November (HTX BTC
    100.31%, ETH 100.03%), BingX ratios only
    14 November, Bybit balances only 1 December.
461. CryptoKeyhole (2026). Live Proof of Reserves
    (cryptokeyhole.com/proof-of-reserves/), read
    directly, readings 22:00 UTC 14 December 2026:
    Binance 124,718 BTC at published addresses
    (round 224: 122,857 at 17:00 UTC), covered
    reserves US$ 36.4bn, net flow +US$ 189.8m/24h
    and −US$ 6.94bn/7d, lists still 4/7 November
    2026, statement 685,732 BTC dated 4 November;
    OKX 179,779 BTC seen, US$ 19.9bn, seen ÷ stated
    111%; Bybit 74,952 BTC, US$ 7.77bn; open
    interest ÷ reserves Binance 0.37, OKX 0.16,
    KuCoin 0.95, Bybit 0.31 (224: 0.32).

## Bibliography — additions, research round 236 (14 Dec 2026)

462. Hall, Bethel; Eiers, William (2026). "FormaFin:
    Verifiable Financial Analysis with Solver-Guided
    Reinforcement Learning", arXiv:2611.28881,
    submitted 21 November 2026, read directly
    14 December 2026 (abstract): small open language
    models trained to translate financial rules into
    reusable SMT formulas, solver-computed rewards
    from numerical thresholds in the rules; corporate
    loan-monitoring benchmark of 143 loan agreements
    and 2,527 questions (compliance, earnings cushion,
    debt capacity); author-reported 94.8% accuracy
    for a 7B formalizer, 92.6–96.8% across three model
    families, 95.6–99.7% detection of errors in other
    models' analyses; confidential data favouring
    small local models stated as a motive.

## Bibliography — additions, research round 244 (15 Dec 2026)

463. CEX Compare (2026). "Crypto Exchange Proof of
    Reserves 2026: 15 of 21 Publish Figures, 4 Name
    an Auditor" (cex-compare.com/en/insights/
    proof-of-reserves-landscape/), published
    16 October 2026, updated 14 December 2026,
    data checked 5 December 2026, read directly
    15 December 2026: 15/21 publish recorded
    figures, 2 state they publish unrecorded, 4 no
    confirmed disclosure; of 15, 11 Merkle, 2 ZK,
    2 attestation, 8 monthly, 4 name an auditor,
    3 disclose a total ratio; BTC median 119.8%
    mixing 2022/2024 snapshots with current ones;
    Binance row still November 2026.
464. Philidor Analytics (2026). "Proof of reserve"
    (analytics.philidor.io/por), API checked
    04:11 UTC 15 December 2026, read directly:
    6 issuers, comparable ratios 3/6, partial
    denominator withheld rather than shown as
    100% coverage, stale evidence fails closed
    (Tether evidence 7.1 days old, coverage 0%),
    Circle 100.25% on issuer-reported evidence.
465. CryptoKeyhole (2026). Live Proof of Reserves,
    readings 03:00 UTC 15 December 2026 via search
    extract: Binance 126,061 BTC / US$ 36.1bn,
    OKX 179,900 BTC / US$ 19.7bn, Bybit
    75,021 BTC / US$ 7.66bn at published addresses.

## Bibliography — additions, research round 246 (15 Dec 2026)

466. FreshPorts (2026). "math/lean4: Theorem prover and
    functional language for math (new gen)"
    (freshports.org/math/lean4/), read directly
    15 December 2026: commit 21a3e0ab, 15 December 2026
    01:30:48, "math/lean4: update 4.36.0 → 4.37.0"
    (Yuri Victorovich); prior 4.36.0 update
    16 November 2026. Downstream packaging record;
    Lean FRO release page not read this round.
467. Certora (2026). "AutoProver vs. a Human-Written
    Aave v4 Specification" (certora.com/blog/
    autoprover-aave-v4-hub-formal-verification),
    published 20 August 2026, updated 27 November 2026,
    read directly 15 December 2026: AutoProver
    independently produced solvency floor, aggregation
    and field-bound invariants (hand-written P-04/P-05/
    P-06 basis), 104 rules total; monotonicity half of
    P-06 formalized, proof unfinished within budget;
    M-01 rounding-path disagreement broke monotonicity
    only, M-02 broke both. Vendor source.

## Bibliography — additions, research round 254 (15 Dec 2026)

468. The Crypto Times (2026). "NCA Urges CFTC to
    Restrict Crypto Exchanges From Lending Customer
    Assets" (cryptotimes.io/2026/12/15/nca-urges-cftc-
    to-restrict-crypto-exchanges-from-lending-customer-
    assets/), 15 December 2026, read directly:
    National Cryptocurrency Association comment
    letter of 14 December 2026 to the CFTC asking
    for segregated fully-paid customer assets,
    separate withdrawable consent for lending/
    rehypothecation, and independently verified
    proof of reserves measured against customer
    liabilities, standard format, plain-language
    limitations; no method/frequency prescribed;
    CFTC advance notice Oct 2026; no binding rule.
    Primary letter not read this round.
469. Decentradge (2026). "MEXC consolidates reserve
    and compliance disclosures ahead of US transfer
    restriction" (decentradge.com/2026/12/14/mexc-
    consolidates-reserve-and-compliance-disclosures-
    ahead-of-us-transfer-restriction/), published
    14 December 2026, read directly: updated Proof
    of Trust page, ratio stated above 100%, monthly
    independent audits claimed, Guardian Fund
    US$ 100m + 2,000 BTC with published addresses,
    Futures Insurance Fund separate; FinCEN
    Section 9714(a) order effective date moved
    4 December 2026 to 9 January 2027, disputed.
    Trust page itself not read this round.
470. KriptoTech News (2026). "How to read a stablecoin
    reserve report, line by line" (kriptotech.news/
    articles/how-to-read-a-stablecoin-reserve-report),
    published 8 December 2026, updated 13 December
    2026, read directly: Circle circulation derived
    with named exclusions (allowed-but-not-issued,
    access-denied, pending burns, deprecated-chain
    frozen); Tether liability definition; buffer
    arithmetic; Deloitte one-inequality vs BDO
    full-table scope; GENIUS Act §4 and MiCA
    arts. 36/54 summaries as stated there.

## Bibliography — additions, research round 256 (15 Dec 2026)

471. Certora (2026). "Lusterna: Open-Source Solana
    Formal Verification in Lean 4" (certora.com/blog/
    lusterna-solana-formal-verification-lean), read
    directly 15 December 2026; no publication date in
    page extract, release already reported by
    Colosseum Codex 10 December 2026: MIT, Solana
    Foundation support; agents + Charon/Aeneas to
    Lean 4, kernel-checked proofs, no sorryAx / no
    agent axioms, hypotheses restricted to function
    surroundings and listed; ToyVault 4 proved
    (incl. solvency, assets-per-share monotonicity)
    + 1 refuted (zero-share vault holding rewards
    blocks deposits), ~20–30 min, ~US$ 5–10 tokens.
    Vendor source, not reproduced.
472. Leanprover Community (2026). "Mathlib Downstream
    Status" (leanprover-community.github.io/
    downstream-reports/), read directly 15 December
    2026: rows checked 2026-12-15 target Mathlib
    v4.37.0-rc2 as next release tag; stable pairing
    with Lean 4.37.0 (FreeBSD port, entry 466) not
    shown closed on this dashboard.
473. zhivkoto / Certora (2026). "[ARFC] Certora <>
    Aave Security Partnership 2026–2027", Aave
    governance forum reply, 14 December 2026, read
    directly 15 December 2026: since 9 Nov 2026,
    5 security reviews, 2 FV assignments + 1 FV fix;
    proposal 4.25 FTE for US$ 2.1m (previous 4.5 FTE,
    US$ 2.39m). Proposal, vendor-stated.

## Bibliography — additions, research round 290 (16 Dec 2026)

474. KuCoin News (2026). "Bloomberg Estimates
    Tether's Excess Reserves Fell 76% Amid
    Sell-Off" (kucoin.com/news/flash/bloomberg-
    estimates-tether-s-excess-reserves-fell-76-
    amid-sell-off), published 15 December 2026
    18:40 UTC, read directly: Bloomberg 15 December
    estimate, excess reserves down ~US$ 6.06bn
    (~76%) from US$ 7.95bn (end-September) to
    ~US$ 1.9bn at sell-off lows, holdings assumed
    unchanged, ratio 104.34% to ~101.03% on the
    September balance sheet; Tether response
    without updated breakdown. Bloomberg original
    not read.
475. Exchange Critique (2026). "What crypto
    exchanges show as proof of reserves"
    (exchangecritique.com/explained/proof-of-
    reserves/?country=all), feed read 17 November–
    15 December 2026, read directly 16 December
    2026: 51 graded exchanges — 33 no proof of
    reserves, 15 own report, 3 outside-auditor
    checked; 6 publish a ratio (100%–118%); most
    rows "Unknown" for reserves against client
    balances.
476. Coin Forge Hub (2026). "How to read a
    stablecoin reserve report under the FDIC's
    final GENIUS Act rule" (coinforgehub.com/2026/
    12/14/how-to-read-a-stablecoin-reserve-report-
    under-the-fdics-final-genius-act-rule/),
    14 December 2026, read directly: FDIC final
    rule published 14 December 2026, effective
    18 January 2027, forms comment to 13 January
    2027; public monthly vs non-public weekly
    (PS-01) reporting; shortfall notice to the
    supervisor only.
477. ad-hoc-news.de (2026). "Canton price: cLTC
    launches on Canton MainNet" (ad-hoc-news.de/
    boerse/news/marktberichte/canton-price-cltc-
    launches-on-canton-mainnet/70675610), reporting
    EIN Presswire, read directly 16 December 2026:
    cLTC launched 15 December 2026, 1:1 Litecoin
    reserve claim, continuous attestation via
    issuer proof-of-reserve engine, multi-signature
    reserve. Announcement and engine not read.

## Bibliography — additions, research round 292 (16 Dec 2026)

478. Lean Focused Research Organization (2026).
    Announcement post, 16 December 2026 00:15 UTC
    (bsky.app/profile/lean-lang.org/post/3n4qopkspas2d),
    seen via search extract 16 December 2026, page not
    read directly this round: "Lean 4.37.0 is out with
    376 changes"; vcgen join points avoid per-branch
    blowup after if and match, grind gains a branches
    option and clearer failure messages, new epr
    tactic solves EPR problems. Release notes linked
    from the post were not read this round.
479. Leanprover Community (2026). "Mathlib Downstream
    Status" (leanprover-community.github.io/
    downstream-reports/), seen via search extract
    16 December 2026 (crawl under one hour old), page
    not read directly this round: rows checked
    2026-12-16 target Mathlib v4.37.0 (stable, no rc
    suffix) with add-combi, cam-combi, flt-regular,
    mean-fourier and PFR compatible; cslib flagged
    "new incompatibility" and incompatible against
    v4.37.0, PrimeCert likewise incompatible, other
    rows still targeting v4.37.0-rc2. Closes the
    stable-pairing question left open at entry 472.

## Bibliography — additions, research round 300 (16 Dec 2026)

480. OnchainBeat (2026). "Upbit proof of reserves
    shows 180,649 BTC held for users"
    (onchainbeat.com/news/2026/12/upbit-proof-of-
    reserves-shows-180-649-btc-held-for-users/),
    published 16 December 2026 08:54 UTC, read
    directly: report published 16 December,
    measured 1 December 2026, 25 assets; BTC
    180,649 in customer wallets vs 180,554 user
    balances (100.05%); overall 103.69% including
    the company's own coins at its own won prices,
    unchanged from 1 November; BDO Sunghyun
    agreed-upon procedures 30 November–14 December,
    no assurance expressed, no wallet addresses
    listed; 10 December move of 186,000 BTC to 11
    new cold addresses unmatchable to the report.
    Korean-language report not read.
481. ReserveWatch (2026). "Attestation vs audit vs
    proof of reserves" (thereservewatch.com/learn/
    attestation-vs-audit-vs-proof-of-reserves),
    updated 16 December 2026, read directly:
    "proof of reserves" is not a defined term in
    ISA/ISAE/ISRS/AICPA AT-C; in practice a dated
    report, a live feed, or an inclusion scheme;
    registry carries an explicit engagement-type
    field and prints "Not stated on file" rather
    than guessing.

## Bibliography — additions, research round 302 (16 Dec 2026)

482. Lean Focused Research Organization (2026).
    "Lean 4.37.0 (2026-12-14)", release notes
    (lean-lang.org/doc/reference/latest/releases/
    v4.37.0/), read directly 16 December 2026, with
    the announcement post of 16 December 2026
    (bsky.app/profile/lean-lang.org/post/
    3n4qopkspas2d) also read directly: 376 changes
    (71 features, 161 fixes, 7 refactorings,
    1 documentation, 109 performance, 4 test suite,
    23 other); Mathlib build about 24% faster than
    with Lean 4.36; `vcgen +jp` join points opt-in,
    `vcgen` still experimental; `grind` `branches`
    option (1024 default) replacing 9 splits per
    branch; new `epr` tactic via `bv_decide`, 769 of
    792 EPR verification conditions in Veil's
    examples, finite counterexample models.
    Closes the extract-only limit of entry 478.
483. Leanprover Community (2026). "Mathlib Downstream
    Status" (leanprover-community.github.io/
    downstream-reports/), read directly 16 December
    2026: add-combi, cam-combi, flt-regular,
    mean-fourier and PFR compatible against Mathlib
    v4.37.0 (checked 2026-12-16); PrimeCert pinned
    v4.37.0-rc2, incompatible against v4.37.0 (last
    known good 47177e5, first known bad 7170c59,
    bump +212); hex-dev validation error against
    v4.37.0; compfiles compatible against master
    d9b52be, past the release; cslib shown only as
    "Not shown — no commit-distance data", so the
    extract-based "new incompatibility" wording of
    entry 479 is not confirmed by the primary page.
484. Liebreich Software (2026). "Formal Fixed-Point &
    2^k-Boundary Invariant Proof (2026)"
    (liebreichsoftware.com/research/fixed-point-
    invariant-proof-2026/), published 15 December
    2026, read directly: vendor note (audit-service
    marketing, claims not reproduced) stating the
    closed-cycle discipline — a single-leg rounding
    anomaly is a solvency defect only if a closed
    roundtrip cycle yields Δnet > 0; prove the
    roundtrip invariant with rounding asymmetry
    favouring the pool; vendor-reported 4,498/4,498
    bit-exact vectors, 0 profitable cycles in 50,000
    boundary probes, drift ≤341 wei.

## Bibliography — additions, research round 310 (16 Dec 2026)

485. Banco Central do Brasil (2026). Resolução
    BCB nº 629, 15 December 2026, on submission
    of information on custodied virtual assets,
    client obligations, proofs of reserves and
    staking (regalert.today/document/bcb-
    resolution-no-629-submission-of-information-
    on-custodied-virtual-assets-clie-03f7d0bc-
    f40d-4581-bc32-892653551fc2), full text read
    directly in English translation
    16 December 2026; BCB Portuguese page not
    read directly this round: in force
    1 January 2027 (art. 21); per-asset verifiable
    proof-of-reserves statements (art. 1, III);
    on-chain balance per asset at least client
    obligations plus own treasury position,
    assessed in quantity (art. 6, §2); wallet
    address, network, key controller, ownership
    and staking use reported, no duplicate
    address per asset/network, contracted-
    custodian addresses exclusively linked and
    on-chain verifiable (art. 6, §§1, 3, 4);
    individual client reporting at US$ 10,000
    stock or gross flow, splitting prohibited
    (art. 5); backing liquidity levels 1–4 by
    least liquid asset, level 1 up to 93-day
    government securities, reporting only
    (arts. 3, 10); monthly January–July 2027,
    daily for all covered institutions from
    1 August 2027 (arts. 11–12); form/channel/
    code tables still to be set (art. 20).
486. Anvesan News (2026). "Brazil's central bank
    sets reporting rules for custodied virtual
    assets, proofs of reserves and staking"
    (anvesan.org/news/bcb-virtual-asset-custody-
    proof-of-reserves-reporting), published
    16 December 2026, read directly: corroborates
    adoption 15 December, entry into force
    1 January 2027, US$ 10,000 individualisation,
    daily reporting from 1 August 2027, five-year
    records and responsible director.
487. Investech / Portal do Bitcoin (2026).
    "Banco Central publica novas regras para
    monitorar reservas e investidores de
    criptomoedas" (investech.com.br/2026/12/16/
    banco-central-publica-novas-regras-para-
    monitorar-reservas-e-investidores-de-
    criptomoedas/), published 16 December 2026,
    read directly: off-chain/on-chain
    reconciliation with wallet addresses, networks
    and key controllers; per-asset sufficiency
    including own treasury (1,000 client BTC plus
    100 treasury BTC requires 1,100 shown);
    third-party custodians abroad included; no
    duty of public disclosure of the proofs;
    monthly January–July 2027, daily from
    1 August 2027 including weekends/holidays.
488. MEXC via Chainwire (2026). "MEXC Releases
    December 2026 Proof of Reserves, Confirming
    Solid Backing for User Assets"
    (tradingview.com/news/chainwire:
    97e959c1d094b:0-mexc-releases-december-2026-
    proof-of-reserves-confirming-solid-backing-
    for-user-assets/), published 16 December 2026
    10:00 UTC, read directly: ratios 411% BTC,
    134% USDC, 130% USDT, 111% ETH attributed to
    Hacken's December report; monthly publication
    and user inclusion verification claimed;
    Guardian Fund 100 million USDT and 2,000 BTC
    with public addresses; no snapshot date, no
    reserve/liability amounts and no engagement
    type stated in the release.

## Bibliography — additions, research round 312 (16 Dec 2026)

489. Delegate (2026). "Gemini 4's 3D quantum memory
    Lean proof, audited" (dlgt.io/blog/gemini-4-
    passive-quantum-memory-lean-audit), published
    16 December 2026, read directly: 132,925 lines of
    Lean 4.35.0, 233 files, commit 469790f, Mathlib
    56a00585; zero sorry outside challenge stubs and
    zero proof-escape hits; comparator sets
    "enable_nanoda": false, so no independent kernel
    replay; review status "author-verified", absent
    from the Palomar registry; combined theorem in
    unpublished Part II; trust boundary 2,219 lines
    (1.7%); cites ChemLean (arXiv:2612.24774v1,
    15 December 2026, not read directly) finding 2 of
    41 compiling axiom-clean relations failing to
    express their intended statements.
490. DATFX Labs (2026). "Lean 4 for Financial Analysis
    Agents: Architecture & Guardrails" (datfxlabs.com/
    en/posts/lean-4-financial-analysis-agents-
    deterministic-proofs), 15 December 2026, read
    directly: vendor synthesis recorded as claims —
    proof-search/proof-checking split, gate never
    trusting proposer-supplied balances, integer
    cross-multiplication with positivity guards,
    verdict receipts binding proposal hash, snapshot
    id, policy digest and verdict; single-use
    approvals and attenuating delegation.

## Bibliography — additions, research round 320 (16 Dec 2026)

491. Brasil Bitcoin (2026). "Prova de Reservas da
    Brasil Bitcoin: como ler e conferir"
    (brasilbitcoin.com.br/blog/
    prova-de-reservas-brasil-bitcoin/), published
    10 December 2026, updated 15 December 2026,
    read directly: Report #1, position
    10 December 2026 00:00 Brasília, 208 assets,
    per-asset client balances and reserves
    (BTC 101.77%, USDT 116.97%, ETH 100.6%,
    XRP 100.25%, USDC 106.79%, SOL 102.02% on
    the six headlined assets); denominator net
    of credit granted to clients, client debts
    not counted as reserves; on-chain addresses
    downloadable, custodian amounts reported;
    unobserved assets labelled, sub-100%
    coverage warned with estimated divergence
    in reais; Merkle inclusion receipts and
    zk-SNARK sum proof, public verifier; stated
    limits — snapshot, not solvency, not an
    audit, balances do not prove key control.
492. BitNotícias (2026). "Brasil Bitcoin anuncia
    prova de reservas com 208 criptomoedas"
    (bitnoticias.com.br/regulacao/
    brasil-bitcoin-material-fiscalizacao-
    exchange/), published 10 December 2026, read
    directly: first proof announced the same day
    a court-appointed independent observer was
    ordered, ten days after administrators were
    ordered to produce a proof of reserves under
    a daily fine; full compliance of the report
    with that order unconfirmed; figures and
    Merkle/zk-SNARK method as in entry 491.
493. Crypto Lived (2026). "OKX moves cold-storage
    assets to addresses with unexposed public
    keys" (cryptolived.com/2026/12/15/
    okx-moves-cold-storage-assets-to-addresses-
    with-unexposed-public-keys/), published
    15 December 2026 20:09 UTC, reporting
    crypto.news of 16 December 2026, read
    directly: cold-storage migration to
    unexposed-public-key addresses begun, amount
    and completion undisclosed, monthly
    proof-of-reserves publication continuing
    during migration; November report US$ 33.87bn
    across 21 assets, BTC 169,755 held against
    156,609 client balances (108%), exposed-key
    share unstated; ~US$ 10 million per
    wallet/key suggested, not confirmed as a cap.

## Bibliography — additions, research round 321 (17 Dec 2026)

494. Coelho, R. (2026). "A Formally Verified Library
    of Mathematical Finance in Lean 4"
    (arXiv:2606.01356), November 2026 version, read
    directly: about 158,000 lines, no sorry; 804
    benchmark results — 766 full, 18 library wrappers,
    20 reduced cores, 0 placeholders; four faithfulness
    tiers with per-entry scope disclosure; axiom pins
    on 1,111 distinct constants; vacuity failure
    (arbitrage-free tree for every n, false at n = 0)
    invisible to mechanical gates, fixed with a
    satisfiability witness; artifact release v1.11.0.
495. Crypto Briefing (2026). "Axiom's AI agents prove
    OpenSSL's TLS 1.3 client matches its
    specification" (cryptobriefing.com/axiom-ai-
    proves-openssl-tls-client/), reporting an
    announcement of 16 December 2026, read directly:
    over 11 million lines of machine-checked Lean 4
    proofs in under a month, WebAssembly binary from
    the client's C code (about 345,000 lines) checked
    against a human-readable specification of about
    14,000 lines; described as the first formal proof
    of functional correctness for that client;
    repository `lean-openssl` open. Announcement
    claim, not independently verified this round.

## Bibliography — additions, research round 330 (24–25 Dec 2026)

496. OKX (2026). "Proof of Reserves"
    (okx.com/proof-of-reserves), 50th report,
    snapshot 3 December 2026 00:00 UTC+8, read
    via search results 24 December 2026 and
    reconfirmed 25 December 2026: US$ 29.92bn
    across 21 assets, US$ 25.13bn in BTC, ETH,
    USDT and USDC; BTC 108% (192,407 wallet —
    185,933 own wallets + 6,474 third-party
    custody — against 177,717 user); ETH 100%
    (2,085,319 against 2,082,188); USDT 106%;
    USDC 103%; liability side by zk-STARK.
    Against the 49th report (1 November 2026):
    user BTC +13.48%, ETH +8.62%, USDT −1.87%;
    declared dollar total US$ 33.87bn → 29.92bn.
497. Binance (2026). "Proof of Reserves",
    snapshot 1 December 2026 00:00 UTC, BTC
    block 978255, report ID PR01DEC26, 199
    assets; official page script-rendered, NOT
    read directly this round — figures via
    secondaries citing it (BSCN / CryptoCompass,
    8 December 2026; CoinPopBit, 22 December
    2026; Jason-Finance, checked 21 December
    2026): BTC ratio disputed by perimeter —
    100.11% wallets only (675,638.804 /
    674,902.034) vs. 100.15% including 7,245.59
    BTC in third-party custody; ETH 100.58%,
    USDT 102.80%, USDC 100.16%, BNB 100.23%.
    Recorded unresolved in the primary.
498. The Merkle (2026). "Merkle Proof Generator
    and Checker, with Proof of Reserves",
    updated 24 December 2026; GemsEconomy
    (2026), 21 December 2026; and a third
    secondary of 21 December 2026 on the 50th
    report — all reporting that OKX no longer
    publishes public keys / address signatures
    and its public tool no longer verifies
    address balances or wallet ownership, only
    client inclusion and the zk-STARK liability
    sum. Secondary reports; NOT confirmed on
    the primary page this round.

## Bibliography — additions, research round 331 (25 Dec 2026)

499. Waits, S. (2026). wanderbooks,
    `docs/verification.md` at tag v0.1.2
    (git.swaits.com/swaits/wanderbooks),
    "Last Updated: 9 days ago" when read
    25 December 2026 (about 16 December 2026);
    original patch "prove the accounting laws
    (Kani + Lean)" of 13 October 2026. Three
    layers: Kani bounded model checking of the
    Rust kernel (up to 4 lines, 3 accounts,
    amounts to 2^40); Lean 4 laws unbounded;
    proptest bridge (Decimal engine kernel vs.
    Kani-proved i64 kernel, independent i128
    reference, 2,000 random cases per
    property). New against earlier readings:
    the Lean model lives once, in bookspec
    (`bookspec/lean/`, namespace `Bookspec`,
    decision D-69); `verify/lean` requires it
    at the same pinned revision as the Rust
    checker and holds no copy.
