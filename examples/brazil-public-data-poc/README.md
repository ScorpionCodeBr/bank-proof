# Brazil public-data PoC

A freshness monitor and aggregate reconciler over public Brazilian
data — SGS monetary aggregates, the MED fraud-dispute series, the SPI
daily Pix series. It demonstrates the ceiling, not the proof: with
current public data, the best verifiable proxy is a freshness monitor
plus monthly aggregate reconciliation, not a daily per-bank proof.
Run: `python3 brazil_freshness.py`. No real bank data; no customer
data; nothing in this PoC touches `src/bankproof/ratios.py`.
Limits printed on every run: national aggregates only; no per-bank
data; no completeness; monthly, not daily. The FGC status is a manual
registry input (the FGC publishes no API); the DASFN endpoint is
marked TO-CONFIRM against the BCB Olinda service catalogue.

## What it demonstrates

Brazil is the proof of the lag, not of "real-time": the BCB publishes
aggregates with ~4 weeks of lag (October 2026 published 27 November
2026) and revises them after publication; the MED series is published
30 days after month-end and was revised twice within 9 hours on
9 December 2026; the FGC has published nothing since August 2026.
This PoC shows what public data can verify today — freshness and
aggregate arithmetic — and what it cannot: no per-bank data, no
completeness, no daily per-bank proof.

## How to swap in live public data (no synthetic data in this PoC)

This PoC fetches live public aggregates — no synthetic data is used.
If a source is unreachable at run time, the script says so (MED:
UNREACHABLE, status UNKNOWN) instead of inventing a value. To run it
against a saved payload instead of the live APIs (e.g. offline or in
CI), replace `fetch_json` with a loader over local files and record
the payload SHA-256 next to each file — the revision-detection logic
(compare the stored hash with the fresh fetch) is unchanged. The FGC
row is a manual registry by design: the FGC publishes no API, so the
operator records what the publications page shows, with the check
date, in `FGC_MANUAL` — never auto-filled, never presented as a live
fetch.

## Limitation recorded

The MED (Olinda) fetch may be unreachable from some networks; the
script degrades to UNKNOWN for that row rather than failing. The DASFN
Pilar 3 endpoint remains TO-CONFIRM against the BCB Olinda service
catalogue (docs/03 §3.4.3) and is not fetched. The FGC status is a
manual registry input dated 2026-12-09, not a live fetch.
Observed in this environment (09/12/2026): the SGS API answers
normally, but one run returned an empty body for series 27790
(transient — the re-run succeeded); the Olinda host
(`was-p.bcnet.bcb.gov.br`) closes the connection without responding,
from this VM, with or without a browser User-Agent — so the MED row
reports UNREACHABLE here. Neither failure is papered over: the script
prints the failure and keeps exit code 0 only because the degradation
path is the designed behaviour for the MED row.
