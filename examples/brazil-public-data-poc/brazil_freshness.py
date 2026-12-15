#!/usr/bin/env python3
"""BankProof Brazil public-data PoC — freshness monitor + aggregate
reconciliation. Honest about its limits (printed on every run):

- National aggregates only; no per-bank data.
- No completeness: it cannot say whether a bank omitted an account.
- Monthly, not daily (SGS/MED/FGC are monthly; only the SPI daily
  series is daily, and it counts interbank Pix, ~90% of the arrangement).
- With current public data, the best verifiable proxy is a freshness
  monitor + monthly aggregate reconciliation, NOT a daily per-bank proof.

Sources (all public, already used by the research rounds):
- BCB SGS API: https://api.bcb.gov.br/dados/serie/bcdata.sgs.{code}/dados
  (M1 27791; components 27789/27790; averages 27788/1785; K 7534)
- BCB Olinda, Pix_DadosAbertos v1 (OData):
  https://was-p.bcnet.bcb.gov.br/olinda/servico/Pix_DadosAbertos/versao/v1/odata/EstatisticasFraudesPix
  (MED monthly series; SPI service: PixLiquidadosAtual, PixDisponibilidadeSPI)
- FGC publications page: NO machine-readable API is cited in the project;
  FGC status below is a manual registry input (see FGC_MANUAL below),
  never presented as a live fetch.
- DASFN Pilar 3 (Olinda, resource `pilar3`, docs/03 §3.4.3): endpoint
  path to be confirmed against the BCB Olinda service catalogue before
  use; listed here as TO-CONFIRM, not as a working URL.
"""
import hashlib
import json
import urllib.request
from datetime import date

SGS = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{code}/dados/ultimos/{n}"
MED = ("https://was-p.bcnet.bcb.gov.br/olinda/servico/Pix_DadosAbertos/versao/v1/"
       "odata/EstatisticasFraudesPix?$top=1&$orderby=MesAno%20desc")
# Manual registry: the FGC publishes no API; whoever runs the PoC records
# what the publications page shows, with the check date. Never auto-filled.
FGC_MANUAL = {
    "last_balance": "2026-08",
    "last_census_base": "2026-08",
    "checked_at": "2026-12-09T14:37-03:00",
    "note": "4th consecutive live confirmation (round 65); Sep/Oct/Nov 2026 absent.",
}

EXPECTED = {"M1": 27791, "M1_PAPER": 27789, "M1_DEMAND": 27790,
            "M1_AVG": 27788, "BASE_AVG": 1785, "K": 7534}


def fetch_json(url):
    with urllib.request.urlopen(url, timeout=30) as r:
        raw = r.read()
    return json.loads(raw), hashlib.sha256(raw).hexdigest()


def sgs(code, n=1):
    data, digest = fetch_json(SGS.format(code=code, n=n))
    return data, digest


def check_m1():
    """M1 = paper money in the hands of the public + demand deposits,
    within R$ 1 million (rounding). K = average M1 / average base, never
    end-of-period. Returns (status, detail)."""
    m1, d1 = sgs(EXPECTED["M1"])
    paper, _ = sgs(EXPECTED["M1_PAPER"])
    demand, _ = sgs(EXPECTED["M1_DEMAND"])
    m1_avg, _ = sgs(EXPECTED["M1_AVG"])
    base_avg, _ = sgs(EXPECTED["BASE_AVG"])
    k_pub, _ = sgs(EXPECTED["K"])
    last = m1[0]["data"]
    total = int(m1[0]["valor"])  # R$ thousands
    parts = int(paper[0]["valor"]) + int(demand[0]["valor"])
    k_calc = int(m1_avg[0]["valor"]) / int(base_avg[0]["valor"])
    ok_sum = abs(total - parts) <= 1000
    ok_k = abs(k_calc - float(k_pub[0]["valor"].replace(",", "."))) < 0.01
    status = "FRESH" if (ok_sum and ok_k) else "MISMATCH"
    return status, {
        "last_observation": last, "M1_R$_thousands": total,
        "components_sum_R$_thousands": parts, "sum_ok_within_R$1m": ok_sum,
        "K_published": k_pub[0]["valor"], "K_from_averages": round(k_calc, 4),
        "K_ok": ok_k, "payload_sha256_M1": d1,
    }


def main():
    print("BankProof Brazil public-data PoC — freshness + reconciliation")
    print("LIMITS: national aggregates only; no per-bank data; no completeness;")
    print("monthly, not daily. Best verifiable proxy with current public data.")
    status, detail = check_m1()
    print(f"SGS M1: {status} — last {detail['last_observation']}, "
          f"M1 R$ {detail['M1_R$_thousands']:,} thousands")
    print(f"  components sum ok (±R$1m): {detail['sum_ok_within_R$1m']}; "
          f"K published {detail['K_published']} vs from averages "
          f"{detail['K_from_averages']} (ok: {detail['K_ok']})")
    print(f"  payload sha256: {detail['payload_sha256_M1']}")
    try:
        med, digest = fetch_json(MED)
        print(f"MED (Olinda): fetched, sha256 {digest[:16]}… — "
              "compare with the stored payload hash to detect revision.")
    except Exception as e:  # noqa: BLE001 — PoC must degrade, not crash
        print(f"MED (Olinda): UNREACHABLE ({e}) — status UNKNOWN, not FRESH.")
    print(f"FGC (manual registry): balance {FGC_MANUAL['last_balance']}, "
          f"census {FGC_MANUAL['last_census_base']} — STALE "
          f"(checked {FGC_MANUAL['checked_at']}).")
    print("DASFN Pilar 3: endpoint TO-CONFIRM against the Olinda catalogue; "
          "catalogue proves declarations, not delivery.")


if __name__ == "__main__":
    main()
