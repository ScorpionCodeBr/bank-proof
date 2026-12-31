# 11 — Cybersecurity: banks, the proof system, and the attack that corrupts the ledger

## 11.1 Why cybersecurity belongs in a solvency project

A bank can be solvent on paper and insolvent in reality for two
reasons: its numbers are wrong, or its numbers were *made*
wrong. The second is a cybersecurity problem, and the literature
now treats it as a financial-stability problem, not an IT problem.

- **IMF (2024), *Global Financial Stability Report*, April 2024,
  Chapter 3** (Natalucci, Qureshi & Suntheim): cyberattacks have
  more than doubled since the pandemic; financial firms account
  for nearly one-fifth of reported cyber incidents, and banks are
  the most exposed; direct losses to financial firms totalled
  almost US$ 12bn since 2004 and US$ 2.5bn since 2020; the size
  of extreme losses has more than quadrupled since 2017, to
  US$ 2.5bn. The IMF finds no significant "cyber run" yet, but
  modest, persistent deposit outflows at smaller US banks after
  a cyberattack — the Diamond–Dybvig mechanism (§9.2) triggered
  by a cyber event. Only about half of countries surveyed had a
  national, financial-sector-focused cybersecurity strategy.
- **FSB (2024), *2024 FSB Annual Report*:** follow-up on the
  March 2023 banking turmoil and on operational resilience,
  including third-party dependencies.
- **IBM, *Cost of a Data Breach Report 2024*:** average breach
  cost in financial services US$ 6.08m, 22% above the global
  average — the sector is both the most attacked and the most
  expensive to breach.
- **Regulation (EU) 2022/2554 (DORA)**, in force 17 January 2025:
  mapping of critical functions, ICT third-party registers,
  resilience testing, major-incident reporting.

The standing example of a non-attacker systemic event is the
**July 2024 CrowdStrike faulty update**: ~8.5 million Windows
endpoints failed to boot after a defective, automatically pushed
update — no attacker, sector-wide outage in hours, an estimated
US$ 5bn in losses for Fortune 500 firms. A proof system that
depends on a single vendor, a single cloud, or a single
signing key has the same shape of risk.

## 11.2 Threats to a bank's numbers (and to BankProof)

The countermeasures in this table presuppose the append-only,
hash-chained, externally anchored publication log of docs/06
§5 — and since R5 that log is **mandatory, not optional**. An
earlier version of docs/06 called the external log optional;
that was an internal contradiction in the project, resolved by
R5 in favour of this section: without the mandatory log, the
rows below that say "the log shows…" would be assuming the very
thing the architecture left out. Every row that invokes the log
invokes a requirement, not an assumption.

| Threat | Solvency effect | BankProof countermeasure |
|---|---|---|
| Ransomware encrypts the core banking system | Bank cannot prove anything; deposits frozen; run risk | Proof objects are published *before* the attack into the mandatory append-only, hash-chained transparency log held outside the core system (docs/06 §5); the last good snapshot is public and timestamped — the log, not the bank, is what survives the attack |
| Attacker alters the general ledger | False solvency: assets inflated, liabilities hidden | Hash-chained snapshots + custodian/central-bank reconciliation: a rewritten ledger breaks the chain and disagrees with independent sources |
| Attacker steals the bank's signing key | Fake proof objects published | Key rotation (90 days, published calendar), multi-signature publication (bank + auditor, 2-of-2), public key transparency log with 1-of-2 revocation in ≤ 4h; a proof signed with a revoked key is invalid and the snapshot is INCOMPLETE (docs/06 §5; §11.3 items 5–6) |
| Supply-chain compromise (vendor, library) | Proof engine computes wrong ratios, silently | Two independent implementations (Python + Rust/Go, roadmap v0.2) cross-checking; reproducible builds; pinned dependencies |
| Insider alters risk weights / valuations | Ratios look fine; assets are not worth what they claim | Risk weights and valuation bases are *published per asset class* (§9.4, docs/03); changing them is a visible event, not a silent edit |
| DDoS / outage of the payment rail (Pix/SPI) | Payments stop; in Brazil, where Pix is the daily rail, economic activity stops | The proof system must not depend on the payment rail to publish: snapshots are published on a separate channel, and a missed publication is shown as a gap, not hidden |
| Deepfake / social engineering of treasury staff | Unauthorised transfers (cf. the 2024 Hong Kong case, ~US$ 25.6m lost after a deepfake video call impersonating a CFO) | Out-of-band confirmation for large movements; proof objects record large transfers as reconciliation items |

## 11.3 Security requirements for the BankProof software itself

These are requirements, not aspirations — a pilot bank must
meet them before publishing:

1. **No secrets in the repo.** No API keys, no private keys, no
   credentials — ever. Signing happens in an HSM or equivalent,
   outside this codebase.
2. **Append-only, hash-chained publication log.** A snapshot can
   be superseded by a correction, never silently edited. The
   correction names the error.
3. **Deterministic, reproducible proof engine.** Same input,
   same output, same hashes — on any machine. Two implementations
   must agree (v0.2).
4. **Least privilege ingestion.** The ingestion layer reads the
   ledger; it cannot write to it. The public layer reads proof
   objects; it cannot reach the ledger at all.
5. **Key management (key transparency, R5):** publication is
   2-of-2 (bank + auditor) per snapshot; keys rotate every 90
   days on a calendar published in the log; revocation for
   compromise is 1-of-2 (bank or auditor) within ≤ 4h in the key
   transparency log. The proof object carries `key_id`,
   `key_revocation_checked_at` and `signatures[]`. A snapshot
   without `key_id`, or signed with a revoked key, is INCOMPLETE.
   Reference: `src/bankproof/transparency.py`
   (`KeyTransparencyLog`, `snapshot_key_status`); design:
   docs/06 §5.
6. **Incident response — three revocations, kept distinct:** (a)
   **key revocation** — the signing key is revoked in the key
   transparency log (item 5 above); snapshots signed with it
   become INCOMPLETE. (b) **Proof revocation** — a published
   proof is withdrawn only by supersession: a new snapshot with
   `supersedes` and a mandatory `correction_reason`; the old
   snapshot is preserved and marked SUPERSEDED. The log is
   append-only — nothing is deleted, and a silent replacement
   is a log FAIL, not a correction. (c) **Attestation
   revocation** — an attestation (auditor, valuer) is withdrawn;
   the snapshot that depended on it becomes INCOMPLETE (and
   STALE/MISSING by freshness inheritance, docs/06 §3.2) until
   re-attested. A compromised proof is revoked in public, with
   the reason, within hours — not quietly replaced.
7. **Third-party register:** every vendor and library the proof
   depends on is listed (DORA-style), with a fallback if it fails.
8. **No individual customer data** in any proof object, log, or
   test fixture. Synthetic data only in this repository.

## 11.4 Brazil-specific notes

- Pix's centrality makes its availability a systemic issue:
  with ~86% of adults using Pix, an SPI outage is not a
  product outage, it is a payments outage for the country.
  The BCB publishes SPI availability and incident data in the
  *Relatório Anual do SPI* and in a monthly open-data series —
  tracked in §11.5 below.
- Pix fraud is handled in part through the MED (Mecanismo
  Especial de Devolução) and the DICT directory; the proof
  system must not interfere with fraud investigation, and
  must not publish fraud-suspect data. Fraud *disputes* are
  tracked in §10.9; actual cyber *incidents* against banks,
  providers and the Pix directory are logged in §11.6 below —
  the two series measure different populations and must not
  be mixed.
- The BCB's Drex pilot (tokenised real) will, if it proceeds,
  put tokenised deposits on a distributed ledger — a natural
  fit for BankProof's proof object, and a new attack surface
  (smart-contract / key-management risk) to track in the
  research rounds.

## 11.5 O SPI em números: disponibilidade, liquidação e escala

Fontes primárias: **Banco Central do Brasil (2026),
*Relatório Anual do SPI 2025*** (5ª edição, jan/2021–dez/2025),
e as séries mensais de dados abertos do BCB (Olinda,
`PixDisponibilidadeSPI` e `PixInterrupcaoSPI`), coletadas
diretamente da API do BCB em 07/12/2026. Log completo:
`docs/research/2026-12-07-round-03.md`.

### O que o SPI é — e o que ele elimina

O SPI é o sistema centralizado e único de liquidação dos Pix
interbancários (Resolução BCB 304/2023), operado pelo BCB. Ele
faz liquidação bruta em tempo real (LBTR): cada transação é
processada e liquidada assim que recebida, e, uma vez
liquidada, é **irrevogável**. Os Pix são liquidados com
lançamentos em Contas Pagamento Instantâneo (Contas PI),
contas de propósito específico mantidas no BCB pelos
participantes diretos — e **não se admite lançamento a
descoberto**: o SPI só liquida com saldo disponível na Conta
PI do pagador. Isso elimina a exposição ao risco de crédito e
de liquidação *dentro do trilho*: o SPI não cria exposição
entre participantes, apenas move moeda de banco central. O
risco que resta é o do estoque por trás do fluxo — os
depósitos que os Pix movimentam — que é o objeto do BankProof.

### Disponibilidade: nunca abaixo do mínimo

O índice de disponibilidade do SPI é a proporção entre as
horas de efetivo funcionamento e as horas em que o sistema
deveria estar disponível, apurada sobre os últimos três meses
(Resolução BCB 195/2022); o mínimo normativo é **99,90%**, e
o SPI deve funcionar 24h por dia, todos os dias do ano. Série
mensal (fev/2021–out/2026, 69 meses, coleta direta do BCB):

| Referência | Índice | Leitura |
|---|---|---|
| Mínimo histórico (mai/2021) | 99,90812% | o pior mês da série — ainda acima do mínimo |
| Dez/2024 | 99,95943% | |
| Abr–set/2025 | 100,00000% | seis meses sem indisponibilidade apurada |
| Jan–jun/2026 | 100,00000% | seis meses sem indisponibilidade apurada (quinta volta) |
| Out–dez/2025 | ~99,98% | queda no trimestre (ver abaixo) |
| Dez/2025 | 99,98138% | o relatório anual registra "99,98%" — confere |
| Out/2026 (último dado) | 99,99176% | nov/2026 ainda não publicado |

**O índice nunca ficou abaixo do mínimo normativo em nenhum
mês da série.** A queda de out–dez/2025 para ~99,98% indica
um evento de indisponibilidade naquele trimestre. Segunda
volta (dez/2026, ver §10.12 do
`docs/10-pix-and-money-aggregates-brazil.md`): o índice é
apurado sobre os últimos três meses e set/2025 foi 100% — o
evento está em **outubro de 2025** e a sua duração implícita é
de **~25 minutos** (0,01862% de uma janela de 92 dias; as três
janelas de out, nov e dez/2025 implicam exactamente o mesmo
valor; o método foi validado contra o evento conhecido de
22/08/2026, 10m55s, que reproduz o índice de out/2026). A
**causa** continua sem verificação: o endpoint de eventos do
BCB só retém os últimos 3 meses e o Relatório Anual do SPI
2025 não a nomeia. Nos últimos 3 meses, houve uma única
interrupção registrada: **22/08/2026, 23h44–23h55,
10m55s** — ela explica os índices de set–out/2026 (~99,991%). Décima
quarta verificação (12/12/2026 ~06h37 -03, ronda 131): os
payloads de disponibilidade e interrupções do BCB/Olinda
seguem byte a byte idênticos aos das rondas 111 e 121 —
nenhuma interrupção nova; degradações de canal reportadas
por terceiros em 10–11/12/2026 não correspondem a evento
do SPI (ver §10.49 do doc 10). Décima quinta verificação
(12/12/2026 ~16h37 -03, ronda 141): disponibilidade e
interrupções seguem byte a byte idênticas; o dia 11/12/2026
do SPI foi publicado (300.893.205 Pix) e 10/12 revisto em
alta (+47.217 Pix); a instabilidade do app do Banco do
Brasil na tarde de 11/12 e os incidentes de canal D24 de
12/12 não correspondem a evento do SPI (ver §10.52).
Décima sexta verificação (13/12/2026 ~02h15 -03, ronda
151): disponibilidade e interrupções seguem byte a byte
idênticas pela quinta coleta; a instabilidade de canal da
noite de 12/12 (Kraken via Pix, D24 Caixa/Itaú) não
corresponde a evento do SPI (ver §10.55 do doc 10).
Décima sétima verificação (13/12/2026 ~07h14 -03, ronda
161): disponibilidade e interrupções seguem byte a byte
idênticas; o dia 12/12/2026 do SPI foi publicado
(265.944.638 Pix) e 11/12 revisto em alta (+48.729 Pix);
o incidente de canal D24 Santander da madrugada de 13/12
não corresponde a evento do SPI (ver §10.58 do doc 10). Décima
oitava verificação (13/12/2026 ~12h14 -03, ronda 171):
disponibilidade, interrupções, MED e série diária seguem
byte a byte idênticos aos da ronda 161; os incidentes de
canal D24 Itaú de 13/12 não correspondem a evento do SPI,
e os horários D24 das rondas anteriores devem ser lidos
como UTC, não hora local (ver §10.61 do doc 10). Décima
nona verificação (13/12/2026 ~17h14 -03, ronda 181):
disponibilidade, interrupções e série diária do SPI seguem
byte a byte idênticas; a série histórica do MED, porém, foi
revista para baixo em 28 meses entre as coletas do dia,
sem nota oficial localizada — reescrita retroativa
silenciosa de série oficial (ver §10.64 do doc 10). Vigésima
verificação (13/12/2026 ~22h14 -03, ronda 191):
disponibilidade, interrupções e série diária do SPI seguem
byte a byte idênticas; o endpoint do MED, porém, alterna
entre duas versões da série histórica no mesmo minuto
(8/12 coletas pré-revisão, 4/12 revistas) — não existe um
passado único publicado sem snapshot ancorado (ver §10.67
do doc 10). Vigésima primeira verificação (14/12/2026
~03h14 -03, ronda 201): disponibilidade, interrupções e
série diária do SPI seguem byte a byte idênticas; a dupla
versão do MED persiste ~5h depois (7/12 coletas
pré-revisão, 5/12 revistas) e fonte secundária nova nos
docs preserva uma terceira fotografia de out/2026 (ver
§10.70 do doc 10). Vigésima segunda verificação
(14/12/2026 ~08h14 -03, ronda 211): disponibilidade e
interrupções seguem byte a byte idênticas; a série
diária publica 13/12/2026 e revê 12/12 em alta
(+38.718 Pix); o endpoint do MED serve uma terceira
versão viva da série (hash novo em 8/12 coletas, ao
lado da revista) — três versões vivas em ~29 horas,
sem nota de revisão localizada (ver §10.73 do doc 10).
Vigésima terceira verificação (14/12/2026 ~13h14 -03,
ronda 221): disponibilidade, interrupções e série
diária do SPI seguem byte a byte idênticas às da
ronda 211; o endpoint do MED serve os mesmos dois
hashes vivos (7/12 coletas `83157d70…`, 5/12 revistas)
— conjunto de versões estável ~5h depois, sem mês
novo (ver §10.76 do doc 10). Vigésima quarta
verificação (14/12/2026 ~18h15 -03, ronda 231):
disponibilidade, interrupções e série diária do SPI
seguem byte a byte idênticas às das rondas 211/221; o
endpoint do MED serve os mesmos dois hashes vivos
(6/12 coletas cada); alegação de falha do SPI na
manhã de 14/12 só numa fonte staging sem corroboração
nem evento no endpoint oficial — não verificada (ver
§10.79 do doc 10). Vigésima quinta verificação
(14/12/2026 ~23h44 -03, ronda 241): disponibilidade,
interrupções e série diária do SPI seguem byte a
byte idênticas às das rondas 211/221/231 — ~14h
depois da alegada falha da manhã de 14/12, o
endpoint oficial continua sem evento dessa data e
sem nota do BCB localizada; o MED serviu 12/12
coletas num só dos dois hashes conhecidos (ver
§10.82 do doc 10). Vigésima sexta verificação
(15/12/2026 ~04h43 -03, ronda 251): a
disponibilidade publica **nov/2026 a 100,00000%**
(70 meses) e a janela de interrupções esvazia — o
evento de 22/08/2026 saiu da janela de três meses
(TOTAL "-"); a alegada falha de 14/12 segue sem
evento oficial, mas a divulgação mensal até o dia
20 torna essa ausência evidência mais fraca até o
payload de janeiro (ver §10.85 do doc 10).

O acordo de nível de serviço (ANS) de tempo, definido no item
5.1 do Manual de Tempos do Pix, exige que 50% dos Pix levem
menos de **2,8 segundos** processados dentro do SPI e 99%
menos de **4,6 segundos** — tempos *dentro do SPI*, sem contar
os sistemas dos bancos pagador e recebedor. O BCB divulga
ainda a autoavaliação do SPI à luz dos Princípios para
Infraestruturas do Mercado Financeiro (PFMI), datada de
23/02/2026: em 2024 o SPI processou mais de 56 bilhões de
transações, com volume superior a R$ 22 trilhões, e
disponibilidade média de 99,98%.

### Escala e concentração (2025)

- **7,10 bilhões** de Pix interbancários liquidados em
  dez/2025 (+24,32% vs dez/2024); **R$ 29,61 trilhões**
  liquidados em 2025; mais de **R$ 80,33 trilhões** desde o
  lançamento. O maior Pix unitário já liquidado foi de
  **R$ 3,5 bilhões**. Nov/2026 (série diária do SPI, coletada
  em 07/12/2026): **7,28 bilhões** de Pix interbancários
  (+12,6% vs nov/2025); jan–nov/2026 soma 76,30 bilhões, contra
  64,22 bilhões em jan–nov/2025 (+18,8%). Dez/2026 (parcial,
  1–9 dez): 2,51 bilhões, R$ 1,19 tri; **novo recorde diário em 04/12/2026:
  330.506.576 Pix (R$ 188,2 bi)**, superando os 319.678.792 de
  06/11/2026 — ver §10.15 do
  `docs/10-pix-and-money-aggregates-brazil.md`. Quinta
  verificação (08/12/2026): série diária até 07/12/2026, com a
  **primeira revisão detectada** — 06/12/2026 revisto em alta
  (+34.520 transações; +R$ 11,99 mi); nenhuma interrupção nova
  — ver §10.21 do mesmo documento. Sexta verificação
  (09/12/2026): série diária até 07/12/2026, sem dia novo e
  **sem nenhuma revisão** nos 2.226 dias — a revisão de 06/12
  mantém-se estável; nenhuma interrupção nova; disponibilidade
  continua a terminar em out/2026 (99,99176%) — ver §10.24
  do mesmo documento. Sétima verificação (09/12/2026): série
  diária até 08/12/2026, com dia novo e a **segunda revisão
  detectada** — 07/12/2026 revisto em alta (+32.820
  transações; +R$ 6,91 mi [corrigido na ronda 91: o campo
  `Total` está em R$ mil, ver §10.37.4 do
  `docs/10-pix-and-money-aggregates-brazil.md`]); nenhuma interrupção nova;
  disponibilidade continua a terminar em out/2026 (99,99176%)
  — ver §10.27 do mesmo documento. O REF de outubro de 2026
  (§1.4) mede o Pix em **31,0% dos pagamentos de varejo** no
  1º semestre de 2026 (+19,3% em 12 meses, maioria P2B) e
  regista que **99% das transações foram processadas pelo SPI
  em até 0,364 segundos** — ~12,6× abaixo do tecto do ANS
  (99% < 4,6 s, ver acima). Oitava verificação (09/12/2026):
  série diária até 08/12/2026, sem dia novo e **sem nenhuma
  revisão** nos 2.227 dias; nenhuma interrupção nova;
  disponibilidade continua a terminar em out/2026 (99,99176%)
  — ver §10.31 do mesmo documento. Nona verificação
  (10/12/2026): série diária até 08/12/2026, sem dia novo
  (o dia 09/12 ainda não publicado às 05h36 -03) e **sem
  nenhuma revisão** nos 2.227 dias; nenhuma interrupção nova;
  disponibilidade continua a terminar em out/2026 (99,99176%)
  — ver §10.34 do mesmo documento. Décima verificação
  (10/12/2026): série diária até 09/12/2026, com dia novo
  (09/12: 262.683.870 Pix, R$ 141,27 bi) e a **terceira
  revisão detectada** — 08/12/2026 revisto em alta (+36.488
  transações; Total R$ 137,37 bi → R$ 137,38 bi); nenhuma
  interrupção nova; disponibilidade continua a terminar em
  out/2026 (99,99176%) — ver §10.37 do mesmo documento.
  Décima primeira verificação (11/12/2026): série diária até
  09/12/2026, sem dia novo (o dia 10/12 ainda não publicado
  às 01h43 -03) e **sem nenhuma revisão** nos 2.228 dias
  (SHA-256 idêntico ao da ronda 91); nenhuma interrupção
  nova; disponibilidade continua a terminar em out/2026
  (99,99176%) — ver §10.40 do mesmo documento. Décima
  segunda verificação (11/12/2026): série diária até
  10/12/2026, com dia novo (10/12: 308.444.043 Pix,
  R$ 182,52 bi) e revisão de 09/12/2026 em alta (+40.841
  transações; Total R$ 141,27 bi → R$ 141,28 bi); nenhuma
  interrupção nova; disponibilidade continua a terminar em
  out/2026 (99,99176%) — ver §10.43 do mesmo documento.
- Tíquete médio em dez/2025: **R$ 443,29**; metade das
  transações abaixo de R$ 36; 90% abaixo de R$ 400; 99% abaixo
  de R$ 3.900 — o SPI é um sistema de varejo.
- Dias de pico em 2025: 05/dez (313,34 mi), 28/nov (297,39 mi),
  19/dez (296,02 mi). Dias de pico em 2026 (até 08/12):
  04/dez (330,51 mi), 06/nov (319,68 mi), 04/set (318,12 mi)
  — os seis maiores dias da série são todos sextas-feiras
  (ver §10.15). Média por dia: sextas-feiras 225,03 mi;
  domingos 147,61 mi; feriados 154,35 mi; sábados 203,53 mi —
  o sábado já opera no patamar de dia útil. Em nenhuma faixa
  horária a média cai abaixo de 1 milhão de transações por
  hora; o menor movimento é das 2h às 6h, e os picos, das 10h
  às 14h e das 16h às 19h.
- Participantes em dez/2025: **907** — 214 diretos (23,59%) e
  693 indiretos (76,41%): 70 instituições bancárias, 87
  financeiras não bancárias, 576 cooperativas de crédito, 127
  instituições de pagamento sujeitas a autorização, 46 não
  sujeitas, mais a STN. Os diretos emitem ~94,7% dos Pix; os
  indiretos, ~5,3%.
- **A concentração mudou de lado.** A participação das
  instituições de pagamento nas emissões subiu de 32,70%
  (jun/2021) para **50,16%** (dez/2025); a dos bancos caiu de
  63,54% para 44,66%. Pessoa física para pessoa jurídica (P2B)
  passou de 12,69% para 44,62% da quantidade; em valor, B2B
  passou de 35,55% para 49,54%.

### Liquidez das Contas PI: o custo de liquidar em tempo real

Como o SPI não admite descoberto, os participantes diretos
precisam pré-financiar a Conta PI. Os mecanismos, em 2025:

- **Aportes via STR** (06h30–18h30 em dias úteis, mais janela
  de 30 minutos após o fechamento): **R$ 17,33 trilhões** em
  2025, com picos diários acima de R$ 97 bilhões. As sextas
  concentram aportes maiores, para cobrir o fim de semana, em
  que o STR fica fechado.
- **Redesconto no âmbito do SPI** (só para participantes
  diretos): **R$ 706,72 milhões** contratados em 2025 — uso
  residual, porque tem custo.
- **Remuneração das Contas PI** à Selic desde 15/08/2022
  (Resoluções BCB 195/2022 e 235/2022; limite da parcela
  remunerável atualizado pela Resolução BCB 412/2024), para
  neutralizar o custo de oportunidade de manter liquidez no
  SPI. O saldo médio diário remunerável subiu de R$ 11,24
  bilhões (2º sem/2022) para **R$ 44,40 bilhões**
  (2º sem/2025), lido do gráfico 15 do relatório anual.
- **Tarifas** (recuperação de custos, sem lucro): R$ 0,01 a
  cada dez Pix creditados ao participante direto; R$ 3,00 por
  MB de extrato de Conta PI. O emissor não é tarifado, e
  transações que falham sem liquidação são isentas.
- **Canais:** o canal secundário (lote, sem exigência de
  segundos — inclui o Pix Automático, lançado em 2025)
  representava **0,41%** do volume em dez/2025; o Pix
  instantâneo continua exclusivamente no canal primário.

### Agenda evolutiva

Realizado em 2025: adequações para o Pix Automático; CNPJ e
ISPB em formato alfanumérico; mecanismo de identificação de
movimentações atípicas na Conta PI, com comunicação aos
participantes diretos; módulo SPI do SPB-Web (Resolução BCB
524/2025). Planejado para 2026: publicação da autoavaliação
PFMI; novas funcionalidades do módulo SPI do SPB-Web;
adequações para o trânsito de informações do *split payment*
(Lei Complementar 214/2025).

### O que isso implica para o BankProof

- **O trilho é confiável; o estoque é a incógnita.** Um
  sistema que liquida R$ 29,61 trilhões por ano com
  disponibilidade acima de 99,9% e sem risco de crédito na
  liquidação não precisa de prova de *liquidação* — precisa
  de prova do *estoque* que ele movimenta. É exatamente a
  divisão de trabalho do §10.1: Pix é fluxo, BankProof é
  estoque.
- **A publicação da prova não pode depender do SPI.** Se o
  trilho parar, a prova precisa continuar publicando — por
  canal separado — e uma publicação perdida aparece como
  lacuna, não some (§11.2). A série mensal de disponibilidade
  é pública e o projeto pode espelhá-la no painel, ao lado
  da série de publicações da prova.
- **Liquidez intradia é um dado de solvência.** Os aportes via
  STR (R$ 17,33 tri/ano) e o uso de redesconto são sinais
  observáveis de estresse de liquidez de um participante; um
  banco que passa a depender do redesconto do SPI está dizendo
  algo sobre sua liquidez — o objeto de prova pode registrar
  esses sinais como itens de reconciliação, sem expor dados
  de clientes.

## 11.6 Incidentes cibernéticos em bancos brasileiros e no Pix — casos públicos (2021–2026)

Fontes primárias e secundárias verificadas no round 09
(2026-12-07) e actualizadas no round 38 (2026-12-08); os
logs dos rounds listam cada fonte checada. Regra
do projeto: nenhum dado real de banco, nenhum dado de
cliente, nenhuma afirmação de solvência sobre banco nomeado
— os casos abaixo são incidentes de segurança e fraude, com
as vítimas tratadas como vítimas, não como rés.

O padrão que emerge é um só: **o trilho (SPI/Pix) nunca foi
rompido; foram rompidas as bordas** — prestadores de
tecnologia (PSTI) com credenciais legítimas, um funcionário
interno subornado, e o diretório de chaves (DICT). Em todos
os casos de desvio de dinheiro, o alvo foi dinheiro de
liquidação (contas-reserva, contas-bolsão), não contas de
correntistas — e em todos o Banco Central afirmou que seus
próprios sistemas não foram violados.

### 11.6.1 O quadro agregado: o que o BCB recebe

