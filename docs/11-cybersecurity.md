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
10m55s** — ela explica os índices de set–out/2026 (~99,991%).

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
  1–8 dez): 2,25 bilhões, R$ 1,04 tri; **novo recorde diário em 04/12/2026:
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
  transações; +R$ 6,91 mil); nenhuma interrupção nova;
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
  — ver §10.31 do mesmo documento.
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
| jan–fev/2024 | Fidúcia Sociedade de Crédito ao Microempreendedor e à Empresa de Pequeno Porte | 46.093 |
| 24–25/set/2024 | Caixa Econômica Federal | 644 |
| set/2024 | Qesh Instituição de Pagamento | 53.383 |
| 2024 | 99Pay Instituição de Pagamento | ~39.000 |
| mar/2025 | QI Sociedade de Crédito Direto | 25.349 |
| jul/2025 | Conselho Nacional de Justiça (Sisbajud) | 46.893.242 |
| fev/2026 | Agibank | 5.290 |
| abr/2026 | Polícia Civil do Maranhão | 828 |
| 2026 | Pefisa S.A. (braço financeiro das Lojas Pernambucanas) | 28.203 |
| nov/2026 | Secretaria do Tesouro Nacional | ~4.000 |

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
  podem referir-se aos mesmos titulares. Segundo a cobertura
  usada no round 09, o BCB divulgou cinco incidentes de
  segurança com dados de chaves Pix em 2026, somando 34.381
  registros potencialmente expostos — número que **não
  reconcilia** com as linhas desta tabela, e que contradiz
  ainda uma contagem secundária de 12 incidentes com chaves
  Pix só em 2026, o 17º desde o lançamento do sistema
  (Substack Yaso). **Tentativa de reconciliação (round
  57):** Agibank 5.290 + Pefisa 28.203 = 33.493, o que
  corresponde ao "mais de 33,5 mil chaves em 2026" do
  ITShow (março de 2026); somando a Polícia Civil do
  Maranhão (828) chega-se a 34.321 — perto dos 34.381 do
  round 09, mas com uma diferença de 60 chaves por
  explicar. Quanto às contagens: o ITShow diz que a Pefisa
  foi o 3º incidente de 2026 e o 23º desde o lançamento
  (em março); o Yaso diz 12º em 2026 e 17º desde o
  lançamento (em finais de novembro). Os números de 2026
  são compatíveis ao longo do tempo (3 em março → 12 em
  novembro), mas os números "desde o lançamento" (23 vs
  17) contradizem-se sob qualquer regra única de contagem
  — uma das duas compilações conta de forma diferente, e
  não se sabe qual. **A contagem corrente de 2026 continua
  em aberto**: o round 57 tentou uma terceira vez localizar
  a página de registo do BCB (buscas em 09/12/2026) e não
  a encontrou — a reconciliação directa com o registo do
  BCB fica para uma ronda futura.
- Total acumulado: cerca de **47,9 milhões de chaves**
  expostas desde o lançamento do Pix (compilação secundária
  a partir dos comunicados do BCB) — 46,9 milhões só no
  caso CNJ. Até fevereiro de 2024, antes do CNJ, o total
  acumulado era de 760.401 chaves (compilação secundária,
  Tecflow, março de 2024).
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
produção. Modelos de IA já apareciam em pesquisa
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
  located as of 10/12/2026.
- How should a *cyber* failure be scored in the dashboard?
  A bank under attack that cannot publish is not necessarily
  insolvent — but the market must be able to tell "cannot
  publish because attacked" from "will not publish because
  insolvent". The dashboard needs a third state, with evidence.
