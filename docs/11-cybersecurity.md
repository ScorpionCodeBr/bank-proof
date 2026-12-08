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

| Threat | Solvency effect | BankProof countermeasure |
|---|---|---|
| Ransomware encrypts the core banking system | Bank cannot prove anything; deposits frozen; run risk | Proof objects are published *before* the attack from an append-only, hash-chained log held outside the core system; the last good snapshot is public and timestamped |
| Attacker alters the general ledger | False solvency: assets inflated, liabilities hidden | Hash-chained snapshots + custodian/central-bank reconciliation: a rewritten ledger breaks the chain and disagrees with independent sources |
| Attacker steals the bank's signing key | Fake proof objects published | Key rotation, multi-signature publication (bank + auditor), public key transparency log; a proof signed with a revoked key is invalid |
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
5. **Key management:** multi-signature publication, key
   rotation with a published schedule, revocation list.
6. **Incident response:** a compromised proof is *revoked in
   public*, with the reason, within hours — not quietly replaced.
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
  1–6 dez): 1,69 bilhão; **novo recorde diário em 04/12/2026:
  330.506.576 Pix (R$ 188,2 bi)**, superando os 319.678.792 de
  06/11/2026 — ver §10.15 do
  `docs/10-pix-and-money-aggregates-brazil.md`. Quarta
  verificação (08/12/2026): série diária idêntica, sem dia
  novo; nenhuma interrupção nova — ver §10.18 do mesmo
  documento.
- Tíquete médio em dez/2025: **R$ 443,29**; metade das
  transações abaixo de R$ 36; 90% abaixo de R$ 400; 99% abaixo
  de R$ 3.900 — o SPI é um sistema de varejo.
- Dias de pico em 2025: 05/dez (313,34 mi), 28/nov (297,39 mi),
  19/dez (296,02 mi). Dias de pico em 2026 (até 06/12):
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
(2026-12-07); o log do round lista cada fonte checada. Regra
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
**seis instituições** no Banco Central, em menos
de três horas. A Polícia Civil de São Paulo (Deic) estimou
o desvio da **BMP** — a maior vítima — em **R$ 541
milhões** (G1, 4 de julho de 2025; UOL, 4 de dezembro de
2026); a imprensa, nos primeiros dias, falou em um total
próximo de **R$ 800 milhões** (algumas manchetes, ~R$ 1
bilhão — **não verificado**). Cerca de R$ 270 milhões foram
bloqueados numa das contas receptoras. Parte do dinheiro
foi convertida em criptoativos (bitcoin, ether, USDT) via
balcões OTC latino-americanos — o investigador ZachXBT
estimou US$ 30–40 milhões. O Banco Central determinou o
desligamento da C&M em 2 de julho e liberou a retomada
dois dias depois, sob monitoramento; afirmou que nenhum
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
parte do valor foi recuperada. A perícia preliminar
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
de busca e apreensão em São Paulo e no Paraná.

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
dados pessoais do Pix e comunica cada caso. O que vaza são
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
| jan–fev/2024 | instituição não identificada nas fontes checadas | 46.093 |
| 24–25/set/2024 | Caixa Econômica Federal | 644 |
| 2024 | 99Pay Instituição de Pagamento | ~39.000 |
| mar/2025 | QI Sociedade de Crédito Direto | 25.349 |
| jul/2025 | Conselho Nacional de Justiça (Sisbajud) | 46.893.242 |
| 2026 | Agibank | >5.000 |
| nov/2025 | Secretaria do Tesouro Nacional | ~4.000 |

- O caso do **CNJ (julho de 2025)** domina a série: dados
  cadastrais vinculados a **46.893.242 chaves de 11.003.398
  pessoas** foram acessados indevidamente via Sisbajud
  (Sistema de Busca de Ativos do Poder Judiciário, que
  conecta juízes ao BCB), conforme esclarecimento do BCB em
  24 de julho de 2025 (Agência Brasil). É o maior incidente
  da série — e não envolveu um banco, e sim um sistema do
  Poder Judiciário com acesso ao DICT.
- O caso do **Tesouro Nacional** (acesso identificado em 4
  de novembro de 2025): ~30 mil cadastros e ~4 mil chaves
  Pix de beneficiários de pagamentos do governo federal; o
  órgão comunicou à ANPD e ao CTIR Gov. Segundo a mesma
  cobertura, o BCB divulgou cinco incidentes de segurança
  com dados de chaves Pix em 2026, somando 34.381 registros
  potencialmente expostos.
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

### 11.6.4 Investigação em curso (dezembro de 2026)

Em **1º de dezembro de 2026**, a Polícia Federal deflagrou
operação para investigar suspeitas de ataques cibernéticos
contra **Caixa Econômica Federal, Itaú Unibanco, Bradesco
e Banco BV**: um investigado de São Paulo foi alvo de
mandado de prisão temporária, por suspeita de participação
em ofensivas que teriam comprometido mecanismos de
autenticação e permitido transações fraudulentas. A hipótese
investigada é de uma mesma estrutura criminosa, com
ferramentas de automação e infraestrutura mantida no
exterior; as apurações teriam começado após comunicações
das próprias instituições, que identificaram acessos não
autorizados e movimentações suspeitas sucessivas. Até a
manhã da operação, não havia dimensão pública das perdas
por banco, do número de clientes afetados, nem confirmação
independente de interrupções generalizadas de serviços
(Gazeta Mercantil, 1º de dezembro de 2026). Registra-se
como **investigação em curso, não como fato estabelecido**
— e os bancos figuram aqui como alvos de ataque, não
como rés.

### 11.6.5 O que isso implica para o BankProof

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

## 11.7 Open questions

- Should the proof object's hash chain be anchored in a public
  ledger (e.g. periodic anchoring) to make silent rewriting
  detectable even by a colluding bank + auditor? (Roadmap:
  beyond v1.0, optional.)
- Post-quantum signatures for proof objects: the proof must
  remain verifiable for decades; ML-DSA / SLH-DSA migration
  should be planned now, not after a break.
- How should a *cyber* failure be scored in the dashboard?
  A bank under attack that cannot publish is not necessarily
  insolvent — but the market must be able to tell "cannot
  publish because attacked" from "will not publish because
  insolvent". The dashboard needs a third state, with evidence.