- **Banco Central do Brasil (2026), *Relatório de Estabilidade
  Financeira*, v. 25, n. 2, outubro de 2026, seção 2.5**
  ("Incidentes cibernéticos: fatores de risco, implicações
  para a estabilidade financeira e medidas preventivas"):
  **99 incidentes cibernéticos comunicados ao BCB até
  setembro de 2026**, contra 76 em todo o ano de 2025 e 59
  em 2024. Desses 99, **68 foram classificados como fraude
  (68,7%)**, contra 39 em 2025 (51,3%) e 9 em 2024 (15,3%).
  O BCB ressalva que parte do aumento reflete o
  aperfeiçoamento do monitoramento, da detecção e da
  comunicação — e que os números cobrem apenas os eventos
  comunicados ao regulador. O relatório reconhece perdas
  financeiras relevantes em casos pontuais, sem
  comprometimento generalizado do funcionamento do Sistema
  Financeiro Nacional. Os vetores destacados: uso indevido
  de credenciais legítimas, exploração de APIs,
  comprometimento de prestadores de tecnologia e riscos de
  ecossistemas interconectados; os grupos criminosos
  demonstraram conhecimento detalhado das mensagens do SPB,
  das contas de liquidação e dos processos internos das
  instituições. A mesma edição traz um levantamento junto a
  1.365 instituições sobre os controles declarados.
- **Leitura directa do REF, §2.5 (round 38).** O round 09
  conferiu os números por coberturas convergentes; o
  round 38 leu o PDF do BCB directamente
  (`bcb.gov.br/content/publicacoes/ref/202610/
  RELESTAB202610-refPub.pdf`, v. 25, n. 2, out/2026) e
  confirma: 99 incidentes até setembro de 2026, 68
  fraudes (69%); 2025: 39 fraudes em 76 incidentes
  (51%); total +30%, fraudes +74% sobre 2025. O
  levantamento do primeiro semestre de 2026 ouviu 1.365
  instituições supervisionadas; os percentuais abaixo são
  **autodeclaratórios** — o próprio BCB adverte que
  indicam o estágio de implementação, não a efectividade
  avaliada pela supervisão.
  - *Tabela 2.5.1 — gestão de terceiros:* avaliação
    prévia de prestadores 76%; formalização contratual
    com cláusulas de segurança/continuidade 75%;
    selecção de prestador 67%; inventário de prestadores
    65%; canais de reporte tempestivo de incidentes no
    prestador 64%; classificação de prestadores 60%;
    monitorização e avaliação periódica 56%;
    identificação e regularização de relacionamentos em
    desconformidade 56%; procedimentos de encerramento
    de relacionamento 47%; avaliação periódica dos
    riscos de cada prestador 42%; gestão de riscos de
    concentração/ecossistema de prestadores 35%.
  - *Tabela 2.5.2 — controlo de acessos:* concessão 88%;
    revogação 87%; bloqueio 85%; centralização da gestão
    de acessos 63%; controlo baseado em funções (RBAC)
    68%; revisão periódica e tempestiva de permissões,
    em especial de terceirizados, 75%; MFA no acesso
    externo à rede 72%; MFA em soluções de TI que
    suportam processos críticos 69%; MFA em contas
    privilegiadas 65%; MFA em soluções expostas
    externamente 56%; MFA em todos os processos de
    negócio 49%.
  - *Tabela 2.5.3 — segurança em API* (base: 1.107
    instituições que usam serviços via API): controlos e
    requisitos específicos de segurança 60%; mecanismos
    contra injecção de dados maliciosos 43%; avaliações
    periódicas de segurança das soluções 43%; limites
    operacionais definidos e monitorados 48%.
  - *Tabela 2.5.4 — monitorização transaccional e
    prevenção de fraudes e golpes:* critérios de
    monitorização de operações 70%; integração das
    ocorrências de fraude à gestão de incidentes 68%;
    monitorização por linha de negócio 68%; fontes
    externas e inteligência no monitoramento 65%;
    validação específica de operações relevantes 64%;
    critérios de bloqueio preventivo 64%; bloqueio
    preventivo de operações 66%; controlos por canal,
    produto e serviço 67%; conciliação de informações
    sobre operações 58%; uso de IA na detecção e
    prevenção de fraudes 30% (monitorização em tempo
    real, análise de padrões de comportamento e
    identificação de actividades suspeitas).
  - *Padrões de ataque descritos no §2.5:* APIs
    exploradas para automatizar transacções fraudulentas
    e contornar fluxos de aprovação, enviando
    directamente instruções de transferência; falhas na
    lógica de aplicações permitiram estornos, recargas
    ou reversões indevidas, gerando créditos artificiais
    ou repetição de operações; eventos ligados ao
    registo e à liquidação de recebíveis de arranjos de
    pagamento, com operações não reconhecidas, registos
    de contratos fraudulentos e alterações indevidas de
    informações de liquidação; fragilidades no ingresso
    de participantes, na validação de informações
    registadas por integradores e no monitoramento de
    transacções — alguns eventos só foram identificados
    após contestação de participante ou usuário
    afectado. O relatório descreve ainda um caso sem
    nomear o prestador: o acesso indevido ao ambiente de
    um fornecedor de solução tecnológica possibilitou a
    obtenção de chaves privadas associadas a certificado
    digital usado por uma instituição contratante; os
    certificados não haviam sido desativados após mudanças
    no modelo de conexão e permaneciam válidos, permitindo
    a geração e o envio de mensagens fraudulentas que
    aparentavam legitimidade. O BCB adoptou medidas
    prudenciais preventivas, incluindo a limitação
    temporária de operações e a substituição de
    certificados digitais. (O padrão corresponde ao caso
    Sinqia, §11.6.2, mas o REF não nomeia o prestador —
    não se afirma aqui que seja o mesmo caso.) O
    diagnóstico de vulnerabilidades do BCB: gestão de
    terceiros e prestadores críticos; credenciais e
    acessos privilegiados; protecção de certificados
    digitais, chaves privadas e segredos; segurança e
    governança de APIs; exposição indevida de serviços e
    interfaces administrativas; falhas de segregação de
    ambientes; activos tecnológicos e credenciais legados;
    limitações de registos, conciliação e monitorização de
    comportamentos anómalos.
  - *Discrepância interna do REF (resolvida no round 57).*
    O Sumário Executivo (p. 8) afirma que "as fraudes
    representam 73% dos incidentes", mas o §2.5 dá 68 de
    99 = 69%. A cobertura do boca.com.br (27/10/2026)
    repete o 73% **na mesma frase em que dá 68 de 99** —
    ou seja, o próprio texto secundário é internamente
    inconsistente, e a aritmética (68/99 = 68,7%) confirma
    o 69% da tabela do §2.5. Conclusão: usa-se 69%; o 73%
    é um lapso do sumário do REF, repetido pela imprensa.
    (Nota: o mesmo 73% aparece noutro contexto no sumário
    — 73% das instituições pesquisadas estão muito ou
    totalmente confiantes na resiliência do SFN — e a
    extracção de texto do PDF mistura colunas; é plausível
    que o 73% do sumário tenha vindo dessa confusão, mas
    isso não está provado.) Fecha o item em aberto dos
    rounds 38 e 47.
- **Actualização de dezembro de 2026.** A proposta de
  Instrução Normativa BCB nº 663, em elaboração, inclui
  requisitos de cibersegurança para sistemas financeiros
  e de pagamentos, entre eles autenticação multifator para
  acessos externos à rede corporativa e para o acesso
  administrativo aos ambientes (CiberLATAM, actualização
  de 05/12/2026). Na 67ª reunião do Comef, o BCB registou
  o aumento de incidentes cibernéticos no SFN e decidiu
  intensificar a supervisão e o monitoramento da
  resiliência cibernética, com atenção a acessos,
  terceiros, APIs e monitoramento (idem). Nenhuma das
  duas medidas é ainda uma exigência publicada — regista-se
  como movimento regulatório em curso.
- **Actualização de novembro de 2026.** Em evento da
  Febraban em 17 de novembro de 2026 (congressos de PLDFT
  e GRISC), Aristides Cavalcante, chefe do Degef do BCB,
  citou **115 incidentes no ano até meados de novembro,
  78 deles de fraude** (Valor Econômico, 17/11/2026, via
  Infomach) — mais 16 incidentes e mais 10 fraudes em
  cerca de seis semanas após o fecho de setembro do REF.
- **Agentes de IA nos ataques.** Segundo o mesmo relato
  do Valor Econômico, o BCB observa, **desde outubro de
  2026, o uso intensivo de agentes de IA especializados
  em ataques cibernéticos em alguns incidentes**; num
  caso de 2026, sem nome da vítima, agentes de IA
  conduziram todas as fases de uma ofensiva contra uma
  prestadora de serviços de activos virtuais. A ata do
  Comef de junho de 2026 já apontava que modelos de IA
  recentes têm capacidade de explorar vulnerabilidades
  tecnológicas e defendeu intensificar a resiliência
  cibernética, com foco em gestão de vulnerabilidades,
  desenvolvimento seguro e risco de terceiros
  (Finsiders Brasil). Em 26 de novembro de 2026, o CIO
  do Itaú Unibanco, Ricardo Guerra, disse num painel no
  Cubo Itaú que cibersegurança é hoje a prioridade número
  um do banco, citando modelos de IA capazes de encontrar
  falhas em infraestrutura (o exemplo dado foi o Claude
  Mythos, da Anthropic, do Project Glasswing: cerca de 50
  participantes iniciais encontraram mais de 10 mil falhas
  de severidade alta ou crítica; programa ampliado para
  cerca de 150 organizações em junho de 2026 — Anthropic,
  02/06/2026). A Pesquisa Febraban de Tecnologia Bancária
  2026 estima que os bancos investirão **R$ 50,4 bilhões
  em tecnologia em 2026** (+8% sobre 2025), dos quais
  cerca de 10% em cibersegurança (~R$ 5 bilhões).
- **Base normativa (continuação).** **Resoluções BCB nº
  496, 497 e 498/2025** (setembro de 2025, resposta aos
  ataques à C&M e à Sinqia): a Resolução BCB nº 498/2025
  exige o credenciamento de prestadores de serviços de
  tecnologia da informação (PSTI) conectados à rede
  financeira nacional, com património mínimo de R$ 15
  milhões, directores dedicados de segurança cibernética
  e de crise, monitorização de fraude 24×7 com capacidade
  de interromper todas as transacções, trilhas de
  auditoria, testes de intrusão, certificação, auditorias
  externas anuais e seguro; as Resoluções BCB nº 496 e
  497/2025 impuseram um limite de R$ 15.000 por transacção
  de Pix e TED para instituições conectadas por meio de
  PSTI não credenciado, até o credenciamento; em janeiro
  de 2026 o prazo de adaptação foi prorrogado para oito
  meses (cobertura secundária: Machado Meyer via
  CyberTarget; Jornal de Brasília). A **Resolução CMN nº
  5.274/2025 e a Resolução BCB nº 538/2025** (dezembro de
  2025, adequação até 1º de março de 2026) exigem, entre
  outros pontos, autenticação multifactor nas comunicações
  de rede (em especial Pix e STR), teste de intrusão anual
  independente com relatório e plano de correcção
  documentados, controlos sobre sistemas de terceiros,
  proibição de acesso de terceiros a chaves privadas,
  isolamento de ambientes e monitorização de credenciais;
  a comunicação electrónica de dados com a rede financeira
  nacional passou a ser classificada como serviço relevante
  para efeitos de terceirização, sujeita a gestão de riscos
  e supervisão do BCB (Finsiders). **Lei nº 15.397, de 30
  de abril de 2026** (DOU 04/05/2026, em vigor na
  publicação): o art. 155, § 4º-B, do Código Penal passa a
  punir o furto mediante fraude por meio de dispositivo
  electrónico ou informático com reclusão de 4 a 10 anos
  e multa (antes, 4 a 8 anos); o art. 171, § 2º-A, fixa a
  fraude electrónica em 4 a 8 anos; a lei criou ainda o
  tipo penal da cessão de conta bancária a "laranjas".
  A ANPD recebeu **423 comunicações de incidentes de
  segurança entre janeiro e setembro de 2026**, contra 321
  no mesmo período de 2025 (+31,8%) (First Tech, com base
  em dados da ANPD).
- **Base normativa.** Resolução CMN nº 4.893/2021: política
  de segurança cibernética e plano de resposta a incidentes
  aprovados pelo conselho de administração, com comunicação
  tempestiva ao BCB de incidentes relevantes. **Resolução
  CMN nº 5.274/2025 e Resolução BCB nº 538/2025** (dezembro
  de 2025, adequação até 1º de março de 2026): reforçaram os
  requisitos de segurança cibernética das instituições
  autorizadas. Resolução CD/ANPD nº 15/2024: incidente com
  risco relevante deve ser comunicado à ANPD e aos titulares
  em três dias úteis.
- **Pix — dever de comunicar.** Resolução BCB nº 342/2023 e
  Instrução Normativa BCB nº 412/2023 (setembro de 2023):
  qualquer incidente de segurança com dados pessoais
  envolvendo a infraestrutura do Pix deve ser comunicado aos
  titulares, pelos canais oficiais do participante detentor
  da conta. **Resolução BCB nº 587/2026** (18 de setembro de
  2026): marcação de fraude no DICT por cinco anos (cadastro
  e portabilidade de chaves rejeitados; transações, como
  regra, rejeitadas), com pedido de cancelamento analisado
  em até sete dias; a partir de 1º de fevereiro de 2027, as
  instituições passam a ser obrigadas a avisar o cliente
  sobre a marcação e sobre incidentes de segurança com dados
  pessoais ligados ao Pix, mesmo sem serem a causa.

### 11.6.2 Os ataques a prestadores do Pix: C&M, Sinqia, BNB

Três ataques em treze meses, todos pela mesma porta — o
prestador que liga a instituição ao Banco Central.

**C&M Software — 30 de junho de 2025.** A C&M conecta
instituições menores ao SPB e ao Pix. Criminosos abordaram
um funcionário de TI da empresa em março de 2025, fora de
um bar em São Paulo, e compraram suas credenciais por
R$ 15.000 (R$ 5.000 + R$ 10.000, o segundo pagamento para
ajudar a criar o acesso); o funcionário foi preso em 3 de
julho (algumas fontes dizem 4 de julho). Entre 4h e 7h de 30 de junho, os atacantes
emitiram ordens fraudulentas de Pix a partir das contas-reserva de
instituições no Banco Central, em menos
de três horas. A Polícia Civil de São Paulo (Deic) estimou
o desvio da **BMP** — a maior vítima — em **R$ 541
milhões** (G1, 4 de julho de 2025; UOL, 4 de dezembro de
2026). **Total consolidado (round 38): mais de R$ 813
milhões**, segundo a denúncia do Ministério Público de São
Paulo e a nota da própria Polícia Federal na segunda fase
da **Operação Magna Fraus** (30 de julho de 2025) — mais de
400 transferências Pix fraudulentas, a partir de **oito
instituições** (a estimativa preliminar do BCB, via Brazil
Journal, já apontava R$ 800 milhões de oito instituições;
as seis instituições dos primeiros dias eram as
confirmadas então). Na segunda fase da Magna Fraus foram
cumpridos 42 mandados de busca e apreensão e 26 de prisão
(19 preventivas e 7 temporárias) em nove estados, com
bloqueio de bens e valores de até R$ 640 milhões; 12
pessoas foram presas no Brasil e 7 no exterior (6 na
Espanha e 1 na Argentina), com apoio da Interpol e da
Brigada Central de Fraudes Informáticos da Polícia Nacional
da Espanha (Security Leaders, 30/07/2025; G1). Em 2026, o presidente do STJ, ministro Herman Benjamin,
manteve a prisão preventiva de um empresário acusado de
integrar o esquema, preso na Argentina e transferido ao
Brasil (STJ, HC 1.064.588). Cerca de R$ 270 milhões foram
bloqueados numa das contas receptoras; a PF recuperou
R$ 5,5 milhões ao apreender a chave privada de uma carteira
de criptoativos. Parte do dinheiro
foi convertida em criptoativos (bitcoin, ether, USDT) via
balcões OTC latino-americanos — o investigador ZachXBT
estimou US$ 30–40 milhões. O Banco Central determinou o
desligamento preventivo da C&M em 30 de junho (tornado
público em 2 de julho) e autorizou a retomada parcial em
3 de julho, apenas em dias úteis e em horário restrito, com
o consentimento expresso das instituições participantes e
monitorização de fraude reforçada; afirmou que nenhum
sistema seu foi violado e que não houve prejuízo a contas
de clientes. A C&M afirmou que não houve falha técnica em
seus sistemas, e sim uso não autorizado de credenciais
legítimas. A Polícia Federal abriu investigação com o BCB.

**Sinqia (Evertec) — 29 de agosto de 2025.** Fonte
primária: **Evertec, Inc., Form 8-K, SEC, 2 de setembro
de 2025** (evento de 29 de agosto). A Sinqia identificou
atividade não autorizada em seu ambiente Pix, suspendeu
o processamento e acionou perícia externa; o BCB não
permitiu a retomada até revisar as medidas. Cerca de
**R$ 710 milhões em transações B2B não autorizadas**,
atingindo duas instituições clientes, foram processados
pelo ambiente Pix da Sinqia em 29 de agosto de 2025;
parte do valor foi recuperada — cerca de **R$ 589 milhões
bloqueados** (Convergência Digital/Canaltech, via HSM
Management); em 1º de setembro de 2025 o valor bloqueado
então apurado era de R$ 366 milhões (Tecflow). Os
criminosos chegaram a tentar movimentar mais de R$ 1
bilhão, mas parte das operações foi barrada pelo BCB
(Tecflow). A perícia preliminar
indicou que as transações foram introduzidas por meio
de **credenciais legítimas de fornecedores de TI da
Sinqia**. A imprensa (O Globo, via InfoMoney, setembro
de 2025) identificou as vítimas como HSBC (~R$ 669
milhões) e a sociedade de crédito direto Artta (~R$ 41
milhões) — o 8-K não nomeia as instituições. Em
**12 de março de 2026**, a Polícia Federal e o Ministério
Público de São Paulo (CyberGAECO) deflagraram a
**Operação Cofre Digital** contra o grupo suspeito de
lavar os R$ 710 milhões por meio de empresas de fachada
e criptomoedas: três prisões temporárias e cinco mandados
de busca e apreensão em São Paulo e no Paraná. Os detalhes
da operação só foram localizados no round 47 (Portal do
Bitcoin, 02/12/2026, com base na nota do MPSP): o grupo é
suspeito de usar empresas de fachada para converter parte
do dinheiro desviado em criptomoedas e reinseri-lo no
sistema formal; foram bloqueados bens e valores de quatro
pessoas físicas e 28 empresas, com bloqueio autorizado de
até R$ 28 milhões por investigado, por ordem da Vara
Criminal Especializada em Crimes Tributários, Organização
Criminosa e Lavagem de Bens e Valores de São Paulo. A nota
do MPSP fala em **mais de R$ 710 milhões desviados de duas
instituições financeiras** — valor que se alinha ao ~R$
710 milhões do 8-K da Evertec, não ao R$ 670 milhões
(R$ 630 milhões HSBC + R$ 40 milhões Artta) da cobertura
da Tecflow; a repartição por vítima continua, por isso,
não reconciliada entre as fontes. Nenhum desdobramento
posterior à operação foi localizado até 08/12/2026.

**Banco do Nordeste — 26 de janeiro de 2026.** Incidente
na infraestrutura de transações Pix, por vulnerabilidade
em um PSTI, com movimentações irregulares numa
"conta bolsão" da prestadora. O banco suspendeu o Pix
preventivamente de 26 a 29 de janeiro e o retomou após
constatar a integridade operacional; afirmou não haver
vazamento de dados nem prejuízo direto às contas de
clientes (comunicados à CVM de 26 e 29 de janeiro de
2026). O balanço do 1º trimestre de 2026 registrou
**R$ 146,6 milhões** associados ao evento como item não
recorrente (cobertura da imprensa sobre o resultado; o
comunicado inicial não quantificava o desvio).

### 11.6.3 Exposição de dados cadastrais de chaves Pix (DICT)

O Banco Central mantém uma página pública de incidentes com
dados pessoais do Pix e comunica cada caso. O procedimento
operacional é a **Instrução Normativa Bacen nº 412, de 26
de setembro de 2023**: o BCB identifica os titulares
potencialmente afectados e envia a cada participante, por
meio do Sistema de Transferência de Arquivos (STA), um
ficheiro APIX003 com as chaves cujos titulares devem ser
comunicados; a comunicação ao titular é feita pelo
participante detentor da conta, por aplicativo ou internet
banking, no prazo definido pelo BCB para cada evento. O que vaza são
dados cadastrais — nome, CPF, instituição, agência e conta
— **não** senhas, saldos, movimentações nem dados sob
sigilo bancário, segundo o BCB. O risco é engenharia social:
os mesmos dados que alimentam golpes de falso funcionário
e abertura indevida de contas. Casos comunicados (ordem
cronológica):

| Data | Responsável | Chaves expostas |
|---|---|---|
| set/2021 | Banco do Estado de Sergipe (Banese) | 395.009 |
| dez/2021 | Acesso Soluções de Pagamento | 160.147 |
| jan/2022 | Logbank | 2.112 |
| 2022 | Abastece Aí Clube Automobilista Payment | ~137.000 |
| ago/2023 | Phi Pagamentos | 238 |
| set/2023–mar/2024 | Sumup Sociedade de Crédito Direto | 87.368 |
| jan–fev/2024 | Fidúcia Sociedade de Crédito ao Microempreendedor e à Empresa de Pequeno Porte | 46.093 |
| mar–abr/2024 | Banco do Estado do Pará (Banpará) | 3.020 |
| abr/2024 | Pagcerto | 2.197 |
| mai/2024 | Iugu | 19.849 |
| 24–25/set/2024 | Caixa Econômica Federal | 644 |
| set/2024 | Qesh Instituição de Pagamento | 53.383 |
| 2024 | 99Pay Instituição de Pagamento | ~39.000 |
| jul/2024 | Unicred do Brasil | 174 |
| jul–ago/2024 | BTG Pactual | 8.032 |
| set/2024 | Shopee | 150 |
| nov/2024 | Cronos | 1.378 |
| mar/2025 | QI Sociedade de Crédito Direto | 25.349 |
| mar–abr/2025 | Cashway | 50 |
| jul/2025 | Conselho Nacional de Justiça (Sisbajud) | 46.893.242 |
| fev/2026 | Agibank | 5.290 |
| mar/2026 | Ministério Público do Estado de Goiás | 93 |
| abr/2026 | Polícia Civil do Maranhão | 828 |
| abr/2026 | Credifit Sociedade de Crédito Direto | 46 |
| 2026 | Pefisa S.A. (braço financeiro das Lojas Pernambucanas) | 28.203 |
| nov/2026 | Secretaria do Tesouro Nacional * | ~4.000 |
| ago/2026 (comunicado 16/12/2026) | Ministério Público do Estado do Paraná | 530 |

- O caso do **CNJ (julho de 2025)** domina a série: dados
  cadastrais vinculados a **46.893.242 chaves de 11.003.398
  pessoas** foram acessados indevidamente via Sisbajud
  (Sistema de Busca de Ativos do Poder Judiciário, que
  conecta juízes ao BCB), conforme esclarecimento do BCB em
  24 de julho de 2025 (Agência Brasil). É o maior incidente
  da série — e não envolveu um banco, e sim um sistema do
  Poder Judiciário com acesso ao DICT.
- O caso da **Fidúcia (janeiro–fevereiro de 2024)** foi
  identificado no round 38: as 46.093 chaves eram de clientes
  da Fidúcia Sociedade de Crédito ao Microempreendedor e à
  Empresa de Pequeno Porte; o BCB comunicou o caso em 18 de
  março de 2024, atribuindo-o a falhas pontuais nos sistemas
  da instituição de pagamento, e abriu apuração detalhada
  (Bora Investir/B3; Tecflow, 22/03/2024). A Fidúcia negou
  o vazamento. Fecha o item em aberto do round 09.
- O caso da **Qesh (setembro de 2024, 53.383 chaves)** foi
  acrescentado no round 38 (BitNotícias, com base no BCB; a
  nota do BCB é citada por Mostrador). Em março de 2026 a
  Qesh pediu o cancelamento da sua autorização de
  funcionamento (Comunicado BCB nº 46.389).
- O caso da **Polícia Civil do Maranhão (abril de 2026, 828
  chaves)** foi acrescentado no round 38: acessos indevidos
  entre 23 e 30 de abril de 2026, com uso irregular de
  credenciais, comunicados pelo BCB em 12 de junho de 2026
  (JusPresso/JusFeed). Tal como o CNJ, não envolve um banco
  — envolve um órgão com acesso a sistemas que consultam o
  DICT.
- O caso do **Agibank (fevereiro de 2026)** foi corrigido no
  round 38: **5.290 chaves** (Reuters, 13/02/2026), e não
  apenas ">5.000" — nome, CPF com máscara, instituição,
  agência e número e tipo da conta.
- O caso de **28.203 chaves em 2026** é a **Pefisa S.A.**,
  braço financeiro das Lojas Pernambucanas — identificado
  no round 57 (ITShow, com base no comunicado do BCB de
  20/03/2026): falhas sistémicas entre 30 de agosto de
  2025 e 27 de fevereiro de 2026; dados cadastrais
  expostos, sem senhas, saldos ou histórico de transacções,
  segundo o BCB. Fecha o item em aberto dos rounds 38 e
  47 (a instituição por trás do caso).
- O caso do **Tesouro Nacional** (acesso identificado em 4
  de novembro de **2026** — corrigido no round 38; o round
  09 registara 2025 por lapso da cobertura então usada):
  ~30 mil cadastros do portal e-Serviços (nome, CPF,
  e-mail) e ~4 mil chaves Pix de beneficiários de pagamentos
  do governo federal, com dados dos pagamentos; divulgado
  publicamente na noite de 12 de novembro de 2026
  (comunicado do Ministério da Fazenda, 13/11/2026). O
  órgão afirmou não haver impacto financeiro nem
  comprometimento de sistemas estruturantes; parte dos
  sistemas ficou indisponível por precaução, com
  normalização prevista até 16 de novembro; o caso foi
  comunicado à ANPD e ao CTIR Gov e está sob investigação
  técnica. Verificado no round 57 (09/12/2026): **nenhuma
  actualização pública após 13–14/11** — causa e origem
  continuam por esclarecer, e as duas bases (30 mil
  cadastros; 4 mil chaves) não devem ser somadas, porque
  podem referir-se aos mesmos titulares. * O caso do
  Tesouro **não consta do registo de incidentes do BCB** —
  as chaves estavam na base do próprio Tesouro, não no
  DICT — e não entra nas contagens abaixo.
- **Reconciliação (round 87, 10/12/2026) — a página de
  registo do BCB foi localizada à sexta tentativa**
  (rondas 38, 47, 57, 67, 77 sem a encontrar): o **"Registro
  de incidentes com dados pessoais"** em
  `bcb.gov.br/acessoinformacao/lgpd`
  (`?modalAberto=registro_de_incidentes_com_dados_pessoais`),
  alcançado a partir da notícia do BCB de 22/08/2023 ("BC
  comunica ocorrência em instituição de pagamento"), lista
  **25 incidentes com banco de dados DICT** (mais 1 registo
  não-DICT). A pasta `Incidentes DICT` continua sem listar
  ficheiros no navegador ("Requisição inválida"), mas a
  numeração confirma-se: ordenados pela data de início, a
  **Pefisa é o 21.º** — o ficheiro
  `BC_comunica_ocorrencia_Pix-21.pdf`. **O total de 2026
  reconcilia-se exactamente: 34.381 chaves** = Pefisa
  28.203 + Agibank 5.211 + Polícia Civil do Maranhão 828 +
  Ministério Público de Goiás 93 + Credifit 46, com as
  cifras do registo do BCB. O "60 por explicar" do round 57
  era a soma de dois erros nossos: o Agibank a 5.290 (Reuters,
  13/02/2026) em vez de 5.211, e o MP-GO e a Credifit em
  falta. **As contagens secundárias ficam superadas:** nem
  12 incidentes em 2026 e 17 desde o lançamento (Yaso),
  nem 23 desde o lançamento (ITShow, março de 2026) — o
  registo do BCB diz **25 incidentes DICT desde o
  lançamento**, 5 com período em 2026. **Duas
  discrepâncias ficam em aberto:** Banese — 395.009 na
  comunicação original contra **414.526** no registo;
  Agibank — 5.290 (Reuters, com base no BCB) contra
  **5.211** no registo. As restantes cifras da tabela
  coincidem com o registo (CNJ, QI, Fidúcia, Qesh, Pefisa,
  PC-MA, Caixa) ou diferem só por arredondamento
  (Abastece Aí 137.285; 99Pay 39.088). Fecha o item em
  aberto dos rounds 38, 47, 57, 67 e 77.
- Total acumulado: **47.928.706 chaves** expostas desde o
  lançamento do Pix (soma das cifras do registo do BCB,
  round 87) — 46.893.242 só no caso CNJ. Até fevereiro de
  2024, antes do CNJ, o total acumulado era de 760.401
  chaves (Tecflow, março de 2024) — cifra agora explicada:
  os seis casos conhecidos até então (Banese, Acesso,
  Logbank, Abastece Aí, Phi, Fidúcia) somam exactamente
  760.401 com as cifras do registo, o que corrobora a cifra
  de 414.526 do registo para a Banese, contra os 395.009 da
  comunicação original registada nesta tabela (com 395.009
  a soma seria 740.884).
- Leitura: o DICT vaza **cadastro**, não dinheiro — mas o
  cadastro é a matéria-prima do golpe que depois drena o
  dinheiro. A mesma engenharia social que comprou a
  credencial do funcionário da C&M por R$ 15.000 é a que
  usa nome + CPF + agência para se passar pelo banco da
  vítima.

### 11.6.4 Operação Black Token (dezembro de 2026)

Em **1º de dezembro de 2026**, a Polícia Federal deflagrou a
**Operação Black Token** para investigar ataques cibernéticos
coordenados contra instituições financeiras públicas e
privadas do Sistema Financeiro Nacional (nota oficial da PF,
gov.br, 01/12/2026, 07h38). Foram cumpridos um mandado de
prisão temporária em São Paulo e dois mandados de busca e
apreensão (São Paulo/SP e Formosa/GO), expedidos pela
Justiça Federal em São Paulo. A investigação começou após
comunicações de diversas instituições sobre sucessivos
ataques com acessos indevidos a sistemas, comprometimento
de mecanismos de autenticação, extracção ilícita de dados
e transacções financeiras fraudulentas; as apurações
identificaram conexões entre os ataques, indicando possível
actuação criminosa coordenada, com ferramentas de automação
e infraestrutura tecnológica internacional. Prejuízo
efectivo identificado até então: **cerca de R$ 3
milhões**. Os investigados poderão responder, em tese, por
invasão de dispositivo informático e furto mediante fraude
electrónica. O nome "Kill Switch", usado por parte da
cobertura inicial (UOL), **não** é o nome oficial da
operação — a nota da PF diz Black Token. A nota oficial
não nomeia as instituições atingidas; a identificação de
**Caixa Econômica Federal, Itaú Unibanco, Bradesco e Banco
BV** como alvos vem de apuração jornalística (UOL, 1º de
dezembro de 2026, colunista Fabio Serapião). O Itaú negou
que seus sistemas tenham registado qualquer acesso externo,
invasão ou vazamento de dados; o Banco BV afirmou que não
foram identificados vazamentos de dados ou perdas
financeiras relacionadas ao caso (Convergência Digital, via
SindPD). Caixa e Bradesco não se tinham manifestado até a
publicação da reportagem do UOL. Regista-se como
**investigação em curso, não como facto estabelecido** — e
os bancos figuram aqui como alvos de ataque, não
como rés. Verificado no round 57 (09/12/2026): **nenhum
desdobramento público novo** desde a deflagração — o
prejuízo identificado continua em cerca de R$ 3 milhões
e a investigação continua a apurar a extensão das perdas
e outros possíveis envolvidos; não há registo público de
denúncia, novas prisões ou revisão do valor até esta
data. Verificado no round 67 (09/12/2026): **continua sem
desdobramento público novo** — a nota da PF de 01/12
continua a ser a fonte primária mais recente; o prejuízo
identificado continua em cerca de R$ 3 milhões e não há
registo público de denúncia, novas prisões ou revisão do
valor. Um ângulo novo é apenas de imprensa: reportagens
(TV Globo/g1, via Neura Artificial) apontam o possível
uso de uma ferramenta ofensiva movida por IA, a **Artex**,
já alvo de alerta do FBI semanas antes — **a nota oficial
da PF não menciona IA nem a Artex**, pelo que o ângulo
fica registado como apuração jornalística, não como facto
estabelecido. A UOL (Fábio Serapião, 01/12/2026) dá o
detalhe adicional, por "interlocutores", de que os
ataques miraram os sistemas internos das instituições
**sem atingir directamente as contas dos clientes**.
Verificado no round 77 (10/12/2026): **continua sem
desdobramento público novo** — a nota da PF de 01/12
continua a ser a fonte primária mais recente; o prejuízo
identificado continua em cerca de R$ 3 milhões e não há
registo público de denúncia, novas prisões ou revisão do
valor.

### 11.6.5 Novembro de 2026: o mês em que o alvo passou a ser o cadastro

Novembro de 2026 concentrou quatro exposições de dados
cadastrais em larga escala, sem desvio de dinheiro — o
padrão inverso ao de 2025. Nenhum dos casos envolveu quebra
do Pix ou do SPI; em três deles o vector foi uma credencial
válida ou um acesso não autorizado a bases cadastrais.

**Caixa Vida e Previdência — 6 de novembro de 2026.** A
Caixa Seguridade informou ao mercado em 12 de novembro de
2026 (comunicado à CVM) que a sua subsidiária Caixa Vida e
Previdência identificou, na sexta-feira 6 de novembro, um
ataque cibernético com cópia não autorizada de dados da sua
base cadastral: **os 7,6 milhões de clientes activos**,
além de ex-clientes em número não divulgado. Foram copiados
nomes e CPFs e, em parte dos registos, endereços, telefones,
e-mails e datas de nascimento. A apuração preliminar não
identificou indícios de comprometimento de dados financeiros
ou de autenticação (valores de apólices, saldos de
previdência, dados bancários, senhas) — conclusão preliminar,
sujeita à investigação em curso. A empresa comunicou o
incidente à ANPD e a outras autoridades em 11 de novembro,
contratou consultoria externa de perícia forense, bloqueou
os mecanismos usados no ataque e passou a monitorizar a
internet para identificar eventual exposição dos dados; está
a notificar os titulares afectados. Verificado no round 57
(09/12/2026): **nenhum desdobramento público após 12–13/11**
— nem conclusão da perícia, nem lista completa dos campos
expostos; um e-mail enviado a um cliente, obtido pelo ND
Mais, incluía a nacionalidade entre os dados copiados, item
que não consta do comunicado ao mercado (Quenty, via ND
Mais). Verificado no round 67 (09/12/2026): **continua sem
conclusão pública da perícia** — mas há agora um comunicado
da própria CVP aos titulares de dados (institucional, sem
data de publicação na página consultada, lido via
DevLevelUp): a investigação continua, com apoio de
consultoria externa; a empresa afirma que não houve impacto
na assistência nem na continuidade das operações, que
monitoriza a internet para eventual exposição dos dados e
que está a notificar os titulares com telefone ou e-mail
expostos e os grupos vulneráveis; **o número total de
pessoas afectadas continua por divulgar** e o vector de
entrada continua por revelar. O comunicado não traz data
para a comunicação à ANPD nem detalha os campos por
titular — os titulares recebem um e-mail individual com o
detalhamento. O incidente não atingiu
as contas-correntes da Caixa Econômica Federal enquanto
banco, nem outras subsidiárias como a Caixa Cartões ou a
Caixa Loterias (Agência Brasil, 12–13/11/2026, via
Contadores.cnt.br; Caixa Seguridade, comunicado ao mercado).
Como efeito colateral, o sítio de emissão da Certidão de
Regularidade do FGTS da Caixa apresentou falhas nos dias
seguintes, com utilizadores a relatar redireccionamento para
alertas de segurança do navegador (Pode Conversar, 05/12/2026).

**Secretaria do Tesouro Nacional — 4 de novembro de 2026.**
Ver §11.6.3: ~30 mil cadastros do e-Serviços e ~4 mil chaves
Pix de beneficiários de pagamentos federais; sem impacto
financeiro declarado; comunicado à ANPD e ao CTIR Gov.
Verificado no round 67 (09/12/2026): **sem actualização
após o comunicado de 13/11** (página do gov.br modificada
em 18/11 sem conteúdo novo sobre a origem); a causa e a
origem continuam por divulgar, e não há registo público de
que os serviços temporariamente indisponíveis não tenham
sido normalizados na manhã de 16/11, como previsto.

**Banco do Brasil — 12 de novembro de 2026.** O banco avisou
correntistas de que nome, CPF, e-mail, agência e, em alguns
casos, número da conta foram consultados por terceiros com
uma credencial válida — já revogada, segundo o banco. O
acesso foi identificado em 12 de novembro; segundo o banco,
sem invasão de sistemas e sem transacção indevida
(InfoMoney, 19/11/2026; Convergência Digital, via HSM
Management). Verificado no round 57 (09/12/2026): nenhum
desdobramento público localizado após 19/11. **Actualização
do round 67 (09/12/2026) — o caso ganhou os seus factos
centrais.** O Banco do Brasil publicou o comunicado oficial
aos titulares (bb.com.br, 18/11/2026): o acesso não
autorizado foi identificado em **12/11/2026** e decorreu do
**uso indevido, por terceiros, de uma credencial válida
numa aplicação web exposta na internet**, já revogada; a
notificação aos titulares começou em 17/11. O banco afirma
que **não houve invasão aos sistemas**, nem exposição de
senhas, tokens ou códigos de segurança, nem transacções
financeiras decorrentes do incidente; os dados
potencialmente acedidos são nome, CPF, e-mail, agência e,
em alguns casos, número da conta — e o risco apontado é o
de golpes por phishing e engenharia social. O número de
clientes atingidos **não foi divulgado pelo banco**. Em
paralelo, a imprensa especializada (TecMundo, via
SantoDigital; Tekimobile) relata que um agente com o
alcunha "bozzmk" anunciou a venda, em 10/11/2026 no fórum
DarkForums, de **22,7 milhões de registos atribuídos ao
Banco do Brasil** — cerca de metade das contas da
instituição, segundo o vendedor — com capturas de um painel
de consulta; o TecMundo enviou ao banco as evidências em
12/11, o mesmo dia em que o BB diz ter identificado o
acesso. **O BB não confirmou nem negou o volume**; a
reportagem do Estadão que revelou o caso diz não ter obtido
evidências que sustentem a alegação dos 22,7 milhões, e o
painel exibido pelo vendedor traz mais campos (data de
nascimento, conta corrente) do que o comunicado do banco
admite. Regista-se, portanto, em dois planos: o facto
estabelecido é o acesso por credencial válida revogada, com
campos e datas confirmados pelo banco; o número de 22,7
milhões é **alegação de um vendedor de dados, não
verificada**. O caso fecha o item em aberto do round 57 —
e é, a par do caso do certificado do REF §2.5 (§11.6.1), o
segundo caso de 2026 em que o vector é uma credencial
válida, não uma invasão: a credencial comprometida é o
padrão do ano, não a excepção. Verificado no round 77
(10/12/2026): o número de clientes atingidos continua sem
divulgação oficial; um rastreador gerado por IA (Privacy
Unpacked, actualizado a 08/12/2026) apresenta agora os
22,7 milhões como "confirmados" — isso **não é uma
confirmação**, porque a página repete a alegação do
vendedor e a data da primeira notícia; a fonte primária
continua a ser a alegação, nem confirmada nem negada pelo
banco.

**Pluxee (benefícios, não é banco) — 25 de novembro de
2026.** A Pluxee (antiga Sodexo Benefícios, ~156 mil empresas
clientes e 7,7 milhões de usuários no Brasil, segundo a
Folha de S.Paulo via Times Brasil) identificou em 25 de
novembro um acesso não autorizado a parte do seu ambiente
tecnológico no Brasil e confirmou-o publicamente em 29 de
novembro. Foram acessados nome, CPF e número do cartão de
benefícios; senhas e dados biométricos não foram acessados
e, até o comunicado, não foram identificadas transacções
indevidas ou tentativas de fraude. Como medida preventiva,
a empresa cancelou todos os cartões virtuais da base de
usuários potencialmente impactada (26/11) e suspendeu
temporariamente as operações com plataformas online
parceiras (iFood, 99Food, Keeta), já restabelecidas; os
cartões físicos e os saldos não foram afectados. O número
de titulares atingidos não foi divulgado. Regista-se aqui
como caso adjacente — operadora de benefícios, não
instituição financeira nem incidente do Pix — porque mostra
o mesmo padrão de novembro: cadastro exposto em massa,
sem dinheiro movido (Pluxee, comunicado, 29/11/2026;
Contábeis, 30/11/2026). O aviso da empresa, relido no
round 47, confirma que os titulares afectados foram
informados dentro do prazo da ANPD e que a ANPD foi
comunicada; o número de titulares atingidos **continua
sem divulgação pública** até 09/12/2026 (round 57), e a comunicação
aos usuários chegou cerca de três dias após a detecção
(25/11 → 28/11) — dentro do prazo formal de três dias
úteis da Resolução CD/ANPD nº 15/2024, no limite.
Verificado no round 67 (09/12/2026): o número de titulares
atingidos no Brasil **continua por divulgar**. Há, porém,
um antecedente do grupo que o round 57 não tinha: a
**Pluxee Bélgica** detectou actividade maliciosa num
servidor em **2 de novembro de 2026** e, em 04/11, avisou
por e-mail os titulares de cartões na Bélgica de que nome,
e-mail e telefone podiam ter sido consultados por pessoas
não autorizadas — sem transacções suspeitas, sem problema
no sistema de pagamentos e sem número de afectados
divulgado (Reuters, 05/11/2026; Cyberkracht; CyPro). A
base belga é de 2,5 milhões de pessoas; o número de
afectados não foi divulgado em nenhum dos dois países.
**Não há fonte pública que ligue os dois incidentes** —
mesma empresa, três semanas de distância, campos
semelhantes, mas sistemas e países diferentes — pelo que a
ligação fica registada como hipótese por confirmar, não
como facto. Se se confirmar, o caso brasileiro passa de
incidente isolado a segundo capítulo de um incidente de
grupo.

**PF investiga furto electrónico contra a Caixa Econômica
Federal — 4 de novembro de 2026 (caso distinto da CVP).**
A Polícia Federal deflagrou em 4 de novembro de 2026 uma
operação, divulgada em 05/11, para aprofundar a
investigação de furto electrónico contra a **Caixa
Econômica Federal** (nota oficial da PF, gov.br,
05/11/2026): foram cumpridos mandados de busca e apreensão
na Cidade Ocidental/GO e em Brasília/DF, contra uma pessoa
com endereços nos dois municípios, por indícios de
envolvimento no crime. Não é o incidente da CVP: são
entidades diferentes (o banco, não a seguradora), e nenhuma
das fontes consultadas liga os dois casos — a operação da
PF não é mencionada no comunicado da CVP nem vice-versa.
Não há registo público de desdobramento após 05/11 até
09/12/2026 (round 67); o valor eventualmente desviado não
foi divulgado. Regista-se como investigação em curso, sem
facto estabelecido sobre o método ou o alcance.

**BC Saúde (o próprio regulador, caso adjacente) — acesso em
18 de outubro, comunicado em 19 de novembro de 2026.** O
portal do BC Saúde, plano de saúde dos servidores do Banco
Central, sofreu acesso não autorizado em 18 de outubro de
2026, com identificação de mensagens fraudulentas no dia
seguinte; o comunicado aos prestadores é de 19 de novembro
de 2026 (BCB; Sinal, 20/11/2026). Entre os dados possivelmente
envolvidos: nome, CPF, género, e-mail e data de nascimento
de beneficiários, e, para prestadores pessoa jurídica, razão
social, CNPJ, e-mail, dados bancários e o *hash* da senha —
não a senha em texto claro. O número de pessoas atingidas
não foi confirmado nas fontes consultadas, nem a exposição
de prontuários. O BCB indicou o endereço
bcsaude.incidente@bcb.gov.br para dúvidas. Regista-se aqui
porque o regulador que exige inventário criptográfico e
gestão de credenciais aos supervisionados foi ele próprio
atingido num sistema periférico — e porque o intervalo de
um mês entre o acesso (18/10) e o comunicado (19/11)
contrasta com os três dias úteis da Resolução CD/ANPD
nº 15/2024 aplicados aos casos de novembro (a norma da
ANPD rege controladores de dados pessoais; o comunicado
não esclarece o enquadramento aplicado ao caso).

**Custos e contexto.** A edição 2026 do estudo da IBM com o
Ponemon Institute calcula em **R$ 7,44 milhões o custo
médio de uma violação de dados no Brasil**, o maior da
série (via HSM Management). O iFood confirmou em novembro
de 2026 uma segunda exposição de dados de clientes,
restaurantes e entregadores no ano (Olhar Digital,
19/11/2026, via HSM) — a primeira, em junho de 2026, expôs
nome e CPF de cerca de 1,2 milhão de pessoas (Yaso,
Substack) — caso não financeiro, registado apenas como
contexto do mês. **Actualização do round 67 (09/12/2026)
— o comunicado oficial do iFood (19/11/2026) detalha o
incidente de 14/11.** O acesso não autorizado foi
identificado e contido em **14 de novembro de 2026**; a
comunicação individual aos atingidos começou por e-mail em
19/11 e a ANPD foi notificada. O impacto varia por público:
**clientes** (e usuários do iFood Benefícios) — apenas o
número de telefone, sem nome, CPF, e-mail ou endereço;
**representantes de restaurantes e parceiros** — telefone
e/ou CPF; **entregadores** — nome, e-mail, telefone e CPF
e, em alguns casos, os números de agência e conta de
repasse; os endereços dos entregadores **não** foram
acedidos. Senhas, cartões, meios de pagamento, saldos,
extractos e dados biométricos não foram acedidos, segundo
a empresa, e até 19/11 não havia evidência de divulgação
ou uso indevido das informações. **O número de pessoas
afectadas não foi divulgado.** A primeira exposição, de
junho de 2026, corresponde a um incidente de dezembro de
2025, divulgado só após a circulação de informações sobre
a possível venda dos dados num fórum — cerca de 1,2 milhão
de pessoas, ~2% da base de usuários (Canaltech; Tecnoblog).
Não há informação pública de relação entre os dois
incidentes do iFood.

### 11.6.6 Dezembro de 2026: o alerta da criptografia — IA, pós-quântico e o Pix

Em dez dias, entre 30 de novembro e 5 de dezembro de 2026,
a criptografia que sustenta o Pix e o sistema bancário
passou de "ameaça futura" a calendário com datas. Nada foi
quebrado em público — nenhum algoritmo foi nomeado — mas a
pressão sobre o cronograma de migração deixou de vir só do
computador quântico, que ainda não tem data, e passou a
vir também de modelos de IA que já existem. A sequência,
com as fontes checadas no round 47:

| Data | Facto |
|---|---|
| 27/10/2026 | NIST publica a versão final do **IR 8547**: algoritmos de chave pública vulneráveis ao quântico são **depreciados após 2030 e proibidos após 2035**, em qualquer tamanho de chave (SecurityPal; Framework Digital). |
| 18/11/2026 | ABIN (Cepesc) apresenta, em evento em Brasília, a **Estratégia de Transição para a Criptografia Pós-Quântica** e as **Recomendações Técnicas para a Transição Pós-Quântica**: quatro etapas (conscientização; inventário de activos criptográficos; planejamento por prioridade; execução), com marcos de 2027 (conscientização), 2028 (mapeamento), **2029 (activos críticos em protocolos híbridos)** e **2035 (conclusão da transição)**. É **recomendação, sem força de norma** (gov.br/ABIN; pqc-security.org: estratégia publicada em 24/11/2026). |
| 30/11/2026 | Anthropic publica quatro artigos de matemática sobre criptografia baseada em reticulados: um ataque quântico teórico aos problemas de módulo-reticulado por trás do **ML-KEM** e do **ML-DSA**, sem melhoria clássica e sem efeito demonstrado nos parâmetros usados na prática; avaliação inicial do Cryptography Incident Review Group (painel independente): o ataque exigiria muito mais poder computacional do que os métodos conhecidos oferecem (Chertoff Group; Crypto ID). |
| 02/12/2026 | **NSA** publica o aviso *Immediate Actions to Push Toward Post-Quantum*, mandando proprietários, operadores e fornecedores de Sistemas de Segurança Nacional dos EUA "acelerar imediatamente" a migração para os padrões pós-quânticos do NIST e priorizar o **CNSA 2.0**; no mesmo dia, declaração conjunta da **ONCD (Casa Branca), NSA e CISA**: os modelos de fronteira mais recentes resolvem "alguns dos problemas mais complexos e antes não resolvidos no campo da matemática", e os avanços recentes "não representam uma ameaça imediata e generalizada" — mas as organizações devem migrar "com urgência". Cita a Executive Order 14412 (junho de 2026). Nove grandes empresas de tecnologia (Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI, Oracle) apoiam o apelo (Chertoff Group; CoinMarketCap; SecurityPal). |
| 03/12/2026 | Chrome anuncia que **deixará de confiar em chaves ECDSA P-256 de autoridades certificadoras em 15 de março de 2027**; o NCSC do Reino Unido (CTO Ollie Whitehouse) diz que os avisos decorrem de uma descoberta "nova e válida", sem ameaça imediata; o bitcoin cai mais de 11% no dia, a US$ 52.077 (Times Brasil/CNBC; Crypto ID). |
| 05/12/2026 | **OpenAI e Anthropic confirmam em nota conjunta** que pesquisadores das duas empresas encontraram, separadamente e em testes de modelos não lançados, as fraquezas por trás do alerta da NSA. Três afirmações centrais: as fraquezas estão na matemática da criptografia em uso e sempre existiram; **não afectam os padrões pós-quânticos do NIST** (ML-KEM/ML-DSA continuam recomendados); e **não representam ameaça imediata e generalizada**. Não disseram quais algoritmos foram atingidos, se a exploração exige computador quântico, quanto custaria um ataque, nem os métodos ou as datas exactas — e restringiram o acesso aos achados. As duas empresas antecipam a própria migração para o **primeiro semestre de 2027**, começando pelos sistemas críticos, e passam a testar as capacidades criptográficas dos modelos antes de cada lançamento (Crypto ID, 06/12/2026). |

**O que não se sabe — e a divisão entre especialistas.**
Nenhuma fonte oficial disse até agora que um algoritmo
específico foi quebrado. O informe técnico da NSA lista
EdDSA, a criptografia baseada em emparelhamentos e as
curvas elípticas diferentes de P-384 e P-521 como
algoritmos não aprovados no CNSA 2.0 ou no CNSA 1.0, **sem
afirmar que algum deles foi quebrado**. Filippo Valsorda
(mantenedor da criptografia da biblioteca padrão do Go)
inferiu da lista da NSA que as curvas de 256 bits (P-256,
X25519, Ed25519) são as prováveis atingidas, por um ataque
clássico que dispensaria computador quântico — e, em 4 de
dezembro, questionado se mantinha a interpretação,
respondeu "Yes. Completely."; a declaração das empresas
não confirma nem descarta essa leitura. Bruce Schneier
acrescentou em 3 de dezembro que ouviu de uma fonte
confiável que a P-256 foi quebrada — com a ressalva de
que criptógrafos usam "quebrada" num sentido diferente
do público. Na direcção oposta, Rob Joyce (ex-director de
cibersegurança da NSA) afirmou que não há quebra do RSA
e que a criptografia de curvas elípticas continua sólida.
A Mozilla disse que não foi informada da descoberta, mas
entende que houve um avanço substancial contra pelo menos
um sistema de chave pública amplamente usado. Regista-se
a divergência como divergência: **o facto estabelecido é
a aceleração do calendário, não a quebra de um
algoritmo** (Crypto ID).

**O que isto muda para o Pix e para o sistema bancário
brasileiro.** O manual de segurança do Banco Central, na
versão 6.00, exige **assinatura digital com RSA nas
mensagens de pagamento** e conexões que combinam o próprio
RSA com curvas elípticas — e **não menciona criptografia
pós-quântica**. Uma quebra prática das curvas exporia o
conteúdo de comunicações capturadas; uma quebra do RSA
abriria o risco de falsificar assinaturas ou de alguém se
passar por uma instituição — embora o invasor ainda
tivesse de vencer outras barreiras, como o acesso
restrito à rede financeira (Times Brasil, com Marcelo
Branquinho, CEO da TI Safe; Leonardo Maximiliano,
DominiPay/DSEC Labs; Manoel Lúcio, CTO da NearX). Para o
cliente, o risco directo é pequeno — a chave Pix, sozinha,
não esvazia uma conta — mas uma fraude em larga escala
atingiria o cliente por tabela. Trocar o algoritmo num
sistema que funciona dia e noite é a parte difícil: em
2022, o BC, a Brazil Quantum e a Microsoft, com apoio da
Fenasbac, testaram no ambiente do Pix um algoritmo
pós-quântico chamado **Picnic** — e as versões avaliadas
**não atendiam à exigência de desempenho**. Os padrões
que vieram depois (ML-KEM/ML-DSA) precisam passar pela
própria prova, em homologação e com a carga dos horários
de pico; a receita dos entrevistados começa pelo
inventário criptográfico, segue por modo híbrido na troca
de chaves e exige transição própria para assinaturas e
autenticação. No Brasil, o calendário já começou a
desenhar-se por outras vias: a **ICP-Brasil incluiu
algoritmos pós-quânticos (ML-KEM e ML-DSA) nos seus
padrões em janeiro de 2026** (Instrução ITI nº 35/2026);
a proposta da ABIN é recomendação, não norma; e não foi
localizada, até 08/12/2026, nenhuma exigência do BCB de
migração pós-quântica para o Pix ou o SPB. A pesquisa
Global Digital Trust Insights 2026 (PwC) informa que
menos de 10% das organizações ouvidas priorizam a
preparação quântica no orçamento e só 3% adoptaram todas
as medidas necessárias; a Febraban previu R$ 50,4 bilhões
de investimento dos bancos em tecnologia em 2026, sem
indicar quanto vai para a troca de algoritmos. O assunto
chegou à programação do Febraban Tech. Fora do sistema
financeiro, o episódio tem um corolário de engenharia
social imediato: **nem banco nem Banco Central ligam a
pedir para "actualizar a criptografia" ou a chave Pix —
se isso acontecer, é golpe** (Times Brasil).

**Dois antecedentes que o episódio reabre.** Primeiro, em
julho de 2026 um ataque derivado do Claude contra o HAWK,
então esquema de assinatura candidato, recuperou uma chave
de assinatura a partir de um parâmetro de teste — o HAWK
foi retirado um dia depois, sem afectar sistemas em
produção. **Actualização do round 97 (10/12/2026):** o
ataque reduziu a recuperação de chave do HAWK-256 de cerca
de 2^64 para 2^38 operações (quready.com, 09/12/2026) —
fecha o item em aberto do round 87. Modelos de IA já apareciam em pesquisa
criptográfica antes de dezembro; dezembro é o primeiro
caso em que o achado muda o calendário público de um
governo (Crypto ID). Segundo, o risco **"forge later"**
(forjar depois): o presidente da ANCD, Márcio Nunes,
alerta que assinaturas electrónicas em documentos de alto
valor ou longa duração entram no mesmo horizonte de risco
do "harvest now, decrypt later" — uma assinatura feita
hoje com um algoritmo enfraquecido pode ser forjada
depois, quando o ataque ficar barato. Para uma prova de
solvência que deve continuar verificável por décadas, a
assinatura é o ponto mais exposto (Crypto ID).

**Implicação directa para o BankProof.** O esquema de
assinatura dos objectos de prova **não está fixado na
especificação** (docs/06 fala apenas em "a assinatura do
banco") — e o evento de dezembro torna essa lacuna um
requisito com datas, não uma pergunta aberta: a prova
precisa de **criptoagilidade** (troca de algoritmo sem
quebrar a verificação de provas antigas), de um caminho
de migração para ML-DSA (ou SLH-DSA) alinhado aos marcos
do NIST (depreciar após 2030, proibir após 2035) e da
ABIN (híbrido em activos críticos até 2029), e de um
inventário criptográfico próprio antes de qualquer
escolha — a mesma receita que os entrevistados dão para
o Pix. Ver §11.7 (a pergunta aberta pós-quântica, agora
com datas) e a nova alínea em §11.6.7.

### 11.6.7 O que isso implica para o BankProof

- **O elo fraco é o intermediário, não o trilho.** Nos três
  ataques com desvio de dinheiro, o ponto de entrada foi
  um prestador (ou seu funcionário) com credenciais
  legítimas — nunca uma quebra da criptografia do Pix ou
  do SPI. Isso valida o modelo de ameaças do §11.2
  (comprometimento de cadeia de suprimento, insider) e o
  requisito nº 7 do §11.3 (registro de terceiros, estilo
  DORA, com alternativa de contingência).
- **A reconciliação independente é o detector.** O dinheiro
  desviado saiu de contas de liquidação no BCB — saldos
  que um objeto de prova reconciliado com o banco central
  tornaria visível no primeiro ciclo de publicação. O
  ataque à C&M durou menos de três horas; uma prova
  publicada por hora, ou por evento, teria marcado o
  rombo enquanto ele acontecia — e, sobretudo, teria
  marcado a *ausência* da publicação seguinte como
  evidência, em vez de silêncio.
- **Suspensão preventiva é o terceiro estado do painel.**
  O BNB suspendeu o Pix por três dias por precaução, com
  comunicado público e retomada atestada — o caso concreto
  da pergunta aberta do §11.7: "não consegue publicar
  porque foi atacado" precisa ser um estado visível do
  painel, com evidência e prazo, distinto de "não quer
  publicar".
- **Não somar populações diferentes.** A série do MED
  (§10.9) mede contestações de fraude de consumidores; os
  99 incidentes do REF medem eventos comunicados ao BCB
  por instituições supervisionadas; os casos desta seção
  são incidentes nominais com desvio ou exposição. São três
  populações — somá-las produziria um número sem sentido.
- **Credencial é controle de solvência.** A credencial
  vendida por R$ 15.000 moveu centenas de milhões. Gestão
  de acessos privilegiados, rotação e revogação de chaves e
  assinatura multissetorial da prova (§11.2–11.3) não são
  "requisitos de TI": são o que impede que um único par de
  credenciais fabrique ou esconda uma prova de solvência.
- **Dezembro de 2026: a criptoagilidade ganhou datas.**
  O evento da criptografia (§11.6.6) não quebrou nenhum
  algoritmo em público, mas pôs datas no calendário — NIST
  2030/2035, ABIN 2029/2035, Chrome 15 de março de 2027 —
  e mostrou que a pressão pode vir de modelos de IA que já
  existem, não só de um computador quântico sem data. Uma
  prova de solvência que deve ser verificável por décadas
  não pode ter o algoritmo de assinatura como detalhe de
  implementação: precisa de criptoagilidade e de um plano
  de migração para ML-DSA/SLH-DSA desde já, com as provas
  antigas a continuar verificáveis depois da troca. O
  risco "forge later" aplica-se directamente à prova: uma
  assinatura de hoje, forjada amanhã, reescreve o passado.
- **O desligamento é uma alavanca real do BCB — e foi
  usada fora do contexto cibernético.** Em 26 de novembro
  de 2026, no âmbito da Operação Cofre Ativo (MP-SP e
  Polícia Civil, contra uma estrutura de pagamentos de
  apostas ilegais), a Justiça determinou que o Banco
  Central desligasse duas instituições de pagamento do Pix
  e suspendesse as operações de uma terceira, com saldos
  congelados (MP-SP, 26/11/2026; Ministério da Fazenda).
  O mesmo instrumento que desligou preventivamente a C&M
  em 30 de junho de 2025 serve para cortar um participante
  do sistema — o que reforça o terceiro estado do painel
  (o caso do BNB, no bullet acima): "desligado pelo BCB" é
  um estado observável, distinto de "atacado" e de "não
  quer publicar".
- **Novembro de 2026: o cadastro virou o alvo.** Quatro
  exposições em massa num só mês (CVP 7,6 milhões, Tesouro,
  Banco do Brasil, Pluxee) não moveram dinheiro — mas o
  cadastro exposto é a matéria-prima do golpe que compra a
  próxima credencial. A prova de solvência precisa de um
  estado para "atacado e a vazar cadastro, operações
  normais", distinto de "atacado e parado" (o terceiro
  estado do BNB) e de "não quer publicar".
- **O TLS público já migrou; o trilho de pagamentos, não.**
  Em 1 de dezembro de 2026, os quatro maiores bancos
  brasileiros já negociavam troca de chaves híbrida
  pós-quântica nas suas páginas e logins (§11.6.8) — e o
  manual do Pix v6.00 continua sem uma menção a PQC. A
  migração chega primeiro à fachada, onde o custo é baixo
  e o padrão é de prateleira, e por último ao trilho, onde
  o custo é a latência de milissegundos e a assinatura de
  cada mensagem. Para a prova, a lição é a mesma: a
  assinatura é o componente mais caro de migrar — e é por
  isso que tem de ser desenhada como substituível desde o
  primeiro dia. E a ressalva vale nos dois sentidos: TLS
  híbrido no *login* não diz nada sobre o cofre, tal como
  uma prova válida não diz nada sobre o sistema que a
  produziu.
- **O tempo do atacante mudou.** O BCB observa agentes de
  IA a conduzir ofensivas desde outubro de 2026; um
  atacante que não cansa torna a monitorização contínua o
  controlo vinculativo — não o pentest anual, que é uma
  fotografia de um dia. O próprio levantamento do REF mostra
  a lacuna: só 30% das instituições usam IA na detecção de
  fraudes, só 42% reavaliam periodicamente o risco de cada
  prestador e só 43% avaliam periodicamente a segurança das
  suas APIs. Uma prova publicada por hora, com conciliação
  tempestiva, é o equivalente, do lado da solvência, à
  monitorização contínua do lado da segurança.
- **A BN254 caiu primeiro — a curva é um parâmetro, não
  uma constante (6 de dezembro de 2026).** A Ethereum
  Foundation declarou a BN254 insegura, inclusive contra
  atacantes clássicos (§11.6.9): é a primeira curva em
  produção formalmente desclassificada no evento de
  dezembro, e é a curva por defeito dos zk-SNARKs no
  Ethereum. A docs/13 mede Groth16 sobre BN254 e descreve
  o Groth16 de referência sobre a BLS12-381 — nenhuma das
  duas curvas é "a curva do projecto", e é assim que tem de
  ficar: o desenho da prova deve fixar a afirmação e deixar
  a curva como parâmetro com versão, com as provas antigas
  re-verificáveis depois da troca. As provas baseadas em
  hashes (STARK/FRI) não dependem de curva de emparelhamento
  e não são atingidas por este aviso — a preferência do
  §13.5, ponto 1, passa a ser também uma mitigação de um
  risco datado, não só uma posição de princípio.

### 11.6.8 8–9 de dezembro de 2026: a curva elíptica é nomeada — e o TLS dos bancos já é pós-quântico

Dois dias depois do fecho do §11.6.6, a pergunta que o
round 47 deixara em aberto — *quais algoritmos?* — ganhou
uma primeira resposta, por fontes jornalísticas, e o mapa
da migração pós-quântica ganhou um dado novo: a fachada
pública dos maiores bancos brasileiros já negocia troca de
chaves pós-quântica, enquanto o trilho de pagamentos ainda
não.

**A curva elíptica é nomeada (7–8 de dezembro de 2026).**
O *New York Times* (7/12/2026, Dustin Volz e Charlie
Savage) noticiou, citando pessoas familiarizadas com o
assunto, que os modelos da Anthropic descobriram em
outubro uma fraqueza na **criptografia de curvas elípticas
(ECC)** e que os da OpenAI a reproduziram em grande parte
em novembro; as fontes descreveram um "ataque matemático
sério" (*serious mathematical attack*) à ECC. A gravidade
não foi determinada pelo jornal: algumas fontes disseram
que o ataque é prático e **não exige computador quântico**;
uma fonte disse que só uma versão mais fraca do padrão
parece afectada. Nenhum dos dois laboratórios confirmou
que a ECC está envolvida — questionados pelo *Times*,
remeteram para a nota conjunta de 5 de dezembro — e
**nenhuma curva foi nomeada**: não está estabelecido se a
secp256k1, a curva das assinaturas do Bitcoin, é afectada
(The Block, 08/12/2026; Decrypt; Unchained). O *Financial
Times* noticiou que o RSA-2048 não foi quebrado. Segundo
o *Times*, a NSA pediu aos dois laboratórios que
restringissem a investigação criptográfica a equipas
pequenas em coordenação estreita com a agência, e a
preocupação das autoridades americanas é que um Estado
sofisticado (a China é nomeada) encontre a mesma fraqueza
e a aplique a dados recolhidos ao longo de cerca de 15 anos.
O mercado reagiu: o bitcoin caiu para cerca de US$ 41.000,
menos 21% em sete dias (The Block). Do lado das respostas
técnicas: nove programadores do Bitcoin comprometeram-se a
desenvolver propostas de assinaturas resistentes ao
quântico até ao fim de janeiro, com o apoio do Bitcoin
Security Consortium (membros: BlackRock, Fidelity, Coinbase
e Strategy); investigadores do Ethereum disseram ao *The
Block* que grande parte do trabalho pós-quântico está feita
e que a rede está em fase de implementação — e os
programadores do Ethereum retiraram o FOCIL, ferramenta
anti-censura prevista para a actualização Hegotá, para
libertar capacidade para as prioridades pós-quânticas
(The Block, 08/12/2026). Regista-se a mudança de estado
com precisão: **a ECC foi nomeada por fontes do *Times*,
não por confirmação oficial** — a leitura de Valsorda (as
curvas de 256 bits como prováveis atingidas, §11.6.6) ganha
apoio, mas continua por confirmar, e a divergência entre
especialistas mantém-se.

**O TLS público dos bancos já é híbrido pós-quântico
(1 de dezembro de 2026).** A leitura mensal do
PostQuantumSecurity.org (varrimento de 1/12/2026, sobre
os 100 maiores bancos do mundo por activos, S&P Global)
encontrou **64 de 100 páginas iniciais** e **52 de 97
logins de banca online** a negociar troca de chaves híbrida
pós-quântica (X25519MLKEM768 — X25519 clássico + ML-KEM-768
do NIST); os logins subiram de 51 de 97 em 1 de novembro.
A América Latina regista 8 de 8 *hosts* com PQC (100%) e,
no Brasil, os quatro bancos medidos — **Itaú Unibanco,
Banco do Brasil, Bradesco e Caixa Econômica Federal** —
negociam a troca híbrida tanto na página inicial como no
login. **Zero certificados pós-quânticos** foram
observados em toda a amostra, e 44 *hosts* continuam
limitados a TLS 1.2. A ressalva metodológica é decisiva e
o próprio rastreador a faz: a medição cobre apenas as
ligações TLS públicas — que podem terminar numa CDN, não
no banco — e **nada diz sobre os sistemas internos** de
pagamentos, autorização de transferências, custódia ou
livros de saldos (PostQuantumSecurity.org; CryptoSlate;
Newisty; Gazewire, 04–08/12/2026). Uma leitura paralela
(AERE, 04/12/2026) confirma que todos os bancos medidos
no Brasil, no Japão, no Reino Unido, no Canadá e na
Austrália estão "protegidos" nesse sentido restrito.

**O calendário brasileiro ganha datas (3 de dezembro de
2026).** O Instituto Nacional de Tecnologia da Informação
(ITI) divulgou detalhes da preparação da ICP-Brasil para a
transição pós-quântica: há discussões com o Banco Central,
instituições financeiras e grupos técnicos do Open Finance
sobre a adopção dos novos padrões; o planeamento considera
**2027 como o ano de consolidação** dos trabalhos com os
novos algoritmos e **2028 como horizonte para o início da
migração** das infraestruturas, com o cronograma detalhado
ainda em elaboração (ITI, via BitNotícias, 03/12/2026).
A Pesquisa Febraban de Tecnologia Bancária 2026 indica que
**71% dos bancos brasileiros consideram que a computação
quântica terá relevância no curto ou médio prazo** (idem).
**Nenhuma exigência do BCB de migração pós-quântica para o
Pix ou o SPB foi localizada até 09/12/2026** — o item em
aberto do round 47 continua em aberto, agora com um
calendário indicativo (ITI 2027/2028) em vez de vazio.

**Leitura para o BankProof.** O contraste é o facto novo
mais relevante desta secção: a fachada pública dos quatro
maiores bancos brasileiros já negocia ML-KEM híbrido,
enquanto o manual de segurança do Pix v6.00 continua a
exigir RSA + curvas elípticas sem menção a PQC (§11.6.6).
A prova de solvência senta-se entre as duas realidades —
e a sua assinatura, ainda por especificar (docs/06), fica
agora sob duas pressões datadas em simultâneo: a pergunta
clássica, encontrada por IA, sobre a robustez da ECC, e o
calendário de migração para o ML-DSA. A ressalva do
rastreador aplica-se também ao projecto: um *login* com
TLS híbrido não prova nada sobre o cofre — tal como uma
prova de solvência não prova nada sobre o sistema que a
produz, só sobre os números que ela cobre. A criptoagilidade
(§11.6.7) passa a ter de cobrir os dois cenários: trocar o
algoritmo porque o calendário o exige, e trocar o algoritmo
porque um achado o impôs.

### 11.6.9 9 de dezembro de 2026: a BN254 é declarada insegura — e o mês do cadastro ganha os seus desdobramentos

No dia seguinte ao fecho do §11.6.8, a curva elíptica que
faltava nomear ganhou um nome — não a secp256k1, mas a
**BN254**, a curva dos zk-SNARKs do Ethereum. É o primeiro
caso do evento de dezembro em que uma curva em produção é
formalmente desclassificada por uma fonte primária, e é o
caso que mais directamente toca o BankProof: a docs/13
regista medições com Groth16 sobre BN254, e a BN254 é a
curva por defeito de quase todos os sistemas de prova
implementados no Ethereum.

**O aviso da Ethereum Foundation (6 de dezembro de 2026,
14:12 UTC).** Num aviso de segurança assinado pelos
investigadores Justin Drake e Antonio Sanso, publicado no
blogue da Ethereum Foundation e na rede X, a fundação
diz que a **BN254 "should now be treated as insecure,
including against classical, non-quantum attackers"** —
deve passar a ser tratada como insegura, inclusive contra
atacantes clássicos, sem computador quântico. A BN254
(também chamada alt_bn128) é a curva de emparelhamento
usada para verificar provas de conhecimento zero em
aplicações como o **Tornado Cash**, a **RAILGUN** e os
**Privacy Pools**; o aviso recomenda aos utilizadores do
Tornado Cash que retirem os fundos "calmamente, ao longo
das próximas semanas", sem pressa — uma transacção por
depósito, para uma carteira que controlem, com endereço
novo por levantamento, sem nunca partilhar a nota de
depósito —, remete os utilizadores da RAILGUN e dos
Privacy Pools para as orientações de cada aplicação e pede
a **rollups, pontes e aplicações que usem provas BN254, em
qualquer cadeia**, que reexaminem a sua defesa em
profundidade. A fundação sublinha o que **não** está em
risco: "Ethereum L1 is not at risk. ETH and tokens held in
ordinary wallets are not affected and need no action." O
aviso **não publica nenhum método de ataque, custo, data
de descoberta nem autor do achado**, e não relata nenhuma
exploração activa nem fundos roubados até 07/12/2026 (The
Block; crypto.news; Cointelegraph; The Register,
06–07/12/2026). As quatro pools de ETH do Tornado Cash
detinham cerca de **306.483 ETH, ~US$ 444 milhões**, no
domingo do aviso, segundo o The Block (via seedcrypt).

**O que já se sabia sobre a BN254 — e o que o aviso
acrescenta.** A BN254 foi desenhada para ~128 bits de
segurança, mas desde o ataque exTNFS de 2016 que a sua
segurança estimada é inferior: a EIP-2537 (fevereiro de
2020, co-autoria do próprio Sanso) atribuía-lhe cerca de
**80 bits, contra mais de 120 da BLS12-381**; um artigo
de 2026 de Gautam Botrel, "Twisted Towers: Fully Costed
Special Tower NFS Attacks on BLS12-381 and BN254", dá a
análise de custo completa do ataque STNFS às duas curvas
(citado via The CyberSec Guru, não lido directamente nesta
ronda). Vitalik Buterin escreveu no mesmo dia que o aviso
**não se baseia num ataque novo**: a BN254 já estaria nos
~**78 bits** antes de qualquer achado novo, e os avanços
rumorados poderiam levá-la para perto dos **60 bits** — o
que tornaria um ataque cerca de 260.000 vezes mais barato
(Cointelegraph; CoinCentral; seedcrypt). Drake, na rede X:
"a BN254 tem sido a base dos SNARKs baseados em curvas no
Ethereum desde a introdução do precompile de emparelhamento
em 2017. Durante nove anos serviu-nos bem. Este é o fim de
uma era." A fundação aponta como objectivo tornar o
Ethereum resistente tanto ao quântico como aos ataques
descobertos por IA **até meados de 2028** (The Block), e a
segunda devnet pós-quântica do Ethereum estava marcada
para 8 de dezembro, com 65.536 validadores (crypto.news).
O aviso não liga explicitamente a BN254 ao achado da
Anthropic/OpenAI — Drake referiu, na rede X, achados
criptanalíticos que os laboratórios de IA mantêm sob sigilo
— e **continua por nomear a curva (ou curvas) do achado
de outubro/novembro**: a secp256k1 segue por confirmar, e
a P-256 segue sob a leitura de Valsorda, também por
confirmar (§11.6.6, §11.6.8).

**O Pix, segundo cinco especialistas, a 3 de dezembro.**
A coluna AI-451 do Times Brasil/CNBC (03/12/2026) ouviu
cinco especialistas em cibersegurança sobre o risco para
o Pix e os bancos: **"não há sinal de que o sistema tenha
sido comprometido, nem demonstração pública de ataque capaz
de fazê-lo"** (Marcelo Branquinho, CEO da TI Safe); as
informações públicas de 3 de dezembro não indicam
comprometimento do Pix nem dão ao cliente motivo para
mudar a forma como usa o serviço. O risco estratégico é
alto, mas o risco operacional imediato não pode ser
quantificado com as informações públicas (Leonardo
Maximiliano, DominiPay/DSEC Labs); uma quebra prática das
curvas exporia o conteúdo de comunicações capturadas e uma
quebra do RSA abriria o risco de falsificar assinaturas —
embora o invasor ainda tivesse de vencer outras barreiras,
como o acesso restrito à rede financeira (Branquinho;
Manoel Lúcio, CTO da NearX). Regista-se a avaliação como
avaliação datada (03/12), não como garantia.

**Leitura para o BankProof.** A BN254 é o primeiro
componente criptográfico em produção a ser formalmente
desclassificado no evento de dezembro — antes dela, só
havia avisos de calendário (NIST, Chrome) e um achado sem
curva nomeada. Três consequências directas. **Primeiro,**
a docs/13 usa a BN254 como corpo de medição (o Groth16
sobre BN254 da medição da Wavect, §13.3.7) e descreve o
Groth16 de referência sobre a BLS12-381 (§13.3.1): a
medição continua válida como medição, mas qualquer desenho
que assumisse a BN254 como curva de produção passa a ter
de a tratar como **parâmetro substituível, não como
constante** — e a BLS12-381, embora com mais de 120 bits
atribuídos, partilha a família de ataque STNFS e está sob
a mesma reavaliação (Botrel, 2026). **Segundo,** o aviso
valida a escolha do §13.5, ponto 1 (preferir sistemas
transparentes baseados em hashes): as provas STARK/FRI
não dependem de nenhuma curva de emparelhamento e, por
isso, não são atingidas por este aviso — a diversificação
de risco entre "prova por curva" e "prova por hash" deixa
de ser preferência estética e passa a ser mitigação de um
risco datado. **Terceiro,** o padrão do aviso é o padrão
que o projecto deve copiar: a fundação publicou o que
sabia (a curva, os sistemas afectados, o que fazer), o que
não sabia (o método, o custo) e o que não estava em risco
(a L1, as carteiras comuns) — sem esperar pelo ataque.
Uma prova de solvência que dependa de uma curva deve
poder dizer o mesmo, na mesma hora, sobre a sua própria
curva. Ver §11.6.7 (nova alínea) e docs/13 §13.5 (nova
leitura, ponto 10).

**Fecho dos itens de novembro — verificação do round 67
(09/12/2026).** O Banco do Brasil ganhou os seus factos
centrais (§11.6.5, actualizado nesta ronda); a CVP ganhou
o comunicado aos titulares, sem conclusão da perícia; o
iFood ganhou o comunicado oficial de 19/11; a Pluxee
ganhou o antecedente belga de 02/11; a operação da PF
contra a Caixa Econômica Federal (04/11) entra como caso
distinto da CVP. **Sem actualização:** o Tesouro Nacional
(causa e origem por divulgar) e a Operação Black Token
(sem desdobramento desde 01/12). **Sem incidente novo de
chaves Pix em dezembro localizado até 09/12** — a contagem
mais recente continua a da Yaso (12.º incidente de 2026,
17.º desde o lançamento). **A página de registo de
incidentes do BCB continua por localizar** — quarta
tentativa (rondas 38, 47, 57, 67); o que a ronda encontrou
em vez dela foi a **Instrução Normativa BCB nº 412, de 26
de setembro de 2023**, que estabelece os procedimentos
operacionais para a comunicação aos titulares em caso de
incidente com dados pessoais em base relacionada com o Pix:
o BCB identifica os titulares afectados e envia a cada
participante, pelo STA, um ficheiro APIX003 com a relação
de chaves cujos titulares devem ser comunicados — ou seja,
o mecanismo de registo existe e é operacional, mesmo que
a página pública não tenha sido localizada. **Nenhuma
exigência do BCB de migração pós-quântica para o Pix ou o
SPB foi localizada até 09/12/2026** — o item em aberto do
round 47 continua em aberto.

### 11.6.10 10 de dezembro de 2026: a oitava volta — duas operações da PF contra a Caixa, a instabilidade do app, e o pós-aviso BN254

A oitava volta não traz um caso novo de novembro: traz
dois casos novos de dezembro com a Caixa Econômica Federal
como alvo, um caso de novembro que o round 67 não tinha
registado, e o desfecho medido do aviso da BN254 — com as
respostas dos projectos afectados e a avaliação
independente do achado de reticulados.

**Operação Escudo Financeiro — 8 de dezembro de 2026.**
A Polícia Federal deflagrou a **Operação Escudo
Financeiro** para apurar a prática de furto mediante fraude
electrónica contra instituição financeira pública federal
— a **Caixa Econômica Federal**. Foram cumpridos dois
mandados de busca e apreensão no município de
Silvanópolis/TO, em endereços urbano e rural vinculados ao
investigado, por determinação da 4ª Vara da Justiça Federal
de Palmas/TO. A investigação começou a partir de
comunicação da Caixa sobre movimentações fraudulentas
realizadas numa conta bancária de cliente, por meio de
aplicativo electrónico, com um prejuízo financeiro de
**R$ 40 mil** à empresa pública; as diligências e as
análises técnicas permitiram identificar indícios de
autoria relacionados com a utilização de dispositivos
electrónicos e conexões de internet empregues na execução
das fraudes. Os investigados poderão responder, em tese,
pelo crime de furto mediante fraude praticada por meio
electrónico, cuja pena pode alcançar até 8 anos de
reclusão. Caso distinto da operação de 04/11 (§11.6.5) e
da Operação Black Token (§11.6.4): aqui o vector é a fraude
electrónica contra a conta de um cliente, não o ataque
coordenado a sistemas internos (nota da PF, gov.br,
08/12/2026, 07h45).

**Operação Chave Mestra — 5 de novembro de 2026
(correcção de omissão).** A Polícia Federal deflagrou a
**Operação Chave Mestra** para combater fraudes bancárias
supostamente praticadas por **empregado da Caixa Econômica
Federal** no município de Canarana/MT. Foram cumpridos dois
mandados de busca e apreensão, expedidos pela Justiça
Federal em Barra do Garças/MT, em endereços vinculados ao
investigado. As investigações começaram após comunicação da
própria instituição financeira, que identificou
movimentações suspeitas em contas de clientes, associadas à
utilização indevida de credenciais e a procedimentos
operacionais internos; o investigado teria aproveitado as
facilidades do exercício das suas funções para cadastrar e
solicitar senhas e vincular e desbloquear cartões bancários
sem autorização dos titulares, seguindo-se movimentações
não reconhecidas pelas vítimas, incluindo saques, compras e
transferências. Há indícios de múltiplos clientes
potencialmente lesados, com a extensão dos danos ainda por
apurar; a investigação identificou ainda indícios de
tentativa de dificultar a apuração mediante interferência
no sistema de videomonitoramento da agência. Os factos são
investigados, em tese, como peculato, furto e inserção de
dados falsos em sistema de informações (nota da PF, gov.br,
05/11/2026). Datada antes do round 67 e não registada nele
— regista-se agora como correcção de omissão. É o segundo
caso de 2026 com vector interno numa instituição financeira
(a par do funcionário da C&M no ataque ao Pix, §11.6.2) e
o terceiro caso do mês de novembro com a Caixa como vítima
ou palco (CVP, 06/11; esta operação, 05/11; operação de
04/11) — três casos distintos, sem ligação pública entre
eles.

**A instabilidade do app da Caixa — fim de semana de
28–30 de novembro de 2026.** A Caixa confirmou
instabilidade em alguns sistemas e aplicações — Caixa Tem,
sistemas de FGTS e INSS, o aplicativo e o internet banking
— e disse que as equipas técnicas trabalhavam para
restabelecer os serviços, **sem explicar a causa**. Segundo
o Portal Salvador FM, os problemas começaram no fim de
semana e intensificaram-se na segunda-feira, 30 de
novembro; o Downdetector chegou a cerca de 500 notificações
no pico de queixas. O ataque hacker aparece nestas notas
como suspeita, não como facto — e **não há ligação pública
entre a instabilidade e a Operação Black Token** (01/12),
nem com o vazamento da CVP (06/11): as notícias misturaram
as duas histórias porque chegaram juntas, mas as fontes
não as ligam (locodigital, 07/12/2026). Regista-se como
indisponibilidade de serviço de causa por esclarecer, não
como incidente de segurança confirmado — e como exemplo do
risco de conflação que o §11.7 já assinala: "não consegue
publicar porque foi atacada" e "não consegue publicar porque
está indisponível" e "não quer publicar" são três estados
distintos, e o público não os distingue sem evidência.

**O pós-aviso BN254: as retiradas e as respostas
(07–09 de dezembro de 2026).** As quatro pools de ETH do
Tornado Cash detinham ~306.483 ETH, ~US$ 444 milhões, no
domingo do aviso (§11.6.9). Até à noite de segunda-feira,
07/12, os utilizadores tinham retirado cerca de **US$ 48
milhões em ~1.270 transacções** (ETHBEAT, via CoinDesk,
08/12/2026) — e **mais de US$ 400 milhões, cerca de 90%
dos fundos, permaneciam** nas pools (~US$ 422 milhões
restantes). As retiradas são fuga de utilizadores, não
perdas: nenhuma prova forjada, nenhum roubo relatado até
esta data. Os dois projectos nomeados no aviso responderam
no próprio dia 06/12, na rede X. A **RAILGUN** disse que
nenhuma vulnerabilidade específica foi detalhada ou provada
e que, se um ataque prático for verificado, há um caminho
de actualização por governação — um voto pode passar em
sete dias, segundo Drake — e que a v3, com arquitectura
modular, pode adoptar novos sistemas de prova à medida que
amadurecem (Kieran Mesquita, contribuidor); cerca de **US$
1,7 milhão** saiu da RAILGUN desde o aviso (ETHBEAT, via
Cointelegraph, 07/12/2026), num total detido de ~US$ 100
milhões (Drake). Os **Privacy Pools** disseram que não há
pressa em retirar — nenhum ataque publicado, nenhum fundo
tocado, um ataque prático continua fora de alcance — e que,
mesmo que a BN254 fosse quebrada, os depósitos e
levantamentos passados manter-se-iam privados; o projecto
trabalha já na actualização criptográfica da V2 e recomenda
aos utilizadores que migrem da V1 imutável quando lhes for
conveniente. A **Linea** confirmou que usa a BN254 para
verificar as suas provas no Ethereum (seedcrypt). A
verificação final on-chain do **ZKsync** também corre
sobre BN254 (PandaSecurity, via dev.to, 09/12/2026). A
proposta de Buterin de acelerar a EIP-8288 e o leanPCS
para junho de 2027 e o arranque da pq-devnet-2 a 08/12
estão registados em docs/13 (entradas 58–59) — aqui fica o
apontamento de que o aviso produziu respostas
operacionais, não só reacção de mercado.

**O evento de dezembro ganha a sua avaliação independente
e o seu travão (07–09 de dezembro de 2026).** O
**Cryptography Incident Review Group (CIRG)** — painel de
21 criptógrafos — publicou a 30 de novembro a sua
avaliação inicial dos achados da Anthropic sobre
reticulados: o algoritmo quântico quase-polinomial contra
certos problemas de reticulados exige, aplicado aos
padrões ML-KEM e ML-DSA do NIST, "vastly more
computation" do que os melhores ataques conhecidos — que
já estão muito além do alcance prático — e a escala do novo
ataque é "galactic"; mesmo 2^1000 operações quânticas
ficariam muito abaixo do custo do ataque para os menores
conjuntos de parâmetros, e o significado do ataque é
assintótico, não prático. O CIRG regista ainda que a
Anthropic não encontrou melhoria em ataques clássicos a
criptossistemas de reticulados nem em ataques quânticos a
reticulados não estruturados. A avaliação está registada em
docs/13 (entrada 60) — aqui fica o apontamento, porque é a
primeira fonte independente a confirmar a leitura do
§11.6.6: os artigos de 30/11 não quebram os padrões
pós-quânticos. A síntese da Kaspersky (07/12/2026) data o
início da sequência: a 23–24 de novembro, a Anthropic e a
OpenAI publicaram quase em simultâneo provas do problema
VP≠VNP — primo algébrico do P≠NP, relevante para a
criptografia assimétrica. A **Anthropic** bloqueou a
criptoanálise assistida por IA nos seus modelos — Claude
Opus 5.5, Fable 5.2 e Mythos 5.2 — proibindo o
desenvolvimento de novos ataques contra algoritmos
amplamente implantados e os seus fundamentos matemáticos
(Aviatrix, 09/12/2026). A curva (ou curvas) do achado de
outubro/novembro **continua por nomear oficialmente** —
o NYT de 08/12 (via The Block; Unchained) confirma a ECC
apenas por fontes, a secp256k1 continua por confirmar, e
nenhum laboratório confirmou a ECC; ver §11.6.8, sem
novidade oficial desde então.

**O padrão do fornecedor, fora do Brasil — 19 de novembro
de 2026 (correcção de omissão).** No mesmo dia,
**JPMorgan Chase, Visa e Mastercard** confirmaram a
exposição de dados de clientes por um **prestador de
serviços terceiro** — nenhum dos três nomeou o fornecedor
nem divulgou quantos clientes foram atingidos: a Chase
disse que os atacantes acederam a dados de marketing
detidos por fornecedores, possivelmente nomes e e-mails de
clientes; a Mastercard, que um prestador expôs e-mails de
um pequeno subconjunto de titulares de um programa de
benefícios específico; a Visa, que o incidente ocorreu num
prestador na Ásia-Pacífico e que nenhum dado de pagamento,
como números de cartão, foi afectado. O grupo de extorsão
**n0n** — activo desde setembro de 2026 — listou as três
empresas no seu sítio de fugas a 16 de novembro, com um
prazo de 48 horas, e publicou os dados a 19 de novembro; a
Reuters contou mais de 16.000 endereços de e-mail de
clientes nos dados publicados, sem os verificar. A
BleepingComputer aponta a **Qubole** — empresa de análise
de dados em nuvem, da Idera — como o prestador suspeito:
entre 14 e 26 de outubro, um actor usou credenciais da
conta AWS da Qubole para assumir papéis IAM que os
clientes tinham criado para confiar na Qubole; a relação
de confiança sobreviveu à relação comercial. A análise da
LevelBlue aos três arquivos publicados encontrou o mesmo
tipo de sistema — um serviço de benefícios premium, como
concierge ou balcão de viagens — sem números de cartão,
códigos de segurança ou senhas, e listas de contactos de
funcionários (123 na JPMorgan, 47 na Visa) que podem
servir de lista de phishing. Datado antes do round 67 e
não registado nele — regista-se agora como correcção de
omissão, e como caso adjacente: não é banco brasileiro nem
Pix, mas é o mesmo padrão do §11.6.2 e do REF §2.5 (§11.6.1)
à escala global — o elo fraco é o terceiro, e a credencial
do terceiro sobrevive ao contrato.

**Fecho dos itens de novembro — verificação do round 77
(10/12/2026).** A **Operação Black Token** continua sem
desdobramento público novo desde 01/12 — a nota da PF
continua a ser a fonte primária mais recente e o prejuízo
identificado continua em cerca de R$ 3 milhões. O
**Banco do Brasil** continua sem divulgar oficialmente o
número de clientes atingidos; um rastreador gerado por IA
(Privacy Unpacked, actualizado a 08/12/2026) apresenta
agora os 22,7 milhões como "confirmados" — isso **não é
uma confirmação**: a página repete a alegação do vendedor
e a data da primeira notícia, e a fonte primária continua
a ser a alegação, nem confirmada nem negada pelo banco.
A **CVP** continua sem conclusão pública da perícia nem
lista completa dos campos por titular. O **iFood**
continua sem divulgar o número de pessoas afectadas no
incidente de 14/11 (base declarada de cerca de 65 milhões
de clientes, via MaquinaWeb). O **Tesouro Nacional**
continua sem actualização após o comunicado de 13/11
(página modificada em 18/11); causa e origem por
divulgar. A **Pluxee** continua sem divulgar o número de
titulares atingidos, no Brasil e na Bélgica. A operação da
PF contra a **Caixa Econômica Federal** de 04/11 continua
sem seguimento localizado — a nota de 05/11 continua a
mais recente. **Sem incidente novo de chaves Pix em
dezembro localizado até 10/12** — a contagem mais recente
continua a da Yaso (12.º incidente de 2026, 17.º desde o
lançamento). **A página de registo de incidentes do BCB
continua por localizar** — quinta tentativa (rondas 38, 47,
57, 67, 77). **Nenhuma exigência do BCB de migração
pós-quântica para o Pix ou o SPB foi localizada até
10/12/2026** — o item em aberto do round 47 continua em
aberto.

**Leitura para o BankProof.** Duas operações da PF em
dezembro contra a mesma instituição (Caixa) com vectores
diferentes — fraude electrónica contra a conta de um
cliente (Escudo Financeiro) e ataque coordenado a sistemas
internos (Black Token) — e uma terceira, de novembro, com
vector interno (Chave Mestra) mostram que o "terceiro
estado" do §11.7 não é hipotético: um banco pode estar
simultaneamente sob investigação, com o app instável por
causa desconhecida e sem conseguir publicar — e o mercado
precisa de distinguir os três estados por evidência, não
por silêncio. O pós-aviso BN254 mostra o padrão de
divulgação a funcionar: fuga medida (~10% dos fundos em
~36 horas), respostas dos projectos com caminhos de
actualização e sem pânico, e nenhuma exploração relatada.
E o caso n0n/Qubole é o padrão do fornecedor na sua forma
mais pura — a credencial que sobrevive ao contrato —, o
mesmo padrão que o REF §2.5 documentou no Brasil e que a
docs/04 terá de tratar como requisito: a prova de
solvência é assinada por uma credencial como qualquer
outra, e a sua validade depende do ciclo de vida dessa
credencial — revogação incluída.

### 11.6.11 10 de dezembro de 2026: a nona volta — duas operações novas da PF, a instabilidade alargada a cinco bancos, e a semana do P-384

**Operação Rastro, 2 de dezembro de 2026 (João
Pessoa/PB).** A Polícia Federal deflagrou uma operação
para aprofundar a investigação de uma fraude bancária
electrónica que desviou **mais de R$ 1 milhão de uma
empresa**, prejuízo assumido pela Caixa Econômica Federal:
três transferências esvaziaram a conta da empresa lesada e
todo o dinheiro foi depositado numa única conta de uma
empresa administrada por um dos investigados; a chave Pix
usada no recebimento estava ligada a outra empresa do
mesmo administrador. A Caixa reconheceu a fraude e
ressarciu o valor integralmente. A investigação teve origem
no **Projeto Tentáculos** da PF, cuja base é alimentada por
informações partilhadas pelas instituições financeiras; o
inquérito corre em segredo de Justiça (PF, gov.br,
02/12/2026, 07h17). É o segundo caso de 2026 em que a PF
regista fraude electrónica contra a Caixa com prejuízo
assumido pelo banco — e o primeiro em que a origem é uma
base de informações partilhada pelos próprios bancos.

**Operação Alógrafo, 8 de dezembro de 2026 (Rio de
Janeiro/RJ).** A PF deflagrou uma operação contra fraudes
de precatórios, com um mandado de prisão e dois de busca e
apreensão na capital fluminense, a partir da prisão em
flagrante de duas mulheres numa agência da Caixa em outubro
de 2025: terceiros coordenavam interpostas pessoas para
abrir contas de recebimento de valores de precatórios (PF,
gov.br, 08/12/2026, 09h58). Caso limítrofe para esta secção
— fraude de balcão, não cibernética — registado porque o
vector é a abertura de contas por interpostas pessoas, o
mesmo mecanismo que alimenta as contas-laranja do §11.6.1.

**A instabilidade de 28–30/11 foi mais larga do que a
Caixa.** O prestador de pagamentos **D24** registou
quedas separadas nas taxas de conversão de Pix em **cinco
instituições entre 29 e 30 de novembro** — Banco Inter,
Bradesco, Itaú, Caixa e Mercado Pago — e atribuiu-as a
erros nas aplicações de *home banking* das próprias
instituições; os seus serviços permaneceram totalmente
operacionais. A janela registada para a Caixa foi **30 de
novembro, 02:40–03:21 UTC**; o Inter resolveu às 12:02
UTC do dia 30; Bradesco e Itaú tiveram mais de uma
interrupção. Não houve uma queda sincronizada única nem
uma falha confirmada da liquidação central do Pix (D24,
via davefinances.com). O fim de semana coincidiu com o
prazo da primeira parcela do 13.º salário e com a Cyber
Monday; o CEO da TI Safe, Marcelo Branquinho, apontou o
pico de acessos como "hipótese plausível" para a lentidão
— hipótese, não causa confirmada pelos bancos (viva.com.br).
A leitura do round 77 ("instabilidade da Caixa, causa por
explicar") mantém-se, mas o quadro alarga-se: foi um fim
de semana de degradação em cinco bancos, não um incidente
isolado da Caixa.

**Banco do Brasil — o número continua sem divulgação
oficial, e surge um segundo número não verificado.** O
vendedor "bozzmk" continua a alegar 22,7 milhões de
registos (DarkForums, 10/11); o BB continua sem confirmar
nem negar o total. Uma segunda cifra não verificada entrou
em circulação: cerca de **153.000 clientes afectados**,
citada pelo Latin Times (via wasteland.me) — sem origem
identificada e sem confirmação do banco. O rastreador
Privacy Unpacked continua a apresentar os 22,7 milhões
como "Confirmed", agora com uma entrada de 8 de dezembro
atribuída ao Correio do Estado — continua a ser uma
reapresentação da mesma alegação com uma data nova, não
uma confirmação; o registo em dois planos mantém-se
(facto estabelecido: acesso com credencial válida,
identificado a 12/11, comunicado a 17–18/11; alegação não
verificada: 22,7 milhões; segunda alegação não verificada:
~153.000).

**Pluxee Brasil — o comunicado oficial, lido directamente.**
A nota da Pluxee (pluxee.com.br, "Aviso importante para
você") confirma: acesso não autorizado identificado a **25
de novembro de 2026** a parte do ambiente tecnológico no
Brasil; dados acedidos — **CPF, nome do titular e número
do cartão**; senhas e biometria não acedidas; saldos e
benefícios intactos; **nenhuma transacção indevida nem
tentativa de fraude identificada até ao momento**; cartões
virtuais da base potencialmente impactada cancelados por
precaução; operações com plataformas parceiras suspensas
temporariamente e já restabelecidas. A cronologia apurada
pela imprensa: cartões cancelados a 26/11, e-mails aos
utilizadores na noite de 28/11, confirmação pública só a
29/11, depois de reportagem do C-Level (Folha de S.Paulo);
as plataformas suspensas foram o iFood, a 99Food e a
Keeta (VNC TEC). Escala de contexto, não de afectados: a
Folha regista que a Pluxee atende **156 mil empresas e 7,7
milhões de utilizadores no Brasil**, sem estimativa oficial
de afectados. **A ligação Bélgica–Brasil continua sem
confirmação** — nenhuma fonte liga o incidente belga de
02/11 (nomes, e-mails, telefones; número por divulgar) ao
brasileiro de 25/11.

**Caixa Vida e Previdência — sem conclusão forense.**
O vector de entrada continua por esclarecer ("Como o
atacante entrou, ainda não se sabe", traumazero); a
perícia forense externa continua em curso e a ANPD
analisa as medidas adoptadas. Os 7,6 milhões de clientes
activos e a notificação de 11/11 mantêm-se como registado
no §11.6.5.

**Tesouro Nacional — sem actualização; cautela de fonte.**
A nota oficial do Ministério da Fazenda (gov.br, publicada
13/11/2026, 11h37) foi lida directamente neste round: os
campos acedidos são **nome, CPF e e-mail** (cerca de 30
mil cadastros do e-Serviços) e **chaves Pix e dados de
pagamentos** (cerca de 4 mil, base analítica interna); sem
impacto financeiro; investigação técnica em curso;
comunicação à ANPD e ao CTIR Gov. Um agregador (DUPIN,
10/12/2026) republica o caso acrescentando endereços,
telefones, datas de nascimento e nacionalidade "segundo o
comunicado do Tesouro" — **esses campos não constam da
nota oficial lida directamente**; regista-se como erro de
agregador, não como facto. Causa e origem continuam por
divulgar.

**A curva continua sem nome — mas os *defaults* mudaram.**
Nenhuma fonte oficial nomeou a curva do achado de
outubro–novembro; o secp256k1 continua por confirmar.
Alfred Menezes mencionou o secp256k1 pelo nome ao discutir
a hipótese n1/3, sublinhando que é especulação
(blog.voidable.io, 07/12/2026). O que mudou foi o
comportamento dos projectos: a **3 de dezembro de 2026** o
OpenSSH trocou o *default* do `ssh-keygen` de Ed25519 para
**ECDSA P-384** (commit 5b63da2, "switch default key type
generated to ECDSA NISTP384") e passou a preferir a
assinatura híbrida **ML-DSA-44/Ed25519**; a 5 de dezembro
chegaram as assinaturas compostas **ML-DSA-87/P-384**, e a
**7 de dezembro, 03:01 UTC**, o `ssh-mldsa87-p384` entrou
na proposta por omissão. Nada disto está ainda numa
*release* — a 10.6p2, de 5 de novembro de 2026, continua
com Ed25519 por omissão, e a 10.7 é esperada "dentro de
poucas semanas" (dev.to; openworld.news; linuxguard.io).
A Reuters informou a **6 de dezembro** que a NSA pondera
restrições amplas à investigação criptográfica por
empresas de IA e que a **Anthropic, a Google e a OpenAI já
pausaram** essa investigação a pedido da NSA; a 8 de
dezembro a Anthropic anunciou o bloqueio a clientes que
usem os seus modelos para criar formas novas ou melhores
de quebrar encriptação (Reuters, 09/12/2026). Nota de
datação: a Aviatrix data o bloqueio de 09/12 e a Reuters
de 08/12 — regista-se a divergência de um dia entre as
duas coberturas, sem decidir entre elas. O maior número
RSA factorizado em público continua a ser o **RSA-896**
(setembro de 2026, métodos existentes em GPUs) e ninguém
publicou uma quebra do RSA-2048 (quready.com, actualizado
09/12/2026).

**IOSCO, 19 de novembro de 2026 — a "procrastinação
quântica" entra no registo.** O relatório final da
Organização Internacional das Comissões de Valores,
*Implications of Quantum Computing on Financial Markets*,
constata que a preparação do sector financeiro continua
concentrada em conscientização, capacitação, governança,
inventário de activos criptográficos e planeamento
preliminar, com testes de migração, validação e
implementação ainda limitados; cunha a expressão
**"quantum procrastination"** para a espera por sinais
regulatórios mais claros e coloca o tema entre as suas
prioridades para 2027. No Brasil, o relatório assinala que
a ICP-Brasil já concluiu o diagnóstico da sua Autoridade
Certificadora Raiz e entrou na fase de planeamento
(CryptoID, 19/11/2026). Correcção de omissão: o relatório
é de 19/11, anterior ao round 77, e não tinha sido
registado.

**DICT — a reconciliação fecha-se com o registo do próprio
BCB (sexta tentativa).** A pasta `Incidentes DICT` do BCB
não lista ficheiros no navegador (redirecciona para um
formulário SharePoint que devolve "Requisição inválida"),
mas a página de registo foi localizada por outro caminho:
a notícia do BCB de 22/08/2023 ("BC comunica ocorrência
em instituição de pagamento") aponta para o **"Registro de
incidentes com dados pessoais"** em
`bcb.gov.br/acessoinformacao/lgpd` (modal
`registro_de_incidentes_com_dados_pessoais`), que lista
**25 incidentes com banco de dados DICT** (mais 1 registo
não-DICT, sobre microdados de pesquisa de meios de
pagamento). Ordenados pela data de início do incidente, a
**Pefisa é exactamente o 21.º** — o que corrobora a
numeração sequencial e o ficheiro
`BC_comunica_ocorrencia_Pix-21.pdf`. **Os 12 incidentes
que faltavam na tabela do §11.6.3 entram agora nela**
(Phi, Sumup, Banpará, Pagcerto, Iugu, Unicred, BTG,
Shopee, Cronos, Cashway, MP-GO, Credifit). **O total de
2026 reconcilia-se exactamente: 34.381 chaves** = Pefisa
28.203 + Agibank 5.211 + PC-MA 828 + MP-GO 93 + Credifit
46, com as cifras do registo do BCB — o "60 por explicar"
do round 57 era a soma de dois erros nossos (Agibank
5.290 em vez de 5.211, e MP-GO e Credifit em falta).
**As contagens secundárias ficam superadas:** nem 17
(Yaso) nem 23 (ITShow) "desde o lançamento" — o registo
do BCB diz **25 incidentes DICT**; por período do
incidente, 5 tocam 2026. **Duas discrepâncias ficam em
aberto:** Banese — 395.009 na comunicação original
contra 414.526 no registo; Agibank — 5.290 (Reuters,
13/02/2026, com base no BCB) contra 5.211 no registo.
O caso do **Tesouro Nacional não consta do registo** —
as chaves estavam na base do próprio Tesouro, não no
DICT — e a tabela do §11.6.3 passa a assinalá-lo como
tal. **Sem incidente novo de chaves Pix em dezembro
localizado até 10/12** — o incidente mais recente do
registo continua a ser o da Polícia Civil do Maranhão
(23–30/04/2026), seguido da Credifit (26–28/04/2026).

**Fecho dos itens de novembro verificados no round 87.**
A **Operação Black Token** continua sem desdobramento
público desde 01/12; o prejuízo continua em ~R$ 3 milhões
e o Banco BV disse ao UOL que não identificou vazamento
de dados nem perdas financeiras no episódio. As operações
da PF contra a **Caixa** de 04/11 e a **Operação Escudo
Financeiro** de 08/12 continuam sem seguimento localizado;
a **Operação Chave Mestra** (05/11) continua sem
seguimento — a extensão dos danos e o número de vítimas
continuam por apurar. O **iFood** continua sem divulgar o
número de pessoas afectadas no incidente de 14/11 (base
declarada de cerca de 65 milhões de clientes). **Nenhuma
exigência do BCB de migração pós-quântica para o Pix ou o
SPB foi localizada até 10/12/2026** — sexta verificação,
o item em aberto do round 47 continua em aberto; o
calendário indicativo continua a ser o do ITI (2027
consolidação, 2028 início da migração).

**Leitura para o BankProof.** Dezembro junta agora quatro
operações da PF com dinheiro ou dados bancários em jogo —
Black Token (01/12, ~R$ 3 milhões), Rastro (02/12, >R$ 1
milhão, ressarcido), Escudo Financeiro (08/12, R$ 40 mil)
e Alógrafo (08/12, precatórios) — e duas delas nasceram de
informação partilhada pelos próprios bancos (Projeto
Tentáculos) ou de flagrante em agência, não de um
alerta externo. O padrão que o REF §2.5 documentou —
credencial válida, automação, conhecimento dos fluxos do
SPB — aparece agora também como rotina policial mensal,
não como excepção. E a semana do P-384 mostra o outro lado
do calendário: quando a curva é um parâmetro, os
*defaults* mudam em dias (OpenSSH, 3–7/12) sem esperar
pela divulgação do achado — a criptoagilidade do §11.6.7
deixa de ser uma recomendação e passa a ser o comportamento
observado dos projectos que o BankProof tem de copiar.

### 11.6.12 10 de dezembro de 2026: a décima volta — três operações da PF que o round 87 não viu, o alegado ataque à Caixa, e o pós-aviso da NSA com datas certas

**Operação Via Troiana, 1 de dezembro de 2026 (São
Luís/MA).** A Polícia Federal deflagrou uma operação
contra uma organização criminosa especializada em fraudes
em contas de clientes da Caixa Econômica Federal:
**14 mandados de busca e apreensão** em São Luís, São José
de Ribamar, Bacabal e Paço do Lumiar, no Maranhão. As
vítimas identificadas vivem em Santa Catarina, São Paulo,
Paraná, Minas Gerais e Rio Grande do Sul, e são, na sua
maioria, pessoas idosas. Os investigados teriam **alterado
dados cadastrais e biométricos** para fazer saques, compras
e transferências sem autorização dos clientes. O prejuízo
**pode chegar a R$ 15 milhões**. Durante as diligências,
duas pessoas apontadas como líderes do grupo foram presas
em flagrante por posse irregular de arma de fogo e
munições, e uma terceira foi presa no Aeroporto de São
Luís com telemóveis e cartões bancários, entre eles um em
nome de uma vítima (Metrópoles, via saudenaminhavida). A
Justiça autorizou a quebra dos sigilos bancário, fiscal e
financeiro dos investigados; a Caixa foi accionada e
bloqueou imediatamente os cartões identificados. A
investigação começou depois de uma auditoria da Caixa ter
identificado movimentações suspeitas em contas de clientes
idosos (Metrópoles). Um detalhe fica em plano separado: o
Metrópoles cita relatórios da própria instituição que
apontariam o envolvimento de um funcionário do banco, que
teria acedido a contas das vítimas antes das transacções
suspeitas — a informação aparece em modo hipotético, sem
nome, cargo ou acusação formal, e a PF não confirma esse
ponto; registado como linha de investigação, não como
facto (PF, gov.br, 01/12/2026, 11h12).

**Operação Mandacaru, 2.ª fase, 9 de dezembro de 2026
(Fortaleza/CE).** Segunda fase de uma operação contra um
grupo de **fraudes bancárias electrónicas e golpes em salas
de autoatendimento**, com actuação em vários estados. Mais
de 60 polícias federais cumpriram **10 mandados de prisão
preventiva e 15 de busca e apreensão** em Crateús e
Fortaleza (CE), Natal (RN) e São Gonçalo (RJ), e a Justiça
determinou o **bloqueio de bens e valores até R$ 1,7
milhão**; as medidas foram expedidas pela 22.ª Vara Federal
de Crateús. A operação é resultado da cooperação entre a PF
e as áreas de segurança da **Caixa Econômica Federal, do
Banco do Brasil e de outras instituições financeiras**,
com cruzamento de informações pela **Base Nacional de
Fraudes Bancárias Eletrônicas (BNFBE)**. A análise
financeira abrangeu **187 contas bancárias** e identificou
movimentações **superiores a R$ 38 milhões entre janeiro de
2023 e maio de 2026**, com uso de contas de passagem. A
1.ª fase foi deflagrada em abril de 2025; a continuidade
das actividades criminosas motivou a nova etapa. Os
investigados poderão responder por furto mediante fraude,
associação criminosa e lavagem de dinheiro (PF, via
panoramamt / Rádio Sucesso Fortaleza, 09/12/2026 — a
nota é da Comunicação Social da PF no Ceará; o texto
integral não foi localizado no gov.br nesta ronda).

**Operação Call Phishing, 8 de dezembro de 2026
(Santos/SP).** A PF deflagrou uma operação contra um grupo
suspeito de subtrair valores de contas bancárias por meio
de **falsas centrais de atendimento**: as mensagens SMS
simulavam comunicados da Caixa Econômica Federal,
alertavam para supostas movimentações irregulares e
orientavam os destinatários a ligar para um número 0800;
ao telefonar, os clientes eram atendidos por pessoas que se
passavam por funcionários do banco e, a pretexto de
proteger a conta ou impedir uma transacção, tentavam obter
dados bancários e credenciais de acesso. A PF identificou
indícios de uso de **telefonia pela internet (VoIP)** na
operação das falsas centrais e de **repasses sucessivos de
valores** entre pessoas físicas e empresas ligadas aos
investigados. Mandados de busca e apreensão expedidos pela
6.ª Vara Federal de Santos foram cumpridos em Santos, São
Vicente, Itapevi, Guarulhos, São Paulo e Campinas. A
investigação contou com dados do **Projeto Tentáculos**. O
número de vítimas e o prejuízo não foram divulgados; os
crimes apurados, em tese, são furto mediante fraude,
associação criminosa e possível lavagem de dinheiro, e a
investigação quer saber se a divisão de tarefas configura
organização criminosa (PF, gov.br, 08/12/2026, 08h18).

**Caixa — instabilidade e alegado ataque, 9–10 de
dezembro de 2026 (dois planos, sem misturar).** Facto
estabelecido: a Caixa comunicou à Justiça Federal
**problemas significativos na sua infra-estrutura
tecnológica** no âmbito de medidas de prevenção e contenção
conduzidas pelas equipas de segurança cibernética **a
partir de 20 de novembro**; o TRF4 (Portaria n.º
1.073/2026, 04/12) suspendeu prazos processuais envolvendo
a Caixa **entre 30 de novembro e 11 de dezembro**, e o
TRF1 anunciou suspensão semelhante em 09/12; a Caixa
reconhece a adopção de medidas de segurança cibernética
que afectam temporariamente determinados sistemas. Alegação
não verificada: a Coluna Esplanada (Leandro Mazzini)
relata que a Caixa desactivou parte dos seus sistemas
internos em 09/12 e estaria a enfrentar um **ataque
cibernético há mais de um mês**, com agravamento nos
últimos dias, e que dados de clientes alegadamente
comprometidos estariam a ser usados por criminosos que se
apresentam como gerentes da Caixa por WhatsApp, oferecem
serviços bancários e encaminham boletos fraudulentos; a
coluna informa ainda que a PF teria iniciado uma
investigação sigilosa e realizado uma operação no início
de dezembro — **sem manifestação oficial da PF que
confirme a relação dessa operação com o suposto ataque**.
A Caixa **não confirmou publicamente a ocorrência de uma
invasão**. A instabilidade de 28–30/11 (§11.6.11, cinco
bancos, D24) e este episódio de 09/12 são registados como
casos distintos até prova em contrário (portalgmi,
09–10/12/2026).

**O pós-aviso da NSA, com as datas certas.** A Anthropic
actualizou a sua Usage Policy às **17:03 UTC de 8 de
dezembro de 2026** — uma nova secção, "Do Not Develop
Cryptographic Attacks" — e anunciou a mudança no mesmo
dia (17:19 UTC, via Hacker News); a cobertura de imprensa
saiu a 09/12. A proibição cobre os modelos **Mythos 5.2,
Opus 5.5 e Fable 5.2**, incluindo os membros do Cyber
Verification Program (profissionais de segurança
verificados), e proíbe desenvolver métodos novos ou
melhorados para quebrar criptografia amplamente usada —
incluindo os substitutos pós-quânticos — e resolver os
problemas matemáticos subjacentes; a empresa admite que a
mudança pode bloquear parte do trabalho matemático não
violador, e estima o impacto em menos de 0,006% das
sessões Opus (cálculo LATENT). A mudança segue a
**declaração conjunta Anthropic/OpenAI de 5 de dezembro**:
as duas empresas confirmaram ter encontrado fraquezas em
criptografia em testes com modelos não lançados e tê-las
reportado ao governo dos EUA. A Reuters (06/12) relata
que a NSA pesa **três opções**: restringir a capacidade
dos clientes das empresas de IA de pesquisar criptografia
avançada; exigir credenciais de segurança emitidas pelo
governo dos EUA para trabalho sensível em criptografia por
IA; e dar à agência acesso prévio a achados
criptográficos significativos. O **aviso da NSA é de 2 de
dezembro**: acelerar "imediatamente" a adopção de
criptografia pós-quântica nos sistemas de segurança
nacional; a NSA, em nota conjunta com a Casa Branca,
afirmou não ver ameaça imediata e generalizada. O
presidente da Microsoft, Brad Smith, alertou num blogue de
08/12 para os riscos da desencriptação por IA; Paul Grubbs
(Univ. Michigan) publicou às 19:57 de 08/12 um ensaio
contra as restrições à investigação criptográfica por IA.
**Precisão que corrige o round 87:** nenhuma fonte diz
que a alteração da Usage Policy da Anthropic foi feita a
pedido da NSA — o "a pedido da NSA" da Reuters (06/12)
refere-se à pausa na investigação interna de criptografia
por IA, não à mudança de política de uso. E a divergência
de datação do round 87 fica resolvida: anúncio a **08/12**,
cobertura a **09/12** (latent.tokyo, 10/12/2026; CoinDesk,
09/12/2026; Reuters via TBS/BusinessWorld, 09/12/2026).

**O Pix e o pós-quântico, com o manual na mão.** O Manual
de Segurança do Pix, **versão 6.00, de 8 de junho de
2026**, exige conexões com troca de chaves por curvas
elípticas e **assinaturas RSA** nas mensagens de pagamento
— e **não menciona criptografia pós-quântica**. O Banco
Central já estudou PQC no Pix em **2022**, numa pesquisa
com a Brazil Quantum, a Microsoft e a Fenasbac. O ITI
incluiu o ML-KEM e o ML-DSA nas regras da ICP-Brasil em
janeiro de 2026 (Instrução ITI n.º 35/2026, já registada
no §11.6.6). A proposta da **Abin** (novembro de 2026)
para uma estratégia nacional prevê activos críticos
protegidos até **2029** e a transição concluída até
**2035** — é uma proposta, sem força de regra. A
projecção da StickyBit escorrega: os dois primeiros marcos
esperados para 2026 — nota técnica do BCB no 2.º–3.º
trimestre e consulta pública no 4.º trimestre — **não
foram localizados até 10/12**. O bitcoin caiu a 3/12: a
**US$ 52.077** (Times Brasil) contra **US$ 50.861**
(agron) — cifras divergentes conforme a fonte, não
resolvidas. **Nenhuma exigência do BCB de migração
pós-quântica para o Pix ou o SPB foi localizada até
10/12/2026** — sétima verificação; o item em aberto do
round 47 continua em aberto (meridiano.jor.br, 03/12/2026;
Times Brasil, 03/12/2026; bitnoticias; stickybit.com.br).

**HAWK — o número que faltava (fecha o item em aberto do
round 87).** O ataque clássico encontrado por IA contra o
HAWK-256 reduziu a recuperação de chave de cerca de
**2^64 para 2^38** operações (quready.com, 09/12/2026).
O detalhe entra também no §11.6.6.

**Fecho dos itens de novembro verificados no round 97.**
A **Operação Black Token** continua sem desdobramento
público desde 01/12; o prejuízo continua em ~R$ 3 milhões
e o Banco BV disse ao UOL que não identificou vazamento
de dados nem perdas financeiras no episódio. Nota de
nomenclatura: parte da cobertura chama a operação de
"Kill Switch" (prensamercosur, 01/12); a Agência Brasil
registou-a como **Black Token** — o nome oficial é Black
Token. O **Banco do Brasil** continua sem divulgar o
número de clientes afectados; o Privacy Unpacked continua
a apresentar os 22,7 milhões como "Confirmed", com a
entrada de 8 de dezembro atribuída ao Correio do Estado;
a segunda alegação não verificada (~153.000) continua sem
verificação. A **CVP** continua sem conclusão pública da
perícia nem vector de entrada revelado; o comunicado da
própria CVP continua sem informar o total de afectados (a
base cadastral cobre os 7,6 milhões de clientes activos —
já registado no §11.6.5). O **Tesouro Nacional** continua
sem actualização sobre causa e origem após 13/11; a
republicação de 10/12 (MundusNews, actualizada 01h57) é a
peça da Agência Brasil de 13/11, não conteúdo novo. A
**Pluxee** continua sem divulgar o número de titulares
afectados, e a ligação Bélgica–Brasil continua sem
confirmação; análise jurídica (blackfalcons): o prazo de
comunicação à ANPD (Resolução CD/ANPD 15/2024, três dias
úteis) vencia a **30/11** — a data do protocolo na ANPD
continua por divulgar. O **iFood** continua sem divulgar
o número de pessoas afectadas no incidente de 14/11 (base
declarada de cerca de 65 milhões de clientes). **Nenhum
incidente novo de chaves Pix em dezembro localizado até
10/12** — o incidente mais recente do registo continua a
ser o da Polícia Civil do Maranhão (23–30/04/2026),
seguido da Credifit (26–28/04/2026). O **OpenSSH 10.7**
continua sem lançamento (10.6p2, 05/11, continua a versão
mais recente). A **Operação Chave Mestra** (05/11) e a
operação da PF contra a Caixa de 04/11 continuam sem
seguimento localizado. A **BMP** teve a liquidação
extrajudicial de duas instituições do conglomerado
decretada pelo BCB em 04/12 (UOL) — tema de falências
(round 88), registado aqui apenas porque a BMP foi a maior
vítima do ataque à C&M (§11.6.2; o desvio de R$ 541
milhões já estava registado).

**Leitura para o BankProof.** Dezembro soma agora **sete**
operações da PF com dinheiro ou dados bancários em jogo —
Black Token (01/12, ~R$ 3 milhões), Via Troiana (01/12,
até R$ 15 milhões), Rastro (02/12, >R$ 1 milhão,
ressarcido), Call Phishing (08/12, prejuízo por divulgar),
Escudo Financeiro (08/12, R$ 40 mil), Alógrafo (08/12,
precatórios) e Mandacaru 2.ª fase (09/12, >R$ 38 milhões
movimentados) — e três delas o round 87 não tinha visto,
embora as três já existissem na data do round; a contagem
de dezembro é um teste de cobertura, não só de novidade.
Três das sete usaram dados partilhados pelos próprios
bancos — Tentáculos em Rastro e Call Phishing, BNFBE em
Mandacaru — e a infra-estrutura de partilha de informações
entre bancos e PF é agora o instrumento de investigação
mais citado do mês. A Caixa é o banco nomeado em cinco
das sete (na Black Token, só pela imprensa — a nota
oficial da PF não nomeia bancos) — e a instabilidade e o
alegado ataque de 09/12 mostram o outro lado: o mesmo
banco que partilha dados para a investigação é o que
suspende prazos judiciais por problemas na sua própria
infra-estrutura. E a semana da NSA mostra o terceiro lado:
o calendário criptográfico muda por decisão de política
(Anthropic 08/12, NSA 02/12) antes de qualquer divulgação
técnica — a prova de solvência tem de sobreviver a
mudanças de *default* e de política, não só a quebras
publicadas. O padrão do REF §2.5 — credencial válida,
automação, conhecimento dos fluxos do SPB — continua a
ser a rotina policial do mês, agora com a engenharia
social por SMS/0800 (Call Phishing) e a alteração de
dados cadastrais e biométricos de idosos (Via Troiana) ao
lado do acesso a sistemas.

### 11.6.13 11 de dezembro de 2026: a décima primeira volta — Mil Faces, a reversão do Mercado Bitcoin, a base legada da Estapar e a nota da Caixa

**Operação Mil Faces, 10 de dezembro de 2026 (Bahia).** A
Polícia Civil da Bahia deflagrou a megaoperação Mil Faces
em Feira de Santana e Ribeira do Pombal contra uma
organização criminosa que obtinha crédito por meio de
**contas bancárias digitais fraudulentas**: **19 pessoas
presas** (14 mandados de prisão preventiva e 5 prisões em
flagrante), **71 mandados de busca e apreensão**,
prejuízo estimado em **quase R$ 12 milhões** às
instituições financeiras (a SSP-BA precisa: **mais de
R$ 11,8 milhões**). As investigações começaram há um ano,
depois de instituições financeiras identificarem **mais de
uma conta com a mesma biometria facial** e denunciarem os
casos. Foram identificadas **1.066 contas** criadas com
apropriação de identidades de terceiros de vários estados,
falsificação de documentos e utilização indevida de
registros biométricos, utilizadas em **5.685
transações**; os cartões de crédito fraudulentos eram
cadastrados em instituições bancárias e os limites usados
em estabelecimentos comerciais do próprio esquema, com
vendas simuladas por máquinas de cartão — as faturas não
eram pagas e o prejuízo ficava para as instituições
(Polícia Civil da Bahia, ba.gov.br, 10/12/2026; SSP-BA,
10/12/2026). É a primeira operação de dezembro registada
nesta série que não é da Polícia Federal — o teste de
cobertura do §11.6.12 alarga-se às polícias civis
estaduais.

**Mercado Bitcoin — a reversão de 10 de dezembro.** O
ataque de **2 de novembro de 2026** às carteiras quentes
(US$ 49,2 milhões pelos números da própria corretora de
03/11: US$ 36,3 milhões ainda com o atacante e
US$ 12,9 milhões bloqueados) também atingiu dados
pessoais e financeiros de clientes, informou a corretora
em comunicado aos clientes de **10 de dezembro** — 38 dias
depois, e contra o que ela própria dissera no dia do
ataque ("não houve vazamento de dados") e reafirmara em
6 de novembro ao anunciar a reabertura gradual. A
investigação identificou "posteriormente" o acesso a
bases de dados durante o incidente; **a data dessa
identificação não foi informada**; a conferência cliente
a cliente terminou em **8 de dezembro**; o comunicado
**não informa quantos clientes** tiveram dados atingidos,
e diz não haver, até ao momento, indícios de publicação
ou utilização indevida. Os campos citados incluem nome,
CPF, e-mail, data de nascimento, nome da mãe, telefone,
endereço, dados bancários e registos de operações
(maquinaweb, 11/12/2026; WB3News, 10/12/2026). A
corretora comunicou o incidente à ANPD e à Polícia
Federal. A Resolução CD/ANPD n.º 15/2024 fixa três dias
úteis para comunicar a autoridade e os titulares,
contados do conhecimento de que o incidente afetou dados
pessoais — sem a data desse conhecimento, o cumprimento
do prazo não pode ser aferido publicamente. A Bitquery
contabilizava, em 10/12, **36.042 endereços de depósito**
de clientes esvaziados no Ethereum, cada um assinando a
própria transferência (WB3News). Os saldos e investimentos
seguem, segundo a corretora, íntegros e registados em
nome de cada cliente, e a empresa comprometeu-se a cobrir
as perdas com recursos próprios — registado como
declaração da empresa, não como facto verificado de
solvência.

**Estapar — o incidente de dezembro que as voltas
anteriores não viram.** Em comunicado ao mercado de
**1 de dezembro de 2026**, a Estapar confirmou acesso não
autorizado a parte da base de dados legada do antigo
aplicativo **Vaga Inteligente**: número completo do
cartão de pagamento, **código de segurança (CVV)**, data
de validade, nome do titular e número do documento de
identidade, com registos que remontam pelo menos a 2019.
O ataque ocorreu em **4 de outubro de 2026**; a
possibilidade de exposição de dados pessoais foi
identificada em **26 de outubro**; a comunicação pública
veio em 1 de dezembro — 58 dias depois do ataque e 36
dias depois da identificação. A empresa diz não ter
confirmado cópia ou transferência dos dados para fora dos
seus sistemas nem evidências de divulgação pública,
notificou a ANPD (**sem divulgar a data**), alertou os
bancos emissores dos cartões válidos e avisou os clientes
afetados individualmente por e-mail; **o número de
clientes e cartões afetados não foi divulgado**
(comunicado ao mercado via CVM, 01/12/2026, reportado por
Tecnoblog/SempreUpdate; MobZNews, 02/12/2026; vnctec;
gazetamercantil). Divergência por resolver: o vnctec data
o encerramento do Vaga Inteligente em 31 de março de
2023; a gazetamercantil fala em aplicativo desativado
"desde 2024" / há mais de dois anos. Guardar CVV em
repouso é vedado pelas regras do PCI DSS (análise
maquinaweb, 06/12/2026). Para o BankProof, o caso é o
espelho do §11.6.5: o dado de pagamento completo dormia
num sistema desligado, fora do inventário — e a
latência de comunicação (58 dias) repete o padrão do
Mercado Bitcoin (38 dias) no mesmo mês.

**Caixa — a nota de 9 de dezembro, com hora.** Em nota
enviada à imprensa às **21h20 de 9 de dezembro**, a Caixa
disse ter um sistema de defesa cibernética "robusto e
moderno", que as ações desse sistema podem provocar
"indisponibilidades temporárias em sistemas internos",
que **"não foram identificados impactos financeiros para
a CAIXA ou prejuízos aos recursos e investimentos dos
clientes"** e que os serviços essenciais seguem
disponíveis. A nota não nega nem confirma invasão, não
diz quais sistemas ficaram fora do ar, por quanto tempo,
nem se dados de clientes foram acessados neste episódio
(Revista São Roque, 10/12/2026, que separa o confirmado
do relato de bastidor; portaldemocrata, 11/12/2026). A
mesma linha do tempo regista as falhas intermitentes do
sistema das **Loterias desde 19 de novembro**, reconhecidas
pela Caixa em ofício de 2 de dezembro à Febralot — o
§11.6.4 já registava o episódio das Loterias; a data de
início e o ofício são o detalhe novo. O plano da alegação
(ataque há mais de um mês, licitações e Jurídico atingidos
em 09/12, investigação sigilosa da PF) continua sem
confirmação oficial da Caixa ou da PF.

**Fecho dos itens verificados no round 107.** Nenhuma
operação nova da PF contra fraude bancária localizada em
10–11/12 além das já registadas; nenhum incidente novo
de chaves Pix (DICT) em dezembro localizado — o mais
recente do registo continua PC-MA (23–30/04/2026).
**Nenhuma exigência do BCB de migração pós-quântica para
o Pix ou o SPB localizada até 11/12/2026** — oitava
verificação. O OpenSSH 10.7 continua sem lançamento
(10.6p2, 05/11, continua a versão mais recente). Sem
desdobramento público novo localizado para Black Token,
Banco do Brasil (número), CVP (perícia), Tesouro (causa),
Pluxee (número e ligação Bélgica–Brasil), iFood (número)
e Chave Mestra.

**Leitura para o BankProof.** Três padrões fecham a
décima primeira volta. Primeiro, **a biometria reutilizada
é o sinal, não a prova**: a Mil Faces nasceu de bancos
detetarem a mesma face em várias contas — exatamente o
tipo de evidência cruzada que um objeto de prova de
passivos não vê, porque as 1.066 contas eram passivos
"válidos" na contabilidade até a fraude ser detetada; a
solvência formal e a identidade dos titulares são
propriedades distintas. Segundo, **a latência de
transparência é mensurável e longa**: 38 dias (Mercado
Bitcoin, com reversão de uma negação inicial) e 58 dias
(Estapar) entre o incidente e a confirmação pública de
que dados pessoais foram atingidos — um dashboard de
solvência que dependa de auto-declaração do operador
herda essa latência; a ancoragem diária (docs/06 §5)
existe precisamente para que o silêncio também seja um
dado datado. Terceiro, **o sistema desligado continua a
ser superfície de ataque**: base legada com PAN+CVV
(Estapar), bases de cadastro acessadas ao lado das
carteiras quentes (Mercado Bitcoin), sistemas internos
desativados por contenção (Caixa) — o inventário de
sistemas do objeto de prova tem de incluir o que já não
opera, ou a prova certifica o perímetro errado.

### 11.6.14 11 de dezembro de 2026: a décima segunda volta — os R$ 140 milhões da Caixa, o Detran RJ e a reabertura antecipada do Mercado Bitcoin

**Caixa: R$ 140 milhões de uma conta interna via Pix —
alegação da imprensa, negação qualificada do banco
(11/12/2026).** A Coluna Esplanada (Leandro Mazzini)
publicou na sexta-feira 11/12 que criminosos acederam aos
sistemas da Caixa Econômica Federal e movimentaram cerca
de **R$ 140 milhões de uma conta interna de um
departamento** (não nomeado) por transferências Pix; a
Tribuna de Minas reproduziu às 09h18 de Brasília. O UOL
(11/12, lido directamente) diz ter confirmado o caso e
acrescenta dois dados próprios: a Caixa **recuperou cerca
de 90% do valor desviado** e **não houve vazamento de
dados** neste episódio. Em nota ao UOL, a Caixa afirmou
que **"não há registro recente de perda financeira ou
vazamento de dados de clientes"**, que ao identificar
fraudes acciona outras instituições para tentar recuperar
valores e que coopera com a Polícia Federal. Os dois
planos não se anulam nem se confirmam mutuamente: se ~90%
foi recuperado, restaria uma fracção não recuperada que
nenhuma fonte quantifica; se não há "registro recente de
perda", o desvio ou foi integralmente revertido, ou não é
"recente", ou não é registado como perda — nenhuma fonte
resolve. O BRA1 (11/12, via busca) acrescenta, de fontes
ligadas ao banco: suspeita de participação de pessoas de
dentro, com conhecimento dos sistemas; checagem de uma
semana, 24h/dia, com CrowdStrike, libertando sistemas à
medida que são examinados (com dificuldades temporárias
nos aplicativos); e suspensão das actividades online de
licitações e jurídico na quinta-feira 10/12, com regresso
previsto para sexta-feira 11/12 — data que diverge da
TV Sim Brasil (10/12 23h26, via busca: desligamento na
quarta-feira 9/12 após o ataque atingir licitações e
jurídico; criminosos a usar dados vazados para se passar
por gerentes no WhatsApp e cobrar boletos falsos,
consequência que a matéria liga ao vazamento de novembro
de 7,6 milhões de clientes). A LatamByte (11/12, via
busca) regista o estado de confirmação ao meio-dia de
sexta-feira: **nem a Caixa, nem o Banco Central, nem a PF
tinham confirmado o desvio, e o BCB não publicou nenhum
comunicado sobre o caso durante toda a semana**. Este
episódio é distinto, nas fontes, do vazamento da Caixa
Vida e Previdência (7,6 milhões, novembro) e da Operação
Black Token/Kill Switch (01/12); nenhuma fonte os liga, e
nenhuma afirmação de solvência é feita — a Caixa aparece
como vítima alegada e como autora da nota de negação
qualificada.

**Detran RJ: acesso não autorizado à base de
Identificação Civil (comunicado oficial, 11/12/2026).**
O Departamento de Trânsito do Estado do Rio de Janeiro
publicou às 14h46 UTC de 11/12 (lido directamente) que
identificou acesso não autorizado a parte dos seus
sistemas, com registos do **banco de dados de
Identificação Civil** acedidos e dados pessoais de
utilizadores envolvidos; accionou plano de resposta e
contenção, formalizou comunicação à **ANPD** e accionou a
Polícia Civil do RJ (DRCI); detalhes técnicos retidos por
sigilo investigativo. O comunicado não dá data do
incidente, número de registos, campos acedidos nem vector
de entrada. Não é um banco — entra nesta secção como
infra-estrutura de identidade: é a base que sustenta o
documento que os bancos usam para abrir contas, e a sua
exposição alimenta exactamente a fraude de contas falsas
da Mil Faces (§11.6.13).

**Mercado Bitcoin: depósitos reabertos um dia antes do
previsto (10–11/12/2026).** A ronda 107 registou depósitos
em cripto reabertos em 11/12; a empresa anunciou no X em
11/12 que a reabertura ocorreu às **17h locais de 10/12**,
um dia antes do planeado, com reprocessamento dos envios
feitos durante a pausa e exigência de declaração de origem
antes de o saldo ficar disponível; **saques externos
continuam previstos para 17/12** (OnchainBeat, actualização
15h51 UTC de 11/12, via busca). Se 17/12 se mantiver, os
saques terão estado fechados 45 dias desde 02/11. O número
de clientes atingidos pela exposição de dados confirmada
em 10/12 continua por divulgar.

**Verificado sem mudança (não é facto novo):** nenhuma
operação nova da PF contra fraude bancária localizada em
11/12 além das já registadas (a Operação Segundo Ato,
10/12, >R$ 109 milhões bloqueados, é lavagem de desvios da
saúde com contas digitais e fintechs — adjacente, não
ataque a banco); nenhum incidente novo de chaves Pix
(DICT) em dezembro localizado — o caso Tesouro (30 mil
cadastros, ~4 mil chaves Pix, detectado 04/11, divulgado
12/11) é de novembro e já está nos docs; OpenSSH 10.7
continua sem lançamento (10.6p2, 05/11, continua a versão
mais recente nas notas de lançamento).

**Leitura para o BankProof.** O caso Caixa é o primeiro
nesta série em que o alegado desvio sai de uma **conta
interna do próprio banco** pelo trilho Pix: numa prova de
passivos, esse movimento não toca em nenhum cliente — toca
nos activos e no resultado — e só aparece se o objecto de
prova incluir contas internas e tesouraria no perímetro,
não apenas passivos de clientes. A recuperação de ~90%
alegada pelo UOL mostra o outro lado: o MED e o bloqueio
cautelar funcionam como mecanismo de reversão mesmo para
o banco vítima, mas a fracção não recuperada é
precisamente o número que nenhuma das partes publica. E a
sequência alegação (coluna, manhã de 11/12) → confirmação
jornalística com recuperação (UOL, tarde de 11/12) →
negação qualificada sem número (nota da Caixa) é a versão
em horas da latência de transparência medida em dias na
ronda 107: sem ancoragem diária independente, o público
fica com três planos incompatíveis e nenhum registo
datado que os ordene.

### 11.6.15 12 de dezembro de 2026: a décima terceira volta — o ataque à Caixa dura há mais de um mês, e o manual do Pix já é v6.01

**Caixa: duração e detecção tardia (NC News, 11/12/2026
22h02 -03, lido directamente).** Depois do fecho da ronda
117, a NC News acrescentou três dados novos ao caso dos
~R$ 140 milhões (§11.6.14), atribuídos a fontes ligadas à
instituição e às apurações: **(i)** a ofensiva decorre
**há mais de um mês**, com **transferências Pix sucessivas
a partir de uma única conta interna** que só foram
identificadas quando o montante já alcançava "a casa das
centenas de milhões de reais" — ou seja, não um saque
único, mas uma drenagem prolongada abaixo do limiar de
detecção; **(ii)** a suspeita de participação interna
alarga-se a **funcionários ou ex-funcionários** com acesso
privilegiado, e a PF tenta identificar contas de destino e
eventuais laranjas; **(iii)** no início de dezembro a PF
realizou **pelo menos uma operação relacionada** com a
ofensiva, no âmbito de investigação sigilosa aberta
especificamente para o ataque — a TV Sim Brasil (10/12
23h26, via busca) regista o mesmo enquadramento ("mais de
um mês", operação no início de dezembro). A NC News liga
ainda os golpes de WhatsApp/boletos falsos a "dados obtidos
na invasão", enquanto o UOL (11/12, §11.6.14) afirmou não
ter havido vazamento neste episódio e a TV Sim os liga ao
vazamento de novembro (7,6 milhões) — três atribuições
incompatíveis, nenhuma resolvida. O Seu Crédito Digital
(actualizado na noite de 11/12, lido directamente) regista
que **não há confirmação pública sobre a recuperação dos
valores** — o que não contradiz logicamente os ~90% do
UOL (apuração jornalística ≠ confirmação pública), mas
deixa a recuperação sem fonte oficial. Nenhuma fonte nova
quantifica a fracção não recuperada, nomeia o departamento
ou data o início; nenhuma confirmação nova da Caixa, do
BCB ou da PF foi localizada até ~02h36 de 12/12.

**Correcção: o manual de segurança do Pix já é v6.01
(9/11/2026), não v6.00.** As rondas anteriores citavam o
Manual de Segurança do SFN, Vol. II (Pix) v6.00, de
8/06/2026 (Comunicado BCB n.º 45.351; Informe SPI
007/2026, lido via busca). A O3 Security — página de
conformidade PQC do Brasil, revista por Rohit Kumar contra
17 documentos primários, última revisão 8/12/2026, lida
directamente — regista uma **v6.01 de 9/11/2026** que
continua a especificar criptografia clássica: TLS 1.2+ com
autenticação mútua, troca de chaves ECDHE-RSA e assinaturas
RSA-SHA256, sem algoritmos pós-quânticos. A conclusão das
rondas anteriores mantém-se (nenhum requisito PQC do BCB
para Pix/SPB localizado — nona verificação), mas a versão
citada estava desactualizada há um mês. A mesma fonte traz
uma medição nova para esta série: no scan de dezembro de
2026 da O3, **75,3% dos sites bancários que responderam
(70 de 93; 14 de 107 inalcançáveis) aceitavam troca de
chaves pós-quântica** (híbrido tipo X25519MLKEM768 quando
oferecido), contra 35,3% dos sites governamentais e 81,7%
das instituições de pagamento/e-money (103 de 126) — um
site por organização, face pública, não sistemas centrais.
E confirma o quadro ICP-Brasil já registado (§11.6.6 e
seguintes) com a letra do instrumento: a Instrução
Normativa ITI 35/2026 (30/01/2026, publicada 03/02/2026)
**permite** ML-DSA/ML-KEM sem obrigar nem datar a retirada
de RSA/curvas; o grupo de trabalho PQC da ICP-Brasil,
prorrogado pela Portaria ITI 81/2026 (90 dias desde
07/10/2026), termina, pela contagem da O3, no início de
janeiro de 2027.

**Verificado sem mudança (não é facto novo):** Detran RJ —
nenhum desdobramento novo localizado além do comunicado
oficial de 11/12 (§11.6.14); Mercado Bitcoin — saques
externos continuam previstos para 17/12, sem contagem de
clientes atingidos divulgada; OpenSSH 10.7 continua sem
lançamento (10.6p2, 05/11, segue a versão mais recente);
nenhuma operação nova da PF contra fraude bancária nem
incidente novo de chaves Pix (DICT) em dezembro localizados
nesta volta além dos já registados.

**Leitura para o BankProof.** A duração muda a lição do
caso Caixa: se ~R$ 140 milhões saíram em transferências
sucessivas ao longo de mais de um mês sem disparar
detecção, o problema não é só o perímetro (contas internas
dentro do objecto de prova, §11.6.14) — é a **cadência**:
uma prova diária de saldos internos teria de mostrar a
drenagem como variação anómala muito antes das centenas de
milhões, desde que a conta estivesse no perímetro e a
série fosse ancorada dia a dia. É o argumento operacional
mais forte até aqui nesta série para ancoragem diária em
vez de divulgação periódica: o ataque explorou exactamente
o intervalo entre verificações. Do lado PQC, o quadro é o
inverso do operacional: a face pública dos bancos já
negocia PQ em três quartos dos sites medidos, mas o trilho
Pix — onde as assinaturas têm de valer por anos — foi
revisto em novembro de 2026 e continua clássico por norma.

### 11.6.16 12 de dezembro de 2026: a décima quarta volta — Caixa nem confirma nem nega ao TecMundo, o Detran RJ suspende atendimento em Macaé, e o conteúdo da v6.01 do Pix

**Caixa: terceira postura pública e varredura por
setores (Investidor10, 12/12/2026 03h11 -03, lido
directamente).** Depois do fecho da ronda 127 (~02h50),
o Investidor10 acrescentou dois dados ao caso dos
~R$ 140 milhões (§§11.6.14–11.6.15): **(i)** ao
TecMundo, a Caixa **não confirmou nem negou** o ataque,
dizendo apenas que informações desse tipo são sigilosas
e repassadas exclusivamente à PF e aos demais órgãos
competentes — postura distinta da nota ao UOL (sem
registo recente de perda/vazamento de clientes) e sem
resposta ainda ao próprio Investidor10; **(ii)** segundo
a Coluna Esplanada citada, a área de TI faz uma
**varredura nos sistemas e libera os programas de cada
setor aos poucos**, em meio a relatos de clientes, nas
últimas semanas, de bloqueio de acesso a saldo e
investimentos no aplicativo. A recuperação de ~90%
continua apenas apuração do UOL, sem confirmação
pública/oficial; nenhuma fonte nova de 12/12 (Café com
Bytes 09h02 -03 e iPiauí/Meio Norte 10h33 -03, via
busca) quantifica a fracção não recuperada, nomeia o
departamento ou data o início.

**Detran RJ: impacto operacional datado (Prefeitura de
Macaé, aviso para sábado 12/12/2026, lido
directamente).** Um dia depois do comunicado oficial do
incidente na base de Identificação Civil (§11.6.14), a
Prefeitura de Macaé suspendeu o atendimento de
solicitação da nova Carteira de Identidade Nacional
(CIN) previsto para sábado 12/12 na Casa do Servidor,
**devido a problemas técnicos no site do Detran-RJ**. O
aviso municipal não atribui os problemas técnicos ao
incidente de segurança nem informa prazo de
normalização — regista-se como impacto operacional
contemporâneo, não como prova de causa. Continuam sem
divulgação: data do incidente, número de registos,
campos atingidos e vector.

**Pix v6.01: conteúdo localizado (Crypto ID,
16/11/2026, lido directamente) — fecha parcialmente o
item aberto da ronda 127.** A fonte independente
descreve o que a revisão de novembro mudou na prática:
o módulo SPI do SPB-Web v4.0 entrou em produção em
**16/11/2026** (testes desde 09/11; Informe SPI
019/2026) e passou a ser o **canal exclusivo** de
desativação de certificados dos participantes diretos,
substituindo o BcCorreio, com **dois operadores**
(proposta + perfil Confirmação com justificativa) e
**apenas uma proposta pendente por instituição**;
certificados por finalidade desde junho de 2026
(CERTPIC autentica a conexão TLS mútua; CERTPIA
verifica assinatura de mensagens; certificado próprio
para assinatura JWS do QR Code dinâmico); desativação
≠ revogação (a revogação é da autoridade certificadora;
o BC verifica revogações de forma assíncrona/frequente
na RSFN e, ao detectar certificado revogado, deixa de
aceitar transações de/para a instituição — e a **v6.01
dispensa a comunicação BC–instituições** nessa
detecção); **desativação automática 24h antes da
expiração** e até **sete dias** para o BC ativar novo
certificado recebido via STA (PEM só do certificado
final). Leitura para o BankProof: a contenção de chave
comprometida no trilho Pix tem agora um gargalo
procedimental explícito (segundo operador + fila de uma
proposta + confirmação do status "Desativado") — o
equivalente, no desenho da prova, é exigir que rotação/
revogação da chave de assinatura da prova tenha caminho
de emergência de um só passo auditado, sem fila única.
O texto primário da v6.01 no site do BCB continua por
ler directamente; nenhum requisito PQC novo foi
localizado nesta volta.

**Verificado sem mudança (não é facto novo):** Mercado
Bitcoin — saques externos continuam previstos para
17/12, sem contagem de clientes atingidos divulgada;
OpenSSH 10.7 continua sem lançamento (10.6p2, 05/11);
nenhuma operação nova da PF contra fraude bancária nem
incidente novo de chaves Pix (DICT) localizados em
12/12 além dos já registados.

### 11.6.17 12 de dezembro de 2026: a décima quinta volta — alegação nova de vazamento do Denatran, sem confirmação oficial, no padrão de reciclagem de bases antigas

**Alegação datada, não verificada (Kalir Pulse, detectado
12/12/2026 23h48 UTC = 20h48 -03, lido directamente).**
Um conjunto de dados atribuído ao Denatran (órgão nacional
de trânsito) estaria a ser partilhado no darkforums.ru;
a própria fonte regista que a publicação está atrás de
login, pelo que **âmbito e data estão por confirmar**, sem
contagem de registos, campos ou amostra verificável.
Nenhum comunicado oficial da Senatran/Denatran sobre este
item foi localizado nesta volta (busca 12/12/2026) — o que
não prova ausência, apenas que, ao fecho da ronda, a
alegação vive só no circuito de monitorização de fóruns.
Não confundir com o incidente **oficial** do Detran RJ
(11/12, Identificação Civil, ANPD/DRCI accionados,
§§11.6.14–11.6.16): um é estadual e confirmado pelo
próprio órgão; o outro é nacional e, por ora, só alegado.

**O padrão que enquadra a alegação (fontes novas nos
docs).** Não é a primeira oferta do género neste ciclo:
(i) Kalir Pulse, 24/11/2026 02h05 UTC, lido directamente —
fio no bf.st anunciando vazamento de **100 milhões** de
registos dos Detrans estaduais, amostra por confirmar
(login); (ii) GrayscaleInsight, publicado 02/12/2026
12h17 UTC, lido directamente — venda alegada de bases de
Detran Nacional/DATASUS/DENATRAN com **~104 milhões** de
registos Detran, dados governamentais adicionais e código
de painel interno de consulta (fio "900GB Brazilian Data
Bundle", bf.st). O número ~104 milhões tem história:
análise da Brinztech (Julho de 2026, via busca) classifica
alegações anteriores desse exacto quantitativo como
**não verificadas / provavelmente fraudulentas**, associando
104 milhões de registos de veículos às exposições de 2021
(223 milhões de brasileiros) e ao padrão de **reciclar e
re-anunciar bases antigas como novas**. Regista-se a
análise como contestação de padrão, não como prova sobre
o item de 12/12 — que pode ser reciclagem, base distinta
ou fraude de vendedor; sem amostra nem confirmação
oficial, nenhuma das três se pode afirmar.

**Leitura para o BankProof.** Para a prova, a distinção
importa menos do que o denominador comum: dados cadastrais
de identidade (condutor, veículo, habilitação) circulam —
confirmados num caso estadual, alegados em escala nacional
— e são matéria-prima de fraude de identidade, contas
sintéticas e phishing dirigido, exactamente o insumo das
fraudes Pix/contas laranja registadas em §11.6. Logo, a
prova de passivos não pode tratar conhecimento cadastral
(nome, CPF, documento, veículo) como segredo autenticador
do cliente que verifica a sua folha na árvore: a
verificação tem de assentar em credencial que o vazamento
cadastral não entrega. E o painel deve distinguir, como
aqui, **incidente confirmado pelo órgão** de **alegação de
fórum sem confirmação** — publicar os dois com o mesmo
peso seria o erro simétrico ao silêncio da Caixa
(§11.6.16).

**Verificado sem mudança (não é facto novo):** Caixa —
nenhuma fonte posterior à ronda 137 localizada nesta volta
quantifica a fracção não recuperada nem confirma
oficialmente os ~R$ 140 milhões / ~90% recuperados
(sínteses de 12/12 repetem Coluna Esplanada/UOL);
Mercado Bitcoin — saques externos continuam previstos
para 17/12; OpenSSH 10.7 continua sem lançamento (10.6p2,
05/11); nenhuma operação nova da PF contra fraude bancária
nem incidente novo de chaves Pix (DICT) localizados em
12/12 além dos já registados.

### 11.6.18 13 de dezembro de 2026: a décima sexta volta — a alegação Denatran ganha contagem e campos alegados (5.340 registos), continua sem confirmação oficial

**Publicação nova, alegação continua não verificada
(Undercode News, 13/12/2026; post 02h21 UTC = 23h21 -03
de 12/12, lido directamente; artigo lido directamente).**
Depois do fecho da ronda 147, o Undercode News —
citando "Dark Web Intelligence" — quantificou pela
primeira vez nos docs a alegação registada em §11.6.17:
um actor teria anunciado em fórum underground, em
13/12/2026 segundo o artigo, um conjunto alegadamente
do Denatran com **5.340 registos**, contendo alegadamente
nome completo, CPF, informação de perfil, campos de
organização e estado de conta; o actor alega extracção
manual e arquivo completo partilhado. A própria fonte
regista os limites: conta nova e de baixa reputação,
sem verificação independente nem confirmação oficial,
sem vulnerabilidade, credenciais, base exposta,
aplicação afectada, técnica de acesso inicial ou data
de intrusão identificados — e conclui que não está
estabelecido que o Denatran tenha sofrido ataque ou
comprometimento. Regista-se ainda a discrepância de
cronologia sem a resolver: Kalir Pulse detectou a
partilha em 12/12 23h48 UTC (§11.6.17); o Undercode
data o anúncio em 13/12 — pode ser o mesmo item lido
em fusos/registos diferentes ou um segundo anúncio;
nenhuma fonte lida nesta volta o esclarece. Nenhum
comunicado oficial da Senatran/Denatran sobre o item
foi localizado nesta volta (busca 13/12/2026) — ausência
de comunicado localizado não é prova de ausência.

**O que a contagem muda — e o que não muda.** Se os
campos alegados (perfil/organização/estado) forem
reais, o conjunto parece tabela administrativa de
contas/utilizadores, não o registo nacional de
condutores/veículos — hipótese do próprio Undercode,
registada como hipótese, não como identificação. A
escala alegada (5.340) é ordens de grandeza abaixo das
ofertas de 100–104 milhões de Nov/Dez (§11.6.17), o que
enfraquece a leitura de "mesma base reciclada" sem a
excluir: reciclagem de subconjunto, base distinta,
extração manual de painel ou fraude de vendedor
continuam todas em aberto. Para o BankProof, a lição
de §11.6.17 sai reforçada e mais fina: nome+CPF
alegadamente em circulação — mesmo em milhares, não
milhões — bastam para phishing dirigido e fraude de
identidade contra clientes bancários; logo, conhecimento
cadastral não pode ser segredo autenticador na
verificação da folha na prova de passivos, e o painel
deve graduar alegação de fórum quantificada mas não
verificada abaixo de incidente confirmado pelo órgão
(Detran RJ, 11/12) e acima de alegação sem âmbito —
três estados, não dois.

**Verificado sem mudança (não é facto novo):** Caixa —
nenhuma fonte posterior à ronda 147 localizada nesta
volta confirma oficialmente os ~R$ 140 milhões / ~90%
recuperados nem quantifica a fracção não recuperada
(sínteses de 12/12 repetem Coluna Esplanada/UOL);
Detran RJ — comunicado oficial continua o de 11/12,
sem actualização localizada; Mercado Bitcoin — saques
externos continuam previstos para 17/12; OpenSSH 10.7
continua sem lançamento (10.6p2, 05/11); nenhuma
operação nova da PF contra fraude bancária posterior
à ronda 147 localizada (última localizada: Mandacaru
2ª fase, 09/12).

### 11.6.19 13 de dezembro de 2026: a décima sétima volta — combolists de credenciais bancárias e de stealer em circulação (11–12/12), sem vínculo brasileiro estabelecido

**Itens novos nos docs, genéricos/globais — registados
como tal, sem os nacionalizar.** (i) Kalir Pulse,
"Combolist masiva de 30 millones de líneas
URL:Login:Pass publicada" (item de 11/12/2026 11h33
UTC, lido directamente 13/12/2026): um fio em Cayenne,
publicado cerca de quatro dias antes da detecção,
partilha uma combolist de stealer logs no formato
URL:Login:Pass com **30,4 milhões de linhas**; a fonte
sublinha que é genérica, não ligada a uma organização
específica, valiosa para credential stuffing contra
muitos serviços, e que os defensores devem assumir que
pode incluir credenciais corporativas. (ii) Via busca
13/12/2026 (item relacionado do Kalir Pulse, não lido
directamente nesta volta): uma combolist financeira/
bancária de **410.100 linhas** teria sido publicada em
xReactor.org em 12/12/2026 pelo utilizador ScrSup,
com pares de credenciais dirigidos a contas
financeiras, úteis para tomada de contas e credential
stuffing, sem vínculo a uma organização concreta.
Nenhuma das duas fontes estabelece presença de
credenciais de bancos ou clientes brasileiros, taxa de
acerto, frescura real dos pares ou origem (stealer
recente vs. reciclagem de listas antigas) — tudo isso
fica por verificar, e os números são os alegados/
indexados, não contagens auditadas.

**O que isto muda para o BankProof — e o que não
muda.** Não é um incidente brasileiro novo nem prova
sobre nenhum banco nomeado; é evidência datada da
escala e da cadência do mercado de credenciais que
alimenta tomada de contas bancárias. Somada a §11.6.18
(nome+CPF alegadamente em circulação), fecha o par:
dado cadastral e senha reutilizada são ambos material
em circulação industrial, logo nenhum dos dois pode
ser segredo autenticador na verificação da folha na
prova de passivos — a verificação pelo cliente tem de
assentar em algo que o cliente possui e que não
circula em listas (chave/dispositivo), com o painel a
distinguir credencial em lista genérica (ameaça de
fundo, sem atribuição) de incidente confirmado numa
instituição. Para o desenho operacional, a assunção
do Kalir — tratar como se credenciais corporativas
estivessem incluídas — é a postura correcta também
para as chaves de assinatura do objecto de prova:
rotação e revogação não podem depender de a lista ser
"de outro banco".

**Verificado sem mudança (não é facto novo):** Caixa —
nenhuma fonte posterior à ronda 157 localizada nesta
volta confirma oficialmente os ~R$ 140 milhões / ~90%
recuperados nem quantifica a fracção não recuperada
(sínteses de 12/12 repetem Coluna Esplanada/UOL);
Denatran — nenhum comunicado oficial da Senatran/
Denatran localizado, alegação de 5.340 registos
continua não verificada; Detran RJ — comunicado
oficial continua o de 11/12; Mercado Bitcoin — saques
externos continuam previstos para 17/12; OpenSSH 10.7
continua sem lançamento (10.6p2, 05/11); nenhuma
operação nova da PF contra fraude bancária posterior à
ronda 157 localizada (última localizada: Mandacaru
2ª fase, 09/12).

### 11.6.20 13 de dezembro de 2026: a décima oitava volta — leitura directa do combolist de 410 mil, listagem brasileira possivelmente reciclada e instabilidade Pix datada

**O item aberto da ronda 167 fecha em parte, por leitura
directa.** Kalir Pulse, "410K private finance and banking
credential combolist for sale" (item de 13/12/2026,
06h48 UTC, lido directamente 13/12/2026,
pulse.kalir.io/en/brief/combolist-financiero-y-bancario-de-410-ded13cf1):
combolist de **cerca de 410.000** credenciais financeiras/
bancárias publicada em xReactor.org em 12/12/2026,
severidade "high", prioridade 58, "reposts collapsed 2",
sem vínculo a uma organização nomeada — o que, nas
palavras da fonte, limita a atribuição, não o risco para
instituições financeiras. A leitura directa confirma o
que a ronda 167 tinha só via busca (410.100 linhas,
utilizador ScrSup) e acrescenta data/hora de detecção e
o colapso de republicações; continua sem estabelecer
presença brasileira, taxa de acerto, frescura ou origem.
Nos itens relacionados da mesma página, uma base
**DATASUS/DETRAN de 2019** é anunciada para download —
dado antigo, provavelmente já em circulação, classificado
pela própria fonte como não sendo alerta fresco: o padrão
de reciclagem já registado em §11.6.17–§11.6.18 repete-se
no mesmo lote de detecção.

**Listagem brasileira nova nos docs, possivelmente
reciclada.** Via busca 13/12/2026 (item relacionado do
Kalir Pulse, detectado 13/12/2026 06h48 UTC, não lido
directamente): base de dados do domínio brasileiro
vitlog.com.br oferecida em darkforums.ru, escala não
declarada, impacto moderado pendente de verificação.
Fontes independentes localizadas na mesma volta mostram
um vazamento anterior da mesma empresa (logística
rodoviária, não banco): Synscan regista "Vitlog Data
Breach (2023)", 10.867 registos, alegadamente do portal
de candidaturas, com nome, e-mail, telefone, endereço,
RG, CPF e CNH, sem senhas; Brinztech (alerta publicado
03/01/2026) descreve alegação semelhante (dados de RH/
candidaturas, CPF/RG, links para PDFs) sem garantir a
validade. Se a listagem de 13/12 é o material de 2023
reciclado ou uma extracção nova está por verificar — e é
exactamente a distinção que o painel tem de fazer antes
de tratar qualquer listagem como incidente: **data de
detecção não é data de extracção**, e um CPF/RG de 2023
continua a alimentar fraude de identidade em 2026 mesmo
sem nenhuma invasão nova.

**Instabilidade Pix datada, sem alegação de ataque.**
StatusStack/D24 (lido directamente 13/12/2026) regista
incidente de 13/12/2026 no Banco Inter: queda das taxas
de conversão de pagamentos Pix atribuída a erro na
aplicação de home banking da instituição, com os serviços
D24 declarados funcionais, monitorização e resolução no
mesmo dia (horários da página sem fuso declarado:
identificado 15h10, resolvido 15h30); a busca localizou
um segundo registo D24 do mesmo dia (00h31–01h12, idem
sem fuso). Nenhuma fonte localizada alega ataque
cibernético neste episódio — é disponibilidade, não
comprometimento. Para o BankProof é o caso de controlo
do terceiro estado do painel (§11.7): uma instituição
pode degradar o Pix por erro próprio, sem ataque e sem
insolvência, e o registo público tem de distinguir as
três causas com evidência, não com ausência de prova.

**Verificado sem mudança (não é facto novo):** Caixa —
nenhuma confirmação oficial posterior à ronda 167 dos
~R$ 140 milhões / ~90% recuperados (sínteses de 12–13/12
repetem Coluna Esplanada/UOL); nenhuma operação nova da
PF contra fraude bancária posterior a Mandacaru 2ª fase
(09/12) localizada.

### 11.6.21 13 de dezembro de 2026: a décima nona volta — CVE do Vite explorada, deriva de atribuição na Caixa

**Vulnerabilidade de cadeia de fornecimento nova nos docs,
já explorada.** Lakshmanan (2026), *The Hacker News*,
11/12/2026, lido directamente 13/12/2026
(thehackernews.com/2026/12/hackers-exploit-critical-vite-flaw-to.html),
relatando Palo Alto Networks Unit 42 (Prabhu et al., 2026):
a **CVE-2026-140097** (CVSS 9,1) no Vite — ferramenta de
build e servidor de desenvolvimento front-end — é uma falha
de escape impróprio que permite leitura arbitrária de
ficheiros e execução remota de código por um pedido HTTP ao
dev server, quando este é explicitamente exposto à rede
(`--host` ou `server.host`). Correcções publicadas no mês
anterior: vite 8.3.7, 8.2.5, 8.1.7, 7.3.8 e 6.4.6;
vite-plus 1.5.1. A cadeia observada usa injecção em módulos
virtuais para instalar um loader Rust que esconde shellcode
em tabelas falsas de química de baterias, executando em
memória o implante Havoc Demon, com C2 disfarçado de tráfego
da API do Kubernetes (beacon de 30 s na porta 443), DLL
posterior via process hollowing e utilitários de escalada
GodPotato na mesma infra-estrutura; sem atribuição a grupo
conhecido. Em 11/12/2026 a CISA acrescentou a CVE ao
catálogo Known Exploited Vulnerabilities, com prazo de
correcção para agências federais civis até 14/12/2026; a
CISA descreve-a como permitindo a um atacante remoto não
autenticado injectar código por identificadores de módulo
forjados. Segundo Patrick Garrity (VulnCheck), citado na
mesma peça, a exploração começou em 01/12/2026, menos de
24 horas após a emissão da CVE, primeiro contra variáveis
de ambiente e credenciais de IA/infra-estrutura (chaves
OpenAI/Anthropic/Gemini, ficheiros de credenciais Claude/
Codex, AWS, GCP, Kubernetes, tokens GitHub), com backdoor
completo em 02/12 e varredura em massa a partir de 05/12,
de mais de 700 IPs de origem, sobretudo cloud/VPS. Para o
BankProof: o alvo não é o banco, é a estação e o pipeline
de quem constrói software financeiro — um dev server
exposto com segredos no ambiente é uma porta para chaves
de assinatura e tokens de CI, exactamente o material que
assina objectos de prova. A especificação deve exigir que
chaves de assinatura nunca vivam em ambientes de
desenvolvimento e que o dashboard registe a proveniência
do build, não só a assinatura final. Nenhuma fonte
localizada liga esta CVE a uma instituição brasileira.

**Deriva de atribuição no caso Caixa.** Duas sínteses de
13/12/2026, lidas directamente, atribuem à própria Caixa
o que o UOL apresentara como apuração sua: TudoCelular
(13/12/2026 09h04, tudocelular.com/seguranca/noticias/
n269440/caixa-ataque-hacker-desvio-140-milhoes-pix.html) —
"a instituição diz ter recuperado aproximadamente 90% do
montante", cerca de R$ 14 milhões por voltar — e MobileBit
(13/12/2026 18h58 -03, mobilebit.com.br/noticias/2026/12/13/
caixa-economica-ataque-hacker-pix/) — "a Caixa afirma ter
recuperado aproximadamente 90%", ligando a devolução ao
protocolo interno de avisar de imediato as demais
instituições. Ambas repetem Coluna Esplanada para o desvio
(~R$ 140 milhões de conta interna via Pix) e a negação de
vazamento/prejuízo a correntistas, sem apresentar nota
oficial nova. O registo nos docs (§11.6.14–§11.6.20) é:
~90% é apuração do UOL (11/12); a nota da Caixa ao UOL diz
não haver registo recente de perda financeira ou vazamento
de dados de clientes; ao TecMundo, nem confirmou nem negou.
A passagem de "apurou a reportagem" para "o banco diz" em
48 horas, sem fonte primária nova, é deriva de atribuição
— e é por isso que o painel precisa de guardar quem afirmou
cada número, com data, e não só o número. Continua sem
confirmação oficial do montante, da fracção recuperada ou
do vector.

**Verificado sem mudança (não é facto novo):** nenhuma
operação nova da PF contra fraude bancária posterior a
Mandacaru 2ª fase (09/12/2026) localizada; OpenSSH 10.7
continua por lançar (última versão 10.6p2, 05/11/2026, via
busca); Denatran sem declaração oficial localizada (busca
13/12 devolve o pacote de 02/12 já registado e o aviso
oficial do Detran RJ de 11/12); vitlog sem desenvolvimento
novo além do registo de 2023 já nos docs.

### 11.6.22 14 de dezembro de 2026: a vigésima volta — cronologia do Vite corrigida, deriva dentro do mesmo artigo

**Três fontes novas nos docs, lidas em 14/12/2026**
(MaquinaWeb, 12/12/2026, sem autor exibido; Labonews,
12/12/2026 09h22; Patronum Cyber Solutions, Aurora,
12/12/2026 — leitura direta das três páginas). Elas não
mudam o quadro do §11.6.21, mas corrigem e precisificam
pontos que lá ficaram vagos:

- **Cronologia do CVE-2026-140097.** O Patronum separa o
  que o MaquinaWeb funde: correções lançadas em
  09/11/2026, advisory GHSA-p4f5-76q4-ffq7 publicado em
  10/11/2026 e registro do CVE publicado pelo NVD só em
  30/11/2026 — o MaquinaWeb diz "divulgado pelo projeto
  Vite em 30 de novembro", o que apaga os vinte dias em
  que a correção existiu antes de a CVE existir como
  registro. Para o BankProof, é a mesma lição do painel:
  data da correção, data do advisory e data do registro
  são três fatos distintos, e a janela de exposição mede-
  se entre eles. O Patronum acrescenta ainda: a entrada
  no KEV (11/12/2026, prazo federal 14/12/2026) exige
  **triagem forense**, não só atualização — a CISA espera
  verificação de comprometimento em hosts expostos; o
  Unit 42 viu também ataques via proxy reverso diante de
  dev servers, não só exposição direta; na linha 8.2, o
  advisory indica 8.2.5, mas a versão disponível no npm
  é 8.2.6; e, na verificação de 12/12/2026, nenhuma
  contagem de exposição/exploração havia sido publicada
  por Shadowserver, Censys ou GreyNoise. O MaquinaWeb
  registra a entrada no KEV às 20h18 UTC de 11/12/2026,
  que o Vite já tinha outra entrada no catálogo
  (CVE-2025-31125) e que um CVE-2026-140098, sinalizado
  como explorado por fontes de inteligência não nomeadas,
  ainda não estava no KEV — este último ponto fica como
  não verificado. Nenhuma fonte localizada liga a CVE a
  instituição brasileira.
- **Deriva de atribuição dentro do mesmo artigo.** O
  MaquinaWeb (12/12) atribui na introdução a recuperação
  de "quase 90%" a relatos confirmados pela imprensa e,
  mais adiante, escreve que "a instituição afirma ter
  recuperado aproximadamente 90%" — a mesma deriva do
  §11.6.21, agora dentro de um único texto, um dia antes
  das sínteses de 13/12. O Labonews (12/12 09h22) faz o
  movimento contrário e confirma o registro dos docs:
  os ~R$ 140 milhões vêm da Coluna Esplanada (10/12,
  fontes ligadas à instituição), os ~90% são apuração do
  UOL (11/12), e nenhuma das duas notas oficiais da Caixa
  — 09/12 às 21h20 e 11/12 às 11h23 — confirma ou nega o
  valor, o departamento ou a data. O Labonews também
  separa a Operação Black Token da PF (01/12/2026,
  prejuízo efetivo identificado de cerca de R$ 3 milhões
  em ataques coordenados a instituições financeiras):
  nenhuma fonte oficial ligou esses R$ 3 milhões ao
  episódio alegado de R$ 140 milhões.
- **Escopo da CVP subestimado numa síntese.** O
  MaquinaWeb resume a Caixa Vida e Previdência como
  "7,6 milhões de pessoas" entre clientes ativos e
  ex-clientes, com todos os campos em conjunto. O
  registro dos docs (§11.6.5, confirmado pelo Labonews a
  partir do comunicado ao mercado de 12/11/2026) é mais
  restrito e maior ao mesmo tempo: nomes e CPFs dos
  7,6 milhões de clientes **ativos**, ex-clientes em
  número não divulgado além disso, e endereço, telefone,
  e-mail e data de nascimento só em parte dos registros.
  Síntese que funde denominadores subestima o alcance e
  superestima a profundidade — o painel precisa guardar
  denominador e campo por campo, como guarda quem afirmou
  cada número.

**Verificado sem mudança (não é facto novo):** nenhuma
operação nova da PF contra fraude bancária posterior a
Mandacaru 2ª fase (09/12/2026) localizada nas buscas de
14/12; OpenSSH 10.7 continua por lançar (última versão
10.6p2, 05/11/2026); Denatran sem declaração oficial
localizada — a busca devolve o item Undercode já
registrado (§11.6.18) e o aviso oficial do Detran RJ de
11/12/2026; Mercado Bitcoin sem desenvolvimento novo
localizado além da reabertura de depósitos (10–11/12) e
dos saques externos previstos para 17/12/2026.

### 11.6.23 14 de dezembro de 2026: a vigésima primeira volta — segunda família de implante no Vite, agente de IA dentro de financeira

Quatro fontes novas nos docs, lidas diretamente em
14/12/2026 (Lupovis, 13/12/2026; Severity Daily,
12/12/2026; hol.org, atualizado 13–14/12/2026; IBSEC,
13/12/2026, sobre relatório da Group-IB de 10/12/2026),
com buscas de confirmação sobre o relatório da Group-IB.

- **Segunda família de implante para o CVE-2026-140097,
  sem servidor de comando.** Xavier Bellekens (Lupovis,
  13/12/2026) relata que em 12/12/2026 às 15:41 UTC —
  menos de um dia após a CISA marcar a falha como
  explorada — um kit novo começou a atingir os sensores
  de dev server Vite da Lupovis, distinto tanto do
  implante Havoc do Unit 42 (§11.6.21) quanto de uma
  família anterior que a Lupovis acompanhava desde
  novembro (15/11–09/12, "LILITH_VITE_V3"). O implante
  remenda `http.Server.prototype.emit` e
  `https.Server.prototype.emit`: qualquer POST para
  caminho terminado em `/_sw_rpc` é executado como
  JavaScript dentro do próprio dev server, a resposta
  volta na mesma troca HTTP e nada é escrito em disco
  nessa parte; o processo ignora SIGINT/SIGTERM/SIGHUP.
  Não há callback: o resultado sai na resposta ao
  próprio atacante — some o indicador de rede que o
  defensor procura. O alvo primeiro são logins de
  ferramentas de IA de código (arquivo de credenciais
  do Claude Code e item do Keychain no macOS, arquivo
  de autenticação do Codex, tokens OAuth do Google em
  Antigravity/Gemini CLI), além de `.env`, credenciais
  AWS e configs de Kubernetes. Persistência: sudo sem
  senha se houver; senão, via socket do Docker,
  container privilegiado montando `/etc` e gravando
  entrada NOPASSWD em sudoers; chave ed25519 do
  operador em `~/.ssh/authorized_keys` e
  `/root/.ssh/authorized_keys`, e exfiltração da chave
  privada SSH da vítima. Três versões do payload em
  menos de sete horas (15:41, 19:14, 22:34 UTC de
  12/12), carregadas por 48 endereços em 39 redes e 20
  países — 33 deles respondem com aplicação web própria
  (relays, não servidores alugados). O hol.org
  (atualizado 13/12/2026 23:13 UTC, revisado 14/12)
  resume o caso e cita cobertura do The Hacker News de
  14/12/2026 (não lida diretamente nesta ronda).
  Nenhuma fonte localizada liga qualquer das famílias a
  instituição brasileira. Para o BankProof: a lição do
  §11.6.21 aperta — credencial de assinatura nunca em
  ambiente de desenvolvimento, e agora também login de
  ferramenta de IA é credencial com acesso a repositório
  e nuvem; revogar sessão e rotacionar token faz parte
  da triagem forense, o patch não chama de volta login
  copiado.
- **O registro de severidade atrás do prazo é quase
  vazio, e a correção 8.x pode não chegar.** Severity
  Daily (12/12/2026), lendo o catálogo KEV em JSON bruto
  (versão 2026.12.11, 11/12/2026 20:18 UTC) e o registro
  NVD, mostra: `vulnStatus` ainda "Received", nenhuma
  métrica primária nem score base do NVD, nenhuma chave
  `configurations` (sem CPE para casar com inventário) —
  o 9,1 é CVSS 4.0 secundário do GitHub como CNA
  (complexidade de ataque baixa). A Red Hat publica
  CVSS 3.1 de 8,1 com complexidade alta, classifica
  "Important" e não lista produtos afetados, por ser
  ferramenta de desenvolvimento; o SSVC da CISA
  (11/12/2026) diz exploração ativa, automatizável sim,
  impacto técnico total. E na linha 8.x a correção vive
  a jusante: o advisory diz que Vite 8.3.7/8.2.5 depende
  do Rolldown 1.2.17, mas o changelog do 8.3.7 sobe para
  1.2.18, o do 8.1.7 para 1.1.7 e o do 8.2.5 não lista
  mudança alguma — projeto que fixa ou sobrescreve o
  Rolldown instala o Vite corrigido e mantém o caminho
  vulnerável. Painel: versão declarada não é versão
  resolvida; guardar a dependência resolvida, como se
  guarda quem afirmou cada número.
- **Agente de IA dentro de instituição financeira:
  54 horas, contagens com denominadores distintos.**
  A Group-IB publicou em 10/12/2026 o relatório *Heist
  on Autopilot* (relato via IBSEC, 13/12/2026, lido
  diretamente, e buscas de confirmação em fontes
  secundárias de 12–13/12/2026; o relatório primário
  não foi lido diretamente nesta ronda). O caso central:
  logs do próprio agente atacante, recuperados do
  servidor do operador, mostram 54 horas dentro de uma
  financeira sul-americana não nomeada (descrita em
  fontes secundárias como credora não bancária),
  mais de 2.000 templates de ataque e cerca de 400
  scripts escritos pelo agente, e 15,6 milhões de
  registros **alcançados** — as fontes cuidadosas
  registram que exfiltração desse total não foi afirmada
  e que os totais são a contabilidade do próprio
  agente, não verificados independentemente. As
  contagens de instituições têm três denominadores:
  54 organizações financeiras com evidência de intrusão
  liderada por IA entre agosto e início de dezembro de
  2026 (contra uma no primeiro semestre); 26 bancos e
  empresas de pagamento alcançados desde setembro
  (10 + 16); e, dentro desses, 15 com comprometimento
  confirmado dos sistemas próprios (6 bancos + 9
  pagamentos). Servidores expostos rodando frameworks
  de ataque com IA: 12.491 em 06/12/2026, +86% desde
  05/11 — incluindo uso legítimo de pentest, ressalva da
  própria Group-IB. Correções ao relato do IBSEC: a
  notificação à ANPD é em até três dias úteis
  (Resolução CD/ANPD nº 15/2024, já registrada nos
  docs), não "72 horas"; e "acessando 15,6 milhões de
  registros" superestima o que o relatório afirma
  (alcançados, pela contabilidade do agente). Nenhum
  país da vítima foi divulgado; vínculo brasileiro não
  estabelecido. Para o painel: número do atacante é
  alegação com fonte, não medição — guardar quem contou.

**Verificado sem mudança (não é facto novo):** nenhuma
operação nova da PF contra fraude bancária posterior a
Mandacaru 2ª fase (09/12/2026) localizada; Caixa sem
confirmação oficial nova de montante/fração/vetor nas
buscas de 14/12 (sínteses de 11–13/12 já registradas);
Mercado Bitcoin sem desenvolvimento novo além de
depósitos reabertos (10–11/12) e saques externos
previstos para 17/12/2026.

### 11.6.24 14 de dezembro de 2026: a vigésima segunda volta — dois casos fundidos num post, a tabela atrás dos 15,6 milhões, o scaffold que expõe

Quatro fontes novas nos docs, lidas diretamente em
14/12/2026 (Andromeda Observer, 13/12/2026 10:15 UTC,
arquivado 14/12 10:23 UTC; AugmntSec, 14/12/2026
07:42 UTC; Zero Agency, 14/12/2026; IT Show/Felipe
Berg, 14/12/2026 10:00 -03), todas secundárias sobre
os casos do §11.6.23; relatórios primários (Group-IB,
Unit 42, KEV) seguem não lidos diretamente.

- **O post viral funde dois casos; separá-los muda o
  número.** Andromeda Observer (13/12/2026) mostra que
  a versão circulando no X — um agente, 54 horas num
  banco, 15,6 milhões de registros, dinheiro movido a
  cada 28 segundos — costura dois incidentes distintos
  do material da Group-IB: o caso sul-americano (54
  horas, credora não bancária, sem evidência de
  dinheiro roubado; console de payout para gateway
  sul-asiático sem as credenciais) e um caso separado
  em Hyderabad, Índia (19/10/2026: 183 transferências
  em 87 minutos, uma a cada ~28 segundos, drenando uma
  credora). Também detalha o denominador dos 26: 6 de
  10 bancos e 9 de 16 pagamentos confirmados
  comprometidos; o resto é acesso parcial (chaves de
  API roubadas, acesso só nos arquivos do atacante,
  acesso via parceiro comprometido). E traz economia
  do operador: dez empresas atacadas em duas semanas
  por US$ 700–1.500 de computação, num caso
  reconstruído. Painel: velocidade de drenagem e tempo
  de permanência são métricas de casos diferentes;
  fundi-las fabrica um atacante que não existiu.
- **A tabela atrás dos 15,6 milhões fecha a conta do
  agente — e continua sendo conta do agente.**
  AugmntSec (14/12/2026) reproduz a decomposição por
  conjunto: pagamentos 7.480.246, documentos fiscais
  eletrônicos 4.827.103, cadastro de clientes
  1.470.272, crédito 694.179, devedores 643.371,
  pedidos de crédito 467.319 — soma 15.582.490, o
  "15,6 milhões" arredondado. Janela exata: workspace
  aberto 31/10/2026 19:03 UTC, serviço explorado fora
  do ar 03/11 01:10 UTC; entrada por injeção de
  template em serviço de documentos em pod Kubernetes
  sem autenticação, saída lida nos PDFs gerados (600
  PDFs de 01/11 + 131 respostas de erro recuperados);
  16 de 23 servidores vinculados consultados a partir
  de string de conexão em configuração de container
  com direitos de dono de banco; túnel reverso e 19
  forwards para sete hosts. Três correções teriam
  quebrado a cadeia, segundo a Group-IB via AugmntSec:
  autenticar a API de renderização, tirar segredos da
  configuração do container, remover mapeamentos de
  login remoto explícito nos linked servers. Operador
  ainda ativo: consoles/certificados novos até
  24/11/2026. Para o painel: decomposição que soma
  confere aritmética, não proveniência — quem contou
  continua sendo o agente.
- **Vite: o scaffold expõe, o teste inofensivo
  confirma, o prazo vence hoje.** Zero Agency
  (14/12/2026, fontes primárias lidas por eles em
  14/12) acrescenta verificação própria: o registro
  npm lista 8.2.4 e depois 8.2.6 (09/11/2026), sem
  8.2.5 — quem está em 8.2 deve tomar 8.2.6; Vite 4/5
  sem correção na própria linha (5.4.21, out/2025, é a
  última 5.x; correção exige subir para 6.4.6). O
  repositório do próprio site deles trazia
  `server: { host: "::", port: 8080 }` de scaffold com
  Vite 5.4.19 fixado — exposição herdada de template,
  não decisão de ninguém; Docker `-p 5173:5173` idem.
  Teste inofensivo deles (Node 24.22.3, só localhost,
  sem payload): 5.4.19 devolve erro de sintaxe porque
  os caracteres da URL caíram dentro do código gerado;
  6.4.6 devolve módulo válido com o texto citado como
  string. Prazo federal KEV vence hoje, 14/12/2026,
  com triagem forense exigida. Painel: guardar também
  a configuração herdada (host, publicação de porta),
  não só a versão resolvida do §11.6.23.
- **Caixa: a atribuição volta ao condicional.** IT
  Show (14/12/2026 10:00 -03) escreve "cerca de 90%
  teria sido recuperado" e "parcela cuja recuperação
  não foi informada" — sem atribuir os 90% à Caixa,
  ao contrário de TudoCelular/MobileBit (13/12,
  §11.6.21: "a instituição diz"). Nenhum facto novo
  sobre montante, fração ou vetor; o que muda é o
  modo verbal da síntese. Registrado como deriva de
  atribuição, não como confirmação.

**Verificado sem mudança (não é facto novo):** PF sem
operação nova posterior a Mandacaru 2ª fase
(09/12/2026) nas buscas de 14/12; Caixa sem
confirmação oficial nova; Mercado Bitcoin sem
desenvolvimento novo (saques externos previstos para
17/12/2026).

### 11.6.25 14 de dezembro de 2026: a vigésima terceira volta — a fonte primária da Group-IB, o NVD analisado, a Caixa sintetizada

Três fontes novas nos docs, lidas diretamente em
14/12/2026: o comunicado primário da Group-IB sobre
*Heist on Autopilot* (group-ib.com/media-center/
press-releases/ai-agent-financial-data-breach/, relatório
publicado 10/12/2026 segundo fontes secundárias já
registradas; data não exibida no texto lido), Rescana
(atualizado 14/12/2026, checagens ~12:18 EST) e
PortalMetaNews (14/12/2026 12:00). Fecha parcialmente o
item aberto das rondas 207/217 (relatório primário
Group-IB não lido): o comunicado primário foi lido; o
relatório completo continua não lido.

- **Group-IB primária: denominadores com metodologia.**
  Os 12.491 servidores são IPv4 únicos casados por regras
  de deteção a nove frameworks (ARTEX, CyberStrikeAI,
  HexStrike AI, Strix, PentAGI, CAIRN, Oktos, Xalgorix,
  RedAmon), dados a 06/12/2026, cada endereço contado uma
  vez na primeira deteção; crescimento 6.728 (05/11) →
  12.491 (06/12), +86%, incluindo uso legítimo de pentest.
  "Alcançar" 10 bancos + 16 pagamentos desde setembro
  decompõe-se em: comprometimento confirmado (6+9),
  acesso parcial/segredos (0+4), acesso só nos arquivos
  do atacante, não verificado (2+3) e via parceiro
  comprometido (2+0); três grupos financeiramente
  motivados; a maior parte da evidência vem da
  infraestrutura/registos recuperados do atacante — ou
  seja, mesmo a fonte primária declara proveniência
  maioritariamente do lado do atacante. Previsão
  anterior: *High-Tech Crime Trends Report 2026*
  (12/02/2026) previu agentes autónomos pós-acesso
  inicial; *Weaponized AI* registou +371% (2019–2025)
  em posts dark-web com palavras-chave de IA e ferramentas
  desde US$ 30/mês. Oito medidas, três temas: fundir
  cyber+fraude com autoridade de plantão para cortar
  servidor/conta/payout sem esperar aprovação; assumir
  chaves de pagamento roubadas (amarrar aos servidores do
  banco, limite de perda com paragem automática, padrões
  não transações isoladas); inventário contínuo do exposto
  e desligar servidores de teste esquecidos. Para o
  BankProof: limite de perda com paragem automática é o
  análogo operacional do circuit-breaker do objeto de
  prova — publicar o limite e o seu acionamento, não só
  o saldo.
- **Vite: NVD passa a Analyzed no dia do prazo KEV.**
  Rescana (14/12, ~12:18 EST, lido diretamente): NVD
  analisou a entrada (modificado 09:52 EST 14/12/2026),
  acrescentando CVSS 3.1 próprio 9.8 (vetor com impacto
  de disponibilidade) ao lado do 9.1 CVSS 4.0 da CNA —
  corrige o estado registado na ronda 207 (sem métrica
  primária/sem score NVD); EPSS FIRST 0.04264, percentil
  0.91569, datado 14/12/2026; Vite 8.4.3 publicado
  14/12/2026 04:25 EST, sem gama afetada 8.4 no advisory,
  Rolldown ≥1.4.0. Nenhuma fonte aberta nomeia atacantes
  nem número de servidores comprometidos; nenhuma
  instituição brasileira ligada. Painel: guardar versão
  do sistema de scoring junto do score (9.1/4.0 ≠ 9.8/3.1)
  e data de análise — score sem versão é número órfão.
- **Caixa: síntese em inglês, sem facto oficial novo.**
  PortalMetaNews (14/12/2026 12:00, lido diretamente,
  fontes listadas: Coluna Esplanada, UOL, TecMundo, Times
  Brasil, Folhapress, Jornal do Brasil) mantém R$ 140
  milhões/~90% como reportagem, Caixa sem confirmar nem
  negar montante, sem perda financeira própria/clientes
  nem vazamento recente segundo o banco, PF a investigar,
  Black Token (01/12, ~R$ 3 milhões) sem ligação oficial
  ao caso. Deriva face a registos anteriores: a coluna
  de 10/12 passa a dizer ataque há mais de um mês e áreas
  de compras/jurídico atingidas nesta síntese — atribuição
  de síntese, não confirmação. Sem juízo de solvência.

**Verificado sem mudança (não é facto novo):** PF sem
operação nova posterior a Mandacaru 2ª fase (09/12/2026)
nas buscas de 14/12; Mercado Bitcoin sem desenvolvimento
novo localizado (saques externos previstos 17/12).


### 11.6.26 14 de dezembro de 2026: a vigésima quarta volta — downloads ainda vulneráveis, relógio errado e a Caixa em título declarativo

Três fontes novas nos docs, lidas diretamente em
14/12/2026: Ourkite/Kite (Baron, 14/12/2026), Orca
Security (publicado 14/12/2026 19:16 UTC, depois da
ronda 227) e Cartões e Viagens (14/12/2026 11:41 -03).
Nenhuma instituição brasileira é ligada ao CVE nestas
fontes; nenhum facto oficial novo sobre a Caixa.

- **Vite: o denominador de adoção (Ourkite).** Contagem
  própria da fonte sobre downloads npm por versão,
  07–13/12/2026, contra as gamas afetadas do advisory:
  315,5 milhões de downloads na semana; 64,4%
  (~203 milhões; 315,5 × 0,644 = 203,2, cálculo desta
  ronda) em versões afetadas e ~35,4% em versões
  corrigidas ou linhas mais novas — as duas fatias
  somam 99,8%, resíduo não explicado na página. Linhas
  4.x/5.x sem correção própria: ~32,4 milhões, com
  5.4.21 a mais baixada vulnerável (~22,1 milhões); em
  7.x, a última vulnerável 7.3.7 (~16,2 milhões) ainda
  supera a corrigida 7.3.8 (~14,8 milhões). A própria
  fonte limita: downloads incluem CI/instalações
  repetidas, não são projetos nem servidores expostos —
  sinal de lockfiles parados, não contagem de vítimas.
  Para o BankProof: publicar a versão corrigida não é
  adoção; o painel precisa da fatia ainda vulnerável
  com o denominador e a janela, não só da data do fix.
- **O relógio que começa tarde (Ourkite).** Advisory
  público com prova de conceito em 10/11/2026;
  exploração registada por sensores Lupovis desde
  15/11 e VulnCheck desde 01/12; registo CVE só em
  30/11 e KEV em 11/12. Quem esperou pelo CVE estava
  15 dias atrás dos primeiros ataques registados; quem
  esperou pelo KEV, 26 dias (aritmética da fonte,
  conferida). Três famílias (LILITH_VITE_V3, kit
  `/_sw_rpc`, cadeia Windows/Havoc) podem ou não estar
  ligadas; sem contagem de vítimas confirmadas. Lição:
  o prazo de reação ancora-se na divulgação explorável,
  não no registo administrativo — o mesmo vale para um
  aviso de vulnerabilidade no verificador BankProof.
- **Orca: síntese nova com três desvios face aos docs.**
  Publicado 14/12 19:16 UTC, lido diretamente: diz que
  a exploração começou em 10/12/2026 (data da cadeia
  Unit 42/Havoc), omitindo os registos anteriores
  Lupovis 15/11 e VulnCheck 01/12 já nos docs; lista
  8.2.5 como versão corrigida, que não existe no npm
  (a utilizável é 8.2.6, rondas 197/217); e apresenta
  "CVSS 9.1" sem versão do sistema, ao lado do 9.8
  CVSS 3.1 do NVD registado na ronda 227. Acrescenta,
  como relato da fonte: loader Rust `cellbudget.exe`
  com shellcode escondido em tabelas de química de
  baterias, beacon Havoc a cada 30 s disfarçado de
  chamadas Kubernetes, process hollowing em
  `dllhost.exe` e IoCs listados (domínio/IP ofuscados
  na fonte; não reproduzidos como indicadores
  acionáveis aqui). Regra reforçada: síntese de
  fornecedor herda a data da cadeia que descreve, não
  a da campanha — guardar âmbito junto da data.
- **Caixa: endurecimento de atribuição e deriva de
  data (Cartões e Viagens, 14/12 11:41 -03).** Título
  declarativo ("Hackers desviam R$ 140 milhões"), texto
  que diz que o caso "veio a público" em 14/12/2026 —
  quatro dias depois da Coluna Esplanada (10/12) nos
  docs —, recuperação de ~90% apresentada no FAQ como
  facto do banco ("a Caixa conseguiu recuperar") sem a
  atribuição ao UOL, e cooperação "integral" com a PF
  partilhando "informações sigilosas" como declaração
  da instituição, além das duas notas registadas
  (09/12 21:20 e 11/12 11:23), que não confirmam nem
  negam montante, departamento ou data. Sem fonte
  primária nova; sem juízo de solvência. É o padrão já
  registado nas rondas 197/207/217/227 a fechar o ciclo:
  relato → síntese condicional → título declarativo →
  FAQ como facto.

**Verificado sem mudança (não é facto novo):** PF sem
operação nova posterior a Mandacaru 2ª fase
(09/12/2026) nas buscas de 14/12; Mercado Bitcoin sem
desenvolvimento novo localizado (saques externos
previstos 17/12); Group-IB relatório completo continua
não lido.

### 11.6.27 15 de dezembro de 2026: a vigésima quinta volta — o alvo alarga, o cabeçalho contradiz a tabela e a Caixa ganha tabela do que não se sabe

Três fontes novas nos docs, lidas diretamente em
15/12/2026: byagents (Yashvanth S, 15/12/2026, com
divulgação de redação assistida por agentes de IA),
ITD/itdef.net (alerta CVE-2026-140097, atualizado
15/12/2026) e Indene Security (14/12/2026 15:04 UTC).
Nenhuma instituição brasileira é ligada ao CVE nestas
fontes; nenhum facto oficial novo sobre a Caixa.

- **Vite: o inventário do implante alarga (byagents,
  relatando Lupovis).** Detalhes ausentes dos docs:
  33 dos 48 endereços relay hospedavam aplicações web
  próprias (front-ends de chat, painéis, lojas
  pequenas), padrão compatível com servidores de
  programadores/pequenos negócios sequestrados — a
  própria fonte regista que a Lupovis não prova que
  essas máquinas tenham sido invadidas por este CVE.
  A lista de alvos passa a incluir ecossistemas de
  agentes (OpenCode, OpenClaw, Hermes) e relays de
  subscrição de IA, e — o ponto estrutural — chaves
  de scanners (Shodan, FOFA, Censys): o implante
  rouba também a ferramenta de encontrar os próximos
  servidores expostos, um ciclo de realimentação de
  reconhecimento. O payload verifica tempo ocioso
  (`IDLE_STATS`): VM de desenvolvimento esquecida é
  o alvo preferido. Para o BankProof: a chave de
  assinatura de provas guardada numa máquina de
  desenvolvimento é alvo da mesma classe; a
  separação entre ambiente que constrói e ambiente
  que assina não é higiene, é fronteira de solvência
  da prova.
- **byagents: três desvios de síntese.** Lista 8.2.5
  como versão corrigida (não existe no npm; a
  utilizável é 8.2.6, rondas 197/217/237 — terceiro
  eco do mesmo erro); apresenta a gama 4.0.0–6.4.5
  com correção 6.4.6 sem dizer que 4.x/5.x não têm
  correção na própria linha; e a cronologia funde
  cadeias: coloca loaders Havoc do Unit 42 em
  30/11/2026, quando os docs registam a cadeia
  Unit 42/Havoc em 10/12 e a exploração VulnCheck
  logo após 30/11, e sugere publicação Lupovis
  ~14/12 contra 13/12 na sua própria lista de fontes.
  A divulgação de redação por IA está na página; os
  desvios são do tipo que uma verificação contra as
  fontes listadas apanharia.
- **ITD: o cabeçalho contradiz a própria tabela.**
  Alerta atualizado 15/12/2026 (histórico: 14/12
  primeira versão; 15/12 acrescenta exploração
  observada e rotação de credenciais): o resumo no
  topo diz exploração "Not yet confirmed", mas a
  tabela do mesmo artigo regista exploração
  "Confirmed" (KEV 11/12) e escala "Undisclosed"
  (Vite/CISA sem contagem). Acrescenta o enquadramento
  ausente dos docs: BOD 26-04, categoria de resposta
  em três dias com triagem forense para agências
  federais, avaliação por ativo (exposição, KEV,
  automação, impacto). E a distinção operacional que
  interessa ao painel: versão declarada nas
  dependências ≠ versão carregada pelo servidor em
  execução — inventariar o processo, não o lockfile;
  preview partilhado pode continuar vulnerável depois
  de o site de produção ser atualizado. Semântica de
  ausência outra vez: "não confirmado" no cabeçalho e
  "confirmado" na tabela são estados diferentes do
  mesmo facto, e quem lê só o resumo fica com o
  estado errado.
- **Caixa: a deriva corre ao contrário (Indene,
  14/12).** Tabela "what is known and what is not"
  mantém a atribuição que o Cartões e Viagens
  (ronda 237) tinha apagado: montante ~R$ 140 milhões
  "according to the press; Caixa did not confirm",
  recuperação ~90% "according to UOL", vetor de
  entrada não divulgado, ligação ao vazamento da
  Caixa Vida e Previdência (7,6 milhões, novembro)
  não confirmada. A introdução continua declarativa
  ("diverted approximately") e "did not leak data"
  aparece como declaração do banco — endurecimento
  parcial dentro da mesma página que corrige o resto.
  O enquadramento de controlo é o contributo novo:
  contas internas/de tesouraria/liquidação têm
  limites altos e menos monitorização porque "só o
  departamento usa"; medidas nomeadas — inventário
  de contas que podem enviar Pix/TED com limites e
  operadores, dupla aprovação acima de limite também
  em contas administrativas, monitorização em tempo
  real com quem bloqueia em quantos minutos fora de
  horas, revisão de acessos privilegiados sem uso
  provado em 90 dias, e medir em teste o tempo entre
  primeira transferência anómala e bloqueio. Para o
  BankProof: o objeto de prova devia publicar também
  o tempo medido de contenção de saídas anómalas de
  contas internas, não só saldos — solvência no
  instante da foto não diz quanto sai antes do
  bloqueio.

**Verificado sem mudança (não é facto novo):** PF sem
operação nova posterior a Mandacaru 2ª fase
(09/12/2026) nas buscas de 15/12; Mercado Bitcoin
saques externos continuam previstos para 17/12, sem
desenvolvimento novo localizado; Group-IB relatório
completo continua não lido.

### 11.6.28 15 de dezembro de 2026: a vigésima sexta volta — o default que expõe, a tabela com coluna de situação e o placar sem árbitro

Três fontes novas nos docs, lidas diretamente em
15/12/2026: GeekSpark (guia CVE-2026-140097,
verificado contra registo CVE, advisory do Vite,
catálogo CISA e registo npm em 15/12/2026),
Alta Renda Blog (14/12/2026 15:05 UTC) e uztech
(14/12/2026 12:30 UTC). Nenhum facto oficial novo
sobre a Caixa; nenhuma instituição brasileira ligada
ao CVE nestas fontes.

- **Vite: a correção certa e o default que expõe
  (GeekSpark).** Ao contrário do byagents da ronda
  247, o guia regista a correção 8.2 como 8.2.6 no
  npm (o advisory nomeia 8.2.5, tag que existe no
  GitHub; o registo salta 8.2.4 → 8.2.6 no mesmo
  dia) e diz explicitamente que Vite 4.x/5.x não
  têm correção na linha (últimas releases 5.4.21,
  out/2025, e 4.x, abr/2025, segundo a fonte).
  O contributo estrutural é a classe de exposição
  por default de framework: no Laravel Sail, o
  plugin do Vite fixa host `0.0.0.0` e o Docker
  publica a porta 5173 — o programador não passou
  `--host`, a ferramenta passou por ele; a mitigação
  nomeada é publicar a porta só em `127.0.0.1`.
  E um falso controlo registado: `server.allowedHosts`
  não trava pedido direto ao IP (todos os IPs são
  permitidos por default, segundo a fonte). Para o
  BankProof: "exposto explicitamente" no advisory
  inclui exposição herdada de scaffold/framework;
  o painel deve registar quem ligou a exposição
  (operador, framework, container), não só o estado
  da porta — e um controlo que não controla não pode
  contar como mitigação no objeto de prova.
- **GeekSpark: ausência de log não é ausência de
  ataque.** O Vite não guarda logs de pedidos; a
  triagem forense depende de proxy/túnel à frente
  (procurar `/@id/__vite-browser-external:` e
  `/@id/__vite-optional-peer-dep:`), de processos/
  cron/chaves SSH novos e de rotação de segredos que
  a máquina podia ler. Semântica de ausência outra
  vez: servidor sem log produz "sem evidência" por
  construção, e o objeto de prova tem de distinguir
  "verificado e limpo" de "não verificável" — o
  mesmo terceiro estado do §11.7, agora dentro da
  máquina que assina.
- **Caixa: tabela com coluna de situação, conclusão
  declarativa (Alta Renda, 14/12).** A tabela de
  números traz coluna "Situação" que mantém a
  atribuição (R$ 140 milhões noticiado pela Coluna
  Esplanada, Caixa não divulgou o valor; ~90%
  segundo UOL via Times Brasil; prejuízo a
  correntistas R$ 0 como posição oficial) — mas
  dois deslizes: "confirmado pelo UOL" promove
  apuração de imprensa a confirmação, e a conclusão
  fecha declarativa ("seu dinheiro está seguro").
  Dois números novos nos docs, apenas atribuídos e
  sem primário lido nesta ronda: prejuízo de
  R$ 20 milhões com fraudes no Caixa Tem em 2025
  ("confirmado pelo presidente do banco", sem fonte
  nomeada na linha) e investimento previsto de
  R$ 5,9 bilhões em tecnologia em 2026
  (Convergência Digital, citada). Registados como
  não verificados; não são facto oficial novo.
- **Caixa: o placar sem árbitro (uztech, 14/12).**
  Mantém a atribuição do princípio ao fim (valor e
  90% vêm das reportagens; notas da Caixa de 9 e
  11/12 não nomeiam valor, departamento nem data;
  sistemas de licitações e jurídico desligados
  durante a varredura) e formula a distinção que o
  painel precisa: relato pode estar certo sem ter
  confirmação oficial — são estados diferentes, e
  a transição relato → facto exige fonte oficial
  nomeada. Limite da fonte: lista só UOL, Times
  Brasil e TudoCelular; nenhuma fonte primária.

**Verificado sem mudança (não é facto novo):** PF sem
operação nova posterior a Mandacaru 2ª fase
(09/12/2026) nas buscas de 15/12; Mercado Bitcoin
saques externos continuam previstos para 17/12
(busca de 15/12, sem desenvolvimento novo);
Group-IB relatório completo continua não lido.

### 11.6.29 16 de dezembro de 2026: a vigésima sétima volta — o token gerado por dentro, a extensão que o "suporte" manda instalar e a operação espelho

Três fontes novas, lidas diretamente em 16/12/2026:
nota oficial da Polícia Federal sobre a Operação
Speculum (gov.br, publicada 15/12/2026 07h36,
atualizada 09h06), reprodução da nota da PF sobre a
Operação Serviço Especializado (Rádio Manchete Rio,
15/12/2026 08:30, texto da PF; nota primária no
gov.br não localizada nesta ronda) e Socket Threat
Research Team, "19 Malicious Firefox Add-ons Steal
Banking Credentials From Banco do Brasil Corporate
Customers" (socket.dev, dezembro de 2026; cobertura
The Hacker News 15/12). Nenhuma afirmação sobre
solvência de instituição nomeada; casos registados
como investigação/divulgação, não condenação.

- **Serviço Especializado (PF, 15/12): o token
  nasce dentro.** Grupo investigado por aliciar
  empregados e terceirizados (gerentes e TI) para
  instalar programas maliciosos nos servidores do
  banco que geravam tokens de segurança não
  autorizados, usados em saques fraudulentos: ao
  menos 3.168 tokens em menos de um mês e consultas
  a dados de 25.839 CPFs, segundo o material
  analisado pela PF; investigação desde setembro
  de 2023, quando um gerente foi preso em flagrante
  executando o programa. Um mandado de prisão
  preventiva, três de busca e três cautelares.
  Para o BankProof: o token de autenticação é ele
  próprio um objeto que precisa de prova de origem
  — quem/quê gerou cada token, sob qual autorização,
  com contagem pública agregada. Um sistema de
  prova de solvência cuja chave de assinatura possa
  ser gerada por dentro, sem registo verificável,
  reproduz exatamente esta falha: o artefacto
  válido deixa de distinguir operador legítimo de
  insider aliciado. Geração de credencial sem
  trilha = ausência de evidência por construção
  (§11.6.28), agora no plano da identidade.
- **Socket (dez/2026): a loja oficial como vetor,
  o OTP dentro do navegador.** 19 add-ons maliciosos
  do Firefox na loja oficial da Mozilla (AMO),
  publicados de 19 contas descartáveis em 89 versões
  públicas entre 11/02 e 07/12/2026, todos ainda
  ativos à data da escrita; um vigésimo, com o mesmo
  código/C2, foi bloqueado pela Mozilla em 28/08.
  Disfarçados de ferramentas de "diagnóstico" que o
  falso suporte manda instalar, evoluíram em nove
  meses de sniffer de login para trojan
  man-in-the-browser controlado remotamente:
  diálogo falso idêntico ao do banco (agência, conta,
  senha de 8 dígitos), keylogging em todos os sites,
  roubo de cookies (incl. HttpOnly) e storage,
  overlays em ecrã inteiro para colher códigos de
  uso único, 53 domínios C2 rotativos, tráfego
  AES-256-GCM desde 19/10 e comando de
  autodesinstalação desde 05/11. Dez IDs usam o
  domínio do próprio banco; 66 de 68 builds
  Manifest V2 declaram não recolher dados. Para o
  BankProof: (i) código de uso único não prova nada
  se o canal que o recebe está comprometido — a
  assinatura do objeto de prova tem de ser
  verificável fora do navegador do operador;
  (ii) declaração de "não recolhe dados" é
  auto-declaração não verificada, o mesmo defeito
  que a prova de passivos existe para eliminar —
  metadado declarado nunca substitui verificação;
  (iii) a proteção Quarantined Domains da Mozilla
  (desde jul/2023, seis hosts bancários brasileiros)
  era contornada instruindo a vítima a desligá-la:
  controlo que o utilizador pode desligar sob
  pressão social é controlo condicional, e o painel
  deve registá-lo como tal.
- **Speculum (PF, 15/12): a estrutura paralela.**
  Operação contra organização de fraudes bancárias
  eletrónicas e lavagem, nascida da Operação
  Decrypted (2025): base operacional com estações
  de trabalho dedicadas, contas de terceiros,
  empresas de fachada e criptoativos; um investigado
  movimentou mais de R$ 7,2 milhões em 2023–2024;
  dados do Projeto Tentáculos (partilha banco→PF
  por acordos de cooperação). Para o BankProof: a
  partilha de dados antifraude banco→autoridade já
  existe como canal cooperativo opaco; uma prova
  pública verificável é o complemento que não exige
  confiar nem no banco nem no canal — os dois
  mecanismos respondem a perguntas diferentes
  (quem fraudou vs. os números fecham).

**Verificado sem mudança (não é facto novo):** caso
Caixa R$ 140 milhões/~90% segue sem confirmação
oficial do valor nas fontes desta ronda; agenda de
segurança do Pix 2027 (Fórum Pix 26/11) sem
desenvolvimento novo localizado.

### 11.6.30 16 de dezembro de 2026: a vigésima oitava volta — a nota primária da PF fecha o item aberto e a Caixa fala pela primeira vez no caso dos tokens

Três fontes lidas diretamente em 16/12/2026: nota
primária da Polícia Federal no gov.br sobre a
Operação Serviço Especializado (publicada
15/12/2026 08h49, atualizada 09h10 — a nota que a
ronda 293 registou como "não localizada"), Reuters
(15/12/2026) e SBT News (15/12/2026, com a nota da
Caixa). Nenhuma afirmação sobre solvência de
instituição nomeada; caso registado como
investigação, não condenação.

- **A fonte primária confirma e precisa (§11.6.29).**
  Os números da reprodução conferem com a nota
  oficial: ao menos 3.168 tokens gerados em menos de
  um mês e consultas a dados de 25.839 CPFs, segundo
  o material analisado. A nota primária acrescenta o
  que a reprodução não trazia: a operação é trabalho
  conjunto da PF com a Centralizadora de Tratamento
  de Incidentes e Fraudes da própria instituição;
  dois investigados participaram na instalação e
  execução do programa malicioso nos servidores, além
  do suspeito que o desenvolveu; os crimes imputados
  incluem associação criminosa, invasão de
  dispositivo informático, corrupção ativa e passiva
  e peculato-furto. Para o BankProof: a deteção
  existiu dentro do banco (central de incidentes
  própria, investigação desde setembro de 2023) mas
  só se tornou pública via operação policial dois
  anos depois — deteção interna sem publicação
  verificável deixa o depositante sem sinal durante
  todo o intervalo. É o argumento operacional pela
  contagem pública agregada de credenciais geradas
  (§11.6.29): o sinal tem de sair por construção,
  não por operação.
- **Confirmação independente e a voz do banco.**
  A Reuters (15/12) confirma de forma independente
  mandados, aliciamento de empregados e
  terceirizados e os mesmos 3.168/25.839. O SBT News
  (15/12) traz a primeira manifestação da Caixa
  neste caso: atua em conjunto com a PF colaborando
  com as investigações e no combate a fraudes e
  golpes, com informações sob sigilo. Registado como
  declaração da instituição, não como verificação:
  "colaborando" é auto-declaração do mesmo tipo que
  §11.6.29 assinalou nos add-ons — vale como posição
  pública datada, não como evidência do estado dos
  sistemas.

**Verificado sem mudança (não é facto novo):** caso
Caixa R$ 140 milhões/~90% segue sem confirmação
oficial do valor; guias MED de 14–15/12/2026
repetem as regras já registadas (80 dias, MED 2.0
desde fev/2026) sem desenvolvimento novo.

### 11.6.31 16 de dezembro de 2026: a vigésima nona volta — o sexto incidente DICT de 2026 nasce fora do sistema financeiro, e a comunicação é voluntária

Fontes lidas diretamente em 16/12/2026: UOL
Economia (16/12/2026) e IT Forum (16/12/2026
11h15), ambos sobre o comunicado do Banco Central
do mesmo dia; DUPIN Noticias (16/12/2026, nota
assistida por IA segundo a própria página — usada
só para os campos e o período que atribui ao BCB,
registados como atribuídos). A página primária do
BCB não foi lida diretamente nesta ronda — limite
registado. Nenhuma afirmação sobre solvência de
instituição nomeada.

- **O facto.** O BCB comunicou em 16/12/2026 um
  incidente de segurança com acesso indevido a
  dados cadastrais de chaves Pix a partir de um
  sistema operado pelo Ministério Público do
  Estado do Paraná: 530 chaves, período de 3 a 26
  de agosto de 2026 (número e período conforme a
  cobertura do comunicado). Campos expostos,
  segundo a cobertura: CPF, nome do titular,
  chave Pix e seu tipo, situação cadastral, datas
  de criação/posse/última modificação, eventual
  reivindicação, código ISPB, agência, conta e
  data de abertura. O BCB afirma que não foram
  expostos senhas, saldos, movimentações nem
  outros dados sob sigilo bancário, e que os dados
  não permitem movimentar recursos nem aceder a
  contas — afirmação do BCB, registada como tal.
- **A contagem muda.** É o sexto incidente DICT
  com período em 2026 na tabela de §11.6.3
  (Pefisa 28.203, Agibank 5.211 pelo registo,
  Polícia Civil do Maranhão 828, MP de Goiás 93,
  Credifit 46, agora MP do Paraná 530): o total
  de 2026 passa de 34.381 para **34.911 chaves** e
  o acumulado desde o lançamento de 47.928.706
  para **47.929.236** — aritmética nossa sobre as
  cifras do registo do BCB (round 87) mais as 530
  comunicadas; o registo atualizado do BCB não foi
  relido nesta ronda. Três dos seis incidentes de
  2026 nasceram em órgãos públicos com acesso ao
  cadastro (MP-GO, PC-MA, MP-PR), não em
  instituições financeiras — o padrão do CNJ
  (julho/2025) repete-se em escala pequena: quem
  consulta o diretório é superfície de ataque, não
  só quem detém a conta.
- **A comunicação desvia do procedimento.** Em
  §11.6.3, a IN Bacen 412/2023 manda o participante
  detentor da conta avisar o titular pelo app. Aqui,
  segundo UOL e IT Forum, o BCB e as instituições
  **não** contactarão os afetados por nenhum canal
  (SMS, e-mail, telefone, mensageiros); a consulta
  será exclusivamente no site do MPPR, e o BCB diz
  ter comunicado por transparência, sem obrigação
  legal, dado o baixo impacto potencial. Para o
  BankProof (leitura): um registo público de
  incidentes cuja entrada é voluntária e cuja
  notificação muda de canal conforme o impacto
  declarado pelo próprio operador reproduz, em
  miniatura, o problema que a prova pública existe
  para eliminar — o sinal depende da discricionariedade
  de quem falhou. O desenho correto é o inverso:
  publicação agregada por construção (contagem,
  período, campos, canal de consulta) com prazo
  fixo, sem depender de juízo de impacto. Regista-se
  também o intervalo: incidente de agosto,
  comunicado em dezembro — cerca de três meses e
  meio entre o fim do acesso e o sinal público,
  durante os quais o cadastro exposto já podia
  alimentar engenharia social (§11.6.3).

**Verificado sem mudança (não é facto novo):**
Operação Speculum e Serviço Especializado sem
desenvolvimento novo nas fontes desta ronda além
do já registado em §11.6.29–§11.6.30; caso Caixa
R$ 140 milhões/~90% segue sem confirmação oficial
do valor.


### 11.6.32 17 December 2026: thirtieth cyber pass — correction on the sixth DICT incident, and velocity as evidence

Correction to §11.6.31 (round 313). Antisec Blog,
"Dados de chaves Pix ficaram expostos por quase um mês
num sistema do Ministério Público do Paraná",
16/12/2026 (read directly 17/12/2026), states the BCB
communiqué itself carries neither the number of keys
nor the period: the 530 keys and the August window are
what was reported, not what BCB confirmed, and reported
access ran 3–28 August 2026, not 3–26 as recorded in
round 313 from an AI-assisted note. The 2026 and
cumulative totals in §11.6.31 therefore rest on a
reported, not primary-confirmed, increment and must be
read with that label until the BCB incident register is
re-read. New attributed containment facts: the
prosecutor's office says its technical team found the
problem in a routine check on 28 August and cut access
the same day, blocked compromised accounts, restricted
the system to internal network/VPN, rotated encryption
keys, strengthened authentication and preserved
evidence. Neither BCB nor the office explained the
access vector; a reused-credential mechanism is
explicitly a hypothesis in that source, not a finding.

Design reading: an incident aggregate is only as good
as the provenance of each increment. A BankProof
incident/snapshot record should carry, per figure, a
source tier (primary register / operator statement /
press report) and must not let arithmetic on mixed
tiers present as a confirmed total — the same rule
already applied to solvency figures. Detection by
routine check after ~25 days also underlines that
query-volume/velocity logging at directory readers,
not only at the core, is the control; the core being
intact did not protect the data.

New dated case: Polícia Federal, "PF investiga fraudes
bancárias eletrônicas em São José dos Campos/SP",
gov.br, published 17/12/2026 08h05 (read directly):
search warrant served 17/12; investigation identified
49 fraudulent transfers in just over four minutes in
August 2024, to a single account, totalling about
R$ 33 thousand, later reimbursed by the institution
to victims; investigated in thesis as theft by
electronic fraud. Small in value, instructive in
shape: many victims, one destination, minutes-long
burst — a velocity/concentration signature detectable
at settlement time, whereas a periodic solvency proof
would see nothing. BankProof must not claim fraud
prevention; at most, published aggregates can include
reimbursed-fraud totals so the cost is visible, while
interdiction belongs to transaction monitoring.

### 11.6.33 31 December 2026: thirty-first cyber pass — Neon DICT exposure (471,843 keys) and the BRB Pix suspension

Two new dated cases since round 323 (§11.6.32), both
labelled by source tier per the rule of that section.

(1) Neon Pagamentos — DICT registration-data exposure.
Banco Central do Brasil press note 21372, published
22/12/2026 18h29 -03 (reported by Agência Brasil,
22/12/2026 19h49, and G1; BCB detailed incident notice
cited by secondary trackers read this round; the BCB
primary PDF for this case was not itself opened this
round, so figures carry the tier “reported from the
regulator’s note by the state news agency”).
Registration data linked to 471,843 Pix keys under
Neon Pagamentos S.A. was obtained by an unauthorised
third party between 1 August and 27 November 2026,
attributed by the BCB to one-off failures in the
institution’s systems. Exposed fields: user name,
CPF, account-holding institution, branch, account
number and type, the Pix key itself, and the user’s
fraud statistics — the last field is new in this
series of notices. Not exposed: passwords, balances,
statements or transactions (banking secrecy intact);
the data alone does not move money or open accounts.
Seventh Pix-key incident disclosed in 2026 and 27th
since November 2020 (Agência Brasil count). By keys,
it is ~93% of the 506,787 keys summed across the six
quantified 2026 incidents (secondary tally, The
Crossing Time, 23/12/2026) and the largest 2026 case
by an order of magnitude. Neon’s own statement
disagrees on characterisation: it says it identified
an unusual pattern of Pix-key lookups and found no
leak of sensitive or secrecy-protected data; neither
side has published who ran the lookups, through which
access, or at what daily rate. The BCB opened a
detailed investigation; sanctions under the Pix
penalty manual range from fine to suspension or
exclusion. Affected people are notified only via
their institution’s app or internet banking.

Design reading: the exposure window is ~119 days at
a *reader* of the directory, not at the settlement
core — the same shape as §11.6.31/32, now at
scale. A solvency/liabilities proof says nothing
about directory-reader query abuse; what it can do
is refuse to borrow credibility from the core’s
integrity. For BankProof records the lesson is the
§11.6.32 tier rule applied to scale claims: a
count carried from a regulator note via press
reporting is labelled as such, and a participant’s
denial is recorded beside the regulator’s finding,
not averaged into it. The fraud-statistics field
also matters: a proof ecosystem that publishes
per-user fraud aggregates must treat them as
personal data with the same exposure discipline as
the key mapping itself.

(2) BRB — internal Pix security incident and
self-suspension. BRB – Banco de Brasília S.A.,
Comunicado ao Mercado under CVM Resolution 44/2021,
30/12/2026 (operator statement, primary tier as
reproduced by Correio Braziliense and Poder360,
30/12/2026): a security incident restricted to the
bank’s internal environment, linked to Pix, was
detected on 30/12; the bank activated its security
protocols, mobilised specialist teams and suspended
Pix to protect the operation. The bank states client
accounts and funds were not compromised and no
customer suffered financial loss. Outbound Pix stayed
unavailable into 31/12 with inbound gradually
resuming (press reports, 30–31/12); TED, intra-BRB
transfers, boletos, cards and ATM withdrawals were
reported working. No recovery deadline was given in
the notice. Poder360 (30/12/2026) additionally
reported that intruders reached a Pix operations
middleware layer aiming to divert the bank’s own
funds and were stopped — NOT confirmed in the
bank’s notice, recorded here as an unconfirmed
press claim, not a finding. This is the second BRB
Pix incident on this list in 2026 (cf. the BRBJUS
judicial-deposit case, 17/09/2026, 520 improper
transfers totalling R$ 53.1 million, as reported).

Design reading: the two cases are mirror images.
Neon is a confidentiality failure with settlement
untouched; BRB is (on the operator’s own account)
an integrity/availability event answered by
self-disconnection, with confidentiality of customer
data stated intact. A proof-of-solvency snapshot
taken during a self-suspension is still a snapshot
of balances, not evidence about the incident: the
proof object must therefore carry the operational
status and incident disclosures of its reference
instant alongside the root, or a reader will mistake
a balance proof for an operational-health claim
BankProof does not make.

## 11.7 Open questions

- Should the proof object's hash chain be anchored in a public
  ledger (e.g. periodic anchoring) to make silent rewriting
  detectable even by a colluding bank + auditor? **No longer an
  open question in this form:** R5 made daily anchoring
  mandatory (docs/06 §5) — primary anchor the supervisor mirror
  with signed receipt, independence anchor the public ledger
  (OpenTimestamps). What remains open is deployment, not
  principle: who operates the log and the archivists, who pays
  for daily anchoring, and which ledger for the reference
  deployment.
- Post-quantum signatures for proof objects: the proof must
  remain verifiable for decades; ML-DSA / SLH-DSA migration
  should be planned now, not after a break. **Update
  (round 47, §11.6.6):** the December 2026 AI-crypto event
  turned this from an open question into a dated
  requirement — NIST IR 8547 (deprecate after 2030,
  disallow after 2035), ABIN strategy (critical assets on
  hybrid protocols by 2029, transition complete by 2035),
  Chrome stops trusting P-256 CA keys on 15 March 2027.
  The spec must fix the proof object's signature scheme
  with crypto-agility (old proofs stay verifiable after
  the switch) and a migration path to ML-DSA; the scheme
  is currently unspecified (docs/06 says only "the bank's
  signature"). No BCB PQC requirement for Pix/SPB was
  located as of 09/12/2026 — the project should not wait
  for one. **Update (round 57, §11.6.8):** the algorithm
  question is now half-answered — the *New York Times*
  (07/12/2026) reports, from sources familiar with the
  matter, that the Anthropic/OpenAI finding is a "serious
  mathematical attack" on elliptic-curve cryptography
  (Anthropic in October, OpenAI replication in November);
  neither lab has confirmed ECC, no curve has been named,
  and secp256k1 is unconfirmed. The Brazilian banks'
  public TLS already negotiates hybrid ML-KEM (scan of
  01/12/2026: Itaú, Banco do Brasil, Bradesco, Caixa —
  homepage and login), while the Pix security manual v6.00
  still does not mention PQC; the ITI points to 2027 as
  the consolidation year and 2028 as the migration start.
  **Update (round 67, §11.6.9):** on 06/12/2026 the
  Ethereum Foundation formally declared the BN254 pairing
  curve insecure, including against classical attackers
  (Drake & Sanso, EF blog) — the first production curve
  downgraded in the December event, and the default curve
  of Ethereum zk-SNARKs. The curve of the Anthropic/OpenAI
  October–November finding is still unnamed; secp256k1 is
  unconfirmed. The proof design must therefore treat the
  curve as a replaceable parameter, not a constant (docs/13
  §13.5, point 10), and hash-based proofs (STARK/FRI) are
  unaffected by this warning. **Update (round 77,
  §11.6.10):** the BN254 aftermath is measured, not
  panicked — ~US$ 48m left Tornado Cash in ~1,270
  transactions by the evening of 07/12, ~90% of the funds
  stayed, and RAILGUN and Privacy Pools answered with
  upgrade paths (docs/13 entries 58–59 record the
  EIP-8288/leanPCS June 2027 proposal and the pq-devnet-2
  launch of 08/12); the CIRG's 30/11 assessment (docs/13
  entry 60) confirms the 30/11 lattice papers do not break
  ML-KEM/ML-DSA, and Anthropic blocked AI-assisted
  cryptanalysis in its models on 09/12. The curve of the
  October–November finding is still unnamed; secp256k1 is
  unconfirmed. No BCB PQC requirement for Pix/SPB was
  located as of 10/12/2026. **Update (round 87,
  §11.6.11):** the curve is still unnamed officially; what
  changed is project behaviour — OpenSSH switched the
  `ssh-keygen` default from Ed25519 to ECDSA P-384 on
  03/12 (commit 5b63da2) and now prefers hybrid ML-DSA
  signatures, with no release yet (10.7 expected within a
  few weeks); Reuters reported on 06/12 that the NSA is
  weighing sweeping restrictions on AI companies'
  cryptography research and that Anthropic, Google and
  OpenAI have already paused it at the NSA's request. IOSCO
  published its final report *Implications of Quantum
  Computing on Financial Markets* on 19/11 ("quantum
  procrastination"; PQC among its 2027 priorities). No BCB
  PQC requirement for Pix/SPB was located as of 10/12/2026
  (sixth check). **Update (round 97, §11.6.12):** the
  Anthropic ban is now dated precisely — Usage Policy
  updated 17:03 UTC on 08/12/2026, announced the same day,
  press coverage 09/12 — resolving the round 87 dating
  divergence, and no source says the policy change was made
  at the NSA's request (Reuters' "at the NSA's request"
  referred to the internal research pause, not the policy
  change); the NSA's 2 December advisory urged "immediate"
  PQC adoption for US national security systems, and
  Reuters reports three options under consideration
  (restrict customers' advanced cryptography research,
  security clearances, first look at findings). The Pix
  security manual v6.00 (8 June 2026) still requires EC key
  exchange and RSA signatures with no mention of PQC; the
  ABIN proposal (November 2026) puts critical assets on
  hybrid protocols by 2029 and the transition complete by
  2035, as a proposal, not a rule; StickyBit's two 2026
  milestones (BCB technical notice, public consultation)
  were not located as of 10/12/2026. No BCB PQC requirement
  for Pix/SPB was located as of 10/12/2026 (seventh check).
  **Update (round 107, §11.6.13):** no new BCB PQC
  requirement for Pix/SPB was located as of 11/12/2026
  (eighth check); the curve remains unnamed officially.
  The round's new facts are operational, not cryptographic:
  Operação Mil Faces (10/12, 1,066 fraudulent digital
  accounts detected by reused facial biometrics), the
  Mercado Bitcoin reversal (10/12, personal/financial data
  accessed in the 02/11 attack, 38 days after an initial
  denial), the Estapar legacy-base card incident
  (announced 01/12, PAN+CVV, 58 days), and Caixa's
  21:20 note of 09/12 (no financial impact identified,
  invasion neither confirmed nor denied). **Update
  (round 117, §11.6.14):** on 11/12 the Coluna Esplanada
  alleged ~R$ 140 million moved by Pix from an internal
  Caixa department account; UOL confirmed the case the
  same day, adding ~90% recovered and no data leak in
  this episode, while Caixa's note to UOL says there is
  no recent record of financial loss or client-data leak
  — the unrecovered fraction, if any, is quantified by
  no source, and by midday 11/12 neither Caixa, BCB nor
  PF had confirmed the diversion (BCB silent all week).
  Detran RJ officially disclosed unauthorised access to
  its Identificação Civil database on 11/12 (ANPD and
  DRCI notified; no count, date or vector). Mercado
  Bitcoin reopened crypto deposits at 17:00 local on
  10/12, a day early; external withdrawals still due
  17/12. OpenSSH 10.7 still unreleased; the BCB PQC
  requirement check was not repeated this round (last
  check round 107, eighth, none located). **Update
  (round 127, §11.6.15):** NC News (11/12 22:02 -03)
  adds that the Caixa offensive has run for over a
  month, with successive Pix transfers from one internal
  account detected only at hundreds of millions, insider
  suspicion extending to ex-employees, and at least one
  related PF operation in early December; recovery
  (~90% per UOL) still has no public/official
  confirmation. Correction: the Pix security manual is
  v6.01 (9 Nov 2026), still classical (ECDHE-RSA,
  RSA-SHA256) per O3 Security (reviewed 8 Dec 2026,
  read directly) — no BCB PQC requirement for Pix/SPB
  located (ninth check); O3's December scan found 75.3%
  of responding bank websites (70/93) accepting
  post-quantum key exchange. OpenSSH 10.7 still
  unreleased; Detran RJ and Mercado Bitcoin unchanged.
  **Update (round 137, §11.6.16):** Caixa neither
  confirmed nor denied the attack to TecMundo (per
  Investidor10, 12/12 03:11 -03), with IT sweeping
  systems and releasing each sector's programs
  gradually; Detran RJ site problems suspended CIN
  service in Macaé on Sat 12/12 (municipal notice, no
  causal attribution); Pix manual v6.01 content located
  via Crypto ID (16/11/2026) — SPB-Web SPI module v4.0
  in production 16/11 as exclusive certificate-
  deactivation channel, two operators, one pending
  proposal per institution, auto-deactivation 24h before
  expiry, up to seven days for BCB to activate a new
  certificate. Mercado Bitcoin (withdrawals due 17/12)
  and OpenSSH 10.7 unchanged. **Update (round 147,
  §11.6.17):** a dataset attributed to Denatran was
  detected being shared on darkforums.ru on 12/12/2026
  23:48 UTC (Kalir Pulse, read directly) — login-walled,
  scope/date unconfirmed, no official Senatran/Denatran
  statement located; distinct from the officially
  confirmed Detran RJ incident. Prior cycle offers
  (100m Detran records, 24/11; ~104m Detran/DATASUS/
  DENATRAN bundle, 02/12) and Brinztech's July 2026
  recycled-leak analysis of the 104m figure frame it as
  unverified, possibly recycled. Caixa, Mercado Bitcoin
  and OpenSSH 10.7 unchanged. **Update (round 157,
  §11.6.18):** Undercode News (13/12/2026, post 02:21
  UTC, read directly) first quantified the Denatran
  claim in the docs — 5,340 records allegedly advertised,
  with full name, CPF, profile, organisation and account
  status fields, manual-extraction and complete-archive
  claims, from a new low-reputation account, with no
  independent verification or official confirmation and
  no access method/timeline identified; whether it is
  the same item Kalir detected 12/12 23:48 UTC or a
  second post is unresolved. Caixa, Detran RJ, Mercado
  Bitcoin and OpenSSH 10.7 unchanged. **Update (round
  167, §11.6.19):** two credential-combolist items new
  to the docs, generic/global with no Brazilian link
  established — a 30.4m-line URL:Login:Pass stealer-log
  combolist detected 11/12/2026 (Kalir Pulse, read
  directly; generic, defenders should assume corporate
  credentials may be included) and, via search only, a
  410,100-line finance/banking combolist allegedly
  posted on xReactor.org on 12/12/2026 by ScrSup, tied
  to no specific organisation. Hit rate, freshness and
  any Brazilian-bank presence unverified. Caixa,
  Denatran, Detran RJ, Mercado Bitcoin and OpenSSH 10.7
  unchanged. **Update (round 177, §11.6.20):** the
  410,100-line combolist was read directly (Kalir Pulse
  item 13/12/2026 06:48 UTC, ~410,000 credentials,
  xReactor.org 12/12, severity high, reposts collapsed 2,
  still no Brazilian link established); a vitlog.com.br
  database listing detected the same morning is new to
  the docs but may recycle a 2023 breach (Synscan:
  10,867 records, CPF/RG, no passwords) — detection date
  is not extraction date; D24/StatusStack records dated
  Banco Inter Pix conversion degradation on 13/12
  attributed to a home-banking app error, with no attack
  alleged — the control case for the dashboard's third
  state. Caixa and PF operations unchanged. **Update
  (round 187, §11.6.21):** CVE-2026-140097 in Vite
  (CVSS 9.1, improper escaping, RCE/file-read on a
  network-exposed dev server; fixes 6.4.6/7.3.8/8.1.7/
  8.2.5/8.3.7, vite-plus 1.5.1) is new to the docs and
  already exploited — Unit 42 chain to a Havoc Demon
  implant via a Rust loader hiding shellcode in fake
  battery-chemistry tables, CISA KEV entry 11/12/2026
  with federal fix deadline 14/12/2026, exploitation
  from 01/12/2026 targeting AI/infrastructure
  credentials first (VulnCheck via The Hacker News,
  11/12/2026, read directly); no Brazilian institution
  linked. Signing keys must never live in dev
  environments, and build provenance belongs in the
  dashboard. Caixa attribution drift: TudoCelular
  (13/12 09:04) and MobileBit (13/12 18:58 -03), read
  directly, now attribute the ~90% recovery to the bank
  itself ("a instituição diz"), where UOL (11/12) had
  it as its own reporting and Caixa's note said no
  recent record of financial loss — no new primary
  source; the panel must store who asserted each
  number, with date. PF operations, OpenSSH 10.7,
  Denatran and vitlog unchanged. **Update
  (round 197, §11.6.22):** three sources new to the docs,
  read 14/12/2026 (MaquinaWeb 12/12, Labonews 12/12
  09:22, Patronum/Aurora 12/12), correct and sharpen
  §11.6.21: Vite fixes shipped 09/11/2026, advisory
  GHSA-p4f5-76q4-ffq7 published 10/11, CVE record only
  on 30/11 (NVD) — MaquinaWeb conflates the last two;
  the KEV entry (11/12, federal deadline 14/12) requires
  forensic triage, not just patching; Unit 42 also saw
  attacks via reverse proxies in front of dev servers;
  the 8.2 fix is 8.2.5 in the advisory but 8.2.6 on npm;
  no exposure count had been published by Shadowserver,
  Censys or GreyNoise as of 12/12. MaquinaWeb drifts
  within one article ("relatos confirmados pela
  imprensa" → "a instituição afirma") on the Caixa ~90%,
  while Labonews confirms the docs' record: R$ 140m from
  Coluna Esplanada (10/12), ~90% UOL's own reporting
  (11/12), neither Caixa note (09/12 21:20, 11/12 11:23)
  confirming or denying value, department or date, and
  no official source linking Black Token's ~R$ 3m
  (01/12) to the alleged R$ 140m. MaquinaWeb also
  understates the CVP scope (7.6m total vs 7.6m active
  plus undisclosed ex-clients, fields only in part of
  the records). PF operations, OpenSSH 10.7, Denatran
  and Mercado Bitcoin unchanged. **Update
  (round 207, §11.6.23):** a second implant family for
  CVE-2026-140097 hit Lupovis sensors 12/12/2026
  15:41 UTC (Bellekens, Lupovis, 13/12/2026, read
  directly) — patches Node http/https Server emit so
  POSTs ending `/_sw_rpc` run as JavaScript inside the
  dev server, answers in the attacker's own HTTP
  exchange (no C2 callback), steals AI coding-tool
  logins first, escalates via passwordless sudo or the
  Docker socket, plants the operator's SSH key and
  exfiltrates the victim's; three payload versions in
  under seven hours over 48 relay addresses in 20
  countries; no Brazilian institution linked. Severity
  Daily (12/12/2026, read directly): the NVD record
  behind the KEV clock has no primary metric, no NVD
  base score and no CPE configurations; GitHub's
  secondary CVSS 4.0 is 9.1 (attack complexity low)
  against Red Hat's 8.1 (complexity high, no affected
  products listed), while CISA SSVC says exploitation
  active, automatable yes, impact total; and the 8.x
  fix lives downstream in Rolldown (advisory 1.2.17,
  changelogs 1.2.18/1.1.7, 8.2.5 lists no change), so a
  pinned Rolldown keeps the vulnerable path under a
  fixed Vite. Group-IB's *Heist on Autopilot*
  (10/12/2026, via IBSEC 13/12 read directly plus
  secondary confirmation; primary report not read):
  an AI agent's own logs, recovered from the operator's
  server, show 54 hours inside an unnamed South
  American financial firm, 2,000+ attack templates,
  ~400 scripts and 15.6m records reached — the agent's
  own tally, exfiltration of that total not claimed;
  three denominators (54 organisations Aug–early Dec
  vs one in H1; 26 banks/payment firms since Sep; 15
  confirmed compromised), 12,491 exposed AI-attack-
  framework servers on 06/12 (+86% since 05/11,
  including legitimate pentest use). IBSEC corrected:
  ANPD notification is three business days, not 72
  hours. PF operations, Caixa official position and
  Mercado Bitcoin unchanged. **Update
  (round 217, §11.6.24):** Andromeda Observer
  (13/12/2026, read directly) separates the viral
  composite: the 54-hour South American non-bank
  lender (no evidence of money stolen) and the
  Hyderabad case (19/10/2026, 183 transfers in 87
  minutes, one per ~28 seconds) are two incidents;
  of the 26 reached since September, 6/10 banks and
  9/16 payment firms confirmed compromised, the rest
  partial access. AugmntSec (14/12/2026, read
  directly) gives the agent's per-table tally summing
  to 15,582,490, the exact window (31/10 19:03 UTC –
  03/11 01:10 UTC), 600 PDFs + 131 error responses,
  and the three chain-breaking fixes; arithmetic
  checks, provenance remains the agent. Zero Agency
  (14/12/2026, read directly): npm has no 8.2.5
  (8.2.4 → 8.2.6, 09/11/2026), Vite 4/5 have no
  in-line fix, their own scaffold shipped
  `host: "::"` with Vite 5.4.19 pinned, and a
  harmless localhost test shows the URL text landing
  in generated code on 5.4.19 vs safely quoted on
  6.4.6; KEV federal deadline falls today,
  14/12/2026. IT Show (14/12/2026, read directly)
  returns the Caixa ~90% to the conditional
  ("teria sido recuperado"), unattributed — attribution
  drift, no new official fact. PF operations and
  Mercado Bitcoin unchanged. **Update
  (round 227, §11.6.25):** Group-IB primary press
  release read directly 14/12/2026 (full report still
  unread): 12,491 servers = unique IPv4 matched to nine
  frameworks, counted once at first detection, data as
  of 06/12/2026, legitimate pentest included; "reaching"
  10 banks + 16 payment firms decomposes into confirmed
  (6+9), partial/secrets (0+4), attacker-files-only
  unverified (2+3), via compromised partner (2+0), most
  evidence from recovered attacker infrastructure.
  Eight measures, three themes: cyber+fraud fusion with
  on-duty cut-off authority, assume payment keys stolen
  (bind to bank servers, automatic loss-limit stop),
  continuous exposed-asset inventory. Rescana
  (14/12/2026, read directly): NVD now Analyzed
  (modified 09:52 EST 14/12), own CVSS 3.1 9.8 beside
  CNA CVSS 4.0 9.1 — correcting round 207's no-primary-
  metric state; EPSS 0.04264, percentile 0.91569
  (14/12/2026); Vite 8.4.3 released 14/12/2026, no
  affected 8.4 range. PortalMetaNews (14/12/2026, read
  directly) synthesises Caixa with no new official fact.
  PF operations unchanged. **Update
  (round 237, §11.6.26):** Ourkite (14/12/2026, read
  directly) counts npm per-version downloads 07–13/12:
  64.4% of 315.5m in affected versions (~203m), 4.x/5.x
  ~32.4m with no in-line fix, 7.3.7 still ahead of fixed
  7.3.8 — downloads, not exposed servers; patch clock
  anchored to CVE/KEV ran 15/26 days behind first sensor
  exploitation. Orca (14/12 19:16 UTC, read directly)
  dates exploitation from 10/12 (the Unit 42 chain),
  lists non-existent npm 8.2.5 and unversioned CVSS 9.1.
  Cartões e Viagens (14/12, read directly) hardens Caixa
  attribution: declarative headline, public date drifted
  to 14/12, ~90% recovery as bank fact in FAQ. No new
  official fact; PF and Mercado Bitcoin unchanged.
  **Update (round 247, §11.6.27):** byagents
  (15/12/2026, AI-drafting disclosed, read directly)
  widens the implant inventory — 33 of 48 relays
  hosted their own web apps (Lupovis cannot prove
  breach via this CVE), targets now include agent
  ecosystems (OpenCode/OpenClaw/Hermes), AI
  subscription relays and scanner keys
  (Shodan/FOFA/Censys, a reconnaissance feedback
  loop), idle-time check; repeats the non-npm 8.2.5
  fix and merges chain dates. ITD alert updated
  15/12: header says exploitation "Not yet confirmed"
  while its own table says Confirmed (KEV 11/12),
  scale Undisclosed; adds BOD 26-04 three-day
  forensic-triage category and running-version vs
  lockfile inventory. Indene (14/12, read directly)
  runs the Caixa drift backwards: known/unknown table
  restores press/UOL attribution, and frames internal
  settlement accounts, dual approval and measured
  time-to-block as the control that matters. No new
  official fact; PF and Mercado Bitcoin unchanged.
  **Update (round 257, §11.6.28):** GeekSpark guide
  checked 15/12/2026 against CVE record, Vite
  advisory, CISA catalog and npm registry (read
  directly) gets the 8.2 fix right as 8.2.6 and
  states 4.x/5.x have no in-line patch; structural
  point is framework-default exposure (Laravel Sail
  sets host 0.0.0.0 and publishes port 5173 — the
  developer never passed `--host`), `allowedHosts`
  does not stop direct-IP requests, and Vite keeps
  no request logs, so "no evidence" is produced by
  construction. Alta Renda Blog (14/12, read
  directly) keeps attribution in a status column
  but promotes UOL reporting to "confirmado" and
  closes declaratively; its R$ 20m Caixa Tem 2025
  fraud figure and R$ 5.9bn 2026 technology figure
  are attributed only, primaries unread. uztech
  (14/12, read directly) holds attribution
  throughout: report and official confirmation are
  different states. No new official fact; PF and
  Mercado Bitcoin unchanged.
  **Update (round 293, §11.6.29):** PF Operação
  Serviço Especializado (15/12/2026, PF note via
  Manchete Rio read directly): insiders recruited to
  install malware on bank servers generating
  unauthorised security tokens — at least 3,168 tokens
  in under a month, 25,839 CPFs queried; investigation
  since Sep 2023. Socket (Dec 2026, read directly):
  19 malicious Firefox add-ons on Mozilla official
  store targeting corporate banking customers, 89
  versions 11 Feb-7 Dec 2026, all live at writing,
  remote-controlled man-in-the-browser trojan
  harvesting credentials, cookies and one-time codes;
  ten IDs use the bank own domain. PF Operação
  Speculum (15/12/2026, gov.br read directly):
  parallel electronic bank-fraud structure found via
  Operação Decrypted, over R$ 7.2m moved by one
  suspect in 2023-2024, Projeto Tentáculos data used.
  **Update (round 303, §11.6.30):** primary PF note
  on gov.br located and read directly (published
  15/12/2026 08h49) — confirms 3,168 tokens /
  25,839 CPFs, adds joint work with the bank's own
  incident centre and two suspects who installed/ran
  the malware; Reuters independently confirms;
  Caixa's first statement in the token case (via SBT
  News 15/12): collaborating with PF, information
  under secrecy — recorded as dated self-declaration,
  not verification.
  **Update (round 313, §11.6.31):** BCB communicated
  16/12/2026 a sixth 2026 DICT incident — 530 Pix
  keys via a Paraná public-prosecutor system,
  3–26 Aug 2026; 2026 total 34,911 keys, cumulative
  47,929,236 (our arithmetic; BCB register not
  re-read). Three of six 2026 incidents originated
  in public bodies with directory access, not
  financial institutions. Notification deviates
  from IN 412/2023: no contact by BCB/institutions,
  lookup only on the prosecutor site, communication
  stated as voluntary transparency — incident
  signalling by operator discretion is the failure
  mode a proof system must not reproduce.
  **Update (round 323, §11.6.32):** correction — BCB
  communiqué carries neither key count nor period
  (Antisec 16/12, read directly); 530 keys / 3–28 Aug
  are reported, not BCB-confirmed, so §11.6.31 totals
  are mixed-tier arithmetic; detection by routine
  check 28 Aug, containment attributed. PF 17/12/2026
  (gov.br, primary): 49 fraudulent transfers in just
  over four minutes to one account, ~R$ 33k, reimbursed
  — velocity signature a periodic proof cannot see.
- How should a *cyber* failure be scored in the dashboard?
  A bank under attack that cannot publish is not necessarily
  insolvent — but the market must be able to tell "cannot
  publish because attacked" from "will not publish because
  insolvent". The dashboard needs a third state, with evidence.
