# 10 — Pix and the money aggregates in Brazil: stock, flow, and what a proof adds

## 10.1 The correction first: Pix is the rail, not the currency

Pix is not a currency, and the Banco Central do Brasil (BCB)
does not "issue Pix money". Pix is an instant-payment
*arrangement* operated by the BCB: a payer instructs a transfer,
the payer's bank debits a demand deposit, the payee's bank
credits a demand deposit, and the banks settle between
themselves in central-bank reserves through the SPI (Sistema de
Pagamentos Instantâneos), in real time, 24/7.

That correction is not a pedantic footnote — it is the whole
point of this chapter. There are two different things, and
Brazil confuses them at its peril:

- **Flow** — how much money *moves*, and how fast. Pix is the
  flow champion.
- **Stock** — how much money *exists*, and who created it.
  That is M1, M2, M3, M4 — and BankProof's subject.

A country can have a perfect payment rail and still not know,
in real time, how much money its banks have created. BankProof
is the stock-side complement to Pix's flow-side achievement.

## 10.2 Pix in numbers (BCB, official)

Source: **Banco Central do Brasil (2026), *Relatório de Gestão
do Pix 2023–2025*, August 2026** — the BCB calls Pix
"essential public digital infrastructure for the proper
functioning of the economy" ("Infraestrutura Pública Digital
essencial para o bom funcionamento da economia").

| Indicator (2025) | Value |
|---|---|
| Transactions | ~79.8 billion (+25.7% vs 2024) |
| Value moved | over R$ 35 trillion (+33.8% vs 2024; ~3× Brazil's 2024 GDP) |
| Individual users | 148 million — ~86% of the adult population |
| Companies using Pix | 12.8 million (~51% of active companies) |
| Pix keys registered | over 920 million |
| Participating institutions | 926 |
| Record day (5 Dec 2025) | ~313.3 million transactions in one day |
| Record value day (19 Dec 2025) | over R$ 193.4 billion in one day |

Pix launched 16 November 2020. By the first quarter of 2022 it
was already the most-used electronic payment method in Brazil,
ahead of debit and credit cards (Febraban / BCB data). In 2020,
85% of Pix transactions were person-to-person; by 2025,
person-to-business was 43% — Pix had become retail
infrastructure, not just a way to split a bill.

In the second half of 2025, Pix was 54.7% of all payment
transactions in Brazil (BCB, Estatísticas de Pagamentos de
Varejo).

**Update — six years, 16 November 2026 (BCB note):** 154
million individual users (89% of adults) and 14 million
active companies in October 2026; over 1 billion keys
registered during 2026; 76 billion transactions in
January–October 2026 (+17.6% year-on-year); person-to-business
at 45% of transactions in October 2026. New daily record:
**4 December 2026 — 330.5 million transactions, R$ 188.2
billion** (BCB announcement, 7 December 2026; confirmed in
the SPI daily series — see §10.15). The value record remains
19 December 2025 (over R$ 193.4 billion).

## 10.3 M1, M2, M3, M4 — the stock of money (BCB definitions)

Source: **Banco Central do Brasil, Estatísticas Monetárias** —
Sistema Gerenciador de Séries Temporais (SGS) and Portal de
Dados Abertos. In Brazil the aggregates are defined by
*issuing system*, not strictly by decreasing liquidity:

| Aggregate | Composition (BCB) |
|---|---|
| **Monetary base (restricted)** | Paper money in circulation + bank reserves at the BCB. The BCB's monetary liability — "primary issuance". |
| **M1** | Paper money in the hands of the public + **demand deposits** in commercial banks. The money available for immediate use — the money Pix moves. |
| **M2** | M1 + special remunerated deposits + savings deposits + time deposits and securities issued by deposit-taking institutions (e.g. CDBs). |
| **M3** | M2 + fixed-income fund shares + repo operations registered in Selic. |
| **M4** | M3 + highly liquid public securities. |

**Monetary multiplier:** `K = M1 / restricted monetary base` —
how much M1 the banking system sustains on each unit of base
money. The multiplier is the *measurement* of the
fractional-reserve / credit-creation process in aggregate.

## 10.4 The unfolding (desdobramento): who creates what

1. **The BCB creates base money** — paper money and reserves.
   Only the BCB can do this. This is M0, the restricted base.
2. **Commercial banks create deposit money** — when a bank
   makes a loan, it creates a matching demand deposit
   (McLeay, Radia & Thomas, 2014; Werner, 2014 — see
   `docs/09-theoretical-foundations.md` §9.1). That deposit
   *is* M1. It did not exist before the loan, and it was not
   transferred from another depositor.
3. **The multiplier is the ratio between them.** If M1 is,
   say, 4× the base, then roughly three-quarters of the money
   Brazilians use every day was created by banks, not by the
   BCB. That is normal, lawful, and the reason the proof
   matters: the majority of the money supply is a sum of banks'
   liabilities, and today that sum is published monthly, in
   aggregate, with a lag — not proven daily, bank by bank.

Pix makes the unfolding *visible in flow* and *invisible in
stock*: every Pix payment is a movement of M1, settled in base
money between banks, but the Pix statistics count transactions
and values, not the stock of deposits behind them. A Pix
payment of R$ 100 moves R$ 100 of M1; it does not tell you
whether the paying bank's total deposits are R$ 1 billion or
R$ 1 trillion, or whether those deposits are covered by assets.

## 10.5 What BankProof adds to Pix — and to the real

1. **From flow to stock, daily.** Each participating bank
   publishes a daily proof object: total demand deposits
   (the Pix-movable stock), proven by a Merkle sum tree, with
   CET1, leverage, LCR and NSFR alongside. The BCB already
   publishes M1 monthly; BankProof would let anyone see the
   bank-by-bank components that add up to it, every day.
2. **Reconciliation of Pix flows against stocks.** Aggregate
   Pix outflows from a bank over a day must be consistent with
   the change in its proven deposit stock plus its reserve
   movements in the SPI. A bank whose Pix outflows persistently
   exceed what its proven stock can explain is a bank to look
   at — before it fails, not after.
3. **Legitimacy for Pix, and for the real.** Pix's legitimacy
   today rests on the BCB's word and on its working. A public,
   verifiable stock behind the flow would rest it on arithmetic
   as well: anyone could check that the deposits Pix moves
   exist, are covered, and are not double-counted. That is
   what "knowing M1, M2, … daily" means in practice —
   not a new currency, but a *proven* one.
4. **A Brazilian pilot is the natural first pilot.** No other
   country has a central-bank instant-payment system with Pix's
   penetration (86% of adults). Brazil is where a daily
   proof of bank liabilities would be most legible to the
   most people, most quickly.

## 10.6 What BankProof does NOT do here

- It does not issue a currency, a stablecoin, or "Pix money".
- It does not replace the BCB's monetary statistics (SGS) —
  it gives them a bank-level, daily, verifiable source.
- It does not publish individual Pix transactions or
  individual depositors. Pix transaction data stays with the
  BCB and the banks; only aggregates and commitments are public.
- It does not change monetary policy. Knowing M1 daily
  does not set the Selic rate; it informs the people who watch
  it.

## 10.7 Research questions for the hourly rounds

- BCB SGS series: current M1, M2, M3, M4 and multiplier K —
  fetch the latest monthly values each round and record them
  with date and series code. Latest snapshot: §10.8 (October 2026,
  released 27 November 2026); full round log in
  `docs/research/2026-12-06-round-02.md`. **Second pass:
  §10.11** (dez/2026 — nenhum dado novo; base do K resolvida:
  razão dos saldos médios mensais; log em
  `docs/research/2026-12-07-round-13.md`).
- Pix fraud / MED (Mecanismo Especial de Devolução) statistics:
  contested transactions per 100k, and what they imply for
  the proof's fraud layer. **Respondido: §10.9** (série mensal
  do BCB, jan/2022–out/2026, coletada em 07/12/2026; log em
  `docs/research/2026-12-07-round-03.md`). **Segunda volta:
  §10.12** (dez/2026 — nenhum mês novo; denominador do "por
  100 mil" resolvido para os 58 meses; revisões da série;
  queda de disponibilidade de out–dez/2025 quantificada em
  ~25 minutos; Manual v7.4 e agenda 2027; log em
  `docs/research/2026-12-07-round-14.md`). **Terceira volta:
  §10.15** (dez/2026 — nenhum mês novo e nenhuma revisão;
  recorde diário de 330,5 mi em 04/12/2026; recuperação do
  MED 2.0 sobe de 9% para 13%; nota dos seis anos do Pix; log
  em `docs/research/2026-12-07-round-23.md`). **Quarta volta:
  §10.18** (dez/2026 — nenhum mês novo e nenhuma revisão pela
  terceira coleta seguida; "9,3% em 2025" reconciliado com a
  apresentação do BCB de 14/10/2025; identidade contabilística
  do MED verificada ao cêntimo; proposta de transparência por
  participante; duas correções à tabela anual; log em
  `docs/research/2026-12-08-round-31.md`). **Quinta volta:
  §10.21** (dez/2026 — nenhum mês novo pela quarta coleta
  seguida idêntica; primeira revisão detectada na série
  diária do SPI; IN BCB 766/767 com vigências por seção e
  TransactionDepth; regras de 01/03/2027; REF de outubro de
  2026: Pix 31,0% do varejo, 99% em até 0,364 s; log em
  `docs/research/2026-12-08-round-41.md`). **Sexta volta:
  §10.24** (dez/2026 — nenhum mês novo, mas a série mensal
  foi revisada em 56 dos 58 meses, 141 campos; série diária
  do SPI sem dia novo e sem revisão; comunicação sobre
  marcações de 01/02/2027 com âncora normativa na Res. BCB
  587; IN BCB 746 e Res. BCB 597 confirmadas por fontes
  secundárias convergentes; checagem cruzada dos "31,7 mi /
  91% negados"; log em
  `docs/research/2026-12-09-round-51.md`). **Sétima volta:
  §10.27** (dez/2026 — nenhum mês novo, mas segunda revisão
  em massa em 9 horas, 186 campos em todos os 58 meses, todos
  para baixo; segunda revisão da série diária do SPI; checagem
  cruzada ecarts e Pardi e Morais; projeção Silverguard de
  ~39 milhões de contestações em 2026; Res. BCB 587 com datas
  precisadas; log em
  `docs/research/2026-12-09-round-61.md`). **Oitava volta:
  §10.31** (dez/2026 — nenhum mês novo e nenhuma terceira
  revisão: a série estabiliza após as duas ondas; quarto
  instantâneo divergente (ouviram.com.br, 20/11/2026);
  consulta sem paginação do Olinda passa a devolver
  HTTP 500 — paginar sempre com `$top`; log em
  `docs/research/2026-12-09-round-71.md`). **Nona volta:
  §10.34** (dez/2026 — nenhum mês novo e nenhuma revisão:
  nona coleta seguida idêntica; série diária sem dia novo
  às 05h36; a consulta sem paginação volta a devolver
  HTTP 200; imprensa secundária sem números novos; FATO
  NOVO: NÃO; log em
  `docs/research/2026-12-10-round-81.md`). **Décima volta:
  §10.37** (dez/2026 — nenhum mês novo, mas terceira revisão
  em massa da série mensal (171 campos, todos para baixo, em
  todos os 58 meses); dia novo 09/12 e terceira revisão da
  série diária do SPI; correcção da unidade do `Total` diário
  (R$ mil, não R$); FATO NOVO: SIM; log em
  `docs/research/2026-12-10-round-91.md`). **Décima primeira
  volta: §10.40** (dez/2026 — nenhum mês novo, mas quarta
  revisão em massa da série mensal (171 campos, todos para
  cima); a série volta exactamente ao instantâneo da ronda 81
  — as ondas oscilam, não são uma limpeza monótona; série
  diária sem dia novo (10/12 ainda não publicado) e sem
  revisão; FATO NOVO: SIM; log em
  `docs/research/2026-12-11-round-101.md`). **Décima
  segunda volta: §10.43** (dez/2026 — nenhum mês novo, mas
  quinta revisão em massa da série mensal (201 campos,
  todos para baixo, abaixo de todos os instantâneos
  anteriores); dia novo 10/12/2026 e revisão de 09/12/2026
  na série diária do SPI; correcção do mês do maior
  movimento das marcações (set/2025, não set/2026); FATO
  NOVO: SIM; log em
  `docs/research/2026-12-11-round-111.md`). **Décima
  terceira volta: §10.46** (dez/2026 — nenhuma revisão: os
  quatro payloads idênticos aos da ronda 111; FATO NOVO:
  NÃO, ronda local excluída de upload; log em
  `docs/research/2026-12-11-round-121.md`). **Décima
  quarta volta: §10.49** (dez/2026 — nenhuma revisão: os
  quatro payloads idênticos aos das rondas 111 e 121; dia
  11/12 do SPI ainda por publicar na manhã de 12/12; FATO
  NOVO: NÃO, ronda local excluída de upload; log em
  `docs/research/2026-12-12-round-131.md`). **Décima
  quinta volta: §10.52** (dez/2026 — dia 11/12/2026 do SPI
  publicado, 300.893.205 Pix, R$ 150,17 bi; 10/12 revisto
  +47.217 Pix; MED imóvel pela quarta coleta; FATO NOVO:
  SIM; log em `docs/research/2026-12-12-round-141.md`).
  **Décima sexta volta: §10.55** (dez/2026 — quatro
  payloads idênticos pela quinta coleta; aktium.com.br
  confirma o MED e traz jan–out 2025→2026: contestados
  +111,7%, aceitas −13,4%; instabilidade de canal na noite
  de 12/12 sem evento do SPI; FATO NOVO: SIM; log em
  `docs/research/2026-12-13-round-151.md`). **Décima
  sétima volta: §10.58** (dez/2026 — dia 12/12/2026 do SPI
  publicado, 265.944.638 Pix, R$ 41,79 bi; 11/12 revisto
  +48.729 Pix; MED imóvel pela sexta coleta; incidente de
  canal D24 Santander na madrugada de 13/12 sem evento do
  SPI; FATO NOVO: SIM; log em
  `docs/research/2026-12-13-round-161.md`). **Décima
  oitava volta: §10.61** (dez/2026 — quatro payloads
  idênticos aos da ronda 161 pela sétima coleta do MED;
  fonte participante nova nos docs (DataRunk, 09/12/2026)
  detalha a agenda de segurança 2027 da 29ª plenária;
  incidentes de canal D24 Itaú em 13/12 sem evento do SPI e
  correcção de fuso dos horários D24; FATO NOVO: SIM; log em
  `docs/research/2026-12-13-round-171.md`). **Décima
  nona volta: §10.64** (dez/2026 — série histórica do MED
  revista para baixo em 28 meses entre as coletas de
  13/12, sem mês novo e sem nota localizada; SPI imóvel;
  FATO NOVO: SIM; log em
  `docs/research/2026-12-13-round-181.md`). **Vigésima
  volta: §10.67** (dez/2026 — o endpoint do MED serve duas
  versões da série ao mesmo tempo: 12 coletas em minutos
  alternaram entre o hash pré-revisão e o revisto, corrigindo
  a leitura do §10.64; SPI imóvel; FATO NOVO: SIM; log em
  `docs/research/2026-12-13-round-191.md`). **Vigésima
  primeira volta: §10.70** (dez/2026 — dupla versão do MED
  persiste ~5h depois, 7/12 pré-revisão e 5/12 revista;
  fonte secundária nova nos docs (PayTribune, 06/12/2026)
  preserva terceira fotografia de out/2026 diferente das
  duas vivas; SPI imóvel; FATO NOVO: SIM; log em
  `docs/research/2026-12-14-round-201.md`). **Vigésima
  segunda volta: §10.73** (dez/2026 — terceira versão
  viva do MED, hash novo em 8/12 coletas ao lado da
  revista; SPI publica 13/12 e revê 12/12 em alta;
  FATO NOVO: SIM; log em
  `docs/research/2026-12-14-round-211.md`). **Vigésima
  terceira volta: §10.76** (dez/2026 — coleta primária
  idêntica à da ronda 211, mesmos dois hashes vivos do
  MED e SPI imóvel; fonte independente nova nos docs
  (creditometro.com.br, 07/12/2026) confirma os
  agregados arredondados, mas o seu "três quartos por
  saldo insuficiente" diverge dos 46,9% da soma
  primária; FATO NOVO: SIM; log em
  `docs/research/2026-12-14-round-221.md`). **Vigésima
  quarta volta: §10.79** (dez/2026 — coleta primária
  outra vez idêntica, mesmos dois hashes vivos agora
  6/6 e SPI imóvel; alegação de falha do SPI na manhã
  de 14/12 só numa fonte staging sem corroboração,
  registada como não verificada; fonte nova nos docs
  (cristianoemidio.adv.br, 05/12/2026) traz a camada
  judicial do MED; FATO NOVO: SIM; log em
  `docs/research/2026-12-14-round-231.md`). **Vigésima
  quinta volta: §10.82** (dez/2026 — MED 12/12 coletas
  num só hash e SPI imóvel; alegação de falha do SPI em
  14/12 segue sem evento oficial ~14h depois; fontes
  novas nos docs: Pardi e Morais 14/12/2026 contrasta
  ~90% relatados num desvio interno com 13,4% do MED e
  propõe % devolvido por instituição, TripleTrad
  21/11/2026 conferida na soma primária; FATO NOVO:
  SIM; log em `docs/research/2026-12-14-round-241.md`).
  **Vigésima sexta volta: §10.85** (dez/2026 — SPI
  publica nov/2026 a 100,00000% (69→70 meses) e a
  janela de interrupções esvazia; MED 12/12 no mesmo
  hash; fontes novas nos docs: advogadossa.com.br
  09/12/2026 (escada pós-negativa) e Pouyam
  11/12/2026 (taxonomia de evidência de pane); FATO
  NOVO: SIM; log em
  `docs/research/2026-12-15-round-251.md`).
- BCB cybersecurity regulation for Pix participants and the
  SPI's availability record (see `docs/11-cybersecurity.md`
  §11.5 — série mensal de disponibilidade fev/2021–out/2026,
  nunca abaixo do mínimo normativo).
- Drex (the BCB's tokenised-real / CBDC pilot): how a
  tokenised real would change the stock/flow picture, and
  whether BankProof's proof object should cover tokenised
  deposits as well. **Respondido: §10.10** (estado do piloto
  em dez/2026, o trilema da privacidade e as implicações
  para o objeto de prova; log em
  `docs/research/2026-12-07-round-04.md`). **Segunda volta:
  §10.13** (dez/2026 — chamamento de 2026 resolvido como
  reciclagem do de 2024; RIG 2025; entrega de gravames sem
  comunicado até 12/11/2026; log em
  `docs/research/2026-12-07-round-15.md`). **Terceira volta:
  §10.16** (dez/2026 — janela do 2º sem/2026 fechada sem
  entrega; página oficial verificada ao vivo em 07/12/2026,
  21h38 -03: fases encerradas, relatório da fase 2 ainda "em
  construção", sem menção a gravames nem a 2026; PL 4.212/2025
  aprovado na CDE em 10/06/2026; piloto DLT da CVM
  formalizado pela Resolução CVM 249; log em
  `docs/research/2026-12-07-round-24.md`). **Quarta volta:
  §10.19** (dez/2026 — página oficial re-verificada ao vivo
  em 08/12/2026, 05h38 -03, inalterada e internamente
  contraditória; PL 3.341/2024 resolvido por cronologia;
  CVM admite as duas primeiras redes de teste do piloto DLT,
  com chave de auditoria; JornalBits lido integralmente;
  log em `docs/research/2026-12-08-round-32.md`). **Quinta
  volta: §10.22** (dez/2026 — página oficial re-verificada
  ao vivo em 08/12/2026, 15h37–15h39 -03: a contradição
  interna desapareceu entre as duas leituras do mesmo dia;
  Inovativos lido integralmente — R$ 10 bi e "50×" seguem
  sem segunda fonte; admissão das redes da ABToken no piloto
  DLT da CVM, sem juízo de mérito; CNJ Provimento 242/2026
  e CNG em produção com calendário publicado; log em
  `docs/research/2026-12-08-round-42.md`). **Sexta volta:
  §10.25** (dez/2026 — página oficial re-verificada ao vivo
  em 09/12/2026, 01h37–01h40 -03, imóvel desde 08/12;
  desligamento ganha cronologia — comunicação aos consórcios
  em 04/11/2025, plataforma desligada em 10/11/2025,
  Galípolo em 12/11/2025; retomada esperada só em 2027, 55
  participantes; ABToken comunica a execução do piloto DLT
  da CVM; IN BCB 766 confirmada por fontes secundárias
  convergentes; log em
  `docs/research/2026-12-09-round-52.md`). **Sétima volta:
  §10.28** (dez/2026 — página oficial re-verificada ao vivo
  em 09/12/2026, 11h37–11h39 -03, imóvel desde 08/12, terceira
  leitura seguida sem alteração; divergência de contagem das
  "Notas à imprensa" resolvida como artefacto de contagem
  (2 itens visíveis, 2 duplicados vazios); data de cabeçalho
  de 19/11/2026 do JornalBits não confirmada — a página não
  exibe data nenhuma; janela do 2º sem/2026 fechou sem entrega
  de gravames; PL 3.341/2024 com registo legislativo completo
  em fontes secundárias (CDE, relatora Bia Kicis, parecer
  21/05/2026, PEC anunciada sem número); admissão da ABToken
  no piloto DLT fixada em dezembro de 2026; API da Câmara
  indisponível pela 5ª vez; log em
  `docs/research/2026-12-09-round-62.md`). **Oitava volta:
  §10.32** (dez/2026 — página oficial re-verificada ao vivo
  em 09/12/2026, 20h37–20h38 -03, imóvel desde 08/12, quarta
  leitura seguida sem alteração; data de cabeçalho de
  19/11/2026 não confirmada pela 2ª vez; testemunha
  independente do estado da página em 20/11/2026
  (Investidor10); substitutivo do PL 4.212/2025 com o seu
  conteúdo — mas a data da aprovação na CDE fica contestada
  (10/06 vs 12/06); texto original do PL 3.341/2024 (7 artigos)
  e o trecho suprimido; piloto DLT da CVM com prazo de 60+30
  dias e lista completa dos 11 proponentes; Resolução BCB
  584/2026 com os seus factos (adjacência); API da Câmara
  indisponível pela 6ª vez; TCU 7ª busca sem registo; log em
  `docs/research/2026-12-09-round-72.md`). **Nona volta:
  §10.35** (dez/2026 — página oficial re-verificada ao vivo
  em 10/12/2026, 06h37–06h39 -03, imóvel desde 08/12, quinta
  leitura seguida sem alteração; data de cabeçalho de
  19/11/2026 não confirmada pela 3ª vez; Silva Lopes
  (actualização 08/12/2026) como testemunha independente
  nova; duplicata escritural em operação plena em dez/2026,
  obrigatória para grandes sacadores em jun/2027; Núclea com
  segunda testemunha (09/12/2026); três não-novidades
  registadas como tais — data da Res. CVM 249, início dos
  testes e CertiK/Itaú/FCM Law já estavam nos docs; API da
  Câmara indisponível pela 7ª vez; TCU 8ª busca sem registo;
  FATO NOVO: SIM; log em
  `docs/research/2026-12-10-round-82.md`). **Décima volta:
  §10.38** (dez/2026 — página oficial re-verificada ao vivo
  em 10/12/2026, 16h38–16h40 -03, imóvel desde 08/12, sexta
  leitura seguida sem alteração de contagem, estrutura ou
  palavras-chave; data de cabeçalho de 19/11/2026 não
  confirmada pela 4ª vez (provavelmente errada); frase dos
  temas 8 e 9 registada na ronda 82 ausente nesta leitura —
  discrepância em aberto; CEG com 9 nomes na lista expandida
  (contados pela 1ª vez); 3º Encontro com o Mercado do GTT
  da CVM marcado para 16/12/2026, com o Piloto DLT na pauta;
  Blab (11/06/2026) como terceira testemunha da data do voto
  da CDE no PL 4.212/2025 — 09/06/2026, o candidato mais bem
  apoiado; API da Câmara indisponível pela 8ª vez; TCU 9ª
  busca sem registo; FATO NOVO: SIM; log em
  `docs/research/2026-12-10-round-92.md`). **Décima primeira
  volta: §10.41** (dez/2026 — página oficial re-verificada
  ao vivo em 11/12/2026, 02h37–02h39 -03, imóvel desde
  08/12, sétima leitura seguida sem alteração de contagem,
  estrutura ou palavras-chave; data de cabeçalho de
  19/11/2026 não confirmada pela 5ª vez (provavelmente
  errada); **frase dos temas 8 e 9 ausente pela 2ª leitura
  consecutiva — discrepância resolvida, §10.35 corrigida**;
  CEG com 9 nomes na lista expandida (2ª contagem, os
  mesmos — 9 é o estado estável); **Agenda Regulatória
  2027 da CVM publicada em 02/12/2026, com a tokenização
  e a Resolução CVM 249 como entrega do GTT**; API da
  Câmara indisponível pela 9ª vez; TCU 10ª busca sem
  registo; FATO NOVO: SIM; log em
  `docs/research/2026-12-11-round-102.md`). **Décima segunda
  volta: §10.44** (dez/2026 — página oficial re-verificada
  ao vivo em 11/12/2026, 12h37–12h38 -03, oitava leitura
  seguida idêntica; data de cabeçalho de 19/11/2026 não
  confirmada pela 6ª vez; **Open BRL (B3 + seis instituições,
  27/11/2026) incorporada pela fonte primária — sem data,
  composição de reserva, regra de resgate ou rede no
  comunicado**; API da Câmara indisponível pela 10ª vez; TCU
  11ª busca sem registo; FATO NOVO: SIM; log em
  `docs/research/2026-12-11-round-112.md`). **Décima terceira
  volta: §10.47** (dez/2026 — desenho da reserva da Open BRL
  atribuído à Broadcast Notícias via Newisty, 01/12/2026:
  sobretudo títulos federais de curto prazo + reserva em
  caixa para resgates fora do horário bancário, quota de
  caixa por decidir; conversas com o BCB sobre liquidação/
  garantia no mercado convencional ainda sem autorização
  reportada; FATO NOVO: SIM; log em
  `docs/research/2026-12-11-round-122.md`). **Décima quarta
  volta: §10.50** (dez/2026 — página oficial imóvel na nona
  leitura; agenda de terceiros estima 15/12/2026 para o
  relatório da fase 2, sem confirmação oficial; ANCORD no
  3º Encontro do GTT; FATO NOVO: SIM; log em
  `docs/research/2026-12-12-round-132.md`). **Décima quinta
  volta: §10.53** (dez/2026 — página oficial imóvel na
  décima leitura; testemunha independente de 11/12/2026
  (CryptoGuardz) traz nota da Secom actualizada em
  27/10/2026 e expectativa original do relatório da fase 2
  para o 3º trimestre de 2025; escala das stablecoins de
  real ~US$ 71 milhões; FATO NOVO: SIM; log em
  `docs/research/2026-12-12-round-142.md`). **Décima sexta
  volta: §10.56** (dez/2026 — página oficial imóvel na
  décima primeira leitura; CriptoMedios, 09/12/2026,
  detalha o enquadramento da Open BRL: Res. BCB 520,
  arts. 2º e 65; ambiguidade cambial da Res. 521; nenhuma
  licença SPSAV aprovada até 03/12/2026; custo de resgate e
  destino dos juros do lastro sem resposta; FATO NOVO: SIM;
  log em `docs/research/2026-12-13-round-152.md`). **Décima
  sétima volta: §10.59** (dez/2026 — página oficial imóvel
  na décima segunda leitura; Vault Capital (coleta de
  04/12/2026) quantifica a fila SPSAV: 120 pedidos, 119 em
  exame, 1 indeferido, 0 autorizados, lista imóvel desde
  06/11/2026, 25 instituições do art. 22 separadas e
  divergência Higherway entre superfícies do BCB; FATO
  NOVO: SIM; log em
  `docs/research/2026-12-13-round-162.md`). **Décima
  oitava volta: §10.62** (dez/2026 — página oficial imóvel
  na décima terceira leitura; nota do BCB de 11/12/2026 que
  publica a página das PSAV entra nos docs: pedido em exame
  não é autorização, encerramento em até 30 dias (art. 18
  da Res. BCB 519/2025), IN BCB 701/2026; cripto.press
  (12/12/2026) diverge na contagem da fila SPSAV — 118 em
  exame + 1 arquivada vs. 119 + 1; FATO NOVO: SIM; log em
  `docs/research/2026-12-13-round-172.md`). **Décima
  nona volta: §10.65** (dez/2026 — página oficial imóvel
  na décima quarta leitura; divergência da fila SPSAV
  fechada: a arquivada é a Frontrade, decisão de
  08/12/2026, DOU de 10/12/2026, art. 16, I, "c" e "e",
  da Res. BCB 519/2025, sem mérito; rol do art. 18, datas
  da Higherway, 90 dias do art. 21 e 270 dias do art. 23;
  FATO NOVO: SIM; log em
  `docs/research/2026-12-13-round-182.md`). **Vigésima
  volta: §10.68** (dez/2026 — página oficial imóvel na
  décima quinta leitura; fonte nova nos docs (CEX
  Compare, 08/12/2026): prazos de decisão da transição
  SPSAV até 360 dias (fase 1) e 720 dias (fase 2),
  proibição do art. 91 desde 06/11/2026 e Voto
  108/2026-BCB, limite de US$ 100 mil da Res. BCB
  521/2025; FATO NOVO: SIM; log em
  `docs/research/2026-12-13-round-192.md`). **Vigésima
  primeira volta: §10.71** (dez/2026 — página oficial
  imóvel na décima sexta leitura; base normativa dos
  prazos SPSAV: Res. BCB 548/549 fixaram 1.080 dias
  (360+720), Res. BCB 594/2026 manteve a autorização
  inicial e ampliou atos societários/câmbio para 540
  dias, relógio da Res. 108 com suspensão única e
  leitura presumida ao 6º dia, fase 2 em 60+60 dias
  (IN BCB 704, art. 10); art. 91 na redação da Res. BCB
  589/2026 sem a exceção de quem está em processo;
  reporte de reservas reformulado a partir de
  01/01/2027; reserva da Open BRL em LFTs + caixa, com
  custódia na B3; FATO NOVO: SIM; log em
  `docs/research/2026-12-14-round-202.md`). **Vigésima
  segunda volta: §10.74** (dez/2026 — página oficial
  imóvel na décima sétima leitura; conteúdo do
  reporte de 2027: IN BCB 713/2026, documentos 5711
  diário e 5710 mensal de provas de reservas por
  ativo, arts. 90-A/90-B com periodicidades fora do
  texto e dever estendido às elegíveis, virada
  31/12/2026–08/01/2027 sem transição localizada,
  reporte cambial C212 desde operações de
  03/11/2026, travel rule obrigatória desde
  02/02/2028; FATO NOVO: SIM; log em
  `docs/research/2026-12-14-round-212.md`).

## 10.8 Latest values: October 2026 (SGS, released 27 November 2026)

Source: Banco Central do Brasil, Sistema Gerenciador de Séries
Temporais (SGS), queried directly from the BCB API
(`api.bcb.gov.br/dados/serie/bcdata.sgs.{code}/dados`); reference
month October 2026, published in the *Estatísticas Monetárias e
de Crédito* press release of 27 November 2026. Values are
end-of-period balances, in R$ billion. Full round log:
`docs/research/2026-12-06-round-02.md`.

| Aggregate | SGS code | Oct 2026 | Sep 2026 | Oct 2025 | YoY |
|---|---|---|---|---|---|
| Restricted monetary base | 1788 | 438.0 | 434.9 | 431.9 | +1.42% |
| M1 | 27791 | 650.7 | 651.6 | 611.8 | +6.35% |
| M2 | 27810 | 7,910.9 | 7,876.6 | 7,193.9 | +9.97% |
| M3 | 27813 | 14,266.1 | 14,252.4 | 13,125.9 | +8.69% |
| M4 | 27815 | 16,173.9 | 16,060.2 | 14,602.9 | +10.76% |
| Multiplier K | 7534 | 1.47 | 1.47 | 1.44 | — |

Month-on-month in October 2026: base +0.71%, M1 −0.14%,
M2 +0.44%, M3 +0.10%, M4 +0.71%. Over the last 13 months K
ranged from 1.40 (January 2026) to 1.51 (April 2026); it was
1.48 in August and 1.47 in September and October 2026.

### M1 decomposed (October 2026)

| Component | SGS code | Oct 2026 (R$ bn) | Share of M1 |
|---|---|---|---|
| Demand deposits | 27790 | 316.6 | 48.7% |
| Paper money in the hands of the public | 27789 | 334.1 | 51.3% |

The two components sum to M1 (R$ 1 thousand rounding
difference). Two facts matter for BankProof:

1. **The Pix-movable stock is R$ 316.6 billion** — the demand
   deposits a BankProof proof object must cover. It is less
   than half of M1: paper money in the hands of the public
   (R$ 334.1 billion) is now larger than demand deposits.
2. **Broad money grows on bank liabilities, not on base.**
   M4 is up 10.76% year-on-year while the monetary base is up
   only 1.42%, with K stable around 1.47. The expansion of the
   money stock is the expansion of banks' liabilities — the
   stock BankProof proposes to prove daily, bank by bank.

### The lag, and the revision

October's figures were published on 27 November 2026 — a
lag of about four weeks — and they are revised after release:
the September 2026 M4 figure was revised upward by R$ 11.5
billion in the same release. The public therefore learns the
size of the money stock a month late, in aggregate, and the
number can move after publication. A daily, bank-level proof
object would make both the lag and the silent revision visible
as they happen, rather than a month later.

### Method note

The multiplier K reported here is the BCB's published series
(SGS 7534). It is **not** the ratio of the end-of-period
balances: M1 / base on end-of-period stocks is 1.49 for
October 2026, while the published K is 1.47. The difference
was resolved in the second SGS pass of December 2026
(§10.11): the published K is the ratio of the **monthly
average balances** (média nos dias úteis do mês), M1 average
(SGS 27788) over restricted base average (SGS 1785). Do not
substitute the end-of-period arithmetic ratio for the
published K — they are different concepts, and the published
series is the authoritative one.

## 10.9 Fraude no Pix e o MED: o que o fluxo perde

Fonte primária: **Banco Central do Brasil, Estatísticas de
suspeitas de fraudes no Pix (MED)**, série mensal de dados
abertos (Olinda, `EstatisticasFraudesPix`), jan/2022–out/2026,
coletada diretamente da API do BCB em 07/12/2026 e
**re-coletada em 09/12/2026** (rondas 51 e 61 — a série foi
revisada duas vezes; ver §§10.24 e 10.27). A série é
publicada com 30 dias de defasagem após o fim do mês. Log
completo da coleta e das checagens:
`docs/research/2026-12-07-round-03.md`.

### O mecanismo

O Pix é irrevogável depois de liquidado — com uma exceção, o
**MED (Mecanismo Especial de Devolução)**, previsto no art.
41-B do Regulamento do Pix (Resolução BCB nº 1/2020, incluído
pela Resolução BCB nº 103/2021). Ele vale para suspeita fundada
de fraude, golpe, crime ou falha operacional — não para
arrependimento nem para desacordo comercial. O fluxo, em
resumo: a vítima contesta em até **80 dias**; o banco recebedor
bloqueia o saldo disponível e analisa em até **7 dias
corridos**; confirmada a fraude, o banco da vítima tem até
**72 horas** para iniciar a devolução do valor bloqueado, total
ou parcial.

O **MED 2.0** (Resolução BCB nº 493/2025, publicada em
28/08/2025; adoção facultativa desde 23/11/2025, obrigatória
para todos os participantes desde **02/02/2026**) mudou o
alcance: o rastreamento deixou de parar na primeira conta
recebedora e passou a seguir o dinheiro pelas contas
intermediárias, com bloqueio ao longo do caminho e
compartilhamento das informações entre as instituições. O BCB
estima a devolução em até **11 dias** após a contestação,
quando há saldo. Desde outubro de 2025 os bancos são obrigados
a oferecer o botão de contestação dentro do aplicativo. Desde
01/09/2026 (Instrução Normativa BCB nº 766), quem recebeu um
Pix legítimo e sofreu devolução por contestação falsa também
tem 80 dias, contados da devolução, para contestar.

### A série anual (valores do BCB, soma dos meses)

| Ano | Pix contestados | Contestações aceitas | Aceitação | Valor aceito como fraude | Devolvido pelo MED | Devolução | Não devolvido por saldo insuficiente |
|---|---|---|---|---|---|---|---|
| 2022 | 2.145.109 | 1.555.894 | 72,5% | R$ 3,02 bi | R$ 0,19 bi | 6,3% | R$ 1,74 bi (57,4%) |
| 2023 | 4.555.501 | 2.574.099 | 56,5% | R$ 4,35 bi | R$ 0,39 bi | 9,0% | R$ 2,46 bi (56,6%) |
| 2024 | 12.294.886 | 4.912.204 | 40,0% | R$ 6,69 bi | R$ 0,54 bi | 8,1% | R$ 4,13 bi (61,8%) |
| 2025 | 22.233.491 | 3.933.681 | 17,7% | R$ 7,77 bi | R$ 0,70 bi | 9,0% | R$ 4,06 bi (52,3%) |
| 2026* | 31.665.057 | 2.876.366 | 9,1% | R$ 6,49 bi | R$ 0,86 bi | 13,2% | R$ 3,04 bi (46,9%) |

\* 2026 = janeiro a outubro (a série vai até out/2026; dados de
nov/2026 ainda não publicados). **Nota de revisão (09/12/2026,
ronda 51):** os totais exactos de 2026 foram revistos pelo BCB
— contestados 31.665.306 → **31.665.295** e aceitas 2.876.398 →
**2.876.401**; os valores arredondados da tabela não mudam.
Ver §10.24. **Segunda revisão (09/12/2026, ronda 61):**
contestados 31.665.295 → **31.665.057** (−238) e aceitas
2.876.401 → **2.876.366** (−35); valor aceito
R$ 6.488.463.091,11 → R$ 6.488.387.531,41 (−R$ 75.559,70);
os valores arredondados da tabela continuam a não mudar.
Ver §10.27. No período inteiro
(jan/2022–out/2026): R$ 28,32 bilhões aceitos como fraude, dos
quais R$ 2,67 bilhões devolvidos pelo MED — **9,4%**.

### Contestações aceitas a cada 100 mil Pix

O BCB publica, mês a mês, o campo
`Qtdecontestacoesaceitasacada100mil` — contestações aceitas a
cada 100 mil Pix. Média mensal por ano: 7,55 (2022); 7,12
(2023); 8,70 (2024); 5,59 (2025); 4,18 (2026, jan–out). Pico
mensal: **11,088** (jul/2024); mínimo: 3,566 (ago/2026);
out/2026: **4,753**. Checagem deste round: o denominador
implícito de dez/2025 (322.502 aceitas ÷ 4,543 × 100.000 ≈
7,10 bilhões) coincide com o volume de Pix **interbancários**
liquidados pelo SPI naquele mês (7,10 bilhões, §11.5 do
`docs/11-cybersecurity.md`), e não com o total do arranjo
(7,8 bilhões) — ou seja, a taxa é calculada sobre os Pix
interbancários. A confirmação para os demais meses fica para
um round futuro.

### Quatro leituras que os números impõem

1. **O botão de contestação mudou o comportamento, não só a
   fraude.** Em setembro de 2025 houve 1.243.163 Pix
   contestados; em outubro de 2025, mês da estreia do botão no
   aplicativo, 3.455.714 (**+178%**). As contestações aceitas
   subiram bem menos no mesmo intervalo (298.706 → 367.825,
   +23%). A taxa de aceitação, que era 72,5% em 2022, caiu
   para 9,1% em 2026: contestar ficou quase gratuito, e a
   imensa maioria dos pedidos não apresenta indício de fraude,
   segundo a análise dos bancos. Qualquer mecanismo de disputa
   que o BankProof venha a desenhar precisa contar com esse
   efeito — baratear a contestação multiplica os pedidos, não
   a fraude confirmada.
2. **A devolução continua baixa, mas 2026 melhorou.** A taxa
   mensal de devolução (`PercentualdeDevolucao`) ficou abaixo
   de 10% até 2025 (média anual: 6,9% em 2022; 8,9% em 2023;
   8,0% em 2024; 9,0% em 2025) e subiu para 13,1% em média em
   2026 (mín. 10,5%, máx. 16,2%; out/2026: 11,38%). O salto
   coincide com o MED 2.0 e o rastreamento em cadeia — mas a
   leitura é de correlação, não de causalidade provada: o
   período também é o do botão de contestação, que mudou a
   composição dos casos.
3. **O motivo dominante é o saldo insuficiente — o tempo é a
   vantagem do adversário.** Do valor aceito como fraude,
   R$ 3,04 bilhões (46,9%) não voltaram em jan–out/2026 por
   saldo insuficiente na conta recebedora; em 2022–2025 a
   parcela foi de 52% a 62%. O valor médio por contestação
   aceita subiu: R$ 1.944 (2022), R$ 1.691 (2023), R$ 1.361
   (2024), R$ 1.975 (2025), **R$ 2.256** (2026) — menos casos
   aceitos, de valor maior.
4. **O bloqueio cautelar devolve mais, ao custo de reter
   Pix legítimos.** Pix bloqueados cautelarmente e depois
   devolvidos: 217.498 (R$ 0,20 bi) em 2022; 3.187.397
   (R$ 1,38 bi) em 2025; 4.034.656 (R$ 1,47 bi) em jan–out/2026
   — a conversão passou de 6,0% da quantidade bloqueada (2022)
   para **33,3%** (2026). O outro lado: 8.084.558 Pix
   bloqueados cautelarmente foram liberados depois em
   jan–out/2026, retendo temporariamente R$ 44,35 bilhões.
   Usuários com marcações de fraude no mês: 50.272 (dez/2022),
   112.846 (dez/2025), 95.914 (out/2026); chaves marcadas:
   55.375, 111.146 e 98.638 nos mesmos meses. (Valores revistos
   em 09/12/2026 — ronda 61; eram 50.592, 115.907 e 97.190;
   55.766, 114.283 e 100.305 — ver §10.27. Antes, ronda 51:
   eram 50.594, 115.915 e 97.212; 55.768, 114.290 e 100.323 —
   ver §10.24.)

### Escala: a fraude é pequena no fluxo, enorme para a vítima

Em 2025, R$ 7,77 bilhões aceitos como fraude contra mais de
R$ 35 trilhões movimentados pelo Pix — cerca de 0,02% do
valor. A fraude não ameaça o arranjo; ameaça quem a sofre, e
só volta ~9 centavos de cada real. As estimativas de
vitimização são muito maiores que os valores aceitos no MED —
o que é esperado, pois o MED conta apenas disputas formalmente
aceitas: o Fórum Brasileiro de Segurança Pública (2026, 20º
Anuário Brasileiro de Segurança Pública, jul/2026) registrou
2.261.055 ocorrências de estelionato em 2025, e levantamento
FBSP/Datafolha citado no Anuário estima ~24 milhões de pessoas
vítimas de golpe via Pix entre jul/2024 e jun/2025, com
prejuízo estimado de R$ 29 bilhões. Os dois números medem
coisas diferentes e não devem ser somados nem comparados
diretamente.

### O que isso implica para o BankProof

- **A prova cobre o estoque; o MED mede a perda do fluxo.**
  A reconciliação diária entre os fluxos de Pix de um banco e
  a variação do seu estoque provado de depósitos (§10.5, item
  2) ganha um segundo uso: saídas via Pix persistentemente
  incompatíveis com o estoque provado são um sinal de alerta
  que o MED, sozinho, só detecta depois do golpe.
- **A prova não publica dados de suspeitos de fraude.** As
  marcações de fraude e as investigações ficam com os bancos
  e o BCB; o objeto de prova contém apenas agregados e
  compromissos (ver `docs/11-cybersecurity.md` §11.4).
- **Os dados do MED são mensais, revisados e defasados** —
  publicados 30 dias após o fim do mês, com pequenas revisões
  posteriores. A coleta de 09/12/2026 revisou 141 campos em 56
  dos 58 meses (ver §10.24); uma compilação secundária da
  mesma série feita dias antes (ecarts, 05/12/2026) difere da
  coleta actual em 56 contestações. É o mesmo padrão de
  defasagem dos agregados monetários (§10.8): o BankProof
  propõe a prova diária justamente para encurtar esse
  intervalo.
- **Nota de método.** A identidade "contestados = aceitos +
  rejeitados" vale em todos os meses da série, exceto
  fev/2026 (−1), abr/2026 (−4) e mai/2026 (−2), em que
  aceitos + rejeitados superam os contestados por 1 a 4 casos
  — diferença trivial, provavelmente reclassificação; registrada
  como observada, sem correção. Os componentes do valor aceito
  (devolvido integral + parcial + residual + saldo insuficiente
  + conta encerrada + motivos diversos) somam exatamente o
  valor aceito nos meses verificados.

## 10.10 Drex / real tokenizado: estado do piloto e implicações para o objeto de prova

**Estado em 07/12/2026: piloto encerrado no formato original,
sem data de lançamento, sem acesso público.** O Drex é o
projeto de moeda digital do Banco Central do Brasil (BCB),
antes chamado Real Digital. O nome foi anunciado em 07/08/2023;
o "x" aludia à tecnologia de registro distribuído (DLT). A
ideia original: uma plataforma em que bancos e instituições
negociassem ativos tokenizados (títulos públicos, debêntures,
imóveis, recebíveis) e liquidassem as operações na mesma rede,
em moeda de banco central. O Drex **não** é criptoativo nem
stablecoin: o real digital seria passivo direto do BCB, e o
Drex de varejo seria um depósito tokenizado — passivo do banco
comercial, acessível somente por intermediário financeiro
autorizado. Usuários finais nunca participaram do piloto; suas
operações foram simuladas. Nada chamado "Drex" está à venda
para o público.

### Linha do tempo verificada

| Data | Marco | Fonte |
|---|---|---|
| mai/2021 | BCB publica as primeiras diretrizes do Real Digital | BCB (via TKI, 2026) |
| abr/2023 | Piloto instituído pela Resolução BCB nº 315 | BCB (via TKI, 2026) |
| jul/2023–out/2024 | **Fase 1**: protocolo de entrega contra pagamento (DvP) de título público federal tokenizado (TPFt) entre clientes de instituições diferentes, em Hyperledger Besu; 16 consórcios selecionados entre 36 propostas, de mais de 100 instituições; só clientes e ativos fictícios | BCB — relatório da 1ª fase; TKI (2026) |
| 22/05/2024 | BCB: as soluções de privacidade testadas "não demonstraram a maturidade necessária" | BCB (via WB3News, 2026) |
| set/2024 | **Fase 2**: regulamento atualizado pela Resolução BCB nº 423; 13 temas escolhidos entre 42 propostas — cessão de recebíveis, crédito com garantia em CDB e títulos públicos, imóveis, automóveis, debêntures, agronegócio | BCB (via TKI / Vault Capital, 2026) |
| 26/02/2025 | **Relatório da 1ª fase** (73 pp.): o trilema privacidade × programabilidade × descentralização; as soluções de privacidade "apresentam limitações que comprometem, no momento, sua adoção"; riscos de fraude em contratos inteligentes e de negação de serviço; falta de controle das autoridades sobre os tokens; limites de programabilidade e componibilidade | BCB (via Cointelegraph, 26/02/2025; WB3News, 2026) |
| jun/2025 | Febraban Tech: Rogério Lucca (secretário-executivo do BCB) diz que a fase 2 está sendo encerrada e a fase 3 se concentraria em ativos como garantia de crédito, **sem DLT** — a blockchain "não nos dava esse conforto de aderência ao sigilo bancário" | WB3News (2026) |
| 04/11/2025 | BCB comunica aos consórcios do piloto a decisão de desligar a plataforma (InfoMoney, via Central do Varejo, 09/10/2026); no mesmo dia, a imprensa (Finsiders Brasil, citando Blocknews; Forbes Brasil) informa o desligamento para 10/11/2025 | Central do Varejo (lido 09/12/2026); Vault Capital (lido 25/11/2026) |
| 10/11/2025 | Plataforma de testes desligada (segunda-feira), segundo o InvestNews | InvestNews, via Central do Varejo (lido 09/12/2026) |
| 12/11/2025 | Presidente do BCB, Gabriel Galípolo, diz que, após quatro anos, a tecnologia "não se revelou viável" (CNN Brasil); o BCB seguirá com uma infraestrutura para transações seguras com ativos digitais, sem data para a substituta | CNN Brasil, via Central do Varejo (lido 09/12/2026); WB3News (2026) |
| nov/2025 | **Correcção (ronda 52):** a §10.10 dizia que "o BCB não comentou nem publicou nota" sobre o desligamento. Não há nota pública do BCB — mas houve comunicação aos consórcios (04/11) e declaração do presidente (12/11). O silêncio era de nota pública, não de comunicação. | §10.25 |
| 24/12/2025 | Plano estratégico do BCB 2026–2029 mantém "desenvolver o Drex e a tokenização de ativos" entre as prioridades de inovação | BCB (via Vault Capital, 2026) |
| 11/02/2026 | **TCU, Acórdão 288/2026-Plenário** (TC 008.229/2024-4, relator Min. Jhonathan de Jesus, AudTI): governança adequada; privacidade é o principal desafio em aberto; duas listas de verificação de boas práticas (CBDC e DLT/blockchain); BCB deve enviar relatórios semestrais de andamento e cópias dos relatórios de fim de cada fase | TCU — ficha-síntese do acórdão, lida diretamente neste round |
| nov/2026 | Página oficial do BCB marca as duas fases como "Encerrada" e o relatório da fase 2 como "em construção"; nenhuma data de lançamento | BCB (via Vault Capital, Investidor10 e JornalBits, consultas de 19–25/11/2026) |
| 24/03/2026 | RIG 2025 aprovado (Voto 179/2026-GRC): fase 1 encerrada em 2024; em 2025, mais de 70 empresas em grupos de trabalho sobre 13 temas; Selic Digital com TPFt; silêncio sobre o desligamento de nov/2025 e sobre gravames | BCB, RIG 2025, pp. 102–104 (lido diretamente na ronda 15) |
| 31/03/2026 | LIFT Day 2026 (Brasília): BCB reafirma o novo desenho — primeira entrega sem blockchain, foco na reconciliação de gravames, restrita a instituições | Jusdocs (29/06/2026); Azify (25/08/2026) |
| 07/12/2026 | Segunda volta: o "chamamento 2026" é a reciclagem do chamamento de 2024 (fonte BC: 10/10/2024); entrega de gravames do 2º sem/2026 sem comunicado do BCB até 12/11/2026; relatório da fase 2 segue "em construção" (última verificação 20/11/2026); verificação ao vivo da página do BCB bloqueada (acesso pendente de aprovação) — **bloqueio resolvido na terceira volta, §10.16** | §10.13; Legismap; Blog do Bitcoin (12/11/2026) |
| 07/12/2026, 21h38 | **Terceira volta: página oficial verificada ao vivo** — fases 1 e 2 "Encerrada"; relatório da fase 2 ainda "em construção"; sem menção a gravames, lançamento ou 2026; janela do 2º sem/2026 fechada sem entrega; PL 4.212/2025 aprovado na CDE em 10/06/2026 (segue para CFT e CCJ); piloto DLT da CVM formalizado (Res. CVM 249, 13–14/10/2026), sem menção ao Drex | §10.16; BCB (página oficial, lida diretamente); Cointelegraph (10/06/2026); CVM (17/11/2026) |
| 08/12/2026, 05h38 | **Quarta volta: página oficial re-verificada ao vivo** — inalterada; corpo ainda diz "a segunda fase do Piloto Drex está em execução desde setembro de 2024", contradizendo o título "Fase 2 (Encerrada)"; notícias relacionadas todas de 2023–2024; PL 3.341/2024 resolvido por cronologia (Coinstats é de 27/05/2026; aprovado na CDE, Jusdocs 29/06/2026); CVM admite as duas primeiras redes de teste do piloto DLT (ABToken, 06/12/2026), com DvP e chave de auditoria | §10.19; BCB (página oficial, lida diretamente); Coinstats (27/05/2026); BitNotícias (06/12/2026) |
| 08/12/2026, 15h37 | **Quinta volta: página oficial re-verificada ao vivo** — a frase "em execução desde setembro de 2024" desapareceu entre as leituras das 05h38 e das 15h37 do mesmo dia ("setembro" não ocorre; "execução" só no parágrafo do CEG); fases "Encerrada", relatório da fase 2 "em construção" sem link, sem "gravame" nem "2026"; Inovativos lido integralmente (R$ 10 bi e "50×" seguem sem segunda fonte; artigo exagera ao dizer que o BCB "anunciou" o desligamento); admissão das redes da ABToken no piloto DLT da CVM — automática, sem juízo de mérito (FCM.law); CNJ Provimento 242/2026 e CNG em produção, com lotes a partir de 24/05/2027 | §10.22; BCB (página oficial, lida diretamente); Inovativos; FCM.law; CNJ (Provimento 242/2026) |
| 09/12/2026, 01h37 | **Sexta volta: página oficial re-verificada ao vivo** — imóvel desde 08/12, 15h37 (fases "Encerrada"; relatório da fase 2 "em construção" sem link; sem "gravame", "2026", "2025", "lançamento", "segundo semestre", "setembro", "2027" ou "Fase 3"); "Notas à imprensa" com 2 itens (eram 3 na ronda 42 — divergência registada); desligamento ganha cronologia (comunicação aos consórcios 04/11/2025, plataforma desligada 10/11/2025, Galípolo 12/11/2025); retomada esperada só em 2027 e 55 participantes (Valor); ABToken comunica a execução do piloto DLT da CVM; IN BCB 766 confirmada por fontes secundárias convergentes | §10.25; BCB (página oficial, lida diretamente); Central do Varejo (09/10/2026); Silverbullet (02/12/2026); Brasil Inovador; CryptoID; Jusdocs |
| 09/12/2026, 11h37 | **Sétima volta: página oficial re-verificada ao vivo** — imóvel desde 08/12, 15h37, terceira leitura seguida sem alteração de texto, contagem ou estrutura; "Notas à imprensa" com 2 itens visíveis — **divergência de contagem resolvida** (4 elementos de ligação, 2 sem texto repetindo o endereço da 1ª nota; a 3ª unidade da ronda 42 era um duplicado vazio); data de cabeçalho de 19/11/2026 (JornalBits) **não confirmada** — a página não exibe data nenhuma; sem aviso sobre golpes de falso "Drex"; janela do 2º sem/2026 fechou sem entrega de gravames; PL 3.341/2024 com registo legislativo completo em fontes secundárias (CDE, relatora Bia Kicis, parecer 21/05/2026, trecho de acesso do BCB a dados suprimido, PEC anunciada sem número; API da Câmara indisponível pela 5ª vez); admissão da ABToken no piloto DLT da CVM fixada em dezembro de 2026 (Portal do Bitcoin 04/12/2026; Itaú, Inter, Mercado Bitcoin, Parfin; multichain e Stellar, XDC e ZKsync); base legal do Drex (art. 164 CF, Lei 4.595/1964, Lei 14.478/2022) | §10.28; BCB (página oficial, lida diretamente); JornalBits (22/11/2026); Jusdocs (29/06/2026); Blog do Bitcoin (nov/2026); Coinstats (27/05/2026); Brasil Inovador; Portal do Bitcoin (04/12/2026) |
| 09/12/2026, 20h37 | **Oitava volta: página oficial re-verificada ao vivo** — imóvel desde 08/12, 15h37, quarta leitura seguida sem alteração de texto, contagem ou estrutura; primeira carga com erro, 1 recarregamento (como na ronda 62); data de cabeçalho de 19/11/2026 (JornalBits) **não confirmada pela 2ª vez**; sem aviso sobre golpes de falso "Drex"; testemunha independente do estado da página em 20/11/2026 (Investidor10: fases encerradas, relatório da fase 2 "em construção"); substitutivo do PL 4.212/2025 com o seu conteúdo (retira aprovação legislativa por etapa; transparência e auditorias; coexistência com o papel-moeda; proibição de discriminação; acesso a dados só por ordem judicial) — **data da aprovação na CDE contestada** (10/06 vs 12/06 vs 09/06 — Blab, 11/06/2026, apoia 09/06, a terça-feira; 10/06/2026 foi quarta-feira, não terça; ver §10.38.6); texto original do PL 3.341/2024 (7 artigos) e o trecho de acesso do BCB a dados suprimido; API da Câmara indisponível pela 6ª vez; piloto DLT da CVM com prazo de 60+30 dias e lista completa dos 11 proponentes (incl. Real Price e Registro de Imóveis do Brasil); Resolução BCB 584/2026 (trava de 24h, > US$ 10 mil; vigência 01/01/2027) como adjacência; TCU 7ª busca sem registo do relatório semestral | §10.32; BCB (página oficial, lida diretamente); Investidor10 (20/11/2026); Cointelegraph Brasil (10/06/2026); Crypto Adventure (15/06/2026); gncrypto (15/06/2026); Cointelegraph (out/2024); Cripto.press (Livecoins, 05/12/2026); BitNotícias (06/12/2026); VPBG (11/09/2026) |
| 10/12/2026, 06h37 | **Nona volta: página oficial re-verificada ao vivo** — imóvel desde 08/12, 15h37, quinta leitura seguida sem alteração de texto, contagem ou estrutura; primeira carga com erro, 1 recarregamento (como nas rondas 62 e 72); data de cabeçalho de 19/11/2026 (JornalBits) **não confirmada pela 3ª vez**; sem aviso sobre golpes de falso "Drex"; texto novo com as secções expandidas (temas 8 e 9 "migraram para a Etapa 2, a ser iniciada em breve"); Silva Lopes (actualização 08/12/2026) como testemunha independente nova do estado do Drex (fase de gravames "ainda não começou"); duplicata escritural em operação plena em dez/2026, obrigatória para grandes sacadores em jun/2027; Núclea com segunda testemunha (09/12/2026); três não-novidades registadas como tais (data da Res. CVM 249, início dos testes 09/11/2026, CertiK/Itaú/FCM Law já estavam nos docs); API da Câmara indisponível pela 7ª vez; TCU 8ª busca sem registo do relatório semestral | §10.35; BCB (página oficial, lida diretamente); Silva Lopes Advogados (08/12/2026); Revista Requinte; Info Dinheiro (09/12/2026); O Banco Digital (09/12/2026) |
| 10/12/2026, 16h38 | **Décima volta: página oficial re-verificada ao vivo** — imóvel desde 08/12, 15h37, sexta leitura seguida sem alteração de contagem, estrutura ou palavras-chave; aviso de erro de navegação na abertura, página já carregada, sem recarregamento; data de cabeçalho de 19/11/2026 (JornalBits) **não confirmada pela 4ª vez** (provavelmente errada); sem aviso sobre golpes de falso "Drex"; **frase dos temas 8 e 9 registada na ronda 82 ("migraram para a Etapa 2, a ser iniciada em breve") ausente nesta leitura — discrepância em aberto**; CEG com 9 nomes na lista expandida (contados pela 1ª vez; declarado "10 titulares e 5 alternos"); **3º Encontro com o Mercado do GTT da CVM marcado para 16/12/2026, 9h–13h, São Paulo, com o Piloto DLT na pauta (programa da CVM de 09/12/2026)**; ABToken e ABcripto com testemunhas adicionais da admissão no piloto DLT (DvP e rejeição por insuficiência de fundos; redes da ABcripto em Ethereum, XRP Ledger e Solana); **Blab (11/06/2026) como terceira testemunha da data do voto da CDE no PL 4.212/2025 — 09/06/2026, o candidato mais bem apoiado** (10/06 foi quarta-feira, não terça); API da Câmara indisponível pela 8ª vez; TCU 9ª busca sem registo do relatório semestral | §10.38; BCB (página oficial, lida diretamente); Let's Money (10/12/2026); CVM (programa do encontro, 09/12/2026); Brasil Inovador; BitNotícias; Cripto.press (06–07/12/2026); Blab (11/06/2026) |
| 11/12/2026, 02h37 | **Décima primeira volta: página oficial re-verificada ao vivo** — imóvel desde 08/12, 15h37, sétima leitura seguida sem alteração de contagem, estrutura ou palavras-chave; data de cabeçalho de 19/11/2026 (JornalBits) **não confirmada pela 5ª vez** (provavelmente errada); sem aviso sobre golpes de falso "Drex"; **frase dos temas 8 e 9 registada na ronda 82 ("migraram para a Etapa 2, a ser iniciada em breve") ausente pela 2ª leitura consecutiva — discrepância resolvida, §10.35 corrigida**; CEG com 9 nomes na lista expandida (2ª contagem, os mesmos — 9 é o estado estável; declarado "10 titulares e 5 alternos"); **Agenda Regulatória 2027 da CVM publicada em 02/12/2026, com a tokenização e a Resolução CVM 249 como entrega do GTT**; API da Câmara indisponível pela 9ª vez; TCU 10ª busca sem registo do relatório semestral | §10.41; BCB (página oficial, lida diretamente); CVM (Agenda Regulatória 2027, gov.br, 02/12/2026); Let's Money (10/12/2026); CEVIU (09/12/2026) |

### O trilema, nas palavras do próprio BCB

O relatório da 1ª fase é a fonte primária mais importante
deste round, e o seu diagnóstico é estrutural, não
conjuntural. Numa rede DLT, "a privacidade é diferente. A
nova tecnologia expõe participantes, transações e saldos a
qualquer membro da rede. A identificação é feita por
pseudoanonimato, utilizando um par de chaves criptográficas"
(Cointelegraph, 26/02/2025, citando o relatório). O BCB
concluiu que só avançaria com soluções que garantissem
privacidade, proteção de dados (LGPD) e sigilo bancário — e
nenhuma das soluções testadas passou nesse teste até
fevereiro de 2025. A saída adotada em 2025–2026 foi
reduzir o escopo: abandonar a DLT e concentrar-se na
reconciliação de gravames — os ônus registrados sobre bens
dados em garantia de crédito — como entrega menor, entre
instituições, sem carteira para o cidadão.

### Discrepância registrada (não verificada)

Artigos de outubro–novembro de 2026 (Info Dinheiro;
Mundo do Bitcoin) afirmam que o BCB abriu novo chamamento
público para a segunda fase, com inscrições de 14/10 a
29/11/2026, exigindo propostas de negócio com smart
contracts e mecanismos de privacidade. **Isso não foi
confirmado em nenhuma fonte oficial**: a página do BCB
consultada entre 19 e 25/11/2026 continua marcando as fases
como encerradas, e o JornalBits (22/11/2026) não encontrou
comunicado oficial do BCB confirmando nova fase ou essas
datas. Os mesmos números (42 propostas → 13 temas) e o
mesmo prazo final (29/11) aparecem no chamamento de
2024/2025 — uma apresentação do BCB de agosto de 2025 já
trazia "Inscrições até 29/11" para a Fase 2, Etapa 1. A
hipótese mais provável é reciclagem do chamamento antigo
com datas atualizadas; registra-se a discrepância e
**não** se cita o chamamento de 2026 como fato.

**Resolvido na segunda volta (§10.13, ronda 15):** a hipótese
confirmou-se. O Legismap reproduz a fonte do BCB datada de
10/10/2024 (Resolução BCB 423/2024; Voto 66/2024-BCB); os
artigos de outubro–novembro de 2026 reciclaram o chamamento
de 2024 trocando o ano. Não existe chamamento de 2026.

### O que isso implica para o BankProof

Estas são leituras do projeto, não fatos do BCB — marcadas
como tal.

- **O Drex de varejo seria exatamente o passivo que o
  BankProof prova.** Um depósito tokenizado é um depósito
  bancário com outra representação. Se um dia existir, o
  estado do livro-razão tokenizado seria um ancoradouro
  natural para o objeto de prova — mas só se o estado puder
  ser comprometido sem expor saldos individuais. O trilema
  do BCB é a mesma restrição que o desenho do BankProof já
  assume: prova pública sem livro-razão público.
- **O BCB validou, na prática, a arquitetura do BankProof.**
  A conclusão do relatório da 1ª fase — livro-razão
  compartilhado em claro viola o sigilo bancário — é o
  argumento central de `docs/04-proof-of-liabilities.md`:
  publicam-se compromissos (raiz da árvore de Merkle com
  soma) e provas de inclusão por usuário, nunca saldos. O
  fracasso do Drex em DLT não é um fracasso da ideia de
  prova; é a confirmação de que a prova precisa ser
  criptográfica, não um extrato compartilhado.
- **Não depender do Drex como fonte de dados.** A guinada
  para gravames sem DLT significa que, no horizonte
  visível, não haverá livro-razão tokenizado de depósitos
  para o BankProof consumir. A camada de prova tem de
  assentar sobre os sistemas existentes dos bancos (Open
  Finance, reportes ao estilo SGS) — o Drex é uma
  dependência que não existe, não um fundamento.
- **O relatório da 1ª fase reforça o modelo de ameaças
  (`docs/07-threat-model-and-limits.md`).** Fraude em
  contratos inteligentes e negação de serviço são riscos de
  um verificador que executa código arbitrário do banco. A
  verificação da prova do BankProof é criptografia pura
  sobre dados comprometidos — nenhum código do banco é
  executado pelo verificador.
- **Cadência de atestação.** O TCU determinou relatórios
  semestrais do BCB sobre o Drex. Uma prova pública diária
  superaria essa cadência em ~180× — um enquadramento útil
  para o valor do projeto: o apetite institucional por
  atestação periódica já existe; o BankProof a torna
  contínua e verificável por qualquer um.
- **Drex não substitui o Pix.** O Pix continua sendo o
  trilho de fluxo (§10.1); o Drex, se um dia existir,
  mudaria a representação do estoque (depósitos
  tokenizados), não o trilho. A prova do BankProof cobre o
  estoque em qualquer representação.
- **Ponte para a fila, tópico 10.** O relatório do BCB cita
  as provas de conhecimento zero como uma das famílias de
  técnicas para reconciliar privacidade e verificação em
  redes compartilhadas — é o tema da rodada futura sobre ZK
  para passivos.

### Referências desta seção

- Banco Central do Brasil (2025), *Relatório da 1ª fase do
  Piloto Drex*, 26/02/2025, 73 pp. — via Cointelegraph
  Brasil (26/02/2025) e WB3News (2026).
- Banco Central do Brasil, página oficial do Drex e do
  Piloto Drex (`bcb.gov.br/estabilidadefinanceira/drex`) —
  consultada por Vault Capital, Investidor10 e JornalBits
  entre 19 e 25/11/2026.
- Tribunal de Contas da União (2026), Acórdão
  288/2026-TCU-Plenário, sessão de 11/02/2026, TC
  008.229/2024-4 — ficha-síntese lida diretamente em
  `portal.tcu.gov.br` neste round.
- Banco Central do Brasil (2025), Plano Estratégico
  2026–2029, 24/12/2025 — via Vault Capital (2026).
- Vault Capital (2026), "Drex Explained: Brazil's Digital
  Real and What Changed", lido 25/11/2026 (artigo) e
  consultado neste round em 07/12/2026.
- WB3News (2026), "Depois de errar com Drex e tokenização,
  Campos Neto vê redes sociais e IA como porta de entrada
  para serviços financeiros" — lido integralmente neste
  round.
- Finsiders Brasil (04/11/2025) e Forbes Brasil (nov/2025),
  sobre o desligamento da plataforma de testes — via Vault
  Capital (2026); o BCB não comentou.

## 10.11 Segunda volta SGS: a base do multiplicador K (dez/2026)

Fonte primária: **Banco Central do Brasil, SGS**, séries
consultadas diretamente na API do BCB
(`api.bcb.gov.br/dados/serie/bcdata.sgs.{código}/dados`) em
07/12/2026. Log completo:
`docs/research/2026-12-07-round-13.md`.

### Nenhum dado novo neste round — e isso é um dado

A última observação de todas as séries de agregados continua
sendo **outubro de 2026** (nota de imprensa de 27/11/2026):
os dados de novembro de 2026 ainda não foram publicados
(pelo padrão de ~4 semanas de defasagem, a próxima
divulgação cai no fim de dezembro de 2026). Os valores de
outubro de 2026 conferidos em 07/12/2026 são **idênticos**
aos registrados na ronda 02 — nenhuma revisão desde
27/11/2026. A série M1 com ajuste sazonal (SGS 27841) está
um mês atrás: última observação setembro de 2026
(R$ 650,7 bi).

### A base do K, resolvida

A ronda 02 deixou em aberto por que o K publicado (1,47)
diferia da razão M1/base em saldos de fim de período
(1,4855). A resposta: **o K publicado é a razão dos saldos
médios mensais (média nos dias úteis do mês)**, não dos
saldos de fim de período. Verificação direta, outubro de
2026 (R$ bilhões):

| Série (média nos dias úteis) | SGS | Out/2026 |
|---|---|---|
| M1 (média) | 27788 | 638,23 |
| Base monetária restrita (média) | 1785 | 435,55 |
| Papel-moeda em poder do público (média) | 27786 | 336,23 |
| Depósitos à vista (média) | 27787 | 302,00 |
| Papel-moeda em circulação (média) | 1783 | 382,35 |
| Reservas bancárias (média) | 1784 | 53,19 |

- M1 média / base média = 638,23 / 435,55 = **1,4654 → 1,47**,
  igual ao K publicado (SGS 7534).
- Checagens de consistência (exatas a R$ 1 mil de
  arredondamento): papel-moeda em poder do público + depósitos
  à vista = M1 média; papel-moeda em circulação + reservas
  bancárias = base média.
  > **[Correcção da ronda 50, §10.23]** A segunda
  > consistência não é exacta em outubro: circulação
  > 382.353.711 + reservas 53.194.581 = 435.548.292, contra
  > base 435.548.291 — diferença de +1 (R$ 1 mil). A
  > consistência do M1 é exacta. A ronda 13 somou os valores
  > arredondados a R$ 10 milhões, nível em que o desvio é
  > invisível.
- O mesmo teste em setembro de 2026 reproduz o K publicado
  (640,09 / 434,82 = 1,4721 → 1,47). A base é a média mensal,
  não o fim de período — em dois meses consecutivos.

### Os coeficientes de comportamento, reconstruídos

O BCB publica, ao lado do K, quatro coeficientes (SGS
7530–7533). O texto de metadados do BCB define o K apenas
genericamente ("razão entre M1 e a base monetária restrita")
e remete a "Práticas de compilação" sem detalhar as
fórmulas; as definições abaixo foram **reconstruídas a
partir das séries do SGS e verificadas em setembro e
outubro de 2026** (dez acertos independentes, todos a duas
casas decimais):

| Coeficiente | SGS | Definição (sobre médias mensais) | Set/2026 | Out/2026 |
|---|---|---|---|---|
| C (público) | 7530 | Papel-moeda em poder do público / M1 | 0,53 | 0,53 |
| D (público) | 7531 | Depósitos à vista / M1 | 0,47 | 0,47 |
| R1 (bancos) | 7532 | Encaixe (papel-moeda em circulação − em poder do público) / depósitos à vista | 0,15 | 0,15 |
| R2 (bancos) | 7533 | Reservas bancárias no BCB / depósitos à vista | 0,17 | 0,18 |

Valores calculados: C out/2026 = 336,23/638,23 = 0,5268;
D = 302,00/638,23 = 0,4732 (C + D = 1,00 — são as duas
parcelas do M1); R1 = (382,35 − 336,23)/302,00 = 0,1527;
R2 = 53,19/302,00 = 0,1761. Em setembro: C = 0,5254;
D = 0,4746; R1 = 0,1496; R2 = 0,1747 — o R2 cruza o
limite de arredondamento entre os meses (0,17 → 0,18),
o que confirma que os coeficientes publicados são
arredondamentos dos valores calculados sobre médias.

A identidade que liga tudo:

> **K = 1 / (C + D·(R1 + R2))**

Com os valores exatos de outubro: 1 / (0,5268 + 0,4732 ×
0,3289) = 1,4654 → 1,47. Com os coeficientes publicados
arredondados (0,53; 0,47; 0,15; 0,18), a identidade dá
1,4596 → 1,46: o resíduo é puro arredondamento a duas
casas, não erro de fórmula. Não usar os coeficientes
arredondados para recomputar K.

### Leitura para o BankProof

- **Duas medidas de M1, dois usos.** O M1 de fim de período
  (R$ 650,7 bi em out/2026) é o estoque numa data; o M1
  médio (R$ 638,2 bi) é o estoque típico do mês. O K
  publicado mede a criação de moeda sobre o estoque típico.
  Uma prova diária de passivos, como a do BankProof,
  produziria as duas séries — estoque diário e média mensal —
  e acabaria com a necessidade de escolher entre elas.
- **O multiplicador é uma média, não um teto.** K ≈ 1,47
  sobre médias mensais não limita quanto cada banco pode
  criar; é um agregado ex post. A prova do BankProof opera
  no nível em que a criação acontece (banco a banco, dia a
  dia), não no agregado.
- **R1 e R2 separam o que o banco guarda em caixa do que
  guarda no BCB.** O encaixe (R1 ≈ 0,15) é papel-moeda nos
  cofres dos bancos; as reservas (R2 ≈ 0,18) são os saldos
  no BCB — o dinheiro que liquida o Pix no SPI. A distinção
  importa para a reconciliação fluxo × estoque (§10.5,
  item 2): saídas via Pix drenam reservas (R2), não encaixe.

### A divergência do TradingEconomics, estreitada mas não resolvida

O M1 do TradingEconomics (TE) continua divergindo do SGS:
out/2026 TE R$ 653.296 mi vs SGS R$ 650.688 mi; set/2026 TE
R$ 654.222 mi vs SGS R$ 651.614 mi. A diferença é de
**R$ 2.608.071 mil em outubro e R$ 2.607.579 mil em
setembro** — quase constante, mas não exatamente igual
(diferem em R$ 492 mil entre os meses; a ronda 13 havia
registrado "exatamente R$ 2.608 mi nos dois meses" por
arredondamento — corrigido na ronda 22, §10.14). Em julho e
agosto de 2026 o TE coincidia com o SGS (jul: 644,05 bi nos
dois; ago: 652,9 bi nos dois).
Hipóteses: (a) o TE está numa safra desatualizada — o M1
de setembro pode ter sido revisado para baixo em R$ 2,6 bi
na divulgação de 27/11/2026 (a mesma divulgação revisou o
M4 de setembro em +R$ 11,5 bi, cf. ronda 02) e o TE não
incorporou a revisão; (b) o TE soma um componente que o
SGS "Novo" exclui. Nenhuma das duas foi verificada: não se
encontrou o valor 654.222 em fonte do BCB, e não existe
série antiga de M1 no Portal de Dados Abertos para comparar.
O SGS direto continua sendo a fonte de registro; a
divergência fica em aberto para uma próxima ronda.

### Referências desta seção

- Banco Central do Brasil, SGS — séries 27788, 1785, 27786,
  27787, 1783, 1784, 7530, 7531, 7532, 7533, 7534 (valores de
  set–out/2026 consultados via API em 07/12/2026); séries de
  fim de período 27791, 27810, 27813, 27815, 1788, 27790,
  27789 (out/2026, sem revisão desde 27/11/2026); série 27841
  (M1 com ajuste sazonal, última observação set/2026).
- Banco Central do Brasil, Portal de Dados Abertos (CKAN) —
  metadados das séries 7530–7534 (definição genérica do K;
  remissão a "Práticas de compilação").
- Banco Central do Brasil (via Public) (27/11/2026), "BC
  divulga Estatísticas Monetárias e de Crédito à imprensa" —
  confirmação de que a última divulgação é a de outubro de
  2026.
- TradingEconomics, "Brazil Money Supply M1" (consultado em
  07/12/2026): out/2026 R$ 653.296 mi; set/2026 R$ 654.222 mi
  (fonte secundária; diverge do SGS — ver acima). Eulerpool,
  "Money Supply M1 of Brazil" (mesma fonte TE): jul/2026
  644,05 bi; ago/2026 652,9 bi (coincidem com o SGS).

## 10.12 Segunda volta MED/SPI (dez/2026): denominador resolvido, revisões e a queda de disponibilidade de out–dez/2025 quantificada

Fonte primária: Banco Central do Brasil, séries de dados
abertos (Olinda), coletadas diretamente da API do BCB em
07/12/2026 — `EstatisticasFraudesPix` (58 meses, jan/2022–
out/2026), `PixDisponibilidadeSPI` e `PixInterrupcaoSPI`
(serviço SPI) e `PixLiquidadosAtual` (série diária de Pix
liquidados no SPI, 03/11/2020–06/12/2026, 2.225 dias). Log
completo: `docs/research/2026-12-07-round-14.md`. Arquivos
brutos em `hidden_files/` (goal workspace).

### Nenhum mês novo — e a série foi revisada

Onze horas depois da coleta da ronda 03 (00:37 do mesmo dia),
nem o MED nem a disponibilidade do SPI ganharam um mês novo:
a última observação continua a ser **outubro de 2026**. A
série do MED é publicada com ~30 dias de defasagem, por isso
os dados de novembro de 2026 só são esperados para o fim de
dezembro. O que mudou foi a própria série: o BCB revisou
ligeiramente os valores já publicados. Contestados de
jan–out/2026: **31.665.306** (eram 31.665.310 na coleta da
ronda 03, −4 casos: jan/2026 −1, mar/2026 −1, mai/2026 −2);
as contagens de usuários e chaves com marcações de fraude
foram revistas para baixo em 21 meses (maior revisão:
dez/2024, usuários 115.178 → 115.091 e chaves 126.741 →
126.619). As contestações aceitas (2.876.398 em jan–out/2026)
e **todos os valores em reais não mudaram**; nenhum número
publicado no §10.9 precisa de correção — as revisões ficam
abaixo da precisão publicada. A série do MED é um retrato
vivo, não uma tabela congelada: quem a espelhar num painel
tem de voltar a buscá-la, não de copiar os números uma vez.

### O denominador do "por 100 mil" — resolvido para os 58 meses

A ronda 03 tinha confirmado só para dez/2025 que o campo
`Qtdecontestacoesaceitasacada100mil` é calculado sobre os Pix
**interbancários** liquidados no SPI. Nesta ronda, o
denominador implícito de cada mês (aceitas ÷ taxa × 100.000)
foi comparado com a soma mensal dos Pix liquidados no SPI
(série diária `PixLiquidadosAtual`): nos **58 meses** a razão
fica entre **0,9999 e 1,0001** — o desvio é exactamente o
arredondamento do campo publicado a 3 casas decimais. O
denominador é, em todos os meses, o Pix interbancário
liquidado no SPI, e não o total do arranjo. Confirmações
laterais da mesma série diária: dez/2025 soma 7.098.633.064
Pix (os "7,10 bi" do Relatório Anual do SPI 2025) e o dia de
pico de 2025 é 05/12/2025, com 313.339.828 Pix (os "313,34
mi" do relatório).

### Novembro de 2026: o volume já é conhecido

A série diária vai até 06/12/2026, por isso novembro de 2026
já está completo mesmo antes da divulgação mensal: foram
**7.278.057.906** Pix interbancários liquidados em nov/2026,
**+12,6%** face a nov/2025 (6.460.898.392). Jan–nov/2026 soma
76,30 bilhões, contra 64,22 bilhões em jan–nov/2025
(**+18,8%**). O índice de disponibilidade de nov/2026 ainda
não foi publicado; a série de disponibilidade continua a
terminar em out/2026 (99,99176%).

### A queda de disponibilidade de out–dez/2025: ~25 minutos em outubro de 2025

O índice de disponibilidade é apurado sobre os **últimos três
meses** (Relatório Anual do SPI 2024, cap. 4): set/2025 foi
100,00000% e out/2025 caiu para 99,98138%, mantendo-se em
~99,981% em nov e dez/2025. Como a janela de setembro não
contém outubro, o evento está em **outubro de 2025** — e o
índice permite estimar-lhe a duração: 0,01862% de uma janela
de 92 dias são **24,7 minutos**, e as três janelas (ago–out,
set–nov, out–dez) implicam exactamente o mesmo valor, o que
é compatível com um único evento (ou soma de eventos) de
~25 minutos em outubro de 2025. Validação do método: o evento
conhecido de 22/08/2026 (10m55s) reproduz o índice de
out/2026 (99,99176% → 10,9 minutos implícitos). A **causa**
do evento de outubro de 2025 continua sem verificação: o
endpoint de eventos do BCB só retém 3 meses e o Relatório
Anual do SPI 2025 não a nomeia. O que esta ronda resolve é a
magnitude e o mês; a causa fica em aberto.

### O que muda em 2027: Manual v7.4 (IN BCB 774) e a agenda do Fórum Pix

O BCB publicou em **03/09/2026** a versão 7.4 do *Manual de
Requisitos Mínimos para a Experiência do Usuário do Pix*, com
vigência a partir de **01/03/2027** (Instrução Normativa BCB
nº 774, que revoga a IN BCB nº 689 e aposenta a versão 7.3;
o manual é parte integrante do Regulamento do Pix). O que
muda, segundo o texto do BCB e a cobertura convergente (G1,
03/09/2026; InfoDinheiro; The Payments Corner):

- **Comprovantes só com finalidade transacional** — proibidas
  propaganda, publicidade, ofertas comerciais, hiperlinks e
  qualquer conteúdo alheio à identificação, execução ou
  registro da transação, em tela, PDF, imagem e papel.
- **Jornada de contestação reformulada** — situações descritas
  em linguagem cotidiana para identificar o tipo de golpe,
  campos para relatar o contexto e possibilidade de anexar
  documentos e comprovantes; orientação para os casos que não
  se enquadram no MED.
- **Contatos favoritos** — a instituição passa a guardar a
  chave Pix efetivamente usada e a alertar o usuário quando a
  identificação do recebedor associada àquela chave mudar.
- **Comunicação sobre marcações de suspeita de fraude** — o
  usuário deve ser informado quando a transação for bloqueada
  por suspeita fundada de fraude e quando a rejeição de um
  registro de chave decorrer de marcação de fraude.

Correcção importante: **o MED não foi reformado em setembro
de 2026** — a reforma do mecanismo foi o MED 2.0 (Resolução
BCB nº 493/2025, obrigatório desde 02/02/2026). As regras
gerais do MED não mudam com a v7.4: 80 dias para contestar e
até 11 dias para a instituição responder; a devolução continua
a depender de saldo e da validação da fraude. Na 29ª Reunião
Plenária do Fórum Pix (26/11/2026), o BCB apresentou a agenda
de 2027: indicadores de probabilidade de fraude, melhorias no
Pix Automático, medidas contra mensagens ofensivas, gestão de
chaves, critérios para bloqueios preventivos e uma ferramenta
para facilitar a recuperação de valores enviados por engano. A
Resolução BCB nº 587, de 18/09/2026, estabeleceu o Pix
Automático a partir de contas-salário, com entrada em vigor
prevista para 01/07/2027.

### Leituras de mercado da mesma série (checagem cruzada)

- **Silverguard (2026), 4ª edição da pesquisa *Golpes com
  Pix***, via NC News, 07/12/2026: 31,7 milhões de pedidos
  MED em jan–out/2026, contra 15 milhões no mesmo período de
  2025; cerca de 80% dos processos abertos são legítimos
  (diretora-executiva Márcia Netto); a parcela de entrevistados
  que nunca tinha ouvido falar do MED caiu de 68% (2024) para
  44% (2026); prejuízo médio nos casos aceitos de R$ 2.270 no
  1º sem/2026, com projeção de R$ 2.278 para o ano (+15% face
  aos R$ 1.975 de 2025). O valor médio calculado nesta ronda
  para jan–out/2026 é R$ 2.256 — consistente com o da
  Silverguard.
- **O Povo+ (jul/2026)**, compilação dos dados abertos do BCB:
  de jan/2022 a abr/2026, "pelo menos R$ 24,52 bilhões" em
  fraudes e 8,9% devolvidos. Nesta ronda, a soma directa da
  série dá **R$ 24,49 bilhões** aceitos e R$ 2,21 bilhões
  devolvidos (**9,0%**) — diferença de 0,1%, compatível com
  as revisões da série entre julho e dezembro.
- **ecarts.com.br (05/12/2026)**: compilação da mesma série
  com 31.665.351 contestados em jan–out/2026 — 41 casos acima
  da coleta da ronda 03 e 45 acima da coleta desta ronda:
  confirma que compilações secundárias herdam o retrato do
  dia em que foram feitas.
- Totais do período inteiro re-verificados nesta ronda
  (jan/2022–out/2026): R$ 28,32 bilhões aceitos como fraude,
  R$ 2,67 bilhões devolvidos — **9,4%**, sem alteração face
  ao §10.9.

### Leituras para o projeto

- **O denominador certo é o Pix interbancário.** A taxa de
  fraude por 100 mil é calculada sobre o que o SPI liquida;
  qualquer monitor de fraude do BankProof deve usar o mesmo
  denominador, e não o total do arranjo.
- **A série do MED é revisada — o painel tem de re-buscar.**
  Revisões de 1 a 4 casos por mês e de dezenas de marcações
  são o comportamento normal da série; um painel que congela
  os números herda erros pequenos que se acumulam.
- **O índice de disponibilidade comprime um evento num
  trimestre.** Um evento de ~25 minutos deixa o índice em
  ~99,98% durante três meses. Uma métrica de lacunas de
  publicação da prova desenhada sobre janela móvel tem o
  mesmo comportamento — e deve ser lida assim, não como três
  meses de instabilidade.
- **A contestação de 2027 traz prova estruturada.** A partir
  de março de 2027, o pedido de devolução chega aos bancos
  com tipo de golpe identificado, contexto e anexos — a camada
  de disputa do BankProof deve esperar evidência estruturada
  de fraude, e não texto livre.
- **Escala sem explosão de fraude confirmada.** Nov/2026
  cresceu 12,6% em volume face a nov/2025, enquanto as
  contestações aceitas por 100 mil Pix caíram de 5,59 (2025)
  para 4,18 (2026): o trilho cresce e a fraude confirmada por
  unidade transacionada diminui.

### Referências desta seção

- Banco Central do Brasil, Olinda — `EstatisticasFraudesPix`
  (58 meses, coleta direta em 07/12/2026);
  `PixDisponibilidadeSPI` e `PixInterrupcaoSPI` (serviço SPI);
  `PixLiquidadosAtual` (série diária, 03/11/2020–06/12/2026).
- Banco Central do Brasil (2026), *Relatório Anual do SPI
  2025*, 5ª edição; *Relatório Anual do SPI 2024* (índice
  sobre os últimos três meses, cap. 4).
- Banco Central do Brasil (set/2026), *Manual de Requisitos
  Mínimos para a Experiência do Usuário do Pix*, versão 7.4
  (vigência 01/03/2027); Instrução Normativa BCB nº 774/2026
  (revoga a IN BCB nº 689/2025).
- Banco Central do Brasil, Resolução nº 587, de 18/09/2026
  (Pix Automático em contas-salário, a partir de 01/07/2027).
- Silverguard (2026), 4ª edição da pesquisa *Golpes com
  Pix*, via NC News, 07/12/2026.
- O Povo+ (jul/2026), levantamento a partir dos dados
  abertos do BCB (jan/2022–abr/2026).
- ecarts.com.br (05/12/2026), "Devolução do Pix Dobra em
  2026, Mas 91% dos Pedidos São Negados".
- G1 (03/09/2026), via blog The Gin Flavors — divulgação da
  versão 7.4 do manual.
- The Payments Corner, "The Regulator Writes the Screen" —
  IN 774 revoga a IN 689; o MED não foi reformado em setembro
  de 2026.
- blog Plano na Web, "Pix em 2027" — 29ª Reunião Plenária do
  Fórum Pix, 26/11/2026.

## 10.13 Segunda volta Drex (dez/2026): o chamamento de 2026 não existiu; o RIG 2025; a entrega de gravames não apareceu

**Estado em 07/12/2026: nada mudou no piloto desde a ronda 04
— e três itens em aberto daquela ronda foram fechados.** As
duas fases seguem encerradas e o relatório da fase 2 segue
"em construção" na última verificação independente
(20/11/2026). A verificação ao vivo da página oficial do BCB
nesta ronda foi **bloqueada** — o acesso a `bcb.gov.br` a
partir do navegador em nuvem aguarda aprovação do usuário
(pendente) — e por isso o estado da página em 07/12/2026
**não foi verificado**, não devendo ser lido como ausência de
mudança. Log completo:
`docs/research/2026-12-07-round-15.md`.

### 1. A discrepância do chamamento — resolvida

A ronda 04 registrou como não verificada a notícia de um
novo chamamento público do BCB para a segunda fase, com
inscrições de 14/10 a 29/11/**2026** (Info Dinheiro; Mundo do
Bitcoin, out–nov/2026). **Está resolvido: o chamamento é de
2024.** O Legismap reproduz a fonte do BC com a data
"10.10.2024": o regulamento da segunda fase (Resolução BCB
423/2024; Voto 66/2024-BCB) abriu inscrições de 14/10 a
29/11/2024, com os mesmos requisitos (caso de negócio próprio
com smart contracts, mecanismos de privacidade, impactos para
o sistema financeiro, impedimentos legais/regulatórios) e os
mesmos números (42 propostas → 13 temas) que os artigos de
2026 repetem. Os artigos de 2026 reciclaram o chamamento de
2024 trocando o ano; **não existe chamamento de 2026** em
nenhuma fonte oficial, e o prazo de 29/11/2026 passou sem
anúncio de resultados do BCB. O chamamento deve ser citado
como 2024, nunca como 2026. A lição de método fica
registrada: a imprensa especializada em cripto republica
material antigo do BCB com datas atualizadas — a data de um
artigo não prova a data do fato; verifica-se contra a fonte
do BCB.

### 2. O que o BCB publicou em 2026: o Relatório Integrado 2025

Fonte primária lida diretamente nesta ronda: **Banco Central
do Brasil (2026), *Relatório Integrado 2025* (RIG 2025)**,
aprovado pelo Comitê de Governança, Riscos e Controles (GRC),
Voto 179/2026-GRC, de 24/03/2026, e enviado ao TCU —
seção 3.2, alínea h ("Drex — A plataforma do BC para
liquidação de transações com ativos digitais", pp. 102–104).
O que o RIG diz, em resumo:

- A primeira fase do piloto foi concluída em 2024; em 2025,
  "mais de setenta empresas do mercado financeiro se
  organizaram em grupos de trabalho para discutir treze temas
  selecionados": cessão de recebíveis; crédito com uso de
  bens em garantia (crédito colateralizado); transações com
  CCB; debêntures; ativos do agronegócio; crédito de carbono;
  automóveis; imóveis; moeda estrangeira; e ativos virtuais.
- Na fase 2, os participantes "criaram e testaram seus
  próprios serviços dentro da plataforma", incluindo ativos
  não regulados diretamente pelo BCB, "com acompanhamento de
  órgãos como a CVM e o Operador Nacional do Sistema de
  Registro Eletrônico de Imóveis (ONR)".
- O projeto **Selic Digital** (mesma seção): Títulos Públicos
  Federais Tokenizados (TPFt), contratos inteligentes para
  operações compromissadas e definitivas de compra e venda,
  integração com os sistemas de leilões do BC e liquidação
  diretamente na blockchain — com "desafios técnicos
  relevantes, como privacidade, escalabilidade e adequações
  regulatórias necessárias para uma futura adoção em larga
  escala".

**Silêncio relevante:** a seção Drex do RIG não menciona o
desligamento da plataforma de testes em novembro de 2025 nem
a guinada para a reconciliação de gravames — embora o RIG
tenha sido aprovado em março de 2026, quatro meses depois do
desligamento. O relatório oficial descreve o piloto no seu
enquadramento de 2025. Para o projeto, a lição é que o
relatório oficial atrasa meses em relação à imprensa: ausência
num documento oficial não é ausência do fato.

### 3. LIFT Day 2026 e a entrega de gravames que não apareceu

- **LIFT Day 2026, 31/03/2026, Brasília** (evento do BCB com
  a Fenasbac): o BCB reafirmou o novo desenho — primeira
  entrega sem blockchain, restrita a bancos, cartórios e
  instituições financeiras, com foco na reconciliação de
  gravames (Jusdocs, 29/06/2026; Azify, 25/08/2026).
- A previsão de entrega no **segundo semestre de 2026** veio
  de declarações a jornalistas em 2025 (Exame, ago/2025;
  Valor Econômico), **não de um cronograma publicado pelo
  BCB**. Até 06/10/2026 o BCB não havia publicado comunicado
  oficial com o novo cronograma (Topaz). Até 12/11/2026 não
  havia comunicado do BCB anunciando o início da fase de
  gravames nem um novo prazo oficial (Blog do Bitcoin,
  12/11/2026). A janela do segundo semestre de 2026 está a
  fechar-se sem entrega; qualquer data que circule deve ser
  tratada como estimativa até sair um anúncio no site do BCB.
- Citação nova, do presidente do BCB, Gabriel Galípolo, em
  12/11/2025 (via CNN Brasil, citada no Blog do Bitcoin,
  12/11/2026): após quatro anos, a tecnologia "não se
  revelou viável" e o Drex "não é aquilo que chamamos de
  Central Bank Digital Currency tradicional".

### 4. O que não foi verificado nesta ronda

- **Relatório da fase 2:** previsto pela imprensa de
  novembro de 2025 para o "início de 2026"; segue "em
  construção" na página do BCB na última verificação
  independente (20/11/2026). Verificação ao vivo em
  07/12/2026 bloqueada (acesso a `bcb.gov.br` pendente de
  aprovação do usuário) — re-verificar na próxima volta.
- **Relatório semestral ao TCU:** o Acórdão 288/2026
  determinou relatórios semestrais do BCB; o primeiro venceria
  cerca de agosto de 2026. Nenhum registro público encontrado
  de envio ou publicação. Em aberto.
- **R$ 10 bilhões/ano** de custo das ineficiências no registro
  e na verificação de garantias, atribuído ao BCB: **uma só
  fonte** (Inovativos, artigo de opinião, ~jul/2026), sem
  segunda fonte encontrada. **Não citado como fato.**
- **Criptografia homomórfica com "50 vezes" mais
  complexidade computacional** nos pilotos: mesma fonte única
  (Inovativos), sem verificação. **Não citado como fato.**

### 5. Adjacências: o ecossistema dos gravames move-se sem o Drex

- **CVM:** instituiu em julho de 2026 um Grupo de Trabalho
  de Tokenização (GTT) e, em outubro de 2026, um programa
  piloto para testar emissão, negociação e liquidação de
  valores mobiliários em redes de registro distribuído
  (Cartório Gaúcho, 26/11/2026).
- **Registro público como candidato a concentrador:** artigo
  do setor notarial (Cartório Gaúcho, 26/11/2026, republicado
  em Migalhas) propõe o Registro de Títulos e Documentos
  (RTD), via Operador Nacional (ON-RTDPJ-SERP) e a Central
  Nacional de Garantias e de Direitos sobre Bens Móveis (CNG,
  Provimento CNJ 242/26), como base para a reconciliação de
  gravames pretendida pelo BCB. É uma tese do setor, não uma
  decisão do BCB — citada com atribuição.
- **Congresso:** em 2026 a Comissão de Desenvolvimento
  Econômico da Câmara aprovou o **PL 3.341/2024**, que proíbe
  a extinção do papel-moeda em substituição à moeda digital;
  ainda será analisado, em caráter conclusivo, pelas comissões
  de Finanças e Tributação e de Constituição e Justiça e de
  Cidadania. Foi também anunciada uma PEC para condicionar a
  criação de CBDC à aprovação por maioria qualificada do
  Congresso (sem número divulgado) (Jusdocs, 29/06/2026).

### Leituras para o projeto (não são fatos do BCB)

- **A dependência do Drex continua a não existir.** A
  entrega de gravames, mesmo que saia, é uma infraestrutura
  de bastidor entre instituições, não um livro-razão de
  depósitos. A camada de prova do BankProof assenta sobre os
  sistemas existentes dos bancos (Open Finance, reportes ao
  estilo SGS) — confirmado pela segunda volta.
- **O problema dos gravames é um problema de prova de
  passivo por outro nome.** Verificar se um bem já está
  onerado é verificar um estado (o bem está livre ou
  comprometido?) sem expor o conjunto dos estados — a mesma
  estrutura do problema do BankProof, aplicada a garantias em
  vez de depósitos. E a candidatura do RTD/CNG mostra que o
  ancoradouro futuro pode ser um registro público, não um
  livro-razão de CBDC.
- **O silêncio do RIG é um aviso metodológico.** Um documento
  oficial aprovado em março de 2026 omite um desligamento de
  novembro de 2025. Um registo de prova que dependesse de
  relatórios oficiais herdaria esse atraso; o desenho do
  BankProof (re-buscar e registar revisões, como fizeram as
  rondas 13 e 14 com o SGS e o MED) é o correto.
- **A reciclagem do chamamento é um aviso sobre fontes.**
  Artigos com data de 2026 podem descrever fatos de 2024. A
  regra "verificar cada número" vale também para a data de
  cada fonte secundária.

### Referências desta seção

- Banco Central do Brasil (2026), *Relatório Integrado 2025*
  (RIG 2025), aprovado pelo GRC, Voto 179/2026-GRC, de
  24/03/2026, pp. 102–104 (seção 3.2, h) e Carta do
  Presidente — lido diretamente em
  `bcb.gov.br/content/publicacoes/rig/RIG-2025.pdf` nesta
  ronda.
- Legismap, "BC publica regulamento para segunda fase do
  Piloto Drex. Inscrições serão de 14/10 a 29/11" — fonte: BC,
  em 10/10/2024 (Resolução BCB 423/2024; Voto 66/2024-BCB).
- Info Dinheiro (out–nov/2026) e Mundo do Bitcoin
  (out–nov/2026), sobre o suposto chamamento de 2026 — citados
  apenas como origem da discrepância, resolvida como
  reciclagem do chamamento de 2024.
- Jusdocs (29/06/2026), "DREX em 2026: o que mudou e as
  implicações jurídicas" — LIFT Day (mar/2026); PL 3.341/2024;
  base legal (CF art. 164; Lei 4.595/1964; Lei 14.478/2022;
  LC 105/2001; LGPD).
- Azify (25/08/2026), "O futuro do Drex: o que o Real Digital
  muda para fintechs e empresas" — LIFT Day (mar/2026);
  gravames no 2º sem/2026.
- Blog do Bitcoin (12/11/2026), "Drex: o que é o real digital
  e o que mudou em 2026" — nenhuma entrega até 12/11/2026;
  citação de Galípolo (12/11/2025, via CNN Brasil).
- Topaz (blog, 2026), "Blockchain: o que é e usos no setor
  financeiro" — até 06/10/2026, nenhum comunicado oficial com
  novo cronograma.
- Cartório Gaúcho (26/11/2026), "Quem garante o lastro? O
  Registro de Títulos e Documentos como concentrador oficial
  dos ônus sobre bens móveis para a tokenização e a
  reconciliação de gravames" (republicado em Migalhas) — GTT
  Tokenização da CVM (jul/2026); programa piloto CVM
  (out/2026); RTD/CNG, Provimento CNJ 242/26.
- Investidor10 e JornalBits (consultas de 20/11/2026) — fases
  encerradas; relatório da fase 2 "em construção".
- Inovativos (~jul/2026), "O Brasil tem a infraestrutura.
  Falta o arcabouço..." — citado apenas como fonte única não
  verificada (R$ 10 bi/ano; criptografia homomórfica 50×).

## 10.14 Terceira volta SGS (dez/2026): nenhum mês novo; a reconstrução C/D/R1/R2 passa a quatro meses e ganha fonte publicada

Fonte primária: **Banco Central do Brasil, SGS**, séries
consultadas diretamente na API do BCB
(`api.bcb.gov.br/dados/serie/bcdata.sgs.{código}/dados`) em
07/12/2026. Log completo:
`docs/research/2026-12-07-round-22.md`.

### Nenhum mês novo — e nenhuma revisão

A última observação continua sendo **outubro de 2026** em
todas as séries verificadas: fim de período (27791 M1,
27810 M2, 27813 M3, 27815 M4, 1788 base restrita, 7534 K),
médias nos dias úteis (27788 M1, 1785 base, 27786 PMPP,
27787 DV, 1783 circulação, 1784 reservas) e coeficientes
(7530–7533). Os valores de outubro são **idênticos** aos das
rondas 02 e 13 — nenhuma revisão desde a nota de imprensa
de 27/11/2026. A próxima divulgação (dados de novembro de
2026) é esperada para **28/12/2026**: o calendário económico
MQL5 lista a divulgação do BCB (bank lending / estatísticas
monetárias) para 28 dez 2026, 11:30 GMT, e o seu histórico
reproduz as datas efectivas das divulgações anteriores
(27 nov, 29 out, 29 set 2026). É uma fonte secundária — a
data é esperada, não confirmada pelo BCB — mas é a primeira
data concreta para a próxima divulgação; a ronda
correspondente actualiza o §10.8.

A série M1 com ajuste sazonal (SGS 27841) continua um mês
atrás das demais: última observação setembro de 2026
(R$ 650.724.890 mil), sem avanço desde a ronda 13.

### A reconstrução dos coeficientes, estendida a julho–agosto de 2026

A ronda 13 verificou as definições reconstruídas de C, D,
R1 e R2 em setembro e outubro de 2026. Esta ronda estende a
verificação a **julho e agosto de 2026** (médias nos dias
úteis, R$ mil):

| Série (média) | SGS | Jul/2026 | Ago/2026 |
|---|---|---|---|
| M1 | 27788 | 643.819.315 | 639.887.951 |
| Base restrita | 1785 | 434.618.310 | 433.628.818 |
| PMPP | 27786 | 338.165.468 | 335.627.056 |
| Depósitos à vista | 27787 | 305.653.847 | 304.260.894 |
| Papel-moeda em circulação | 1783 | 383.305.600 | 381.398.933 |
| Reservas bancárias | 1784 | 51.312.710 | 52.229.886 |
| C / D / R1 / R2 / K | 7530–7534 | 0,53 / 0,47 / 0,15 / 0,17 / 1,48 | 0,52 / 0,48 / 0,15 / 0,17 / 1,48 |

Verificação aritmética (valores calculados vs publicados):

- Jul: C = 0,5252 → 0,53; D = 0,4748 → 0,47; R1 = 0,1477
  → 0,15; R2 = 0,1679 → 0,17; K = 643,82/434,62 = 1,4813
  → 1,48. Consistências exactas a R$ 1 mil: PMPP + DV = M1;
  circulação + reservas = base. Identidade
  K = 1/(C + D·(R1+R2)) = 1,4813 — exacta.
- Ago: C = 0,5245 → 0,52; D = 0,4755 → 0,48; R1 = 0,1504
  → 0,15; R2 = 0,1717 → 0,17; K = 1,4757 → 1,48.
  Consistências a R$ 1 mil de arredondamento (PMPP + DV −
  M1 = −1; circulação + reservas − base = +1 — a única
  discrepância de R$ 1 mil encontrada em quatro meses).
  Identidade exacta: 1,4757.

Dois pontos novos: **(i)** agosto é o mês em que a
repartição C/D vira (0,52/0,48, contra 0,53/0,47 nos outros
três meses) — a reconstrução captura a viragem, o que
reforça que as fórmulas são as do BCB e não um ajuste a
dois meses; **(ii)** com os coeficientes publicados
arredondados, a identidade dá 1,4697 em julho e 1,4846 em
agosto (contra 1,48 publicado) — o resíduo de
arredondamento muda de sinal entre os meses, como esperado
de arredondamento a duas casas. A reconstrução está agora
verificada em **quatro meses consecutivos** (jul–out/2026),
20 acertos independentes a duas casas decimais.

### A formulação do BCB, agora com fonte publicada

A ronda 13 registou que o texto de metadados do BCB não
detalha as fórmulas de R1/R2 e que as definições eram
reconstrução verificada por aritmética. Esta ronda encontra
a formulação escrita numa fonte publicada: "Oferta de Moeda
e Seus Agregados" (2024/II, textos seleccionados, resumidos
e adaptados) apresenta-a como **"Formulação específica,
usada pelo Banco Central do Brasil para o Multiplicador
Monetário (Bancário)"** — C = PMPP/M1; D = Dv/M1;
R1 = Cx/Dv (encaixe); R2 = RB/Dv (reservas bancárias);
k = 1/(C + D(R1 + R2)) — exactamente as definições
reconstruídas na ronda 13. É uma fonte didáctica
secundária, não uma publicação do BCB, mas é independente
da reconstrução e coincide com ela termo a termo; o estatuto
das definições no §10.11 passa de "reconstrução verificada
por aritmética" a "reconstrução verificada por aritmética
em quatro meses **e** confirmada por fonte publicada".

Nuance a registar: outra fonte didáctica ("Funções da Moeda
no Sistema Financeiro", ed. dez/2022) decompõe as reservas
em três parcelas — r1 = encaixe/DV, r2 = depósitos
voluntários/DV, r3 = compulsórios/DV — enquanto o R2
publicado pelo BCB é a reserva total no BCB (compulsória +
voluntária) sobre DV: a verificação em quatro meses usa
R2 = reservas bancárias totais (SGS 1784) / DV e reproduz
o valor publicado em todos os meses. Quem usar a variante
de três parcelas não deve compará-la directamente com o R2
do SGS.

O documento metodológico do BCB ("Práticas de compilação",
metadados SDDS de 2002) continua a definir o K apenas
genericamente; as páginas de metadados consultadas
(www4.bcb.gov.br, série mg188p, sobre haveres da autoridade
monetária) confirmam que "Práticas de compilação" é o nome
da secção do sumário metodológico SDDS, não um documento
separado sobre o multiplicador. Os metadados CKAN das
séries 7530–7534 (consultados de novo nesta ronda) repetem
a definição genérica do K sem detalhar R1/R2. Item aberto
da ronda 13 parcialmente resolvido pela fonte publicada
acima; a citação directa de um documento do BCB com as
fórmulas continua por localizar.

### A divergência do TradingEconomics, precisada — e uma hipótese excluída

Re-checagem (página TE "Brazil Money Supply M1", rastreada
em 05/12/2026): out/2026 R$ 653.296 mi; set/2026
R$ 654.222 mi — inalterados desde a ronda 13. Diferenças
exactas face ao SGS 27791: **out +R$ 2.608.071 mil; set
+R$ 2.607.579 mil**. Correcção ao §10.11: a diferença não é
"exactamente R$ 2.608 mi nos dois meses" — difere em
R$ 492 mil entre setembro e outubro. O M0, o M2 e o M3 do
TE coincidem exactamente com o SGS; só o M1 diverge.

Teste novo: os valores do TE não correspondem a nenhuma
observação do SGS 27791 nos últimos 14 meses (set/2025–
out/2026, valores entre R$ 611,8 bi e R$ 665,6 bi; o TE
marca 653,296 e 654,222). Excluída, portanto, a hipótese de
o TE exibir o M1 de outro mês (safra trocada). Restam em
aberto: **(a)** safra pré-revisão — o M1 de setembro pode
ter sido revisto para baixo na divulgação de 27/11/2026 e
o TE não incorporou a revisão (só explicaria setembro);
**(b)** componente extra somado pelo TE e excluído do SGS
"Novo"; **(c)** o TE reproduz a tabela da nota de imprensa
do BCB, que pode divergir da série SGS "Novo" (a ligação
para o PDF da nota, no espelho pubt.io da divulgação de
27/11/2026, chega sem o endereço do ficheiro — não foi
possível conferir a tabela da nota nesta ronda). O SGS
directo continua sendo a fonte de registro.

### Leituras para o projeto

- Quatro meses de verificação da decomposição C/D/R1/R2
  tornam-na sólida o suficiente para usar como referência
  metodológica no desafio formal: a identidade
  K = 1/(C + D·(R1+R2)) e as definições dos coeficientes
  podem ser citadas no verificador Python (ou na sua
  documentação) como a decomposição oficial do multiplicador
  brasileiro, com a ressalva de que a fonte publicada é
  didáctica e a citação directa do BCB continua por
  localizar.
- A divergência TE é um segundo aviso, agora quantificado
  com precisão: um agregador secundário pode divergir da
  fonte primária em ~R$ 2,6 bi durante meses sem que nada no
  seu próprio sítio o denuncie — e o erro não é uma safra
  trocada nem um mês trocado. Uma prova de passivos que
  dependesse de agregadores herdaria esse erro; a regra
  "fonte primária directa" (§10.11) mantém-se.

### Referências desta seção

- Banco Central do Brasil, SGS — séries 27791, 27810, 27813,
  27815, 1788, 7534, 27788, 1785, 27786, 27787, 1783, 1784,
  7530–7533 (últimas 4 observações consultadas via API em
  07/12/2026; última observação 01/10/2026, sem revisão);
  série 27841 (M1 com ajuste sazonal, última observação
  01/09/2026); série 27791, últimas 14 observações
  (set/2025–out/2026) para o teste da divergência TE.
- Banco Central do Brasil, Portal de Dados Abertos (CKAN) —
  metadados das séries 7530–7534 e dos conjuntos "Meios de
  pagamento — M1" (consultados de novo em 07/12/2026);
  listagem dos conjuntos M1 confirma que só existe a série
  "Novo" (27791) — nenhuma série antiga de M1 para comparar.
- Banco Central do Brasil, "Séries Temporais — Metadados"
  (www4.bcb.gov.br, actualização 02/10/2002), pág. mg188p —
  "Práticas de compilação" é a secção do sumário metodológico
  SDDS, não um documento separado sobre o multiplicador.
- MQL5, calendário económico, "BCB Bank Lending m/m" —
  próxima divulgação 28 dez 2026, 11:30 GMT; histórico com
  as datas efectivas 27 nov, 29 out, 29 set 2026 (fonte
  secundária; data esperada, não confirmada pelo BCB).
- "Oferta de Moeda e Seus Agregados" (2024/II, textos
  seleccionados, resumidos e adaptados) — "Formulação
  específica, usada pelo Banco Central do Brasil para o
  Multiplicador Monetário (Bancário)": C = PMPP/M1,
  D = Dv/M1, R1 = Cx/Dv, R2 = RB/Dv,
  k = 1/(C + D(R1+R2)) (fonte didáctica secundária).
- "Funções da Moeda no Sistema Financeiro" (ed. dez/2022) —
  variante de três parcelas (r1 encaixe, r2 voluntário,
  r3 compulsório) — citada apenas para a nuance R2.
- TradingEconomics, "Brazil Money Supply M1" (página
  rastreada em 05/12/2026): out/2026 R$ 653.296 mi;
  set/2026 R$ 654.222 mi; M0/M2/M3 coincidem com o SGS
  (fonte secundária; diverge do SGS só no M1 — ver acima).
- Banco Central do Brasil (via Public) (27/11/2026), "BC
  divulga Estatísticas Monetárias e de Crédito à imprensa" —
  espelho pubt.io consultado em 07/12/2026; ligação para o
  PDF da nota sem endereço recuperável (hipótese (c) da
  divergência TE por verificar).

## 10.15 Terceira volta MED/SPI (dez/2026): nenhum mês novo; recorde diário de 330,5 milhões; a recuperação do MED 2.0 em 2026

Fonte primária: Banco Central do Brasil, séries de dados
abertos (Olinda), coletadas diretamente da API do BCB em
07/12/2026 — `EstatisticasFraudesPix` (58 meses, jan/2022–
out/2026), `PixDisponibilidadeSPI` (69 meses, fev/2021–
out/2026, série completa desta vez), `PixInterrupcaoSPI` e
`PixLiquidadosAtual` (série diária de Pix liquidados no SPI,
03/11/2020–06/12/2026, 2.225 dias). Log completo:
`docs/research/2026-12-07-round-23.md`. Arquivos brutos em
`hidden_files/` (goal workspace).

### Nenhum mês novo — e desta vez nenhuma revisão

Nove horas depois da coleta da ronda 14, nem o MED nem a
disponibilidade do SPI ganharam um mês novo: a última
observação continua a ser **outubro de 2026**. A novidade
desta ronda é a ausência de novidade na própria série: a
coleta é **idêntica, campo a campo, à da ronda 14** — zero
revisões em 58 meses, contra as revisões ligeiras registadas
na ronda 14 (4 contestações, dezenas de marcações). A
conclusão da ronda 14 mantém-se: os dados de novembro de
2026 só são esperados para o fim de dezembro. A série é um
retrato vivo, mas desta vez o retrato não se moveu.

### A recuperação melhora com o MED 2.0 — primeira comparação limpa antes/depois

Somando directamente a série do BCB, a taxa de devolução do
valor aceite em contestações (devolvido integral + parcial ÷
valor aceite) foi:

| Período | Valor aceite | Devolvido | Taxa |
|---|---|---|---|
| 2025 (ano) | R$ 7,77 bi | R$ 0,70 bi | **8,96%** |
| jan–out/2026 | R$ 6,49 bi | R$ 0,86 bi | **13,18%** |
| jan/2022–out/2026 | R$ 28,32 bi | R$ 2,67 bi | 9,44% |

2026 é o primeiro ano completo do MED 2.0 (obrigatório desde
02/02/2026, Res. BCB 493/2025): a taxa de recuperação subiu
**4,2 pontos percentuais** face a 2025 — de ~9% para ~13%.
É a primeira comparação antes/depois que a série permite, e
vai no sentido esperado do rastreio alargado (seguir o
dinheiro pelas contas seguintes, em vez de parar na primeira
conta). O valor absoluto devolvido em dez meses de 2026
(R$ 0,86 bi) já supera o ano inteiro de 2025 (R$ 0,70 bi),
apesar de 2026 ter menos valor aceite. Duas cautelas: a
série termina em outubro de 2026, por isso a comparação é
2025 completo contra jan–out/2026; e a taxa continua baixa
em absoluto — **de cada R$ 100 aceites em contestações, R$
87 não voltam**. Nota de verificação — **resolvida na
quarta volta (§10.18)**: o "9,3% em 2025" vem da
apresentação do próprio BCB, *Aprimoramentos no Mecanismo
Especial de Devolução — MED 2.0* (Circuito Pix, dia 1,
14/10/2025): "Em 2025, foram recuperados em média 9,3% do
valor contestado". É um número parcial do ano, com os dados
disponíveis em outubro de 2025: a soma directa da série
aberta dá **9,29% para jan–ago/2025** (o último mês completo
publicado quando a apresentação foi feita — a série é
publicada 30 dias após o fim do mês) e 8,96% para o ano de
2025 completo. A discrepância era um problema de janela,
não de método.

### Novo recorde diário: 04/12/2026 — 330,5 milhões de Pix

A série diária confirma, a partir da fonte primária, o
recorde anunciado pelo BCB em 07/12/2026 (UOL, CNN Brasil):
**sexta-feira, 04/12/2026 — 330.506.576 Pix interbancários
liquidados, R$ 188,19 bilhões** (R$ 188,2 bi na nota do BCB).
É o maior dia da série desde o lançamento do Pix. A cadeia
de recordes de 2026: 04/09 (318.116.744; R$ 186,90 bi) →
06/11 (319.678.792; R$ 180,53 bi) → 04/12 (330.506.576;
R$ 188,19 bi). Os **seis maiores dias da série são todos
sextas-feiras** — 04/12/2026, 06/11/2026, 04/09/2026,
05/12/2025, 07/08/2026, 05/06/2026 — o padrão de dia de
pagamento semanal, não um evento isolado. O recorde de
**valor** continua a ser 19/12/2025 (R$ 193,4 bi): o recorde
de quantidade não é recorde de valor. Dezembro de 2026
(parcial, 1–6 dez): 1,69 bilhão de Pix; 2026 até 06/12 soma
77,99 bilhões interbancários.

### Pix aos seis anos — e a distinção total vs. interbancário

Na nota dos seis anos do Pix (16/11/2026), o BCB informou:
**154 milhões de usuários pessoas físicas (89% da
população adulta) e 14 milhões de pessoas jurídicas ativas**
em outubro de 2026; **mais de 1 bilhão de chaves**
cadastradas em 2026; **76 bilhões de transações de jan–out/2026
(+17,6%)**; e transações pessoa física → pessoa jurídica a
**45% do total** em outubro de 2026 (em 2020, 85% eram
pessoa → pessoa). O Relatório de Cidadania Financeira, citado
na nota, regista 96,4% dos adultos com conta bancária e 88%
de usuários ativos no SFN. Um ponto de método que esta ronda
fecha: os **76 bilhões de jan–out/2026 são o total do
arranjo** (inclui Pix dentro da mesma instituição); a série
diária do SPI conta só o Pix **interbancário** — 69,02
bilhões no mesmo período, ou **90,8%** do total. Em 2025 a
proporção foi 71,32 bi interbancários de 79,8 bi totais
(**89,4%**). Quem usar a série do SPI como denominador (como
o §10.12 faz para o "por 100 mil") está a usar ~90% do
arranjo — correcto para a taxa de fraude, mas não é o total
do Pix.

### MED 2.0: detalhes operacionais que faltavam

Duas peças da operação do MED 2.0 em 2026, a partir de
fontes secundárias convergentes (guias revistos em
03/12/2026; artigos de advogados de 05/12/2026):

- **Instrução Normativa BCB nº 766 (01/09/2026)** — quem
  recebeu um Pix legítimo e teve o valor devolvido por uma
  contestação falsa passou a ter **80 dias** (eram 30) para
  contestar a devolução, contados da devolução. O prazo da
  vítima continua a ser 80 dias a contar da transferência.
- **Entrada em produção faseada** — o MED 2.0 está em
  produção desde **11/05/2026**; uma etapa de comunicação
  entre as instituições foi adiada para **26/10/2026** (BCB,
  agosto de 2026, via Agência Brasil), sem efeito para o
  usuário. A obrigatoriedade formal é de 02/02/2026, mas a
  operação plena só chegou ao longo do ano — o que ajuda a
  ler a subida da taxa de recuperação como um efeito
  gradual, não como um salto de fevereiro.

A comunicação sobre marcações de suspeita de fraude prevista
para 01/02/2027 (agenda do Fórum Pix, §10.12) continua por
confirmar no texto da norma. Nada de novo sobre a causa do
evento de indisponibilidade de outubro de 2025 (§10.12):
o endpoint de eventos do BCB continua a reter só os últimos
3 meses e a única interrupção registada é a de 22/08/2026
(10m55s).

### Leituras para o projeto

- A subida da taxa de recuperação de 9% para 13% é a
  primeira evidência quantitativa de que o rastreio alargado
  do MED 2.0 muda o resultado — mas 87% do valor aceite
  continua por devolver. A camada de fraude da prova deve
  registar a taxa de recuperação como ela é, não como o
  mecanismo promete: um MED que devolve 13% não é uma
  garantia de ressarcimento, é um mecanismo de mitigação
  parcial, e a prova deve dizer isso.
- O recorde de 330,5 milhões num dia, num sistema que
  liquida em tempo real sem descoberto, é também um dado de
  escala para a prova: o trilho processa ~3.800 Pix por
  segundo em média nesse dia de pico. Uma prova de passivos
  que dependesse de verificar transação a transação no trilho
  teria de acompanhar esse ritmo; a prova por compromisso
  (Merkle) existe precisamente para não precisar disso.
- A distinção total vs. interbancário (~90%) é um aviso de
  denominador: qualquer taxa que o projeto publicar tem de
  dizer sobre que universo é calculada, como o §10.12 fez
  para o "por 100 mil".

### Referências desta seção

- Banco Central do Brasil, Olinda — `EstatisticasFraudesPix`
  (58 meses, jan/2022–out/2026), `PixDisponibilidadeSPI`
  (69 meses, fev/2021–out/2026), `PixInterrupcaoSPI`,
  `PixLiquidadosAtual` (2.225 dias, 03/11/2020–06/12/2026),
  coletados diretamente da API em 07/12/2026; arquivos
  brutos em `hidden_files/` (goal workspace). Comparação
  campo a campo com a coleta da ronda 14: zero diferenças.
- Banco Central do Brasil (16/11/2026), nota dos seis anos
  do Pix — 154 mi PF (89% dos adultos), 14 mi PJ, >1 bi de
  chaves, 76 bi jan–out/2026 (+17,6%), P2B 45% em out/2026,
  96,4% dos adultos com conta (Relatório de Cidadania
  Financeira); via Folha de S.Paulo e reproduções (Acontece
  Paraná, Ultra Notícias, Revista Finanças, 16/11–07/12/2026).
- Banco Central do Brasil (07/12/2026), anúncio do recorde
  de 04/12/2026 — 330,5 mi de transações, R$ 188,2 bi; via
  UOL Economia e CNN Brasil (07/12/2026). Valores confirmados
  na série diária do SPI (330.506.576; R$ 188.188.204,21 mil).
- Instrução Normativa BCB nº 766 (01/09/2026) — prazo de 80
  dias para o recebedor contestar devolução indevida; via
  piki.digital (guia revisto em 03/12/2026), Shipay e artigos
  de advogados (Cristiano Emidio, 05/12/2026; Urbano Ribeiro,
  20/11/2026) — fontes secundárias convergentes; o texto da
  norma não foi lido diretamente nesta ronda.
- Banco Central do Brasil (ago/2026), via Agência Brasil —
  MED 2.0 em produção desde 11/05/2026; etapa de comunicação
  adiada para 26/10/2026; via piki.digital (03/12/2026) —
  fonte secundária.

## 10.16 Terceira volta Drex (dez/2026): a janela do 2º semestre fechou-se sem entrega; a página oficial, verificada ao vivo, não menciona gravames nem 2026

**Resultado em resumo:** a janela do 2º semestre de 2026
fechou-se sem entrega. Até 07/12/2026 não há comunicado do
BCB a anunciar a reconciliação de gravames nem novo prazo
oficial, e a **página oficial do Piloto Drex foi verificada
ao vivo nesta ronda (07/12/2026, 21h38 -03)** — fecha o item
em aberto da ronda 15, que fora bloqueado: as duas fases
estão "Encerrada", o relatório da fase 2 segue "em
construção", e a página **não menciona gravames, data de
lançamento ou 2026** (busca por "gravame" e por "2026" sem
resultados). O artigo "Drex já tem data para chegar: estreia
em 2026" é de **19/08/2025** (URL), apenas reexibido por
atualização de 4 dias — reciclagem de declarações de 2025,
o mesmo padrão da ronda 15. No legislativo, o PL 4.212/2025
foi aprovado na CDE em 10/06/2026 e segue para CFT e CCJ;
o PL 3.341/2024 tem situação **conflitante entre fontes**
(não verificada) — **[conflito resolvido na ronda 32 por
cronologia; ver §10.19]**. Na adjacência, a CVM formalizou o
Programa Piloto DLT (Resolução CVM 249, 13–14/10/2026),
com testes de 09/11/2026 ao início de 2027 — sem mencionar
o Drex.

### 1. A página oficial, verificada ao vivo — fecha o item em aberto da ronda 15

Na ronda 15 a verificação ao vivo da página
`bcb.gov.br/estabilidadefinanceira/piloto-drex` foi
bloqueada (acesso ao domínio aguardava aprovação do
usuário). Nesta ronda a página foi lida diretamente pelo
navegador (07/12/2026, 21h38 -03; carregou após um erro
inicial resolvido com recarregamento; nenhuma
interação, nenhum login, nenhum download):

- **Fase 1 (Encerrada)** e **Fase 2 (Encerrada)** — ambas
  encerradas. Na fase 2 consta ainda "Etapa 1: Iniciada —
  Divulgação da lista dos 13 temas selecionados para a
  segunda fase do Piloto Drex". "Inscrições encerradas".
- **Relatório da fase 2: "em construção"** — continua sem
  link, sem título de publicação e sem data. O relatório da
  fase 1 aparece como publicado, com link na página.
- **Nenhuma menção a gravames, a data de lançamento ou a
  novo cronograma.** Busca por "gravame" no texto da página:
  sem resultados. Busca por "2026": sem resultados.
- **Nenhuma declaração de 2026 na página.** As notícias
  listadas são anteriores (ex.: "Banco Central divulga
  diretrizes atualizadas do Projeto-Piloto do Real Digital
  — 2023"; inscrições da segunda fase "até 29 de novembro",
  sem ano indicado).
- A página informa que usuários finais não serão
  participantes, sendo suas operações simuladas, e lista
  como participantes BCB, CVM, STN e instituições
  autorizadas por seu respectivo órgão regulador.

A página oficial é, portanto, um documento **congelado em
2024–2025**: nada nela mudou desde as consultas de
19–25/11/2026 (Vault Capital, Investidor10, JornalBits) e
nada nela aponta para 2026 ou 2027.

### 2. A entrega de gravames não apareceu — a janela do 2º sem/2026 fechou-se

- Até 07/12/2026, **nenhum comunicado do BCB** anuncia o
  início da fase de gravames nem um novo prazo oficial
  (Topaz, até 06/10/2026; Blog do Bitcoin, até 12/11/2026;
  buscas desta ronda, 07/12/2026).
- Topinvest (revisto ~30/11/2026): "Até outubro de 2026,
  o Banco Central não havia anunciado nenhum calendário
  definitivo"; "começaram a surgir por aí boatos de uma
  possível retomada das discussões em 2027" — **boatos de
  fontes de mercado, não data oficial**.
- Wikipedia (Drex, consultada nesta ronda): "Em 2026, o
  projeto permanecia em fase de testes, sem data oficial
  de lançamento ao público" (fonte citada: página "Lançamento
  do Drex" do BCB, consultada em 16/04/2026, arquivada em
  24/04/2026).

**A reciclagem de 2026 — o artigo "estreia em 2026" é de
2025.** O artigo da Tecflow, "Drex já tem data para chegar:
nova moeda digital do Brasil estreia em 2026 com foco no
crédito e sem uso popular imediato", reapareceu nas buscas
como "atualizado há 4 dias" — mas a sua URL é de
**19/08/2025** e o conteúdo cita apenas declarações de
2025 (Galípolo; Fábio Araújo; análise de Fernando Ulrich
em vídeo). Não há nele nenhum fato novo de dezembro de
2026. É o mesmo padrão documentado na ronda 15 para o
"chamamento 2026": **artigos com data de atualização de
2026 podem descrever fatos de 2025**. A regra "verificar
cada número" vale também para a data de cada fonte
secundária — e para a data de cada URL.

### 3. Legislativo: PL 4.212/2025 avança; PL 3.341/2024 em conflito; PEC com texto localizado, sem número

- **PL 4.212/2025** (autoria: Bia Kicis, PL-DF; relator:
  Lafayette de Andrada, PL-MG): estabelece diretrizes para
  a implementação de moedas digitais oficiais no Brasil,
  incluindo o Drex. **Aprovado na Comissão de
  Desenvolvimento Econômico (CDE) em 10/06/2026**; segue
  para a Comissão de Finanças e Tributação (CFT) e depois
  para a Comissão de Constituição e Justiça e de Cidadania
  (CCJC). Fonte: Cointelegraph Brasil (10/06/2026).
- **PL 3.341/2024** (autoria: Julia Zanatta, PL-SC; proíbe
  a extinção do papel-moeda e torna facultativa a adoção
  de CBDC): **situação conflitante entre fontes, não
  verificada.** A ronda 15 registou aprovação na CDE em
  2026 (Jusdocs, 29/06/2026). Um agregador de dezembro de
  2026 (Coinstats, ~01/12/2026) descreve o parecer da
  relatora Bia Kicis — rejeitando o PL 4.068/2020, que
  previa extinguir o dinheiro físico em cinco anos — como
  texto que "agora passará por uma avaliação na CDE",
  o que contradiz a aprovação registada em junho. A
  tentativa de leitura da ficha de tramitação via API de
  dados abertos da Câmara falhou nesta ronda
  (`dadosabertos.camara.leg.br`, destino indisponível) e
  não foi repetida. **Não citar a situação do PL 3.341/2024
  como facto até haver leitura da ficha oficial.**
  **[Correcção da ronda 32, §10.19: o artigo do Coinstats é
  de 27/05/2026, não de ~01/12/2026 — em maio o texto ainda
  iria para a CDE; em junho o Jusdocs registou a aprovação.
  Não há conflito, há cronologia. Situação actual, por
  fontes secundárias: aprovado na CDE em 2026, pendente
  CFT e CCJ. A ficha oficial continua por ler.]**
- **PEC de Zanatta** (contra CBDC sem aval do Congresso):
  o texto foi localizado (Scribd, documento
  CD243829156600, Sala das Sessões, 03/11/2024) — propõe
  acrescentar os §§ 4º e 5º ao art. 164 da CF: criação,
  emissão e circulação de qualquer CBDC ou outro ativo
  digital emitido pela União requer aprovação por maioria
  qualificada nas duas Casas; a extinção forçada do
  papel-moeda é vedada, salvo se aprovada por dois terços
  dos membros de cada Casa. **O número da PEC continua não
  verificado** (a ronda 15 já o registava em aberto).
- O PL 4.068/2020 (Reginaldo Lopes, PT-MG) — extinção do
  papel-moeda em até cinco anos — é o projeto que o parecer
  de Bia Kicis rejeita; a relatoria defende o PL 3.341/2024
  como via de proteção do dinheiro físico.

### 4. Adjacência verificada: a CVM formalizou o piloto de tokenização — sem o Drex

Enquanto o Drex não entrega, a tokenização avança por
outra via institucional, e os fatos são verificáveis:

- **Resolução CVM 249** (13/10/2026, publicada no DOU em
  14/10/2026): institui, em caráter experimental, o
  **Programa Piloto DLT CVM** — emissão, oferta,
  distribuição, negociação, escrituração, custódia,
  depósito centralizado e liquidação de valores mobiliários
  em redes DLT, com **tokens de teste e dados fictícios
  apenas** (vedados investidores reais, valores mobiliários
  reais, recursos financeiros reais e dados pessoais, salvo
  anonimizados ou sintéticos).
- **GTT Tokenização** (Portaria CVM/PTE 177, 17/07/2026;
  14 componentes organizacionais; coordenação SDE/SSE):
  entregou a minuta em 15/09/2026; frente
  regulatória/normativa com status **ENTREGUE**; 11
  propostas de pilotos recebidas; atas até 09/11/2026.
- **Prazos:** propostas de rede de teste até 06/11/2026;
  testes de 60 dias contados de 09/11/2026, prorrogáveis
  por até 30 dias — **até o início de 2027**.
- **Agenda Regulatória 2026** da CVM, atualizada em
  17/11/2026, formaliza a inclusão da tokenização e do
  Programa Piloto DLT (Resolução CVM 249, aprovada pelo
  Colegiado em 14/10/2026).
- **Ponto que importa para o projeto:** a Resolução CVM
  249 **não menciona o Drex nem moeda tokenizada**; a
  entrega contra pagamento no piloto será testada com
  tokens representativos de recursos fictícios (Capital
  Aberto, 11/2026). Em operações reais, a liquidação
  dependeria das iniciativas do BCB sobre dinheiro
  tokenizado — ou seja, do Drex que não entregou.
- **ANBIMA:** piloto próprio de rede DLT coordenada, com
  39 candidaturas (11 sell-side, 7 buy-side, 21 instituições
  ou consórcios); propostas abertas em dezembro de 2026;
  simula o ciclo completo de fundos tokenizados e
  debêntures (ainvest, ~set/2026).
- **RTD:** artigo do IRTDPJ Brasil (26/11/2026, via
  Migalhas) confirma que a plataforma de testes DLT do
  Drex foi desligada em nov/2025 e que a prioridade passou
  a ser a reconciliação de gravames — e defende o Registro
  de Títulos e Documentos como concentrador dos ônus sobre
  bens móveis (tese setorial, citada com atribuição).

### 5. O que continua não verificado

- **Primeiro relatório semestral do BCB ao TCU** (Acórdão
  288/2026-Plenário, sessão 11/02/2026, TC 008.229/2024-4,
  relator Min. Jhonathan de Jesus): **segunda busca sem
  registro público** (a primeira foi na ronda 15). A
  ficha-síntese do acórdão confirma a determinação
  (relatórios semestrais + cópias dos relatórios de fim de
  cada fase); nenhum envio ou publicação foi encontrado.
  **[Terceira busca sem registo público na ronda 32;
  ver §10.19.]**
- **R$ 10 bi/ano de ineficiências de garantias e o "50×"
  da criptografia homomórfica** (Inovativos, ~jul/2026):
  **continua fonte única, opinião — não citar como facto.**
  Números vizinhos encontrados nesta ronda são **coisas
  diferentes** e não confirmam a estimativa: o BCB
  bloqueou **mais de R$ 10 bi em operações suspeitas no
  crédito rural em cinco anos** (divulgado 23/11/2026, via
  AJN1); a Febraban registou **R$ 10,1 bi de prejuízo com
  golpes em 2024** (+17% vs 2023). A coincidência do
  "R$ 10 bi" é um risco de confusão, não uma confirmação.
- **Situação do PL 3.341/2024** (ver §3) e **número da PEC**
  (ver §3).
- **Texto da IN BCB 766** (segue por ler diretamente;
  fontes secundárias convergentes desde a ronda 23).

### Leituras para o projeto (não são fatos do BCB)

- A página oficial congelada é a prova mais limpa do
  padrão que o projeto já documentou duas vezes: **o
  silêncio oficial é um dado**. O Drex não tem comunicado
  de lançamento, não tem relatório da fase 2, não tem
  menção a gravames na sua própria página — e, mesmo
  assim, artigos de 2025 reexibidos em dezembro de 2026
  anunciam "estreia em 2026". Um sistema de prova que
  dependesse de imprensa herdaria esse ruído; um sistema
  que lê a fonte primária e regista a ausência não herda.
- A CVM mostra o contraste: **o piloto que existe é o
  que publica norma, prazo e atas**. Resolução 249, GTT
  com atas numeradas, 11 propostas, testes com data de
  início e fim. A diferença entre o Drex e o piloto DLT
  da CVM não é de tecnologia — é de publicação. É por
  isso que a prova do BankProof assenta em compromissos
  publicados e verificáveis, não em declarações.
- O fato de a Resolução CVM 249 **não mencionar o Drex**
  é, em si, um dado de arquitetura: a liquidação de valores
  mobiliários tokenizados está a ser testada com tokens
  fictícios de recursos, sem moeda tokenizada de banco
  central. Se o Drex voltar, ele entra como peça que
  falta; se não voltar, o mercado testa sem ele. A prova
  de passivos do BankProof não pode depender de nenhuma
  das duas hipóteses — assenta sobre os sistemas existentes
  dos bancos, como já concluiu a ronda 15.

### Referências desta seção

- Banco Central do Brasil, página oficial do Piloto Drex
  (`bcb.gov.br/estabilidadefinanceira/piloto-drex`) —
  **lida diretamente pelo navegador em 07/12/2026,
  21h38 -03**: fases 1 e 2 "Encerrada"; relatório da fase 2
  "em construção"; sem menção a gravames, lançamento ou
  2026; notícias anteriores a 2026.
- Tecflow (19/08/2025, atualizado ~03/12/2026), "Drex já
  tem data para chegar: nova moeda digital do Brasil
  estreia em 2026..." — lido integralmente; conteúdo de
  2025 (Galípolo; Fábio Araújo; Fernando Ulrich), sem fato
  novo de dezembro de 2026.
- Topinvest (revisto ~30/11/2026), "Drex: o que é e como
  funciona o projeto do real digital" — sem calendário
  definitivo até out/2026; boatos de retomada em 2027
  (fontes de mercado, não oficiais).
- Wikipedia, "Drex" — "Em 2026, o projeto permanecia em
  fase de testes, sem data oficial de lançamento ao
  público"; fonte citada: página "Lançamento do Drex" do
  BCB, consultada em 16/04/2026.
- Cointelegraph Brasil (10/06/2026), "Comissão da Câmara
  aprova criação do DREX, o Real Digital do Banco Central
  do Brasil" — PL 4.212/2025 aprovado na CDE; segue para
  CFT e CCJC.
- Coinstats (publicado 27/05/2026 — data corrigida na ronda
  32; ver §10.19), "Relatora rejeita fim do dinheiro
  impresso..." — parecer de Bia Kicis sobre o PL 4.068/2020;
  "passará por uma avaliação na CDE" (maio de 2026);
  **o conflito com a aprovação do PL 3.341/2024 na CDE
  registada na ronda 15 resolveu-se por cronologia**.
- Scribd, "PROPOSTA DE EMENDA À CONSTITUIÇÃO" (Julia
  Zanatta e outros, Sala das Sessões, 03/11/2024,
  CD243829156600) — texto da PEC: §§ 4º e 5º ao art. 164
  da CF; número da PEC não verificado.
- Comissão de Valores Mobiliários (17/11/2026), "Colegiado
  da CVM aprova alteração da Agenda Regulatória 2026" —
  tokenização e Programa Piloto DLT formalizados
  (gov.br/cvm).
- Comissão de Valores Mobiliários, página do GTT
  Tokenização (modificada 16/11/2026) — Portaria CVM/PTE
  177 (17/07/2026); Resolução CVM 249 (13/10/2026);
  11 propostas; frente regulatória ENTREGUE; atas até
  09/11/2026 (gov.br/cvm).
- Mattos Filho, Boletim de Companhias Abertas (dez/2026)
  — Resolução CVM 249 (DOU 14/10/2026); testes de 60 dias
  a partir de 09/11/2026, prorrogáveis por 30 dias; só
  tokens de teste e dados fictícios.
- Capital Aberto (11/2026), "Piloto da CVM testa
  tokenização, mas deixa dúvidas jurídicas" — Resolução
  CVM 249 não menciona o Drex nem moeda tokenizada; DvP
  com tokens fictícios de recursos.
- IRTDPJ Brasil (26/11/2026, via Migalhas), "Quem garante
  o lastro? O Registro de Títulos e Documentos..." — DLT
  do Drex desligada em nov/2025; prioridade: gravames;
  tese do RTD como concentrador.
- Tribunal de Contas da União, Acórdão 288/2026-Plenário
  (sessão 11/02/2026, TC 008.229/2024-4, relator Min.
  Jhonathan de Jesus) — ficha-síntese; determinação de
  relatórios semestrais; segundo busca sem registro
  público de envio (rondas 15 e 24).
- BS Finances (23/11/2026), "BC barra R$ 10 bi por fraude
  no crédito rural" — mais de R$ 10 bi bloqueados em cinco
  anos (via AJN1); citado apenas como número vizinho, não
  como confirmação da estimativa de ineficiências.
- Validato (26/11/2026), "O que o compartilhamento de dados
  sobre fraudes e o MED 2.0 não resolvem sozinhos..." —
  Febraban: R$ 10,1 bi de prejuízo com golpes em 2024
  (+17%); citado apenas como número vizinho; MED 2.0
  obrigatório desde 02/02/2026 (apontador para a próxima
  volta MED/cibersegurança).

## 10.17 Quarta volta SGS (dez/2026): nenhum mês novo; a reconstrução passa a seis meses; a data de 28/12 ganha segunda confirmação

Fonte primária: **Banco Central do Brasil, SGS**, séries
consultadas diretamente na API do BCB
(`api.bcb.gov.br/dados/serie/bcdata.sgs.{código}/dados`) em
08/12/2026. Log completo:
`docs/research/2026-12-08-round-30.md`.

### Nenhum mês novo — e nenhuma revisão

A última observação continua sendo **outubro de 2026** em
todas as séries verificadas: fim de período (27791 M1,
27810 M2, 27813 M3, 27815 M4, 1788 base restrita, 7534 K)
e médias nos dias úteis (27788 M1, 1785 base, 27786 PMPP,
27787 DV, 1783 circulação, 1784 reservas). Os valores de
outubro são **idênticos** aos das rondas 02, 13 e 22 —
nenhuma revisão desde a nota de imprensa de 27/11/2026.
Fim de período, out/2026 (sem alteração): base
438.019.276; M1 650.687.929; M2 7.910.949.081; M3
14.266.116.876; M4 16.173.898.265; K 1,47 (R$ mil, exceto
K). A série M1 com ajuste sazonal (SGS 27841) continua um
mês atrás das demais: última observação setembro de 2026
(R$ 650.724.890 mil), sem avanço desde a ronda 13.

### A reconstrução dos coeficientes, estendida a maio–junho de 2026

A ronda 22 verificou as definições reconstruídas de C, D,
R1 e R2 em julho–outubro de 2026. Esta ronda estende a
verificação a **maio e junho de 2026** (médias nos dias
úteis, R$ mil):

| Série (média) | SGS | Mai/2026 | Jun/2026 |
|---|---|---|---|
| M1 | 27788 | 633.738.427 | 646.820.557 |
| Base restrita | 1785 | 424.785.548 | 433.945.212 |
| PMPP | 27786 | 328.934.133 | 337.232.219 |
| Depósitos à vista | 27787 | 304.804.294 | 309.588.337 |
| Papel-moeda em circulação | 1783 | 373.691.023 | 381.608.721 |
| Reservas bancárias | 1784 | 51.094.525 | 52.336.491 |
| C / D / R1 / R2 / K | 7530–7534 | 0,52 / 0,48 / 0,15 / 0,17 / 1,49 | 0,52 / 0,48 / 0,14 / 0,17 / 1,49 |

Verificação aritmética (valores calculados vs publicados):

- Mai: C = 0,5190 → 0,52; D = 0,4810 → 0,48; R1 = 0,1468
  → 0,15; R2 = 0,1676 → 0,17; K = 633,74/424,79 = 1,4919
  → 1,49. Consistências exactas a R$ 1 mil: PMPP + DV =
  M1; circulação + reservas = base. Identidade
  K = 1/(C + D·(R1+R2)) = 1,4919 — exacta.
- Jun: C = 0,5214 → 0,52; D = 0,4786 → 0,48; R1 = 0,1433
  → 0,14; R2 = 0,1691 → 0,17; K = 1,4906 → 1,49.
  Circulação + reservas = base exacta; PMPP + DV − M1 =
  −1 (R$ 1 mil) — a segunda discrepância de R$ 1 mil
  encontrada na reconstrução (a primeira foi agosto,
  ronda 22). Identidade exacta: 1,4906.

Três pontos novos: **(i)** junho é o primeiro mês do
conjunto verificado em que **R1 = 0,14** (0,1433, contra
0,1468–0,1504 nos outros cinco meses) — a reconstrução
captura também a descida do encaixe, não só a viragem
C/D de agosto; **(ii)** com os coeficientes publicados
arredondados, a identidade dá 1,4846 em maio e 1,4952 em
junho (contra 1,49 publicado) — o resíduo de
arredondamento volta a mudar de sinal entre os meses,
como esperado de arredondamento a duas casas; **(iii)** a
reconstrução está agora verificada em **seis meses
consecutivos** (mai–out/2026), 30 acertos independentes
a duas casas decimais.

### A divergência do TradingEconomics, re-checada e inalterada

Re-checagem (página TE "Brazil Money Supply M1", rastreada
em 05/12/2026): out/2026 R$ 653.296 mi; set/2026
R$ 654.222 mi — inalterados desde as rondas 13 e 22.
Diferenças exactas face ao SGS 27791 mantêm-se:
**out +R$ 2.608.071 mil; set +R$ 2.607.579 mil**. O M0, o
M2 e o M3 do TE continuam a coincidir exactamente com o
SGS; só o M1 diverge. A divergência persiste há pelo menos
três rondas sem qualquer movimento — um erro estável, não
um erro em correcção.

### A data da próxima divulgação ganha segunda confirmação

A data esperada de **28/12/2026** para a divulgação dos
dados de novembro de 2026, registada na ronda 22 a partir
do calendário MQL5, é agora corroborada por duas fontes
secundárias independentes: o calendário do
TradingEconomics lista "Bank Lending MoM NOV" para
**segunda-feira, 28 de dezembro de 2026** (calendário do
Brasil, actualizado 03/12/2026), e o svmuu.com regista
"Next Release: **Dec 28, 2026 06:30 UTC-5**" — 06:30
UTC-5 corresponde a 11:30 UTC, o mesmo horário do MQL5.
Uma terceira fonte (for-ex.news) afirma que ainda não há
próxima divulgação agendada — conflito registado, não
resolvido; o peso de duas fontes contra uma mantém 28/12
como a data esperada. A data continua a não estar
confirmada pelo próprio BCB. A ronda correspondente (fim
de dezembro) actualiza o §10.8 com os valores de novembro.

### Hipótese (c) da divergência TE: continua por verificar

Nova tentativa de recuperar a tabela da nota de imprensa
de 27/11/2026: o espelho pubt.io da divulgação foi lido
de novo em 08/12/2026 — a ligação "Clique para acessar
as Estatísticas Monetárias e de Crédito" leva apenas à
página de destino do BCB
(`bcb.gov.br/estatisticas/estatisticasmonetariascredito`),
que é carregada por JavaScript e devolve texto vazio na
leitura directa; nenhum endereço de PDF é recuperável por
esta via. Hipótese (c) — o TE reproduzir a tabela da nota
de imprensa, que divergiria da série SGS "Novo" — continua
em aberto, tal como as hipóteses (a) e (b) da ronda 22.

### Leituras para o projeto

- Seis meses de verificação tornam a decomposição
  C/D/R1/R2 a referência metodológica mais testada do
  documento: a identidade e as definições podem ser
  citadas no verificador Python (ou na sua
  documentação) como a decomposição oficial do
  multiplicador brasileiro, com a ressalva de que a fonte
  publicada é didáctica e a citação directa do BCB
  continua por localizar.
- A divergência TE, estável há três rondas, reforça a
  leitura da ronda 22: um agregador secundário pode
  divergir da fonte primária em ~R$ 2,6 bi durante meses
  sem que nada no seu próprio sítio o denuncie. A regra
  "fonte primária directa" (§10.11) mantém-se — e a
  estabilidade do erro mostra que nem a passagem do
  tempo corrige um agregador: só a comparação com a
  fonte primária o detecta.

### Referências desta seção

- Banco Central do Brasil, SGS — séries 27791, 27810, 27813,
  27815, 1788, 7534, 27788, 1785, 27786, 27787, 1783, 1784,
  7530–7534 (consultadas via API em 08/12/2026; última
  observação 01/10/2026, sem revisão); série 27841 (M1 com
  ajuste sazonal, última observação 01/09/2026).
- TradingEconomics, "Brazil Money Supply M1" (página
  rastreada em 05/12/2026): out/2026 R$ 653.296 mi;
  set/2026 R$ 654.222 mi (fonte secundária; diverge do SGS
  só no M1 — ver acima).
- TradingEconomics, calendário do Brasil (actualizado
  03/12/2026): "Bank Lending MoM NOV" em 28/12/2026.
- svmuu.com, "Brazil Bank Lending MoM" — próxima divulgação
  28 dez 2026, 06:30 UTC-5; histórico com as datas
  efectivas (27 nov, 29 out 2026).
- MQL5, calendário económico, "BCB Bank Lending m/m" —
  próxima divulgação 28 dez 2026, 11:30 GMT (ronda 22).
- for-ex.news, "Brazil Bank Lending MoM" — "No future
  release is scheduled yet" (conflito registado).
- Banco Central do Brasil (via Public) (27/11/2026), "BC
  divulga Estatísticas Monetárias e de Crédito à imprensa" —
  espelho pubt.io relido em 08/12/2026; ligação para as
  estatísticas leva à página do BCB, sem endereço de PDF
  recuperável (hipótese (c) por verificar).

## 10.18 Quarta volta MED/SPI (dez/2026): nenhum mês novo; o "9,3%" reconciliado; a identidade contabilística do MED é exacta

Fonte primária: Banco Central do Brasil, séries de dados
abertos (Olinda), coletadas diretamente da API do BCB em
08/12/2026, ~04:37 — `EstatisticasFraudesPix` (58 meses,
jan/2022–out/2026), `PixDisponibilidadeSPI` (69 meses,
fev/2021–out/2026), `PixInterrupcaoSPI` e
`PixLiquidadosAtual` (série diária, 03/11/2020–06/12/2026,
2.225 dias). Log completo:
`docs/research/2026-12-08-round-31.md`. Arquivos brutos em
`hidden_files/` (goal workspace).

### Nenhum mês novo — terceira coleta seguida idêntica

A coleta é **idêntica, campo a campo, às das rondas 14 e
23** (ambas de 07/12/2026): 58 meses de MED, 69 meses de
disponibilidade, 2.225 dias de liquidação — zero revisões,
zero meses novos. A última observação continua a ser
**outubro de 2026** em todas as séries mensais, e a série
diária continua a terminar em **06/12/2026**. A defasagem
agora tem confirmação oficial: a descrição do conjunto de
dados no Portal de Dados Abertos do BCB diz que os dados
"serão publicados 30 dias após o término do mês" — os dados
de **novembro de 2026 só são esperados para ~31/12/2026**,
coerente com a data da próxima divulgação do §10.8
(28/12/2026, nota de imprensa). A única interrupção do SPI
continua a ser a de **22/08/2026 (10m55s)**; a
disponibilidade de out/2026 continua 99,99176%.

### O "9,3% em 2025" — reconciliado (item em aberto desde a ronda 23)

A fonte do número é a apresentação do próprio BCB,
*Aprimoramentos no Mecanismo Especial de Devolução — MED
2.0* (Circuito Pix, dia 1, **14/10/2025**): "Em 2025, foram
recuperados em média 9,3% do valor contestado". A data
explica o número: em 14 de outubro de 2025, o último mês
completo publicado era **agosto de 2025** (a série sai 30
dias após o fim do mês). Somando directamente a série
aberta:

| Janela | Taxa de devolução (devolvido ÷ valor aceite) |
|---|---|
| jan–ago/2025 | **9,29%** |
| jan–set/2025 | 9,19% |
| jan–out/2025 | 9,19% |
| 2025 (ano completo) | 8,96% |

A média simples do campo mensal `PercentualdeDevolucao`
para jan–ago/2025 dá 9,33% — qualquer das duas agregações
arredonda para **9,3%**. A discrepância da ronda 23 era um
problema de janela, não de método: o BCB citava o ano
parcial, e a série aberta confirma-o. O §10.15 foi corrigido
em conformidade. A lição de método fica: um número do BCB
sem janela explícita tem de ser lido com a data da fonte —
a mesma taxa, medida em dezembro, é 8,96%.

### A identidade contabilística do MED é exacta — ao cêntimo

Somando a série aberta, em todas as janelas testadas, os
cinco destinos do valor aceite somam **exactamente** o valor
aceite, sem resíduo de arredondamento:

> devolvido (integral + parcial) + não devolvido por saldo
> insuficiente + não devolvido por conta encerrada + não
> devolvido por motivos diversos + residual não devolvido =
> valor aceite em contestações

| Janela | Valor aceite | Soma dos cinco destinos | Diferença |
|---|---|---|---|
| 2025 | R$ 7.770.164.513,02 | R$ 7.770.164.513,02 | 0,00 |
| jan–out/2025 | R$ 6.336.421.123,34 | R$ 6.336.421.123,34 | 0,00 |
| jan–out/2026 | R$ 6.488.426.446,47 | R$ 6.488.426.446,47 | 0,00 |
| jan–set/2026 | R$ 5.712.699.123,53 | R$ 5.712.699.123,53 | 0,00 |
| jan/2022–out/2026 | R$ 28.323.643.006,26 | R$ 28.323.643.006,26 | 0,00 |

Isto é uma **lei de conservação publicada**: cada real
aceite como fraude tem um destino contabilístico registado,
e a partição é exacta. Para o projeto, é o invariante
contabilístico mais simples que a série do BCB oferece — e
um candidato directo a invariante formal: o modelo do
verificador Python pode enunciar a partição dos
passivos contestados como uma identidade que qualquer
relatório de fraude tem de satisfazer, e a série do BCB é
a evidência empírica de que a identidade se verifica na
prática. Nota: os bloqueios cautelares são um fluxo à
parte — não entram na identidade (o valor bloqueado
cautelarmente e depois devolvido, R$ 1,47 bi em
jan–out/2026, é reportado em campos próprios).

### Fontes secundárias verificadas contra a série primária

Três compilações recentes foram conferidas soma a soma
contra a série aberta — e as três derivam:

- **ecarts.com.br (05/12/2026)**, "Devolução do Pix dobra
  em 2026, mas 91% dos pedidos são negados": os agregados
  conferem (rejeição de 90,92% em jan–out/2026; devolução
  de 13,18%; saldo insuficiente 46,91%), mas os inteiros
  trazem pequenos deslizes — contestações de jan–out/2025:
  14.957.079 (série: 14.957.077); aceitas: 3.322.623
  (3.322.622); jan–out/2026: 31.665.351 (31.665.306);
  aceitas 2.876.409 (2.876.398); rejeitadas 28.788.949
  (28.788.915). As somas primárias prevalecem.
- **Pardi e Morais (25/11/2026)**, "MED do Pix devolveu
  13%": os números de jan–set/2026 conferem — 27,6 milhões
  de contestações (27.592.516), 9,2% de aceitação (9,16%),
  R$ 766,8 milhões devolvidos (766.825.775,03), R$ 139
  milhões por conta encerrada (138.951.501,52), R$ 476,7
  milhões por motivos diversos (476.716.355,42), taxa mensal
  entre 10,5% (ago: 10,49%) e 16,3% (abr: 16,25%),
  setembro com o maior número de contestações do ano
  (3.746.851) — excepto dois: o "valor aceite R$ 5,74 bi"
  (soma directa: **R$ 5,71 bi**) e o saldo insuficiente
  "R$ 2,77 bi" (soma directa: **R$ 2,74 bi**, 48,03%).
- **O Povo+ (jul/2026, via Medium)**: "fraudes via Pix
  somaram pelo menos R$ 24,52 bilhões entre janeiro de 2022
  e abril de 2026, e só 8,9% do valor voltou". Soma directa
  da série actual: **R$ 24,49 bi** aceites e **9,01%**
  devolvidos. Não reproduzido exactamente — possivelmente
  dados pré-revisão (a compilação é de julho de 2026);
  registado como não verificado, não como facto.

A moral é a mesma da divergência do TradingEconomics no
§10.17: agregadores secundários derivam, mesmo quando
honestos e próximos. A regra "fonte primária directa"
vale também para o MED.

### Duas correções à tabela anual do §10.9

A re-soma completa da série, feita para conferir as fontes
acima, encontrou dois erros de digitação na tabela anual
do §10.9 (as demais células foram re-verificadas e
conferem — aceitas, valor aceite, devolvido, saldo
insuficiente, médias por 100 mil e do `PercentualdeDevolucao`):

- 2025, Pix contestados: 22.233.492 → **22.233.491**;
- 2026\*, Pix contestados: 31.665.310 → **31.665.306**.

### Transparência por participante: proposta, não regra

Pardi e Morais (25/11/2026) propõe — e é uma **proposta**,
não uma norma do BCB — que o Regulamento do Pix passe a
dizer: "O Banco Central do Brasil divulgará
trimestralmente, por participante do Pix na condição de
recebedor, a quantidade e o valor das notificações de
infração recebidas, a quantidade e o valor devolvidos por
meio do Mecanismo Especial de Devolução, o valor não
devolvido por insuficiência de saldo ou por encerramento de
conta e os respectivos índices por 100 mil transações
recebidas". A mudança dependeria de resolução da diretoria
colegiada do BCB. Para o BankProof, a proposta interessa
porque é exactamente a camada de transparência que o
projecto defende: dados de fraude e devolução **por
instituição**, públicos e comparáveis — o complemento
natural de uma prova de passivos por instituição. A
proposta mostra que a ideia já circula no debate público;
nenhuma norma a adoptou até esta ronda.

### IN BCB 766 e normas adjacentes

O texto directo da **Instrução Normativa BCB nº 766**
(01/09/2026) continua por ler, mas o seu conteúdo está
agora confirmado por quatro fontes secundárias
convergentes (contabeis.com.br; blog Agibank; Super
Finanças, 01/09/2026; Cristiano Emidio, 05/12/2026, que
cita o sítio do BCB: "o usuário recebedor também pode
contestar a transação de devolução fraudulenta no prazo de
80 dias"): quem recebeu um Pix legítimo e sofreu devolução
por contestação falsa tem **80 dias, contados da
devolução**, para contestar (eram 30 dias). O prazo da
vítima continua a ser 80 dias a contar da transferência —
duas janelas de 80 dias com marcos iniciais diferentes.
Normas adjacentes registadas nesta ronda, a confirmar em
rondas futuras: **Resolução BCB nº 501/2025** — obrigação
de rejeitar transações para contas com suspeita fundada de
fraude, em vigor desde 13/10/2025; **Resolução BCB nº
546/2026** — altera a Resolução BCB nº 1/2020 (Regulamento
do Pix); **Instrução Normativa BCB nº 746** — fim do teto
fixo de R$ 500 para Pix por aproximação e carteiras
digitais via Open Finance, desde 01/10/2026 (o usuário
passa a definir o próprio limite).

### O recorde de 04/12 na imprensa

A cobertura do recorde convergiu (Agência Brasil, Wellton
Máximo, 07/12/2026; G1; CNN Brasil; UOL; Investalk/BB):
330,5 milhões de Pix em 04/12/2026, R$ 188,2 bilhões, com
o BCB a sublinhar o Pix como "infraestrutura digital
pública". Nenhum recorde novo em 05–07/12 — a série diária
ainda não publicou esses dias. A série diária do SPI já
continha o recorde na ronda 23; esta ronda confirma que
nada mudou desde então.

### Leituras para o projeto

- A identidade exacta dos cinco destinos é o invariante
  contabilístico mais limpo que o BCB publica sobre fraude:
  uma prova de passivos que incluísse contestações teria de
  satisfazer a mesma partição — e a série mostra que a
  identidade é verificável em dados reais, ao cêntimo.
- A deriva das fontes secundárias (ecarts, Pardi e Morais,
  O Povo+) reforça a regra do projeto: citar a série
  primária, nunca a compilação — um erro de 45 contestações
  num artigo é irrelevante para o leitor, mas seria um
  erro de prova num relatório formal.
- A proposta de transparência por participante é o
  argumento externo mais forte, até agora, para a camada de
  divulgação do BankProof: se o BCB vier a publicar MED por
  instituição, a prova de passivos ganha um denominador
  público por instituição — e o projecto deve acompanhar a
  proposta.

### Referências desta seção

- Banco Central do Brasil, Olinda — `EstatisticasFraudesPix`
  (58 meses, jan/2022–out/2026), `PixDisponibilidadeSPI` (69
  meses, fev/2021–out/2026), `PixInterrupcaoSPI`,
  `PixLiquidadosAtual` (2.225 dias, 03/11/2020–06/12/2026);
  coletadas via API em 08/12/2026; arquivos brutos em
  `hidden_files/` (goal workspace).
- Banco Central do Brasil, Portal de Dados Abertos —
  "Estatísticas de suspeitas de fraudes no Pix (MED)":
  "Dados serão publicados 30 dias após o término do mês"
  (dadosabertos.bcb.gov.br).
- Banco Central do Brasil, *Aprimoramentos no Mecanismo
  Especial de Devolução — MED 2.0*, Circuito Pix, dia 1,
  14/10/2025, p. "Em 2025, foram recuperados em média 9,3%
  do valor contestado" (bcb.gov.br).
- ecarts.com.br (05/12/2026), "Devolução do Pix dobra em
  2026, mas 91% dos pedidos são negados" (fonte secundária;
  inteiros com pequenos deslizes — ver acima).
- Pardi e Morais (25/11/2026), "MED do Pix devolveu 13%: o
  BC não diz onde o resto sumiu" (fonte secundária; proposta
  de transparência por participante).
- O Povo+ (jul/2026, via Medium, Carlos Almeida, nov/2026),
  compilação jan/2022–abr/2026: R$ 24,52 bi, 8,9%
  (não reproduzido exactamente — ver acima).
- Agência Brasil, Wellton Máximo (07/12/2026), "Pix bate
  recorde e supera 330 milhões de transações em um dia";
  G1 (07/12/2026); CNN Brasil (07/12/2026); UOL Economia
  (07/12/2026) — recorde de 04/12/2026.
- contabeis.com.br, "Pix: ferramenta dá até 80 dias para
  contestar devolução fraudulenta" (IN BCB 766);
  blog Agibank, "Novas regras Pix" (IN BCB 746 e 766);
  Super Finanças (01/09/2026); Cristiano Emidio, advogado
  (05/12/2026), "De cada R$ 100 levados em golpe no Pix, só
  R$ 9 voltam" — fontes secundárias convergentes sobre a IN
  BCB 766; Res. BCB 501/2025 e 546/2026 citadas via
  djan.com.br e Cristiano Emidio (a confirmar na fonte
  primária).

## 10.19 Quarta volta Drex (dez/2026): a página oficial, re-verificada ao vivo, está inalterada — e contradiz-se a si mesma; a CVM admite as primeiras redes de teste; o PL 3.341/2024 deixa de estar em conflito

**Resultado em resumo:** a página oficial do Piloto Drex foi
re-verificada ao vivo nesta ronda (08/12/2026, 05h38 -03) e
está **inalterada** desde 07/12/2026 — fases 1 e 2
"Encerrada", relatório da fase 2 "em construção", sem
"gravame" nem "2026" — com um detalhe novo: o corpo da
página ainda diz que "a segunda fase do Piloto Drex está em
execução desde setembro de 2024", contradizendo o próprio
título "Fase 2 (Encerrada)". O **conflito do PL 3.341/2024
resolveu-se por cronologia**: o artigo que o descrevia como
"passará por avaliação na CDE" é de **27/05/2026**, anterior
ao registo de aprovação na CDE (Jusdocs, 29/06/2026). Na
adjacência, a CVM **admitiu as duas primeiras redes de
teste** do Programa Piloto DLT (ABToken, 06/12/2026) — com
entrega contra pagamento e uma **chave de auditoria do
regulador para consultar saldos cifrados**, o precedente
institucional mais próximo do que o BankProof precisa. Nada
de novo sobre gravames, relatório da fase 2 ou relatório
semestral ao TCU.

### 1. A página oficial, re-verificada ao vivo — inalterada, e internamente contraditória

A página `bcb.gov.br/estabilidadefinanceira/piloto-drex`
foi lida directamente pelo navegador em 08/12/2026, 05h38
-03 (primeira tentativa devolveu página em branco;
recarregamento resolveu; nenhuma interacção, nenhum login,
nenhum download):

- **Fase 1 (Encerrada)** e **Fase 2 (Encerrada)** — ambas
  encerradas, como em 07/12/2026.
- **Relatório da fase 2: "em construção"** — continua sem
  link e sem data. O relatório da fase 1 está publicado,
  com link.
- **Nenhuma menção a gravames nem a 2026.** Busca por
  "gravame" no texto completo: sem ocorrências. Busca por
  "2026": sem ocorrências; o único ano citado no corpo é
  2023, no título de uma notícia.
- **Novo detalhe — a página contradiz-se a si mesma.** O
  corpo do texto ainda afirma que "a segunda fase do
  Piloto Drex está em execução desde setembro de 2024",
  apesar do título "Fase 2 (Encerrada)". É uma
  inconsistência interna da fonte primária, não um erro de
  leitura: título e corpo não podem estar ambos certos.
  Regista-se a contradição; não se escolhe um lado.
- **Notícias relacionadas — datas verificadas uma a uma.**
  A página não exibe as datas junto aos títulos; cada
  notícia vinculada foi aberta e datada. Nenhuma é de
  dezembro de 2026 nem posterior a novembro de 2026 —
  todas são de 2023 e 2024:
  - "Inscrições para a segunda fase do Piloto Drex estão
    abertas até 29 de novembro" — 18/10/2024, 11h44;
  - "BC publica regulamento para segunda fase do Piloto
    Drex. Inscrições serão de 14/10 a 29/11" — 10/10/2024,
    09h03;
  - "Banco Central inicia segunda fase do Piloto Drex" —
    23/09/2024, 17h30;
  - "BC divulga as diretrizes do projeto-piloto do Real
    Digital" — 08/03/2023, 08h58.
- **Armadilha de leitura registada.** As páginas das
  notícias exibem uma barra lateral "Últimas notícias" com
  itens de novembro de 2026 (por exemplo, 26/11/2026), mas
  são os destaques gerais do sítio do BCB, não notícias da
  página do Piloto Drex. Quem citar a barra lateral como
  actividade do piloto erra a fonte.

A página oficial continua, portanto, um documento
**congelado em 2024–2025** — agora com uma contradição
interna documentada. O cabeçalho datado de 19/11/2026
registado pelo JornalBits (ver §4) não corresponde a
nenhuma mudança de conteúdo verificável.

### 2. Legislativo: PL 3.341/2024 resolvido por cronologia; PL 4.212/2025 confirmado por segunda fonte; PEC sem número

- **PL 3.341/2024 — conflito resolvido (item em aberto da
  ronda 24, fechado nesta ronda).** A ronda 24 registara
  conflito entre o Jusdocs (29/06/2026), que indicava
  aprovação na CDE, e um agregador (Coinstats) que
  descrevia o texto como "agora passará por uma avaliação
  na CDE". A data de publicação do artigo do Coinstats é
  **27/05/2026** (e não ~01/12/2026, como a ronda 24
  estimara a partir da "actualização"): em maio o texto
  ainda iria para a CDE; em junho o Jusdocs registou a
  aprovação. **Não há conflito — há cronologia.** Situação
  actual, por fontes secundárias: **aprovado na CDE em
  2026; pendente CFT e CCJ** (Jusdocs, 29/06/2026). A
  ficha oficial de tramitação na Câmara **continua por
  ler**: a tentativa via API de dados abertos falhou de
  novo nesta ronda (`dadosabertos.camara.leg.br`, destino
  indisponível) e não foi repetida — segunda falha
  registada (rondas 24 e 32).
- **PL 4.212/2025 — confirmado por segunda fonte.**
  Crypto Adventure (15/06/2026, via Coinstats): a CDE
  aprovou o projecto com alterações do relator Lafayette
  de Andrada; o texto segue para a CFT e depois para a
  CCJC; ainda precisa de aprovação nas duas Casas antes
  de virar lei. Confirma o Cointelegraph Brasil de
  10/06/2026 citado na ronda 24. Sem avanço novo desde
  junho.
- **PEC de Zanatta — número continua não verificado.** O
  texto localizado no Scribd (CD243829156600, Sala das
  Sessões, 03/11/2024) traz literalmente "Proposta de
  Emenda à Constituição nº ...., de 2024" — o número está
  em branco no próprio documento. Um agregador
  (DoTheySupportIt, entrada de 23/09/2025) descreve a
  mesma proposta sem indicar número. **Não citar número
  de PEC até haver leitura da ficha oficial.**
- **Adjacência legislativa (não é Drex, mesma frente
  parlamentar).** A mesma deputada apresentou um projecto
  de decreto legislativo (registado em 08/08/2026) para
  sustar os efeitos da **Resolução BCB 584/2026**, que
  determina a retenção compulsória por 24 horas de
  transferências de criptoativos acima de US$ 10 mil
  (DoTheySupportIt, 08/08/2026). Cita-se apenas como
  contexto da frente parlamentar; a resolução em si não
  foi lida nesta ronda.

### 3. Adjacência: a CVM admite as primeiras redes de teste — DvP e chave de auditoria

O Programa Piloto DLT da CVM passou da formalização à
**execução**:

- **Admissão da ABToken (06/12/2026, 20h00 UTC).** A CVM
  admitiu **duas redes de teste** sob gestão da Associação
  Brasileira de Tokenização e Ativos Digitais (ABToken):
  uma infraestrutura multichain e outra baseada na rede
  Stellar; entre as tecnologias associadas estão a XDC
  Network e a ZKsync (BitNotícias, 06/12/2026). Com a
  admissão, os testes entram na etapa de execução, com
  **relatórios quinzenais** à autarquia.
- **O que será testado.** Entrega contra pagamento (DvP):
  o vendedor só entrega o activo quando recebe os
  recursos, e o comprador só paga quando recebe o título;
  a CVM poderá verificar os saldos das partes antes e
  depois da liquidação e acompanhar o comportamento da
  infra-estrutura perante operações rejeitadas por
  insuficiência de recursos.
- **Chave de auditoria — o ponto que importa para o
  projecto.** Os testes vão demonstrar como a CVM poderá
  **consultar saldos e valores protegidos por
  criptografia utilizando uma chave de auditoria gerada
  pela própria autarquia** — confidencialidade perante os
  outros participantes, sem impedir o acesso do regulador.
  A documentação deverá ainda esclarecer o que é
  verificável directamente na blockchain (on-chain) e o
  que depende de cadastros mantidos fora da rede
  (off-chain). É o primeiro desenho institucional
  brasileiro que combina **saldos cifrados com acesso do
  supervisor** — o mesmo padrão arquitectónico que a
  prova de passivos do BankProof precisa de resolver (ver
  "Leituras para o projecto").
- **11 propostas recebidas em 06/11/2026** (confirmadas
  pela CVM): ABBC; ABCripto; ABFintechs; ABToken
  multichain; ABToken em Stellar; ANBIMA; B3; BEE4 e
  Núclea; CSD; Liqi; Real Price e Registro de Imóveis do
  Brasil.
- **BEE4 e Núclea — "Projecto Vértice".** As duas
  instituições protocolaram em 04/11/2026 a participação
  conjunta para demonstrar interoperabilidade entre duas
  redes DLT ao longo do ciclo de vida de um valor
  mobiliário (Livecoins, ~14/11/2026).
- **Encerramento previsto.** Após os testes, cada gestora
  apresenta relatório com resultados, riscos, limitações
  e sugestões regulatórias; o Comité Gestor consolida
  num relatório ao Colegiado da CVM, com **versão pública**
  a divulgar, preservado o sigilo (BitNotícias,
  06/12/2026).
- **Discrepância de data de início, por resolver.** Mattos
  Filho (dez/2026) e FCM.law indicam testes de 60 dias
  **contados de 09/11/2026** (primeiro dia útil após o
  prazo de propostas); a Livecoins indica a primeira fase
  **iniciada em 05/11/2026**. As duas datas não podem
  estar ambas certas como início dos testes; regista-se a
  divergência sem a resolver. O fim do ciclo (60 dias,
  prorrogáveis por 30) cai, em qualquer dos casos, no
  início de 2027.
- A Resolução CVM 249 **continua sem mencionar o Drex**
  nem moeda tokenizada — como já registado na ronda 24.

### 4. JornalBits (22/11/2026), lido integralmente — e o golpe do falso Drex

O artigo "O que é o Drex e quando começa: real digital do
BC segue sem data" (JornalBits, 22/11/2026) foi lido
integralmente nesta ronda; é uma fonte secundária
cuidadosa, com método declarado, e confirma
independentemente vários pontos das rondas 15 e 24:

- A página oficial do BCB, lida pelo JornalBits em
  22/11/2026, tem **data de publicação de 19/11/2026 no
  cabeçalho** e mantém o texto original do projecto, sem
  prazo de lançamento nem menção à mudança de rota.
- **Valor Econômico:** o coordenador do Drex no BCB,
  Fábio Araújo, teria confirmado a descontinuação do
  componente em blockchain (Hyperledger Besu) por
  entraves de escalabilidade e de privacidade, incluindo
  a compatibilidade com a LGPD.
- **Forbes Brasil (04/11/2025):** o BCB comunicou aos
  participantes a desactivação da infra-estrutura; um
  deles criticou o modelo como caro e inseguro.
- **Gabriel Galípolo**, segundo a imprensa: a tecnologia
  testada "não se provou viável", mas o banco não
  abandonou o Drex. **Folha e Valor fizeram leituras
  diferentes** do episódio: uma falou em encerramento,
  outra em reestruturação.
- **As datas que circulam não batem:** há relato de
  "2026" para uma versão reduzida e de "2027" para a
  retomada do piloto; o JornalBits não encontrou
  comunicado oficial do BCB que confirme a nova fase nem
  essas datas. "A versão mais segura hoje é esta: projecto
  reformulado, sem data para o público."
- **Pergunta em aberto que o artigo levanta — e que é
  directamente relevante para o BankProof:** não foi
  encontrada regra publicada sobre o que aconteceria com
  o saldo se o intermediário quebrasse, nem sobre quanto
  o BCB enxergaria das transacções. A privacidade é a
  dúvida central relatada pela imprensa — e foi, segundo
  os relatos, o que pesou na decisão de largar o
  blockchain nos testes.
- **Golpe do falso Drex.** Como o Drex não está à venda,
  qualquer oferta de "comprar Drex", "cadastro no Drex"
  ou "Drex valorizando" é fraude; tokens vendidos com
  esse nome não têm relação com o BCB, lastro oficial nem
  cobertura do FGC. O JornalBits não encontrou alerta
  específico do BCB ou da Febraban sobre "Drex" (busca de
  22/11/2026). Quem já pagou por um falso Drex via Pix
  deve pedir o **MED** ao banco — o que liga o golpe à
  série de fraude do §10.9/§10.18: a devolução de valores
  contestados é o único remédio existente, e devolve em
  média ~9–13%.

A Vault Capital ("Drex: o que é e o que mudou no projecto
do Banco Central", lido em 25/11/2026) aplica a mesma
disciplina — separa o que o BCB publicou do que só a
imprensa noticiou — e confirma: fases 1 e 2 encerradas;
relatório da fase 2 em construção; plataforma de testes
desligada segundo a imprensa, sem nota do BCB; Drex no
plano estratégico 2026–2029 (24/12/2025); sem data de
lançamento. Regista-se como fonte secundária de
referência para este tópico.

### 5. O que continua não verificado

- **Primeiro relatório semestral do BCB ao TCU** (Acórdão
  288/2026-Plenário, sessão 11/02/2026, TC 008.229/2024-4,
  relator Min. Jhonathan de Jesus): **quarta busca sem
  registo público** (rondas 15, 24, 32 e 42). A ficha-síntese
  do acórdão confirma a determinação (relatórios
  semestrais + cópias dos relatórios de fim de cada fase);
  nenhum envio ou publicação foi encontrado. A
  Investidor10 (consulta de 20/11/2026) confirma o mesmo
  estado da página oficial registado aqui.
- **Número da PEC** (ver §2) e **ficha oficial do PL
  3.341/2024** (ver §2).
- **R$ 10 bi/ano de ineficiências de garantias e o "50×"
  da criptografia homomórfica** (Inovativos, ~jul/2026):
  **continua fonte única, opinião — não citar como facto.**
  Artigo lido integralmente na ronda 42 (§10.22 §2):
  os R$ 10 bi são atribuídos a uma "estimativa do próprio
  Banco Central", sem documento do BCB citado; e o artigo
  afirma que o BCB "anunciou" o desligamento da plataforma
  — o que nenhuma fonte primária confirma (ver §10.10,
  nov/2025). Não é, por isso, uma segunda fonte fiável
  para nenhum dos dois números.
- **Início exacto dos testes do piloto DLT da CVM**
  (09/11 vs 05/11 — ver §3): **parcialmente resolvido na
  ronda 42** (§10.22 §3): a FCM.law regista que a CVM não
  divulgou data de início na comunicação das 11 propostas
  — as duas datas são inferências secundárias, não datas
  publicadas pelo regulador.
- **Texto da IN BCB 766** (segue por ler directamente;
  fontes secundárias convergentes desde a ronda 23).
- **Relatório da fase 2 do Piloto Drex**: segue "em
  construção" desde pelo menos nov/2026; quando
  publicado, é a próxima fonte primária a ler para este
  tópico.
- **[Correcção da ronda 42, §10.22 §1]** A contradição
  interna da página oficial registada nesta secção (§1 e
  "Leituras" — título "Fase 2 (Encerrada)" vs corpo "a
  segunda fase ... está em execução desde setembro de
  2024") **já não existe**: na leitura ao vivo de
  08/12/2026, 15h37–15h39, a frase desapareceu da página
  ("setembro" não ocorre; "execução" só no parágrafo do
  CEG). A página mudou entre as leituras das 05h38 e das
  15h37 do mesmo dia — sem comunicado do BCB.

### Leituras para o projecto (não são factos do BCB)

- A contradição interna da página oficial (título
  "Encerrada" vs corpo "em execução") é um **novo tipo
  de ruído**: até aqui o problema era o silêncio ou a
  reciclagem; agora a própria fonte primária diz duas
  coisas incompatíveis. **[Correcção da ronda 42: a
  contradição desapareceu da página entre as leituras
  das 05h38 e das 15h37 de 08/12/2026 — ver §10.22 §1.
  A lição mantém-se, e agrava-se: a página muda sem
  aviso nem registo de versão.]** Uma prova que lesse só o título
  diria "encerrado"; uma que lesse só o corpo diria "em
  execução". A regra do projecto passa a ser: **registar
  a contradição, não escolher um lado** — e é por isso
  que a prova assenta em compromissos publicados com
  data, não em páginas.
- A **chave de auditoria da CVM** é o precedente
  institucional mais próximo do desenho do BankProof:
  saldos cifrados perante os participantes, legíveis pelo
  supervisor com uma chave própria, e uma distinção
  explícita entre o que é verificável on-chain e o que
  depende de cadastros off-chain. Quando o relatório
  público do piloto sair (início de 2027), é a primeira
  fonte a ler para o desenho da camada de confidencialidade
  da prova de passivos — antes de qualquer literatura
  académica sobre o mesmo problema.
- O golpe do falso Drex mostra o outro lado do objecto
  de prova: o MED devolve ~9–13% dos valores contestados
  porque, na fraude, o dinheiro já saiu. Uma prova de
  passivos que incluísse contestações teria de satisfazer
  a mesma partição exacta que a ronda 31 verificou ao
  cêntimo — e teria de responder à pergunta que o
  JornalBits levanta e o BCB não respondeu: **o que
  acontece ao saldo se o intermediário quebrar**. Essa
  pergunta, sem resposta publicada, é um requisito
  funcional para o objecto de prova do BankProof.
- O contraste Drex–CVM agudiza-se: o piloto que existe
  (CVM) já admite redes, publica prazos e promete
  relatório público; o projecto que não entrega (Drex)
  nem sequer mantém a própria página coerente. A prova do
  BankProof assenta em compromissos publicados e
  verificáveis — e o piloto DLT da CVM é agora o melhor
  exemplo vivo desse padrão no Brasil.

### Referências desta secção

- Banco Central do Brasil, página oficial do Piloto Drex
  (`bcb.gov.br/estabilidadefinanceira/piloto-drex`) —
  **lida directamente pelo navegador em 08/12/2026,
  05h38 -03**: fases 1 e 2 "Encerrada"; corpo ainda diz
  "a segunda fase do Piloto Drex está em execução desde
  setembro de 2024"; relatório da fase 2 "em construção";
  sem menção a gravames, lançamento ou 2026; notícias
  relacionadas todas de 2023–2024 (18/10/2024, 10/10/2024,
  23/09/2024, 08/03/2023).
- JornalBits (22/11/2026), "O que é o Drex e quando
  começa: real digital do BC segue sem data" — lido
  integralmente; cabeçalho da página do BCB datado de
  19/11/2026; Valor Econômico (Fábio Araújo, descontinuação
  do Besu); Forbes Brasil (04/11/2025, desactivação
  comunicada aos participantes); Galípolo; Folha vs Valor;
  datas "2026" vs "2027" sem confirmação oficial; golpe do
  falso Drex; MED como recurso.
- Vault Capital (lido 25/11/2026), "Drex: o que é e o que
  mudou no projecto do Banco Central" — fonte secundária de
  referência; separa publicado de noticiado; plano
  estratégico 24/12/2025.
- Investidor10 (consulta de 20/11/2026), "O que é Drex,
  como funciona e qual o impacto nos investimentos?" —
  página oficial com fases encerradas e relatório da fase 2
  "em construção"; sem data oficial.
- Coinstats (publicado **27/05/2026**), "Relatora rejeita
  fim do dinheiro impresso e quer blindar notas físicas
  contra projeto digital Drex" — parecer de Bia Kicis sobre
  o PL 4.068/2020; "passará por uma avaliação na CDE"
  (maio de 2026); **resolve o conflito da ronda 24 por
  cronologia**; data de publicação corrigida nesta ronda.
- Jusdocs (29/06/2026), "DREX em 2026: o que mudou e as
  implicações jurídicas" — PL 3.341/2024 aprovado na CDE
  em 2026; pendente CFT e CCJ (ronda 15).
- Crypto Adventure (15/06/2026, via Coinstats), "Brazil
  Committee Advances Bill To Limit CBDC Powers And Protect
  Cash" — PL 4.212/2025 aprovado na CDE com alterações do
  relator Lafayette de Andrada; segue para CFT e CCJC;
  confirma Cointelegraph (10/06/2026).
- Scribd, "PROPOSTA DE EMENDA À CONSTITUIÇÃO" (Julia
  Zanatta e outros, Sala das Sessões, 03/11/2024,
  CD243829156600) — texto da PEC: §§ 4º e 5º ao art. 164
  da CF; número em branco no próprio documento ("nº ....,
  de 2024").
- DoTheySupportIt (entradas de 23/09/2025 e 08/08/2026) —
  PEC anti-Drex sem número indicado; projecto de decreto
  legislativo para sustar a Resolução BCB 584/2026
  (retenção de 24h de transferências de criptoativos acima
  de US$ 10 mil); citado como adjacência.
- BitNotícias (06/12/2026, 20h00 UTC), "CVM admite redes
  de teste da ABToken para testar liquidação de ativos
  tokenizados e operações confidenciais" — admissão das
  duas redes (multichain e Stellar; XDC e ZKsync); DvP;
  chave de auditoria da CVM; relatórios quinzenais; 11
  propostas recebidas em 06/11/2026; relatório final ao
  Colegiado com versão pública.
- Mattos Filho, Boletim de Companhias Abertas (dez/2026)
  — Resolução CVM 249 (DOU 14/10/2026); testes de 60 dias
  a partir de 09/11/2026, prorrogáveis por 30 dias.
- FCM.law, "Resolução CVM 249: o piloto de tokenização em
  vigor" — desenho da resolução; relatórios quinzenais e
  relatório conclusivo ao Colegiado.
- Livecoins (~14/11/2026), "BEE4 e Núclea anunciam
  participação conjunta no Programa Piloto DLT da CVM..." —
  "Projecto Vértice" (interoperabilidade entre duas redes
  DLT); primeira fase iniciada em 05/11/2026 (diverge de
  09/11/2026 — ver §3).
- Tokenakt / Substack (03/11/2026, actualizado 09/11/2026),
  "Brazil's CVM 249: How a Blockchain Pilot Is Built" —
  leitura artigo a artigo da Resolução CVM 249; 11
  propostas recebidas.
- Tribunal de Contas da União, Acórdão 288/2026-Plenário
  (sessão 11/02/2026, TC 008.229/2024-4, relator Min.
  Jhonathan de Jesus) — ficha-síntese; determinação de
  relatórios semestrais; terceira busca sem registo
  público de envio (rondas 15, 24 e 32).

## 10.20 Quinta volta SGS (dez/2026): nenhum mês novo; a reconstrução chega a dez meses; a hipótese (c) da divergência TE é refutada; quebra de regime em R2

Fonte primária: **Banco Central do Brasil, SGS**, séries
consultadas diretamente na API do BCB
(`api.bcb.gov.br/dados/serie/bcdata.sgs.{código}/dados`) em
08/12/2026. Log completo:
`docs/research/2026-12-08-round-40.md`. A quinta volta
começa aqui: a quarta volta (#1–#10) esgotou-se na ronda
39.

### Nenhum mês novo — e nenhuma revisão

A última observação continua sendo **outubro de 2026** em
todas as séries verificadas: fim de período (27791 M1,
27810 M2, 27813 M3, 27815 M4, 1788 base restrita, 7534 K)
e médias nos dias úteis (27788 M1, 1785 base, 27786 PMPP,
27787 DV, 1783 circulação, 1784 reservas). Os valores de
outubro são **idênticos** aos das rondas 02, 13, 22 e 30 —
nenhuma revisão desde a nota de imprensa de 27/11/2026.
Fim de período, out/2026 (sem alteração): base
438.019.276; M1 650.687.929; M2 7.910.949.081; M3
14.266.116.876; M4 16.173.898.265; K 1,47 (R$ mil, exceto
K). Fim de período re-verificado nesta ronda: M1 jul
644.047.513, ago 652.916.660; base jul 432.551.687, ago
432.655.492. A série M1 com ajuste sazonal (SGS 27841)
continua um mês atrás das demais: última observação
setembro de 2026 (R$ 650.724.890 mil); julho
647.036.436, agosto 649.012.381.

### A reconstrução dos coeficientes, estendida a janeiro–abril de 2026: dez meses consecutivos

Valores em R$ mil, médias nos dias úteis do mês; C, D,
R1, R2 e K publicados pelo BCB (SGS 7530–7534).

| Mês | M1 | Base | PMPP | DV | Circulação | Reservas | C / D / R1 / R2 / K |
|---|---|---|---|---|---|---|---|
| Jan/2026 | 625.882.823 | 448.317.100 | 320.721.278 | 305.161.545 | 366.323.969 | 81.993.131 | 0,51 / 0,49 / 0,15 / 0,27 / 1,40 |
| Fev/2026 | 622.667.342 | 443.131.081 | 320.663.845 | 302.003.497 | 365.582.076 | 77.549.005 | 0,51 / 0,49 / 0,15 / 0,26 / 1,41 |
| Mar/2026 | 624.185.108 | 443.323.247 | 320.677.121 | 303.507.987 | 365.663.076 | 77.660.171 | 0,51 / 0,49 / 0,15 / 0,26 / 1,41 |
| Abr/2026 | 633.512.842 | 420.896.229 | 321.582.612 | 311.930.230 | 367.132.664 | 53.763.566 | 0,51 / 0,49 / 0,15 / 0,17 / 1,51 |

Verificações (valores exactos, quatro casas):

- Jan: C = 0,5124; D = 0,4876; R1 = 0,1494; R2 = 0,2687;
  K = 1,3961; identidade K = 1/(C + D·(R1+R2)) = 1,3961.
  PMPP + DV = M1 exacto; circulação + reservas = base
  exacto.
- Fev: C = 0,5150; D = 0,4850; R1 = 0,1487; R2 = 0,2568;
  K = 1,4052; identidade 1,4052. Ambas as somas exactas.
- Mar: C = 0,5138; D = 0,4862; R1 = 0,1482; R2 = 0,2559;
  K = 1,4080; identidade 1,4080. Ambas as somas exactas.
- Abr: C = 0,5076; D = 0,4924; R1 = 0,1460; R2 = 0,1724;
  K = 1,5052; identidade 1,5052. PMPP + DV = M1 exacto;
  circulação + reservas − base = **+1 (R$ 1 mil)** —
  terceira discrepância de R$ 1 mil da reconstrução (as
  duas anteriores foram agosto, ronda 22, e junho, ronda
  30, ambas −1); esta é a primeira com sinal positivo e
  na identidade da base, não na do M1.

Com estes quatro meses, a reconstrução cobre **dez meses
consecutivos (jan–out/2026), 50 verificações de
coeficiente**, todas a arredondar para os valores
publicados, e as duas identidades exactas ao milhar salvo
as três discrepâncias de R$ 1 mil registadas. Como nas
rondas 13, 22 e 30: não usar os coeficientes publicados
arredondados para recomputar K — o resíduo de
arredondamento muda de mês para mês.

### Quebra de regime em R2: janeiro–março vs abril–outubro

O dado novo desta ronda não é um mês novo, é um corte
na série: **R2 foi 0,26–0,27 em jan–mar/2026 e 0,17 de
abr/2026 em diante**. As reservas bancárias (média mensal)
caíram de R$ 77,5–82,0 bilhões (jan–mar) para R$ 51–54
bilhões (abr–out), enquanto o papel-moeda em circulação
ficou estável em R$ 365–382 bilhões. O multiplicador K
acompanhou o corte: 1,40–1,41 em jan–mar, 1,49–1,51 de
abr em diante. A causa **não foi verificada** nesta ronda
— nenhuma alegação causal é feita aqui: pode ser mudança
operacional do BCB, reclassificação, ou efeito de
calendário nas médias. Fica registado como pergunta em
aberto, com os números exactos acima para quem a quiser
investigar. O que o corte estabelece, sem causalidade, é
que os componentes de K são variáveis operacionais, não
constantes — ver "Leituras".

### A divergência do TradingEconomics: hipótese (c) refutada; o hiato não é constante

Dois avanços nesta ronda, ambos contra hipóteses antigas:

1. **Hipótese (c) refutada.** A página do BCB
   (`bcb.gov.br/estatisticas/estatisticasmonetariascredito`)
   devolveu desta vez o texto integral da nota de imprensa
   de 27/11/2026 (rastreada 07/12/2026). O §3, "Agregados
   monetários", diz: "Os meios de pagamento restritos (M1)
   alcançaram R$ 650,7 bilhões" — o valor do SGS
   (650.687.929 mil), não o do TradingEconomics
   (653.296.000 mil). A nota de imprensa **não** é a fonte
   da divergência; a hipótese (c), em aberto desde a ronda
   22, está encerrada.
2. **O hiato não é constante.** Com os valores de fim de
   período de jul–ago agora re-verificados, a série
   TE − SGS (R$ mil) é: jul ≈ 0 (dentro do arredondamento
   de R$ 10 milhões do Eulerpool); ago **−15.660**; set
   **+2.607.579**; out **+2.608.071**. A forma "componente
   fixo somado" da hipótese (b) também cai: um componente
   fixo não aparece entre agosto e setembro. A divergência
   nasceu entre as observações de agosto e setembro de
   2026 e ficou estável desde então (quarta verificação
   seguida sem alteração: out 653.296.000, set 654.222.000).
3. **Descartadas outras explicações simples.** O TE não é
   a média mensal (27788: jul 643.819.315; ago
   639.887.951; set 640.094.652; out 638.228.514 — muito
   abaixo dos valores do TE) nem o M1 com ajuste sazonal
   (27841: set 650.724.890). O Eulerpool reproduz a série
   divergente do TE (jul 644,05; ago 652,9; set 654,22;
   out 653,3 B BRL) — é uma safra secundária partilhada,
   não um erro de digitação do TE.

Restam, como hipóteses: mudança de safra do lado do
agregador entre ago e set/2026, ou uma tabela diferente do
BCB que o TE passou a ler nessa altura. Nenhuma das duas
foi verificada; o registo fica para rondas futuras.

### Taxas de crescimento da nota de imprensa, verificadas contra o SGS

A nota de 27/11/2026 afirma, para outubro: base +0,7% no
mês; M1 −0,1%; M2 +0,4%; M3 +0,1%; M4 +0,7%. Todas
conferem com as razões fim de período set→out do SGS
(base 434.922.566 → 438.019.276: +0,712%; M1 651.614.421
→ 650.687.929: −0,142%; M2 +0,436%; M3 +0,096%; M4
+0,704%). A nota detalha ainda: papel-moeda em circulação
−0,1% e reservas bancárias +6,5% no mês; PMPP −0,4% e DV
+0,1%; M1 dessazonalizado +2,3% no mês. Esse último número
implica um nível dessazonalizado de outubro de ≈ R$ 665,7
bilhões (650.724.890 × 1,023) — **estimativa derivada**,
não valor publicado: o SGS 27841 continua parado em
setembro, por isso o nível não é registado como facto.
Contexto da mesma nota (lado do crédito, não verificado
contra o SGS nesta ronda): crédito do SFN R$ 7,5 trilhões
(+7,8% em 12 meses); inadimplência total 5,1% — recorde
desde o início da série em 2011; juro médio das concessões
32,9% a.a.; spread 22,1 p.p.; Selic 13,75% a.a.

### O que continua por verificar

- Origem da divergência TE: nasceu entre ago e set/2026;
  hipóteses restantes — mudança de safra do agregador ou
  leitura de outra tabela do BCB.
- Causa da quebra de regime em R2 (jan–mar vs abr–out).
- Citação directa de um documento do BCB com as fórmulas
  de R1/R2 por extenso: por localizar (em aberto desde a
  ronda 13); a fonte didáctica publicada confirma a
  formulação, mas não é do BCB.
- Próxima divulgação (dados de nov/2026): esperada
  28/12/2026 (MQL5, TradingEconomics, svmuu; for-ex.news
  discorda); nenhuma confirmação nova nesta ronda.
- "Selected Economic Indicators" do BCB
  (aprendervalor.bcb.gov.br): tentativa de leitura em
  08/12/2026 devolve só o chrome da página (JavaScript);
  tabela não recuperável por leitura de texto.
- Nenhum dado real de banco, nenhuma afirmação de
  solvência sobre banco nomeado — conforme as regras.

### Leituras para o projeto

- A divergência TE ganhou uma cronologia: um agregador
  secundário pode estar certo durante meses e depois
  divergir ~R$ 2,6 bilhões e ficar divergido — e nada no
  seu próprio sítio denuncia o erro. Só a comparação
  directa com a fonte primária o detecta, e a nota de
  imprensa foi o desempate que ilibou a fonte primária.
  Uma prova de passivos que dependesse de agregadores
  herdaria esse erro sem o saber.
- A quebra em R2 é o segundo aviso do mesmo tipo, do lado
  da fonte primária: K passou de ~1,40 para ~1,51 num mês
  por movimento das reservas. Uma especificação que trate
  o multiplicador como parâmetro estável leria mal o
  sistema; K é um resultado, não uma constante.

### Referências desta secção

- Banco Central do Brasil, SGS — API consultada em
  08/12/2026: fim de período 27791 (M1), 27810 (M2),
  27813 (M3), 27815 (M4), 1788 (base), 7534 (K); médias
  mensais 27788 (M1), 1785 (base), 27786 (PMPP), 27787
  (DV), 1783 (circulação), 1784 (reservas), 7530–7534
  (C, D, R1, R2, K); 27841 (M1 com ajuste sazonal).
- Banco Central do Brasil, "Estatísticas monetárias e de
  crédito", nota para a imprensa de 27/11/2026 — texto
  integral lido via
  `bcb.gov.br/estatisticas/estatisticasmonetariascredito`
  (página rastreada 07/12/2026): §3 "Agregados monetários"
  (M1 R$ 650,7 bi; base R$ 438 bi; M2 R$ 7,9 tri; M3
  R$ 14,3 tri; M4 R$ 16,2 tri; taxas mensais); §2 crédito
  (SFN R$ 7,5 tri; inadimplência 5,1%, recorde desde 2011;
  juro médio 32,9% a.a.; spread 22,1 p.p.).
- TradingEconomics, "Brazil Money Supply M1/M2/M3/M0"
  (rastreio de 06/12/2026): out 653.296.000; set
  654.222.000 — inalterados desde as rondas 13, 22 e 30.
- Eulerpool, "Money Supply M1 of Brazil" (rastreio de
  30/11/2026): out 653,3; set 654,22; ago 652,9; jul
  644,05 (B BRL) — reproduz a série do TE.
- Banco Central do Brasil, "Selected Economic Indicators"
  (aprendervalor.bcb.gov.br) — tentativa de leitura em
  08/12/2026: só o chrome da página; tabela não
  recuperável por leitura de texto.

## 10.21 Quinta volta MED/SPI (dez/2026): nenhum mês novo — quarta coleta seguida idêntica; primeira revisão da série diária; IN BCB 766/767 com vigências e TransactionDepth; regras de março de 2027; o REF mede o Pix em 31% do varejo

**Resultado em resumo:** nenhum mês novo e nenhuma
revisão na série mensal — **quarta coleta seguida
idêntica** (rondas 14, 23, 31 e 41). O valor da ronda
está em quatro pontos: **(1)** a **primeira revisão
detectada na série diária** do SPI: 06/12/2026 foi
revisto em alta (+34.520 transações; +R$ 11,99 mi) entre
a coleta da ronda 31 e esta — a série diária mexe
depois de publicada, a mensal não; **(2)** a IN BCB 766
ganhou precisão normativa — **IN BCB 767/2026**,
vigências por seção (01/09 e 26/10/2026) e a camada
**TransactionDepth** (a profundidade de cada movimento
no grafo de rastreamento); **(3)** duas datas futuras
distintas agora documentadas: comunicação sobre
marcações de fraude em **01/02/2027** (item em aberto
desde a ronda 31) e melhorias de contestação +
comprovantes exclusivamente transacionais em
**01/03/2027** (Shipay, 02/12/2026); **(4)** o
**REF de outubro de 2026** (fonte primária, lido nesta
ronda) mede o Pix: **31,0% dos pagamentos de varejo** no
1º semestre de 2026, +19,3% em 12 meses, 99% das
transações processadas pelo SPI em até **0,364
segundos**. Adicionado este §10.21 ao doc 10; §11.5 do
doc 11 actualizado (quinta verificação; jan–jun/2026 a
100%; parcial de dezembro; REF).

### Nenhum mês novo — quarta coleta seguida idêntica

- **BCB Olinda API, `EstatisticasFraudesPix`**,
  consultada em 08/12/2026 ~14:36 -03: 58 meses,
  jan/2022–out/2026, **byte-idêntica** ao arquivo da
  ronda 31 (comparação campo a campo, zero diferenças).
  Arquivo bruto salvo em `hidden_files/
  med_fraudes_2026-12-08_round41.json` (goal workspace).
- **BCB Olinda API, serviço SPI**: `PixDisponibilidadeSPI`
  (69 meses, fev/2021–out/2026, idêntica);
  `PixInterrupcaoSPI` (só o evento de 22/08/2026,
  10m55s, mais a linha TOTAL — idêntica). Arquivos brutos
  em `hidden_files/` (`spi_disponibilidade_2026-12-08_
  round41.json`, `spi_interrupcoes_2026-12-08_round41.json`).
- Dados de nov/2026 do MED e da disponibilidade do SPI:
  aguardar a divulgação do fim de dezembro de 2026
  (~31/12/2026, pela regra dos 30 dias; nota de imprensa
  esperada 28/12/2026).

### A série diária: um dia novo e a primeira revisão

**BCB Olinda API, `PixLiquidadosAtual`**, consultada em
08/12/2026 ~14:36 -03: 2.226 dias, 03/11/2020–
07/12/2026 (arquivo bruto completo em `hidden_files/
pix_liquidados_spi_diario_2026-12-08_round41_full.json`).

- Dia novo: **07/12/2026 — 292.318.058 Pix,
  R$ 187.595.221,40 mil (R$ 187,6 bi)**.
- **Revisão de 06/12/2026** (primeira detectada nesta
  série em todas as rondas que a coletam — 23, 31, 41):

| Campo (06/12/2026) | Ronda 31 | Ronda 41 | Diferença |
|---|---|---|---|
| Quantidade | 218.088.064 | 218.122.584 | +34.520 |
| Canal primário | 217.371.183 | 217.405.703 | +34.520 |
| Total (R$ mil) | 32.409.137,28 | 32.421.124,40 | +11.987,12 |
| Média (R$) | 148,61 | 148,64 | +0,03 |

  O canal secundário não mudou (716.881): a revisão é
  toda no canal primário. Nenhum outro dia foi revisto.
- Totais mensais re-verificados contra a série completa:
  **nov/2026: 7.278.057.906** transações, R$ 3.263,35 bi
  (+12,65% vs nov/2025 — confirma os "+12,6%" do §11.5);
  **jan–nov/2026: 76.297.896.803** vs 64.221.482.620 em
  jan–nov/2025 (**+18,80%** — confirma os "+18,8%" do
  §11.5); **dez/2025: 7.098.633.064** (confirma os
  "7,10 bilhões" do Relatório Anual do SPI 2025);
  **01–07/12/2026 (parcial): 1.987.036.883** transações,
  R$ 907,31 bi.
- O recorde de 04/12/2026 (330.506.576; R$ 188,19 bi)
  continua a ser o máximo da série; 05/12 (300.465.484)
  e 07/12 (292.318.058) não o superam.

### Disponibilidade: janeiro–junho de 2026 a 100%

Cálculo directo sobre a série primária
(`PixDisponibilidadeSPI`, 69 meses):

- **Jan–jun/2026: 100,00000% nos seis meses** — confirma
  a compilação secundária (opservices, consulta de
  08/08/2026) com a fonte primária.
- **27 meses a exactamente 100%** em toda a série
  (fev/2021–out/2026).
- Média de 2025: **99,99407%**; os "99,98%" do
  Relatório Anual do SPI 2025 correspondem ao índice
  mensal de dezembro (99,98138%), como o §11.5 já
  regista — não à média anual.
- Pior mês continua a ser **mai/2021 (99,90812%)**;
  nenhum mês abaixo do mínimo normativo de 99,90%.

### IN BCB 766: vigências por seção, IN 767 e TransactionDepth

O texto directo da **Instrução Normativa BCB nº 766**
continua por ler, mas a ronda fechou a sua cronologia
normativa com fontes secundárias convergentes:

- **IN BCB nº 766, de 27/07/2026** — divulga a versão
  8.5 do Manual Operacional do DICT, parte integrante do
  Regulamento do Pix (jusdocs; cryptoid; blog Ailos).
- **IN BCB nº 767/2026 (DECEM), de 30/07/2026** —
  alterou o art. 3º, I, da IN 766 e fixou
  **01/09/2026** para a vigência das alterações nas
  seções **20.1.1, 20.1.9 e 20.2** do manual (jusdocs;
  cryptoid). É a norma que faltava para fechar a data de
  01/09/2026 registada desde a ronda 23.
- **Seções 10.1 e 20.1.5** (notificação de infração e
  análise) tinham vigência original em **10/08/2026** e
  foram **adiadas para 26/10/2026** (Gazeta Mercantil,
  ~23/11/2026). A capa do manual vigente (v8.4)
  confirma: a v8.5 tem vigências em **1º de setembro e
  26 de outubro de 2026**.
- A camada de 26/10/2026 é a **TransactionDepth**: a
  informação que identifica **em qual camada da
  sequência de transferências está cada movimentação**
  relacionada ao dinheiro contestado — a profundidade da
  transação dentro do grafo (Gazeta Mercantil). O manual
  já trabalha com parâmetros de número máximo de
  transações, janela de tempo entre movimentações e
  profundidade máxima do grafo.
- **§20.1.9** disciplina a contestação de transação de
  devolução por fraude — a janela de 80 dias do
  recebedor, contados da devolução (jusdocs). As seções
  20.1.1 e 20.2 cobrem a janela de 80 dias da vítima,
  contados da transação.
- Detalhes operacionais do manual, via fonte secundária
  (maicontech): o manual define fraude incluindo
  expressamente os **golpes de engenharia social**; as
  causas declaradas ao abrir o processo são golpe ou
  estelionato, transação não autorizada, coerção, e
  acesso e autorização fraudulenta; o próprio sistema do
  BCB valida se a transação está dentro do prazo de 80
  dias; a abertura deve ocorrer de forma imediata, logo
  após a reclamação do cliente.
- **Resolução BCB nº 103/2021, art. 41-A**: qualquer
  devolução no Pix deve ser iniciada em até **90 dias**
  da transação original (investidorinvest; maicontech).
- Registos de fonte secundária única, a confirmar na
  fonte primária: **Resolução BCB nº 559/2026** alterou
  o art. 41-D, §1º (o bloqueio completa-se à medida que
  entra dinheiro na conta — investidorinvest); a
  instituição recebedora tem **sete dias corridos**
  para analisar o caso (ccmadvocacia).

### Regras anunciadas para 01/03/2027 — e a data de 01/02/2027

**Shipay (02/12/2026)**, "MED 2.0: Como As Novas Regras
Do Pix Reforçam A Segurança Contra Fraudes?":

- Em setembro de 2026 o BC anunciou melhorias na
  experiência de contestação, com regras em vigor em
  **1º de março de 2027**: identificação mais clara do
  tipo de golpe ou fraude sofrido; campos para
  contextualizar e detalhar o ocorrido; possibilidade de
  anexar documentos e comprovantes; orientações para
  situações fora dos critérios do MED.
- A partir de **1º de março de 2027** os comprovantes de
  Pix deverão ter finalidade **exclusivamente
  transacional** — sem propagandas, ofertas comerciais,
  hiperlinks ou outros conteúdos sem relação com o
  pagamento — para evitar que sejam usados para
  disseminar links fraudulentos.
- **Não confundir com 01/02/2027**: a comunicação sobre
  marcações de suspeita de fraude prevista para
  01/02/2027 (item em aberto desde a ronda 31, via blog
  Plano na Web a partir da agenda do Fórum Pix) é outra
  entrega, com outra data. São duas datas futuras
  distintas; ambas seguem sem texto primário.

### O REF de outubro de 2026 mede o Pix — fonte primária

**Banco Central do Brasil, *Relatório de Estabilidade
Financeira*, v. 25, n. 2, outubro de 2026, §1.4
"Sistemas do mercado financeiro"** (texto integral lido
nesta ronda, `bcb.gov.br/content/publicacoes/ref/202610/
RELESTAB202610-refPub.pdf`):

- "No semestre, essa ferramenta de pagamento instantâneo
  chegou a representar **31,0% do total de pagamentos de
  varejo**." O Sumário Executivo repete "cerca de 31%".
- "O crescimento no volume de transações foi de **19,3%
  nos últimos doze meses** (Gráfico 1.4.3), e a maior
  parte das transações ocorreu entre pessoas e empresas
  (**P2B**) (Gráfico 1.4.4)."
- "Ainda no semestre, o SPI manteve disponibilidade
  **acima de 99,9%** em todo o período, e **99% das
  transações foram processadas pelo SPI em até 0,364
  segundos**."
- Leitura do projeto: o p99 observado (0,364 s) está
  ~12,6× abaixo do tecto do ANS (99% < 4,6 s, Manual de
  Tempos do Pix §5.1 — ver §11.5): a latência não é a
  restrição activa do trilho; o tecto é folga, não
  limite. O gráfico 1.4.4 mostra a P2B a subir de ~36%
  (dez/23) para ~46% (jun/26), coerente com os 44,62%
  de dez/2025 do Relatório Anual do SPI 2025 (§11.5).

### Leituras para o projeto

- A primeira revisão da série diária é um aviso pequeno
  e útil: até a série primária diária mexe depois de
  publicada (+34.520 transações num domingo). Uma prova
  que fixe um agregado diário tem de registar a data da
  coleta e tolerar revisões tardias; a série mensal, pelo
  contrário, está congelada há quatro coletas seguidas.
- A TransactionDepth torna o grafo de rastreamento
  explícito no próprio protocolo: a maquinaria de fraude
  do BCB já carrega a profundidade de cada salto. Uma
  camada de prova de passivos que referencie fluxos
  contestados deveria poder nomear a profundidade do
  salto também — o vocabulário já existe no manual do
  DICT.
- O REF dá ao projeto a sua primeira medida primária de
  escala relativa: o Pix é 31% do varejo. O estoque que
  o BankProof prova é o estoque por trás de quase um
  terço dos pagamentos de varejo do país — e o trilho
  que o move processa 99% em menos de 0,4 segundos.
  A prova tem de ser tão rápida de verificar quanto o
  trilho é de liquidar, ou será ignorada.

### Referências desta secção

- Banco Central do Brasil, Olinda — `EstatisticasFraudesPix`
  (58 meses, jan/2022–out/2026), `PixDisponibilidadeSPI` (69
  meses, fev/2021–out/2026), `PixInterrupcaoSPI`,
  `PixLiquidadosAtual` (2.226 dias, 03/11/2020–07/12/2026);
  coletadas via API em 08/12/2026; arquivos brutos em
  `hidden_files/` (goal workspace).
- Banco Central do Brasil, *Relatório de Estabilidade
  Financeira*, v. 25, n. 2, outubro de 2026, §1.4 e Sumário
  Executivo (bcb.gov.br) — Pix 31,0% do varejo; +19,3% em
  12 meses; 99% das transações em até 0,364 s; SPI acima de
  99,9% no semestre.
- Gazeta Mercantil (~23/11/2026), "Pix: Banco Central adia
  para 26 de outubro nova camada de rastreamento contra
  fraudes" — adiamento de 10/08 para 26/10/2026; seções
  10.1 e 20.1.5; TransactionDepth; Manual DICT v8.4/v8.5
  (fonte secundária).
- jusdocs.com, "Nova regra do Pix MED e Sisbajud: prazos
  para o advogado" — IN BCB 766 (27/07/2026); IN BCB
  767/2026 (30/07/2026) e o art. 3º, I; §20.1.9 e os 80
  dias do recebedor; 26/10/2026 para §§10.1 e 20.1.5
  (fonte secundária).
- cryptoid.com.br, "Pix avança em maturidade regulatória
  com novo MED" — IN 766 e IN DECEM 767 (30/07/2026);
  paridade de prazos (fonte secundária).
- maicontech.com, "Fui vítima de golpe no WhatsApp e no
  Pix: o que fazer agora" — definição de fraude no manual
  (engenharia social incluída); causas declaradas;
  validação do prazo de 80 dias pelo sistema do BCB;
  art. 41-A e os 90 dias (Res. BCB 103/2021)
  (fonte secundária).
- investidorinvest.com.br, "Caí em um golpe: o que fazer
  agora" — Manual do DICT 8.5, seções 20.1.1 e 20.2;
  Res. BCB 559/2026 e o art. 41-D, §1º (fonte secundária
  única para a 559/2026).
- ccmadvocacia.com.br, "Caí em golpe na Black Friday, o
  que fazer agora" — sete dias corridos para análise pela
  instituição recebedora (fonte secundária).
- Shipay (02/12/2026), "MED 2.0: Como As Novas Regras Do
  Pix Reforçam A Segurança Contra Fraudes?" — melhorias de
  contestação e comprovantes exclusivamente transacionais
  a partir de 01/03/2027 (fonte secundária).
- O Banco Digital (11/11/2026), "Pix ganha peso no varejo
  e chega a 31% dos pagamentos no Brasil" — cobertura do
  REF de outubro de 2026 (fonte secundária; números
  confirmados no texto primário do REF nesta ronda).

### O que continua por verificar

- **Texto directo da IN BCB 766** (segue por ler
  directamente; agora com os ponteiros exactos: IN 766
  de 27/07/2026, IN 767 de 30/07/2026, Manual do DICT
  v8.5 §§10.1, 20.1.1, 20.1.5, 20.1.9, 20.2).
- **Res. BCB 501/2025, Res. BCB 546/2026 e IN BCB 746**
  por confirmar na fonte primária. A 546/2026 ganhou
  segunda corroboração secundária (Cristiano Emidio,
  05/12/2026, lista-a como alteração à Res. BCB 1/2020
  juntamente com as Res. 103/2021 e 493/2025).
- **Res. BCB 559/2026** (art. 41-D, §1º) e os **sete dias
  corridos de análise** — fonte secundária única cada.
- Dados de **nov/2026** do MED e da disponibilidade do
  SPI: aguardar ~31/12/2026.
- **Comunicação sobre marcações de suspeita de fraude
  (01/02/2027)** e **regras de contestação/comprovantes
  (01/03/2027)**: textos primários pendentes.
- Causa do evento de indisponibilidade do SPI de outubro
  de 2025 (~25 min): não verificável pelo endpoint de
  eventos (só retém 3 meses) nem pelo Relatório Anual do
  SPI 2025.
- O Povo+ (R$ 24,52 bi / 8,9% para jan/2022–abr/2026) não
  reproduzido exactamente (directo: R$ 24,49 bi / 9,01%)
  — possivelmente dados pré-revisão; fica como não
  verificado.
- No real bank data, no solvency claim about any named bank
  — per the rules.

## 10.22 Quinta volta Drex (dez/2026): a contradição da página oficial sumiu entre as duas leituras do dia; a CVM admite as redes e o registro avança por outra via (CNJ/SERP)

**Resultado em resumo:** a página oficial do Piloto Drex foi
re-verificada ao vivo nesta ronda (08/12/2026, 15h37–15h39
-03) e **mudou desde a leitura das 05h38 do mesmo dia**:
a frase "a segunda fase do Piloto Drex está em execução
desde setembro de 2024" — a contradição interna registrada
na §10.19 — **desapareceu da página**; "setembro" não
ocorre mais e "execução" aparece uma só vez, no parágrafo
do CEG. Fases 1 e 2 seguem "Encerrada", o relatório da
fase 2 segue "em construção" sem link, e a página continua
sem "gravame", sem "2026" e sem qualquer data de
lançamento. Na adjacência, três pontos novos: **(1)** o
artigo da Inovativos foi lido integralmente — os R$ 10 bi
e o "50×" continuam sem segunda fonte, e o artigo exagera
ao dizer que o BCB "anunciou" o desligamento, o que nenhuma
fonte primária confirma; **(2)** a admissão das redes da
ABToken no piloto DLT da CVM foi confirmada por várias
fontes secundárias, mas a FCM.law precisa o alcance: a
admissão é automática, só confere requisitos, e **não é
juízo de mérito** sobre a tecnologia — e a divergência
09/11 vs 05/11 para o início dos testes resolve-se
parcialmente, porque a CVM não divulgou data de início;
**(3)** a reconciliação de gravames ganhou uma **via
paralela com calendário publicado**: o CNJ, pelo Provimento
242/2026, organizou a base nacional de RTDPJ no SERP, e a
Portaria ON-RTDPJ 1/2026 colocou em produção a Central
Nacional de Garantias (CNG), com lotes de dados a partir
de 24/05/2027. Nada de novo sobre o relatório semestral ao
TCU (quarta busca sem registro público) nem sobre o PL
3.341/2024 (API da Câmara indisponível pela terceira vez).

### 1. A página oficial, re-verificada ao vivo — a contradição desapareceu

A página `bcb.gov.br/estabilidadefinanceira/piloto-drex`
foi lida diretamente pelo navegador em 08/12/2026,
15h37–15h39 -03 (tarefa do navegador
`browser-task:ab25fcc5-f9f6-5210-8f75-18f97521b66c`:
primeira abertura em branco, como na ronda 32; um único
recarregamento renderizou o corpo por completo; o banner
de cookies aparece no rodapé e não impede a leitura; as
seções sanfonadas da Fase 2 foram expandidas para ler o
conteúdo oculto).

- **Fases:** os títulos exatos são "Fase 2 (Encerrada)" e
  "Fase 1 (Encerrada)". Texto de abertura: "O Piloto Drex
  é a fase de testes para operações com a moeda digital
  brasileira, o Drex, anteriormente chamada de Real
  Digital."
- **A frase em execução sumiu.** A frase "a segunda fase
  do Piloto Drex está em execução desde setembro de 2024",
  registrada nas rondas 24 e 32 e na §10.19, **não aparece
  em nenhum lugar da página**. A palavra "setembro" não
  ocorre no texto, e "execução" ocorre uma só vez, no
  parágrafo do Comitê Executivo de Gestão (CEG): "O CEG do
  Piloto RD possui natureza deliberativa e atribuições
  específicas para a governança e execução dos trabalhos do
  Piloto RD." **Não há mais contradição** entre o título
  "Fase 2 (Encerrada)" e o corpo do texto.
- **Relatório da fase 2:** segue "em construção", sem
  link. O título exato é "Relatório do Piloto Drex fase 2
  (em construção)", exibido apenas como cabeçalho. Em
  contraste, o relatório da fase 1 ("Relatório do Piloto
  Drex fase 1") tem link para download.
- **Termos buscados:** "gravame" e "gravames" não aparecem
  em nenhum lugar da página. "2026" também não aparece em
  nenhum lugar do corpo. As buscas por "lançamento",
  "2025", "2026" e "segundo semestre" não retornaram nenhum
  resultado — **nenhuma menção a data de lançamento nem ao
  segundo semestre de 2026**.
- **Notícias relacionadas:** a seção "Notícias" lista 4
  itens, mas **a página não exibe datas de publicação ao
  lado deles** (nem no texto, nem na renderização visual,
  nem nos endereços dos links, que contêm apenas códigos
  numéricos): a) "Inscrições para a segunda fase do Piloto
  Drex estão abertas até 29 de novembro"; b) "BC publica
  regulamento para segunda fase do Piloto Drex. Inscrições
  serão de 14/10 a 29/11"; c) "Banco Central inicia segunda
  fase do Piloto Drex"; d) "BC divulga as diretrizes do
  projeto-piloto do Real Digital." A seção vizinha "Notas à
  imprensa" traz 3 itens, também sem datas exibidas, exceto
  o ano "– 2023" dentro do título "Banco Central divulga
  diretrizes atualizadas do Projeto-Piloto do Real Digital
  – 2023". (Na ronda 32 as notícias relacionadas foram
  datadas uma a uma — 18/10/2024, 10/10/2024, 23/09/2024,
  08/03/2023 — o que indica que **o bloco de notícias
  também mudou** entre as leituras, ou que as datas então
  registradas vieram dos destinos dos links; fica
  registrado como divergência entre leituras, não como
  fato resolvido.)
- **Conteúdo das seções expandidas da Fase 2:** a "Etapa 1:
  Iniciada — Divulgação da lista dos 13 temas selecionados
  para a segunda fase do Piloto Drex" lista os 13 temas
  (cessão de recebível; crédito colateralizado em CDB;
  crédito colateralizado em títulos públicos; trade finance;
  otimização do mercado de câmbio; piscina de liquidez para
  títulos públicos; CCB; debêntures; ativos do agronegócio;
  CBIO; automóveis; imóveis; ativos em redes públicas) e a
  seção "Participantes" lista dezesseis consórcios ou
  empresas participantes.

**O que isto corrige:** a §10.19 registrava a contradição
interna como o estado da página. Entre as leituras ao vivo
das 05h38 e das 15h37 de 08/12/2026 a página foi alterada
— sem comunicado do BCB sobre a edição — e a contradição
deixou de existir. Duas leituras são possíveis e ficam
registradas: (a) o BCB editou silenciosamente a página
hoje; (b) a renderização anterior captou um texto que já
não é servido. Em qualquer dos casos, **o achado da §10.19
não é mais o estado atual da página**, e a correção está
anotada na §10.19 (§5 e "Leituras").

### 2. Inovativos, lido integralmente — R$ 10 bi e "50×" continuam sem segunda fonte; o artigo exagera sobre o desligamento

O artigo "O Brasil tem a infraestrutura. Falta o arcabouço
e a tokenização pode ser o caminho para juros mais baixos"
(Inovativos; rastreado em 08/12/2026, 13:32 UTC; sem
autoria ou data no texto extraído; âncoras internas: Copa
do Mundo de 2026 e reunião do Copom de junho de 2026, com
a Selic a 14,25% ao ano) foi lido integralmente nesta
ronda. É o mesmo artigo citado na §10.19 §5 — e a leitura
integral **não o promove a segunda fonte**:

- **R$ 10 bi/ano:** "A estimativa do próprio Banco Central
  é que as ineficiências no registro e verificação de
  garantias custam ao sistema financeiro nacional cerca de
  R$ 10 bilhões anuais." O valor é **atribuído** a uma
  estimativa do BCB, sem documento do BCB citado — e nenhum
  documento do BCB com esse número foi encontrado em cinco
  rondas. Continua **não verificado como fato**; citar
  apenas como "atribuído pelo Inovativos a uma estimativa
  do BCB".
- **"50×":** "A criptografia homomórfica testada nos
  pilotos aumenta a complexidade computacional em 50 vezes,
  tornando-a inviável para operações em tempo real."
  Continua **fonte única (o mesmo artigo)**, sem segunda
  fonte.
- **Exagero registrado:** o artigo afirma que "Em novembro
  de 2025, o Banco Central anunciou o desligamento da
  plataforma original do Drex". Isso **conflita com o
  apurado**: segundo a Vault Capital (lido 25/11/2026), o
  BCB não comentou nem publicou nota sobre o desligamento —
  foram reportagens que noticiaram. Fontes secundárias
  estão a transformar reportagem em "anúncio do BCB"; é
  mais um caso para a disciplina da tabela "quem diz / data"
  da §10.10.
- **Outros números do artigo** (mercado de ativos
  tokenizados acima de R$ 2,8 bi em janeiro de 2026; XDC
  Network com R$ 2,68 bi em emissões; spread médio de 61,5%
  ao ano; rotativo acima de 428% ao ano): fonte única,
  contexto apenas — **não usados como fatos** nesta ronda.

### 3. Adjacência: o piloto DLT da CVM entra em execução — admissão confirmada, mas admissão não é juízo de mérito

A admissão das duas redes de teste da ABToken, registrada
na §10.19 a partir do BitNotícias (06/12/2026), foi
**confirmada por várias fontes secundárias independentes**:
Portal do Bitcoin (04/12/2026, via Mundo das Fintechs),
Livecoins (05/12/2026), BitNotícias (06/12/2026, 20h00
UTC), Brasil Inovador, LetsMoney e Cripto.press. Detalhes
novos ou precisados:

- **Data exata da decisão: segue sem comunicado oficial.**
  O Mundo das Fintechs registra: "até a publicação desta
  matéria, a admissão foi informada pelo Portal do Bitcoin;
  não localizamos comunicado da CVM ou da ABToken com a
  data exata da decisão." A data "06/12/2026" da §10.19 é
  a data da reportagem do BitNotícias, não a data de uma
  decisão publicada.
- **Participantes:** Itaú, Inter, Mercado Bitcoin e Parfin
  participam das propostas da ABToken (Mundo das Fintechs;
  protocolo de 06/11/2026). A CertiK confirmou
  participação no projeto em 28/11/2026 (TechCripto).
- **Alcance da admissão (FCM.law):** a admissão das redes
  de teste pelo Comitê Gestor é **automática e sem limite
  de número**, restrita à conferência de requisitos de
  entrada (legitimidade do proponente, tempestividade,
  conteúdo mínimo, requisitos técnicos de acesso do
  regulador). A própria Resolução CVM 249 registra que o
  ingresso no piloto **não implica manifestação da CVM
  sobre a conformidade, a viabilidade, a segurança ou a
  adequação regulatória** das tecnologias ou dos modelos
  testados. Não há juízo de mérito sobre a tecnologia nem
  sobre o modelo de negócio — é conferência de requisitos,
  não validação de produto. A frente Regulatória e
  Normativa do GTT cumpriu sua missão e se encerrou, tendo
  produzido o regime experimental que virou a Resolução
  249.
- **Início dos testes — divergência parcialmente
  resolvida:** a FCM.law registra que "a CVM não divulgou,
  na comunicação das 11 propostas, data de início" dos
  testes. Logo, **nenhuma das duas datas é data publicada
  pelo regulador**: 09/11/2026 (Mattos Filho) e 05/11/2026
  (Livecoins, "Projeto Vértice" da BEE4 e Núclea) são
  inferências secundárias divergentes. A janela de 60 dias,
  prorrogável por 30, conta-se do fim do prazo para
  propostas (LetsMoney). A data exata de início segue sem
  fonte primária.
- **O que os testes vão medir:** DvP com verificação de
  saldos antes e depois da liquidação e rejeições por
  insuficiência de fundos; chave de auditoria gerada pela
  CVM para consultar saldos cifrados; relatórios
  quinzenais; distinção explícita entre o verificável
  direto na rede e o dependente de cadastro off-chain
  (LetsMoney; Cripto.press; Brasil Inovador).

### 4. A outra via para os gravames: CNJ Provimento 242/2026 e a CNG entram em produção com calendário publicado

Enquanto a entrega de gravames do Drex segue sem comunicado
do BCB, **o problema que ela deveria resolver já tem uma
via paralela em andamento, com calendário publicado** — no
sistema de registros públicos, não no BCB:

- **CNJ, Provimento n. 242, de 21 de julho de 2026** (texto
  integral lido via `atos.cnj.jus.br` — fonte primária):
  altera o Código Nacional de Normas da Corregedoria
  Nacional de Justiça (Foro Extrajudicial) para dispor
  sobre a organização da **base de dados nacional do
  Registro de Títulos e Documentos e Civil de Pessoas
  Jurídicas** no âmbito do SERP (Sistema Eletrônico dos
  Registros Públicos), disciplinar o fluxo informacional
  registral, instituir os **identificadores nacionais dos
  atos registrais (NNP e MN-RTDPJ)** e estabelecer
  diretrizes de publicidade, monitoramento, fiscalização e
  governança de dados. A base fica sob responsabilidade do
  Operador Nacional do RTDPJ (ON-RTDPJ), com a Central
  RTDPJ Brasil como infraestrutura tecnológica operacional.
- **ON-RTDPJ, Portaria n. 1, de 27 de novembro de 2026**
  (publicada em 30/11/2026; IRTDPJ Brasil): oficializa a
  disponibilização do **ambiente de produção da plataforma
  nacional, inclusive da Central Nacional de Garantias e de
  Direitos sobre Bens Móveis (CNG)**, com especificações
  técnicas, manuais operacionais e calendário de adequação:
  sistemas adaptados até **23/05/2027** (extratos
  eletrônicos e NNP obrigatório); declaração inicial dos
  acervos até **26/05/2027**; envio dos lotes de dados a
  partir de **24/05/2027**, começando pelos atos de
  01/01/2020 a 23/05/2027 e recuando em intervalos de cinco
  anos (2015–2019, 2010–2014, 2005–2009...).
- **Contexto (Migalhas, Emílio Guerra, 26/11/2026; também
  Cartório Gaúcho, 26/11/2026):** a Lei 14.382/2022 deu aos
  registros públicos a infraestrutura nacional do SERP e
  incluiu entre seus objetivos a consulta aos gravames
  incidentes sobre bens móveis e imóveis; a CNG deve reunir
  indisponibilidades, ônus, gravames e constrições sobre
  bens móveis, por indicador pessoal e por indicador real.
  A tese do artigo — de que o registro público já é o
  concentrador oficial dos ônus — é **opinião do autor**,
  não fato; o que é fato é o calendário normativo acima.

### 5. O que continua não verificado

- **Relatório da fase 2 do Piloto Drex:** segue "em
  construção" desde pelo menos nov/2026; quando publicado,
  é a próxima fonte primária a ler para este tópico.
- **Primeiro relatório semestral do BCB ao TCU** (Acórdão
  288/2026-Plenário): **quarta busca sem registro público**
  (rondas 15, 24, 32 e 42). A ficha-síntese do acórdão
  confirma a determinação; nenhum envio ou publicação foi
  encontrado.
- **PL 3.341/2024:** sem movimentação nova encontrada; a
  ficha oficial continua por ler — a **API de dados abertos
  da Câmara está indisponível pela terceira vez** (rondas
  24, 32 e 42; tentativa desta ronda: `curl` devolveu
  HTTP 000, falha de conexão). As buscas devolvem apenas
  material de 2024/2025. O PL 4.212/2025 também não teve
  movimentação nova localizada (segue pendente de CFT e
  CCJ, conforme a ronda 32).
- **Número da PEC** (Zanatta, 03/11/2024): em branco no
  próprio documento; segue por verificar na ficha oficial.
- **R$ 10 bi/ano e "50×"** (Inovativos): fonte única,
  opinião — não citar como fato (ver §2).
- **Início exato dos testes do piloto DLT da CVM:**
  parcialmente resolvido (ver §3) — nenhuma data publicada
  pelo regulador; as duas datas secundárias divergem.
- **Data exata da admissão das redes da ABToken:** sem
  comunicado da CVM ou da ABToken localizado.
- **Texto da IN BCB 766** (segue por ler diretamente;
  ponteiros exatos na ronda 41: IN 766 de 27/07/2026, IN
  767 de 30/07/2026, Manual do DICT v8.5). **Actualização
  na sexta volta (§10.25):** conteúdo confirmado por seis
  fontes secundárias convergentes com detalhe por seção
  (vigências 10/08, 01/09 e 26/10/2026; prazo de 80 dias;
  revoga a IN 752); texto primário do DOU segue por
  localizar.
- **Datas de 2027/2028 para o Drex** (SoftPog, setembro de
  2026: primeira operação comercial para instituições em
  2027, acesso público por aplicativos bancários a partir de
  2028): **fonte única, sem documento do BCB — não
  verificado, não citar como fato**. O próprio artigo
  adverte que qualquer data específica deve ser tratada
  como estimativa.
- No real bank data, no solvency claim about any named bank
  — per the rules.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Página oficial do Piloto Drex (ao vivo, 08/12/2026 15h37–15h39) | Fases 1 e 2 "Encerrada"; relatório fase 2 "em construção" sem link; frase "em execução desde setembro de 2024" **desapareceu**; sem "gravame", sem "2026", sem "lançamento", sem "segundo semestre"; notícias sem datas exibidas | BCB, lida diretamente (tarefa `browser-task:ab25fcc5-f9f6-5210-8f75-18f97521b66c`) |
| 13 temas da fase 2; 16 consórcios participantes | Confirmados nas seções expandidas da página | BCB, lida diretamente |
| R$ 10 bi/ano; "50×" (criptografia homomórfica) | Atribuído a "estimativa do próprio Banco Central", sem documento citado; fonte única — **não verificado** | Inovativos, lido integralmente (rastreado 08/12/2026 13:32 UTC) |
| Desligamento da plataforma | Inovativos diz que o BCB "anunciou"; nenhuma fonte primária confirma — **exagero da fonte secundária** | Inovativos vs Vault Capital (25/11/2026) |
| CVM Piloto DLT — admissão ABToken | Confirmada por Portal do Bitcoin (04/12), Livecoins (05/12), BitNotícias (06/12); **sem comunicado oficial com a data exata** | Várias fontes secundárias; Mundo das Fintechs |
| CVM Piloto DLT — alcance da admissão | Automática, só requisitos; sem juízo de mérito; Res. 249 afasta manifestação sobre conformidade/viabilidade/segurança/adequação | FCM.law |
| CVM Piloto DLT — início dos testes | CVM não divulgou data de início; 09/11 vs 05/11 são inferências secundárias | FCM.law; Mattos Filho; Livecoins |
| CVM Piloto DLT — participantes | Itaú, Inter, Mercado Bitcoin, Parfin; CertiK desde 28/11/2026 | Mundo das Fintechs; TechCripto |
| CNJ Provimento 242/2026 | 21/07/2026; base nacional de RTDPJ no SERP; identificadores NNP e MN-RTDPJ | CNJ, texto integral (`atos.cnj.jus.br`) |
| ON-RTDPJ Portaria 1/2026 | 27/11/2026; CNG em produção; adaptação até 23/05/2027; lotes a partir de 24/05/2027 | IRTDPJ Brasil (30/11/2026) |
| TCU Acórdão 288/2026 | Quarta busca sem registro público do primeiro relatório semestral do BCB | TCU, ficha-síntese |
| PL 3.341/2024 | Sem movimentação nova; API da Câmara indisponível (3ª vez) | Buscas; `dadosabertos.camara.leg.br` (HTTP 000) |
| Previsão de 2º sem/2026 para gravames | Veio de declarações a jornalistas em 2025, não de cronograma publicado pelo BCB | Blog do Bitcoin (12/11/2026); Topaz (out/2026: até 06/10/2026 nenhum comunicado oficial com novo cronograma) |

### Leituras para o projeto (não são fatos do BCB)

- **A edição silenciosa é um ruído novo, pior que a
  contradição.** A página oficial muda sem aviso, sem
  comunicado e sem registro de versão: de manhã dizia uma
  coisa, à tarde diz outra. A regra do projeto — registrar
  a contradição, não escolher um lado — estende-se agora a
  **registrar a mudança, com os dois horários**. Uma prova
  que cite páginas ao vivo está a citar um alvo móvel; a
  prova tem de assentar em capturas datadas e compromissos
  publicados, não em páginas. É por isso que cada ronda
  registra a hora exata da leitura.
- **A via do registro compete com a via do Drex.** A CNG
  entra em produção com calendário publicado para concentrar
  exatamente os gravames que a primeira entrega do Drex
  deveria reconciliar. Se a entrega do Drex chegar, chegará
  a uma paisagem onde o concentrador oficial já existe — e a
  pergunta passa a ser de interoperabilidade, não de
  construção do zero. Para o objeto de prova, "gravame
  reconciliado" é uma afirmação verificável contra o
  registro público, não só contra uma plataforma do BCB.
- **Admissão não é verificação.** A precisão da FCM.law
  sobre o piloto DLT vale para o BankProof: participar de
  um piloto (ou ser admitido nele) é passar numa conferência
  de requisitos, não receber um atestado de mérito. A prova
  de passivos tem de distinguir as duas coisas com a mesma
  clareza — "admitido/participante" nunca pode ser lido como
  "solvente verificado". É o mesmo erro de categoria que o
  artigo da Inovativos comete ao transformar reportagem em
  "anúncio do BCB".
- **O contraste Drex–CVM agudiza-se noutra direção.** O
  piloto que existe (CVM) já admite redes, publica prazos e
  promete relatório público; o projeto que não entrega
  (Drex) nem sequer mantém a própria página estável ao longo
  de um dia. E o terceiro ator — o registro público — avança
  com calendário. O BankProof assenta em compromissos
  publicados e verificáveis; neste momento, o melhor exemplo
  vivo desse padrão no Brasil continua a ser o piloto DLT da
  CVM — e agora também a CNG.

### Referências desta seção

- Banco Central do Brasil, página oficial do Piloto Drex
  (`bcb.gov.br/estabilidadefinanceira/piloto-drex`) — lida
  diretamente pelo navegador em 08/12/2026, 15h37–15h39
  -03 (tarefa `browser-task:ab25fcc5-f9f6-5210-8f75-18f97521b66c`;
  primeira abertura em branco, recarregamento resolveu;
  seções da Fase 2 expandidas). Fases 1 e 2 "Encerrada";
  relatório da fase 2 "em construção" sem link; sem
  "gravame", "2026", "lançamento" ou "segundo semestre";
  notícias sem datas exibidas; 13 temas e 16 consórcios.
- Inovativos, "O Brasil tem a infraestrutura. Falta o
  arcabouço e a tokenização pode ser o caminho para juros
  mais baixos" — lido integralmente (rastreado em
  08/12/2026, 13:32 UTC). R$ 10 bi atribuído a "estimativa
  do próprio Banco Central"; criptografia homomórfica "50
  vezes"; "o Banco Central anunciou o desligamento" (sem
  fonte primária); mercado tokenizado acima de R$ 2,8 bi em
  jan/2026; XDC R$ 2,68 bi (contexto, fonte única).
- FCM.law, "Programa Piloto DLT: CVM recebe 11 propostas
  de teste" — admissão automática e sem limite de número;
  sem juízo de mérito; Res. 249 afasta manifestação da CVM
  sobre conformidade, viabilidade, segurança ou adequação;
  frente Regulatória e Normativa do GTT encerrada; "a CVM
  não divulgou, na comunicação das 11 propostas, data de
  início".
- Portal do Bitcoin (04/12/2026, via Mundo das Fintechs),
  Livecoins (05/12/2026), BitNotícias (06/12/2026, 20h00
  UTC), "CVM admite redes de teste da ABToken para testar
  liquidação de ativos tokenizados e operações
  confidenciais" — admissão das duas redes (multichain e
  Stellar; XDC e ZKsync); DvP; chave de auditoria da CVM;
  relatórios quinzenais.
- Mundo das Fintechs, "CVM admite redes de teste da ABToken
  e piloto de tokenização vai à execução" — "não localizamos
  comunicado da CVM ou da ABToken com a data exata da
  decisão"; participantes Itaú, Inter, Mercado Bitcoin e
  Parfin; protocolo de 06/11/2026.
- TechCripto, "CVM admite ABToken no piloto de tokenização
  com redes Stellar e ZKsync" — CertiK confirmou
  participação em 28/11/2026; CVM dialogou com Ripple,
  Stellar, Solana e B3 antes de definir as regras.
- LetsMoney, "Redes da ABToken entram no piloto de
  tokenização da CVM" — janela de 60 dias contada do fim do
  prazo para propostas; distinção entre o verificável na
  rede e o dependente de cadastro off-chain.
- Brasil Inovador, "ABToken entra no Programa Piloto DLT da
  CVM com testes para liquidação no mercado de capitais" —
  admissão em dezembro de 2026; relatórios quinzenais.
- Conselho Nacional de Justiça, **Provimento n. 242, de 21
  de julho de 2026** — texto integral lido via
  `atos.cnj.jus.br` (PDF): base nacional de dados do RTDPJ
  no SERP; identificadores NNP e MN-RTDPJ; Central RTDPJ
  Brasil; governança de dados.
- Operador Nacional do RTDPJ, **Portaria n. 1, de 27 de
  novembro de 2026** (IRTDPJ Brasil, 30/11/2026) —
  ambiente de produção da plataforma nacional, inclusive a
  CNG; adaptação até 23/05/2027; declaração inicial dos
  acervos até 26/05/2027; lotes a partir de 24/05/2027.
- Migalhas, Emílio Guerra (26/11/2026), "Quem garante o
  lastro? O Registro de Títulos e Documentos" — Lei
  14.382/2022 e SERP; CNG reúne indisponibilidades, ônus,
  gravames e constrições sobre bens móveis; tese do autor
  (opinião) de que o registro público é o concentrador
  oficial dos ônus. Também em Cartório Gaúcho (26/11/2026).
- Tribunal de Contas da União, Acórdão 288/2026-Plenário
  (sessão 11/02/2026, TC 008.229/2024-4, relator Min.
  Jhonathan de Jesus) — ficha-síntese; determinação de
  relatórios semestrais; quarta busca sem registro público
  de envio (rondas 15, 24, 32 e 42).
- Blog do Bitcoin (12/11/2026), "Drex: o que é o real
  digital e o que mudou em 2026" — nenhum comunicado do BCB
  anunciando o início da fase de gravames nem novo prazo
  oficial; a previsão de 2º sem/2026 veio de declarações a
  jornalistas em 2025.
- Topaz (blog, ~out/2026), "Blockchain: o que é e usos no
  setor financeiro" — "Até 6 de outubro de 2026, o BC não
  havia publicado comunicado oficial com o novo cronograma";
  entrevista de Fábio Araújo (Convergência Digital, ago/2025)
  como origem da previsão de gravames para o 2º sem/2026.
- SoftPog (setembro de 2026), "Drex in 2026: Why Brazil's
  Digital Currency Changed Direction" — operação comercial
  para instituições em 2027, acesso público a partir de 2028
  (fonte única, sem documento do BCB; o próprio artigo
  adverte que as datas são estimativas) — **não verificado**.
- CBDC Resources, "The State of CBDCs in 2026" — Fase 3
  (2026) sem blockchain nem tokenização, só instituições,
  foco em gravames; contagens de consórcios divergem do
  documentado (14 vs 16) — usado só para o escopo.
- Vault Capital (lido 25/11/2026), "Drex: o que é e o que
  mudou no projeto do Banco Central" — o BCB não comentou
  nem publicou nota sobre o desligamento da plataforma.
- Checked, not used: PaidPiper.News (25/11/2026), "Drex
  Wholesale CBDC Pilot Status Update 2026" — afirma que o
  relatório da fase 2 estava "previsto para o início de
  2026" (desatualizado, sem corroboração); CoinStats
  (20/03/2026), painel com Bruno Grossi (Inter) sobre
  privacidade — confirma a leitura das rondas anteriores,
  sem fato novo; Tecflow (19/08/2025) e profrodrigovic.com.br
  — reciclagem já documentada, sem fato novo; busca da API
  da Câmara (`dadosabertos.camara.leg.br`) — terceira falha
  consecutiva (HTTP 000).

## 10.23 Sexta volta SGS (dez/2026): nenhum mês novo; a identidade da base de outubro não é exacta — correcção ao §10.11; a data de 28/12 confirmada pelo próprio BCB

Fonte primária: **Banco Central do Brasil, SGS**, séries
consultadas diretamente na API do BCB
(`api.bcb.gov.br/dados/serie/bcdata.sgs.{código}/dados`) em
08/12/2026. Log completo:
`docs/research/2026-12-08-round-50.md`. Esta ronda abre a
**sexta volta** da fila original (a quinta volta esgotou-se
na ronda 49).

### Nenhum mês novo — e nenhuma revisão

A última observação continua sendo **outubro de 2026** em
todas as séries verificadas: fim de período (27791 M1,
27810 M2, 27813 M3, 27815 M4, 1788 base restrita, 7534 K)
e médias nos dias úteis (27788 M1, 1785 base, 27786 PMPP,
27787 DV, 1783 circulação, 1784 reservas). Os valores de
outubro são **idênticos** aos das rondas 02, 13, 22, 30 e
40 — nenhuma revisão desde a nota de imprensa de
27/11/2026. Fim de período, out/2026 (sem alteração): base
438.019.276; M1 650.687.929; M2 7.910.949.081; M3
14.266.116.876; M4 16.173.898.265; K 1,47 (R$ mil, exceto
K). A série M1 com ajuste sazonal (SGS 27841) continua um
mês atrás das demais: última observação setembro de 2026
(R$ 650.724.890 mil), sem avanço desde a ronda 13.

### Correcção: a identidade da base de outubro de 2026 tem +R$ 1 mil

Verificação exacta (R$ mil) das médias de outubro de 2026:

- Papel-moeda em circulação 382.353.711 + reservas
  bancárias 53.194.581 = **435.548.292**, contra base média
  **435.548.291** — diferença de **+1 (R$ 1 mil)**.
- A identidade do M1 é exacta em outubro: PMPP 336.231.701
  + DV 301.996.813 = 638.228.514 = M1 média.

O §10.11 afirmou que ambas as consistências de outubro
eram "exatas a R$ 1 mil de arredondamento" — **corrigido**:
só a do M1 o é; a da base desvia-se de R$ 1 mil. A
correcção está assinalada no próprio §10.11. A ronda 13
trabalhou com os valores arredondados a R$ 10 milhões
(382,35 + 53,19 = 435,54), nível em que o desvio é
invisível; só a soma exacta o revela.

### Re-verificação completa de maio–outubro de 2026

Todos os coeficientes publicados de mai–out/2026 foram
recalculados a partir das médias exactas (R$ mil) e
arredondam para os valores do SGS (7530–7534), sem
excepção — 30 acertos em 30:

| Mês | C | D | R1 | R2 | K (identidade = razão directa) |
|---|---|---|---|---|---|
| Mai | 0,5190 → 0,52 | 0,4810 → 0,48 | 0,1468 → 0,15 | 0,1676 → 0,17 | 1,4919 |
| Jun | 0,5214 → 0,52 | 0,4786 → 0,48 | 0,1433 → 0,14 | 0,1691 → 0,17 | 1,4906 |
| Jul | 0,5252 → 0,53 | 0,4748 → 0,47 | 0,1477 → 0,15 | 0,1679 → 0,17 | 1,4813 |
| Ago | 0,5245 → 0,52 | 0,4755 → 0,48 | 0,1504 → 0,15 | 0,1717 → 0,17 | 1,4757 |
| Set | 0,5254 → 0,53 | 0,4746 → 0,47 | 0,1496 → 0,15 | 0,1747 → 0,17 | 1,4721 |
| Out | 0,5268 → 0,53 | 0,4732 → 0,47 | 0,1527 → 0,15 | 0,1761 → 0,18 | 1,4653 |

Somadas às rondas 13, 22, 30 e 40, a reconstrução cobre
agora **dez meses consecutivos (jan–out/2026), 50 acertos
a duas casas**, com a identidade K exacta a quatro casas
em todos os meses.

Balanço das discrepâncias de R$ 1 mil no conjunto de dez
meses (2 identidades × 10 meses = 20 verificações): ago/2026
M1 −1 e base +1 (ronda 22); jun/2026 M1 −1 (ronda 30);
abr/2026 base +1 (ronda 40); **out/2026 base +1 (esta
ronda)**. São 5 resultados em 20 que se desviam de
exactamente R$ 1 mil, 15 exactos — nenhum desvio maior que
R$ 1 mil em dez meses. Leitura: ruído de arredondamento na
publicação (os componentes são arredondados
independentemente antes de somar), não erro de fórmula. A
reconstrução continua válida, com a ressalva agora
quantificada: cerca de 1 em cada 4 identidades mensais
desvia-se de R$ 1 mil.

### A deriva do R2, maio–outubro de 2026

Valores exactos de R2 (reservas / DV): mai 0,1676; jun
0,1691; jul 0,1679; ago 0,1717; set 0,1747; out 0,1761.
As reservas subiram de R$ 51,1 bi para R$ 53,2 bi no
período enquanto os depósitos à vista caíram de R$ 304,8 bi
para R$ 302,0 bi — a subida do R2 vem dos dois lados. A
leitura de 0,18 em outubro já estava no §10.11; o novo é
a série de seis meses, que mostra uma **deriva gradual**,
não um degrau — ao contrário da quebra de regime de abril
(0,26 → 0,17), que foi um degrau num só mês. A deriva é
coerente com a descida do K no mesmo período (1,49 →
1,47): mais reservas por depósito, menos multiplicação.
Nada disto altera a decomposição; regista-se como série
de referência para a próxima volta.

### A data da próxima divulgação, confirmada pelo próprio BCB

A página oficial **Banco Central do Brasil, "Statistics
release schedule"** (`bcb.gov.br/en/statistics/
pressreleasesschedule`, rastreada em 06/12/2026) lista:
"Monetary and credit statistics — 2026 — Reference
November 2026 — **event 12/28 - 03:30**". É a **primeira
confirmação da data de 28/12/2026 pela fonte primária** —
resolve o item em aberto das rondas 22, 30 e 40, em que
três calendários secundários (MQL5, TradingEconomics,
svmuu) diziam 28/12 e um quarto (for-ex.news) dizia não
haver agendamento. O dissenso fica agora superado pelo
próprio BCB. A mesma página lista a referência dezembro de
2026 para **28/01/2027** (event 01/28 - 03:30). O horário
"03:30" é registado tal como listado; o fuso não foi
estabelecido a partir do excerto e **não** foi reconciliado
com as 11:30 UTC dos calendários secundários — fica como
pergunta em aberto, sem efeito sobre a data. A ronda do
fim de dezembro actualiza o §10.8 com os valores de
novembro.

### A divergência do TradingEconomics, re-checada e inalterada

Re-checagem (páginas TE "Brazil Money Supply M1/M2/M3",
rastreadas em 07/12/2026): out/2026 R$ 653.296 mi;
set/2026 R$ 654.222 mi — inalterados desde as rondas 13,
22, 30 e 40. Hiatos exactos face ao SGS 27791 mantêm-se:
**out +R$ 2.608.071 mil; set +R$ 2.607.579 mil**. O M0, o
M2 e o M3 do TE continuam a coincidir exactamente com o
SGS; só o M1 diverge. A divergência persiste há pelo menos
quatro rondas sem qualquer movimento — um erro estável,
não um erro em correcção.

### Leituras para o projeto

- A correcção de outubro é o segundo aviso do mesmo tipo
  em duas rondas seguidas de que verificar a duas casas
  decimais não basta: os coeficientes arredondam bem, mas
  as identidades de soma só se testam com os valores
  exactos. A regra "soma exacta a R$ 1 mil" passa a
  significar soma dos valores exactos, não dos valores
  arredondados a biliões — e o §10.11 fica corrigido nesse
  sentido.
- A confirmação da data pelo próprio BCB fecha a última
  divergência de calendário do projecto neste tema: a
  próxima volta SGS tem data e hora oficiais, não
  inferidas. Se a divulgação de 28/12 atrasar, isso mesmo
  será o facto da ronda.
- Dez meses, 50 acertos, 5 desvios de R$ 1 mil: a
  decomposição C/D/R1/R2 é a referência metodológica mais
  testada do documento — sólida o suficiente para citar
  como referência no desafio formal, com a ressalva
  quantificada de que 1 em cada 4 identidades mensais
  desvia-se de R$ 1 mil por arredondamento.

### Referências desta seção

- Banco Central do Brasil, SGS — séries 27791, 27810, 27813,
  27815, 1788, 7534, 27788, 1785, 27786, 27787, 1783, 1784,
  7530–7534 (consultadas via API em 08/12/2026; última
  observação 01/10/2026, sem revisão); série 27841 (M1 com
  ajuste sazonal, última observação 01/09/2026).
- Banco Central do Brasil, "Statistics release schedule"
  (bcb.gov.br/en/statistics/pressreleasesschedule, rastreio
  de 06/12/2026): "Monetary and credit statistics — 2026 —
  Reference November 2026 — event 12/28 - 03:30"; "2027 —
  Reference December 2026 — event 01/28 - 03:30".
- TradingEconomics, "Brazil Money Supply M1/M2/M3" (páginas
  rastreadas em 07/12/2026): out/2026 R$ 653.296 mi;
  set/2026 R$ 654.222 mi (fonte secundária; diverge do SGS
  só no M1 — ver acima).

## 10.24 Sexta volta MED/SPI (dez/2026): nenhum mês novo — mas a série mensal foi revisada em 56 dos 58 meses; a comunicação de 01/02/2027 ganha âncora normativa (Res. BCB 587); IN 746 e Res. 597 confirmadas por fontes secundárias convergentes

Fonte primária: Banco Central do Brasil, séries de dados
abertos (Olinda), coletadas diretamente da API do BCB em
09/12/2026 ~00:40 -03 — `EstatisticasFraudesPix` (58 meses,
jan/2022–out/2026), `PixDisponibilidadeSPI` (69 meses,
fev/2021–out/2026), `PixInterrupcaoSPI` e
`PixLiquidadosAtual` (série diária, 03/11/2020–07/12/2026,
2.226 dias). Log completo:
`docs/research/2026-12-09-round-51.md`. Arquivos brutos em
`hidden_files/` (goal workspace).

### Nenhum mês novo — e a série mensal mexeu

A última observação continua a ser **outubro de 2026**; os
dados de novembro de 2026 só são esperados para o fim de
dezembro (nota de imprensa a 28/12/2026, confirmada pelo
próprio BCB — ver §10.23). O que mudou, desta vez, foi a
própria série mensal: comparada campo a campo com a coleta
da ronda 41 (08/12/2026), há **141 campos revistos em 56 dos
58 meses** — a primeira revisão da série mensal desde a
ronda 14, e a maior já detectada. Só out/2022 e mai/2023
ficaram intactos.

A revisão tem dois blocos distintos:

- **Marcações de fraude (o grosso: 111 dos 141 campos).**
  As contagens de usuários e de chaves com marcações de
  fraude foram revistas **para baixo em quase toda a série**:
  55 meses em usuários (total −7.419) e 56 meses em chaves
  (total −8.852). As maiores revisões concentram-se em
  meados de 2024 e no início de 2025: usuários jun/2024
  −591, mai/2025 −571, nov/2024 −539; chaves nov/2024 −894,
  dez/2024 −811, jun/2024 −782. Nos meses recentes a revisão
  é pequena (out/2026: usuários −22, chaves −18), mas existe
  — o que significa que nenhum valor de marcações citado
  antes desta ronda deve ser lido como definitivo.
- **Contestações de 2026 (30 campos, só em jan–out/2026).**
  Contestados revistos em jan, fev, jul, ago, set e out/2026
  (−1 a −4 casos por mês); aceitas em ago (−1), set (−1) e
  out (+5); rejeitadas em jan, fev, jul, set e out. Os
  valores em reais mexeram apenas em ago–out/2026: o valor
  aceito de out/2026 subiu **R$ 24.324,64** (R$ 775.727.322,94
  → R$ 775.751.647,58) e o de set/2026 subiu R$ 13.600,00;
  o de ago/2026 caiu R$ 1.280,00. Direcção global da
  revisão: 133 campos para baixo, 8 para cima.

Valores de **outubro de 2026 (revistos)**: 4.072.787 Pix
contestados; 350.170 contestações aceitas (8,6%); 3.722.617
rejeitadas; R$ 775.751.647,58 aceitos como fraude; 97.190
usuários e 100.305 chaves com marcações de fraude;
`PercentualdeDevolucao` 11,38% (campo não revisto).

Totais de **jan–out/2026 (revistos)**: 31.665.295 contestados
(eram 31.665.306, −11); 2.876.401 aceitas (+3); 28.788.901
rejeitadas (−14); R$ 6.488.463.091,11 aceitos (+R$ 36.644,64);
R$ 0,86 bi devolvidos (inalterado a duas casas); taxa de
rejeição **90,92%**; valor médio por contestação aceita
**R$ 2.256** (inalterado). Os valores arredondados da tabela
do §10.9 não mudam; os totais exactos e os três trios de
marcações citados no §10.9 foram **corrigidos nesta ronda**
(ver as notas de revisão no §10.9).

As identidades contabilísticas **sobrevivem à revisão**:
"contestados = aceitos + rejeitados" continua exacta em 55
dos 58 meses, com as mesmas três excepções de sempre —
fev/2026 (−1), abr/2026 (−4) e mai/2026 (−2) — e a soma dos
componentes do valor aceito (devolvido integral + parcial +
residual + saldo insuficiente + conta encerrada + motivos
diversos) continua exacta ao cêntimo nos 58 meses. A janela
jan/2022–abr/2026 do O Povo+ também não muda: **R$ 24,49 bi**
aceitos e **9,01%** devolvidos (R$ 2,21 bi).

### O SPI: nada novo — e a revisão diária estabilizou

- Série diária (`PixLiquidadosAtual`): continua a terminar
  em **07/12/2026** (292.318.058 Pix; R$ 187.595.221,40;
  média R$ 641,75) — o dia 08/12 ainda não foi publicado
  nesta coleta, feita às 00:40. Comparação dos 2.226 dias
  com a coleta da ronda 41: **zero diferenças**. A revisão
  de 06/12/2026 detectada na quinta volta (+34.520
  transações; +R$ 11,99 mi) mantém-se estável — foi uma
  revisão única, não o início de uma deriva diária.
- Disponibilidade (`PixDisponibilidadeSPI`): 69 meses,
  idêntica; continua a terminar em out/2026 (**99,99176%**).
- Interrupções (`PixInterrupcaoSPI`): continua só o evento
  de **22/08/2026, 23h44–23h55, 10m55s**, mais a linha
  TOTAL. Nenhuma interrupção nova.
- Totais mensais re-verificados (soma directa da série
  diária): nov/2026, 7.278.057.906 Pix, R$ 3.263,35 bi;
  jan–nov/2026, 76,30 bi; parcial de dezembro (01–07/12):
  1.987.036.883 Pix, R$ 907,31 bi — todos idênticos aos da
  ronda 41.

### Checagem cruzada: os "31,7 milhões / 91% negados" conferem

- **ecarts.com.br (05/12/2026)**, "Devolução do Pix Dobra
  em 2026, Mas 91% dos Pedidos São Negados": 31,7 milhões de
  pedidos MED em jan–out/2026 contra 15 milhões no mesmo
  período de 2025. Soma directa da série revista: **31.665.295**
  contra 14.957.077 — **2,12×** (o artigo diz "mais que o
  dobro"); taxa de rejeição **90,92%** ("91%"). Verificado
  contra a fonte primária. O número exacto que o próprio
  ecarts cita (31.665.351) está agora 56 casos acima da
  coleta actual — compilações secundárias herdam o retrato
  do dia em que foram feitas, e a revisão da série alarga a
  distância com o tempo.
- **lexlegal.com.br (07/12/2026)**: os mesmos 31,7 milhões
  contra 15 milhões, "um aumento de 111%" — 2,117× medido
  acima; verificado.
- **SAVIS Group (03/12/2026, actualizado 04/12/2026)**,
  "Pix MED 2.0, ten months on": balanço dos dez meses do MED
  2.0 — **154 milhões de usuários Pix em outubro de 2026,
  cerca de 89% dos adultos** (fonte secundária; não verificado
  contra fonte primária — o REF 2023–2025 registava 148
  milhões, ~86% dos adultos, em 2025); grafos de transacção
  mais profundos em produção desde **11/05/2026**; agenda
  2026–2027: critérios para suspeita fundada de fraude,
  alertas de fraude e um indicador de probabilidade de fraude
  por aprendizagem automática. O artigo cita ainda o
  levantamento do O Povo+ (R$ 2,2 bi devolvidos contra pelo
  menos R$ 24,5 bi perdidos, jan/2022–abr/2026) — os valores
  directos desta ronda (R$ 2,21 bi / R$ 24,49 bi) continuam
  a 0,1% desses números.

### 01/02/2027 ganha âncora normativa — e um subgrupo com prazo

A comunicação sobre marcações de suspeita de fraude prevista
para **01/02/2027** (item em aberto desde a ronda 31) ganhou
nesta ronda a sua âncora normativa: segundo o Trio
(blog, dez/2026), tanto a **cobrança híbrida** (boleto com QR
Code do Pix) como o **aviso obrigatório ao cliente marcado
por suspeita de fraude** constam da **Resolução BCB nº 587,
de 18/09/2026**, com vigência em 01/02/2027. A data é
corroborada por duas fontes secundárias independentes —
ecarts (29/11/2026), que lista as quatro regras com vigência
definida, e Gazeta Mercantil (26/11/2026), que cobre a 29ª
Reunião Plenária do Fórum Pix. A mesma apresentação do Fórum
cria um **subgrupo de trabalho** para propor critérios
objectivos mínimos para marcar e cancelar marcações,
comunicação activa com o cliente e um relatório da marcação
no Registrato, com proposta final prevista para
**31/01/2027**. Registo honesto: a atribuição à Res. 587 vem
de uma única fonte secundária (Trio); o texto primário da
resolução continua por ler directamente — o item passa de
"data sem norma identificada" a "norma identificada por
fonte secundária; texto primário pendente".

O calendário de 2027 fica assim, com o que já tem norma e o
que é só agenda (fontes secundárias convergentes — Trio,
ecarts 29/11/2026, Gazeta Mercantil, Portal do Comércio,
blog Plano na Web):

| Data | Medida | Situação |
|---|---|---|
| 01/02/2027 | Cobrança híbrida (boleto + QR Code Pix) | norma (Res. BCB 587) |
| 01/02/2027 | Aviso ao cliente marcado por suspeita de fraude | norma (Res. BCB 587, a confirmar no texto primário) |
| 01/03/2027 | Melhorias de contestação do MED + comprovantes só transacionais | norma (Manual v7.4, IN BCB 774) |
| 01/07/2027 | Pix Automático a partir de conta-salário | norma (Res. BCB 587) |
| 01/07/2027 | Crédito oferecido na hora de pagar um Pix | norma (a confirmar no texto primário) |
| ao longo de 2027 | Indicador de probabilidade de fraude (ML, em tempo real) | agenda, sem data |
| 2º sem/2027 | Mascaramento de mensagens ofensivas no campo de descrição | agenda |
| 2º sem/2027 | Melhorias no bloqueio cautelar | agenda |
| sem data | Devolução de Pix enviado por engano | agenda, em estudo |

As regras de **01/03/2027** foram re-confirmadas por três
fontes secundárias independentes desde a ronda 41 (NC News,
06/12/2026; blog Plano na Web; paranashop, 06/12/2026): a
contestação passa a ter triagem guiada, com tipo de golpe
identificado, contexto e anexos; os comprovantes ficam
limitados à finalidade transacional. O prazo de 80 dias para
contestar e o de até 11 dias para a instituição responder
permanecem.

### IN BCB 746 e Resolução BCB 597 — confirmadas por fontes secundárias convergentes

Item em aberto desde a ronda 41 ("por confirmar na fonte
primária"): a **IN BCB nº 746, de 16/06/2026** (publicada em
17/06/2026, em vigor desde **01/10/2026**) é agora confirmada
por quatro fontes secundárias convergentes (blog do Nubank;
Renova Invest; GoRedirect; CL3): o pagador pode pedir aumento
ou redução do limite diário do **Pix Automático** e cadastrar
recebedores com limites diários próprios (o aumento fica a
critério do banco); a mesma IN **extinguiu o tecto de R$ 500
por transacção do Pix por aproximação**, que passou a seguir
os limites gerais do Pix definidos pelo cliente. A
**Resolução BCB nº 597, em vigor desde 02/10/2026**, que
obriga as instituições a monitorizar e agir contra
recebedores que enviem instruções de pagamento indevidas ou
pedidos de autorização em excesso (o "spam de cobrança"), é
confirmada por duas fontes secundárias (CL3; fiibrasil). Os
textos primários das duas normas continuam por ler
directamente — o item passa de "não confirmado" a
"confirmado por fontes secundárias convergentes; texto
primário pendente".

### Leituras para o projeto

- **A série mensal também é um retrato vivo — e a revisão
  desta ronda é a maior de sempre.** A ronda 14 já tinha
  detectado uma revisão mensal pequena (−4 contestações);
  esta revisou 141 campos, incluindo valores em reais de
  três meses de 2026. A lição da ronda 41 (a série diária
  mexe) estende-se à mensal: quem espelhar o MED num painel
  tem de re-buscar a série inteira, não de acrescentar o mês
  novo — e tem de registar a data da coleta junto a cada
  número, porque o mesmo mês tem valores diferentes em
  coletas diferentes.
- **As marcações são o campo mais instável da série.** 111
  dos 141 campos revistos são contagens de usuários e chaves
  marcadas, quase sempre para baixo, com as maiores revisões
  em 2024–2025. Uma prova que referencie marcações de fraude
  (por exemplo, para excluir chaves marcadas de um conjunto
  de prova) deve tratar a contagem como uma estimativa com
  tolerância de centenas de casos, não como um inventário
  exacto.
- **A revisão não tocou nas identidades.** Contestados =
  aceitos + rejeitados e a soma dos componentes do valor
  aceito continuam exactas sob os valores revistos. A
  revisão foi de contagem e de classificação, não de
  estrutura — o que reforça a leitura do §10.18 de que a
  identidade contabilística do MED é um invariante sólido
  para o desafio formal.
- **2027 traz o primeiro escore de fraude do regulador.**
  O indicador de probabilidade de fraude (ML, em tempo real,
  partilhado com bancos e instituições) é a peça da agenda
  2027 com mais implicações para o BankProof: se o BCB
  passar a publicar um escore por transacção, a camada de
  disputa da prova pode referenciá-lo como evidência
  estruturada — mas um escore proprietário, sem
  reprodutibilidade pública, não pode entrar numa prova
  verificável por terceiros. Acompanhar o desenho do
  indicador (o que é publicado, o que fica interno) é tarefa
  das próximas voltas.
- **A comunicação de 01/02/2027 cria um direito de
  saber.** Quando o cliente passar a ser avisado de que foi
  marcado por suspeita de fraude, a marcação deixa de ser
  um facto interno dos bancos e passa a ser um facto
  comunicável ao titular — com prazo (proposta final do
  subgrupo a 31/01/2027) e registo no Registrato. Uma prova
  de passivos que exclua contas marcadas terá de dizer como
  trata um facto que o próprio titular pode contestar.

### Referências desta seção

- Banco Central do Brasil, Olinda — `EstatisticasFraudesPix`
  (58 meses, coleta direta em 09/12/2026);
  `PixDisponibilidadeSPI` (69 meses) e `PixInterrupcaoSPI`
  (serviço SPI); `PixLiquidadosAtual` (série diária,
  03/11/2020–07/12/2026, 2.226 dias).
- Banco Central do Brasil (2026), *Relatório de Gestão do
  Pix 2023–2025* (ago/2026) — 148 milhões de indivíduos,
  ~86% dos adultos, em 2025.
- Banco Central do Brasil, Resolução nº 587, de 18/09/2026
  (Pix Automático em contas-salário; cobrança híbrida e aviso
  ao cliente marcado a partir de 01/02/2027 — atribuição
  segundo fonte secundária, texto primário por ler).
- Banco Central do Brasil, Instrução Normativa nº 746, de
  16/06/2026 (Pix Automático: limites diários; fim do teto
  de R$ 500 do Pix por aproximação — confirmada por fontes
  secundárias convergentes, texto primário por ler).
- Banco Central do Brasil, Resolução nº 597 (em vigor desde
  02/10/2026; monitorização de recebedores — confirmada por
  fontes secundárias convergentes, texto primário por ler).
- Banco Central do Brasil (set/2026), *Manual de Requisitos
  Mínimos para a Experiência do Usuário do Pix*, versão 7.4
  (vigência 01/03/2027); Instrução Normativa BCB nº 774/2026.
- SAVIS Group (03/12/2026, actualizado 04/12/2026), "Pix
  MED 2.0, ten months on" (savis-group.com).
- ecarts.com.br (05/12/2026), "Devolução do Pix Dobra em
  2026, Mas 91% dos Pedidos São Negados"; ecarts.com.br
  (29/11/2026), "Pix em 2027: Banco Central Vai Ocultar
  Mensagens e Detectar Fraudes".
- lexlegal.com.br (07/12/2026), "Golpes do Pix: pedidos de
  devolução dobram, mas quando o banco deve indenizar?".
- Trio (blog, dez/2026), "Novas regras do Pix em 2027"
  (trio.com.br).
- Gazeta Mercantil (26/11/2026), "Pix 2027 terá novas
  ferramentas contra golpes e mensagens ofensivas".
- NC News (06/12/2026), "Pix terá novas regras de segurança
  e devolução em 2027"; NC News (07/12/2026), "Pedidos de
  devolução do Pix mais que dobram em 2026".
- blog Plano na Web, "Pix em 2027: novas regras, segurança
  e o que muda para você"; paranashop.com.br (06/12/2026),
  "Pix terá novas regras em 2027; veja o que muda".
- blog do Nubank, "Pix: tudo sobre o meio de pagamentos
  instantâneos"; Renova Invest, "Pix por aproximação sem
  teto de R$ 500"; GoRedirect, "Pix Automático: limite
  editável por recebedor"; CL3, "Pix Automático para empresa:
  como funciona em 2026".

### O que continua por verificar

- Texto directo da **IN BCB 766** (segue por ler
  directamente; ponteiros: IN 766 de 27/07/2026, IN 767 de
  30/07/2026, Manual do DICT v8.5 §§10.1, 20.1.1, 20.1.5,
  20.1.9, 20.2).
- Textos primários da **Res. BCB 587** (atribuição da
  cobrança híbrida e do aviso de 01/02/2027), da **Res. BCB
  597**, da **IN BCB 746**, da **Res. BCB 501/2025**, da
  **Res. BCB 546/2026** e da **Res. BCB 559/2026** (art. 41-D,
  §1º).
- Dados de **nov/2026** do MED e da disponibilidade do SPI:
  aguardar a divulgação do fim de dezembro de 2026 (nota de
  imprensa esperada **28/12/2026**).
- Causa do evento de indisponibilidade do SPI de outubro de
  2025 (~25 min): não verificável pelo endpoint de eventos
  (só retém 3 meses) nem pelo Relatório Anual do SPI 2025.
- O desenho do **indicador de probabilidade de fraude**
  (2027): o que o BCB publica vs. o que fica interno — se
  for um escore proprietário sem reprodutibilidade pública,
  não pode entrar numa prova verificável por terceiros.
- No real bank data, no solvency claim about any named bank —
  per the rules.

## 10.25 Sexta volta Drex (dez/2026): a página oficial segue imóvel; o desligamento de novembro de 2025 ganha datas e vozes — 04/11, 10/11 e 12/11; a retomada só em 2027; a ABToken comunica a execução do piloto DLT

**Resultado em resumo:** a página oficial do Piloto Drex
foi re-verificada ao vivo nesta ronda (09/12/2026,
01h37–01h40 -03) e está **imóvel desde a leitura de
08/12/2026, 15h37**: fases 1 e 2 "Encerrada", relatório da
fase 2 "em construção" sem link, sem "gravame", sem "2026",
sem "2025", sem "lançamento" e sem "segundo semestre"; a
única divergência é a contagem da seção "Notas à imprensa"
(3 itens na ronda 42, 2 itens agora — registada, não
resolvida). O avanço da ronda está fora da página: o
desligamento de novembro de 2025 **ganha cronologia
datada** — o BCB comunicou a decisão aos consórcios do
piloto em **04/11/2025** (InfoMoney), a plataforma foi
desligada na segunda-feira **10/11/2025** (InvestNews) e o
presidente Gabriel Galípolo afirmou em **12/11/2025** que
a tecnologia estudada "não se revelou viável" (CNN Brasil),
tudo via Central do Varejo (09/10/2026), lido
integralmente. A retomada do piloto só é esperada para
**2027**, segundo fontes de mercado ouvidas pelo Valor
Econômico (Let's Money, 31/08/2026; Silverbullet,
02/12/2026) — expectativa de mercado, não documento do
BCB; o piloto reuniu **55 participantes** desde 2023 e 13
casos de uso. Na adjacência, o piloto DLT da CVM entra em
execução e a **própria ABToken comunica** o início da fase
operacional (Brasil Inovador) — o comunicado da associação,
não localizado na ronda 42, existe agora; a janela de
testes é de 60 dias, prorrogável por 30. A **IN BCB 766**
tem o conteúdo confirmado por seis fontes secundárias
convergentes com detalhe por seção (vigências 10/08, 01/09
e 26/10/2026; prazo de 80 dias; revoga a IN 752); o texto
primário do DOU segue por localizar. Nada de novo sobre o
primeiro relatório semestral ao TCU (quinta busca sem
registo público) nem sobre o PL 3.341/2024 (API da Câmara
indisponível pela quarta vez).

### 1. A página oficial, re-verificada ao vivo — imóvel desde 08/12, com uma divergência de contagem

A página `bcb.gov.br/estabilidadefinanceira/piloto-drex`
foi lida diretamente pelo navegador em 09/12/2026,
01h37–01h40 -03 (tarefa do navegador
`browser-task:cf6b96a5-1d6c-506a-a7c2-7ede02d93811`:
primeira abertura em branco, como nas rondas 32 e 42;
cookies rejeitados e um único recarregamento renderizou o
corpo por completo; sem login, sem alteração).

- **Fases:** os títulos exatos continuam "Fase 2
  (Encerrada)" e "Fase 1 (Encerrada)". Texto de abertura:
  "O Piloto Drex é a fase de testes para operações com a
  moeda digital brasileira, o Drex, anteriormente chamado
  de Real Digital."
- **Relatório da fase 2:** continua "Relatório do Piloto
  Drex fase 2 (em construção)", sem link — o título é um
  cabeçalho sem link aninhado. O relatório da fase 1 tem
  link de download (o título é clicável).
- **Termos buscados:** "gravame", "gravames", "2026",
  "2025", "lançamento", "segundo semestre" e "setembro"
  ausentes; "execução" ocorre uma só vez, no parágrafo do
  CEG. Verificado também: **"2027" ausente** e **"Fase 3"
  ausente**. O único ano no texto visível é "2023", no
  título de uma nota à imprensa.
- **Notícias:** os mesmos 4 itens, sem datas exibidas.
- **Notas à imprensa: divergência de contagem.** A ronda
  42 registou 3 itens; esta leitura lista **2 itens**, sem
  datas exibidas: "BC publica regulamento do projeto-piloto
  do Real Digital" e "Banco Central divulga diretrizes
  atualizadas do Projeto-Piloto do Real Digital – 2023".
  Fica registado como divergência entre leituras, não como
  facto resolvido — pode ser nova edição silenciosa, ou
  contagem diferente na ronda anterior.
- **Conteúdo das seções expandidas da Fase 2:** os 13
  temas continuam os mesmos, agora com a atribuição por
  consórcio registada ("Cessão de recebível: ABC e Inter";
  "Crédito colateralizado em CDB: BB, Bradesco e Itaú";
  "Crédito colateralizado em títulos públicos: ABBC, ABC e
  MB"; "Trade Finance: Inter"; "Otimização do mercado de
  câmbio: XP-Visa e NuBank"; "Piscina de liquidez para
  títulos públicos: ABC, Inter e MB"; "CCB: ABBC";
  "Debêntures: B3, BTG e Santander"; "Agronegócio: TecBan
  e XP-Visa"; "CBIO: Santander"; "Automóveis: B3, BV e
  Santander"; "Imóveis: BB, Caixa e SFCoop"; "Ativos em
  redes públicas: MB") e a escolha feita pelo CEG "a partir
  de 42 propostas recebidas". Nota da página: os temas 8 e
  9 (debêntures e agronegócio) foram selecionados pela CVM
  em parceria com o BC no âmbito do Piloto Drex. Os
  participantes continuam dezesseis consórcios ou empresas:
  ABBC, ABC, B3, BB, Bradesco, BTG, BV, Caixa, Inter, Itaú,
  MB, Nubank, Santander, SFCoop, TecBan e XP-Visa.
- **Novidades: nenhuma.** Sem nova seção, banner, nova
  fase, novo cronograma ou data de 2027. As demais seções
  são as já conhecidas ("Participantes", "Inscrições
  encerradas", "Regulamentação", CEG, "Fale conosco",
  "Coletiva de Imprensa", "Workshop").

### 2. O desligamento ganha cronologia — 04/11, 10/11 e 12/11/2025

O artigo "Drex: o que é e em que fase está o real digital
do BC" (Central do Varejo, publicado 09/10/2026, lido
integralmente nesta ronda) é a primeira fonte secundária
nesta fila a datar o desligamento dia a dia, com o veículo
de origem de cada facto:

- **04/11/2025:** o BCB comunicou aos consórcios do
  piloto a decisão de desligar a plataforma (InfoMoney).
  A data coincide com a da reportagem do Finsiders Brasil
  já registada na §10.10 — a comunicação aos participantes
  e a notícia saíram no mesmo dia.
- **10/11/2025 (segunda-feira):** aposentadoria da
  tecnologia a partir desta data (InvestNews). Confirma a
  data já registada na §10.10.
- **12/11/2025:** o presidente do BCB, Gabriel Galípolo,
  afirmou que a tecnologia estudada se mostrou inviável
  (CNN Brasil); a reportagem regista que o BCB seguirá com
  uma infraestrutura para transações seguras com ativos
  digitais, sem data para a substituta. Data a
  reportagem da CNN — a §10.10 registava a declaração sem
  data (WB3News).
- **Motivo:** segundo o InvestNews, o BCB ainda não
  resolveu as questões de privacidade e segurança; a Folha
  de S.Paulo, citada pelo Olhar Digital, relatou que os
  testes deixaram sem solução o equilíbrio entre
  privacidade e integração dos serviços.
- **Leituras contraditórias sobre o fim:** segundo fontes
  ouvidas pelo InfoMoney, o projeto segue ativo e o BCB
  dará início a uma terceira fase; o Valor Investe chegou
  a noticiar o fim do projeto, enquanto a Folha de S.Paulo
  descreveu uma reestruturação (Olhar Digital). As três
  versões ficam registadas; nenhuma é facto do BCB.
- **Febraban** (via Portal Infodot): o desligamento
  demonstra compromisso do BCB com a segurança e a
  estabilidade da infraestrutura futura.

**O que isto corrige:** a §10.10 dizia que "o BCB não
comentou nem publicou nota" sobre o desligamento. Isso
continua verdadeiro no sentido estrito — não há nota
pública do BCB — mas está agora incompleto: houve
comunicação aos consórcios em 04/11/2025 e declaração do
presidente em 12/11/2025. As duas linhas de nov/2025 da
tabela da §10.10 foram corrigidas com as datas e as
fontes. A distinção "nota pública" vs "comunicação aos
participantes" vs "declaração à imprensa" passa a ser
explícita na tabela.

### 3. A retomada em 2027 e os 55 participantes — expectativa de mercado, não documento do BCB

Duas fontes independentes convergem agora para o mesmo
quadro, ambas remontando ao Valor Econômico:

- **Silverbullet Research, "Relatório 01: dinheiro em
  2026" (02/12/2026, atualizado 06/12/2026, lido
  integralmente):** linha datada de 31/08/2026 — "Drex
  segue parado. A fase 2 terminou em novembro de 2025, com
  55 participantes e 13 casos de uso, e nenhuma fase nova
  foi aberta. A retomada só é esperada para 2027." Fonte
  indicada: Let's Money (Valor Econômico). A data da linha
  é a da reportagem do Let's Money (31/08/2026), não a da
  retrospectiva. A mesma retrospectiva lista, em "O que
  acompanhar" em 2027: "Drex. A retomada do piloto é
  esperada para 2027 (Let's Money)".
- **Central do Varejo (09/10/2026):** "O piloto reuniu 55
  participantes desde 2023, entre empresas de criptoativos
  e bancos, e trabalhou 13 casos de uso, segundo o Valor."
  E: "Fontes do mercado ouvidas pelo Valor indicam que
  nenhuma etapa seguinte foi aberta desde novembro de 2025
  e que a retomada é esperada para 2027."
- **Reconciliação de contagens:** 55 participantes (Valor)
  vs 16 consórcios ou empresas (página oficial do BCB) não
  é contradição — são métricas diferentes: participantes
  individuais vs consórcios. A página oficial continua a
  listar 16 consórcios.
- **Enquanto o BCB não define a próxima etapa** (Valor,
  via Central do Varejo), Anbima, B3, Núclea e Cerc avançam
  com projetos próprios de tokenização: a Núclea afirma ter
  tokenizado mais de R$ 1 bilhão em duplicatas mercantis; a
  Cerc lançou em julho de 2026 uma plataforma de
  interoperabilidade; a Anbima testa com cerca de 50
  instituições fundos e debêntures representados em
  blockchain; a B3 desenvolve uma tokenizadora e a
  stablecoin de real B3RL. "Com o Drex sem etapa em
  andamento, essas iniciativas respondem hoje pela
  tokenização no Brasil, conforme o Valor."
- **Não usado como facto:** a linha do tempo do Boletim
  Bitcoin data o fim da fase 2 do "1º sem/2025" — conflita
  com o Valor (nov/2025) e com a página oficial; fica
  registado como inconsistência da fonte, não como facto.

A expectativa de 2027 **não** promove as datas de 2027/2028
do SoftPog (operação comercial para instituições em 2027,
acesso público a partir de 2028) a facto verificado: o
SoftPog continua fonte única para essas datas específicas,
e a expectativa do Valor é de "retomada do piloto", não de
operação comercial. As duas coisas ficam separadas.

### 4. Adjacência: o piloto DLT da CVM entra em execução — a ABToken comunica

- **O comunicado da ABToken existe agora.** O Brasil
  Inovador (atualizado há 2 dias) escreve: "A informação
  foi divulgada pela própria associação, que comunicou o
  início da fase de execução operacional voltada a avaliar
  aplicações da tecnologia de registro distribuído (DLT) no
  mercado de capitais brasileiro." Na ronda 42, o Mundo
  das Fintechs registava que não se localizava comunicado
  da CVM ou da ABToken com a data exata da decisão — o
  comunicado da associação passa a existir; a **data exata
  da decisão da CVM** continua sem fonte primária.
- **Âmbito confirmado por várias fontes** (Brasil
  Inovador, Cripto.press, Mundo das Fintechs, LetsMoney,
  BitNotícias): admissão das redes de teste das Propostas 1
  e 2 da ABToken no Programa Piloto DLT (Res. CVM
  249/2026); testes de entrega contra pagamento (DvP) com
  validação de saldos e simulação de rejeições por
  insuficiência de fundos; chave de auditoria gerada pela
  CVM para inspeção de saldos e valores cifrados;
  relatórios quinzenais à autarquia.
- **Não é autorização comercial.** A Cripto.press precisa:
  ambiente experimental, sem investidores reais, sem
  valores mobiliários efetivamente emitidos, sem
  movimentação de dinheiro de verdade. Reforça a leitura
  da §10.22: admissão não é juízo de mérito.
- **Janela de testes:** 60 dias, prorrogável por até 30
  dias (LetsMoney; Cripto.press). A LetsMoney precisa que
  a janela é contada do fim do prazo para propostas.
- **As 11 propostas** (BitNotícias): ABBC; ABCripto;
  ABFintechs; ABToken multichain; ABToken em Stellar;
  ANBIMA; B3; BEE4 e Núclea; CSD; Liqi; Real Price e
  Registro de Imóveis do Brasil. Os experimentos podem
  envolver ações, debêntures, certificados de recebíveis e
  cotas de fundos.
- **Início exato dos testes:** continua sem data publicada
  pelo regulador (FCM.law, ronda 42).

### 5. IN BCB 766 — conteúdo confirmado por fontes secundárias convergentes

O item em aberto da §10.22 ("texto da IN BCB 766 por ler
directamente") avança sem o texto primário: o conteúdo
está agora confirmado por **seis fontes secundárias
convergentes** (CryptoID, Jusdocs, CiberLATAM,
ThePaymentsCorner, Patentiq, Celcoin), com detalhe por
seção:

- **IN BCB 766, de 27/07/2026:** divulga a versão 8.5 do
  Manual Operacional do DICT, que compõe o Regulamento do
  Pix; **revoga a IN BCB 752** (CiberLATAM).
- **Prazo de 80 dias** (era 30): o recebedor que sofreu
  devolução indevida pelo MED passa a ter 80 dias corridos,
  contados da devolução, para contestá-la — o mesmo prazo
  que já valia para a vítima de fraude (CryptoID; Jusdocs;
  Patentiq). O prazo de 80 dias para notificação de
  infração por fraude e os sete dias de análise pela
  instituição são confirmados pela Pardi Morais.
- **Vigências escalonadas** (IN 767, de 30/07/2026,
  ajustou o calendário): **10/08/2026** para parte dos
  dispositivos; **01/09/2026** para as alterações nas
  seções 20.1.1, 20.1.9 e 20.2; **26/10/2026** para as
  seções 10.1 e 20.1.5, que tratam da notificação de
  infração e da análise (Jusdocs, com o art. 3º, I, da IN
  766 na redação da IN 767; CiberLATAM).
- **Etapa de "cancelamento de devolução"** criada (Pardi
  Morais).
- **MED 2.0** (Res. BCB 493/2025): rastreamento em cadeia
  — a devolução alcança as contas por onde o valor passou
  depois da conta receptora original; reporte contínuo das
  transações intra-banco; o BCB gera e encaminha
  automaticamente, via DICT, as notificações de infração
  ao longo do rastreio; contas da cadeia são marcadas no
  DICT como envolvidas em fraude quando a notificação é
  aceita (ThePaymentsCorner; CryptoID). Obrigatório para
  todos os participantes desde 02/02/2026; em produção
  desde maio de 2026, segundo esclarecimentos citados pela
  imprensa (CiberLATAM).
- **Contexto:** Res. BCB 507/2025 aprovou o Manual de
  Penalidades do Pix, aplicável a infrações a partir de
  30/09/2025 (ThePaymentsCorner); IN BCB 774 publica a
  versão 7.4 dos Requisitos Mínimos para a Experiência do
  Usuário, com vigência em 01/03/2027 (já registado na
  §10.24).
- **Texto primário do DOU segue por localizar:** as
  buscas pelo texto da IN 766 no DOU devolvem outras
  instruções normativas (709, 715, 717, 783, 784, 785), não
  a 766. O item passa a "conteúdo confirmado; texto
  primário por localizar".

### 6. O que continua não verificado

- **Relatório da fase 2 do Piloto Drex:** segue "em
  construção" na verificação ao vivo desta ronda
  (09/12/2026, 01h37–01h40); quando publicado, é a
  próxima fonte primária a ler para este tópico.
- **Primeiro relatório semestral do BCB ao TCU** (Acórdão
  288/2026-Plenário): **quinta busca sem registo público**
  (rondas 15, 24, 32, 42 e 52). Novo nesta ronda: o
  Investidor10 (consulta de 20/11/2026) regista que o
  próprio acórdão relaciona a suspensão momentânea de
  novembro de 2025 — a suspensão está no registo de um
  documento primário, embora o BCB não tenha publicado
  nota.
- **PL 3.341/2024:** sem movimentação nova encontrada; a
  ficha oficial continua por ler — a **API de dados abertos
  da Câmara está indisponível pela quarta vez** (rondas 24,
  32, 42 e 52; tentativa desta ronda: `browser.open`
  devolveu `destination_unavailable`, não repetida). As
  buscas devolvem apenas material de 2024/2025; o artigo
  da Coinstats de 27/05/2026 é o mesmo já resolvido por
  cronologia na ronda 42. O PL 4.212/2025 também não teve
  movimentação nova localizada (segue pendente de CFT e
  CCJ, conforme a ronda 32).
- **Número da PEC** (Zanatta, 03/11/2024): em branco no
  próprio documento; segue por verificar na ficha oficial.
- **R$ 10 bi/ano e "50×"** (Inovativos): fonte única,
  opinião — não citar como fato (ver §10.22 §2).
- **Início exato dos testes do piloto DLT da CVM** e
  **data exata da admissão das redes da ABToken:** sem
  comunicado da CVM com a data; o comunicado da ABToken
  existe (ver §4), mas sem data exata citada nas fontes
  lidas.
- **Texto primário da IN BCB 766** (DOU): conteúdo
  confirmado por fontes secundárias convergentes (ver §5);
  texto primário segue por localizar.
- **Datas de 2027/2028 para o Drex** (SoftPog, setembro de
  2026: primeira operação comercial para instituições em
  2027, acesso público por aplicativos bancários a partir de
  2028): **fonte única, sem documento do BCB — não
  verificado, não citar como fato**. A expectativa de
  "retomada do piloto em 2027" (Valor) é outra afirmação,
  de outra fonte, e não a promove.
- **Divergência de contagem** nas "Notas à imprensa" da
  página oficial (3 itens na ronda 42, 2 itens nesta
  ronda): por resolver numa próxima leitura.
- **Adjacente, para uma próxima volta de cibersegurança:**
  o BCB atualizou em 03/12/2026 o regulamento do SPB para
  reforçar a segurança — passa a exigir relatórios de
  auditorias independentes para autorizar novos sistemas
  financeiros; vigência em março de 2027 (UOL, 03/12/2026).
  Não adicionado ao doc 11 nesta ronda (tópico da ronda:
  Drex).
- No real bank data, no solvency claim about any named bank
  — per the rules.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Página oficial do Piloto Drex (ao vivo, 09/12/2026 01h37–01h40) | Fases 1 e 2 "Encerrada"; relatório fase 2 "em construção" sem link; sem "gravame", "2026", "2025", "lançamento", "segundo semestre", "setembro", "2027" ou "Fase 3"; "execução" só no parágrafo do CEG; 13 temas com atribuições e 16 consórcios; "Notas à imprensa" com 2 itens (eram 3 na ronda 42) | BCB, lida diretamente (tarefa `browser-task:cf6b96a5-1d6c-506a-a7c2-7ede02d93811`) |
| Desligamento: comunicação aos consórcios | 04/11/2025 | InfoMoney, via Central do Varejo (09/10/2026), lido integralmente |
| Desligamento: plataforma desligada | Segunda-feira 10/11/2025 | InvestNews, via Central do Varejo |
| Desligamento: declaração do presidente | 12/11/2025 — Galípolo: tecnologia "não se revelou viável"; BCB seguirá com infraestrutura para transações seguras com ativos digitais, sem data para a substituta | CNN Brasil, via Central do Varejo |
| Retomada do piloto | Esperada só para 2027; nenhuma etapa nova aberta desde nov/2025 | Fontes de mercado ouvidas pelo Valor Econômico (Let's Money, 31/08/2026; Silverbullet, 02/12/2026; Central do Varejo) |
| Piloto 2023–2025 | 55 participantes, 13 casos de uso | Valor Econômico (via Let's Money; via Central do Varejo) |
| Tokenização sem o Drex | Núclea >R$ 1 bi em duplicatas tokenizadas; Cerc com plataforma de interoperabilidade (jul/2026); Anbima testa com ~50 instituições; B3 com tokenizadora e stablecoin B3RL | Valor Econômico, via Central do Varejo (09/10/2026) |
| CVM Piloto DLT — execução | ABToken comunicou o início da fase de execução operacional; DvP; chave de auditoria; relatórios quinzenais; janela de 60 dias prorrogável por 30 | Brasil Inovador; Cripto.press; LetsMoney; Mundo das Fintechs; BitNotícias |
| CVM Piloto DLT — 11 propostas | ABBC; ABCripto; ABFintechs; ABToken multichain; ABToken em Stellar; ANBIMA; B3; BEE4 e Núclea; CSD; Liqi; Real Price e Registro de Imóveis do Brasil | BitNotícias (06/12/2026) |
| IN BCB 766 | DICT Manual v8.5; 80 dias (era 30) para contestar devolução; vigências 10/08, 01/09 e 26/10/2026; revoga IN 752; etapa "cancelamento de devolução"; 7 dias de análise | CryptoID; Jusdocs; CiberLATAM; ThePaymentsCorner; Patentiq; Pardi Morais |
| MED 2.0 | Res. BCB 493/2025; obrigatório desde 02/02/2026; rastreio em cadeia; notificações automáticas via DICT | ThePaymentsCorner; CryptoID; CiberLATAM |
| TCU Acórdão 288/2026 | Quinta busca sem registo público do primeiro relatório semestral do BCB; o acórdão regista a suspensão momentânea de nov/2025 | TCU, ficha-síntese; Investidor10 (consulta 20/11/2026) |
| PL 3.341/2024 | Sem movimentação nova; API da Câmara indisponível (4ª vez) | Buscas; `dadosabertos.camara.leg.br` (`destination_unavailable`) |
| Não usado como facto | Boletim Bitcoin data o fim da fase 2 do "1º sem/2025" — conflita com Valor (nov/2025) | Boletim Bitcoin |

### Leituras para o projeto (não são fatos do BCB)

- **A cronologia do desligamento muda o estatuto do
  silêncio do BCB.** Até esta ronda, o registo era "o BCB
  não comentou nem publicou nota". Agora há três factos
  datados: comunicação aos consórcios (04/11), desligamento
  (10/11) e declaração presidencial (12/11). O silêncio
  era de nota pública, não de comunicação — e a prova tem
  de distinguir os três canais (nota pública, comunicação
  aos participantes, declaração à imprensa), porque cada um
  tem peso probatório diferente. Uma prova que cite "o BCB
  não disse nada" estaria errada a partir desta ronda.
- **A segunda fonte independente para 2027 não é um
  documento.** Let's Money e Central do Varejo convergem
  para "retomada em 2027", mas ambas remontam ao Valor
  Econômico e a fontes de mercado — é uma expectativa com
  duas testemunhas, não uma confirmação. O contraste com o
  piloto DLT da CVM mantém-se: lá há norma, prazo e
  relatório quinzenal; aqui há expectativa.
- **A tokenização avança sem o Drex — e isso é um dado
  para o objeto de prova.** Núclea, Cerc, Anbima e B3
  constroem infraestrutura de tokenização com ou sem o
  piloto do BCB. Se o BankProof um dia precisar de
  registos de garantias tokenizadas, o fornecedor
  verificável pode não ser o BCB — e a prova tem de aceitar
  fontes heterogéneas com o mesmo rigor, não esperar por
  uma fonte única.
- **A contagem das "Notas à imprensa" é o terceiro
  comportamento de edição silenciosa registado nesta fila:**
  contradição interna (ronda 32), frase que some entre
  duas leituras do mesmo dia (ronda 42) e agora uma seção
  que encolhe de 3 para 2 itens. A página oficial é um alvo
  móvel em três dimensões — texto, contagem e estrutura.
  Cada ronda tem de registar a hora exata da leitura e a
  contagem das seções, não só o texto.

### Referências desta seção

- Banco Central do Brasil, página oficial do Piloto Drex
  (`bcb.gov.br/estabilidadefinanceira/piloto-drex`) — lida
  diretamente pelo navegador em 09/12/2026, 01h37–01h40
  -03 (tarefa `browser-task:cf6b96a5-1d6c-506a-a7c2-7ede02d93811`;
  primeira abertura em branco, cookies rejeitados,
  recarregamento resolveu; seções da Fase 2 expandidas).
  Fases 1 e 2 "Encerrada"; relatório da fase 2 "em
  construção" sem link; sem "gravame", "2026", "2025",
  "lançamento", "segundo semestre", "setembro", "2027" ou
  "Fase 3"; "execução" só no parágrafo do CEG; 13 temas com
  atribuições por consórcio; temas 8 e 9 selecionados pela
  CVM com o BC; 16 consórcios; "Notas à imprensa" com 2
  itens.
- Central do Varejo (09/10/2026), "Drex: o que é e em que
  fase está o real digital do BC" — lido integralmente
  (rastreado em 09/12/2026, 04:38 UTC). Comunicação aos
  consórcios em 04/11/2025 (InfoMoney); desligamento a
  partir de 10/11/2025 (InvestNews); Galípolo em 12/11/2025
  (CNN Brasil); 55 participantes e 13 casos de uso, retomada
  esperada para 2027 (Valor Econômico); Núclea, Cerc, Anbima
  e B3 (Valor); terceira fase segundo fontes do InfoMoney;
  Valor Investe noticiou o fim; Folha descreveu
  reestruturação (Olhar Digital); Febraban (Portal Infodot).
- Silverbullet Research (02/12/2026, atualizado
  06/12/2026), "Relatório 01: dinheiro em 2026" — lido
  integralmente. Linha de 31/08/2026: fase 2 terminou em
  novembro de 2025, 55 participantes, 13 casos de uso,
  nenhuma fase nova aberta, retomada esperada para 2027
  (Let's Money, Valor Econômico).
- Let's Money (31/08/2026), via Silverbullet e Central do
  Varejo — fontes de mercado ouvidas pelo Valor: nenhuma
  etapa seguinte aberta desde novembro de 2025; retomada
  esperada para 2027.
- Brasil Inovador (atualizado há 2 dias), "ABToken entra no
  Programa Piloto DLT da CVM com testes para liquidação no
  mercado de capitais" — comunicado da própria ABToken
  sobre o início da fase de execução operacional; DvP;
  relatórios quinzenais.
- Cripto.press, "ABToken entra no piloto DLT da CVM para
  testar liquidação de ativos tokenizados" — ambiente
  experimental, sem investidores reais; janela de 60 dias
  prorrogável por 30; 11 propostas (06/11/2026).
- Mundo das Fintechs, "CVM admite redes de teste da ABToken
  e piloto de tokenização vai à execução" — admissão
  informada pelo Portal do Bitcoin (04/12/2026); sem
  comunicado da CVM ou da ABToken com a data exata da
  decisão (à data da matéria).
- LetsMoney, "Redes da ABToken entram no piloto de
  tokenização da CVM" — janela de 60 dias contada do fim do
  prazo para propostas; distinção entre o verificável na
  rede e o dependente de cadastro off-chain.
- BitNotícias (06/12/2026), "CVM admite redes de teste da
  ABToken para testar liquidação de ativos tokenizados e
  operações confidenciais" — lista das 11 propostas.
- CryptoID, "Pix avança em maturidade regulatória com novo
  MED" — IN BCB 766 (27/07/2026), DICT v8.5; prazo de 80
  dias; IN 767 ajustou vigências; MED 2.0 (Res. BCB
  493/2025).
- Jusdocs, "Nova regra do Pix MED e Sisbajud: prazos para o
  advogado" — art. 3º, I, da IN 766 na redação da IN 767:
  01/09/2026 para §§20.1.1, 20.1.9 e 20.2; 26/10/2026 para
  §§10.1 e 20.1.5; MED 2.0 obrigatório desde 02/02/2026.
- CiberLATAM, "Brazil's BCB 766 updates Pix MED" — IN 766
  revoga a IN 752; vigências 10/08, 01/09 e 26/10/2026; MED
  2.0 em produção desde maio de 2026.
- ThePaymentsCorner, "The Regulator Writes the Screen" —
  IN BCB 774 (v7.4, vigência 01/03/2027); MED 2.0: reversão
  em cadeia, reporte intra-banco, notificações automáticas
  via DICT; Res. BCB 507/2025 (Manual de Penalidades).
- Patentiq, "The double Pix scam" — IN BCB 766 (27/07/2026),
  80 dias a partir de 01/09/2026.
- Pardi Morais, "Golpe do falso estorno: a conta da Black
  Friday vem em fevereiro" — 80 dias para notificação de
  infração; sete dias de análise; etapa "cancelamento de
  devolução".
- Tribunal de Contas da União, Acórdão 288/2026-Plenário
  (sessão 11/02/2026, TC 008.229/2024-4, relator Min.
  Jhonathan de Jesus) — ficha-síntese; determinação de
  relatórios semestrais; quinta busca sem registo público
  de envio (rondas 15, 24, 32, 42 e 52).
- Investidor10, "O que é Drex, como funciona e qual o
  impacto nos investimentos?" (consulta de 20/11/2026) —
  página oficial então com fases encerradas e relatório da
  fase 2 "em construção"; o acórdão regista a suspensão
  momentânea de novembro de 2025.
- UOL Economia (03/12/2026), "BC atualiza regras do Sistema
  de Pagamentos para reforçar segurança" — relatórios de
  auditorias independentes para autorizar novos sistemas;
  vigência em março de 2027 (adjacente, para uma próxima
  volta de cibersegurança).
- Checked, not used: Boletim Bitcoin, "Drex: What is the
  Digital Real and What has changed" — linha do tempo data
  o fim da fase 2 do "1º sem/2025", em conflito com o Valor
  (nov/2025); SoftPog (setembro de 2026) — datas de
  2027/2028 continuam fonte única; busca da API da Câmara
  (`dadosabertos.camara.leg.br`) — quarta falha consecutiva
  (`destination_unavailable`); busca do texto da IN BCB 766
  no DOU — devolve outras instruções normativas, não a 766.

## 10.26 Sétima volta SGS (dez/2026): nenhum mês novo — sétima coleta seguida idêntica; a página de lista do TE atrasa-se um mês em relação à própria página do Brasil

- Última observação continua a ser **01/10/2026** em todas
  as séries de fim de período (27791 M1, 27810 M2, 27813 M3,
  27815 M4, 1788 base restrita, 7534 K), consultadas
  directamente na API SGS em 09/12/2026. Valores de outubro
  **idênticos** aos das rondas 02, 13, 22, 30, 40 e 50 —
  **sétima coleta seguida idêntica**; nenhuma revisão. Fim
  de período, out/2026: base 438.019.276; M1 650.687.929;
  M2 7.910.949.081; M3 14.266.116.876; M4 16.173.898.265;
  K 1,47 (R$ mil, salvo K).
- Médias nos dias úteis do mês mai–out/2026 (27788 M1,
  1785 base, 27786 PMPP, 27787 DV, 1783 circulação,
  1784 reservas) e coeficientes 7530–7534 (C/D/R1/R2/K)
  **sem qualquer revisão**: todos os valores idênticos aos
  registados na ronda 50. A reconstrução cobre dez meses
  consecutivos e soma agora **sete verificações completas
  sem divergência** (rondas 02, 13, 22, 30, 40, 50, 60):
  30 coeficientes e 20 identidades, 50 acertos, 5 desvios
  de R$ 1 mil — balanço inalterado desde a ronda 50.
- M1 com ajuste sazonal (27841) continua um mês atrás:
  última observação 01/09/2026 (650.724.890).
- Divergência TradingEconomics **inalterada**: M1
  out/2026 653.296.000 − SGS 650.687.929 = **+2.608.071**;
  set/2026 654.222.000 − SGS 651.614.421 = **+2.607.579**;
  M0/M2/M3 do TE coincidem com o SGS (consulta de
  09/12/2026).
- Observação nova, menor: a **página de lista por país** do
  TradingEconomics (`country-list/money-supply-m1`,
  rastreio de 26 dias) ainda apresenta set/26 (654.222)
  como último mês do Brasil, enquanto as páginas
  específicas do Brasil já apresentam out/26 (653.296). As
  páginas do próprio agregador actualizam-se a cadências
  diferentes — o que é compatível com a hipótese (a) da
  divergência (mudança de safra do agregador), sem a
  confirmar: a discrepância de +2,6 mil milhões persiste
  nas páginas actualizadas, não nas atrasadas.
- Data de divulgação de novembro (**28/12/2026**): **não
  re-confirmada nesta ronda**. A página oficial do BCB
  (`bcb.gov.br/en/statistics/pressreleasesschedule`)
  devolveu apenas o invólucro JavaScript na leitura de
  09/12/2026 (12:38 UTC) — sem conteúdo legível — e a
  busca web de re-confirmação falhou com erro da
  ferramenta (não repetida, por regra). A confirmação
  primária da ronda 50 mantém-se válida; a re-verificação
  fica pendente para a próxima volta SGS (ronda 70) ou
  para a semana da divulgação.
- Próxima divulgação (nov/2026): **28/12/2026**;
  referência dezembro de 2026: **28/01/2027** (ronda 50,
  fonte primária).

## 10.27 Sétima volta MED/SPI (dez/2026): nenhum mês novo — mas a segunda revisão em massa em 9 horas (186 campos, todos para baixo); a série diária revê-se pela segunda vez; Silverguard projeta ~39 milhões de contestações em 2026

- Nenhum mês novo: a série mensal continua a terminar em
  **out/2026** (58 meses, jan/2022–out/2026). Mas a série
  foi **revisada pela segunda vez em 9 horas** — e a segunda
  onda é maior que a primeira: **186 campos revistos em
  todos os 58 meses** (ronda 51: 141 campos em 56 meses),
  **todos para baixo, nenhum para cima**. As marcações de
  fraude são outra vez o campo mais revisto: usuários
  −55.523 no total e chaves −60.608 no total, com revisão em
  **todos os 58 meses** nos dois campos (ronda 51: −7.419 /
  −8.852). Maiores quedas mensais: usuários dez/2025 −3.061,
  out/2025 −2.803, nov/2025 −2.647; chaves dez/2025 −3.137,
  out/2025 −2.943, nov/2025 −2.826. Contestações revistas em
  12 meses (contestados −238 em jan–out/2026) e valores em 8
  meses. Arquivo bruto em
  `hidden_files/med_fraudes_2026-12-09_round61.json` (goal
  workspace); comparação campo a campo com a ronda 51.
- Totais de **jan–out/2026 (revistos pela segunda vez)**:
  contestados 31.665.295 → **31.665.057** (−238); aceitas
  2.876.401 → **2.876.366** (−35); rejeitadas 28.788.901 →
  **28.788.698** (−203); valor aceito
  R$ 6.488.463.091,11 → **R$ 6.488.387.531,41**
  (−R$ 75.559,70). Os valores arredondados do §10.9 não
  mudam; a taxa de rejeição continua **90,92%** e o múltiplo
  vs jan–out/2025 continua **2,117×**. Valor médio por
  aceita: R$ 2.255,76 (ainda R$ 2.256 arredondado).
- **Out/2026 (revisto):** contestados 4.072.787 →
  **4.072.685** (−102); aceitas 350.170 → **350.152** (−18);
  rejeitadas 3.722.617 → **3.722.533** (−84); valor aceito
  R$ 775.751.647,58 → **R$ 775.703.441,68** (−R$ 48.205,90);
  usuários marcados 97.190 → **95.914**; chaves marcadas
  100.305 → **98.638**; devolvido parcial
  R$ 37.317.398,69 → R$ 37.316.790,94; residual
  R$ 230.487.522,26 → R$ 230.467.668,11;
  `PercentualdeDevolucao` **11,38%** e aceitas por 100 mil
  **4,753** não revistos. Os três trios de marcações do
  §10.9 foram corrigidos (dez/2022: 50.272 / 55.375;
  dez/2025: 112.846 / 111.146; out/2026: 95.914 / 98.638).
- As identidades contabilísticas **sobrevivem à segunda
  revisão**: contestados = aceitos + rejeitados continua
  exacta em 55/58 meses (mesmas três excepções: fev/2026 −1,
  abr/2026 −4, mai/2026 −2); a identidade do valor aceito
  continua exacta ao cêntimo nos 58 meses — com a
  decomposição agora fixada por escrito: valor aceito =
  devolvido integralmente + devolvido parcialmente + não
  devolvido por saldo insuficiente + conta encerrada +
  motivos diversos + **residual não devolvido** (o residual é
  o sexto componente, não um resto fora da soma; a
  formulação da ronda 51, "soma dos componentes", fica
  assim precisada). A identidade das quantidades mantém as
  mesmas excepções da ronda 51 (fev/2026 +1, **mar/2026
  +31**, abr/2026 +1) — o +31 de março já existia nos dados
  da ronda 51, não é novo. A janela O Povo+ (jan/2022–
  abr/2026) não muda (R$ 24,49 bi aceitos, R$ 2,21 bi
  devolvidos, **9,01%**); o período inteiro fica em
  R$ 28,32 bi / R$ 2,67 bi, **9,44%**.
- **SPI — dia novo e segunda revisão diária.** Série diária
  até **08/12/2026** (2.227 dias): dia novo 08/12, 262.983.149
  Pix, R$ 137,37 bi, média R$ 522,36. E **07/12/2026 foi
  revisto em alta** — Quantidade 292.318.058 → 292.350.878
  (+32.820); Total R$ 187,60 bi → R$ 187,60 bi (+R$ 6,91 mi)
  [corrigido na ronda 91: o campo `Total` está em R$ mil, ver
  §10.37.4]; média R$ 641,75 → R$ 641,70. É a **segunda
  revisão da série diária** (a primeira foi 06/12, na ronda
  41): a série diária também se move em ondas, como a
  mensal. Dez/2026 parcial (1–8 dez): 2,25 bilhões de Pix,
  R$ 1,04 tri. Nov/2026 inalterado (7.278.057.906 Pix,
  R$ 3.263,35 bi). Disponibilidade inalterada (69 meses, até
  out/2026, 99,99176%); interrupções: só 22/08/2026.
- Checagem cruzada — os números do **ecarts** (05/12/2026)
  reproduzem-se exactamente contra a série revista: saldo
  insuficiente R$ 3,04 bi / 46,91% (directo: R$
  3.043.547.665,67 / 46,91%); bloqueio cautelar devolvido
  R$ 1,47 bi (directo: R$ 1.470.127.699,81); devolvido pelo
  MED 13,18% (directo: R$ 855.104.340,00 /
  R$ 6.488.387.531,41). Mas os seus números exactos
  (31.665.351 contestados; 2.876.409 aceitas; 28.788.949
  rejeitadas) estão agora **294 / 43 / 251 acima** da coleta
  actual — um instantâneo pré-revisão (na ronda 51 estavam
  56 acima). **Pardi e Morais** (25/11/2026, jan–set/2026):
  devolvido R$ 766,8 mi / 13,4%, conta encerrada R$ 139 mi
  e motivos diversos R$ 476,7 mi reproduzem-se exactamente;
  o seu aceito (R$ 5,74 bi) e saldo insuficiente (R$ 2,77 bi
  / 48,2%) ficam acima da série revista (R$ 5,7127 bi /
  R$ 2,7436 bi / 48,03%) — também um instantâneo
  pré-revisão (consulta de 25/11). Três instantâneos da
  mesma série divergem agora em até 578 casos (ver
  Silverguard abaixo): **toda a citação secundária de
  contagens exactas do MED precisa da data da coleta**.
- **Silverguard, "Golpes com Pix", 4ª edição (via Agência O
  Globo, 07/12/2026; reproduzido por Guardar Dinheiro e NC
  News)** — projeção para 2026: **38.997.082** pedidos de
  MED, **3.468.282** aceitos, ~**R$ 7,9 bilhões**, taxa de
  aceite **8,9%** (contra 72,5% em 2022). É uma projeção de
  empresa privada, não dado do BCB. O seu número jan–out
  (31.665.635) fica **578 acima** da coleta actual do BCB
  (31.665.057) e 329 acima até da coleta da ronda 41 — não
  se reproduz exactamente; fica registado como terceiro
  instantâneo divergente, não como facto do BCB. Detalhes
  da pesquisa (não verificáveis contra o BCB): prejuízo
  médio por vítima R$ 1.960 em 2026 (média por caso aceito
  projectada em R$ 2.278, +15% vs 2025); vítimas com 60+
  perdem ~3× mais que as de 18–24; pessoa jurídica R$ 3.400
  vs pessoa física R$ 1.890; contas CNPJ receberam 66,4%
  dos destinos informados em 2026 (41,5% em 2024) —
  "empresas de fachada"; golpes mais comuns: falsas compras
  e serviços 46,3%, falsas vagas/renda extra 11,8%,
  promessas de empréstimo/benefício/indenização 9,2%; ~80%
  dos processos MED são legítimos (Marcia Netto,
  Silverguard); quem nunca ouviu falar do MED caiu de 68%
  (2024) para 44% (2026). O recorde diário de 04/12 citado
  pela mesma reportagem (330,5 mi; R$ 188,2 bi) **confere
  exactamente** contra o SPI (330.506.576; R$
  188.188.204,21; média R$ 569,39).
- **Res. BCB 587 — datas precisadas e novos detalhes.**
  Aprovada pela Diretoria Colegiada em **17/09/2026**,
  datada de **18/09/2026** e publicada no DOU em
  **21/09/2026** (ossucci / jlscontabil / lmfcontabil,
  18/11/2026 — texto sindicado; o Trio citava 18/09, que é
  a data da resolução, não da aprovação nem da publicação).
  Novos detalhes registados: a instituição que marca um CNPJ
  deve **rejeitar todo Pix** em que ele apareça como pagador
  ou recebedor, salvo devoluções; a marcação fica **cinco
  anos no DICT**; a instituição deve recusar o registo de
  nova chave Pix do cliente marcado e a **portabilidade de
  chave** (análise do Cescon Barrieu, via Trio); a exclusão
  do Pix produz efeitos assim que a decisão definitiva é
  comunicada; na cobrança híbrida, a instituição deve
  cancelar a via não usada e **devolver em 24 horas** o
  pagamento em duplicidade. O prazo de sete dias para
  decidir o pedido de cancelamento da marcação já vigora
  desde a publicação.
- **Pardi e Morais** regista ainda um compromisso de
  divulgação do BCB — publicar trimestralmente, por
  participante do Pix na condição de recebedor, a quantidade
  e o valor das notificações de infração recebidas, a
  quantidade e o valor devolvidos pelo MED, o valor não
  devolvido por saldo insuficiente ou conta encerrada e os
  índices por 100 mil transações recebidas. A norma de
  origem não foi identificada nesta ronda; o item fica em
  aberto e é a peça de transparência por participante que o
  §10.18 já pedia.
- Leituras para o projeto (interpretação, não factos novos):
  a segunda revisão em massa em 9 horas, depois de quatro
  coletas idênticas, confirma o padrão de **ondas** — as
  revisões chegam em vagas, não gota a gota — e agora
  estende-o à série diária (duas revisões em dois dias
  seguidos de coleta). Um painel que re-busca a série
  inteira a cada coleta absorve as ondas; um painel que só
  acrescenta o mês novo acumula erro silencioso — e isso
  vale também para o dia novo. A revisão sempre para baixo
  (186/186 campos nesta ronda; 133/141 na anterior) continua
  a sugerir limpeza de marcações, não descoberta de fraude
  nova — mas o BCB não publica o motivo, por isso continua
  a ser inferência. O facto de três instantâneos
  independentes da mesma série divergirem em centenas de
  casos torna a **data da coleta um metadado obrigatório**
  de qualquer número do MED citado no projeto.


## 10.28 Sétima volta Drex (dez/2026): a página oficial segue imóvel pela terceira leitura seguida; a divergência de contagem das "Notas à imprensa" resolve-se como artefacto de contagem; a janela do 2º sem/2026 fecha sem entrega; o PL 3.341/2024 ganha o seu registo legislativo completo em fontes secundárias; a admissão da ABToken no piloto DLT fixa-se em dezembro de 2026

**Resultado em resumo:** a página oficial do Piloto Drex foi
re-verificada ao vivo nesta ronda (09/12/2026, 11h37–11h39 -03)
e está **imóvel desde a leitura de 08/12/2026, 15h37** — a
terceira leitura seguida sem qualquer alteração de texto, contagem
ou estrutura (rondas 42, 52 e 62). A ronda vale por cinco pontos:
**(1)** a divergência de contagem das "Notas à imprensa" (3 itens
na ronda 42, 2 nas rondas 52 e 62) **resolve-se**: a secção tem
4 elementos de ligação, mas 2 não têm texto e repetem o endereço
da primeira nota — a contagem visível é 2, e a terceira unidade
da ronda 42 era quase certamente um desses duplicados vazios;
**(2)** a data de cabeçalho de **19 de novembro de 2026**
atribuída à página oficial pelo JornalBits (leitura de
22/11/2026) **não se confirma** na leitura ao vivo de hoje — a
página não exibe nenhuma data de publicação ou actualização, em
nenhuma parte visível; **(3)** a janela do **2º semestre de
2026** para a primeira entrega de gravames **fechou-se sem
entrega** — nenhum comunicado do BCB anuncia o início da fase
nem um novo prazo oficial (Blog do Bitcoin, nov/2026; Jusdocs,
29/06/2026, lido integralmente nesta ronda); **(4)** o
**PL 3.341/2024** ganha o seu registo legislativo mais completo
até agora em fontes secundárias lidas integralmente (Jusdocs,
29/06/2026): aprovado na CDE em 2026, com supressão do trecho
que limitava o acesso do BCB a dados de transacções, e com uma
PEC anunciada no mesmo debate — mas a **ficha oficial continua
por ler** (API da Câmara indisponível pela **quinta vez**);
**(5)** a admissão das redes da ABToken no piloto DLT da CVM
**fixa-se em dezembro de 2026** (Brasil Inovador; Portal do
Bitcoin, 04/12/2026) e ganha participantes e tecnologias
(Itaú, Inter, Mercado Bitcoin, Parfin; multichain e Stellar,
com XDC Network e ZKsync) — a data exacta da decisão segue sem
comunicado primário da CVM ou da ABToken. Nenhum documento novo
criado; nada enviado ao GitHub (conforme as regras do round).

### 1. Página oficial do Piloto Drex — leitura ao vivo, 09/12/2026, 11h37–11h39 -03

- Tarefa do navegador
  `browser-task:18c2ab50-1169-549b-8d89-6121148949d4`
  (11h37–11h39 -03, medido pelo runtime). Primeira carga em
  branco; um único recarregamento renderizou o corpo por
  completo; sem login, sem alteração. Todas as secções
  recolhidas foram abertas para a verificação.
- **Fases:** "Fase 2 (Encerrada)" e "Fase 1 (Encerrada)". O
  relatório da fase 2 continua apenas como texto sem link:
  "Relatório do Piloto Drex fase 2 (em construção)". O
  relatório da fase 1, por contraste, é apresentado como link
  ("Relatório do Piloto Drex fase 1").
- **Termos procurados no texto visível** (com todas as secções
  expandidas): "gravame" / "gravames" — não aparecem; "2026" —
  não aparece; "2025" — não aparece; "lançamento" — não
  aparece; "segundo semestre" — não aparece; "setembro" — não
  aparece; "2027" — não aparece; "Fase 3" — não aparece.
  "Novembro" aparece apenas nos títulos de "Notícias"
  ("Inscrições para a segunda fase do Piloto Drex estão abertas
  até 29 de novembro" e "Inscrições serão de 14/10 a 29/11"),
  sem ano. Os únicos anos no texto visível são **2023**
  ("O BC iniciou a incorporação dos participantes à plataforma
  do Piloto Drex em julho de 2023"; Resolução BCB 315, de
  27/04/2023; "Banco Central divulga diretrizes atualizadas do
  Projeto-Piloto do Real Digital – 2023") e **2024** (Resolução
  BCB 423, de 10/10/2024; Resolução BCB 382, de 22/05/2024).
- **"Notas à imprensa": 2 itens com título visível** —
  1. "BC publica regulamento do projeto-piloto do Real Digital";
  2. "Banco Central divulga diretrizes atualizadas do
  Projeto-Piloto do Real Digital – 2023". Igual à ronda 52,
  diferente da ronda 42 (3). **Resolução da divergência:** na
  estrutura da página há **4 elementos de ligação** nessa
  secção, mas **2 deles não têm texto e repetem o mesmo
  endereço da primeira nota**; a contagem visível é, portanto,
  2. A terceira unidade contada na ronda 42 era quase
  certamente um desses duplicados vazios — a divergência era
  um artefacto de contagem, não uma edição da página. (A
  inferência é assinalada como tal; o facto estrutural — 4
  elementos, 2 vazios — é da leitura ao vivo desta ronda.)
- **"Notícias": 4 itens**, os mesmos das rondas anteriores:
  1. "Inscrições para a segunda fase do Piloto Drex estão
  abertas até 29 de novembro"; 2. "BC publica regulamento para
  segunda fase do Piloto Drex. Inscrições serão de 14/10 a
  29/11"; 3. "Banco Central inicia segunda fase do Piloto
  Drex"; 4. "BC divulga as diretrizes do projeto-piloto do
  Real Digital."
- **Temas e consórcios — inalterados.** Temas da Fase 2, Etapa 1:
  13, seleccionados pelo CEG a partir de 42 propostas (cessão
  de recebível; crédito colateralizado em CDB; crédito
  colateralizado em títulos públicos; Trade Finance; optimização
  do mercado de câmbio; piscina de liquidez para títulos
  públicos; CCB; debêntures; agronegócio; CBIO; automóveis;
  imóveis; activos em redes públicas). Os temas 8 e 9 continuam
  anotados como seleccionados pela CVM com o BC. Consórcios ou
  empresas da Fase 2: 16 — ABBC, ABC, B3, BB, Bradesco, BTG, BV,
  Caixa, Inter, Itaú, MB, Nubank, Santander, SFCoop, TecBan e
  XP-Visa. Na Fase 1, o BC recebeu 36 propostas e o CEG
  seleccionou 16.
- **Secções presentes:** introdução e "Participantes" (BCB, CVM,
  STN e instituições autorizadas; "Usuários finais não serão
  participantes, sendo suas operações simuladas"), "Fase 2
  (Encerrada)", "Fase 1 (Encerrada)", "Regulamentação", "Comitê
  Executivo de Gestão — CEG" (10 titulares e 5 alternos),
  "Notas à imprensa", "Notícias", "Fale conosco"
  (piloto.drex@bcb.gov.br), "Coletiva de Imprensa" e "Workshop".
  **Nenhuma secção, banner, data, linha do tempo ou menção a
  2027 novos.**
- Texto literal da introdução: "O Piloto Drex é a fase de testes
  para operações com a moeda digital brasileira, o Drex,
  anteriormente chamada de Real Digital. Na plataforma do Piloto
  Drex, transações com ativos digitais são simuladas e liquidadas
  em Drex de varejo ou Drex de atacado, dependendo de sua
  natureza."

### 2. A data de cabeçalho de 19 de novembro de 2026 não se confirma — correcção de uma fonte secundária

- O JornalBits (22/11/2026, lido integralmente nesta ronda)
  afirma ter lido a página oficial em 22/11/2026 "com data de
  publicação de 19 de novembro de 2026 no cabeçalho". A leitura
  ao vivo desta ronda (09/12/2026, 11h37–11h39) **não encontra
  nenhuma data de publicação ou actualização no cabeçalho nem
  em qualquer parte visível da página**: não há "Publicado em",
  "Atualizado em", "19 de novembro" nem "19 November 2026".
- Registo cuidadoso: a discrepância **não** prova que o
  JornalBits estivesse errado em 22/11 — a página pode ter
  perdido o cabeçalho datado entre as duas leituras, ou a data
  pode ter sido um metadado de rastreio e não do documento.
  O que fica registado é que, **nesta leitura, a página oficial
  não exibe data nenhuma** — e que nenhuma data pode, portanto,
  ser citada a partir dela. A próxima ronda deve voltar a
  procurar uma data no cabeçalho, porque uma data que aparece e
  desaparece é o quarto comportamento de edição silenciosa
  desta página (depois da contradição interna, da frase que
  sumiu e da contagem que encolheu — ver §10.25).
- O mesmo artigo do JornalBits traz duas confirmações úteis:
  a **Forbes Brasil** informou em **04/11/2025** que o BC
  comunicou aos participantes a desactivação da infraestrutura
  — segunda testemunha para a data de 04/11, até agora apoiada
  só no InfoMoney — e regista que um participante criticou o
  modelo como caro e inseguro; e o JornalBits **não encontrou
  alerta específico do BC ou da Febraban sobre "Drex"** numa
  busca de 22/11/2026.

### 3. A página oficial não avisa contra o golpe do falso "Drex" — e não há alerta oficial localizado

- A leitura ao vivo procurou "golpe", "falso", "fraude",
  "alerta", "venda" e "cuidado" no texto visível, com todas as
  secções abertas: **nenhuma ocorrência**. A página oficial não
  traz nenhum aviso sobre venda falsa de "Drex" nem sobre
  golpes.
- O JornalBits (22/11/2026) também não encontrou alerta
  específico do BC ou da Febraban sobre "Drex" (busca de
  22/11/2026) e conclui pelo raciocínio: como o Drex não está
  à venda, quem vende "Drex" está a mentir. A Febraban e o BC
  avisam, em geral, que não pedem dados, senha ou transferência
  por WhatsApp, SMS, ligação ou redes sociais (alerta sobre
  falso gerente noticiado pela Agência Brasil em março de 2026).
- Para o projecto, o ponto é de desenho de prova: o vector de
  fraude mais directo associado ao nome "Drex" — a venda de um
  activo que não existe — **não tem, até 09/12/2026, nenhum
  aviso oficial específico localizado**, nem na página do
  projecto nem nas buscas do JornalBits. É material para a
  próxima volta de cibersegurança (§11), não um facto novo
  sobre o piloto. Não se afirma que não exista alerta em
  nenhum canal — apenas que nenhum foi localizado nas buscas
  feitas.

### 4. A janela do 2º semestre de 2026 fechou-se sem entrega

- O Jusdocs (29/06/2026, lido integralmente nesta ronda)
  repete a previsão então corrente — "o lançamento dessa fase
  está previsto para o segundo semestre de 2026, em adoção
  gradual e sem substituição do dinheiro físico" — e a
  reafirmação do novo desenho no **LIFT Day, março de 2026,
  Brasília**: primeira entrega sem blockchain, foco na
  reconciliação de gravames, restrita a instituições.
- O Blog do Bitcoin (nov/2026, via busca) é explícito sobre o
  desfecho: **"não encontramos comunicado do Banco Central
  anunciando o início da fase de gravames nem um novo prazo
  oficial"**; a previsão de segundo semestre de 2026 "veio de
  declarações a jornalistas em 2025, e não de um cronograma
  publicado pelo BC". Em 09/12/2026, o segundo semestre de 2026
  está a três semanas do fim e a página oficial continua sem
  "gravame", sem "2026" e sem qualquer data — a janela fechou
  sem entrega e sem novo prazo.
- O mesmo artigo acrescenta um facto de contexto novo para o
  registo: o **planeamento estratégico do BCB para 2026–2029,
  divulgado em dezembro de 2025, ainda cita o desenvolvimento
  do Drex** — o projecto mantém-se no plano estratégico do
  banco mesmo sem entrega no prazo anunciado à imprensa.
- O Jusdocs dá ainda o enquadramento jurídico que faltava ao
  §10.10: o Drex **não nasce de uma lei específica** que o crie
  ou autorize; apoia-se na competência da União para emitir
  moeda, exercida com exclusividade pelo BCB (**art. 164 da
  Constituição Federal** e **Lei nº 4.595/1964**). A
  **Lei nº 14.478/2022** (marco legal dos activos virtuais)
  exclui expressamente as moedas nacionais, estrangeiras e
  electrónicas do conceito de activo virtual — pelo que o Drex
  não se enquadra no regime dos criptoactivos nem na
  competência regulatória atribuída ao BCB pelo
  **Decreto nº 11.563/2023**. O sigilo bancário
  (**Lei Complementar nº 105/2001**) e a **LGPD
  (Lei nº 13.709/2018)** são o quadro aplicável; durante os
  testes foram avaliadas tecnologias de preservação de
  privacidade, como as **provas de conhecimento zero**. O
  Jusdocs regista a controvérsia doutrinária em aberto — de um
  lado, a emissão caberia na competência monetária já existente
  sem lei nova; do outro, parte da doutrina e do Congresso
  defende autorização legislativa específica — "ainda não tem
  resposta consolidada".

### 5. PL 3.341/2024 — o registo legislativo mais completo até agora; a ficha oficial continua por ler (5ª falha da API)

- **Jusdocs (29/06/2026), lido integralmente nesta ronda:**
  em 2026, a **Comissão de Desenvolvimento Econômico (CDE) da
  Câmara aprovou o PL nº 3.341/2024**, que proíbe a extinção do
  papel-moeda em substituição à moeda digital e determina que o
  BCB garanta a disponibilidade e a acessibilidade do
  papel-moeda aos operadores do Sistema Financeiro Nacional que
  queiram trabalhar com dinheiro físico. Na tramitação foi
  **suprimido o trecho que limitava o acesso do BCB a dados de
  transacções e contas particulares** — a relatora justificou a
  supressão pela necessidade de preservar esse acesso para a
  supervisão e a fiscalização do sector financeiro. O projecto
  ainda será analisado, **em carácter conclusivo**, pelas
  comissões de **Finanças e Tributação** e de **Constituição e
  Justiça e de Cidadania**. No mesmo debate foi **anunciada uma
  proposta de emenda à Constituição** para condicionar a criação
  de moeda digital de banco central à aprovação por maioria
  qualificada do Congresso — **o número da PEC continua por
  identificar** (ver §6).
- **Coinstats (27/05/2026), via busca:** a relatora é a deputada
  **Bia Kicis (PL-DF)**, que apresentou parecer na quinta-feira
  (21) — 21 de maio de 2026 — rejeitando o plano de extinguir
  as cédulas físicas; a contraproposta é o **PL 4.068/2020**,
  do deputado Reginaldo Lopes (PT-MG), que previa a adopção de
  um formato apenas digital, com extinção das transacções em
  espécie no prazo máximo de cinco anos. O texto passaria então
  por avaliação na CDE. (A data de 27/05/2026 e a cronologia já
  estavam resolvidas na ronda 42; o que esta ronda acrescenta
  são a relatora, a data do parecer e a identificação do PL
  4.068/2020 como a contraproposta.)
- **Zanatta (via DoTheySupportIt, citação de 06/04/2026):** "Meu
  projeto que proíbe o fim do dinheiro físico foi aprovado na
  Comissão de Desenvolvimento Econômico. Agradeço à relatora,
  deputada @biakicis, pela aprovação do meu PL 3341/2024, que
  agora segue em tramitação" — terceira testemunha independente
  da aprovação na CDE, pela própria autora.
- **Ficha oficial — quinta falha:** a tentativa de leitura da
  ficha de tramitação via API de dados abertos da Câmara
  (`dadosabertos.camara.leg.br`, consulta por PL 3341/2024)
  falhou de novo (`browser.open` devolveu
  `destination_unavailable`) e não foi repetida — **quinta
  falha registada** (rondas 24, 32, 42, 52 e 62). Sem a ficha,
  não se pode confirmar a data exacta da aprovação na CDE nem
  o estado actual nas comissões seguintes; o registo acima é de
  fontes secundárias convergentes (Jusdocs, Coinstats e a
  própria autora), não de documento primário da Câmara.

### 6. Piloto DLT da CVM — a admissão das redes da ABToken fixa-se em dezembro de 2026

- **Brasil Inovador (actualizado há 2 dias), via busca:** "Em
  **dezembro de 2026**, a Comissão de Valores Mobiliários (CVM)
  admitiu as redes de teste das Propostas 1 e 2, sob gestão da
  ABToken, no Programa Piloto DLT, estruturado sob as diretrizes
  da **Resolução CVM nº 249/2026**" — a informação foi divulgada
  pela própria associação, que comunicou o início da fase de
  execução operacional. **Cripto.press:** a admissão foi
  "divulgada no fim de semana" — o fim de semana de 05–06/12/2026.
  **Mundo das Fintechs:** a admissão foi informada pelo
  **Portal do Bitcoin, em reportagem publicada em
  04/12/2026**. A janela da decisão fica assim delimitada a
  **início de dezembro de 2026**; a data exacta da decisão segue
  sem comunicado da CVM ou da ABToken com a data (o Mundo das
  Fintechs é explícito: "não localizamos comunicado da CVM ou
  da ABToken com a data exata da decisão").
- **Novos detalhes desta ronda:** as duas propostas, protocoladas
  em 06/11/2026, envolvem uma infraestrutura **multichain**
  (Proposta 1, com operações simuladas de debêntures e FIDCs) e
  outra baseada na rede **Stellar** (Proposta 2); entre as
  tecnologias associadas estão a **XDC Network** e a **ZKsync**;
  participantes citados: **Itaú, Inter, Mercado Bitcoin e
  Parfin**. Os testes: DvP com validação de saldos e simulação
  de rejeições por insuficiência de fundos; chave de auditoria
  gerada pela CVM para inspecção de saldos e valores sob
  camadas criptográficas; relatórios quinzenais ao regulador;
  janela de 60 dias prorrogável por 30. Ambiente experimental,
  sem investidores reais, sem valores mobiliários efectivamente
  emitidos, sem movimentação de dinheiro de verdade; não é
  autorização para operar comercialmente.
- O contraste com o Drex mantém-se e aperta-se: o piloto DLT
  da CVM tem norma (Res. CVM 249/2026), admissão datada em
  dezembro de 2026, prazo e relatórios quinzenais; o Drex tem
  uma página oficial imóvel há três leituras e uma janela de
  entrega que fechou sem comunicado.

### 7. IN BCB 766 — texto primário continua por localizar; dois prazos de 80 dias distintos; mudanças de 03/09/2026 em vigor em 01/03/2027

- O texto primário da **IN BCB 766** no DOU **segue por
  localizar** (buscas devolvem apenas fontes secundárias; as
  mesmas seis fontes convergentes da ronda 52 continuam a
  sustentar o conteúdo — ver §10.25 §5).
- **Novo detalhe de conteúdo (Ailos, blog, via busca):** há
  **dois prazos de 80 dias distintos** no MED, e confundi-los é
  um erro fácil: (i) a vítima de fraude tem 80 dias, contados
  da transferência, para pedir o MED; (ii) quem **recebeu** um
  Pix legítimo e teve o valor devolvido por um MED fraudulento
  tem 80 dias para contestar a devolução, contados **da
  devolução** — este segundo prazo é a novidade da IN 766
  (antes 30 dias). A IN 766 divulga a versão 8.5 do Manual
  Operacional do DICT e revoga a IN 752; vigências 10/08,
  01/09 e 26/10/2026 (ajustadas pela IN 767).
- **Adjacente (ProtegaConta, via busca):** mudanças anunciadas
  pelo BCB em **03/09/2026**, em vigor em **01/03/2027**:
  comprovantes do Pix sem publicidade nem links; no MED, o
  usuário poderá explicar o que aconteceu e anexar documentos e
  comprovantes. A data de 01/03/2027 coincide com a vigência da
  **IN BCB 774** (v7.4) já registada na ronda 52
  (ThePaymentsCorner) — convergência de duas fontes secundárias
  para a mesma data, sem texto primário lido.

### 8. TCU — sexta busca sem registo público do primeiro relatório semestral

- Sexta busca (rondas 15, 24, 32, 42, 52 e 62) **sem registo
  público** do envio do primeiro relatório semestral do BCB ao
  TCU, determinado pelo **Acórdão 288/2026-Plenário** (sessão
  de 11/02/2026, relator Min. Jhonathan de Jesus, TC
  008.229/2024-4). A ficha-síntese do acórdão
  (`portal.tcu.gov.br`) confirma a determinação: relatórios
  semestrais de andamento e cópias dos relatórios de fim de
  cada fase. Nada de novo sobre o envio.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Página oficial do Piloto Drex (ao vivo, 09/12/2026 11h37–11h39) | Fases 1 e 2 "Encerrada"; relatório fase 2 "em construção" sem link; sem "gravame", "2026", "2025", "lançamento", "segundo semestre", "setembro", "2027" ou "Fase 3"; "Notas à imprensa" com 2 itens visíveis (4 elementos de ligação, 2 sem texto, repetindo o endereço da 1ª nota); "Notícias" com 4 itens; 13 temas, 16 consórcios; sem data de publicação/atualização em parte visível nenhuma; sem aviso sobre golpes | BCB, lida diretamente (tarefa `browser-task:18c2ab50-1169-549b-8d89-6121148949d4`) |
| Data de cabeçalho de 19/11/2026 (JornalBits) | **Não confirmada** na leitura ao vivo de 09/12/2026 — a página não exibe data nenhuma | JornalBits (22/11/2026) vs BCB (leitura ao vivo, 09/12/2026) |
| Desligamento: comunicação aos consórcios | 04/11/2025 — segunda testemunha: Forbes Brasil (antes só InfoMoney); um participante criticou o modelo como caro e inseguro | Forbes Brasil, via JornalBits (22/11/2026), lido integralmente |
| Janela do 2º sem/2026 (gravames) | **Fechada sem entrega**; nenhum comunicado do BCB anuncia o início da fase nem novo prazo oficial | Blog do Bitcoin (nov/2026); Jusdocs (29/06/2026) |
| Plano estratégico BCB 2026–2029 | Ainda cita o desenvolvimento do Drex (divulgado dez/2025) | BCB, via Blog do Bitcoin (nov/2026) |
| Base legal do Drex | Sem lei específica; art. 164 CF + Lei 4.595/1964; Lei 14.478/2022 exclui moedas nacionais do conceito de activo virtual; Decreto 11.563/2023; LC 105/2001 + LGPD 13.709/2018; ZKP avaliadas nos testes | Jusdocs (29/06/2026), lido integralmente |
| PL 3.341/2024 | Aprovado na CDE em 2026 (relatora Bia Kicis, parecer 21/05/2026); trecho que limitava o acesso do BCB a dados suprimido; segue para CFT e CCJC (carácter conclusivo); PEC anunciada no mesmo debate, número por identificar; contraproposta PL 4.068/2020 (fim do numerário em 5 anos) | Jusdocs (29/06/2026); Coinstats (27/05/2026); Zanatta (06/04/2026) |
| CVM Piloto DLT — admissão ABToken | **Dezembro de 2026** (Portal do Bitcoin 04/12/2026; "fim de semana" 05–06/12); Proposta 1 multichain (debêntures, FIDCs), Proposta 2 Stellar; XDC Network, ZKsync; Itaú, Inter, Mercado Bitcoin, Parfin; DvP; chave de auditoria; relatórios quinzenais; janela de 60 dias + 30 | Brasil Inovador; Cripto.press; Mundo das Fintechs; BitNotícias |
| IN BCB 766 | Dois prazos de 80 dias distintos (vítima: da transferência; recebedor contestando devolução fraudulenta: da devolução); texto primário segue por localizar | Ailos (blog); CryptoID; CiberLATAM; Jusdocs |
| Mudanças Pix de 03/09/2026 | Em vigor 01/03/2027: comprovantes sem publicidade/links; MED com explicação e anexos | ProtegaConta; ThePaymentsCorner (IN BCB 774) |
| TCU Acórdão 288/2026 | Sexta busca sem registo público do primeiro relatório semestral do BCB | TCU, ficha-síntese; buscas |
| PL 3.341/2024 — ficha oficial | API da Câmara indisponível (5ª falha) | `dadosabertos.camara.leg.br` (`destination_unavailable`) |
| Não usado como facto | Datas de 2027/2028 para o Drex (SoftPog, fonte única); R$ 10 bi/ano e "50×" (Inovativos, fonte única, opinião) | SoftPog; Inovativos |

### Leituras para o projecto (não factos novos, interpretação)

- A página oficial é agora um alvo imóvel em texto, contagem e
  estrutura há três leituras seguidas — mas continua a ser um
  alvo móvel em **metadados**: a data de cabeçalho que o
  JornalBits diz ter visto em 22/11 não está lá em 09/12. Uma
  prova que cite a página oficial tem de registar, para cada
  leitura, não só o texto e as contagens, mas também a
  **ausência ou presença de data** — porque a ausência de data
  é, ela própria, um dado: um documento oficial sem data de
  publicação não permite datar o seu próprio conteúdo.
- A resolução da divergência de contagem ensina uma lição de
  método para o resto do projecto: **contar elementos de
  ligação não é contar itens visíveis**. A ronda 42 contou 3
  onde havia 2 títulos e 2 duplicados vazios. Qualquer contagem
  futura de secções de páginas oficiais tem de distinguir
  elementos estruturais de itens com conteúdo — e registar os
  dois números.
- A janela do 2º semestre de 2026 é o primeiro **prazo
  anunciado à imprensa que expira sem entrega e sem novo
  prazo**. Até aqui, os prazos do Drex eram expectativas sem
  data de expiração observável; agora há uma: a primeira entrega
  de gravames não aconteceu no semestre prometido. Para o
  objecto de prova, isto muda o estatuto das previsões de
  "2027" — a retomada esperada em 2027 (Valor) é uma expectativa
  de mercado sobre um projecto que já falhou um prazo
  anunciado, não uma data num cronograma.
- O contraste institucional aperta-se a favor da CVM: o piloto
  DLT tem norma, admissão datada, prazo e relatórios
  quinzenais; o Drex tem silêncio. Se o BankProof um dia
  precisar de registos de garantias tokenizadas, o fornecedor
  verificável com cadência de publicação pode não ser o BCB —
  e a prova tem de aceitar fontes heterogéneas com o mesmo
  rigor, como já se concluiu na ronda 52.
- O enquadramento jurídico do Jusdocs (sem lei específica;
  art. 164 CF) é um dado para o objecto de prova: a existência
  do Drex repousa numa competência monetária genérica, não num
  acto que o crie. Uma prova de solvência que um dia cite o
  Drex como infra-estrutura tem de citar a base — e a base é
  interpretativa, não legislativa. A PEC anunciada, se algum dia
  ganhar número e tramitação, é o sinal a acompanhar: ela
  transformaria a base interpretativa em autorização
  condicionada.

### O que continua não verificado

- **Relatório da fase 2 do Piloto Drex:** segue "em
  construção" na verificação ao vivo desta ronda
  (09/12/2026, 11h37–11h39); quando publicado, é a próxima
  fonte primária a ler para este tópico.
- **Data de cabeçalho da página oficial:** o JornalBits afirma
  19/11/2026 (leitura de 22/11); a leitura ao vivo de 09/12
  não encontra data nenhuma. Por resolver numa próxima leitura
  — procurar de novo uma data no cabeçalho.
- **Entrega de gravames:** aguardar comunicado oficial do BCB;
  a janela do 2º sem/2026 fechou-se sem entrega; sem novo
  prazo oficial. A CNG (CNJ/SERP) avança em paralelo com
  calendário publicado — acompanhar a interoperabilidade
  entre as duas vias.
- **Primeiro relatório semestral do BCB ao TCU** (Acórdão
  288/2026): nenhum registo público encontrado (**6ª busca**);
  verificar novamente numa próxima ronda.
- **PL 3.341/2024:** ficha oficial continua por ler — a **API
  de dados abertos da Câmara está indisponível pela quinta
  vez** (rondas 24, 32, 42, 52 e 62; tentativa desta ronda:
  `browser.open` devolveu `destination_unavailable`, não
  repetida). Data exacta da aprovação na CDE e estado actual
  nas comissões seguintes por confirmar em documento primário.
- **Número da PEC** (Zanatta): anunciada no debate do PL
  3.341/2024 (Jusdocs, 29/06/2026); número segue por
  identificar na ficha oficial.
- **PL 4.212/2025:** sem movimentação nova localizada (segue
  pendente de CFT e CCJ, conforme a ronda 32).
- **Início exacto dos testes do piloto DLT da CVM** e **data
  exacta da admissão das redes da ABToken:** a admissão
  delimita-se agora a início de dezembro de 2026 (Portal do
  Bitcoin 04/12/2026); a data exacta segue sem comunicado da
  CVM ou da ABToken.
- **Texto primário da IN BCB 766** (DOU): conteúdo confirmado
  por fontes secundárias convergentes (ver §7); texto primário
  segue por localizar.
- **Datas de 2027/2028 para o Drex** (SoftPog, setembro de
  2026: primeira operação comercial para instituições em 2027,
  acesso público por aplicativos bancários a partir de 2028):
  **fonte única, sem documento do BCB — não verificado, não
  citar como fato**. A expectativa de "retomada do piloto em
  2027" (Valor) é outra afirmação, de outra fonte, e não a
  promove.
- **R$ 10 bi/ano e "50×"** (Inovativos): fonte única,
  opinião — não citar como fato (ver §10.22 §2).
- **Alerta oficial sobre o golpe do falso "Drex":** nenhum
  localizado até 09/12/2026 (página oficial sem aviso; busca
  do JornalBits de 22/11/2026 sem resultado). Material para a
  próxima volta de cibersegurança (§11).

### Referências

- Banco Central do Brasil, página oficial do Piloto Drex
  (`bcb.gov.br/estabilidadefinanceira/piloto-drex`) — lida
  directamente pelo navegador em 09/12/2026, 11h37–11h39 -03
  (tarefa `browser-task:18c2ab50-1169-549b-8d89-6121148949d4`).
- JornalBits (22/11/2026), "O que é o Drex e quando começa:
  real digital do BC segue sem data" — lido integralmente
  (`jornalbits.com.br/criptomoedas/o-que-e-drex-real-digital-banco-central/`).
- Jusdocs (29/06/2026), "DREX em 2026: o que mudou e as
  implicações jurídicas" — lido integralmente
  (`jusdocs.com/blog/drex-2026-mudancas-implicacoes-juridicas`).
- Blog do Bitcoin (nov/2026), "Drex: o que é o real digital e
  o que mudou em 2026" — via busca
  (`blogdobitcoin.com.br/artigos/drex-o-que-e-real-digital`).
- Central do Varejo (09/10/2026), "Drex: o que é e em que fase
  está o real digital do BC" — via busca (reciclagem; valores
  já registados na ronda 52).
- Boletim Bitcoin, "Drex: What is the Digital Real and What has
  changed" — via busca (linha do tempo data o fim da fase 2 do
  "1º sem/2025", em conflito com o Valor, nov/2025 — não usado
  como facto, como na ronda 52).
- Coinstats (27/05/2026), "Relatora rejeita fim do dinheiro
  impresso e quer blindar notas físicas contra projeto digital
  Drex" — via busca.
- DoTheySupportIt, página de Júlia Zanatta — citação de
  06/04/2026 ("Meu projeto que proíbe o fim do dinheiro físico
  foi aprovado na Comissão de Desenvolvimento Econômico") — via
  busca.
- Brasil Inovador (actualizado há 2 dias), "ABToken entra no
  Programa Piloto DLT da CVM com testes para liquidação no
  mercado de capitais" — via busca.
- Cripto.press, "ABToken entra no piloto DLT da CVM para testar
  liquidação de ativos tokenizados" — via busca.
- Mundo das Fintechs, "CVM admite redes de teste da ABToken e
  piloto de tokenização vai à execução" — via busca.
- BitNotícias (06/12/2026), "CVM admite redes de teste da
  ABToken para testar liquidação de ativos tokenizados e
  operações confidenciais" — via busca.
- Ailos (blog), "Nova regra do Pix: o que muda para você em
  2026" — via busca (`blog.ailos.coop.br`).
- ProtegaConta, "MED 2.0: o golpe do Pix errado e do Pix
  agendado" — via busca (`protegaconta.com`).
- CiberLATAM, "Brazil's BCB 766 updates Pix MED" — via busca
  (reciclagem; valores já registados na ronda 52).
- CryptoID, "Pix avança em maturidade regulatória com novo MED"
  — via busca (reciclagem; valores já registados na ronda 52).
- TCU, Acórdão 288/2026-Plenário — ficha-síntese
  (`portal.tcu.gov.br`) — via busca (6ª busca sem registo
  público do primeiro relatório semestral).
- Câmara dos Deputados, API de dados abertos
  (`dadosabertos.camara.leg.br`) — tentativa de leitura da
  ficha do PL 3.341/2024 falhou (`destination_unavailable`),
  5ª falha; não repetida.

## 10.29 Registo de frescor das fontes brasileiras (dez/2026)

Regra: **STALE não é PASS nem FAIL — é ausência de veredito.**
Qualquer snapshot, tabela ou afirmação que dependa de uma fonte STALE
herda STALE. O registo abaixo é auditável: cada linha tem cadência
esperada, última observação, estado e data/hora da verificação.
Verificação: re-coleta direta na fonte primária, com hash do payload
(SHA-256) guardado no log da ronda correspondente.

| Fonte | Cadência esperada | Última observação | Estado | Verificado em |
|---|---|---|---|---|
| BCB/SGS — agregados monetários (M1 27791, M2 27810, M3 27813, M4 27815, base 1788, K 7534) | Mensal, ~4 semanas de lag | out/2026 (publicado 27/11/2026); M1 R$ 650,7 bi; prévia de nov/2026: poupança −R$ 14,74 bi (divulgada 09/12/2026, ver §10.33); **divergência de 2025 resolvida: R$ 85,57 bi (soma da série SGS 24), ver §10.39** | **FRESH** (dentro da cadência; próxima divulgação esperada 28/12/2026, 11:30 GMT — data confirmada por fonte secundária, MQL5, ronda 70) | 11/12/2026 ~13:37 UTC (ronda 110; re-coleta SGS API, séries 27791/27810/27813/27815/1788/7534/27841/23/25; décima segunda coleta idêntica; série 25 avançou para 10/12/2026; novo direcionamento da poupança vigora 01/01/2027, ver §10.42) |
| BCB/Olinda — MED, `EstatisticasFraudesPix` (58 meses, jan/2022–out/2026) | Mensal, 30 dias após o fim do mês | out/2026; série revisada 5× (141 campos em 09/12/2026 ~00h, 186 campos em 09/12/2026 ~10h, 171 campos em 10/12/2026 ~15h40 -03 — terceira onda, todos para baixo —, 171 campos em 11/12/2026 ~01h40 -03 — quarta onda, todos para cima, retorno exacto ao instantâneo da ronda 81 — e **201 campos em 11/12/2026 ~11h37 -03 — quinta onda, todos para baixo, abaixo de todos os instantâneos anteriores**, ver §10.43) | **FRESH com revisão detetada** | 13/12/2026 (rondas 51, 61, 71, 81, 91, 101, 111, 121, 131, 141 e 151 — rondas 121–151 idênticas à 111; comparação jan–out 2025→2026 em §10.55) |
| BCB/Olinda — SPI diário, `PixLiquidadosAtual` | Diária | 11/12/2026 (último dia completo; 300.893.205 Pix, R$ 150,17 bi); recorde 04/12/2026: 330.506.576 Pix; **10/12/2026 revisto em alta na re-coleta de 12/12/2026 ~16h37 -03 (+47.217 Pix, para 308.491.260)**, ver §10.52 | **FRESH** | 13/12/2026 (ronda 151; payload idêntico ao da ronda 141, dia 12/12 por publicar às ~02h15 -03; rondas 41, 61, 91, 111 e 141 detetaram revisões diárias) |
| FGC — balancete mensal | Mensal | ago/2026 (`202608-demonstracoes-financeiras_eng`, publicado 27/10/2026) | **STALE** — 3,5 meses de silêncio | 09/12/2026 14h37–14h41 -03 (ronda 65, 4ª confirmação consecutiva) |
| FGC — censo mensal de depósitos (base 08/2026: elegíveis R$ 5,788 tri; cobertos R$ 2,774 tri; 179 instituições) | Mensal (apuramento até ao 10º dia útil do mês seguinte) | base 08/2026 | **STALE** — 3,5 meses; próxima base não será estritamente comparável (nova classificação de titularidade desde 01/11/2026) | 09/12/2026 14h37–14h41 -03 (ronda 65) |
| DASFN Pilar 3 (Olinda, recurso `pilar3`) | Trimestral (por instituição) | 9.955 recursos declarados, 247 instituições; só 15 com entradas 2026-3 | **STALE por cobertura** — o catálogo prova declarações, não entrega (HTTP 520, redirecionamento, 200+`{}` observados) | 08/12/2026 (rondas 18/35/45; `docs/03` §3.4.3) |
| Drex — relatório da fase 2 | Sem cadência publicada | Fases 1 e 2 "Encerrada"; relatório "em construção"; janela do 2º sem/2026 fechada sem entrega de gravames; fase de gravames "ainda não começou" (Silva Lopes, 08/12/2026); duplicata escritural em operação plena em dez/2026; **3º Encontro GTT da CVM em 16/12/2026 (Piloto DLT na pauta; programa da CVM de 09/12/2026)**; **Agenda Regulatória 2027 da CVM publicada em 02/12/2026 (tokenização e Res. CVM 249 como entrega do GTT), ver §10.41**; **Open BRL anunciada em 27/11/2026 (B3 + seis instituições; emissão Banco B3; sem data/reserva/resgate/rede no comunicado), ver §10.44** | **MISSING** | 14/12/2026 08h44–08h46 -03 (ronda 212; décima sétima leitura seguida idêntica; conteúdo do reporte de 2027 — IN BCB 713/2026, documentos 5711/5710, arts. 90-A/90-B, virada sem transição localizada — entra nos docs, ver §10.74; contagem 118+1+1 explicada na §10.65, lista primária ainda sem leitura direta) |

Nota de método: a divergência FGC "ainda por pagar" (R$ 2,4 bi vs
R$ 923,5 mi, `docs/12` §12.6) continua em aberto por falta de publicação
do FGC — é o custo direto de uma fonte STALE: sem balancete novo, a
divergência não pode ser fechada.

### 10.29.1 Alíquotas de compulsório — registo com data de verificação (D12)

**Decisão de colocação (desempate do conselheiro 7, D12):** as alíquotas
vão para este documento, não para o paper. Uma alíquota datada no arXiv
envelhece e vira erro factual permanente. O paper diz apenas que o
BankProof verifica a **base**, não a alíquota ("verifica a base, não
calibra a alíquota"). Os valores abaixo são os verificados na fonte
primária do BCB e ficam aqui, com a data da verificação — se o BCB os
alterar, este registo passa a STALE até re-verificação (herança de
frescor, §10.29).

| Base | Alíquota | Base legal | Verificado em |
|---|---|---|---|
| Recursos à vista | **21%** | Res. BCB 189/2022, art. 3º (o Valor Sujeito a Recolhimento — VSR — é o saldo diário das rubricas Cosif de depósitos à vista, entre outras); art. 4º (a base é a média aritmética dos VSRs diários do período de cálculo de duas semanas, deduzidos R$ 500 milhões); art. 5º (alíquota de 21%); art. 15 (as instituições prestam as informações ao BCB) | Quadro-resumo do BCB atualizado em **24/11/2026**; verificado na fonte primária pelo conselheiro de regulação/Basileia (C3); registado aqui em 09/12/2026 |
| Recursos a prazo | **20%** | Res. BCB 145/2021, art. 5º; remunerados pela Selic | Quadro-resumo do BCB atualizado em **24/11/2026** (idem) |
| Poupança | **20%** | Quadro-resumo do BCB | Quadro-resumo do BCB atualizado em **24/11/2026** (idem) |

Base legal geral: Lei 4.595/1964, art. 10, III (o BCB pode determinar o
recolhimento de até 100% dos depósitos à vista e até 60% de outros
títulos contábeis).

**O ponto que importa para o BankProof:** o VSR é *autodeclarado* pelo
banco e calculado como média de duas semanas — o BCB sabe quanto cada
banco diz que tem em depósitos à vista, em média, mas não tem uma lista
de passivos *comprometida* contra a qual reconciliar esse número. É
essa reconciliação que a prova diária do estoque (§10.29.2) entrega.

### 10.29.2 A prova diária do estoque (M1, multiplicador) — especificação contra o lag atual

**O estado atual (o lag que o Brasil mede).** O BCB publica os
agregados monetários mensalmente, com ~4 semanas de lag: os valores de
out/2026 foram publicados em 27/11/2026 (M1, SGS 27791, R$ 650,7 bi —
verificado em 09/12/2026 20:09 UTC; não existe dado de nov/2026). O
multiplicador publicado K (SGS 7534) é a razão dos *saldos médios
mensais* (M1 média, SGS 27788, sobre base restrita média, SGS 1785) —
não a razão dos saldos de fim de período — e deve ser citado como tal.
O BCB revê os agregados após publicar (o M4 de set/2026 foi revisto em
+R$ 11,5 bi na mesma divulgação). O que o BCB vê hoje, portanto, é o
M1 nacional, mensal, com ~4 semanas de lag, revisto depois de
publicado — e vê o fluxo (Pix/SPI) em tempo real, mas fluxo não é
estoque: ver quanto dinheiro circula não diz quanto cada banco deve aos
seus depositantes num instante.

**O que a prova diária entrega.** Cada banco participante publica um
objeto de prova diário com a classe "depósitos à vista" declarada
separadamente (campo `demand_deposits_total`, com `treeSum` próprio, no
objeto de prova v0.2) — ou seja, os componentes bancários do M1,
comprometidos diariamente por uma raiz de Merkle-sum, reconciliáveis
com o VSR do compulsório. O numerador do multiplicador passa a ser
observável diariamente, por instituição, em vez de mensalmente, em
agregado nacional.

**Ganho quantificado (contra o estado atual):**

| Dimensão | Hoje (dados públicos) | Com a prova diária | Ganho |
|---|---|---|---|
| Lag do estoque | ~28 dias (out/2026 publicado em 27/11/2026) | ≤1 dia (snapshot do dia, publicado no dia seguinte; STALE após 36h, MISSING após 7 dias sem publicação, nos limiares de R4) | ~28× menos lag |
| Frequência do estoque | Mensal (1 observação/mês) | Diária (~30 observações/mês) | ~30× mais observações |
| Granularidade | Agregado nacional | Por banco, por dia | do agregado ao banco |
| Natureza do número | Autodeclarado (VSR) e agregado publicado | Comprometido criptograficamente (`treeSum` da classe) e reconciliável com o VSR declarado | primeira reconciliação independente do compulsório |

**O que o BCB faria com isto que não faz hoje (quatro mudanças
concretas — nenhuma delas "tempo real"; o fluxo é tempo real, o
estoque provado é diário):**

1. **Reconciliar o VSR contra uma lista comprometida.** Hoje o
   compulsório é calculado sobre um VSR autodeclarado; com o
   BankProof, o BCB compara, por banco e por dia, o total de
   depósitos à vista comprometido na árvore com o VSR declarado
   para o compulsório. Uma divergência sistemática entre os dois
   números é um sinal de subdeclaração — seja do compulsório, seja
   do passivo. Não exige nenhuma norma nova: exige apenas que o
   snapshot declare a classe "depósitos à vista" separadamente.
2. **Observar o estoque de moeda escritural diariamente, por
   banco.** A moeda escritural é criada quando o banco empresta: o
   empréstimo credita um depósito à vista e o M1 sobe sem que a
   base monetária suba. Com a prova diária, o BCB vê os depósitos à
   vista por banco, por dia, comprometidos — o denominador do
   multiplicador diariamente, por instituição. Isto não muda a
   alíquota do compulsório (decisão de política monetária) — muda a
   *observação* sobre a qual a decisão é tomada: de um agregado
   mensal revisto a um estoque diário comprometido. É o ganho mais
   valioso desta pauta para o BCB, e também o mais modesto: não é
   um novo instrumento de política monetária, é um novo instrumento
   de *observação*.
3. **Alerta precoce de deterioração, sem esperar o trimestre.**
   Hoje a deterioração aparece no Pilar 3 trimestral ou na
   supervisão contínua (que o mercado não vê). Com o BankProof, um
   FAIL, um BUFFER_BREACH ou um STALE por instituição é visível no
   dia seguinte. O valor não é a novidade do sinal (o supervisor já
   tem os seus sinais) — é a *publicidade* do sinal: o supervisor
   passa a poder apontar para um veredicto público e verificável, em
   vez de agir com base em informação privada que não pode citar.
   **Antecedência de supervisão** (decidida — regra abaixo; o supervisor
   vê um FAIL confirmado antes do mercado, sob janela fixa publicada;
   todos os outros veredictos são simultâneos):

   > **Supervision precedence (D12/D13, decided).**
   > 1. **Default rule: simultaneous publication.** The transparency log is the single publication event. The supervisor (BCB) and the market see each verdict at the same time, through the same log — except the FAIL verdict, under para. 2.
   > 2. **Exception: advance notice for a confirmed FAIL only.** A confirmed FAIL (a final verdict with no pending dispute, including FAILED–Inv. 8 and FAIL following an upheld dispute) is delivered first to the BCB and to the FGC, through a confidential channel, with an advance W — a fixed interval, published per deployment before the first real snapshot, equal for all banks, with no per-bank and no per-snapshot discretion, agreed with the BCB, and subject to: (i) W of at most 12 hours; (ii) W short enough that the snapshot is not STALE when published (36h freshness limit); (iii) W long enough for the supervisory response to exist. PASS, BUFFER_BREACH, INCOMPLETE, STALE, DISPUTED and SUPERSEDED have no advance notice.
   > 3. **Purpose of W.** W is time for the supervisor to execute a pre-agreed standing response protocol (communication, liquidity, FGC readiness) — not time to negotiate the verdict. Any attempt to negotiate or delay the verdict during W is recorded in the log as an event.
   > 4. **Fallback: simultaneity, never blocking.** Agreement on W is sought with the BCB before the first real FAIL. If there is no agreement before the first real FAIL, the FAIL is published simultaneously, under para. 1. In no case does lack of agreement block publication of a FAIL.
   > 5. **Publication at the end of the window.** At the end of W, the FAIL is published immediately, with the dispute context attached — no discretionary delay, no suppression by bank, no negotiated "delayed FAIL". Publication at expiry is automatic, regardless of any supervisor action.
   > 6. **A leak cancels the window.** If the FAIL verdict leaks during W, through any channel — including an observable anticipation of FGC contributions — the public publication is immediate, with the full verdict and the attached context. The window ends at the instant of the leak.
   > 7. **Confidentiality during W.** The verdict in the window is confidential supervisory information: the BCB and the FGC may not trade on it nor disclose it before the public time; a breach is recorded in the log. The FGC receives the verdict as deposit insurer, for operational readiness (creditor-list verification), not as supervisor.
   > 8. **Two times in the log.** The log records the supervisor time and the public time; the 24h observation rule and freshness count from the public time. `bankproof lint` counts as "published" at the public time.
   > 9. **Decided before the first real FAIL.** W and the agreement with the BCB are decided before the first real FAIL, never after. No real FAIL is published before this rule is agreed with the supervisor; if the embargo duration is not agreed before the first real FAIL, the rule falls back to pure simultaneity (para. 4).
   > 10. **Notification.** The BCB and the FGC receive an automatic notification at the instant of publication.

   Decidido por desempate do Conselheiro 3 (regulação) em 2026-12-09; ver tiebreak-D12-D13-decision.md.
4. **O espelho do supervisor como consumidor interno.** A âncora
   primária no Brasil é o espelho do supervisor (BCB/DASFN) com
   recibo assinado, e o ledger público a secundária (R5). Com o BCB
   como consumidor do feed, o espelho deixa de ser uma abstração: é
   o próprio BCB a deter a cópia e a emitir o recibo. Mas o espelho
   do supervisor conta como *observador*, nunca como independente —
   a independência exige um segundo espelho, e a secundária tem de
   existir e ser verificada; sem ela, a primária não basta.

**O que NÃO muda para o BCB:**

- O compulsório continua a ser calculado como a lei manda (média de
  duas semanas, alíquota de 21% à vista — §10.29.1) — o BankProof
  não altera a fórmula, só oferece um número independente para
  reconciliar com ela.
- A carteira de crédito — o outro lado da criação de moeda —
  continua a ser autodeclarada e atestada, não provada. O BankProof
  prova passivos; o empréstimo que criou o depósito é um ativo, e o
  ativo é atestação (Invariante 10). Um banco pode criar moeda
  escritural com um empréstimo fictício e o BankProof não o
  detecta — detecta apenas que o depósito resultante está (ou não
  está) na lista.
- O BankProof não substitui o SCR, o DASFN, o compulsório nem a
  supervisão contínua. A integração é por ingestão a partir do
  DASFN (o tubo que já existe), nunca por um segundo canal de
  reporte que os bancos tenham de alimentar — um banco que reporte
  duas vezes reporta duas verdades diferentes.

**Quatro públicos, uma cadência.** O mesmo objeto de prova diário
serve quatro visões — mercado, BCB, FGC, seguradoras/resseguradoras —
com cadência **diária para todos, nunca tempo real**. O mercado recebe
o objeto completo (exceto dados identificados), com veredicto por
invariante e série histórica com lacunas marcadas; o BCB, mais a visão
supervisionada (totais por instituição reconciliáveis com o VSR,
série diária de depósitos à vista por banco, alertas por instituição);
o FGC, mais a lista de credores comprometida no decreto (a árvore do
snapshot da data do decreto é a lista, sem reconstrução — o ganho
maior e mais mensurável: eliminar os 30–60 dias entre o decreto e o
pagamento) e os totais de instrumentos garantidos por associada; as
seguradoras, **o mesmo feed público do mercado, nenhuma visão
privilegiada** — série diária de veredictos, série de 30 dias,
disputas procedentes, concentração de grupo próprio, dupla base — sem
promessa de redução de capital regulatório (só a SUSEP/IAIS decide) e
sem probabilidades de falência (o BankProof não computa probabilidade
de falência). "M1 diário" só com o qualificativo "do perímetro
coberto": a prova diária cobre os bancos participantes, não o
sistema inteiro.

## 10.30 Oitava volta SGS (dez/2026): nenhum mês novo — oitava coleta seguida idêntica; a data de 28/12 ganha a primeira confirmação secundária (MQL5, 11:30 GMT) e o fuso do "03:30" reconcilia-se

- Última observação continua a ser **01/10/2026** em todas
  as séries de fim de período (27791 M1, 27810 M2, 27813 M3,
  27815 M4, 1788 base restrita, 7534 K), consultadas
  directamente na API SGS em 09/12/2026. Valores de outubro
  **idênticos** aos das rondas 02, 13, 22, 30, 40, 50 e 60 —
  **oitava coleta seguida idêntica**; nenhuma revisão. Fim
  de período, out/2026: base 438.019.276; M1 650.687.929;
  M2 7.910.949.081; M3 14.266.116.876; M4 16.173.898.265;
  K 1,47 (R$ mil, salvo K).
- Médias nos dias úteis do mês mai–out/2026 (27788 M1,
  1785 base, 27786 PMPP, 27787 DV, 1783 circulação,
  1784 reservas) e coeficientes 7530–7534 (C/D/R1/R2/K)
  **sem qualquer revisão**: todos os valores idênticos aos
  registados na ronda 60. Identidades re-verificadas nos
  seis meses — M1 = PMPP + DV e base = circulação +
  reservas — com os mesmos quatro desvios de R$ 1 mil das
  rondas anteriores (jun e ago no M1; ago e out na base) e
  nenhum desvio novo; K = M1 média / base média confere a
  duas casas nos seis meses. Oitava verificação completa
  sem divergência.
- M1 com ajuste sazonal (27841) continua um mês atrás:
  última observação 01/09/2026 (650.724.890).
- Divergência TradingEconomics **inalterada**: M1
  out/2026 653.296.000 − SGS 650.687.929 = **+2.608.071**;
  set/2026 654.222.000 − SGS 651.614.421 = **+2.607.579**;
  M0/M2/M3 do TE coincidem com o SGS (consulta de
  09/12/2026). A página de lista por país continua a
  apresentar set/26 (654.222) como último mês, enquanto as
  páginas específicas do Brasil já apresentam out/26.
- **Data da próxima divulgação (nov/2026): 28/12/2026,
  11:30 GMT (08:30 -03) — primeira confirmação secundária
  da data.** O calendário económico do MQL5 ("Empréstimos
  Bancários (Mensal)", página lida directamente nesta
  ronda; actualização da página 2026-12-05T02:31Z) lista a
  última divulgação em 27 nov. 2026 11:30 GMT e a seguinte
  em **28 dez. 2026 11:30 GMT**. O indicador é a componente
  de crédito do relatório de Estatísticas Monetárias e de
  Crédito — o mesmo relatório que publica os agregados
  M1–M4. A confirmação primária da ronda 50 (página oficial
  do BCB, evento 12/28 - 03:30) mantém-se; a data deixa de
  depender de uma única fonte.
- **Fuso do "03:30" reconciliado (hipótese forte).** O
  rastreio do calendário do BCB pelo motor de busca (4
  dias) mostra, em dezembro, Focus 03:30, Estatísticas
  Fiscais 03:30 e Relatório de Política Monetária 03:00 —
  todos exactamente 8h atrás dos horários conhecidos em
  UTC (Focus 11:30 UTC, Fiscais 11:30 UTC, RPM 11:00 UTC).
  Três entradas independentes com o mesmo deslocamento
  indicam que o calendário do BCB rende os horários no
  fuso do visualizador e que o rastreador está em UTC-8;
  logo "03:30" = 11:30 UTC = 08:30 -03, o que casa com os
  11:30 GMT do MQL5. **Corolário: nenhum horário lido no
  calendário do BCB por via de rastreio deve ser citado
  sem conversão.** A confirmação primária do comportamento
  de renderização continua pendente.
- A tentativa de re-confirmação **ao vivo pelo navegador
  falhou**: a página inicial do calendário do BCB carregou
  e mostrou as categorias ("Monetary and credit"), mas a
  agenda filtrada de estatísticas monetárias ficou vazia,
  apenas com o indicador de carregamento, e após 15 s
  nenhum evento foi exibido. É a terceira via de leitura
  da página do BCB a falhar (ronda 60: `browser.open`
  devolve só o invólucro JavaScript; busca web falhou;
  esta ronda: navegador ao vivo não rende a agenda). A
  data de 28/12 já não depende desta leitura.
- Nota: o excerto de dezembro do rastreio do calendário
  lista eventos em 08, 09, 14, 17, 21 e 30 — **sem entrada
  visível de estatísticas monetárias em 28/12**. O excerto
  pode estar truncado; a ausência regista-se como
  inconclusiva, não como evidência de ausência. O teste
  definitivo é a semana da divulgação: ou os dados de
  novembro aparecem no SGS em 28/12, ou a data estava
  errada.
- Próxima divulgação (nov/2026): **28/12/2026, 11:30 GMT
  (08:30 -03)**; referência dezembro de 2026:
  **28/01/2027** (ronda 50, fonte primária).

## 10.31 Oitava volta MED/SPI (dez/2026): nenhum mês novo — e nenhuma terceira revisão; a série estabiliza após as duas ondas; quarto instantâneo divergente (ouviram.com.br); a consulta sem paginação do Olinda passa a devolver HTTP 500

Oitava volta da fila original, actualizando a ronda 61
(sétima volta). Re-coleta directa na fonte primária
(BCB/Olinda) em 09/12/2026, ~19h40–19h45 -03
(22h40–22h45 UTC).

### 1. Série mensal do MED — 58 meses, zero campos revistos

`EstatisticasFraudesPix`, jan/2022–out/2026, 58 meses,
comparação campo a campo contra o arquivo da ronda 61:
**0 campos diferentes**. Nenhum mês novo (nov/2026 continua
por publicar; divulgação esperada 28/12/2026, ver §10.30) e
**nenhuma terceira revisão** — depois das duas ondas de
09/12 (ronda 51: 141 campos; ronda 61: 186 campos, ambas
todas para baixo), a série estabiliza. Totais jan–out/2026
idênticos aos da ronda 61: **31.665.057 contestados;
2.876.366 aceitas; 28.788.698 rejeitadas; R$
6.488.387.531,41 de valor aceito; R$ 855.104.340,00
devolvidos (integral + parcial); taxa de rejeição 90,92%**;
valor médio por aceita R$ 2.256.

As identidades contabilísticas sobrevivem intactas à
estabilidade: contestados = aceitos + rejeitados com as
mesmas três excepções das rondas 41, 51 e 61 (fev/2026 −1,
abr/2026 −4, mai/2026 −2); a identidade do valor aceito
(devolvido integral + parcial + saldo insuficiente + conta
encerrada + motivos diversos + residual não devolvido) é
exacta ao cêntimo nos 58 meses.

### 2. SPI — série diária sem dia novo e sem revisão; disponibilidade e interrupções idênticas

- `PixLiquidadosAtual`: 2.227 dias, 03/11/2020–08/12/2026,
  **idêntica** à ronda 61 — sem dia novo (09/12 ainda não
  publicado às 19h40 -03; a série diária aparece durante a
  madrugada — a ronda 61, às ~10h37 do mesmo dia, já trazia
  08/12) e **sem nenhuma revisão** nos 2.227 dias. Último
  dia: 08/12/2026, 262.983.149 Pix, R$ 137,37 bi [corrigido na
  ronda 91: o campo `Total` está em R$ mil, ver §10.37.4],
  média R$ 522,36. Dez/2026 parcial (1–8 dez) inalterado:
  2.250.052.852 Pix, R$ 1,04 tri. Nov/2026
  inalterado: 7.278.057.906 Pix, R$ 3,26 tri.
  Recorde diário de 04/12/2026 confirmado:
  330.506.576 Pix, R$ 188,19 bi.
- `PixDisponibilidadeSPI`: 69 meses, fev/2021–out/2026,
  **idêntica**; último dado out/2026, 99,99176%.
- `PixInterrupcaoSPI`: só o evento de 22/08/2026,
  23h44–23h55, 10m55s, mais a linha TOTAL — **idêntica**;
  nenhuma interrupção nova.

### 3. Quarto instantâneo divergente — ouviram.com.br (20/11/2026)

A peça "Como recuperar dinheiro do Pix" (ouviram.com.br,
20 nov. 2026, com citação "Fonte: Banco Central, dados
abertos do Pix, setembro de 2026") traz números de set/2026
que **não se reproduzem contra nenhuma coleta do BCB**
— um quarto instantâneo divergente, a juntar aos três da
ronda 61 (BCB directo, ecarts, Silverguard):

| Campo (set/2026) | ouviram (≤20/11) | Ronda 51 (09/12 ~00h40) | Ronda 61/71 (09/12) |
|---|---|---|---|
| Usuários marcados | 91.137 | 89.890 | 87.621 |
| Chaves marcadas | 93.100 | 91.665 | 89.013 |
| Contestações aceitas | 274.856 | 274.814 | 274.806 |
| Contestações rejeitadas | 3,47 mi (arred.) | 3.472.033 | 3.471.977 |

As marcações descem monotonicamente nos três instantâneos
(91.137 → 89.890 → 87.621) — coerente com as ondas de
revisão para baixo, e sugere que a limpeza de marcações já
estava em curso antes de 09/12, ou que a peça usou uma
coleta ainda anterior. A data exacta da coleta da peça é
**desconhecida** (só a data de publicação, 20/11/2026), por
isso o valor fica registado como instantâneo não verificado,
não como dado do BCB. Em contrapartida, o valor de
set/2026 "R$ 311,6 mi não devolvidos por saldo
insuficiente" **reproduz-se exactamente** contra a coleta
actual (R$ 311.619.620,18) — esse campo não foi revisto em
nenhuma das ondas. Os números exactos do ecarts
(31.665.351 contestados jan–out/2026) continuam 294 acima
da coleta actual, sem alteração desde a ronda 61.

A peça repete ainda, sem novidade: prazo de 80 dias para
contestar; MED 2.0 em funcionamento desde fevereiro de
2026; divulgação do MED obrigatória para os bancos a partir
de 01/02/2027.

### 4. Novidade de método — a consulta sem paginação do Olinda devolve HTTP 500

Nesta ronda, a consulta sem parâmetros à
`EstatisticasFraudesPix` devolveu `{"codigo":500,
"mensagem":"Erro desconhecido"}` (duas tentativas), embora
o serviço responda 200 na raiz e a mesma consulta com
`$top=100` devolva os 58 meses normalmente. As séries do
SPI comportaram-se da mesma forma com `$top`. **Consequência
para as próximas voltas: paginar sempre com `$top`** (100
para as séries mensais, 3000 para a série diária); a
consulta sem paginação passa a ser registada como via
falhada, não como prova de indisponibilidade do serviço. A
causa (limite de tamanho da resposta, regressão do
servidor) não foi estabelecida — o BCB não publica o
motivo.

### 5. Cobertura secundária — mais sindicação, nenhum número novo

A reportagem da Agência O Globo sobre a 4ª edição do
estudo Silverguard "Golpes com Pix" (07/12/2026, já
registada na ronda 61) ganhou nova sindicação em 09/12/2026
(CNT/CONAPE e outros portais de contabilidade), com os
mesmos números (38.997.082 pedidos projectados em 2026;
3.468.282 aceitos; 8,9%; jan–out 31.665.635; recorde de
04/12). Nenhuma edição nova do estudo, nenhum número novo.
A menção "novas regras previstas para março de 2027" é
coerente com o prazo de adaptação de 01/03/2027 já
registado (IN BCB 766 / Res. BCB 587).

### Valores verificados nesta ronda

| Série | Última observação | Estado vs ronda 61 |
|---|---|---|
| MED mensal (`EstatisticasFraudesPix`) | out/2026; 58 meses | 0 campos revistos; totais idênticos |
| SPI diário (`PixLiquidadosAtual`) | 08/12/2026; 2.227 dias | sem dia novo; 0 revisões |
| SPI disponibilidade | out/2026, 99,99176%; 69 meses | idêntica |
| SPI interrupções | só 22/08/2026, 10m55s | idêntica |

### Leituras para o projecto (não são factos do BCB)

- As duas ondas de revisão em 09/12 seguidas de
  estabilidade nesta ronda fecham o padrão **ondas, não
  gota a gota** — e acrescentam-lhe o corolário: depois da
  onda, a série fica quieta. Um painel que re-busca a série
  inteira a cada coleta absorve as ondas; um painel que só
  acrescenta o mês novo acumula erro silencioso — e isso
  vale também para o dia novo da série diária, que já foi
  revisto duas vezes em dois dias seguidos de coleta
  (rondas 41 e 61).
- O quarto instantâneo divergente (ouviram) reforça a regra
  fixada na ronda 61: **a data da coleta é metadado
  obrigatório de qualquer número exacto do MED citado no
  projecto** — e, a partir desta ronda, a regra estende-se
  às marcações de fraude, que são o campo mais revisto da
  série (três instantâneos, três valores, todos a descer).
- A falha da consulta sem paginação é um lembrete de que a
  infra-estrutura de dados abertos do BCB também muda sem
  aviso: a re-coleta periódica valida o método, não só os
  dados.

### O que continua não verificado

- Dados de **nov/2026** do MED e da disponibilidade do SPI:
  aguardar a divulgação do fim de dezembro de 2026 (nota de
  imprensa esperada **28/12/2026**, ver §10.30).
- Motivo das revisões da série mensal (o BCB não publica o
  motivo; "limpeza de marcações" continua a ser inferência).
- Causa do HTTP 500 na consulta sem paginação do Olinda.
- Textos primários por ler: Res. BCB 587, Res. BCB 597,
  IN BCB 746, IN BCB 766, Res. BCB 501/2025, Res. BCB
  546/2026, Res. BCB 559/2026; norma de origem do
  compromisso de divulgação trimestral por participante
  recebedor.
- Causa do evento de indisponibilidade do SPI de outubro de
  2025 (~25 min).
- O desenho do indicador de probabilidade de fraude (2027).

### Referências desta secção

- Banco Central do Brasil (2026), *Estatísticas de Fraudes
  no Pix* (Olinda, `EstatisticasFraudesPix`), re-coleta
  directa em 09/12/2026 ~19h40 -03; arquivo bruto e hashes
  SHA-256 no log da ronda
  (`docs/research/2026-12-09-round-71.md`).
- Banco Central do Brasil (2026), *SPI — dados abertos*
  (Olinda, `PixLiquidadosAtual`, `PixDisponibilidadeSPI`,
  `PixInterrupcaoSPI`), re-coleta directa em 09/12/2026
  ~19h40 -03; arquivos brutos no log da ronda.
- Ouviram (20 nov. 2026), "Como recuperar dinheiro do Pix",
  ouviram.com.br/servicos/como-recuperar-dinheiro-do-pix
  (instantâneo de set/2026 não reproduzido; ver §3 acima).
- CNT/CONAPE (09 dez. 2026), "Contestação de Pix após golpe
  cresce; veja como fazer o pedido de devolução"
  (sindicação da reportagem da Agência O Globo de 07/12/2026
  sobre a 4ª edição do estudo Silverguard "Golpes com Pix";
  sem números novos).
- ecarts.com.br (05/12/2026), "Devolução do Pix Dobra em
  2026, Mas 91% dos Pedidos São Negados" (números exactos
  continuam 294 acima da coleta actual; sem alteração).

## 10.32 Oitava volta Drex (dez/2026): a página oficial segue imóvel pela quarta leitura seguida; o substitutivo do PL 4.212/2025 ganha o seu conteúdo; a data da aprovação na CDE fica contestada; o piloto DLT da CVM ganha prazo (60+30 dias) e a lista completa dos 11 proponentes

**Resultado em resumo:** a página oficial do Piloto Drex foi
re-verificada ao vivo nesta ronda (09/12/2026, 20h37–20h38 -03)
e está **imóvel desde a leitura de 08/12/2026, 15h37** — a
**quarta leitura seguida sem qualquer alteração** de texto,
contagem ou estrutura (rondas 42, 52, 62 e 72). A ronda vale por
cinco pontos: **(1)** a data de cabeçalho de 19/11/2026
atribuída à página pelo JornalBits **não se confirma pela
segunda vez** (rondas 62 e 72); **(2)** uma testemunha
independente, o Investidor10 (consulta de 20/11/2026),
confirma o estado da página entre as rondas 42 e 52 — fases
encerradas, relatório da fase 2 "em construção"; **(3)** o
**PL 4.212/2025** ganha o conteúdo do seu substitutivo
(relator Lafayette de Andrada), até agora ausente da
documentação — mas a **data da aprovação na CDE fica
contestada** (10/06 vs 12/06, com o próprio texto do
Cointelegraph a dizer "terça, 10" quando 10/06/2026 foi uma
quarta-feira); **(4)** o piloto DLT da CVM ganha o seu prazo
(**60 dias, prorrogáveis por 30**, contados do fim do prazo
de propostas) e a **lista completa dos 11 proponentes**,
incluindo um nome novo ("Real Price e Registro de Imóveis do
Brasil"); **(5)** a **Resolução BCB 584/2026** — a trava de
24h nas transferências de criptoactivos, objecto do PDL de
Zanatta já registado na ronda 32 — ganha os seus factos
(datas, limiar de US$ 10 mil, vigência em 01/01/2027), como
adjacência legislativa. Nenhum documento novo criado; nada
enviado ao GitHub (conforme as regras do round).

### 1. Página oficial do Piloto Drex — leitura ao vivo, 09/12/2026, 20h37–20h38 -03

- Tarefa do navegador
  `browser-task:cd282303-8363-5a2e-83cf-14226703fb0b`
  (20h37–20h38 -03, medido pelo runtime). Primeira carga com
  erro do navegador e página em branco; **um único
  recarregamento** renderizou o corpo por completo — o mesmo
  comportamento de carregamento da ronda 62. Sem login, sem
  alteração, sem banner de cookies.
- Fases 1 e 2 **"Encerrada"**; relatório da fase 2 **"em
  construção" sem link** (relatório da fase 1 com link);
  sem "gravame", "gravames", "2026", "2025", "lançamento",
  "segundo semestre", "setembro", "2027" ou "Fase 3";
  "novembro" só em "Inscrições para a segunda fase do Piloto
  Drex estão abertas até 29 de novembro"; únicos anos no texto
  visível: 2023 e 2024 (a leitura desta ronda regista também
  "06/03/2023", título do vídeo da colectiva no YouTube).
- **"Notas à imprensa" com 2 itens visíveis** (4 elementos de
  ligação, 2 sem texto, repetindo o endereço da 1ª nota) —
  idêntico às rondas 52 e 62, confirmando a resolução da
  divergência de contagem da ronda 62; **"Notícias" com 4
  itens**, todos com texto, idênticos.
- **13 temas e 16 consórcios**, sem alteração; temas 8 e 9
  seleccionados pela CVM com o BC; CEG com 10 titulares e 5
  alternos.
- **Data no cabeçalho: nenhuma** — sem "Publicado em",
  "Atualizado em", "19 de novembro" nem "19 November 2026" em
  parte visível nenhuma. A afirmação do JornalBits (leitura
  de 22/11/2026) **não se confirma pela segunda vez**.
- **Sem aviso sobre golpes:** buscas por "golpe", "falso",
  "fraude", "alerta", "venda" e "cuidado" sem nenhuma
  ocorrência no texto visível.
- Limite da verificação: a leitura cobre o texto visível após
  expandir as secções da Fase 2; as secções recolhidas da
  Fase 1 não foram expandidas e os links externos não foram
  abertos.

### 2. Testemunha independente do estado da página: Investidor10 (consulta de 20/11/2026)

- O Investidor10 ("O que é Drex, como funciona e qual o
  impacto nos investimentos?") regista, com data de consulta
  explícita — **20 de novembro de 2026** — que "a página
  oficial do Banco Central apresentava as duas fases do piloto
  como encerradas e o relatório da segunda fase como 'em
  construção'". É a **primeira confirmação independente, com
  data, do estado da página entre as rondas 42 e 52** (a
  ronda 42 leu a página em 08/12; a ronda 52 em 09/12,
  01h37) — e é coerente com as quatro leituras ao vivo
  registadas.
- O mesmo artigo regista que o Acórdão 288/2026 do TCU
  relaciona a suspensão momentânea do desenvolvimento, em
  novembro de 2025, com as dificuldades de conciliar
  descentralização e privacidade — coerente com o §10.25.
- Não há data oficial confirmada para disponibilização ao
  público nas fontes consultadas em 20/11/2026.

### 3. Legislativo: PL 4.212/2025 — o conteúdo do substitutivo; a data da aprovação na CDE fica contestada

- **Conteúdo do substitutivo (novo nesta documentação).**
  O texto aprovado na CDE é o substitutivo do relator,
  deputado **Lafayette de Andrada (PL-MG)** — o mesmo nome
  já registado na §10.16; o conteúdo, até agora ausente,
  é o seguinte (Cointelegraph Brasil, 10/06/2026;
  Crypto Adventure, 15/06/2026, via Coinstats — fontes
  secundárias convergentes):
  - **Retirada da exigência de aprovação legislativa
    específica para cada etapa** da implementação da moeda
    digital; em seu lugar, o desenvolvimento e a
    implementação seguem **directrizes de transparência
    institucional, divulgação de informações à sociedade,
    estímulo à participação social e adopção de boas
    práticas de segurança cibernética e protecção da
    informação**, com prestação de contas e auditorias
    independentes sobre a infra-estrutura tecnológica.
  - **Preservação da liberdade de escolha dos meios de
    pagamento**, incluindo o papel-moeda; **coexistência**
    entre dinheiro físico e moeda digital; a moeda digital
    oficial **não pode substituir o dinheiro físico de
    forma obrigatória** nem ser imposta como meio único.
  - **Proibição do uso de instrumentos financeiros para
    discriminação** de natureza política, ideológica,
    religiosa ou de opinião, e impedimento de restrições ao
    uso de meios de pagamento legalmente permitidos.
  - **Acesso a dados financeiros individualizados só
    mediante autorização judicial**, excepto nos casos
    previstos em lei para investigação de crimes
    financeiros; tratamento de dados sob a LGPD.
  - **Medidas contra a exclusão financeira**: o Poder
    Público deve garantir alternativas acessíveis a quem não
    tem acesso a recursos digitais.
  - O projecto segue para a CFT e depois para a CCJC; ainda
    precisa de aprovação nas duas Casas antes de virar lei.
  - Nota de método: o título do Cointelegraph ("Comissão da
    Câmara aprova criação do DREX") **exagera** — o projecto
    não cria o Drex; estabelece directrizes para moedas
    digitais oficiais. Citar o conteúdo, não o título.
- **Data da aprovação na CDE — contestada (item em aberto
  novo).** A documentação regista desde a ronda 24
  "aprovado na CDE em 10/06/2026", citando o Cointelegraph
  Brasil (10/06/2026). Três elementos agora em tensão:
  - o Cointelegraph (publicado em 10/06/2026) diz que a
    aprovação foi "nesta terça, 10" — mas **10/06/2026 foi
    uma quarta-feira** (09/06 foi a terça-feira);
  - o gncrypto (15/06/2026, via Coinstats) data a aprovação
    em **12/06/2026** ("On June 12, 2026 the Economic
    Development Committee ... approved");
  - o Contabeis (10/06/2026) não data o voto no trecho lido.
  - **Não se altera a data registada nesta ronda**: 10/06 é,
    com segurança, a data de publicação do Cointelegraph, e
    pode ser a data do voto, do dia 09/06 ou do dia 12/06.
    A data exacta do voto só se resolve com a ficha oficial
    — a API da Câmara segue indisponível (ver §4).

### 4. PL 3.341/2024 — o texto original (7 artigos) e o trecho suprimido; sem movimentação nova

- **Texto original (novo nesta documentação).** O PL
  3.341/2024, de autoria da deputada Júlia Zanatta (PL-SC),
  tem **sete artigos**; os parágrafos únicos dos arts. 3º e
  4º previam, em caso de emissão de CBDC, que esta "não terá
  curso forçado a nenhum operador do Sistema Financeiro
  Nacional ou consumidor final, que terão a liberdade de
  escolha sobre os meios de pagamento" e que "o BC não deverá
  ter acesso a transações, saldos, balanços e demais
  informações de contas privadas, exceto conforme a legislação
  vigente aplicável às transações em moeda convencional"
  (Cointelegraph, via TradingView, out/2024 — texto de
  apresentação do projecto, ~798 dias antes desta ronda).
  O segundo trecho — o limite ao acesso do BCB a dados de
  transacções — é **o trecho que o substitutivo aprovado na
  CDE suprimiu**, conforme o Jusdocs (29/06/2026) registado
  na ronda 62. A supressão fica agora documentada nos dois
  lados: o texto original e a sua remoção.
- **Sem movimentação nova.** A situação por fontes
  secundárias continua: aprovado na CDE em 2026 (relatora
  Bia Kicis, parecer 21/05/2026), pendente CFT e CCJC. A
  citação da própria autora (DoTheySupportIt, 06/04/2026) e
  o artigo do Coinstats (27/05/2026) são reciclagem das
  rondas 52 e 62.
- **Ficha oficial continua por ler — API da Câmara
  indisponível pela sexta vez** (`dadosabertos.camara.leg.br`,
  `destination_unavailable`; rondas 24, 32, 42, 52, 62 e 72).
  Uma busca pela ficha no sítio da Câmara também não devolveu
  a ficha oficial — só cobertura jornalística. **Não citar a
  situação do PL 3.341/2024 como facto até haver leitura da
  ficha oficial** (regra mantida desde a ronda 24).
- **PEC sem número (item em aberto mantido).** O documento
  localizado no Scribd (CD243829156600, Sala das Sessões,
  03/11/2024) traz literalmente "Proposta de Emenda à
  Constituição nº ...., de 2024" — o número está em branco no
  próprio documento. O texto propõe acrescentar os §§ 4º e 5º
  ao art. 164 da CF: criação, emissão e circulação de qualquer
  CBDC requerem aprovação por maioria qualificada nas duas
  Casas; a extinção do papel-moeda é vedada salvo se aprovada
  por dois terços dos membros de cada Casa.

### 5. Piloto DLT da CVM — prazo (60+30 dias) e lista completa dos 11 proponentes

- **Prazo (novo).** A Resolução CVM nº 249/2026 estabelece
  um **período de testes de 60 dias, prorrogável por até 30
  dias** (Cripto.press, citando Livecoins, 05/12/2026;
  BitNotícias; Letsmoney). O Letsmoney precisa que o prazo
  conta **do fim do prazo para propostas** — as 11 propostas
  foram recebidas em **06/11/2026**. Não se calcula aqui uma
  data de fim: a contagem exacta (dias corridos ou úteis, e
  a data de início formal) não está numa fonte primária.
- **Lista completa dos 11 proponentes (nova).** BitNotícias
  (06/12/2026) lista: ABBC; ABCripto; ABFintechs; ABToken
  multichain; ABToken em Stellar; ANBIMA; B3; BEE4 e Núclea;
  CSD; Liqi; **Real Price e Registro de Imóveis do
  Brasil**. O último nome não aparecia nas listas das rondas
  52 e 62. Os experimentos podem envolver acções, debêntures,
  certificados de recebíveis e cotas de fundos.
- **Admissão da ABToken: sem comunicado primário.** A
  admissão continua delimitada a início de dezembro de 2026:
  Portal do Bitcoin, 04/12/2026; Livecoins, 05/12/2026
  (citado pela Cripto.press); Jornal Bitcoin, 05/12/2026,
  19h15 (versão em inglês, resumo por IA do Livecoins). A
  Brasil Inovador e a Infodev repetem a admissão sem data
  exacta. **Nenhum comunicado da CVM ou da ABToken com a
  data exacta da decisão foi localizado** — o aviso do Mundo
  das Fintechs ("não localizamos comunicado da CVM ou da
  ABToken com a data exata da decisão") mantém-se válido.
- O piloto é experimental: sem investidores reais, sem valores
  mobiliários efectivamente emitidos, sem movimentação de
  dinheiro real; relatórios quinzenais à CVM; ao fim, as
  entidades apresentam relatórios com resultados, riscos,
  limitações e sugestões regulatórias.

### 6. Adjacência legislativa: Resolução BCB 584/2026 — a trava de 24h (factos novos; não é Drex)

- A **Resolução BCB nº 584/2026** — objecto do projecto de
  decreto legislativo de Zanatta registado em 08/08/2026
  (ronda 32, §10.19) — ganha os seus factos nesta ronda,
  por fontes secundárias convergentes (Vella Pugliese Buosi
  Guidoni, 11/09/2026; Jus.com.br; Blue Consult; BitRss):
  aprovada pela Directoria Colegiada do BCB em **06/08/2026**,
  publicada em **07/08/2026**, com **vigência a partir de
  01/01/2027**; altera a Resolução BCB nº 142/2021 e estende
  às prestadoras de serviços de activos virtuais (PSAVs) os
  procedimentos de prevenção a fraudes; cria a **retenção
  cautelar de até 24 horas** — contadas do recebimento dos
  recursos na carteira, não da ordem de transferência — para
  transferências de activos virtuais **acima de US$ 10 mil**
  (por operação ou no somatório diário por cliente)
  destinadas a entidades no exterior ou a carteiras de
  autocustódia; a retenção também pode aplicar-se abaixo de
  US$ 10 mil quando as políticas internas de risco o
  indicarem; a liberação antecipada é possível, com decisão
  fundamentada e documentada; o BCB pode impor prazos maiores
  e limiares menores a instituições que descumprirem as
  regras. Assinada pelo director de Regulação, **Gilneu
  Francisco Astolfi Vivan**.
- Relevância para o projecto (leitura, não facto novo): o BCB
  regula activos virtuais por resolução própria — com base na
  competência da Lei nº 14.478/2022 — enquanto o Drex segue
  sem entrega e sem comunicado; e a mesma frente parlamentar
  que trava o Drex no Congresso (PL 3.341/2024, PL
  4.212/2025) tenta sustar a resolução por PDL. A vigência
  em 01/01/2027 está a três semanas desta ronda.
- O PDL de Zanatta (08/08/2026) ganha uma **segunda
  testemunha da data**: o DoTheySupportIt regista "Sponsored
  a bill on Aug 8, 2026" com a mesma ementa. O número do PDL
  segue por identificar.

### 7. Fontes com previsão caducada; TCU — 7ª busca sem registo

- **BrasilBitcoin actualizada em 09/12/2026, 13h01 UTC**
  ("Tokenização de ativos: o que é, como funciona e o caso do
  Drex", publicada em 23/11/2026): a actualização trata da
  Cboe/Ondo e da SEC — **nada de novo sobre o Drex**; a
  secção Drex continua a dizer "primeira entrega prevista
  para 2026", uma previsão agora caducada que o texto não
  corrige. Regista-se como fonte que mantém a previsão
  caducada sem a actualizar.
- **TCU — sétima busca sem registo público do primeiro
  relatório semestral do BCB** (Acórdão 288/2026-Plenário;
  rondas 15, 24, 32, 42, 52, 62 e 72). A ficha-síntese do
  TCU (`portal.tcu.gov.br`) confirma a determinação de
  relatórios semestrais e a entrega de cópias dos relatórios
  de cada fase do Piloto RD; nenhum envio registado em fonte
  pública.
- **Verificado e não usado como facto:** o
  financasatualidade.com.br afirma que a "PLP 80/2023
  autorizou o Banco Central a criar e regular o Drex" e que
  a "PEC 65/2023 abriu espaço legal para contratos
  inteligentes" — fonte única e fraca, sem confirmação; não
  se cita. Tecflow (19/08/2025), profrodrigovic, topinvest e
  better2better — reciclagem de factos já registados.

## Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Página oficial do Piloto Drex (ao vivo, 09/12/2026 20h37–20h38) | Fases 1 e 2 "Encerrada"; relatório fase 2 "em construção" sem link; sem "gravame", "2026", "2025", "lançamento", "segundo semestre", "setembro", "2027" ou "Fase 3"; "Notas à imprensa" com 2 itens visíveis (4 elementos de ligação, 2 sem texto); "Notícias" com 4 itens; 13 temas, 16 consórcios; sem data de publicação/atualização em parte visível nenhuma; sem aviso sobre golpes | BCB, lida diretamente (tarefa `browser-task:cd282303-8363-5a2e-83cf-14226703fb0b`) |
| Data de cabeçalho de 19/11/2026 (JornalBits) | **Não confirmada pela 2ª vez** — a página não exibe data nenhuma nesta leitura | JornalBits (22/11/2026) vs BCB (leitura ao vivo, 09/12/2026) |
| Estado da página em 20/11/2026 | Fases encerradas; relatório da fase 2 "em construção"; sem data oficial de lançamento | Investidor10 (consulta de 20/11/2026) |
| PL 4.212/2025 — substitutivo | Retira a exigência de aprovação legislativa específica por etapa; transparência, prestação de contas e auditorias independentes; coexistência com o papel-moeda; proibição de discriminação (política, ideológica, religiosa, de opinião); acesso a dados individualizados só com autorização judicial; medidas contra a exclusão financeira | Cointelegraph Brasil (10/06/2026); Crypto Adventure (15/06/2026, via Coinstats) |
| PL 4.212/2025 — data da aprovação na CDE | **Contestada**: 10/06 (Cointelegraph, publicado em 10/06, diz "terça, 10" — mas 10/06/2026 foi quarta-feira, 09/06 a terça) vs 12/06 (gncrypto); data exacta por resolver com a ficha oficial | Cointelegraph Brasil (10/06/2026); gncrypto (15/06/2026, via Coinstats) |
| PL 3.341/2024 — texto original | 7 artigos; §§ dos arts. 3º e 4º vedavam curso forçado da CBDC e o acesso do BCB a transacções/saldos salvo lei aplicável — o segundo trecho é o suprimido na CDE (Jusdocs, 29/06/2026) | Cointelegraph (out/2024, via TradingView) |
| PL 3.341/2024 — ficha oficial | API da Câmara indisponível (6ª falha) | `dadosabertos.camara.leg.br` (`destination_unavailable`) |
| CVM Piloto DLT — prazo | **60 dias, prorrogáveis por 30** (Res. CVM 249/2026), contados do fim do prazo de propostas (11 propostas recebidas em 06/11/2026); data de fim não calculada sem fonte primária | Cripto.press (Livecoins, 05/12/2026); BitNotícias; Letsmoney |
| CVM Piloto DLT — 11 proponentes | ABBC; ABCripto; ABFintechs; ABToken multichain; ABToken em Stellar; ANBIMA; B3; BEE4 e Núclea; CSD; Liqi; Real Price e Registro de Imóveis do Brasil (último nome novo) | BitNotícias (06/12/2026) |
| CVM Piloto DLT — admissão ABToken | Início de dezembro de 2026 (Portal do Bitcoin 04/12; Livecoins 05/12; Jornal Bitcoin 05/12, 19h15); sem comunicado primário da CVM ou da ABToken com a data exacta | Portal do Bitcoin; Livecoins; Jornal Bitcoin; Brasil Inovador; Infodev |
| CVM Piloto DLT — admissão ABcripto (adenda, verificação suplementar 09/12/2026 ~21h -03) | Ethereum, XRP Ledger, Solana; gestora ABcripto; execução VERT, Atlas, BRL1; CVM com acesso de leitura directo às redes + relatórios periódicos; admissão poucos dias depois da ABToken; data do encontro com a presidente da ABcripto ambígua ("sexta-feira (6)" — 06/12 foi domingo; provável 04/12) | TechCripto; Symplexia; Livecoins (via criptonoticias) |
| Resolução BCB 584/2026 (adjacência) | Aprovada 06/08/2026, publicada 07/08/2026, vigência 01/01/2027; altera a Res. BCB 142/2021; retenção cautelar até 24h (do recebimento dos recursos) para transferências de activos virtuais > US$ 10 mil para exterior ou autocustódia; assinada por Gilneu Francisco Astolfi Vivan | VPBG (11/09/2026); Jus.com.br; Blue Consult; BitRss |
| PDL contra a Res. BCB 584 | Registado em 08/08/2026; segunda testemunha da data (DoTheySupportIt); número do PDL por identificar | DoTheySupportIt (08/08/2026); ronda 32 |
| TCU Acórdão 288/2026 | 7ª busca sem registo público do primeiro relatório semestral do BCB | TCU, ficha-síntese; buscas |
| BrasilBitcoin (09/12/2026, 13h01 UTC) | Actualização sobre Cboe/Ondo e SEC; secção Drex sem novidade, mantém "primeira entrega prevista para 2026" (previsão caducada) | BrasilBitcoin (publicada 23/11/2026; actualizada 09/12/2026) |
| Não usado como facto | "PLP 80/2023 autorizou o Drex" e "PEC 65/2023 abriu espaço para contratos inteligentes" (fonte única, fraca); datas de 2027/2028 para o Drex (SoftPog, fonte única); R$ 10 bi/ano e "50×" (Inovativos, fonte única, opinião) | financasatualidade.com.br; SoftPog; Inovativos |

Não verificado nesta ronda: a ficha oficial do PL 3.341/2024
(API da Câmara indisponível, 6ª falha); a data exacta do voto
da CDE no PL 4.212/2025 (10/06 vs 12/06 vs 09/06); o número
da PEC; o número do PDL contra a Resolução BCB 584/2026; o
envio do primeiro relatório semestral do BCB ao TCU; a data
exacta da admissão das redes da ABToken (sem comunicado da
CVM com a data; a admissão delimita-se agora a início de
dezembro de 2026); o início exacto dos testes do piloto DLT
da CVM; o texto primário da IN BCB 766 no DOU; R$ 10 bi/ano
e "50×" (Inovativos): fonte única, opinião; as datas de
2027/2028 para o Drex (SoftPog, fonte única); a data de
cabeçalho da página oficial (o JornalBits afirma 19/11/2026;
as leituras ao vivo de 09/12, 11h37 e 20h37, não encontram
data nenhuma); a existência de um alerta oficial sobre o
golpe do falso "Drex" (nenhum localizado até 09/12/2026).

### Adenda — segunda admissão no piloto DLT da CVM: ABcripto (verificação suplementar, 09/12/2026, ~21h -03)

- A CVM admitiu também as redes de teste indicadas pela
  **ABcripto** (Associação Brasileira de Criptoeconomia) no
  Programa Piloto DLT — **Ethereum, XRP Ledger e Solana** —
  com a ABcripto como gestora das redes e execução por
  **VERT, Atlas e BRL1** (uma empresa por rede); os testes
  cobrem emissão, negociação e liquidação experimentais de
  valores mobiliários tokenizados, e a CVM terá **acesso de
  leitura directo às redes** para acompanhar cada operação,
  além de relatórios periódicos da associação. A admissão
  ocorreu poucos dias depois da admissão das redes da ABToken
  (início de dezembro de 2026). (TechCripto; Symplexia;
  Livecoins via criptonoticias — fontes secundárias
  convergentes; sem comunicado primário da CVM localizado
  nesta verificação.)
- A escolha de três infra-estruturas distintas — com
  arquitecturas e mecanismos de consenso diferentes — visa
  gerar evidências comparáveis para subsidiar uma
  regulamentação que não dependa de uma blockchain
  específica. A proposta de acesso directo do regulador às
  redes foi apresentada pela presidente da ABcripto, Julia
  Rosin, num encontro citado como "sexta-feira (6)" pelo
  TechCripto — **ambiguidade registada**: 06/12/2026 foi um
  domingo; a sexta-feira da mesma semana foi 04/12/2026, a
  data provável do encontro. Não se cita a data do encontro
  como facto até confirmação.
- Com duas gestoras admitidas (ABToken e ABcripto), o piloto
  DLT passa a cobrir cinco redes de teste (multichain e
  Stellar pela ABToken; Ethereum, XRP Ledger e Solana pela
  ABcripto) — o contraste institucional com o Drex aperta-se
  mais um grau: enquanto o piloto da CVM acumula admissões
  datadas, o Drex soma a quarta leitura seguida sem alteração.

## Leituras para o projecto (não são factos novos, são interpretação)

- A página oficial é agora um alvo imóvel em texto, contagem e
  estrutura há **quatro leituras seguidas** — mas continua a
  ser um alvo móvel em **metadados e em comportamento de
  carregamento**: a data de cabeçalho que o JornalBits diz ter
  visto em 22/11 não está lá em nenhuma das duas leituras de
  09/12, e a primeira carga falhou nas rondas 62 e 72. Uma
  prova que cite a página oficial tem de registar, para cada
  leitura, texto, contagens, data (ou a sua ausência) e
  comportamento de carregamento.
- A testemunha do Investidor10 fecha um vão de verificação: o
  estado "fases encerradas, relatório em construção" está
  agora atestado por uma fonte independente com data
  (20/11/2026), entre as rondas 42 e 52. É o modelo de
  corroboração que falta para os outros factos de página
  única — por exemplo, a data de cabeçalho de 19/11, que
  continua com uma só testemunha (o JornalBits) contra duas
  leituras ao vivo negativas.
- O substitutivo do PL 4.212/2025 muda o objecto de prova no
  legislativo: o Congresso não está a criar o Drex nem a
  exigir aprovação por etapa — está a desenhar **guardrails**
  (transparência, coexistência com o numerário, não
  discriminação, acesso a dados só por ordem judicial). A
  prova de solvência tem de se situar nesse quadro: um Drex
  futuro, se existir, nasce com limites legais à vigilância —
  e o trecho que limitava o acesso do BCB a dados foi
  suprimido no PL 3.341/2024 mas reaparece, noutra forma, no
  PL 4.212/2025 (acesso só por ordem judicial). A data do
  voto contestada (09, 10 ou 12/06) é um lembrete de que
  **datas de publicação não são datas de voto** — a
  documentação deve distinguir as duas até à leitura da ficha
  oficial.
- O contraste institucional aperta-se a favor da CVM: o piloto
  DLT tem norma, admissão, prazo de 60+30 dias, lista de
  proponentes e relatórios quinzenais; o Drex tem silêncio e
  uma página imóvel. A Resolução BCB 584/2026 mostra o
  terceiro vértice: o BCB regula activos virtuais por
  resolução, depressa e sem o Congresso — e o Congresso
  responde com um PDL. Três velocidades regulatórias no
  mesmo mês de agosto de 2026.

### Referências desta secção

- Banco Central do Brasil (2026), *Piloto Drex* —
  `bcb.gov.br/estabilidadefinanceira/piloto-drex` — lida
  directamente pelo navegador em 09/12/2026, 20h37–20h38 -03
  (tarefa `browser-task:cd282303-8363-5a2e-83cf-14226703fb0b`).
- Investidor10 (2026), "O que é Drex, como funciona e qual o
  impacto nos investimentos?" — consulta de 20/11/2026
  registada no artigo.
- Cointelegraph Brasil (10 jun. 2026), "Comissão da Câmara
  aprova criação do DREX, o Real Digital do Banco Central do
  Brasil" (título exagera; conteúdo: directrizes do PL
  4.212/2025).
- Crypto Adventure (15 jun. 2026), "Brazil Committee Advances
  Bill To Limit CBDC Powers And Protect Cash" (via Coinstats).
- gncrypto.news (15 jun. 2026), "Brazil Bill Limits Drex CBDC,
  Protects Cash and Bans Surveillance" (via Coinstats; data
  do voto: 12/06/2026 — em tensão com o Cointelegraph).
- Contabeis (10 jun. 2026), "Moeda digital oficial: PL aprova
  regras para privacidade e liberdade".
- Cointelegraph (out. 2024, via TradingView), "Deputada
  bolsonarista diz que o Drex representa 'controle estatal' e
  apresenta projeto para frear o real digital" (texto original
  do PL 3.341/2024, 7 artigos).
- Cripto.press (2026), "ABToken entra no piloto DLT da CVM
  para testar liquidação de ativos tokenizados" (fonte:
  Livecoins, 05/12/2026).
- BitNotícias (06 dez. 2026), "CVM admite redes de teste da
  ABToken para testar liquidação de ativos tokenizados e
  operações confidenciais".
- Letsmoney (2026), "Redes da ABToken entram no piloto de
  tokenização da CVM".
- Jornal Bitcoin (05 dez. 2026, 19h15), "CVM admits ABToken
  test networks into DLT Pilot Program" (resumo por IA do
  Livecoins).
- Brasil Inovador (2026), "ABToken entra no Programa Piloto
  DLT da CVM com testes para liquidação no mercado de
  capitais".
- Mundo das Fintechs (2026), "CVM admite redes de teste da
  ABToken e piloto de tokenização vai à execução".
- Infodev (2026), "CVM autoriza redes de teste da ABToken no
  Programa Piloto DLT".
- Vella Pugliese Buosi Guidoni (11 set. 2026), "BACEN expands
  fraud prevention rules and introduces a precautionary hold
  for virtual asset transfers" (Resolução BCB 584/2026).
- Jus.com.br (2026), "Retenção cautelar de 24 horas em
  transferências de criptoativos: o que muda com a Resolução
  BCB nº 584/2026".
- Blue Consult (2026), "Resolução BCB 584: a trava de 24h nas
  transferências cripto".
- BitRss (2026), "BC obriga corretoras a bloquear por 24h o
  envio de criptomoedas para exterior e autocustódia".
- DoTheySupportIt (2026), página de Júlia Zanatta (PDL contra
  a Resolução BCB 584, 08/08/2026; PL 3341/2024, 06/04/2026).
- Brasil Bitcoin (publicada 23 nov. 2026; actualizada 09 dez.
  2026, 13h01 UTC), "Tokenização de ativos: o que é, como
  funciona e o caso do Drex".
- Tribunal de Contas da União (2026), Acórdão 288/2026-TCU-
  Plenário — ficha-síntese (`portal.tcu.gov.br`).
- TechCripto (2026), "CVM admite Ethereum, Solana e XRP Ledger
  no piloto de tokenização com ABcripto" (adenda — redes da
  ABcripto; execução VERT, Atlas e BRL1; acesso de leitura
  directo da CVM).
- Symplexia Labs (2026), "CVM admite redes da ABcripto em
  piloto de tokenização com Ethereum, XRP Ledger e Solana"
  (adenda; Resolução CVM 249 publicada em 14/10/2026).
- Livecoins, via criptonoticias.com.br (2026), "XRP Ledger testa
  algoritmos quânticos com sucesso e CVM admite rede em piloto"
  (adenda; confirmação da admissão ABcripto).
- Log da ronda: `docs/research/2026-12-09-round-72.md`.

## 10.33 Nona volta SGS (dez/2026): nenhum mês novo nos agregados — nona coleta seguida idêntica; mas o BCB divulgou a poupança de novembro (prévia de um componente do M2) e as séries diárias da poupança param em 13/11

Nona volta da fila original, actualizando a ronda 70 (oitava
volta). Re-coleta directa na fonte primária (API SGS) em
10/12/2026, ~07:40 UTC.

- Última observação continua a ser **01/10/2026** em todas
  as séries de fim de período (27791 M1, 27810 M2, 27813 M3,
  27815 M4, 1788 base restrita, 7534 K), consultadas
  directamente na API SGS em 10/12/2026. Valores de outubro
  **idênticos** aos das rondas 02, 13, 22, 30, 40, 50, 60 e
  70 — **nona coleta seguida idêntica**; nenhuma revisão. Fim
  de período, out/2026: base 438.019.276; M1 650.687.929;
  M2 7.910.949.081; M3 14.266.116.876; M4 16.173.898.265;
  K 1,47 (R$ mil, salvo K).
- Médias nos dias úteis do mês mai–out/2026 (27788 M1,
  1785 base, 27786 PMPP, 27787 DV, 1783 circulação,
  1784 reservas) e coeficientes 7530–7534 (C/D/R1/R2/K)
  **sem qualquer revisão**: todos os valores idênticos aos
  registados na ronda 70. Identidades re-verificadas nos
  seis meses — M1 = PMPP + DV e base = circulação +
  reservas — com os mesmos quatro desvios de R$ 1 mil das
  rondas anteriores (jun e ago no M1; ago e out na base) e
  nenhum desvio novo; K = M1 média / base média confere a
  duas casas nos seis meses. Nona verificação completa sem
  divergência.
- M1 com ajuste sazonal (27841) continua um mês atrás:
  última observação 01/09/2026 (650.724.890).
- Divergência TradingEconomics **inalterada**: M1
  out/2026 653.296.000 − SGS 650.687.929 = **+2.608.071**;
  set/2026 654.222.000 − SGS 651.614.421 = **+2.607.579**;
  M0/M3 do TE coincidem com o SGS (consulta de
  10/12/2026). A página de lista por país continua a
  apresentar set/26 (654.222) como último mês, enquanto as
  páginas específicas do Brasil já apresentam out/26. A CEIC
  publica o M1 de out/2026 em dólares (US$ 119,938 bi),
  coerente com os R$ 653,296 bi do TE a ~R$ 5,45/US$ — a
  divergência TE circula também em dólares.

### 1. A poupança de novembro de 2026 — primeira leitura oficial de um componente do M2

O BCB divulgou a **9 de dezembro de 2026** os dados de
novembro da caderneta de poupança — 19 dias antes da
divulgação dos agregados (28/12). A poupança é componente
do M2, por isso esta divulgação é uma prévia parcial do M2
de novembro: o componente caiu no mês. Números do BCB,
conforme noticiado por fontes secundárias independentes e
convergentes (Agência Brasil/EBC, UOL Economia, InfoMoney,
Valor Econômico, Gazeta Mercantil, Bolsa & Mercado; a
página da UOL não pôde ser aberta directamente nesta ronda
— `browser.open` devolveu `destination_unavailable` — os
números são os dos excertos de busca, coincidentes entre
as fontes):

| Indicador | Nov/2026 |
|---|---|
| Depósitos | R$ 344,43 bi |
| Saques | R$ 359,17 bi |
| Captação líquida | **−R$ 14,74 bi** — pior novembro desde o início da série, em 1995; vs −R$ 8,88 bi em out/2026 e −R$ 2,86 bi em nov/2025; 2ª pior do ano (jan: −R$ 23,51 bi) |
| Rendimentos creditados | R$ 6,14 bi |
| Redução do estoque | ≈ −R$ 8,6 bi (14,74 − 6,14) |
| Saldo fim de nov/2026 | R$ 1,001 tri (−2,95% face a R$ 1,032 tri em nov/2025) |
| Saída líquida jan–nov/2026 | **−R$ 90,05 bi** — já acima de 2025 inteiro |
| Repartição | SBPE −R$ 10,89 bi; poupança rural −R$ 3,85 bi |

**Cruzamento com a fonte primária (SGS, esta ronda).** A
soma dos fluxos líquidos diários da poupança (série SGS 24)
de 01 a 13/11/2026 é de **−R$ 8,80 bi**, compatível com os
−R$ 14,74 bi do mês cheio. O saldo diário (série SGS 23)
caiu R$ 5,21 bi entre 30/10 (R$ 1.010,04 bi) e 13/11
(R$ 1.004,83 bi) enquanto os fluxos somavam −R$ 8,80 bi,
implicando ≈ +R$ 3,59 bi de rendimentos creditados no
período — coerente com a remuneração de ~0,67% a.m. sobre
~R$ 1 tri. O cruzamento sustenta a ordem de grandeza da
divulgação, mas não substitui a série mensal: os números de
novembro acima são da divulgação do BCB via imprensa, não
do SGS.

**Divergência registada, não resolvida.** O total de 2025
inteiro é citado como **R$ 85,57 bi** por InfoMoney e Brasil
Inovador, mas como **R$ 85,87 bi** por UOL e Bolsa & Mercado
(diferença de R$ 0,30 bi). O valor de 2025 fica registado
como **não verificado**; a afirmação "2026 já supera 2025
inteiro" vale em qualquer dos dois valores (90,05 > 85,87).
A verificar contra a fonte oficial quando os agregados de
novembro saírem.

**Contexto.** O Copom manteve a Selic em **13,75% a.a.** em
09/12/2026 (MQL5; Moody's Analytics). As próprias matérias
ligam a saída da poupança à Selic alta e à migração para a
renda fixa — é o mecanismo que as fontes invocam, não uma
conclusão desta ronda.

### 2. Frescor das séries diárias da poupança — param em 13/11

As séries diárias da poupança no SGS **param em
13/11/2026** (23 — saldo; 24 — fluxo líquido diário),
apesar de a divulgação mensal de novembro já ter saído a
09/12: a série diária está ~4 semanas atrás da divulgação
mensal. A série 25 (remuneração diária) segue actualizada
até 08/12/2026. Para o BankProof, a lição é que nem todas
as séries do SGS têm o mesmo lag — a cadência tem de ser
medida por série, não por família (ver §10.29).

### 3. Data da próxima divulgação — sem mudança

**28/12/2026, 11:30 GMT (08:30 -03)** para os agregados de
nov/2026; referência dezembro de 2026: **28/01/2027**. A
página do MQL5 ("BCB Bank Lending m/m", lida directamente
nesta ronda) mantém a actualização de 05/12/2026 e não traz
a data da próxima divulgação no texto extraído — nenhuma
confirmação nova, nenhuma contradição; a data continua
apoiada na leitura da ronda 70. O fornecedor for-ex.news
indica "No future release is scheduled yet" para o mesmo
indicador — ausência de agendamento nesse calendário, não
uma mudança de data; regista-se como inconclusivo. O teste
definitivo continua a ser a semana da divulgação.

## 10.34 Nona volta MED/SPI (dez/2026): nenhum mês novo — nenhuma revisão; nona coleta seguida idêntica; a consulta sem paginação do Olinda volta a devolver HTTP 200

Nona volta da fila original, actualizando a ronda 71
(oitava volta). Re-coleta directa na fonte primária
(BCB/Olinda) em 10/12/2026, ~05h40 -03 (08h40 UTC).

### 1. Série mensal do MED — 58 meses, zero campos revistos

`EstatisticasFraudesPix`, jan/2022–out/2026, 58 meses,
comparação campo a campo contra o arquivo da ronda 71:
**0 campos diferentes** — e os quatro arquivos brutos desta
ronda têm SHA-256 **idênticos** aos da ronda 71. Nenhum mês
novo (nov/2026 continua por publicar; divulgação esperada
28/12/2026, ver §10.30) e **nenhuma revisão** — depois das
duas ondas de 09/12 (ronda 51: 141 campos; ronda 61: 186
campos, ambas para baixo), duas coletas seguidas (71 e 81)
sem um único campo revisto. Totais jan–out/2026
inalterados: 31.665.057 contestados; 2.876.366 aceitas;
28.788.698 rejeitadas; R$ 6.488.387.531,41 de valor aceito;
rejeição 90,92%. As identidades contabilísticas sobrevivem
com as mesmas três excepções (fev/2026 −1, abr/2026 −4,
mai/2026 −2) e a identidade de valor é exacta ao cêntimo
nos 58 meses (ver log da ronda, `docs/research/
2026-12-10-round-81.md`).

### 2. SPI — série diária sem dia novo, sem revisão

`PixLiquidadosAtual`: 2.227 dias, 03/11/2020–08/12/2026.
**Sem dia novo** — o dia 09/12/2026 ainda não estava
publicado às 05h36 -03 de 10/12 — e **sem nenhuma revisão**.
O dia 08/12 só apareceu durante o dia 09/12, pelo que o lag
de publicação do dia anterior é de ~1 dia: uma ronda das
05h36 não vê o dia anterior, uma ronda das 19h40 vê — a
ausência do dia de manhã regista-se como "ainda não
publicado", não como atraso. Último dia 08/12/2026:
262.983.149 Pix, R$ 137,37 bi [corrigido na ronda 91: o campo
`Total` está em R$ mil, ver §10.37.4], média R$ 522,36.
Dez/2026 parcial (1–8 dez): 2.250.052.852 Pix,
R$ 1,04 tri. Recorde diário 04/12/2026 confirmado:
330.506.576 Pix. Disponibilidade: 69 meses, idêntica;
último dado out/2026, 99,99176%. Interrupções: só
22/08/2026, 10m55s (+ TOTAL).

### 3. Método — o HTTP 500 da ronda 71 desapareceu

A consulta **sem** paginação ao Olinda, que na ronda 71
devolvia HTTP 500 `{"codigo":500,"mensagem":"Erro
desconhecido"}` em duas tentativas, devolve agora HTTP 200
com o payload completo — o comportamento voltou ao anterior
sem aviso. A regra de paginar sempre com `$top` mantém-se:
é a forma que funcionou em ambos os estados do servidor. O
OData devolve os registos sem ordem (o primeiro registo do
JSON é 202402, o último 202601); a análise ordenou por
`AnoMes` antes de comparar e totalizar.

### 4. Imprensa secundária — sem números novos

O ecarts (05/12/2026) mantém os mesmos valores exactos
(31.665.351 / 2.876.409 / 28.788.949), 294 / 43 / 251 acima
da coleta actual — quinto instantâneo divergente, sem
alteração desde as rondas 61 e 71. Guias genéricos
re-checados (piki.digital, economiadicas.com.br,
assistencialismonoticias.com.br, 03–08/12/2026) confirmam
o MED 2.0, o prazo de 80 dias (IN BCB 766) e o bloqueio
preventivo de até 11 dias, sem números novos. Nenhuma
sindicação nova da reportagem Silverguard/O Globo desde a
ronda 71; nenhum comunicado novo do BCB sobre MED ou SPI.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: NÃO.** Nenhum mês novo, nenhuma revisão, nenhum
dia novo, nenhuma divulgação ou declaração nova — é a nona
coleta seguida idêntica. A mudança de método (HTTP 500 →
200) não altera nenhum resultado e, por si só, não é facto
novo. Esta ronda fica local-only e é excluída de qualquer
lote de upload futuro.

## 10.35 Nona volta Drex (dez/2026): a página oficial segue imóvel pela quinta leitura seguida; Silva Lopes confirma o estado em 08/12/2026; a duplicata escritural entra em operação plena — a conciliação de garantias chega por outra via

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** Factos novos: (c) Silva Lopes Advogados
(actualização de 08/12/2026) como testemunha independente
nova do estado do Drex; (a) duplicata escritural em
operação plena em dezembro de 2026, obrigatória para os
grandes sacadores em junho de 2027; (c) segunda testemunha
(Info Dinheiro e O Banco Digital, 09/12/2026) da plataforma
da Núclea em operação desde julho de 2026. Esta ronda pode
ser proposta para um lote de upload, nomeando estes factos.

### 1. Página oficial do Piloto Drex — leitura ao vivo, 10/12/2026, 06h37–06h39 -03

Lida directamente pelo navegador (tarefa
`browser-task:2a385f00-ff39-5424-9eb0-702868afdfdf`), com
todas as secções recolhidas expandidas. **Quinta leitura
seguida sem alteração de texto, contagem ou estrutura**
(rondas 42, 52, 62, 72 e 82): fases 1 e 2 "Encerrada";
relatório da fase 2 "em construção" sem link (o da fase 1
com link, PDF); sem "gravame", "2027", "Fase 3",
"lançamento", "segundo semestre", "golpe", "fraude" ou
"alerta" no texto visível; "Notícias" com 4 itens; "Notas
à imprensa" com 2 itens visíveis (4 elementos de ligação,
2 sem texto, repetindo o endereço da 1ª nota); 13 temas,
16 consórcios; CEG com 10 titulares e 5 alternos; sem nova
secção, banner, data, linha do tempo ou menção a 2027;
sem aviso sobre golpes de falso "Drex". **Data no
cabeçalho: nenhuma** — buscas por "Publicado" e
"Atualizado" sem nenhuma ocorrência; as únicas datas
visíveis são históricas (julho de 2023, 06/03/2023,
27/04/2023, 22/05/2024, 10/10/2024, "14/10 a 29/11", "29
de novembro"). A data de 19/11/2026 afirmada pelo
JornalBits (22/11/2026) **não se confirma pela 3ª vez** —
três leituras negativas contra uma testemunha; passa a ser
tratada como não confirmada e provavelmente errada. A
primeira carga falhou de novo ("Navigation stopped
(browser_error)", página em branco) e um único
recarregamento resolveu — 3ª vez (rondas 62, 72 e 82).

Texto registado pela primeira vez nesta ronda (secções
expandidas): "Os temas 8 e 9, que representam,
respectivamente, as transações com debêntures e com ativos
do agronegócio, migraram para a Etapa 2, a ser iniciada em
breve."

### 2. Testemunha independente nova: Silva Lopes Advogados (actualização de 08/12/2026)

Artigo "Drex: o que é o real digital e em que fase está em
2026", publicado 09/06/2026 e **actualizado em 08/12/2026
14h47 UTC**, lido integralmente. Até dezembro de 2026 o
Drex não foi lançado ao público e nenhuma pessoa ou empresa
consegue abrir uma carteira ou fazer pagamentos em Drex;
depois do desligamento da plataforma de testes nenhuma nova
fase do piloto foi aberta; "o mercado espera a retomada dos
trabalhos em 2027, com foco na reconciliação de gravames";
"a próxima fase, focada em reconciliação de gravames, ainda
não começou". O artigo regista ainda que a tokenização
segue por empresas privadas. Imprecisão registada, não
citada como facto: o artigo diz que as stablecoins e os
prestadores de serviços de activos virtuais "ganharam
regulação própria do Banco Central em 2025" — a regulação
do BCB é de 2026 (Res. BCB 584/2026) e a Lei 14.478/2022 é
de 2022.

### 3. Duplicata escritural em operação plena — a conciliação de garantias chega por outra via

A duplicata escritural, versão electrónica do título de
vendas a prazo entre empresas, entra em **operação plena
em dezembro de 2026**, com obrigatoriedade escalonada a
partir de 2027 e emissão escritural obrigatória para os
grandes sacadores em **junho de 2027** (Revista Requinte;
B3, CERC e Núclea autorizadas como sistemas de escrituração
e registro; produção assistida desde julho de 2026, Murray
Advogados, 29/06/2026). É o primeiro caso de uso de
"conciliação de garantias" em produção no Brasil que não
depende do Drex: o registo de garantias que o Drex
prometia conciliar já está a ser conciliado por
registradoras privadas sob cronograma do BCB.

### 4. Núclea — segunda testemunha da plataforma em operação desde julho de 2026

Info Dinheiro e O Banco Digital (**09/12/2026**) confirmam
que a plataforma da Núclea para recebíveis digitais entrou
em operação em **julho de 2026**, ligando FIDCs a
duplicatas escriturais registadas na B3, e que a
infraestrutura "já teria superado R$ 1 bilhão em
recebíveis tokenizados" até novembro de 2026 (Let's Money,
06/11/2026 — valor informado pelo sector, não auditado).
A operação ocorre **fora da plataforma institucional
projetada para o Drex** e "não significa emissão, garantia
ou operação direta do Banco Central". A primeira testemunha
foi o Valor Econômico, via Central do Varejo (09/10/2026),
já registada na §10.25.

### 5. Três não-novidades registadas como tais

A primeira versão do log desta ronda reclamou como novos
três itens que já estavam nos docs; ficam registados aqui
como re-verificação, não como factos novos:

- **Data da Resolução CVM 249:** 13/10/2026 (norma),
  publicada no DOU de 14/10/2026, vigência na publicação
  (art. 26) — já registado na §10.19. Verificado no texto
  primário da CVM (`conteudo.cvm.gov.br`) e no DOU
  (edição extra 194-C, 14/10/2026). A linha da Symplexia
  nas referências do §10.32 ("publicada em 14/10/2026")
  está correcta como data de publicação; **não há
  correcção a fazer**.
- **Início dos testes do piloto DLT:** 09/11/2026
  (primeiro dia útil após o prazo de propostas), 60 dias
  até 08/01/2027, prorrogáveis por 30 dias até 07/02/2027
  (projeção calculada; 07/02/2027 é domingo) — já
  registado na §10.19/§10.22, incluindo a divergência
  09/11 vs 05/11 (Livecoins). Mattos Filho (dez/2026) e
  Capital Aberto (nov/2026) são testemunhas adicionais de
  um valor já registado. O "item aberto" da ronda 72 era
  um erro da ronda 72, que não vira o registo da §10.19.
- **CertiK (28/11/2026), Itaú, Inter, Mercado Bitcoin,
  Parfin, XDC Network, ZKsync, a leitura da FCM Law
  sobre a admissão automática e as frentes do GTT** — já
  todos registados na §10.22. O TechCripto, lido
  integralmente nesta ronda, é a mesma fonte já citada na
  §10.22 para a CertiK.

### 6. Legislativo e TCU — sem movimentação

PL 4.212/2025 e PL 3.341/2024 sem movimentação nova
localizada; a data da aprovação na CDE do PL 4.212/2025
segue contestada (10/06 vs 12/06). API de dados abertos
da Câmara indisponível pela **7ª vez**
(`destination_unavailable`). TCU, Acórdão 288/2026:
**8ª busca sem registo público** do primeiro relatório
semestral do BCB.

## Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Página oficial do Piloto Drex (ao vivo, 10/12/2026 06h37–06h39) | Fases 1 e 2 "Encerrada"; relatório fase 2 "em construção" sem link; sem "gravame", "2027", "Fase 3", "lançamento", "segundo semestre", "golpe", "fraude" ou "alerta"; "Notícias" com 4 itens; "Notas à imprensa" com 2 itens visíveis (4 elementos de ligação, 2 sem texto); 13 temas, 16 consórcios; sem data de publicação/atualização; primeira carga com erro, 1 recarregamento; texto novo: temas 8 e 9 "migraram para a Etapa 2, a ser iniciada em breve" | BCB, lida diretamente (tarefa `browser-task:2a385f00-ff39-5424-9eb0-702868afdfdf`) |
| Data de cabeçalho de 19/11/2026 (JornalBits) | **Não confirmada pela 3ª vez** | JornalBits (22/11/2026) vs BCB (leitura ao vivo, 10/12/2026) |
| Estado do Drex em dez/2026 | Não lançado ao público; nenhuma nova fase aberta; fase de gravames "ainda não começou"; mercado espera retomada em 2027 | Silva Lopes Advogados (actualizado 08/12/2026) |
| Duplicata escritural | Operação plena em dez/2026; obrigatória para grandes sacadores a partir de jun/2027; B3, CERC e Núclea autorizadas; produção assistida desde jul/2026 | Revista Requinte; Murray Advogados (29/06/2026) |
| Núclea — recebíveis digitais | Plataforma em operação desde jul/2026; FIDCs adquirem duplicatas escriturais registadas na B3; >R$ 1 bi tokenizado até nov/2026 (valor do sector, Let's Money 06/11/2026); fora da plataforma do Drex | Info Dinheiro (09/12/2026); O Banco Digital (09/12/2026); Valor Econômico via Central do Varejo (09/10/2026, §10.25) |
| Resolução CVM 249 — data (verificação) | 13/10/2026 (norma); DOU 14/10/2026; vigência na publicação — **já registado na §10.19** | CVM, texto primário; DOU 14/10/2026; FCM Law; Capital Aberto; Peck Advogados |
| Piloto DLT — início dos testes (verificação) | 09/11/2026; 60 dias → 08/01/2027; +30 dias → 07/02/2027 (projeção) — **já registado na §10.19/§10.22** | Mattos Filho (dez/2026); Capital Aberto (nov/2026) |
| Piloto DLT — ABToken (verificação) | Itaú e Inter no multichain; Stellar, XDC Network, ZKsync; CertiK desde 28/11/2026 — **já registado na §10.22** | TechCripto (lido integralmente) |
| PL 4.212/2025 | Sem movimentação nova; data da CDE contestada (10/06 vs 12/06) | Buscas |
| PL 3.341/2024 | Sem movimentação nova; API da Câmara indisponível (7ª vez) | Buscas; `dadosabertos.camara.leg.br` |
| TCU Acórdão 288/2026 | 8ª busca sem registo público do primeiro relatório semestral | TCU, ficha-síntese; buscas |

## Leituras para o projecto (não são factos novos, são interpretação)

- Três leituras negativas contra uma testemunha: a data de
  cabeçalho de 19/11/2026 deve ser tratada como **não
  confirmada e provavelmente errada**.
- A quase-correcção da Res. 249 é o aviso de método desta
  ronda: a primeira versão do log reclamou como novas três
  coisas que já estavam nos docs. **Antes de reclamar um
  facto novo, verificar se já está numa secção anterior**
  — as secções 10.16–10.32 já contêm muito do que cada
  volta re-descobre.
- A tokenização já acontece fora do Drex e fora do piloto
  DLT: a Núclea opera recebíveis tokenizados desde julho
  de 2026 e a duplicata escritural entra em operação plena
  em dezembro de 2026. O Drex deixou de ser o relógio da
  tokenização brasileira; é agora um projecto entre outros,
  e atrasado. Se a reconciliação de gravames do Drex
  chegar em 2027, chegará a um mercado que já a tem — por
  outra via.
- A admissão ao piloto DLT **não é uma chancela** (FCM
  Law, §10.22): a prova de solvência do BankProof tem de
  usar a mesma régua — participar de um piloto, publicar
  um relatório ou constar de uma lista não é prova; a
  prova é a verificação independente dos números.

### Referências desta secção

- Banco Central do Brasil (2026), *Piloto Drex* —
  `bcb.gov.br/estabilidadefinanceira/piloto-drex` — lida
  directamente pelo navegador em 10/12/2026, 06h37–06h39 -03
  (tarefa `browser-task:2a385f00-ff39-5424-9eb0-702868afdfdf`).
- Silva Lopes Advogados (2026), "Drex: o que é o real digital
  e em que fase está em 2026" (publicado 09/06/2026;
  actualizado 08/12/2026 14h47 UTC) — lido integralmente.
- Info Dinheiro (09 dez. 2026), "Recebíveis digitais
  conectam fundos e duplicatas fora da plataforma do Drex".
- O Banco Digital (09 dez. 2026), "Recebíveis tokenizados
  ganham conexão entre Núclea e B3 fora do Drex".
- Revista Requinte (2026), "Duplicata escritural entra em
  operação plena em dezembro, e a ID CTVM detalha o que os
  FIDCs precisam preparar".
- Murray Advogados (29 jun. 2026), "New tool could reshape
  payments between large companies and suppliers" (duplicata
  escritural, produção assistida).
- TechCripto (2026), "CVM admite ABToken no piloto de
  tokenização com redes Stellar e ZKsync" — lido
  integralmente (re-verificação; CertiK 28/11/2026).
- FCM Law (11 nov. 2026), "Programa Piloto DLT: CVM recebe
  11 propostas de teste" — lido integralmente
  (re-verificação).
- Comissão de Valores Mobiliários (2026), *Resolução CVM
  nº 249, de 13 de outubro de 2026* — texto primário
  (`conteudo.cvm.gov.br`); publicada no DOU de 14/10/2026
  (edição extra 194-C).
- Mattos Filho (dez. 2026), *Boletim de Companhias Abertas*
  (Res. CVM 249; testes contados de 09/11/2026).
- Capital Aberto / Freitas Ferraz Advogados (nov. 2026),
  "Piloto da CVM testa tokenização, mas deixa dúvidas
  jurídicas".
- Peck Advogados (2026), "Programa Piloto DLT CVM: Novos
  Caminhos para a Tokenização no Mercado de Capitais".
- Comissão de Valores Mobiliários (14 out. 2026), "Resolução
  249 cria o Programa Piloto DLT CVM" (`gov.br`).
- Tribunal de Contas da União (2026), Acórdão 288/2026-TCU-
  Plenário — ficha-síntese (`portal.tcu.gov.br`).
- Log da ronda: `docs/research/2026-12-10-round-82.md`.

## 10.36 Décima volta SGS (dez/2026): nenhum mês novo nos agregados — décima coleta seguida idêntica; séries diárias da poupança paradas em 13/11, remuneração avança um dia

Fonte primária: **Banco Central do Brasil, SGS**, séries
consultadas directamente na API do BCB
(`api.bcb.gov.br/dados/serie/bcdata.sgs.{código}/dados`) em
10/12/2026, ~14h40 -03. Log completo da ronda:
`docs/research/2026-12-10-round-90.md`.

### 1. Agregados — nenhum mês novo, nenhuma revisão

A última observação de todas as séries de agregados continua
a ser **out/2026**, com os valores **idênticos aos das rondas
70 e 80** (décima coleta seguida idêntica, contando as rondas
02, 13, 22, 30, 40, 50, 60, 70, 80 e 90):

| Agregado | SGS | Out/2026 (R$ mil) |
|---|---|---|
| Base monetária restrita (fim de período) | 1788 | 438.019.276 |
| M1 (fim de período) | 27791 | 650.687.929 |
| M2 (fim de período) | 27810 | 7.910.949.081 |
| M3 (fim de período) | 27813 | 14.266.116.876 |
| M4 (fim de período) | 27815 | 16.173.898.265 |
| Multiplicador K | 7534 | 1,47 |

Médias nos dias úteis (mai–out/2026), componentes e
coeficientes C/D/R1/R2/K — todos idênticos à ronda 80. A
última divulgação do BCB continua a ser a de 27/11/2026
(dados de outubro); nenhuma nota de imprensa nova sobre
Estatísticas Monetárias e de Crédito foi localizada nesta
ronda. A data da próxima divulgação (novembro) continua sem
confirmação oficial — a expectativa de 28/12 registada na
ronda 80 não foi confirmada nem desmentida.

### 2. M1 com ajuste sazonal — continua um mês atrás

A série 27841 continua parada em 01/09/2026 (650.724.890),
como nas rondas anteriores.

### 3. Séries diárias da poupança — 23 e 24 paradas em 13/11; a 25 avança um dia

As séries diárias 23 (saldo) e 24 (fluxo líquido diário)
continuam a parar em **13/11/2026**, sem dia novo e sem
revisão. A série 25 (remuneração diária) avançou um dia
desde a ronda 80: última observação agora **09/12/2026
(0,6697)**, contra 08/12/2026 na ronda anterior — avanço
rotineiro de uma série diária, não um facto novo sobre os
agregados.

### Referências desta secção

- Banco Central do Brasil (2026), Sistema Gerenciador de
  Séries Temporais (SGS) — séries 1788, 27791, 27810, 27813,
  27815, 7534, 27788, 1785, 27786, 27787, 1783, 1784, 27789,
  27790, 27841, 23, 24 e 25 — consultadas directamente na API
  do BCB em 10/12/2026, ~14h40 -03.
- Log da ronda: `docs/research/2026-12-10-round-90.md`.

## 10.39 Décima primeira volta SGS (dez/2026): nenhum mês novo nos agregados — décima primeira coleta seguida idêntica; a divergência de 2025 na poupança fica resolvida na fonte primária

Fonte primária: **Banco Central do Brasil, SGS**, séries
consultadas directamente na API do BCB
(`api.bcb.gov.br/dados/serie/bcdata.sgs.{código}/dados`) em
11/12/2026, ~00h40 -03 (03h40 UTC). Log completo da ronda:
`docs/research/2026-12-11-round-100.md`.

### 1. Agregados — nenhum mês novo, nenhuma revisão

A última observação de todas as séries de agregados continua
a ser **out/2026**, com os valores **idênticos aos das rondas
70, 80 e 90** (décima primeira coleta seguida idêntica,
contando as rondas 02, 13, 22, 30, 40, 50, 60, 70, 80, 90 e
100):

| Agregado | SGS | Out/2026 (R$ mil) |
|---|---|---|
| Base monetária restrita (fim de período) | 1788 | 438.019.276 |
| M1 (fim de período) | 27791 | 650.687.929 |
| M2 (fim de período) | 27810 | 7.910.949.081 |
| M3 (fim de período) | 27813 | 14.266.116.876 |
| M4 (fim de período) | 27815 | 16.173.898.265 |
| Multiplicador K | 7534 | 1,47 |

Médias nos dias úteis (mai–out/2026), componentes e
coeficientes C/D/R1/R2/K — todos idênticos à ronda 90. A
última divulgação do BCB continua a ser a de 27/11/2026
(dados de outubro); nenhuma nota de imprensa nova sobre
Estatísticas Monetárias e de Crédito foi localizada nesta
ronda. A data da próxima divulgação (novembro) continua sem
confirmação oficial — a expectativa de 28/12 registada na
ronda 80 não foi confirmada nem desmentida.

### 2. A divergência de 2025 na poupança — resolvida na fonte primária

O total de 2025 inteiro era citado como **R$ 85,57 bi** por
InfoMoney e Brasil Inovador, mas como **R$ 85,87 bi** por
UOL e Bolsa & Mercado (§10.33; item em aberto da ronda 90).
Nesta ronda a soma foi feita na fonte primária: a soma dos
252 fluxos líquidos diários da poupança (série SGS 24) de
02/01 a 31/12/2025 é de **−R$ 85.568.130 mil = −R$ 85,568
bi**, ou seja, **R$ 85,57 bi**. O valor "R$ 85,87 bi" é um
erro de transcrição da imprensa (transposição de dígitos de
85,568) e fica registado como tal. A afirmação "2026 já
supera 2025 inteiro" mantém-se (90,05 > 85,57).

O método valida-se por cruzamento: as somas mensais da
mesma série reproduzem exactamente os valores divulgados —
jan/2026 −R$ 23,51 bi (imprensa: R$ 23,512 bi), out/2026
−R$ 8,88 bi (imprensa: R$ 8,88 bi); nov/2026 parcial até
13/11: −R$ 8,80 bi, compatível com os −R$ 14,739 bi do mês
cheio divulgados a 09/12/2026. Somas mensais de 2026 (série
24, até 13/11): jan −23,51; fev −6,62; mar −11,12; abr
−0,48; mai +2,60; jun −0,24; jul −7,15; ago −10,57; set
−9,35; out −8,88; nov (parcial) −8,80 — total jan–13nov:
−R$ 84,12 bi.

Consequência para os docs: o total de 2025 passa de "não
verificado" (§10.33) a **verificado: R$ 85,57 bi (fonte
primária, SGS 24)**. O item em aberto da ronda 90 fica
fechado.

### 3. M1 com ajuste sazonal — continua um mês atrás

A série 27841 continua parada em 01/09/2026 (650.724.890),
como nas rondas anteriores.

### 4. Séries diárias da poupança — 23 e 24 paradas em 13/11; a 25 sem avanço

As séries diárias 23 (saldo) e 24 (fluxo líquido diário)
continuam a parar em **13/11/2026** (saldo 1.004.828.348,00;
fluxo −353.752,00), sem dia novo e sem revisão — a série
diária está agora há quase um mês sem actualizar, apesar de
a divulgação mensal de novembro já ter saído a 09/12. A
série 25 (remuneração diária) também não avançou desde a
ronda 90: última observação continua **09/12/2026
(0,6697)**.

### Referências desta secção

- Banco Central do Brasil (2026), Sistema Gerenciador de
  Séries Temporais (SGS) — séries 1788, 27791, 27810, 27813,
  27815, 7534, 27788, 1785, 27786, 27787, 1783, 1784, 27789,
  27790, 27841, 23, 24 e 25 — consultadas directamente na API
  do BCB em 11/12/2026, ~00h40 -03; soma dos fluxos diários
  da série 24 em 2025 (252 observações) e somas mensais de
  2026 calculadas nesta ronda.
- Banco Central do Brasil (2026), divulgação dos dados da
  poupança de novembro de 2026, 09/12/2026 — via Agência
  Brasil (Pedro Peduzzi, 09/12/2026), Investalk/BB
  (09/12/2026, valores precisos: depósitos R$ 344,431 bi,
  saques R$ 359,171 bi, rendimentos R$ 6,141 bi, saldo
  R$ 1,001 tri), InfoMoney via SpaceMoney (09/12/2026),
  Investidor10 (09/12/2026), Gazeta Mercantil (09/12/2026);
  UOL Economia e Bolsa & Mercado (09/12/2026) com o valor
  errado de 2025 (R$ 85,87 bi).
- Log da ronda: `docs/research/2026-12-11-round-100.md`.

## 10.37 Décima volta MED/SPI (dez/2026): nenhum mês novo — mas a terceira revisão em massa (171 campos, todos para baixo); terceira revisão da série diária; correcção da unidade do `Total` diário (R$ mil, não R$)

Décima volta da fila original, actualizando a ronda 81
(nona volta). Re-coleta directa na fonte primária
(BCB/Olinda) em 10/12/2026, ~15h37–15h40 -03 (18h37–18h40
UTC). **FATO NOVO: SIM** — terceira onda de revisão da série
mensal (valores alterados face à última coleta) e correcção
de um erro de unidade nos docs (ver §10.37.4). Esta ronda
PODE ser proposta para um lote de upload, nomeando estes
factos.

### 1. Série mensal do MED — 58 meses, terceira revisão em massa: 171 campos, todos para baixo

`EstatisticasFraudesPix`, jan/2022–out/2026, 58 meses,
comparação campo a campo contra o arquivo da ronda 81:
**171 campos diferentes, todos para baixo** — a terceira
onda de revisão (a primeira foi a ronda 51: 141 campos; a
segunda, a ronda 61: 186 campos; ambas para baixo). Nenhum
mês novo (nov/2026 continua por publicar; divulgação
esperada 28/12/2026, ver §10.30). Os quatro arquivos brutos
desta ronda estão em `hidden_files/` (goal workspace);
`spi_disponibilidade` e `spi_interrupcoes` têm SHA-256
**idênticos** aos da ronda 81; os outros dois mudaram (ver
log da ronda, `docs/research/2026-12-10-round-91.md`).

O padrão da onda é o mesmo das duas anteriores, mas com
outra repartição: as **marcações** foram revistas em **todos
os 58 meses** (usuários marcados e chaves marcadas, sempre
para baixo — de −2 a −3.178 por mês), enquanto contagens e
valores só mudaram em 10 meses (contestados), 7 (rejeitadas)
e 6 (aceitas e valor aceito). Totais jan–out/2026 revistos:

| Item (jan–out/2026) | Ronda 81 | Ronda 91 (revisto) | Δ |
|---|---|---|---|
| Contestados | 31.665.057 | **31.665.017** | −40 |
| Aceitas | 2.876.366 | **2.876.351** | −15 |
| Rejeitadas | 28.788.698 | **28.788.673** | −25 |
| Valor aceito | R$ 6.488.387.531,41 | **R$ 6.488.329.239,15** | −R$ 58.292,26 |
| Devolvido (integral + parcial) | R$ 855.104.340,00 | **R$ 855.095.273,90** | −R$ 9.066,10 |
| Usuários marcados | 923.304 | **918.127** | −5.177 |
| Chaves marcadas | 915.138 | **909.404** | −5.734 |
| Taxa de rejeição | 90,92% | **90,92%** | 0 |
| Valor médio por aceita | R$ 2.256 | **R$ 2.255,75** | −R$ 0,25 |

Out/2026 revisto: contestados 4.072.685 → **4.072.666**
(−19); aceitas 350.152 → **350.144** (−8); rejeitadas
3.722.533 → **3.722.522** (−11); valor aceito
R$ 775.703.441,68 → **R$ 775.656.420,42** (−R$ 47.021,26);
usuários marcados 95.914 → **95.613** (−301); chaves
marcadas 98.638 → **98.268** (−370). `PercentualdeDevolucao`
(11,38%) e aceitas por 100 mil (4,753) não revistos. Na
série inteira (58 meses), os marcados caem de 4.549.440 para
**4.527.417** usuários (−22.023) e de 4.746.346 para
**4.719.971** chaves (−26.375).

As identidades contabilísticas **sobrevivem à terceira
revisão**: contestados = aceitos + rejeitados continua
exacta em 55/58 meses (mesmas três excepções: fev/2026 −1,
abr/2026 −4, mai/2026 −2); a identidade do valor aceito
continua exacta ao cêntimo nos 58 meses. O período inteiro
fica em R$ 28,32 bi aceitos / R$ 2,67 bi devolvidos, **9,44%**
— inalterado ao nível arredondado.

### 2. SPI — dia novo 09/12 e terceira revisão da série diária

`PixLiquidadosAtual`: **2.228 dias**, 03/11/2020–09/12/2026.
Dia novo **09/12/2026**: 262.683.870 Pix, R$ 141,27 bi,
média R$ 537,78. E **08/12/2026 foi revisto em alta** —
Quantidade 262.983.149 → **263.019.637** (+36.488); Total
R$ 137,37 bi → **R$ 137,38 bi** (+R$ 7,79 mi); média
R$ 522,36 → **522,32**. É a **terceira revisão da série
diária** (a primeira foi 06/12, na ronda 41; a segunda,
07/12, na ronda 61): a série diária também se move em
ondas, como a mensal — e desta vez a revisão é do dia
imediatamente anterior, publicado há menos de um dia.
Dez/2026 parcial (1–9 dez): **2.512.773.210 Pix,
R$ 1,19 tri**. Nov/2026 inalterado: 7.278.057.906 Pix,
R$ 3,26 tri. Jan–nov/2026: 76.297.896.803 Pix, R$ 33,34 tri.
Recorde diário 04/12/2026 confirmado: 330.506.576 Pix,
R$ 188,19 bi, média R$ 569,39.

`PixDisponibilidadeSPI`: 69 meses, fev/2021–out/2026,
**idêntica**; último dado out/2026, 99,99176%.
`PixInterrupcaoSPI`: só o evento de 22/08/2026, 10m55s
(+ TOTAL) — **idêntica**; nenhuma interrupção nova.

### 3. Imprensa secundária — sem números novos; os instantâneos divergentes afastam-se mais

O ecarts (05/12/2026) mantém os mesmos valores exactos
(31.665.351 / 2.876.409 / 28.788.949), agora **334 / 58 /
276 acima** da coleta actual (eram 294 / 43 / 251) — sexto
instantâneo divergente, sem alteração desde as rondas 61 e
71. O número da Silverguard (31.665.635) fica agora **618
acima** da coleta actual (era 578). Os números de set/2026
do ouviram.com.br divergem mais: usuários marcados 91.137
contra **87.215** actuais (eram 87.621); chaves 93.100
contra **88.524** (eram 89.013); aceitas 274.856 contra
**274.802** (eram 274.806) — a descida monótona das
marcações continua. Guias genéricos re-checados
(gazetamercantil.com, 27/11/2026; economiadicas.com.br,
08/12/2026; piki.digital, 03/12/2026) sem números novos.
Nenhum comunicado novo do BCB sobre MED ou SPI.

As checagens cruzadas **reproduzem-se exactamente** contra
a série revista: saldo insuficiente jan–out/2026
R$ 3,04 bi / **46,91%** do valor aceito; bloqueio cautelar
devolvido R$ 1,47 bi; devolvido pelo MED **13,18%** do valor
aceito. Pardi e Morais (jan–set/2026): devolvido
R$ 766,8 mi / 13,4%, conta encerrada R$ 139 mi e motivos
diversos R$ 476,7 mi reproduzem-se exactamente. A janela
O Povo+ (jan/2022–abr/2026) fica em R$ 24,49 bi aceitos /
9,01% devolvidos — inalterada ao nível arredondado.

### 4. Correcção: o `Total` da série diária do SPI está em R$ mil — os §§10.27, 10.31 e 10.34 citavam o valor bruto como R$

O campo `Total` de `PixLiquidadosAtual` está em **R$ mil**,
não em reais — e os §§10.27, 10.31 e 10.34 citavam o valor
bruto do campo com o prefixo "R$", subavaliando os valores
em 1.000×. A prova é aritmética e independente, em dois
pontos:

1. **A média fecha só com o factor 1.000**: em todos os
   dias amostrados (03/11/2020, 15/05/2025, 05/01/2026,
   30/11/2026, 04/12, 08/12 e 09/12/2026),
   `Media = Total × 1.000 / Quantidade` exactamente (ex.:
   09/12/2026: 141.267.180,16 × 1.000 / 262.683.870 =
   R$ 537,78). Se `Total` fosse em reais, a média seria
   R$ 0,54.
2. **O total anual fecha com o Relatório Anual do SPI
   2025**: a soma dos 365 dias de 2025 da série diária é
   R$ 29.608.444.628,19 mil = **R$ 29,61 tri** — exactamente
   o valor que o §11.5 já cita do Relatório Anual
   ("R$ 29,61 trilhões liquidados em 2025").

Os §§10.27, 10.31 e 10.34 foram corrigidos no lugar
(ver notas de correcção em cada um): os totais diários e
parciais passam a ler-se em biliões/triliões ("R$ 137,37 bi",
"R$ 1,04 tri", "R$ 3,26 tri", "R$ 188,19 bi"), e o §11.5
ganha a correcção de "+R$ 6,91 mil" para "+R$ 6,91 mi" na
sétima verificação. O §10.27 já escrevia o dia 08/12
correctamente ("R$ 137,37 bi"); só a revisão de 07/12 ali
citada estava em valor bruto. **Lição de método**: o campo
`Total` da série diária do SPI deve sempre ler-se como
R$ mil; as médias diárias são o teste de sanidade
imediato (média ≈ Total × 1.000 / Quantidade).

### 5. Método — a consulta sem paginação continua a devolver HTTP 200

A consulta **sem** paginação ao Olinda continua a devolver
HTTP 200 com o payload completo (62.574 bytes, o mesmo
tamanho do arquivo paginado desta ronda) — o comportamento
voltou ao anterior na ronda 81 e mantém-se. A regra de
paginar sempre com `$top` mantém-se: é a forma que
funcionou nos três estados observados do servidor (200,
500, 200). O OData continua a devolver os registos sem
ordem; a análise ordenou por `AnoMes` antes de comparar e
totalizar.

### Referências desta secção

- Banco Central do Brasil (2026), *EstatisticasFraudesPix*
  (Olinda, `Pix_DadosAbertos`), `PixDisponibilidadeSPI`,
  `PixInterrupcaoSPI` e `PixLiquidadosAtual` (Olinda, `SPI`)
  — consultados directamente na API do BCB em 10/12/2026,
  ~15h37–15h40 -03. Arquivos brutos em `hidden_files/`
  (goal workspace): `med_fraudes_2026-12-10_round91.json`
  (SHA-256 `33fb23375ab0407a3354b34fa6798ecd1442ab591a3cf39efb290f1bca022002`),
  `spi_disponibilidade_2026-12-10_round91.json`
  (SHA-256 `12793fe285687df8da0ccffb85857968fa09b1f87c26aee17c3c1aadff1238ef`,
  idêntico à ronda 81),
  `spi_interrupcoes_2026-12-10_round91.json`
  (SHA-256 `11a78425f739096cad59b1fe84d2456aa29e0ecfbed361d2d0698d64c1073d91`,
  idêntico à ronda 81),
  `pix_liquidados_spi_diario_2026-12-10_round91_full.json`
  (SHA-256 `8eb700ff34df235f59e2affac01e78654b1d46de1b09f3b548cd0370251bea81`).
- Banco Central do Brasil (2026), *Relatório Anual do SPI
  2025* (5ª edição) — total liquidado em 2025, R$ 29,61 tri
  (confirmação independente da unidade do `Total` diário).
- ecarts.com.br (05/12/2026), "Devolução do Pix Dobra em
  2026, Mas 91% dos Pedidos São Negados" — valores exactos
  re-checados nesta ronda (31.665.351 / 2.876.409 /
  28.788.949), sem alteração.
- Log da ronda: `docs/research/2026-12-10-round-91.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (b) Valores alterados face à última
coleta — terceira revisão em massa da série mensal do MED
(171 campos, todos para baixo, em todos os 58 meses) e
terceira revisão da série diária do SPI (08/12 revisto em
alta), mais o dia novo 09/12/2026; (d) correcção de um erro
de unidade nos docs (o `Total` diário do SPI está em R$ mil;
§§10.27, 10.31 e 10.34 corrigidos no lugar). Esta ronda PODE
ser proposta para um lote de upload, nomeando estes factos.

## 10.38 Décima volta Drex (dez/2026): a página oficial segue imóvel pela sexta leitura seguida; a CVM marca o 3º Encontro do GTT para 16/12; a data do voto da CDE no PL 4.212/2025 ganha uma terceira testemunha (09/06)

Décima volta da fila original, actualizando a ronda 82
(nona volta). Leitura ao vivo da página oficial em
10/12/2026, 16h38–16h40 -03 (19h38–19h41 UTC), tarefa do
navegador `browser-task:911fac48-4d3e-5b12-9941-adbcbcba1e0a`.
**FATO NOVO: SIM** — (a) evento novo datado: o 3º Encontro
com o Mercado do GTT da CVM, marcado para 16/12/2026, com
o Piloto DLT na pauta (programa da CVM datado de
09/12/2026; notícia publicada 10/12/2026); (c) nova
testemunha independente da data do voto da CDE no
PL 4.212/2025 — Blab (11/06/2026) data a aprovação de
**09/06/2026**, contestando o 10/06 registado nos docs.
Esta ronda PODE ser proposta para um lote de upload,
nomeando estes factos.

### 1. Página oficial do Piloto Drex — leitura ao vivo, 10/12/2026, 16h38–16h40 -03

Sexta leitura seguida sem alteração de texto, contagem ou
estrutura desde 08/12, 15h37 — com **uma excepção a
apurar** (ver §10.38.2). Fases 1 e 2 "Encerrada"; relatório
da fase 2 "em construção" sem link; relatório da fase 1
com link (PDF); sem "gravame", "2027", "Fase 3",
"lançamento", "segundo semestre", "golpe", "fraude" ou
"alerta"; "Notícias" com 4 itens; "Notas à imprensa" com
2 itens visíveis (4 elementos de ligação, 2 sem texto);
13 temas, 16 consórcios; CEG com 10 titulares e 5 alternos
(declarado); sem data de publicação/atualização em parte
visível nenhuma — a data de cabeçalho de 19/11/2026
(JornalBits) **não se confirma pela 4ª vez** e passa a ser
tratada como provavelmente errada, não como facto em
disputa. Abertura da aba com aviso de erro de navegação,
mas a página já estava carregada com conteúdo completo —
sem página em branco e sem recarregamento (difere do
padrão das rondas 62, 72 e 82: primeira carga falhada e
1 recarregamento).

### 2. Discrepância em aberto — a frase dos temas 8 e 9

A ronda 82 registou como texto novo, com as secções
expandidas, que "os temas 8 e 9, que representam,
respectivamente, as transações com debêntures e com ativos
do agronegócio, migraram para a Etapa 2, a ser iniciada em
breve". **Nesta leitura a frase não está presente**: a
busca por "Etapa 2" em toda a página (secções expandidas)
devolveu zero ocorrências, e o parágrafo dos temas 8 e 9
diz, literalmente, que foram "selecionados pela CVM, em
parceria com a B3, para integrarem a lista de ativos a
serem testados na segunda fase do Piloto Drex". Duas
hipóteses: a página foi editada entre as 06h37 e as 16h38
de hoje, ou a leitura da ronda 82 diferiu. **Não se
reclama correcção dos docs nesta ronda**: a afirmação da
§10.35 fica registada como vinda da ronda 82, e a
próxima volta deve re-verificar o parágrafo com as
secções expandidas antes de qualquer correcção.

**Resolução (ronda 102, 11/12/2026, 02h37–02h39 -03, ver
§10.41.2):** a terceira leitura decide — a frase não está
na página em duas leituras consecutivas (10/12, 16h38, e
11/12, 02h37), com zero ocorrências de "Etapa 2" e de
"migraram" em ambas. A §10.35 fica corrigida em
conformidade: a frase não consta da página oficial; ou a
página foi editada entre as 06h37 e as 16h38 de
10/12/2026, ou a leitura da ronda 82 diferiu. O parágrafo
actual, verbatim: "Os temas 8 e 9, que representam,
respectivamente, as transações com debêntures e com ativos
do agronegócio, foram selecionados pela Comissão de Valores
Mobiliários (CVM) em parceria com o BC no âmbito do Piloto
Drex."

### 3. CEG — contagem nova, sem alteração reclamada

A composição declarada segue "um total de 10 titulares e
5 alternos", com o coordenador indicado pela chefia do
Deban. Pela primeira vez nesta série, a lista expandida
de integrantes foi contada: **9 nomes** — Fabio Araujo
(Coordenador, Departamento de Operações Bancárias e de
Sistema de Pagamentos), Ângelo José Mont Alverne Duarte
(Secretaria-Executiva), Caio Moreira Fernandes e Haroldo
Jayme Martins Froes Cruz (Departamento de Tecnologia da
Informação), José Roberto Brasileiro de Siqueira e Marcus
Antônio Sucupira (Departamento de Operações do Mercado
Aberto), Mardilson Fernandes Queiroz (Departamento de
Regulação do Sistema Financeiro), Ricardo Pereira de
Araujo (Departamento de Competição e de Estrutura do
Mercado Financeiro) e Rogério Antônio Lucca (Departamento
de Operações Bancárias e de Sistema de Pagamentos).
Regista-se como observação, **não como alteração**: as
rondas anteriores registaram apenas o total declarado e
nunca contaram os nomes, por isso não se sabe se a lista
sempre teve 9 nomes (uma vacância, por exemplo) ou se
mudou.

### 4. CVM — 3º Encontro com o Mercado do GTT, 16/12/2026

Evento novo datado (critério (a) do gate). A CVM promove
em **16/12/2026, quarta-feira, 9h–13h, em São Paulo**, em
parceria com o Insper, o **3º Encontro com o Mercado do
Grupo de Trabalho de Tokenização (GTT)**, com transmissão
ao vivo pelo canal da CVM no YouTube (Let's Money,
publicado 10/12/2026, 10h55 UTC; programa da CVM datado
de 09/12/2026; Ofício Circular CVM/SEP 8/2026, de
25/11/2026, a avisar as companhias abertas). Agenda:
9h abertura (Otto Lobo, presidente da CVM; Guilherme
Martins, Insper); 9h20 Painel 1, "Tokenização e a
estratégia regulatória da CVM" (Bruno Gomes, SSE/CVM);
**9h40 Painel 2, "Piloto DLT: o caminho da
experimentação regulatória"** — Carlos Galhardo
(DITEC/CVM), Rodrigo Caggiano (ABToken), Diogo Perez
(ABcripto), Eduardo Alexandre Marques (B3) e Marcelo
Billi (Anbima), moderação de Raul Ikeda (Insper);
11h painel de tecnologia para emissores (Broadridge);
11h40 painel "A era da tokenização" — acções
tokenizadas (Fernando Vieira, SEP/CVM; Marcos Paulo
Vianna, BEE4; Adelaide Aquino, Ancord; Abrasca);
12h40 fecho (João Accioly, director da CVM). É o
terceiro encontro do GTT com o mercado, depois do
primeiro e do segundo. O evento é a próxima fonte
primária a acompanhar para este tópico: o Painel 2 deve
apresentar o estado do Piloto DLT e as iniciativas em
desenvolvimento.

### 5. Piloto DLT — testemunhas adicionais da admissão da ABToken

Brasil Inovador, BitNotícias e Cripto.press (06–07/12/2026)
são testemunhas adicionais de um facto já registado
(admissão das redes de teste das Propostas 1 e 2 da
ABToken, §10.19/§10.22) — **re-verificação, não facto
novo** — com dois detalhes que precisavam de registo: a
admissão foi "divulgada no fim de semana" (05–06/12/2026)
e os testes incluem a simulação de rejeições por
insuficiência de fundos, além da DvP, dos relatórios
quinzenais e da chave de auditoria gerada pela CVM.
A ABcripto, também com lugar no Painel 2 do 3º Encontro,
teve as suas redes admitidas com testes em Ethereum, XRP
Ledger e Solana (Livecoins, via Let's Money). O prazo de
60 dias contados de 09/11/2026 continua a correr até
08/01/2027 (prorrogável por 30 dias).

### 6. Legislativo — a data do voto da CDE ganha uma terceira testemunha

Blab (11/06/2026), "Brazil's Congress Approves Privacy Bill
for Future Digital Currency", data a aprovação do
PL 4.212/2025 na CDE de **09/06/2026** ("On June 9, 2026,
a committee in Brazil's lower house of Congress [...]
approved a bill"). É a **terceira testemunha** da data e a
primeira a apoiar o candidato 09/06: a verificação de
dia da semana feita nesta ronda confirma que **09/06/2026
foi terça-feira**, 10/06/2026 quarta-feira e 12/06/2026
sexta-feira — pelo que a formulação do Cointelegraph
("terça, 10") é internamente contraditória, e o 09/06
passa a ser o candidato mais bem apoiado (terça-feira +
testemunha independente). A data registada na §10.10
(10/06) **não é corrigida nesta ronda**: a ficha oficial
continua por ler (API da Câmara indisponível pela 8ª vez)
e a resolução definitiva continua a depender dela. O
contesto passa a ser **09/06 vs 10/06 vs 12/06**, com
09/06 como favorito. O PL 3.341/2024 segue sem
movimentação nova localizada.

### 7. TCU — 9ª busca sem registo do relatório semestral

Nenhum registo público do primeiro relatório semestral do
BCB ao TCU (Acórdão 288/2026-Plenário) localizado nesta
ronda — 9ª busca (rondas 15, 24, 32, 42, 52, 62, 72, 82
e 92). A ficha-síntese do acórdão continua a ser a única
fonte primária pública do acompanhamento.

### 8. Não-novidades registadas como tais

- A página oficial segue imóvel pela sexta leitura seguida
  em contagem, estrutura e palavras-chave (a excepção é a
  discrepância dos temas 8 e 9, §10.38.2, em aberto).
- O artigo da Silva Lopes segue com a actualização de
  08/12/2026, sem alteração.
- Tecflow (19/08/2025) — reciclagem da previsão caducada
  de "estreia em 2026"; BrasilBitcoin (actualização
  09/12/2026) — reciclagem da ronda 72, sem factos novos;
  JornalBits (22/11/2026) — data de cabeçalho não
  confirmada pela 4ª vez; Investidor10 (20/11/2026) e
  Blog do Bitcoin (nov/2026) — reciclagem, sem números
  novos.
- **Inovativos** — números novos de fonte única, **não
  citados como facto**: mercado de activos tokenizados
  "superando R$ 2,8 bilhões em janeiro de 2026" e
  "cresceu mais de 1.000% em doze meses"; custo anual de
  R$ 10 bi das ineficiências de registo e verificação de
  garantias (o mesmo "R$ 10 bi/ano" já assinalado como
  fonte única na ronda 82). A afirmação de que "o Banco
  Central finalizou a segunda fase do piloto Drex após
  quatro anos" é coerente com o estado conhecido.
- Nenhum comunicado novo do BCB sobre o Drex, nenhuma
  nova fase do piloto, nenhum alerta oficial sobre o
  golpe do falso "Drex".

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Página oficial do Piloto Drex (ao vivo, 10/12/2026 16h38–16h40) | Fases 1 e 2 "Encerrada"; relatório fase 2 "em construção" sem link; relatório fase 1 com link (PDF); sem "gravame", "2027", "Fase 3", "lançamento", "segundo semestre", "golpe", "fraude" ou "alerta"; "Notícias" com 4 itens; "Notas à imprensa" com 2 itens visíveis (4 elementos de ligação, 2 sem texto); 13 temas, 16 consórcios; sem data de publicação/atualização; aviso de erro de navegação na abertura, página já carregada, sem recarregamento; **frase dos temas 8 e 9 ("migraram para a Etapa 2, a ser iniciada em breve") ausente — busca por "Etapa 2" sem ocorrências** | BCB, lida diretamente (tarefa `browser-task:911fac48-4d3e-5b12-9941-adbcbcba1e0a`) |
| Data de cabeçalho de 19/11/2026 (JornalBits) | **Não confirmada pela 4ª vez** — a página não exibe data nenhuma nesta leitura; passa a ser tratada como provavelmente errada | JornalBits (22/11/2026) vs BCB (leitura ao vivo, 10/12/2026) |
| CEG — lista de integrantes | Declarado "10 titulares e 5 alternos" (inalterado); lista expandida com **9 nomes** (contados pela 1ª vez nesta ronda) | BCB, página oficial (leitura ao vivo, 10/12/2026) |
| 3º Encontro com o Mercado do GTT da CVM | **16/12/2026, quarta-feira, 9h–13h, São Paulo** (Insper); transmissão ao vivo no YouTube da CVM; programa da CVM datado de 09/12/2026; Ofício Circular CVM/SEP 8/2026, de 25/11/2026; Painel 2 (9h40) sobre o Piloto DLT com ABToken, ABcripto, B3 e Anbima; painel das 11h40 sobre acções tokenizadas | Let's Money (10/12/2026, 10h55 UTC); CVM (programa do encontro, 09/12/2026) |
| Piloto DLT — admissão da ABToken (re-verificação) | Redes das Propostas 1 e 2 admitidas; admissão "divulgada no fim de semana" (05–06/12/2026); testes de DvP **e de rejeição por insuficiência de fundos**; relatórios quinzenais; chave de auditoria da CVM | Brasil Inovador; BitNotícias; Cripto.press (06–07/12/2026) |
| Piloto DLT — ABcripto (re-verificação) | Redes admitidas; testes em Ethereum, XRP Ledger e Solana | Livecoins, via Let's Money (10/12/2026) |
| PL 4.212/2025 — data do voto da CDE | **Nova testemunha: 09/06/2026** (Blab, 11/06/2026); verificação de dia da semana: 09/06 terça-feira, 10/06 quarta-feira, 12/06 sexta-feira; contestos agora **09/06 vs 10/06 vs 12/06**, com 09/06 mais bem apoiado; data nos docs (10/06) **não corrigida** — ficha oficial por ler | Blab (11/06/2026); verificação de calendário nesta ronda |
| PL 3.341/2024 | Sem movimentação nova; API da Câmara indisponível (8ª vez) | Buscas; `dadosabertos.camara.leg.br` (`destination_unavailable`) |
| TCU Acórdão 288/2026 | 9ª busca sem registo público do primeiro relatório semestral do BCB | TCU, ficha-síntese; buscas |

Não verificado nesta ronda: a ficha oficial do PL 4.212/2025
(API da Câmara indisponível, 8ª falha); a ficha oficial do
PL 3.341/2024; o número da PEC; o número do PDL contra a
Resolução BCB 584/2026; o envio do primeiro relatório
semestral do BCB ao TCU; a data exacta da admissão das
redes da ABToken e da ABcripto (delimita-se a início de
dezembro de 2026); o texto primário da IN BCB 766 no DOU;
R$ 10 bi/ano, "50×" e "R$ 2,8 bi / +1.000%" (Inovativos):
fonte única, opinião; as datas de 2027/2028 para o Drex
(SoftPog, fonte única); a existência de um alerta oficial
sobre o golpe do falso "Drex" (nenhum localizado até
10/12/2026); se a frase dos temas 8 e 9 foi removida da
página oficial entre as 06h37 e as 16h38 de hoje ou se a
leitura da ronda 82 diferiu; se a lista do CEG sempre teve
9 nomes.

### Leituras para o projeto (não são factos novos, interpretação)

- O 3º Encontro do GTT é o primeiro evento datado do
  calendário da tokenização brasileira desde a Resolução
  CVM 249: o piloto DLT passa a ter uma data pública de
  prestação de contas (16/12, 9h40). Para o BankProof, o
  Painel 2 é a próxima fonte primária a ler — é nele que
  a CVM vai apresentar "as iniciativas concretas em
  desenvolvimento", e é dele que pode sair a primeira
  descrição oficial do que os testes de DvP e de chave de
  auditoria realmente demonstraram.
- A discrepância dos temas 8 e 9 é o aviso de método desta
  ronda — e o inverso do da ronda 82. Na ronda 82, o
  perigo era reclamar como novo o que já estava nos docs;
  aqui, o perigo é reclamar como removido o que pode ter
  sido mal lido. A página oficial muda por baixo da
  leitura: a frase "em execução desde setembro de 2024"
  desapareceu entre duas leituras do mesmo dia (08/12),
  por isso uma edição entre as 06h37 e as 16h38 de hoje
  não é implausível — mas também não é provada. **Uma
  discrepância entre duas leituras não é um facto até a
  terceira leitura decidir.**
- A contagem dos 9 nomes do CEG mostra o limite do método
  das rondas: cinco leituras registaram o total declarado
  sem nunca contar a lista. O que não se conta não se
  verifica — e a próxima volta deve contar de novo, para
  saber se 9 é o estado estável da lista.
- O contraste institucional continua a apertar-se a favor
  da CVM — e agora com calendário: enquanto o Drex soma
  a sexta leitura seguida sem alteração, a CVM tem norma
  publicada, testes a correr, relatórios quinzenais e um
  encontro marcado com transmissão pública. O Drex deixou
  de ser o relógio da tokenização brasileira; é agora um
  projecto entre outros, e atrasado — e a sua próxima
  data pública é a de um evento da CVM, não a sua.

### Referências desta secção

- Banco Central do Brasil (2026), *Piloto Drex* —
  `bcb.gov.br/estabilidadefinanceira/piloto-drex`, lida
  directamente em 10/12/2026, 16h38–16h40 -03 (tarefa
  `browser-task:911fac48-4d3e-5b12-9941-adbcbcba1e0a`).
- Let's Money (10/12/2026, 10h55 UTC), "CVM promove 3º
  Encontro com o Mercado do GT de Tokenização" — programa
  da CVM datado de 09/12/2026; Ofício Circular CVM/SEP
  8/2026, de 25/11/2026.
- Brasil Inovador (07/12/2026), "ABToken entra no Programa
  Piloto DLT da CVM com testes para liquidação no mercado
  de capitais"; BitNotícias (06/12/2026), "CVM admite redes
  de teste da ABToken para testar liquidação de ativos
  tokenizados e operações confidenciais"; Cripto.press
  (07/12/2026), "ABToken entra no piloto DLT da CVM para
  testar liquidação de ativos tokenizados".
- Blab (11/06/2026), "Brazil's Congress Approves Privacy
  Bill for Future Digital Currency" — aprovação do
  PL 4.212/2025 na CDE datada de 09/06/2026.
- JornalBits (22/11/2026), "O que é o Drex e quando começa:
  real digital do BC segue sem data" — data de cabeçalho
  de 19/11/2026, não confirmada pela 4ª vez.
- Silva Lopes Advogados (actualizado 08/12/2026), "Drex: o
  que é o real digital e em que fase está em 2026" —
  re-checado, sem alteração.
- Inovativos (2026), "O Brasil tem a infraestrutura. Falta
  o arcabouço e a tokenização pode ser o caminho para juros
  mais baixos" — números de fonte única, não citados como
  facto (ver §10.38, "Não-novidades").
- Tribunal de Contas da União (2026), Acórdão
  288/2026-Plenário — ficha-síntese, 9ª busca sem registo
  do primeiro relatório semestral.
- Log da ronda: `docs/research/2026-12-10-round-92.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (a) Evento novo datado — 3º Encontro com
o Mercado do GTT da CVM, 16/12/2026, com o Piloto DLT na
pauta (programa da CVM de 09/12/2026; notícia de
10/12/2026); (c) nova testemunha independente contestando
um facto registado — Blab (11/06/2026) data o voto da CDE
no PL 4.212/2025 de 09/06/2026, contra o 10/06 registado
na §10.10. Esta ronda PODE ser proposta para um lote de
upload, nomeando estes factos.

## 10.40 Décima primeira volta MED/SPI (dez/2026): nenhum mês novo — mas a quarta revisão em massa (171 campos, todos para cima); a série volta exactamente ao instantâneo da ronda 81; série diária sem dia novo e sem revisão

Décima primeira volta da fila original, actualizando a ronda
91 (décima volta). Re-coleta directa na fonte primária
(BCB/Olinda) em 11/12/2026, ~01h40–01h45 -03 (04h40–04h45
UTC). **FATO NOVO: SIM** — quarta onda de revisão da série
mensal (valores alterados face à última coleta): 171 campos,
todos para cima, e a série volta **exactamente** ao
instantâneo da ronda 81 (0 campos diferentes). Esta ronda
PODE ser proposta para um lote de upload, nomeando estes
factos.

### 1. Série mensal do MED — 58 meses, quarta revisão em massa: 171 campos, todos para cima, retorno exacto à ronda 81

`EstatisticasFraudesPix`, jan/2022–out/2026, 58 meses,
comparação campo a campo contra o arquivo da ronda 91:
**171 campos diferentes, todos para cima** — a quarta onda
de revisão (a primeira foi a ronda 51: 141 campos; a
segunda, a ronda 61: 186 campos; a terceira, a ronda 91:
171 campos; as três para baixo). Nenhum mês novo (nov/2026
continua por publicar; divulgação esperada 28/12/2026, ver
§10.30). Os quatro arquivos brutos desta ronda estão em
`hidden_files/` (goal workspace);
`spi_disponibilidade`, `spi_interrupcoes` e
`pix_liquidados_spi_diario` têm SHA-256 **idênticos** aos da
ronda 91; só o arquivo do MED mudou (ver log da ronda,
`docs/research/2026-12-11-round-101.md`).

O facto que distingue esta onda das três anteriores: ela
**desfaz exactamente a terceira**. Comparação campo a campo
da coleta desta ronda contra o arquivo da **ronda 81**:
**0 campos diferentes** — a série, tal como o Olinda a
serve hoje, é byte a byte a mesma nos valores que a coleta
de 10/12/2026 às ~05h36 -03. A repartição da onda é a
mesma da terceira, invertida: as **marcações** foram
revistas em **todos os 58 meses** (usuários marcados e
chaves marcadas, sempre para cima — de +1 a +2.267 usuários
por mês e de +2 a +3.178 chaves por mês; o maior movimento
é set/2026: +2.267 usuários, +3.178 chaves — exactamente o
inverso do maior corte da terceira onda), enquanto contagens
e valores só mudaram em 10 meses (contestados), 7
(rejeitadas) e 6 (aceitas, valor aceito, devoluções parciais
e residual), 2 (saldo insuficiente) e 1 (conta encerrada;
devolução integral). Totais jan–out/2026 revistos:

| Item (jan–out/2026) | Ronda 91 | Ronda 101 (revisto) | Δ |
|---|---|---|---|
| Contestados | 31.665.017 | **31.665.057** | +40 |
| Aceitas | 2.876.351 | **2.876.366** | +15 |
| Rejeitadas | 28.788.673 | **28.788.698** | +25 |
| Valor aceito | R$ 6.488.329.239,15 | **R$ 6.488.387.531,41** | +R$ 58.292,26 |
| Devolvido (integral + parcial) | R$ 855.095.273,90 | **R$ 855.104.340,00** | +R$ 9.066,10 |
| Usuários marcados | 918.127 | **923.304** | +5.177 |
| Chaves marcadas | 909.404 | **915.138** | +5.734 |
| Taxa de rejeição | 90,92% | **90,92%** | 0 |
| Valor médio por aceita | R$ 2.255,75 | **R$ 2.255,76** | +R$ 0,01 |

Out/2026 revisto: contestados 4.072.666 → **4.072.685**
(+19); aceitas 350.144 → **350.152** (+8); rejeitadas
3.722.522 → **3.722.533** (+11); valor aceito
R$ 775.656.420,42 → **R$ 775.703.441,68** (+R$ 47.021,26);
usuários marcados 95.613 → **95.914** (+301); chaves
marcadas 98.268 → **98.638** (+370). `PercentualdeDevolucao`
(11,38%) e aceitas por 100 mil (4,753) não revistos. Na
série inteira (58 meses), os marcados voltam de 4.527.417
para **4.549.440** usuários (+22.023) e de 4.719.971 para
**4.746.346** chaves (+26.375) — os valores da ronda 81.

As identidades contabilísticas **sobrevivem à quarta
revisão**: contestados = aceitos + rejeitados continua
exacta em 55/58 meses (mesmas três excepções: fev/2026 −1,
abr/2026 −4, mai/2026 −2); a identidade do valor aceito
continua exacta ao cêntimo nos 58 meses (devolvido
integral + devolvido parcial + saldo insuficiente + conta
encerrada + motivos diversos + residual não devolvido).
O período inteiro fica em R$ 28,32 bi aceitos /
R$ 2,67 bi devolvidos, **9,44%** — inalterado ao nível
arredondado.

**Leitura — as ondas oscilam; a "limpeza" enfraquece.**
Três ondas seguidas para baixo sugeriam uma limpeza
progressiva das marcações; a quarta onda, para cima e com
reversão exacta, não cabe nessa leitura. Duas hipóteses
ficam em aberto, e a API sozinha não as distingue: (a) o
BCB republicou a série na versão anterior à terceira onda
(ou seja, a terceira onda foi ela própria revertida); (b)
a coleta da ronda 91 apanhou um instantâneo transitório ou
parcial (réplica dessincronizada, re-ingestão a meio). O
que fica registado como facto: o instantâneo da ronda 91
difere de **ambos** os seus vizinhos (81 e 101), que são
idênticos entre si; a série, hoje, é a da ronda 81. A
contagem de ondas mantém-se (quarta onda), mas o padrão
passa a ler-se como **instabilidade do instantâneo**, não
como revisão monótona — e qualquer análise que use a série
mensal do MED deve citar a data da coleta, porque dois
instantâneos com um dia de diferença podem diferir em 171
campos e depois voltar a coincidir.

### 2. SPI — sem dia novo e sem revisão; disponibilidade e interrupções idênticas

`PixLiquidadosAtual`: **2.228 dias**, 03/11/2020–09/12/2026
— o dia **10/12/2026 ainda não publicado** às 01h43 -03, e
**nenhuma revisão** nos 2.228 dias (SHA-256 idêntico ao da
ronda 91; é a segunda coleta seguida sem revisão diária,
depois da terceira revisão detectada na ronda 91).
Dez/2026 parcial (1–9 dez) inalterado: **2.512.773.210 Pix,
R$ 1,19 tri**. Nov/2026 inalterado: 7.278.057.906 Pix,
R$ 3,26 tri. Jan–nov/2026: 76.297.896.803 Pix, R$ 33,34 tri.
Recorde diário 04/12/2026 confirmado: 330.506.576 Pix,
R$ 188,19 bi, média R$ 569,39.

`PixDisponibilidadeSPI`: 69 meses, fev/2021–out/2026,
**idêntica** (SHA-256 idêntico ao da ronda 91); último dado
out/2026, 99,99176%. `PixInterrupcaoSPI`: só o evento de
22/08/2026, 10m55s (+ TOTAL) — **idêntica**; nenhuma
interrupção nova.

### 3. Imprensa secundária — sem números novos; os instantâneos divergentes voltam às distâncias da ronda 81

O ecarts (05/12/2026) mantém os mesmos valores exactos
(31.665.351 / 2.876.409 / 28.788.949), agora **294 / 43 /
251 acima** da coleta actual (eram 334 / 58 / 276) — as
distâncias voltam às da ronda 81. O número da Silverguard
(31.665.635) fica agora **578 acima** da coleta actual (era
618). Os números de set/2026 do ouviram.com.br voltam aos
valores da ronda 81: usuários marcados 91.137 contra
**87.621** actuais (eram 87.215); chaves 93.100 contra
**89.013** (eram 88.524); aceitas 274.856 contra
**274.806** (eram 274.802). Novas sindicações do estudo
Silverguard (seucreditodigital.com.br, ~09/12/2026;
guardardinheiro.com.br, ~08/12/2026, via Tribuna do Sertão
/ Agência O Globo) repetem os mesmos números já registados
no §10.27 — projeção 38.997.082 pedidos em 2026, 3.468.282
aceitos, ~R$ 7,9 bi, 8,9%; prejuízo médio R$ 1.960 por
vítima (PJ R$ 3.400, PF R$ 1.890); contas CNPJ receberam
66,4% dos destinos; recorde de 04/12 — sem números novos.
O King Brazil (recorde de 04/12 + agenda do Fórum Pix)
também não traz números novos; a agenda de 2027 já está no
§10.12. Nenhum comunicado novo do BCB sobre MED ou SPI.

As checagens cruzadas **reproduzem-se exactamente** contra
a série restaurada: saldo insuficiente jan–out/2026
R$ 3,04 bi / **46,91%** do valor aceito; bloqueio cautelar
devolvido R$ 1,47 bi; devolvido pelo MED **13,18%** do valor
aceito. Pardi e Morais (jan–set/2026): devolvido
R$ 766,8 mi / 13,42%, conta encerrada R$ 139 mi e motivos
diversos R$ 476,7 mi reproduzem-se exactamente. A janela
O Povo+ (jan/2022–abr/2026) fica em R$ 24,49 bi aceitos /
9,01% devolvidos (directo: R$ 24.493.938.280,39 /
R$ 2.207.727.196,17) — inalterada ao nível arredondado e
continua sem reproduzir exactamente os R$ 24,52 bi / 8,9%
do O Povo+; fica como não verificado.

### 4. Método — a consulta sem paginação continua a devolver HTTP 200

A consulta **sem** paginação ao Olinda continua a devolver
HTTP 200 com o payload completo (62.578 bytes, 58 registos,
mesmo conjunto de `AnoMes` que o arquivo paginado desta
ronda) — comportamento inalterado desde a ronda 81. A regra
de paginar sempre com `$top` mantém-se: é a forma que
funcionou nos três estados observados do servidor (200,
500, 200). O OData continua a devolver os registos sem
ordem; a análise ordenou por `AnoMes` antes de comparar e
totalizar.

### Referências desta secção

- Banco Central do Brasil (2026), *EstatisticasFraudesPix*
  (Olinda, `Pix_DadosAbertos`), `PixDisponibilidadeSPI`,
  `PixInterrupcaoSPI` e `PixLiquidadosAtual` (Olinda, `SPI`)
  — consultados directamente na API do BCB em 11/12/2026,
  ~01h40–01h45 -03. Arquivos brutos em `hidden_files/`
  (goal workspace): `med_fraudes_2026-12-11_round101.json`
  (SHA-256 `f2f762c7f26de3bf76539bb14494a9b4183b4cddfe453e4102fd179448c7f4af`),
  `spi_disponibilidade_2026-12-11_round101.json`
  (SHA-256 `12793fe285687df8da0ccffb85857968fa09b1f87c26aee17c3c1aadff1238ef`,
  idêntico à ronda 91),
  `spi_interrupcoes_2026-12-11_round101.json`
  (SHA-256 `11a78425f739096cad59b1fe84d2456aa29e0ecfbed361d2d0698d64c1073d91`,
  idêntico à ronda 91),
  `pix_liquidados_spi_diario_2026-12-11_round101_full.json`
  (SHA-256 `8eb700ff34df235f59e2affac01e78654b1d46de1b09f3b548cd0370251bea81`,
  idêntico à ronda 91).
- ecarts.com.br (05/12/2026), "Devolução do Pix Dobra em
  2026, Mas 91% dos Pedidos São Negados" — valores exactos
  re-checados nesta ronda (31.665.351 / 2.876.409 /
  28.788.949), sem alteração.
- Silverguard (2026), 4ª edição da pesquisa *Golpes com
  Pix* (via Agência O Globo, 07/12/2026) — novas
  sindicações re-checadas: seucreditodigital.com.br
  (~09/12/2026) e guardardinheiro.com.br (~08/12/2026);
  mesmos números, sem novidade.
- Log da ronda: `docs/research/2026-12-11-round-101.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (b) Valores alterados face à última
coleta — quarta revisão em massa da série mensal do MED
(171 campos, todos para cima), com retorno exacto ao
instantâneo da ronda 81. Esta ronda PODE ser proposta para
um lote de upload, nomeando estes factos.

## 10.41 Décima primeira volta Drex (dez/2026): Agenda Regulatória 2027 da CVM (02/12); a frase dos temas 8 e 9 não está na página — terceira leitura decide e a §10.35 é corrigida; CEG com 9 nomes confirmados estáveis

Décima primeira volta da fila original, actualizando a ronda
92 (décima volta). Leitura ao vivo da página oficial em
11/12/2026, 02h37–02h39 -03 (05h37–05h39 UTC), tarefa do
navegador `browser-task:2cf17fdd-e80c-5217-9cbc-2b2220c7b081`.
**FATO NOVO: SIM** — (a) publicação datada nova: a Agenda
Regulatória 2027 da CVM, publicada em 02/12/2026, 15h44, com
a tokenização e a Resolução CVM 249 como entrega do GTT;
(d) correcção da §10.35: a frase dos temas 8 e 9
("migraram para a Etapa 2, a ser iniciada em breve") não
consta da página oficial — a terceira leitura decide a
discrepância aberta na ronda 92; (e) fecho de um item em
aberto: a segunda contagem da lista do CEG devolve os
mesmos 9 nomes da ronda 92 — 9 é o estado estável. Esta
ronda PODE ser proposta para um lote de upload, nomeando
estes factos.

### 1. Página oficial do Piloto Drex — leitura ao vivo, 11/12/2026, 02h37–02h39 -03

Sétima leitura seguida sem alteração de texto, contagem ou
estrutura desde 08/12, 15h37 — com **uma correcção**
(ver §10.41.2). Fases 1 e 2 "Encerrada"; relatório da fase 2
"em construção" sem link; relatório da fase 1 com link
(PDF); sem "gravame", "2027", "Fase 3", "lançamento",
"segundo semestre", "golpe", "fraude" ou "alerta";
"Notícias" com 4 itens; "Notas à imprensa" com 2 itens
visíveis (4 elementos de ligação, 2 sem texto); 13 temas,
16 consórcios (ABBC, ABC, B3, BB, Bradesco, BTG, BV, Caixa,
Inter, Itaú, MB, Nubank, Santander, SFCoop, TecBan e
XP-Visa); CEG com 10 titulares e 5 alternos (declarado);
sem data de publicação/atualização em parte visível nenhuma
— a data de cabeçalho de 19/11/2026 (JornalBits) **não se
confirma pela 5ª vez** e mantém-se tratada como
provavelmente errada, não como facto em disputa. Todas as
seis secções recolhíveis expandidas e lidas; sem links
externos clicados nem ficheiros descarregados.

### 2. Discrepância resolvida — a frase dos temas 8 e 9 não está na página; correcção da §10.35

A ronda 82 registou como texto novo, com as secções
expandidas, que "os temas 8 e 9, que representam,
respectivamente, as transações com debêntures e com ativos
do agronegócio, migraram para a Etapa 2, a ser iniciada em
breve". A ronda 92 não encontrou a frase e deixou a
discrepância em aberto. **Esta leitura decide: a frase não
está na página.** A busca por "Etapa 2" e por "migraram" em
toda a página (secções expandidas) devolveu zero
ocorrências — a segunda leitura consecutiva com esse
resultado (10/12/2026, 16h38, e 11/12/2026, 02h37). O
parágrafo actual dos temas 8 e 9 diz, literalmente: "Os
temas 8 e 9, que representam, respectivamente, as transações
com debêntures e com ativos do agronegócio, foram
selecionados pela Comissão de Valores Mobiliários (CVM) em
parceria com o BC no âmbito do Piloto Drex." **Correcção
aplicada:** a §10.35 fica corrigida — a frase não consta da
página oficial em duas leituras consecutivas; ou a página
foi editada entre as 06h37 e as 16h38 de 10/12/2026, ou a
leitura da ronda 82 diferiu — as leituras disponíveis não
distinguem as duas hipóteses, e o registo diz isso.
**Observação sem resolução:** a paráfrase da ronda 92 do
mesmo parágrafo dizia "em parceria com a B3, para
integrarem a lista de ativos a serem testados na segunda
fase do Piloto Drex" — as duas leituras citam o parágrafo
com palavras diferentes; podem ser parágrafos distintos da
página. Fica registado o verbatim desta leitura, sem
reclamar que a paráfrase da ronda 92 estava errada.

### 3. CEG — 9 nomes é o estado estável; a divergência passa a facto registado

A composição declarada segue "um total de 10 titulares e
5 alternos", com o coordenador indicado pela chefia do
Deban. A lista expandida de integrantes foi contada pela
segunda vez: **os mesmos 9 nomes da ronda 92** — Fabio
Araujo (Coordenador, Departamento de Operações Bancárias e
de Sistema de Pagamentos), Ângelo José Mont Alverne Duarte
(Secretaria-Executiva), Caio Moreira Fernandes e Haroldo
Jayme Martins Froes Cruz (Departamento de Tecnologia da
Informação), José Roberto Brasileiro de Siqueira e Marcus
Antônio Sucupira (Departamento de Operações do Mercado
Aberto), Mardilson Fernandes Queiroz (Departamento de
Regulação do Sistema Financeiro), Ricardo Pereira de
Araujo (Departamento de Competição e de Estrutura do
Mercado Financeiro) e Rogério Antônio Lucca (Departamento
de Operações Bancárias e de Sistema de Pagamentos).
**Fecha o item em aberto da ronda 92:** 9 é o estado
estável da lista, e a divergência de 6 nomes face ao total
declarado (15) passa a facto registado, não a observação
pendente. Não é uma acusação — pode ser uma vacância, uma
lista desactualizada ou nomes por indicar — mas é o tipo de
divergência que uma prova pública teria de detectar e
registar, não de alisar.

### 4. CVM — Agenda Regulatória 2027, publicada em 02/12/2026

Publicação datada nova (critério (a) do gate), ausente de
todas as rondas e dos docs até esta volta. A CVM lançou em
**02/12/2026, 15h44**, a **Agenda Regulatória 2027**, com a
lista de prioridades normativas nas áreas de mercado e
contabilidade para o próximo ano (CVM, gov.br, lida
integralmente). Normas de mercado a editar: ajustes na
Resolução CVM 44 (factos relevantes), nova regra para
substituir a Resolução CVM 88 (reforma do *crowdfunding* de
investimento), ajustes em anexos da Resolução CVM 175
(FIP, FIF, FII) e revisão da Resolução CVM 45 (denúncias).
A secção "O caminho da tokenização" apresenta o Grupo de
Trabalho de Tokenização (GTT) e afirma que "a principal
entrega do GT culminou na edição da Resolução 249, que
criou o Programa Piloto DLT CVM". Destaques de 2026: as
Resoluções CVM 240 (FIDC), 250 e 251 (consultoria e
agências de classificação de risco) e 242 (CPC Revisão 29);
reestruturação interna (Resoluções 239, 241, 246 e 248;
criação das superintendências SDI e SMD e da divisão
DITEC). O presidente Otto Lobo: "A modernização do mercado
de capitais não é uma escolha, é uma necessidade diante das
transformações que já estão em curso. A tokenização, as
novas tecnologias e a evolução dos modelos de negócio
exigem uma regulação capaz de acompanhar esse movimento".
É a primeira publicação datada nova sobre tokenização
desde a Resolução CVM 249 (14/10/2026) — e nenhuma das
prioridades de 2027 nomeadas na agenda é o Drex.

### 5. Piloto DLT — re-verificação da admissão da ABcripto (CEVIU)

CEVIU Cripto (09/12/2026) confirma a admissão das redes da
ABcripto no Piloto DLT — testes em Ethereum, XRP Ledger e
Solana; execução por VERT, Atlas e BRL1; CVM com acesso de
leitura às redes e relatórios periódicos; testes de 60 dias,
prorrogáveis por 30; ao final, o Comitê Gestor apresenta ao
Colegiado um documento com resultados, riscos e
recomendações. **Re-verificação, não facto novo**: os
executores (VERT, Atlas, BRL1) já estavam registados na
§10.38.

### 6. Não-novidades desta volta

- **3º Encontro com o Mercado do GTT (16/12/2026)**:
  re-verificado (Let's Money, 10/12/2026) — sem facto novo;
  é a próxima fonte primária a acompanhar (Painel 2, 9h40,
  sobre o Piloto DLT).
- **Silva Lopes Advogados** (actualização 08/12/2026):
  sem alteração; estado do Drex em dezembro de 2026
  inalterado.
- **TCU, Acórdão 288/2026-Plenário**: 10ª busca sem
  registo público do primeiro relatório semestral do BCB
  (rondas 15, 24, 32, 42, 52, 62, 72, 82, 92 e 102).
- **PL 4.212/2025**: sem movimentação nova; API da Câmara
  indisponível pela 9ª vez (`destination_unavailable`); o
  contestos da data do voto da CDE mantém-se 09/06 vs
  10/06 vs 12/06, com 09/06 como o candidato mais bem
  apoiado (ver §10.38.6). **PL 3.341/2024**: sem
  movimentação nova. A audiência da CFT de 10/12/2026 já
  estava registada na ronda 93 (sem votação, sem nova
  regra).
- **Tecflow** (19/08/2025): reciclagem da previsão
  caducada de "estreia em 2026". **Coinliva** (dez/2026):
  afirma "DREX [...] esperado para lançamento ainda em
  2026", contrariada pela página oficial e pela Silva
  Lopes, sem fonte — não é facto. **JornalBits**
  (22/11/2026): data de cabeçalho de 19/11/2026 não
  confirmada pela 5ª vez. **Inovativos** (2026): números
  de fonte única (R$ 2,8 bi, +1.000%, R$ 10 bi/ano), não
  citados como facto.

### 7. Valores verificados nesta volta

| Item | Valor | Fonte |
|---|---|---|
| Página oficial do Piloto Drex (ao vivo, 11/12/2026 02h37–02h39) | Fases 1 e 2 "Encerrada"; relatório fase 2 "em construção" sem link; relatório fase 1 com link (PDF); sem "gravame", "2027", "Fase 3", "lançamento", "segundo semestre", "golpe", "fraude" ou "alerta"; "Notícias" com 4 itens; "Notas à imprensa" com 2 itens visíveis (4 elementos de ligação, 2 sem texto); 13 temas, 16 consórcios; sem data de publicação/atualização; **frase dos temas 8 e 9 ("migraram para a Etapa 2, a ser iniciada em breve") ausente — busca por "Etapa 2" e por "migraram" sem ocorrências (2ª leitura consecutiva)** | BCB, lida diretamente (tarefa `browser-task:2cf17fdd-e80c-5217-9cbc-2b2220c7b081`) |
| CEG — lista de integrantes | Declarado "10 titulares e 5 alternos" (inalterado); lista expandida com **9 nomes — os mesmos da ronda 92**; **9 é o estado estável; divergência de 6 nomes face ao declarado passa a facto registado** | BCB, página oficial (leitura ao vivo, 11/12/2026) |
| Data de cabeçalho de 19/11/2026 (JornalBits) | **Não confirmada pela 5ª vez** — a página não exibe data nenhuma nesta leitura; tratada como provavelmente errada | JornalBits (22/11/2026) vs BCB (leitura ao vivo, 11/12/2026) |
| Agenda Regulatória 2027 da CVM | **Publicada 02/12/2026, 15h44**; prioridades normativas de mercado e contabilidade para 2027; secção "O caminho da tokenização": GTT e Resolução CVM 249 (Piloto DLT) como principal entrega; ajustes previstos nas Resoluções CVM 44, 88 (nova regra), 175 (anexos) e 45 | CVM, gov.br (fonte primária, lida integralmente) |
| 3º Encontro com o Mercado do GTT da CVM | **16/12/2026, quarta-feira, 9h–13h, São Paulo** (Insper); transmissão ao vivo no YouTube da CVM; programa da CVM datado de 09/12/2026; Painel 2 (9h40) sobre o Piloto DLT — re-verificação, sem facto novo | Let's Money (10/12/2026, 10h55 UTC); CVM (programa do encontro, 09/12/2026) |
| Piloto DLT — admissão da ABcripto (re-verificação) | Redes admitidas; testes em Ethereum, XRP Ledger e Solana; execução VERT, Atlas e BRL1; CVM com acesso de leitura + relatórios periódicos; 60 dias, prorrogáveis por 30 — tudo já registado na §10.38 | CEVIU (09/12/2026); Livecoins; TechCripto; Symplexia |
| PL 4.212/2025 | Sem movimentação nova; API da Câmara indisponível (9ª vez); contestos da data do voto da CDE mantém-se 09/06 vs 10/06 vs 12/06 | Buscas; `dadosabertos.camara.leg.br` (`destination_unavailable`) |
| PL 3.341/2024 | Sem movimentação nova | Buscas |
| TCU Acórdão 288/2026 | 10ª busca sem registo público do primeiro relatório semestral do BCB | TCU, ficha-síntese; buscas |

Não verificado nesta volta: a ficha oficial do PL 4.212/2025
(API da Câmara indisponível, 9ª falha); a ficha oficial do
PL 3.341/2024; o número da PEC; o número do PDL contra a
Resolução BCB 584/2026; o envio do primeiro relatório
semestral do BCB ao TCU; a data exacta da admissão das
redes da ABToken e da ABcripto; o texto primário da IN BCB
766 no DOU; R$ 10 bi/ano, "50×" e "R$ 2,8 bi / +1.000%"
(Inovativos): fonte única, opinião; as datas de 2027/2028
para o Drex (SoftPog, fonte única); a data de cabeçalho da
página oficial (o JornalBits afirma 19/11/2026; as leituras
ao vivo de 09/12, 10/12 (duas) e 11/12 não encontram data
nenhuma — 5ª não-confirmação); a existência de um alerta
oficial sobre o golpe do falso "Drex" (nenhum localizado
até 11/12/2026); se a frase dos temas 8 e 9 foi removida
da página oficial entre as 06h37 e as 16h38 de 10/12/2026
ou se a leitura da ronda 82 diferiu; se a paráfrase da
ronda 92 do parágrafo dos temas 8 e 9 e o verbatim desta
ronda são o mesmo parágrafo ou dois parágrafos distintos.

### Leituras para o projecto (não são factos novos, são interpretação)

- A Agenda Regulatória 2027 é a primeira publicação
  datada nova sobre tokenização desde a Resolução CVM 249
  (14/10/2026): a CVM passa a ter um documento de 2027
  que nomeia a tokenização como eixo de modernização, com
  o Piloto DLT como entrega do GTT. Para o BankProof, é o
  primeiro documento oficial que coloca a tokenização
  brasileira num horizonte de 2027 com prioridades
  normativas nomeadas (Res. 44, 88, 175, 45) — e nenhuma
  delas é o Drex. O Drex continua sem data; a tokenização
  avança por outra via, com outro regulador e outro
  calendário.
- A resolução da discrepância dos temas 8 e 9 é um
  resultado de método, não só de conteúdo: duas leituras
  consecutivas com zero ocorrências de "Etapa 2" bastam
  para corrigir o registo, mas não distinguem edição da
  página de erro de leitura — e a honestidade do registo
  exige dizer isso. A lição que fica para as próximas
  voltas: quando uma leitura regista texto novo que
  nenhuma leitura anterior tinha, a volta seguinte deve
  re-verificar antes de o tratar como facto estabelecido
  (foi o que a ronda 92 fez bem ao deixar a discrepância
  em aberto).
- O CEG com 9 nomes estáveis contra 15 declarados deixa
  de ser uma curiosidade de contagem e passa a ser um
  facto registado sobre a governação do piloto: a página
  oficial do projecto apresenta um comité cuja lista
  pública não fecha com o total declarado.
- O contraste institucional continua a apertar-se a favor
  da CVM — e agora com documento de 2027: enquanto o
  Drex soma a sétima leitura seguida sem alteração, a CVM
  tem norma publicada, testes a correr, relatórios
  quinzenais, um encontro marcado com transmissão pública
  e agora uma agenda regulatória para 2027. O Drex deixou
  de ser o relógio da tokenização brasileira; é agora um
  projecto entre outros, e atrasado — e a sua próxima
  data pública é a de um evento da CVM (16/12), não a
  sua.

### Referências desta secção

- Banco Central do Brasil (2026), *Piloto Drex* —
  `bcb.gov.br/estabilidadefinanceira/piloto-drex`, lida
  directamente em 11/12/2026, 02h37–02h39 -03 (tarefa
  `browser-task:2cf17fdd-e80c-5217-9cbc-2b2220c7b081`).
- Comissão de Valores Mobiliários (02/12/2026, 15h44),
  "CVM divulga Agenda Regulatória com prioridades
  normativas para 2027" — `gov.br/cvm`, lida integralmente.
- Let's Money (10/12/2026, 10h55 UTC), "CVM promove 3º
  Encontro com o Mercado do GT de Tokenização" — programa
  da CVM datado de 09/12/2026; Ofício Circular CVM/SEP
  8/2026, de 25/11/2026.
- CEVIU Cripto (09/12/2026), newsletter — admissão das
  redes da ABcripto no Piloto DLT; execução VERT, Atlas e
  BRL1.
- JornalBits (22/11/2026), "O que é o Drex e quando começa:
  real digital do BC segue sem data" — data de cabeçalho
  de 19/11/2026, não confirmada pela 5ª vez.
- Silva Lopes Advogados (actualizado 08/12/2026), "Drex: o
  que é o real digital e em que fase está em 2026" —
  re-checado, sem alteração.
- Tribunal de Contas da União (2026), Acórdão
  288/2026-Plenário — ficha-síntese, 10ª busca sem registo
  do primeiro relatório semestral.
- Log da ronda: `docs/research/2026-12-11-round-102.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (a) Publicação datada nova — Agenda
Regulatória 2027 da CVM, 02/12/2026, com a tokenização e a
Resolução CVM 249 como entrega do GTT; (d) correcção de um
erro nos docs — a frase dos temas 8 e 9 ("migraram para a
Etapa 2") não consta da página oficial, terceira leitura
decide e a §10.35 é corrigida; (e) fecho de um item em
aberto — segunda contagem do CEG confirma 9 nomes estáveis.
Esta ronda PODE ser proposta para um lote de upload,
nomeando estes factos.

## 10.42 Décima segunda volta SGS (dez/2026): nenhum mês novo nos agregados — décima segunda coleta seguida idêntica; a remuneração diária da poupança avança um dia; o novo direcionamento da poupança (Res. CMN 5.255/2025) entra em vigor em 01/01/2027 e muda a leitura do compulsório

Fonte primária: **Banco Central do Brasil, SGS**, séries
consultadas directamente na API do BCB
(`api.bcb.gov.br/dados/serie/bcdata.sgs.{código}/dados/ultimos/{N}`)
em 11/12/2026, ~10h37 -03 (13h37 UTC). Log completo da ronda:
`docs/research/2026-12-11-round-110.md`. Esta secção abre a
décima segunda volta da fila original (rondas 100–109 fecharam
a décima primeira).

### 1. Agregados — nenhum mês novo, nenhuma revisão

A última observação de todas as séries de agregados continua a
ser **out/2026**, idêntica às rondas 70, 80, 90 e 100 (décima
segunda coleta seguida idêntica): base restrita (1788)
438.019.276; M1 (27791) 650.687.929; M2 (27810) 7.910.949.081;
M3 (27813) 14.266.116.876; M4 (27815) 16.173.898.265 (R$ mil,
fim de período); multiplicador K (7534) 1,47. A série 27841
(M1 com ajuste sazonal) continua parada em 01/09/2026
(650.724.890), um mês atrás das restantes. Nenhuma nota de
imprensa nova de Estatísticas Monetárias e de Crédito foi
localizada — a última continua a ser a de 27/11/2026 (dados de
outubro); a data da divulgação de novembro continua sem
confirmação oficial (expectativa de 28/12, por confirmar).

### 2. Séries diárias da poupança — 23 parada em 13/11; a 25 avança um dia

A série 23 (saldo) continua a parar em **13/11/2026**
(1.004.828.348,00), sem dia novo — quase um mês atrás da
divulgação mensal de novembro (09/12/2026). A série 25
(remuneração diária) **avançou um dia** desde a ronda 100:
última observação **10/12/2026, 0,6447** (período
10/12/2026–10/01/2027), contra 09/12/2026, 0,6697, na ronda
100. O frescor continua a ser propriedade da série, não da
base (§10.29, §10.39): dentro da mesma família "poupança
diária", uma série está a um dia e outra a quase um mês.

### 3. Novo direcionamento da poupança — vigência 01/01/2027 (primeira entrada nos docs)

A poupança é um componente do M2 e a sua regra de
direcionamento muda dentro de três semanas — e ainda não
constava dos docs. O quadro verificado nesta ronda:

- **Resolução CMN nº 5.255, de 10/10/2025** (DOU Extra
  194-A, 10/10/2025), que altera a Resolução CMN nº
  4.676/2018: o núcleo do novo modelo de direcionamento
  obrigatório dos recursos de poupança entra em vigor em
  **01/01/2027** (art. 4º, III). A exigência passa de pelo
  menos 65% da base em crédito imobiliário para **100% da
  base, com transição gradual** (o Voto 134/2025-BCB, §61,
  estima o percentual efetivo inicial muito próximo dos
  atuais 65%, subindo à medida que o compulsório e a parcela
  livre encolhem); pelo menos 80% em operações nas condições
  do SFH; contratos novos de 2027 contam por valor nominal
  vezes um fator, em contas de controle (art. 19-A), e a
  carteira de dez/2026 pelo valor contábil bruto até vencer
  (art. 25-G). O teto do imóvel no SFH já subiu, desde
  10/10/2025, de R$ 1,5 mi para **R$ 2,25 mi**; o custo
  efetivo máximo no SFH continua em 12% a.a. + TR.
- **Compulsório da poupança**: a alíquota registada em
  §10.29.1 é 20% (quadro-resumo do BCB atualizado em
  24/11/2026), mas com **dedução facultativa** do valor
  nominal de operações de crédito imobiliário novas
  (Res. BCB nº 188/2022, art. 6º-A, alterada pela Res. BCB
  nº 512/2025): até **5% da base** até o período de cálculo
  encerrado em 31/12/2026, acrescidos de **1,5 p.p. ao ano**
  a partir de jan/2027. Ou seja, a alíquota efetiva do
  compulsório sobre a poupança passa a ser uma função da
  originação de crédito imobiliário de cada instituição —
  não um número único.
- **Reporte**: a Instrução Normativa BCB nº 765, de
  21/07/2026, atualiza os procedimentos de prestação de
  informações do direcionamento (novos CodItens e contas de
  controle segregadas para operações a partir de
  01/01/2027; posição de dez/2026 nas regras de transição),
  com vigência a partir de 01/02/2027, revogando a IN BCB
  nº 692/2025.
- O governo estimou, no lançamento (10/10/2025), R$ 111 bi
  de recursos para o crédito habitacional no primeiro ano
  (R$ 52,4 bi a mais que o modelo atual, R$ 36,9 bi de forma
  imediata) — estimativa oficial da época, não resultado.

**Divergência registada, não usada:** a Constru News
(10/12/2026) afirma captação líquida da poupança de
jan–out/2026 negativa em R$ 60,8 bi. O valor não fecha com
as somas da série SGS 24 da ronda 100 (jan–out/2026:
−R$ 75,32 bi) nem com o acumulado divulgado jan–nov
(−R$ 90,05 bi) menos novembro (−R$ 14,74 bi) = −R$ 75,31 bi.
Registado como provavelmente errado; não citado como facto.

**Leitura para o projecto (interpretação, não facto novo):**
§10.29.1 já dizia que uma alíquota datada envelhece; a
partir de 01/01/2027 ela envelhece de forma programada e
por instituição. Um objeto de prova que reconcilie
compulsório sobre poupança tem de versionar a regra com
data de vigência e tratar a dedução (5% + 1,5 p.p./ano)
como variável declarada por instituição, não como
constante do sistema — o mesmo desenho de "regra com
vigência" que o direcionamento (65% → 100% com transição e
contas de controle segregadas por safra) impõe ao lado do
ativo. A segregação por safra (pré/pós 01/01/2027) é,
aliás, o padrão que uma prova de passivos também precisa:
estoques sob regras diferentes não se somam sem a etiqueta
da regra.

### Referências desta secção

- Banco Central do Brasil (2026), Sistema Gerenciador de
  Séries Temporais (SGS) — séries 1788, 27791, 27810, 27813,
  27815, 7534, 27841, 23 e 25 — consultadas directamente na
  API do BCB em 11/12/2026, ~10h37 -03 (13h37 UTC).
- Conselho Monetário Nacional (2025), Resolução CMN nº
  5.255, de 10/10/2025 (DOU Extra 194-A) — via ShortStayNews
  (07/12/2026, leitura dos arts. 13, 15, 19-A e 25-G e do
  Voto 134/2025-BCB) e Mattos Filho, *Banking and Financial
  Services Bulletin: Fourth Quarter 2025 Updates* (2025);
  texto primário no DOU não lido directamente nesta ronda.
- Banco Central do Brasil (2026), *Recolhimento Compulsório
  — Quadro Resumo*, atualizado em 24/11/2026
  (`bcb.gov.br/content/estabilidadefinanceira/aliquotascompulsorios/Resumo_aliquotas_compulsorios.pdf`)
  — trecho lido via resultado de busca nesta ronda; o PDF
  integral não foi lido directamente.
- Banco Central do Brasil (2026), Instrução Normativa BCB
  nº 765, de 21/07/2026 — via MK Consultoria (2026) e
  análise de António Gesing (2026); texto primário não lido
  directamente nesta ronda.
- Ministério do Planejamento e Orçamento (10/10/2025),
  lançamento do novo modelo de financiamento de crédito
  imobiliário — `gov.br/planejamento` (estimativa de
  R$ 111 bi no primeiro ano; teto SFH R$ 2,25 mi).
- Constru News / Ecossistema Sienge (10/12/2026), "Novo
  modelo do SBPE: o que muda na nova etapa de jan/2027" —
  tabela das três fases; o valor jan–out/2026 de
  −R$ 60,8 bi diverge das somas SGS 24 e não é usado.
- Log da ronda: `docs/research/2026-12-11-round-110.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (b) Valor alterado — a série diária 25
avançou para 10/12/2026 (0,6447); (a/c) publicação datada e
fonte nova nos docs — o novo direcionamento da poupança
(Res. CMN 5.255/2025, vigência 01/01/2027; dedução do
compulsório Res. BCB 512/2025; IN BCB 765/2026), com
publicações de 07/12 e 10/12/2026, entra pela primeira vez
na documentação. Esta ronda PODE ser proposta para um lote
de upload, nomeando estes factos — sujeita ao freeze de
upload vigente até à decisão de ScorpionCodeBr em 17/12/2026.

## 10.43 Décima segunda volta MED/SPI (dez/2026): nenhum mês novo — mas a quinta revisão em massa (201 campos, todos para baixo, abaixo de todos os instantâneos anteriores); dia novo 10/12 no SPI e revisão de 09/12; correcção do mês do maior movimento das marcações

Décima segunda volta da fila original, actualizando a ronda
101 (décima primeira volta). Re-coleta directa na fonte
primária (BCB/Olinda) em 11/12/2026, ~11h37 -03.
**FATO NOVO: SIM** — (b) valores alterados face à última
coleta (quinta onda do MED; dia novo e revisão na série
diária do SPI) e (d) correcção de um erro do §10.40 (o mês
do maior movimento das marcações). Esta ronda PODE ser
proposta para um lote de upload, nomeando estes factos —
sujeita ao freeze de upload vigente (relatório e decisão
em 31/12/2026).

### 1. Série mensal do MED — 58 meses, quinta revisão em massa: 201 campos, todos para baixo

`EstatisticasFraudesPix`, jan/2022–out/2026, 58 meses,
comparação campo a campo contra o arquivo da ronda 101:
**201 campos diferentes, todos para baixo** — a maior onda
até agora (ronda 51: 141; ronda 61: 186; ronda 91: 171,
todos para baixo; ronda 101: 171, todos para cima). Nenhum
mês novo (nov/2026 continua por publicar; divulgação
esperada 28/12/2026). As **marcações** foram revistas em
**todos os 58 meses** (usuários e chaves, sempre para
baixo: de −1 a −2.267 usuários por mês e de −2 a −3.178
chaves por mês); contagens e valores mudaram em 16 meses
(contestados), 12 (rejeitadas), 9 (aceitas e valor aceito),
8 (devoluções parciais e residual), 3 (saldo insuficiente),
2 (devolução integral) e 1 (conta encerrada, motivos
diversos e aceitas por 100 mil).

O facto que distingue esta onda: ela **não regressa a
nenhum instantâneo anterior**. Contra a ronda 91 (o fundo
anterior) são ainda **102 campos para baixo em 26 meses**
— a série está hoje abaixo de todas as coletas anteriores
registadas (81 = 101 no topo local; 91 abaixo; 111 ainda
abaixo). A sequência das ondas (baixo, baixo, baixo, cima
com reversão exacta, baixo para um novo mínimo) reforça a
leitura do §10.40: **instabilidade do instantâneo**, não
limpeza monótona nem revisão convergente. A causa
(republicação pelo BCB, réplica dessincronizada,
re-ingestão) continua por decidir — a API sozinha não a
distingue. Para o BankProof, a consequência prática é a
mesma de §10.40, agora com cinco ondas de evidência: um
número do MED sem data/hora da coleta e hash do payload
não é reproduzível; qualquer prova que consuma esta série
tem de fixar o instantâneo, não apenas a referência
(jan/2022–out/2026).

Totais jan–out/2026 revistos:

| Item (jan–out/2026) | Ronda 101 | Ronda 111 (revisto) | Δ |
|---|---|---|---|
| Contestados | 31.665.057 | **31.664.874** | −183 |
| Aceitas | 2.876.366 | **2.876.335** | −31 |
| Rejeitadas | 28.788.698 | **28.788.546** | −152 |
| Valor aceito | R$ 6.488.387.531,41 | **R$ 6.488.313.344,16** | −R$ 74.187,25 |
| Devolvido (integral + parcial) | R$ 855.104.340,00 | **R$ 855.094.248,45** | −R$ 10.091,55 |
| Usuários marcados | 923.304 | **918.073** | −5.231 |
| Chaves marcadas | 915.138 | **909.358** | −5.780 |
| Taxa de rejeição | 90,92% | **90,92%** | 0 |
| Valor médio por aceita | R$ 2.255,76 | **R$ 2.255,76** | 0 |

Out/2026 revisto: contestados 4.072.685 → **4.072.650**
(−35); aceitas 350.152 → **350.141** (−11); rejeitadas
3.722.533 → **3.722.509** (−24); valor aceito
R$ 775.703.441,68 → **R$ 775.648.920,42** (−R$ 54.521,26);
usuários marcados 95.914 → **95.591** (−323); chaves
marcadas 98.638 → **98.246** (−392). Na série inteira
(58 meses), os marcados caem de 4.549.440 para
**4.527.345** usuários (−22.095) e de 4.746.346 para
**4.719.907** chaves (−26.439). O período inteiro fica em
R$ 28.323.522.393,61 aceitos / R$ 2.673.914.401,20
devolvidos, **9,44%** — inalterado ao nível arredondado.

As identidades contabilísticas **sobrevivem à quinta
revisão**: contestados = aceitos + rejeitados continua
exacta em 55/58 meses (mesmas três excepções: fev/2026 −1,
abr/2026 −4, mai/2026 −2); a identidade do valor aceito
continua exacta ao cêntimo nos 58 meses.

**Correcção ao §10.40 (gate, critério d):** o maior
movimento das marcações na quarta onda foi registado como
set/2026 (+2.267 usuários, +3.178 chaves); o mês correcto
é **set/2025** (`AnoMes` 202509: usuários 98.962 →
101.229; chaves 99.481 → 102.659). Em set/2026 o movimento
da quarta onda foi +406 usuários (87.215 → 87.621) e +489
chaves (88.524 → 89.013). A quinta onda inverte o máximo
no mesmo mês: set/2025 volta a 98.962 usuários e 99.481
chaves — exactamente os valores da ronda 91 nesse mês,
embora a série como um todo fique abaixo da ronda 91.

### 2. SPI — dia novo 10/12 e revisão de 09/12; disponibilidade e interrupções idênticas

`PixLiquidadosAtual`: **2.229 dias**, 03/11/2020–10/12/2026
— o dia **10/12/2026 foi publicado** desde a ronda 101:
**308.444.043 Pix, R$ 182,52 bi** (campo `Total`
182.522.909,56, em R$ mil), média R$ 591,75. E há uma
**revisão da série diária**: 09/12/2026 revisto em alta —
quantidade 262.683.870 → **262.724.711** (+40.841, todo no
canal primário), `Total` R$ 141,27 bi → **R$ 141,28 bi**
(+R$ 10,06 mi), média R$ 537,78 → R$ 537,74. Nenhum outro
dia mudou. Dez/2026 parcial (1–10 dez):
**2.821.258.094 Pix, R$ 1,37 tri**. Nov/2026 inalterado:
7.278.057.906 Pix, R$ 3,26 tri. Jan–nov/2026 inalterado:
76.297.896.803 Pix, R$ 33,34 tri. Recorde diário
04/12/2026 confirmado: 330.506.576 Pix, R$ 188,19 bi.

`PixDisponibilidadeSPI`: 69 meses, fev/2021–out/2026,
**idêntica** (SHA-256 idêntico ao da ronda 101); último
dado out/2026, 99,99176%. `PixInterrupcaoSPI`: só o evento
de 22/08/2026, 10m55s (+ TOTAL) — **idêntica**; nenhuma
interrupção nova.

### 3. Imprensa secundária — sem números novos; as distâncias dos instantâneos divergentes alargam

Busca desta ronda sem publicação nova do BCB sobre MED/SPI.
O ecarts (05/12/2026) mantém os mesmos valores exactos
(31.665.351 / 2.876.409 / 28.788.949), agora **477 / 74 /
403 acima** da coleta actual (eram 294 / 43 / 251) — a
maior distância registada. Os seus derivados continuam a
reproduzir ao nível arredondado contra a série revista:
saldo insuficiente R$ 3,04 bi / 46,91% (directo:
R$ 3.043.514.127,67 / 46,91%); bloqueio cautelar devolvido
R$ 1,47 bi (directo: R$ 1.470.127.699,81, inalterado);
devolvido pelo MED 13,18% (directo: R$ 855.094.248,45 /
R$ 6.488.313.344,16). O número da Silverguard (31.665.635)
fica agora **761 acima** da coleta actual (era 578). Os
números de set/2026 do ouviram.com.br afastam-se outra
vez: usuários marcados 91.137 contra **87.200** actuais;
chaves 93.100 contra **88.512**; aceitas 274.856 contra
**274.798**. Peças secundárias recentes sobre as regras de
03/09/2026 (contestação com descrição e anexos e
comprovantes só transacionais a partir de 01/03/2027;
prazo de 80 dias) repetem o já registado nos §§10.21,
10.24 e 10.27 — sem facto novo.

### Referências desta secção

- Banco Central do Brasil (2026), dados abertos Olinda —
  `EstatisticasFraudesPix` (serviço Pix_DadosAbertos),
  `PixLiquidadosAtual`, `PixDisponibilidadeSPI` e
  `PixInterrupcaoSPI` (serviço SPI) — consultados
  directamente na API do BCB em 11/12/2026, ~11h37 -03;
  arquivos brutos e SHA-256 no log da ronda
  (`docs/research/2026-12-11-round-111.md`).
- ecarts.com.br (05/12/2026), "Devolução do Pix Dobra em
  2026, Mas 91% dos Pedidos São Negados" — valores exactos
  re-verificados por busca nesta ronda, sem alteração.
- Log da ronda: `docs/research/2026-12-11-round-111.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (b) Quinta onda de revisão do MED (201
campos, todos para baixo, novo mínimo da série); dia novo
10/12/2026 e revisão de 09/12/2026 na série diária do SPI;
(d) correcção do mês do maior movimento das marcações no
§10.40 (set/2025, não set/2026). Esta ronda PODE ser
proposta para um lote de upload, nomeando estes factos —
sujeita ao freeze de upload vigente até ao relatório e à
decisão de ScorpionCodeBr em 31/12/2026.

## 10.44 Décima segunda volta Drex (dez/2026): a página oficial segue imóvel pela oitava leitura seguida; a Open BRL (B3 + seis instituições, 27/11/2026) entra nos docs pela fonte primária — o real tokenizado privado avança sem data, sem composição de reserva e sem regra de resgate no comunicado

Décima segunda volta da fila original, actualizando a ronda
102 (décima primeira volta). Leitura ao vivo da página
oficial em 11/12/2026, 12h37–12h38 -03 (15h37–15h38 UTC),
tarefa do navegador
`browser-task:bff3ab65-6b74-5f4b-b0b2-62db6e479e76`.
**FATO NOVO: SIM** — (c) fonte primária nova nos docs deste
tópico: o comunicado da B3 de 27/11/2026 sobre a Open BRL,
lido integralmente nesta ronda; a iniciativa só constava
como adjacente no log da ronda 83 (Pilar 3) e não estava no
doc 10. Não é evento posterior à ronda 102 — é a
incorporação, com fonte primária, de um facto de 27/11/2026
que as voltas Drex ainda não tinham registado. Esta ronda
PODE ser proposta para um lote de upload, nomeando este
facto — sujeita ao freeze de upload vigente até ao
relatório e à decisão de ScorpionCodeBr em 31/12/2026; nada foi
enviado ao GitHub.

### 1. Página oficial do Piloto Drex — leitura ao vivo, 11/12/2026, 12h37–12h38 -03

Oitava leitura seguida sem alteração de contagem, estrutura
ou palavras-chave desde 08/12/2026. Fases 1 e 2
"Encerrada"; relatório da fase 2 "em construção", sem link
(o da fase 1 tem link, não clicado); sem "Etapa 2",
"migraram", "gravame", "2027", "Fase 3", "lançamento",
"segundo semestre", "golpe", "fraude", "alerta", "Publicado"
ou "Atualizado"; "Notícias" com 4 itens; "Notas à imprensa"
com 2 itens; 13 temas (de 42 propostas), 16 consórcios
(ABBC, ABC, B3, BB, Bradesco, BTG, BV, Caixa, Inter, Itaú,
MB, Nubank, Santander, SFCoop, TecBan e XP-Visa); CEG com
10 titulares e 5 alternos declarados e **9 nomes na lista
expandida, os mesmos das rondas 92 e 102**; sem data de
publicação/atualização — a data de cabeçalho de 19/11/2026
(JornalBits) **não se confirma pela 6ª vez**. O parágrafo
dos temas 8 e 9 repete verbatim o registado na §10.41.
Todas as seis secções recolhíveis expandidas; sem links
externos clicados nem ficheiros descarregados. Re-verificação
idêntica não é facto novo e não justifica upload por si só.

### 2. Open BRL — comunicado primário da B3, 27/11/2026

B3 (27/11/2026), "Bolsa e seis instituições financeiras se
unem para criar stablecoin em reais" (`b3.com.br`, lido
integralmente em 11/12/2026): B3, Bradesco, BTG Pactual,
Itaú Unibanco, Safra, Santander e XP unem-se para
desenvolver a **Open BRL**, stablecoin referenciada em reais,
e uma infraestrutura compartilhada para movimentação de
valores e liquidação de operações no mercado financeiro
brasileiro. Na etapa inicial, a B3 responde pela operação
tecnológica e o **Banco B3 pela emissão**; as parceiras
desenvolvem integrações e avaliam casos de uso. O comunicado
promete "mecanismos contínuos de auditoria e lastro", matriz
de gestão de riscos, governança transparente e controles
PLD/FT e de segurança cibernética — mas **não fixa data de
início, não detalha composição da reserva, regra de resgate,
rede/blockchain, quem pode deter o token nem cobertura do
FGC**; definições operacionais e governança ficam para
aprofundamento "conforme definições e aprovações aplicáveis".
A data de 1º trimestre de 2027 que circula na imprensa
(Valor Econômico, via fontes secundárias) **não está no
comunicado primário** e fica registada como previsão
atribuída, não como facto. Sem afirmação de solvência sobre
nenhuma instituição nomeada.

### 3. Não-novidades verificadas

- **3º Encontro do GTT (16/12/2026)**: Livecoins
  (~10/12/2026) e The Token Times (via Livecoins) repetem o
  programa já registado na §10.38 (Painel 2 às 9h40, painel
  das 11h40, BEE4/Broadridge/Anbima já constavam) — segunda
  testemunha, sem facto novo.
- **Silva Lopes** segue com actualização de 08/12/2026;
  estado do Drex inalterado. Tecflow recicla a previsão
  caducada de "estreia em 2026" (peça de 19/08/2025).
- **TCU Acórdão 288/2026**: 11ª busca sem registo público do
  primeiro relatório semestral do BCB (ficha-síntese confirma
  a determinação de relatórios semestrais; sessão de
  11/02/2026, relator Min. Jhonatan de Jesus, TC
  008.229/2024-4).
- **PL 4.212/2025 / PL 3.341/2024**: sem movimentação nova
  localizada; API da Câmara indisponível pela 10ª vez
  (`destination_unavailable`, não repetida).

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Página oficial do Piloto Drex (ao vivo, 11/12/2026 12h37–12h38) | Fases 1 e 2 "Encerrada"; relatório fase 2 "em construção" sem link; sem "Etapa 2", "migraram", "gravame", "2027", "Fase 3", "lançamento", "segundo semestre", "golpe", "fraude", "alerta", "Publicado", "Atualizado"; "Notícias" 4 itens; "Notas à imprensa" 2 itens; 13 temas, 16 consórcios; CEG 10+5 declarados, 9 nomes listados (os mesmos); sem data — 8ª leitura seguida idêntica | BCB, lida diretamente (tarefa `browser-task:bff3ab65-6b74-5f4b-b0b2-62db6e479e76`) |
| Open BRL | Anunciada 27/11/2026 por B3 + Bradesco, BTG Pactual, Itaú Unibanco, Safra, Santander e XP; emissão pelo Banco B3, operação tecnológica da B3; auditoria/lastro contínuos prometidos; **sem data, composição de reserva, regra de resgate, rede ou cobertura FGC no comunicado** | B3 (27/11/2026), fonte primária lida integralmente |
| Open BRL — início no 1º tri/2027 | Previsão atribuída ao Valor Econômico por fontes secundárias; **não consta do comunicado da B3** | CoinDesk/Crowdfund Insider (nov/2026), via busca |
| TCU Acórdão 288/2026 | 11ª busca sem registo público do relatório semestral | TCU, ficha-síntese; buscas |
| PL 4.212/2025 | Sem movimentação nova; API da Câmara indisponível (10ª vez) | Buscas; `dadosabertos.camara.leg.br` |

Não verificado nesta ronda: data de início, reserva, resgate
e rede da Open BRL; ficha oficial dos PLs 4.212/2025 e
3.341/2024; envio do relatório semestral ao TCU; datas
exactas de admissão ABToken/ABcripto; alerta oficial sobre
golpe do falso "Drex" (nenhum localizado até 11/12/2026).

### Leituras para o projecto (interpretação, não factos novos)

- A Open BRL é o terceiro relógio da tokenização brasileira,
  depois da CVM (Piloto DLT a correr) e antes do Drex (sem
  data): um real tokenizado **privado**, emitido por um banco
  do grupo da bolsa, para liquidação entre instituições. Para
  o BankProof, é um objecto de prova novo e concreto: um
  token 1:1 exige prova contínua de reserva e de passivos
  (tokens em circulação) — exactamente o par que o projecto
  formaliza — e o comunicado promete "auditoria e lastro
  contínuos" sem dizer com que frequência, por quem, nem com
  que publicidade. A pergunta do projecto passa a ter um
  destinatário nomeado pela própria iniciativa.
- O contraste de transparência aperta-se: a página do Drex
  não muda há oito leituras e nem data exibe; a B3 publica
  comunicado datado com participantes e papéis, mas omite os
  quatro dados que decidem a confiança (data, reserva,
  resgate, rede). Nenhum dos dois, hoje, oferece a prova
  pública verificável que o BankProof propõe.

### Referências desta secção

- Banco Central do Brasil (2026), *Piloto Drex* —
  `bcb.gov.br/estabilidadefinanceira/piloto-drex`, lida ao
  vivo em 11/12/2026, 12h37–12h38 -03.
- B3 (27/11/2026), "Bolsa e seis instituições financeiras se
  unem para criar stablecoin em reais" —
  `https://www.b3.com.br/pt_br/noticias/bolsa-e-seis-instituicoes-financeiras-se-unem-para-criar-stablecoin-em-reais.htm`,
  lida integralmente em 11/12/2026.
- Livecoins (~10/12/2026), "CVM reúne B3, Abcripto e BEE4
  para debater ações tokenizadas e Piloto DLT em 3º
  encontro" — via busca, re-verificação.
- Silva Lopes Advogados (actualizado 08/12/2026), "Drex: o
  que é o real digital e em que fase está em 2026" — via
  busca, sem alteração.
- TCU (2026), Acórdão 288/2026-Plenário, ficha-síntese
  (`portal.tcu.gov.br`) — via busca.
- Log da ronda: `docs/research/2026-12-11-round-112.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (c) Fonte primária nova nos docs do
tópico — comunicado da B3 de 27/11/2026 sobre a Open BRL,
lido integralmente e incorporado ao doc 10 pela primeira
vez. A re-verificação idêntica da página oficial (8ª
leitura), a 11ª busca TCU sem registo e a 10ª falha da API
da Câmara não são factos novos. Esta ronda PODE ser proposta
para um lote de upload, nomeando o facto acima — sujeita ao
freeze de upload vigente até ao relatório e à decisão de
ScorpionCodeBr em 31/12/2026.

## 10.45 Décima terceira volta SGS (dez/2026): nenhum mês novo nos agregados — décima terceira coleta seguida idêntica; a divergência da Constru News resolve-se (era poupança SBPE, não o total); a IN BCB 765/2026 é lida na fonte primária e as janelas de contagem (2–7 anos) entram nos docs

Fonte primária: **Banco Central do Brasil, SGS**, séries
consultadas directamente na API do BCB em 11/12/2026,
~20h37 -03 (23h37 UTC). Log completo da ronda:
`docs/research/2026-12-11-round-120.md`. Esta secção abre a
décima terceira volta da fila original (rondas 110–119
fecharam a décima segunda).

### 1. Agregados — nenhum mês novo, nenhuma revisão

A última observação continua a ser **out/2026**, idêntica às
rondas 70, 80, 90, 100 e 110 (décima terceira coleta seguida
idêntica): base restrita (1788) 438.019.276; M1 (27791)
650.687.929; M2 (27810) 7.910.949.081; M3 (27813)
14.266.116.876; M4 (27815) 16.173.898.265 (R$ mil, fim de
período); multiplicador K (7534) 1,47. A série 27841 (M1 com
ajuste sazonal) continua parada em 01/09/2026 (650.724.890).
Nenhuma nota nova de Estatísticas Monetárias e de Crédito foi
localizada — a última continua a ser a de 27/11/2026 (dados
de outubro). O calendário do MQL5, actualizado há 6 dias,
passa a listar explicitamente a **seguinte divulgação em
28/12/2026, 11:30 GMT** (08:30 -03) — confirmação secundária
da data esperada, ainda sem confirmação oficial do BCB
localizada nesta ronda.

### 2. Séries diárias da poupança — nenhuma avança

A série 23 (saldo) e a 24 (fluxo líquido diário) continuam a
parar em **13/11/2026** (saldo 1.004.828.348,00). Desta vez
nem a série 25 (remuneração diária) avançou: última
observação continua **10/12/2026, 0,6447** (período
10/12/2026–10/01/2027), a mesma da ronda 110, lida dez horas
antes — a série que avançava um dia por dia não tinha o dia
11/12 às 20h37 -03.

### 3. Correcção: a divergência da Constru News era recorte, não erro

A §10.42 registou como "provavelmente errado" o valor da
Constru News (10/12/2026) de captação líquida jan–out/2026
de **−R$ 60,8 bi**, por não fechar com as somas da série
SGS 24 (−R$ 75,32 bi). Lida integralmente nesta ronda, a
edição mostra que o gráfico é **"Poupança SBPE"**: saldo de
**R$ 753,0 bi** em out/2026 (Data ABECIP, outubro/2026 —
Banco Central e ABECIP), contra ~R$ 1 trilhão do total da
caderneta. O −R$ 60,8 bi é o recorte SBPE; o −R$ 75,32 bi do
SGS 24 é o total. **Não há divergência — há dois universos**,
e o registo da §10.42 fica corrigido neste ponto. A lição é
a mesma do frescor por série (§10.29): um número de poupança
sem o recorte (SBPE × total, que inclui a poupança rural)
não é comparável a outro. A mesma edição traz, ainda sem
entrada anterior nos docs: financiamentos SBPE de
R$ 161,3 bi em jan–out/2026 (+27% sobre 2025; 456,3 mil
imóveis, +23,7%), rendimento da poupança de 6,86% em
jan–out/2026 contra 11,69% do CDI bruto (Data ABECIP).

### 4. Novo direcionamento — fonte primária da IN 765 e as janelas

A **Instrução Normativa BCB nº 765, de 21/07/2026**, foi lida
directamente no PDF oficial do BCB nesta ronda (item em
aberto da ronda 110, fechado). Confirmado no texto primário:
conta de controle do art. 19-A, § 1º, I, da Res. 4.676/2018
para operações SFH contratadas a partir de 01/01/2027
(CodItem 6181, com a fórmula de saldo do art. 6º:
6181(m) = 6181(m−1) + 6183(m) − 6184(m) − 6182(m)); CodItem
6192 para a dedução do compulsório (operações SFH
contratadas a partir de **13/10/2025**, art. 9º); revogação
da IN BCB 692/2025 (art. 100) e vigência em **01/02/2027**
(art. 101).

Entram também, pela primeira vez nos docs, as **janelas de
contagem** do novo modelo (Constru News, 10/12/2026, citando
a Res. CMN 5.255/2025, art. 19-A, e o M²): o financiamento
deixa de contar para a exigibilidade durante todo o contrato
e passa a contar só por **2 anos** (crédito à produção),
**5 anos** (demais operações), **6 anos** (SFH acima de
R$ 1 mi) ou **7 anos** (SFH até R$ 1 mi); passado o prazo, o
saldo tem de ser refinanciado no mercado (CRI, LIG, LCI). A
mesma edição regista que CBIC e bancos pedem adiamento
(CBIC: entrada integral em 01/01/2028) e que o BCB avalia os
resultados até o fim de 2026, podendo o CMN rever
percentuais e janelas — a data de 01/01/2027 mantém-se na
resolução, mas os parâmetros não estão fechados. Os
**fatores de valor elegível** (84 até R$ 1 mi de avaliação;
72 de R$ 1 mi a R$ 2,25 mi, em prazos ≥30 anos — Voto
134/2025-BCB, item 71) entram via análise de António Gesing
(2026), ainda sem leitura do texto primário do voto.

**Leitura para o projecto (interpretação, não facto novo):**
a fórmula do CodItem 6181 é, em miniatura, o desenho que o
BankProof propõe para passivos: um saldo de conta de
controle com regra de transição explícita e auditável
(entradas elegíveis, ajustes de transferência, uso no mês),
segregado por safra. E a correcção do item 3 mostra o risco
simétrico: sem a etiqueta do universo (SBPE × total), dois
números correctos parecem um erro — uma prova tem de
carregar o recorte junto do valor, como carrega a regra e a
data de vigência.

### Referências desta secção

- Banco Central do Brasil (2026), Sistema Gerenciador de
  Séries Temporais (SGS) — séries 1788, 27791, 27810, 27813,
  27815, 7534, 27841, 23, 24 e 25 — consultadas directamente
  na API do BCB em 11/12/2026, ~20h37 -03 (23h37 UTC).
- Banco Central do Brasil (2026), Instrução Normativa BCB
  nº 765, de 21/07/2026 — texto primário lido directamente
  em `bcb.gov.br/content/estabilidadefinanceira/especialnor/InstrucaoNormativa765.pdf`
  em 11/12/2026 (arts. 2º, 6º, 9º, 100 e 101).
- Constru News / Ecossistema Sienge (10/12/2026), "Novo
  modelo do SBPE: o que muda na nova etapa de jan/2027" —
  lida integralmente em 11/12/2026 (`materiais.sienge.com.br/amostra-constru_news`);
  gráfico "Poupança SBPE" (Data ABECIP, outubro/2026),
  janelas de contagem, pedidos de adiamento.
- António Gesing (2026), "Mudou o direcionamento da
  poupança: o que os fatores 72 e 84 fazem com a venda do
  meu estoque?" — via busca; fatores 72/84 e Voto
  134/2025-BCB, item 71, sem leitura do voto primário.
- MQL5 (2026), calendário "Brasil - Empréstimos Bancários
  (Mensal)" — via busca; seguinte divulgação 28/12/2026,
  11:30 GMT.
- Log da ronda: `docs/research/2026-12-11-round-120.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (d) Correcção — o −R$ 60,8 bi da Constru
News é poupança SBPE, não erro (§10.42 corrigida); (e) item
em aberto fechado — IN BCB 765/2026 lida na fonte primária;
(c) fontes novas nos docs — janelas de contagem de 2–7 anos
e fatores 72/84 do novo direcionamento. A décima terceira
coleta idêntica dos agregados e a ausência de avanço das
séries diárias não são factos novos. Esta ronda PODE ser
proposta para um lote de upload, nomeando estes factos —
sujeita ao freeze de upload vigente até ao relatório e à
decisão de ScorpionCodeBr em 31/12/2026.

## 10.46 Décima terceira volta MED/SPI (dez/2026): nenhuma revisão — os quatro payloads idênticos aos da ronda 111; a série do MED estabiliza (por ora) no fundo da quinta onda

Décima terceira volta da fila original, actualizando a ronda
111 (décima segunda volta). Re-coleta directa na fonte
primária (BCB/Olinda) em 11/12/2026, ~21h37 -03.
**FATO NOVO: NÃO** — re-verificação com valores idênticos
não é facto novo (gate de 09/12/2026, 22h08). Esta ronda
fica local e está **excluída de qualquer lote de upload**.

Os quatro payloads são byte a byte idênticos aos da ronda
111 (~10 horas antes): `EstatisticasFraudesPix` (58 meses,
jan/2022–out/2026; SHA-256
`2c3953ad…61386`), `PixLiquidadosAtual` (2.229 dias, até
10/12/2026; o dia 11/12 ainda não publicado às 21h37 -03;
SHA-256 `94a257da…351`), `PixDisponibilidadeSPI` (69 meses,
até out/2026, 99,99176%; SHA-256 `12793fe2…8ef`) e
`PixInterrupcaoSPI` (só 22/08/2026, 10m55s; SHA-256
`11a78425…d91`). Nenhum mês novo do MED (nov/2026 continua
por publicar; divulgação esperada 28/12/2026), nenhuma
sexta onda de revisão, nenhuma interrupção nova do SPI.

Registo de método (não é facto novo): é a primeira coleta
idêntica depois da quinta onda — a série do MED está
estável há ~10 horas no fundo registado no §10.43
(jan–out/2026: 31.664.874 contestados; 2.876.335 aceitas;
R$ 855.094.248,45 devolvidos). Dez horas de estabilidade
não decidem a hipótese do §10.43 (oscilação vs. novo
patamar): as ondas anteriores separaram-se por ~10 horas
também. Imprensa secundária re-verificada sem números
novos: ecarts (05/12/2026) mantém 31.665.351 / 2.876.409 /
28.788.949 (477 / 74 / 403 acima da coleta actual); peças
de 08/12/2026 sobre o MED repetem a IN BCB 766 e os prazos
de 80 dias já registados (§§10.21, 10.24, 10.27); a
instabilidade dos canais da Caixa em 10/12/2026 (dia do
pagamento unificado do Bolsa Família) já foi registada na
volta de cibersegurança (ronda 117) e não corresponde a
interrupção do SPI — o endpoint de interrupções segue sem
evento novo, o que é consistente com falha de canal da
instituição, não do trilho.

### Referências desta secção

- Banco Central do Brasil (2026), dados abertos Olinda —
  `EstatisticasFraudesPix`, `PixLiquidadosAtual`,
  `PixDisponibilidadeSPI`, `PixInterrupcaoSPI` — consultados
  directamente em 11/12/2026, ~21h37 -03; arquivos brutos e
  SHA-256 no log da ronda
  (`docs/research/2026-12-11-round-121.md`).
- ecarts.com.br (05/12/2026), "Devolução do Pix Dobra em
  2026, Mas 91% dos Pedidos São Negados" — re-verificado por
  busca, sem alteração.
- Log da ronda: `docs/research/2026-12-11-round-121.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: NÃO.** Nenhum mês novo, nenhuma revisão, nenhum
dia novo, nenhuma interrupção, nenhuma publicação nova do
BCB localizada. Ronda local apenas; excluída de qualquer
lote ou manifesto de upload.

## 10.47 Décima terceira volta Drex (dez/2026): o desenho da reserva da Open BRL aparece fora do comunicado — títulos federais de curto prazo e caixa para resgate fora de horas, quota por decidir (Broadcast Notícias via Newisty, 01/12/2026)

Décima terceira volta da fila original (#3), actualizando a
ronda 112 (§10.44). **FATO NOVO: SIM** — (c) fonte
independente nova nos docs deste tópico que acrescenta
detalhe verificável ao registo anterior: o comunicado
primário da B3 (27/11/2026) não detalhava composição da
reserva, regra de resgate nem rede; uma reportagem de
01/12/2026 atribuindo declarações de Luiz Masagão (B3) à
Broadcast Notícias descreve o desenho pretendido. Não é
evento posterior à ronda 112 nem regra final — é detalhe
atribuído, ainda fora do comunicado primário, incorporado
pela primeira vez. Sujeita ao freeze de upload até
31/12/2026; nada foi enviado ao GitHub.

### 1. Open BRL — desenho da reserva atribuído (01/12/2026)

Newisty (01/12/2026), "Brazil's stock exchange B3 and six
banks plan Open BRL stablecoin for tokenized trades",
reportando a Broadcast Notícias: as reservas que lastreiam
a Open BRL consistiriam **sobretudo em títulos do governo
federal brasileiro de curto prazo**, mais uma **reserva em
caixa para permitir obter ou resgatar Open BRL fora do
horário bancário**; Masagão terá dito que a **dimensão da
quota em caixa ainda estava por decidir**. A mesma
reportagem: a Open BRL pagaria operações de acções e ETFs
tokenizados com entrega contra pagamento simultânea,
liquidação 24 horas se a plataforma for construída e
cumprir os requisitos regulatórios; empresas fora do grupo
poderiam propor usos para avaliação; a B3 estaria em
conversas com o Banco Central sobre usar a Open BRL para
liquidação ou como garantia no mercado convencional, **sem
autorização do BCB até à publicação**; expectativa
atribuída de plataforma de tokenização a operar no
**primeiro semestre de 2027** (a B3 Week de setembro
apontara infra-estrutura pronta para novos usos a partir do
início de 2027) — sem data firme para corretoras liquidarem
com Open BRL. Tudo isto é **intenção reportada, não regra
publicada**: o comunicado da B3 continua a ser a única
fonte primária e não contém estes detalhes.

CriptoView (fontes acedidas em 06/12/2026), lido
integralmente nesta ronda como segunda testemunha
independente, confirma o perímetro do comunicado (sem
data, composição de reserva, resgate, rede ou detentores),
regista que nenhuma autorização específica da Open BRL
tinha sido divulgada até 06/12/2026 (BCB informado, CVM a
acompanhar, segundo reportagens) e que a cobertura do FGC
não consta do anúncio — não se deve presumir. Não confirma
o desenho de reserva da Broadcast; pelo contrário, diz que
a composição "não foi detalhada" nas suas fontes. As duas
fontes coexistem: desenho pretendido reportado por uma
agência (Broadcast, via Newisty) vs. ausência de detalhe
oficial registada pela outra. Para o BankProof, a
divergência é o ponto: sem publicação primária da
composição, da quota de caixa e da regra de resgate, a
prova de reserva continua a ser promessa, não objecto
verificável — e a quota de caixa fora de horas é
exactamente o parâmetro que uma prova diária teria de
mostrar (títulos federais são verificáveis por registo;
caixa de resgate de fim-de-semana é liquidez, não só
solvência).

### 2. Não-novidades verificadas

- **Drex**: buscas nesta ronda devolvem o estado já
  registado — fases 1 e 2 encerradas, relatório da fase 2
  "em construção", sem data de lançamento (Vault Capital,
  lido 25/11/2026; JornalBits, nov/2026, com a data de
  cabeçalho de 19/11/2026 que as leituras ao vivo nunca
  confirmaram; Investidor10, consulta de 20/11/2026).
  Nenhuma publicação nova do BCB localizada. A página
  oficial não foi re-lida ao vivo nesta ronda; o estado
  registado é o da 8ª leitura idêntica (ronda 112).
- **3º Encontro do GTT da CVM (16/12/2026)**: Let's Money
  e Livecoins repetem o programa já registado na §10.38
  (9h–13h, São Paulo, transmissão no YouTube; Painel 2 do
  Piloto DLT às 9h40). Sem facto novo; ler depois do
  encontro.
- Sem afirmação de solvência sobre nenhuma instituição
  nomeada; dados sintéticos apenas no projecto.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Open BRL — desenho da reserva | Sobretudo títulos federais de curto prazo + reserva em caixa para resgate fora do horário bancário; quota de caixa por decidir | Newisty (01/12/2026) reportando Broadcast Notícias / Masagão |
| Open BRL — uso pretendido | Pagar acções/ETFs tokenizados, DvP simultâneo, liquidação 24h se a plataforma cumprir requisitos | Newisty (01/12/2026) |
| Open BRL — BCB | Conversas sobre liquidação/garantia no mercado convencional; sem autorização até à publicação | Newisty (01/12/2026) |
| Open BRL — calendário | Plataforma de tokenização esperada no 1º sem/2027 (atribuído); sem data firme | Newisty (01/12/2026) |
| Open BRL — perímetro oficial | Sem data/reserva/resgate/rede/FGC no comunicado; nenhuma autorização específica divulgada até 06/12/2026 | CriptoView (fontes de 06/12/2026); B3 (27/11/2026) |
| Drex | Sem publicação nova localizada; estado da ronda 112 mantém-se | Buscas nesta ronda |

Não verificado: texto primário da Broadcast Notícias (só
via Newisty); composição final da reserva e quota de
caixa; regra de resgate; rede; autorização do BCB/CVM;
relatório da fase 2 do Drex.

### Referências desta secção

- Newisty (01/12/2026), "Brazil's stock exchange B3 and six
  banks plan Open BRL stablecoin for tokenized trades" —
  `https://newisty.com/blog/brazils-stock-exchange-b3-and-six-banks-plan-open-brl-stablecoin-for-tokenized-trades`,
  lido integralmente em 11/12/2026 (reporta Broadcast
  Notícias e declarações de Luiz Masagão).
- CriptoView (2026), "Open BRL: what Brazil's real-pegged
  stablecoin is" — `https://criptoview.net/en/open-brl-stablecoin-brasileira/`,
  fontes acedidas em 06/12/2026, lido integralmente em
  11/12/2026.
- B3 (27/11/2026), comunicado primário — ver §10.44.
- Let's Money / Livecoins (dez/2026), programa do 3º
  Encontro do GTT — via busca, re-verificação da §10.38.
- Log da ronda: `docs/research/2026-12-11-round-122.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (c) Fonte independente nova com detalhe
que o registo anterior não tinha — desenho da reserva da
Open BRL (títulos federais de curto prazo + caixa fora de
horas, quota por decidir) e conversas com o BCB sem
autorização reportada (Broadcast Notícias via Newisty,
01/12/2026), com a CriptoView (06/12/2026) como testemunha
do perímetro oficial ainda sem detalhe. Esta ronda PODE ser
proposta para um lote de upload nomeando estes factos —
sujeita ao freeze vigente até à decisão de ScorpionCodeBr em
31/12/2026.

## 10.48 Décima quarta volta SGS (dez/2026): agregados ainda em out/2026; o recorte SBPE de novembro entra nos docs (−R$ 10,9 bi, saldo R$ 746,7 bi) e o anúncio de IOF sobre títulos incentivados (07/12) atinge a fonte que substituiu a poupança

Log completo da ronda: `docs/research/2026-12-12-round-130.md`.
Esta secção abre a décima quarta volta da fila original
(rondas 120–129 fecharam a décima terceira).

### 1. Agregados M1–M4 — sem divulgação nova localizada

Não foi localizada nota nova de Estatísticas Monetárias e de
Crédito do BCB: a última continua a ser a de **27/11/2026**
(dados de out/2026, os valores da §10.45). O calendário do
MQL5 continua a listar a seguinte divulgação em
**28/12/2026, 11:30 GMT** — confirmação secundária, sem data
oficial do BCB localizada. Nesta ronda os agregados **não
foram recolectados directamente na API do SGS**; regista-se
apenas a ausência de divulgação nova nas buscas, não uma
décima quarta coleta idêntica.

### 2. Poupança SBPE em novembro/2026 — o recorte que faltava

A divulgação do BCB de **09/12/2026** já estava nos docs no
total da caderneta (−R$ 14,739 bi em novembro; jan–nov
−R$ 90,05 bi; saldo R$ 1,001 tri — §10.33), mas o **recorte
SBPE** desse mês ainda não tinha entrada. Segundo dados do
BCB reportados pelo Portas (09/12/2026, actualizado
10/12/2026) e republicados pela ABECIP: retirada líquida
SBPE de **R$ 10,9 bi em novembro/2026**, a maior para um
mês de novembro em valores nominais desde o início da série
(jan/1995), 43,6% acima de out/2026 (−R$ 7,6 bi) e quase
21 vezes nov/2025 (−R$ 519,4 mi); depósitos R$ 299,2 bi,
retiradas R$ 310,1 bi. No acumulado jan–nov/2026, **−R$ 71,7
bi** (+6,3% sobre os −R$ 67,5 bi de jan–nov/2025), já acima
de todo o ano de 2025 (−R$ 63 bi no recorte SBPE) e terceiro
pior jan–nov desde 1995 (2022: −R$ 86,6 bi; 2023:
−R$ 82,9 bi, nominais). Novembro foi o sexto mês seguido de
retirada líquida; em 2026 só abril (+R$ 499 mi) e maio
(+R$ 2,3 bi) foram positivos. O saldo SBPE caiu para
**R$ 746,7 bi**, menor desde abr/2024 (R$ 740,3 bi), contra
R$ 766,5 bi em dez/2025 (−R$ 19,8 bi, −2,6%, apesar dos
rendimentos creditados).

Verificação de consistência (aritmética, não fonte nova):
jan–out −R$ 60,8 bi (§10.45) + novembro −R$ 10,9 bi =
−R$ 71,7 bi, fecha com o acumulado divulgado. O saldo caiu
R$ 6,3 bi no mês (753,0 → 746,7) com fluxo de −R$ 10,9 bi,
o que implica rendimentos creditados da ordem de R$ 4,6 bi
no recorte — valor **inferido**, não divulgado na fonte lida.

### 3. A fonte substituta também entra na mira fiscal

Segundo a Abrainc (dados informados em dezembro de 2026,
via Portas e UOL, 09/12/2026), a participação conjunta de
**LCI e LIG nos recursos do SBPE passou de 21% (2021) para
58% (2026)**. É sobre essa fonte substituta que incide o
anúncio do governo federal de **07/12/2026**: cobrar IOF
sobre **novas** operações com títulos incentivados (LCI,
LCA e, conforme a fonte, também CRI/CRA/LCD e debêntures
incentivadas), por **decreto ainda não editado**, sem
atingir o estoque. A estimativa oficial reportada é de
**R$ 4 bi em 2027 e R$ 16,9 bi até 2030** (Ministério da
Fazenda, via Portas/Contábeis). **Divergência não resolvida
nas fontes:** a calibragem é descrita ora como efeito
equivalente a **5% do Imposto de Renda** que incidiria
(Contábeis, citando o ministro da Fazenda; a alíquota do
IOF ainda não foi anunciada), ora como **5% sobre o
rendimento** (Portas, citando a Folha). Sem o decreto, não
há alíquota nem lista definitiva de títulos — registar como
anúncio, não como regra. As projecções da Abrainc
(+0,7 p.p. nos juros habitacionais; 1,4 milhão de
compradores a menos; 611 mil empregos) são estimativas de
parte interessada, sem confirmação oficial.

**Leitura para o projecto (interpretação, não facto novo):**
o funding do crédito imobiliário migrou de um passivo com
regra de direcionamento e compulsório (poupança SBPE) para
títulos de mercado (LCI/LIG, 58%) cujo custo passa a
depender também de um parâmetro fiscal ainda não publicado.
Para uma prova de solvência, a lição é a mesma da §10.45 com
outra etiqueta: o passivo relevante já não é só o saldo —
é saldo + regime (direcionamento, compulsório, tributação)
+ data de vigência de cada regime. Um atestado que some
poupança e LCI sem separar os regimes esconde exactamente a
transição que está a acontecer entre dez/2026 e jan/2027.

### Referências desta secção

- Portas / Clayton Freitas (09/12/2026, actualizado
  10/12/2026), "Poupança imobiliária tem retirada recorde
  de R$ 10,9 bilhões" —
  `https://portas.com.br/noticias/poupanca-imobiliaria-retirada-recorde-novembro-2026/`
  — lido integralmente em 12/12/2026; dados do BCB
  divulgados em 09/12/2026; participação LCI+LIG da
  Abrainc (dez/2026).
- ABECIP (dez/2026), republicação da mesma matéria —
  `https://www.abecip.org.br/imprensa/noticias/poupanca-imobiliaria-perde-r-10-9-bilhoes-e-tem-pior-novembro-em-32-anos-portas`
  — via busca, valores idênticos.
- Contábeis (dez/2026), "Governo prevê R$ 22 bi com quatro
  medidas tributárias" e "IOF sobre títulos isentos pode
  encarecer crédito para empresas" — via busca; anúncio de
  07/12/2026, decreto pendente, equivalência a 5% do IR,
  estimativas de R$ 4 bi (2027) e R$ 16,9 bi (até 2030).
- UOL Economia (09/12/2026), "Setor imobiliário teme menor
  acesso a capital com pacote fiscal" — via busca;
  corrobora LCI+LIG 21% → 58% (Abrainc).
- MQL5 (2026), calendário de empréstimos bancários do BCB —
  via busca; seguinte divulgação 28/12/2026, 11:30 GMT.
- Log da ronda: `docs/research/2026-12-12-round-130.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (a/b) Recorte SBPE de novembro/2026
divulgado pelo BCB em 09/12/2026 e ainda sem entrada nos
docs — retirada líquida de R$ 10,9 bi (recorde nominal para
novembro desde 1995), jan–nov −R$ 71,7 bi, saldo
R$ 746,7 bi; (a/c) anúncio de 07/12/2026 de IOF sobre novas
operações com títulos incentivados, por decreto ainda não
editado, com a participação LCI+LIG no SBPE em 58%
(Abrainc, dez/2026) — fontes novas nos docs. A ausência de
divulgação nova dos agregados não é facto novo. Esta ronda
PODE ser proposta para um lote de upload, nomeando estes
factos — sujeita ao freeze de upload vigente até ao
relatório e à decisão de ScorpionCodeBr em 31/12/2026.

## 10.49 Décima quarta volta MED/SPI (dez/2026): nenhuma revisão — os quatro payloads idênticos aos das rondas 111 e 121; o dia 11/12 do SPI ainda por publicar na manhã de 12/12

Décima quarta volta da fila original, actualizando a ronda
121 (décima terceira volta). Re-coleta directa na fonte
primária (BCB/Olinda) em 12/12/2026, ~06h37 -03.
**FATO NOVO: NÃO** — re-verificação com valores idênticos
não é facto novo (gate de 09/12/2026, 22h08). Esta ronda
fica local e está **excluída de qualquer lote de upload**.

Os quatro payloads são byte a byte idênticos aos das rondas
111 e 121: `EstatisticasFraudesPix` (58 meses,
jan/2022–out/2026; SHA-256 `2c3953ad…61386`),
`PixLiquidadosAtual` (2.229 dias, 03/11/2020–10/12/2026;
SHA-256 `94a257da…351`), `PixDisponibilidadeSPI` (69 meses,
fev/2021–out/2026, out/2026 = 99,99176%; SHA-256
`12793fe2…8ef`) e `PixInterrupcaoSPI` (só 22/08/2026,
10m55s; SHA-256 `11a78425…d91`). Nenhum mês novo do MED
(nov/2026 continua por publicar; divulgação esperada
28/12/2026), nenhuma sexta onda de revisão, nenhuma
interrupção nova do SPI. Registo de método (não é facto
novo): a série do MED está estável há ~19 horas no fundo da
quinta onda (§10.43) — mais do dobro do intervalo entre as
ondas anteriores (~10 horas), o que enfraquece, sem decidir,
a hipótese de oscilação contínua; e o dia 11/12/2026 da
série diária do SPI ainda não estava publicado às 06h37
-03 de 12/12, um lag maior do que o observado nas rondas
anteriores (o dia 10/12 já constava na coleta de 11/12
~11h37 -03).

Imprensa secundária re-verificada sem números novos:
ecarts (05/12/2026) mantém 31.665.351 / 2.876.409 /
28.788.949; peças de 05–11/12/2026 sobre o MED repetem o
MED 2.0 (Res. BCB 493/2025, obrigatório desde 02/02/2026),
a IN BCB 766 e os prazos de 80 dias já registados
(§§10.21, 10.24, 10.27). Monitorização de terceiros
(D24/statusstack, via busca) regista degradações de
conversão Pix nos canais de várias instituições em
10–11/12/2026, atribuídas aos aplicativos das próprias
instituições; o endpoint oficial de interrupções do SPI
segue sem evento novo, o que é consistente com falha de
canal, não do trilho — sem confirmação oficial, fica como
observação secundária, não como facto do SPI.

### Referências desta secção

- Banco Central do Brasil (2026), dados abertos Olinda —
  `EstatisticasFraudesPix`, `PixLiquidadosAtual`,
  `PixDisponibilidadeSPI`, `PixInterrupcaoSPI` — consultados
  directamente em 12/12/2026, ~06h37 -03; arquivos brutos e
  SHA-256 no log da ronda
  (`docs/research/2026-12-12-round-131.md`).
- ecarts.com.br (05/12/2026), "Devolução do Pix Dobra em
  2026, Mas 91% dos Pedidos São Negados" — re-verificado por
  busca, sem alteração.
- D24 via statusstack.com (incidentes de 10–11/12/2026) e
  davefinances.com (11/12/2026) — via busca; degradações de
  canal por instituição, sem confirmação oficial de falha
  do SPI.
- Log da ronda: `docs/research/2026-12-12-round-131.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: NÃO.** Nenhum mês novo, nenhuma revisão, nenhum
dia novo, nenhuma interrupção, nenhuma publicação nova do
BCB localizada. Ronda local apenas; excluída de qualquer
lote ou manifesto de upload.

## 10.50 Décima quarta volta Drex (dez/2026): a página oficial segue imóvel na nona leitura; uma agenda de terceiros estima 15/12/2026 para o relatório da fase 2 — sem confirmação no calendário do BCB; a ANCORD confirma participação no 3º Encontro do GTT (16/12)

Décima quarta volta da fila original (#3), actualizando a
ronda 122 (§10.47). **FATO NOVO: SIM** — (a) confirmação
datada nova: a ANCORD confirmou participação no 3º Encontro
do GTT da CVM de 16/12/2026, com representante nomeada e
local exacto, detalhes que os docs ainda não tinham; (c)
fonte nova nos docs regista pela primeira vez uma data
estimada para o relatório da fase 2 do Drex (15/12/2026),
explicitamente sem confirmação oficial — registada como
expectativa não verificada, não como facto do BCB. Sujeita
ao freeze de upload até 31/12/2026; nada foi enviado ao
GitHub.

### 1. Página oficial do piloto Drex — nona leitura idêntica (12/12/2026)

Re-leitura ao vivo de `bcb.gov.br/estabilidadefinanceira/piloto-drex`
em 12/12/2026, ~07h37 -03: "Fase 2 (Encerrada)" e "Fase 1
(Encerrada)"; "Relatório do Piloto Drex fase 2 (em
construção)" continua sem link (o da fase 1 tem link);
nenhuma menção a 2025, 2026, 2027, "Fase 3" ou lançamento
no conteúdo lido; "Notas à imprensa" com os mesmos 2 itens
sem data exibida. É a nona leitura seguida sem alteração
(a ronda 122 não re-leu ao vivo; o estado era o da 8ª,
ronda 112). Re-verificação idêntica, por si só, não é facto
novo.

### 2. Data estimada de 15/12/2026 para o relatório da fase 2 — não confirmada

A agenda cripto e regulatória da CriptoNoticias BR, lida
integralmente em 12/12/2026, lista para **15/12/2026**
"Relatório e balanço da 2ª fase de testes do piloto Drex",
classificado pela própria agenda como **"Data estimada ·
sem confirmação no calendário oficial"**, com a nota de que
a data não consta do calendário do BCB e o cartão não leva
selo oficial. É a primeira data associada ao relatório nos
docs deste tópico — até aqui só havia "em construção" sem
prazo (§§10.25, 10.47). Fica registada como expectativa de
terceiros, **não verificada**: a página oficial lida hoje
não anuncia data nenhuma. Verificação devida na volta de
15–16/12: se o relatório sair, fecha-se o item aberto desde
nov/2025; se não sair, a estimativa fica refutada e deve
ser corrigida nos docs. Para o BankProof, o ponto é o
contraste: um relatório de piloto encerrado há mais de um
ano continua sem data oficial, enquanto o real tokenizado
privado (Open BRL, §10.47) já tem desenho de reserva
reportado — a prova pública de reservas não pode depender
de calendário não publicado.

### 3. ANCORD no 3º Encontro do GTT (16/12/2026)

Brasil Inovador (peça de ~11/12/2026, lida integralmente
em 12/12/2026) reporta, segundo informações divulgadas pela
própria ANCORD, que a associação confirmou participação no
3º Encontro com o Mercado do GTT da CVM (16/12/2026,
9h–13h, São Paulo), com representação institucional de
**Maria Adelaide Aquino**, diretora de Relações
Institucionais, nos painéis temáticos; o local exacto é o
**auditório Steffi e Max Perlman, no Insper**. A pauta
reportada repete a já registada (§10.38: Piloto DLT às
9h40, ações tokenizadas às 11h40) e acrescenta a ênfase da
ANCORD em delimitação de responsabilidades de custódia,
supervisão e modelos de liquidação. Sem facto novo sobre o
Piloto DLT em si; ler o encontro depois de 16/12.

### 4. Não-novidades verificadas

- **Open BRL**: buscas nesta ronda devolvem só o já
  registado — anúncio de 27/11/2026, operações esperadas no
  1º trimestre de 2027 (Valor, via LatAm Rails #7 e
  OneSafe, peças de dez/2026), reservas em títulos federais
  de curto prazo (Folha, via LatAm Rails), uso para
  pagamentos dentro da B3 ainda dependente de aprovação do
  BCB (Folha). Nenhuma autorização, composição final ou
  regra de resgate nova localizada desde a §10.47.
- **Drex na imprensa**: Vault Capital (lido 25/11/2026),
  Investidor10 (consulta de 20/11/2026) e Silverbullet
  (02/12/2026, actualizado 06/12/2026) repetem o estado
  registado (fases encerradas, relatório em construção,
  retomada esperada só em 2027, 55 participantes).
- Sem afirmação de solvência sobre nenhuma instituição
  nomeada; dados sintéticos apenas no projecto.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Página oficial do piloto Drex | Fases 1 e 2 "Encerrada"; relatório da fase 2 "em construção" sem link; sem 2025/2026/2027/"Fase 3"/lançamento; 2 notas à imprensa | BCB, lida ao vivo em 12/12/2026 ~07h37 -03 (9ª leitura idêntica) |
| Relatório da fase 2 — data estimada | 15/12/2026, "sem confirmação no calendário oficial" | CriptoNoticias BR, agenda lida em 12/12/2026 (não verificada) |
| 3º Encontro do GTT — ANCORD | Participação confirmada; Maria Adelaide Aquino; auditório Steffi e Max Perlman (Insper), 16/12/2026, 9h–13h | Brasil Inovador (~11/12/2026), segundo a ANCORD |
| Open BRL | Sem autorização/composição/regra nova desde a §10.47 | Buscas nesta ronda |

Não verificado: a data de 15/12/2026 para o relatório da
fase 2 (estimativa de terceiros, ausente da página
oficial); texto primário da ANCORD (só via Brasil
Inovador); composição final da reserva e regra de resgate
da Open BRL; autorização do BCB/CVM.

### Referências desta secção

- Banco Central do Brasil (2026), "Piloto Drex" —
  `https://www.bcb.gov.br/estabilidadefinanceira/piloto-drex`,
  lida ao vivo em 12/12/2026.
- CriptoNoticias BR (2026), "Agenda Cripto e Regulatória" —
  `https://www.criptonoticias.com.br/agenda`, lida
  integralmente em 12/12/2026.
- Brasil Inovador (dez/2026), "ANCORD debate ações
  tokenizadas e Piloto DLT no GTT da CVM" —
  `https://brasilinovador.com.br/ancord-debate-acoes-tokenizadas-e-piloto-dlt-no-gtt-da-cvm/`,
  lida integralmente em 12/12/2026.
- LatAm Rails #7 (dez/2026) e OneSafe (dez/2026), Open BRL
  — via busca, re-verificação das §§10.44/10.47.
- Log da ronda: `docs/research/2026-12-12-round-132.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (a) Confirmação datada da participação da
ANCORD no 3º Encontro do GTT de 16/12/2026, com
representante e local exacto (Brasil Inovador, ~11/12/2026);
(c) primeira data estimada para o relatório da fase 2 do
Drex nos docs — 15/12/2026, explicitamente sem confirmação
no calendário do BCB (CriptoNoticias BR, lida em
12/12/2026), registada como não verificada. A página
oficial imóvel (9ª leitura) não é, por si, facto novo. Esta
ronda PODE ser proposta para um lote de upload nomeando
estes factos — sujeita ao freeze vigente até à decisão de
ScorpionCodeBr em 31/12/2026.

## 10.51 Décima quinta volta SGS (dez/2026): agregados idênticos em out/2026 — mas o IOF por decreto da §10.48 virou IR de 5% em lei (PL 6.155/2026 aprovado e enviado à sanção)

Décima quinta volta da fila original (#1), actualizando a
ronda 130 (§10.48); as rondas 130–139 fecharam a décima
quarta volta. **FATO NOVO: SIM** — (a) evento datado novo e
(d) correcção do enquadramento da §10.48: a cobrança sobre
os títulos incentivados não ficou no anúncio de IOF por
decreto de 07/12/2026; o Congresso aprovou o PL 6.155/2026
com IR retido na fonte de 5% e enviou o texto à sanção na
madrugada de 11/12/2026. Sujeita ao freeze de upload até
31/12/2026; nada foi enviado ao GitHub.

### 1. Agregados M1–M4 e K — re-coleta directa, sem mês novo nem revisão

Re-coleta directa na API do SGS em 12/12/2026 (~15h38 -03;
a série 27813 devolveu HTTP 403 na leitura de texto e foi
lida ao vivo no navegador, mesmo valor). Última observação
continua **out/2026**, valores idênticos aos das rondas
anteriores (R$ mil, fim de período): base restrita
(1788) 438.019.276; M1 (27791) 650.687.929; M2 (27810)
7.910.949.081; M3 (27813) 14.266.116.876; M4 (27815)
16.173.898.265; multiplicador K (7534) 1,47. O M1 com
ajuste sazonal (27841) continua parado em set/2026
(650.724.890). As séries diárias da poupança 23/24 seguem
paradas em 13/11/2026 e a de remuneração (25) em
10/12/2026 (0,6447) — nenhum avanço desde a ronda 120.
Re-verificação idêntica não é facto novo; a divulgação de
nov/2026 continua esperada para 28/12/2026 (confirmação
secundária, §10.48).

### 2. Do anúncio de IOF à lei de IR — o que o Congresso aprovou

A §10.48 registou o anúncio de 07/12/2026 como IOF por
decreto ainda não editado, com calibragem divergente nas
fontes (equivalente a 5% do IR vs 5% sobre o rendimento) e
lista de títulos por definir. Essa divergência fica
resolvida por outra via: segundo o Reforma Tributária
(11/12/2026, lido integralmente), a ideia do decreto de
IOF **foi abandonada** e permanece o IRRF previsto em lei;
as notícias das Agências Câmara e Senado consultadas pelo
Bittar Antunes (12/12/2026, lido integralmente) não tratam
do decreto nem esclarecem se ele ainda será editado —
regista-se o abandono como reportado por uma fonte, não
como acto oficial lido.

Cronologia reportada (Fatorial, actualizado 11/12/2026;
TV7 com informações da Agência Câmara, 11/12/2026; Reforma
Tributária, 11/12/2026 — todos lidos integralmente em
12/12/2026): Câmara aprovou o PL 6.155/2026 em 09/12/2026
(361 a 122, substitutivo do relator Claudio Cajado);
Senado aprovou com alterações em 10/12/2026 (47 a 25); a
Câmara concluiu a votação na madrugada de 11/12/2026,
mantendo apenas a emenda do Senado sobre FII/Fiagro, e o
texto seguiu para **sanção presidencial** — sem sanção
registada nas fontes consultadas até à manhã de
12/12/2026 (Bittar Antunes). O presidente tem 15 dias
úteis para sancionar ou vetar; pela anterioridade anual,
para produzir efeitos em 2027 a lei precisa ser publicada
até 31/12/2026 (Fatorial; KLA Advogados via Bittar
Antunes).

Conteúdo reportado do texto enviado à sanção:

- **IRRF de 5% sobre os rendimentos de pessoas físicas**
  em LCI, LCA, CRI, CRA e LIG, a partir de 01/01/2027, sem
  tabela regressiva. Divergência de nomenclatura nas
  fontes: o texto da Agência Câmara reproduzido pela TV7
  lista "LCA, LCI, RCA, RCI e LIG", enquanto Fatorial e
  Reforma Tributária listam CRI/CRA; o Lucas Canuto
  (actualizado 11/12/2026, via busca) assinala a mesma
  divergência. A redação definitiva só se confirma com a
  publicação da lei.
- **Transição:** títulos emitidos **e integralizados até
  31/12/2026** mantêm a isenção até ao vencimento,
  inclusive no mercado secundário. Ponto em aberto
  (KLA via Bittar Antunes): títulos emitidos em 2026 só
  parcialmente integralizados até ao fim do ano.
- **FII e Fiagro:** os mesmos 5% incidem sobre os
  rendimentos que os fundos obtêm nessas aplicações novas;
  a distribuição ao cotista pessoa física segue isenta nas
  condições legais (Fatorial; TV7/Agência Câmara).
- **Fora da cobrança:** debêntures incentivadas, LCD,
  letras hipotecárias, CDA, WA, CDCA e a poupança
  (Fatorial; Reforma Tributária para LH/CDA/WA/CDCA).
- **Estimativa oficial inalterada:** ~R$ 4 bi em 2027 e
  R$ 16,9 bi até 2030 (Fatorial; a mesma do anúncio de
  07/12 registado na §10.48).
- **CSLL dos bancos:** o mesmo PL eleva a alíquota de 20%
  para 25%, com efeitos quatro meses após a publicação
  (abril/2027 nas fontes); expectativa de R$ 5 bi em 2027
  e R$ 21,2 bi em 2027–2030 (Reforma Tributária). A
  Febraban criticou a medida (idem) — posição de parte
  interessada.

**Leitura para o projecto (interpretação, não facto
novo):** a §10.48 concluiu que o passivo relevante é saldo
+ regime + data de vigência. O texto aprovado acrescenta
um quarto elemento: **data de emissão/integralização do
próprio título** — a partir de 2027 coexistem, no mesmo
banco e na mesma classe (LCI/LIG, 58% do funding SBPE),
duas safras com regimes fiscais distintos, e a isenção
acompanha o papel no secundário. Um atestado de solvência
que some o estoque de LCI/LIG sem separar a safra
pré-2027 da pós-2027 esconde o custo de captação que a
renovação vai impor — exactamente o tipo de distinção que
a prova tem de vincular ao objecto, não deixar na prosa
circundante. O mesmo vale, em miniatura, para a CSLL: a
carga sobre o lucro bancário muda por data de publicação
+ quatro meses, não por exercício fechado.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| M1/M2/M3/M4 fim de período, out/2026 | 650.687.929 / 7.910.949.081 / 14.266.116.876 / 16.173.898.265 (R$ mil) — idênticos | BCB SGS 27791/27810/27813/27815, API directa 12/12/2026 |
| Base restrita e K, out/2026 | 438.019.276 (R$ mil); K = 1,47 — idênticos | BCB SGS 1788/7534 |
| M1 ajuste sazonal; poupança diária 23/24/25 | set/2026; 13/11/2026; 13/11/2026; 10/12/2026 (0,6447) — sem avanço | BCB SGS 27841/23/24/25 |
| PL 6.155/2026 | Câmara 09/12 (361–122), Senado 10/12 (47–25), Câmara conclui madrugada 11/12; enviado à sanção, sem sanção registada até à manhã de 12/12 | Fatorial (act. 11/12); TV7/Agência Câmara (11/12); Bittar Antunes (12/12) |
| IRRF títulos incentivados | 5% sobre rendimentos de PF em LCI/LCA/CRI/CRA/LIG a partir de 01/01/2027; emitidos e integralizados até 31/12/2026 isentos até ao vencimento, incl. secundário | Fatorial; Reforma Tributária (11/12); TV7 (lista RCA/RCI) |
| CSLL bancos | 20% → 25%, efeitos 4 meses após publicação; R$ 5 bi (2027), R$ 21,2 bi (2027–2030) estimados | Reforma Tributária (11/12/2026) |

Não verificado: texto primário do PL/redação final (páginas
da Câmara e do Senado bloqueadas para leitura directa nesta
ronda); sanção/veto; abandono formal do decreto de IOF
(reportado só pelo Reforma Tributária); nomenclatura
CRI/CRA vs RCI/RCA na redação final.

### Referências desta secção

- Banco Central do Brasil (2026), SGS — séries 1788,
  27791, 27810, 27813, 27815, 7534, 27841, 23, 24, 25,
  consultadas directamente via API em 12/12/2026
  (`api.bcb.gov.br/dados/serie/bcdata.sgs.{código}/dados/ultimos/3`).
- Fatorial Investimentos / Jansen Costa (dez/2026,
  actualizado 11/12/2026), "Imposto de renda sobre LCI e
  LCA: o que muda" —
  `https://fatorialinvest.com.br/visao-do-mercado/imposto-de-renda-lci-lca/`
  — lido integralmente em 12/12/2026.
- TV7 (11/12/2026), "Projeto que cria taxação de big techs
  é enviado à sanção presidencial" (com informações da
  Agência Câmara) —
  `https://tv7.com.br/economia/projeto-que-cria-taxacao-de-big-techs-e-enviado-a-sancao-presidencial/`
  — lido integralmente em 12/12/2026.
- Reforma Tributária / Enzo Bernardes (11/12/2026),
  "Congresso aprova projeto que tributa títulos isentos,
  eleva CSLL de bancos e cria Cide-Digital; texto vai à
  sanção" —
  `https://www.reformatributaria.com/reforma-tributaria-congresso-nacional/congresso-aprova-projeto-que-tributa-titulos-isentos-eleva-csll-de-bancos-e-cria-cide-digital-texto-vai-a-sancao/`
  — lido integralmente em 12/12/2026.
- Bittar Antunes Estates (12/12/2026), "IR de 5% sobre
  novas LCI e CRI: Congresso aprova e vai à sanção" —
  `https://www.bittarantunes.com/post/congresso-aprova-ir-5-lci-cri-lig-2027-sancao`
  — lido integralmente em 12/12/2026; cita Agência Câmara,
  Agência Senado, Secovi-SP e KLA Advogados (11/12/2026).
- Lucas Canuto (10/12/2026, actualizado 11/12/2026), "LCI e
  LCA vão pagar 5% de IR? O que foi aprovado" — via busca;
  divergência RCA/RCI vs CRI/CRA.
- Log da ronda: `docs/research/2026-12-12-round-140.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (a/d) O PL 6.155/2026 foi aprovado
(Câmara 09/12, Senado 10/12, conclusão na madrugada de
11/12/2026) e enviado à sanção, substituindo o anúncio de
IOF por decreto da §10.48 por IRRF de 5% em lei sobre
LCI/LCA/CRI/CRA/LIG novos, com isenção preservada para
títulos emitidos e integralizados até 31/12/2026, extensão
a FII/Fiagro e CSLL dos bancos de 20% para 25% — factos
datados ainda sem entrada nos docs. Os agregados idênticos
não são facto novo. Esta ronda PODE ser proposta para um
lote de upload nomeando estes factos — sujeita ao freeze
vigente até à decisão de ScorpionCodeBr em 31/12/2026.

## 10.52 Décima quinta volta MED/SPI (dez/2026): o dia 11/12 do SPI entra (300,89 milhões de Pix, R$ 150,17 bi) e 10/12 é revisto em alta (+47.217 Pix); MED imóvel pela quarta coleta seguida

Décima quinta volta da fila, actualizando a ronda 131
(décima quarta volta). Re-coleta directa na fonte primária
(BCB/Olinda) em 12/12/2026, ~16h37 -03.
**FATO NOVO: SIM** — dia novo publicado e revisão de valor
(critérios a/b do gate de 09/12/2026, 22h08).

A série diária do SPI (`PixLiquidadosAtual`) passa a
**2.230 dias, 03/11/2020–11/12/2026** (SHA-256
`2cb6d891…9da`, diferente do das rondas 111/121/131). O
lag registado na §10.49 fechou: foi atraso de publicação,
não revisão oculta. O dia novo, **sexta-feira 11/12/2026:
300.893.205 Pix liquidados, R$ 150,17 bi (Total
150.166.520,72 em R$ mil), média R$ 499,07**; canal
primário 299.775.458, secundário 1.117.747. É a segunda
sexta-feira mais forte da sequência recente depois do
recorde de 04/12/2026 (330.506.576 Pix, R$ 188,19 bi), que
segue intacto como máximo da série. Ao mesmo tempo,
**10/12/2026 foi revisto em alta**: 308.444.043 →
**308.491.260 Pix (+47.217, todos no canal primário)**,
Total R$ 182.522.909,56 → R$ 182.535.523,86 mil
(+R$ 12,6 milhões), média R$ 591,75 → R$ 591,70. Nenhum
outro registo da série mudou (diff registo a registo contra
a ronda 131: 1 dia novo, 1 dia revisto, 0 removidos). É o
mesmo padrão das revisões diárias já detectadas nas rondas
41, 61, 91 e 111: o dia mais recente publicado é
provisório e sobe na coleta seguinte — para o BankProof, um
atestado ancorado no "último dia" do trilho tem de carregar
a data de coleta, não só a data do dado.

Os outros três payloads seguem **byte a byte idênticos**
aos das rondas 111, 121 e 131: `EstatisticasFraudesPix`
(58 meses, jan/2022–out/2026; SHA-256 `2c3953ad…61386` —
quarta coleta seguida imóvel, ~29 horas desde a ronda 111,
sem sexta onda; nov/2026 continua por publicar, divulgação
esperada 28/12/2026), `PixDisponibilidadeSPI` (69 meses,
fev/2021–out/2026, out/2026 = 99,99176%; SHA-256
`12793fe2…8ef`) e `PixInterrupcaoSPI` (só 22/08/2026,
10m55s; SHA-256 `11a78425…d91`). Nenhuma interrupção nova
do SPI, nenhuma publicação nova do BCB sobre MED/SPI
localizada.

Imprensa secundária: a instabilidade de canal continua sem
virar evento do trilho. O aplicativo do Banco do Brasil
teve falha de login no fim da tarde de sexta-feira
11/12/2026 (pico de reclamações ~17h50 -03 no
Downdetector; recuperação a partir das ~18h, normalizado
~18h30), com o banco a declarar a TecMundo que os canais
digitais já operavam normalmente, sem detalhar a causa
(guiadeti.com.br e melhorestech.com, 11–12/12/2026, via
busca). A monitorização D24 (statusstack.com, via busca)
regista ainda incidentes de conversão Pix por erro de home
banking em 12/12/2026 (PicPay, resolvido 08h57; Banco
Inter, resolvido 16h53 e novo episódio identificado 17h08
— horários como reportados pela fonte). O endpoint oficial
de interrupções segue sem evento novo: consistente com
falha de canal das instituições, não do SPI. Sem
confirmação oficial, fica como observação secundária. Um
resultado de busca (staging.ecloudms.com) voltou a aparecer
datado no futuro ("segunda (14)") e foi descartado como não
fiável, como na ronda 131. As peças sobre o MED (ecarts,
05/12/2026, números exactos inalterados 31.665.351 /
2.876.409 / 28.788.949; creditometro.com.br) repetem o já
registado (§§10.21, 10.24, 10.27).

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| SPI diário, 11/12/2026 (novo) | 300.893.205 Pix; R$ 150,17 bi; média R$ 499,07 | BCB Olinda `PixLiquidadosAtual`, 12/12/2026 ~16h37 -03 |
| SPI diário, 10/12/2026 (revisto) | 308.444.043 → 308.491.260 Pix (+47.217); Total +R$ 12,6 mi; média 591,75 → 591,70 | idem, diff vs ronda 131 |
| Série SPI diária | 2.230 dias, 03/11/2020–11/12/2026; recorde 04/12/2026 intacto | idem |
| MED mensal | 58 meses até out/2026, idêntico às rondas 111/121/131 | BCB Olinda `EstatisticasFraudesPix` |
| Disponibilidade/interrupções SPI | 69 meses, out/2026 99,99176%; só 22/08/2026, 10m55s — idênticos | BCB Olinda `PixDisponibilidadeSPI`/`PixInterrupcaoSPI` |

### Referências desta secção

- Banco Central do Brasil (2026), dados abertos Olinda —
  `EstatisticasFraudesPix`, `PixLiquidadosAtual`,
  `PixDisponibilidadeSPI`, `PixInterrupcaoSPI` — consultados
  directamente em 12/12/2026, ~16h37 -03; arquivos brutos e
  SHA-256 no log da ronda
  (`docs/research/2026-12-12-round-141.md`).
- guiadeti.com.br (11/12/2026), "Instabilidade no app do
  Banco do Brasil é resolvida por volta das 18h30" — via
  busca; cita TecMundo e Downdetector.
- melhorestech.com (11/12/2026), "Banco do Brasil fora do
  ar: app tem instabilidade no login e Pix nesta sexta
  (11)" — via busca.
- D24 via statusstack.com (incidentes de 12/12/2026,
  PicPay e Banco Inter) — via busca; degradações de canal,
  sem confirmação oficial de falha do SPI.
- ecarts.com.br (05/12/2026) e creditometro.com.br —
  re-verificados por busca, sem números novos.
- Log da ronda: `docs/research/2026-12-12-round-141.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (a/b) Dia novo do SPI publicado
(11/12/2026: 300.893.205 Pix, R$ 150,17 bi) e revisão em
alta de 10/12/2026 (+47.217 Pix), fechando o lag aberto na
§10.49. O MED imóvel e a disponibilidade idêntica não são
facto novo. Esta ronda PODE ser proposta para um lote de
upload nomeando estes factos — sujeita ao freeze vigente
até à decisão de ScorpionCodeBr em 31/12/2026.

## 10.53 Décima quinta volta Drex (dez/2026): página oficial imóvel na décima leitura; testemunha independente de 11/12/2026 confirma o estado e traz dois registos oficiais que faltavam (nota da Secom actualizada em 27/10/2026; relatório da fase 2 era esperado no 3º trimestre de 2025); escala das stablecoins de real medida pela primeira vez nos docs (~US$ 71 milhões)

Décima quinta volta da fila original (#3), actualizando a
ronda 132 (§10.50). **FATO NOVO: SIM** — (c) fonte
independente nova nos docs (CryptoGuardz, documentos
conferidos em 11/12/2026) confirma o estado da página
oficial nessa data e regista dois factos oficiais ainda
ausentes dos docs: a nota da Secretaria de Comunicação
Social actualizada em 27/10/2026 e a expectativa original
do relatório da fase 2 para o 3º trimestre de 2025
(Relatório de Riscos do BCB, ago/2025); (c) Zayra
(actualizado em 08/12/2026) traz a primeira medida de
escala das stablecoins de real nos docs. Sujeita ao freeze
de upload até 31/12/2026; nada foi enviado ao GitHub.

### 1. Página oficial do piloto Drex — décima leitura idêntica (12/12/2026)

Re-leitura ao vivo de `bcb.gov.br/estabilidadefinanceira/piloto-drex`
em 12/12/2026, ~17h37 -03: "Fase 1 (Encerrada)" e "Fase 2
(Encerrada)"; "Relatório do Piloto Drex fase 2 (em
construção)" continua sem link; nenhuma menção a 2025,
2026, 2027, "Fase 3" ou lançamento; "Notas à imprensa" com
os mesmos 2 itens sem data exibida. Décima leitura seguida
sem alteração. Re-verificação idêntica, por si só, não é
facto novo. A data estimada de 15/12/2026 para o relatório
(§10.50, CriptoNoticias BR, sem confirmação oficial)
continua por verificar — a agenda lida por busca nesta
ronda mantém o cartão como "Data estimada · sem
confirmação no calendário oficial".

### 2. Testemunha independente de 11/12/2026 e dois registos que faltavam

CryptoGuardz, "O que é Drex? O real digital em dezembro de
2026" (documentos conferidos em 11/12/2026; lido
integralmente em 12/12/2026), confirma de forma
independente: em 11/12/2026 a página do Piloto Drex
mostrava as fases 1 e 2 encerradas, o relatório da fase 2
"em construção" e nenhuma data de lançamento. Dois
registos oficiais citados por essa fonte ainda não estavam
nos docs:

- **Nota da Secom actualizada em 27/10/2026** ("DREX não
  substituirá dinheiro em espécie e nem servirá para
  monitorar população", publicada em 24/01/2025): descreve
  ainda a plataforma como ambiente em desenvolvimento com
  tecnologia de registro distribuído, distingue Drex de
  atacado (emitido pelo BCB) e de varejo (emitido pelas
  instituições autorizadas) e invoca Lei do Sigilo Bancário
  e LGPD. É o texto oficial mais recente localizado sobre o
  desenho — e continua a descrever DLT, sem anunciar a
  troca por gravames reportada pela imprensa em 2025.
- **O relatório da fase 2 era esperado no 3º trimestre de
  2025**: o Relatório de Riscos e Oportunidades Sociais,
  Ambientais e Climáticos do BCB (ago/2025, §5.5) previa o
  documento da fase 2 para o 3º trimestre de 2025 e dizia
  não haver data específica de lançamento. Mais de um ano
  depois desse prazo, o relatório segue "em construção" —
  a estimativa de terceiros de 15/12/2026 (§10.50) cai,
  portanto, cerca de 15 meses depois da expectativa oficial
  original. Para o BankProof: prazos de publicação sem
  compromisso verificável são exactamente o que uma prova
  pública datada e contínua deve substituir.

A mesma fonte regista que a nota do BCB citada pelo
Cointelegraph Brasil (07/11/2025) sobre a fase 3 sem
blockchain não foi localizada no site do BCB — consistente
com o estado registado nos docs (mudança só na imprensa,
sem documento oficial).

### 3. Escala das stablecoins de real — primeira medida nos docs

Zayra, "Seis bancos rivais vão dividir um projeto em comum
na B3" (actualizado em 08/12/2026; lido integralmente em
12/12/2026), sobre a Open BRL (§§10.44, 10.47, 10.50):
a plataforma de dados DIA, citada pelo CoinDesk, contava
**cerca de US$ 71 milhões em oferta verificada de cinco
tokens** de real, liderados por BRLA e BRZ; a BRL1, do
consórcio Mercado Bitcoin/Bitso/Foxbit, tinha valor de
mercado de **US$ 3,4 milhões** (DeFiLlama, via CoinDesk).
Do lado do dólar, dados da Receita Federal via Agência
Brasil: stablecoins concentraram cerca de 80% do volume de
operações com cripto declarado em 2025, com a USDT como
maior parte. A mesma peça regista o paralelo estrangeiro:
a **Open USD**, stablecoin de dólar de mais de 140
empresas operada pela Open Standard (Visa, Mastercard,
Stripe, Shopify, Coinbase), circula desde 30/09/2026, com
Itaú e Bradesco nos dois projectos. E confirma o já
registado: sem regra específica de licenciamento para
emissores locais de stablecoins até dez/2026; voto do BCB
de 22/09/2026 propôs detalhar o envio de informações na
Resolução BCB 520, incluindo provas de reservas, com
dispositivos previstos para 01/01/2027 — ou seja, a Open
BRL (estreia esperada no 1º trimestre de 2027) pode nascer
já sob exigência de prova de reservas reportada ao BCB.
Números de escala são de fontes secundárias (DIA/CoinDesk,
DeFiLlama/CoinDesk), registados como reportados, não
verificados primariamente nesta ronda.

### 4. Não-novidades verificadas

- **Open BRL**: nenhuma autorização, composição final de
  reserva ou regra de resgate nova localizada desde a
  §10.50 (LatAm Rails #7 e peças de dez/2026 repetem o
  registado). Uma peça (EconReal) afirma que uma "decisão
  do BCB em 15/12/2026" definiria a conformidade da Open
  BRL — sem fonte oficial localizada; registada como não
  verificada e provavelmente confusão com a data estimada
  do relatório do Drex (§10.50).
- **3º Encontro do GTT (16/12/2026)**: Livecoins
  (11/12/2026) e Let's Money repetem a pauta já registada
  (§§10.38, 10.50); ler o encontro depois de 16/12.
- Sem afirmação de solvência sobre nenhuma instituição
  nomeada; dados sintéticos apenas no projecto.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Página oficial do piloto Drex | Fases 1 e 2 "Encerrada"; relatório da fase 2 "em construção" sem link; sem 2025/2026/2027/"Fase 3"/lançamento; 2 notas à imprensa | BCB, lida ao vivo em 12/12/2026 ~17h37 -03 (10ª leitura idêntica) |
| Estado da página em 11/12/2026 | Fases encerradas, relatório "em construção", sem data de lançamento | CryptoGuardz (documentos conferidos em 11/12/2026) |
| Nota da Secom sobre o Drex | Publicada 24/01/2025, actualizada 27/10/2026; DLT; atacado/varejo; sigilo bancário e LGPD | Secom via CryptoGuardz (lido 12/12/2026) |
| Relatório da fase 2 — expectativa original | 3º trimestre de 2025; sem data de lançamento | BCB, Relatório de Riscos (ago/2025), via CryptoGuardz |
| Stablecoins de real — oferta verificada | ~US$ 71 milhões, cinco tokens (BRLA, BRZ à frente); BRL1 US$ 3,4 milhões | DIA e DeFiLlama via CoinDesk, via Zayra (08/12/2026) — reportado, não verificado primariamente |
| Open USD | Circula desde 30/09/2026; Open Standard; Itaú e Bradesco nos dois projectos | Zayra (08/12/2026) |

Não verificado: a data de 15/12/2026 para o relatório da
fase 2 (estimativa de terceiros, §10.50); a alegada decisão
do BCB de 15/12/2026 sobre a Open BRL (EconReal, sem fonte
oficial); números de escala das stablecoins de real
(secundários); composição final da reserva e regra de
resgate da Open BRL; autorização do BCB/CVM.

### Referências desta secção

- Banco Central do Brasil (2026), "Piloto Drex" —
  `https://www.bcb.gov.br/estabilidadefinanceira/piloto-drex`,
  lida ao vivo em 12/12/2026.
- CryptoGuardz (dez/2026), "O que é Drex? O real digital em
  dezembro de 2026" —
  `https://cryptoguardz.com/pt-br/blog/drex-o-que-e/`,
  documentos conferidos em 11/12/2026, lida integralmente
  em 12/12/2026.
- Zayra (08/12/2026), "Seis bancos rivais vão dividir um
  projeto em comum na B3" —
  `https://blog.zayra.com/seis-bancos-rivais-vao-dividir-um-projeto-da-b3-em-comum/`,
  lida integralmente em 12/12/2026.
- CriptoNoticias BR (2026), agenda — via busca, cartão de
  15/12/2026 inalterado (§10.50).
- Livecoins (11/12/2026) e Let's Money (dez/2026), 3º
  Encontro do GTT — via busca, pauta já registada.
- EconReal (dez/2026), Open BRL — via busca; alegação de
  decisão do BCB em 15/12/2026 não verificada.
- Log da ronda: `docs/research/2026-12-12-round-142.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (c) Fonte independente nova nos docs
(CryptoGuardz, documentos conferidos em 11/12/2026)
confirma o estado da página oficial e traz dois registos
oficiais ausentes: nota da Secom actualizada em
27/10/2026 e expectativa original do relatório da fase 2
para o 3º trimestre de 2025 (BCB, ago/2025); (c) primeira
medida de escala das stablecoins de real nos docs
(~US$ 71 milhões de oferta verificada; BRL1 US$ 3,4
milhões — DIA/DeFiLlama via CoinDesk, via Zayra
08/12/2026) e o paralelo Open USD (desde 30/09/2026). A
página oficial imóvel (10ª leitura) não é, por si, facto
novo. Esta ronda PODE ser proposta para um lote de upload
nomeando estes factos — sujeita ao freeze vigente até à
decisão de ScorpionCodeBr em 31/12/2026.

## 10.54 Décima sexta volta SGS (dez/2026): agregados idênticos em out/2026; a trava de DTA do Senado caiu na Câmara, o prazo de sanção vai a 04/01/2027 e o IPCA de novembro (4,82% em 12 meses) entra na fonte primária

Décima sexta volta da fila original (#1), atualizando a
ronda 140 (§10.51); as rondas 140–149 fecharam a décima
quinta volta. **FATO NOVO: SIM** — (c) fontes independentes
novas nos docs, lidas integralmente em 13/12/2026, trazem
detalhes do PL 6.155/2026 que a §10.51 não tinha (trava de
DTA derrubada, emendas do Senado aprovadas/rejeitadas,
limiares da Cide-Digital, prazo e sanção tácita, divergência
sobre o envio à sanção) e (a/c) o IPCA de novembro de 2026
divulgado pelo IBGE em 11/12/2026, ainda sem entrada nos
docs. Sujeita ao upload hold do BankProof; nada foi enviado
ao GitHub.

### 1. Agregados M1–M4 e K — re-coleta direta, sem mês novo nem revisão

Re-coleta direta na API do SGS em 13/12/2026 (~01h38 -03).
Última observação continua **out/2026**, valores idênticos
aos da ronda 140 (R$ mil, fim de período): base restrita
(1788) 438.019.276; M1 (27791) 650.687.929; M2 (27810)
7.910.949.081; M3 (27813) 14.266.116.876; M4 (27815)
16.173.898.265; multiplicador K (7534) 1,47. O M1 com
ajuste sazonal (27841) continua em set/2026 (650.724.890).
As séries diárias da poupança 23/24 seguem paradas em
13/11/2026 (saldo R$ 1.004.828.348 mil) e a de remuneração
(25) em 10/12/2026 (0,6447). Re-verificação idêntica não é
fato novo; a divulgação de nov/2026 continua esperada para
28/12/2026 (confirmação secundária, §10.48).

### 2. PL 6.155/2026 — o que as fontes novas acrescentam à §10.51

Três fontes ainda sem entrada nos docs, lidas integralmente
em 13/12/2026: Ruthes Explica (atualizado em 11/12/2026),
Daily Journal (publicado em 11/12/2026, atualizado em
12/12/2026) e Virtual Contábil (publicado em 11/12/2026,
atualizado em 12/12/2026, com revisão em fontes oficiais
nessa data).

- **Trava de DTA derrubada.** O Senado (relatoria de Renan
  Filho, 10/12) reincluiu FII/Fiagro na cobrança de 5% e
  adicionou uma trava sobre ativos fiscais diferidos (DTAs)
  de bancos; na madrugada de 11/12 a Câmara manteve
  FII/Fiagro e **derrubou a trava de DTA** (Ruthes Explica).
  O Daily Journal detalha a mesma decisão por outro ângulo:
  a emenda do Senado que restringia ao crédito rural o uso
  de perdas com inadimplência para abater tributos foi
  rejeitada; as emendas do Senado 2, 4 e 6 a 9 foram
  aprovadas e as 1, 3 e 5 rejeitadas, em votação simbólica
  (fonte citada: Câmara dos Deputados, votações do PL
  6.155/2026; Agência Câmara; InfoMoney, 11/12/2026). A
  ementa do projeto trata também das diferenças temporárias
  de perdas com créditos inadimplidos do art. 6º da Lei
  14.467/2022 (Daily Journal). Para o BankProof: DTA é
  exatamente o tipo de ativo cujo valor depende de regra
  tributária e de lucro futuro — a queda da trava preserva
  o tratamento vigente, mas o episódio mostra que esse
  tratamento pode mudar por emenda em 48 horas; um atestado
  de solvência precisa declarar a regra de DTA sob a qual o
  patrimônio foi calculado.
- **Prazo de sanção e sanção tácita.** O presidente tem 15
  dias úteis do recebimento, o que leva a **04/01/2027**;
  sem sanção nem veto até essa data, o texto é sancionado
  tacitamente (Constituição, art. 66, §§ 1º e 3º — Daily
  Journal). Isso convive com o prazo da §10.51: para o IR
  de 5% produzir efeitos em 2027 pela anterioridade anual, a
  publicação precisa ocorrer até 31/12/2026 — ou seja, uma
  sanção tácita em 04/01/2027 chegaria tarde para esse
  efeito, ponto que nenhuma das fontes lidas resolve.
- **Divergência sobre o envio à sanção, registrada e não
  resolvida.** Ruthes Explica e Daily Journal dizem que o
  texto foi enviado/segue para sanção na madrugada de
  11/12; a Virtual Contábil, revisando fontes oficiais em
  12/12, afirma que na consulta de 12/12 a ficha da Câmara
  indicava que o projeto **aguardava envio à sanção** e que
  as medidas ainda não estavam em vigor. Nenhuma fonte
  localizada nesta ronda registra sanção ou veto até
  13/12/2026.
- **Cide-Digital detalhada.** Alíquota de 5% sobre receitas
  brutas abrangidas no Brasil, apurada mensalmente, apenas
  para grupos que atendam cumulativamente, no ano anterior,
  a pelo menos € 750 milhões de receita bruta global e
  R$ 100 milhões de receita de serviços digitais abrangidos
  no Brasil (Virtual Contábil; Daily Journal concorda nos
  limiares). Serviços abrangidos: publicidade/conteúdo
  promovido a usuários no Brasil, intermediação com ao
  menos uma parte no Brasil e exploração econômica de dados
  de titulares no país (Virtual Contábil).
- **Outros itens do pacote sem entrada anterior nos docs**
  (Daily Journal, fonte única nesta ronda): a retenção da
  Receita Federal sobre valores destinados ao Sistema S
  passa de 3,5% para 7%; a legalização de cigarros
  eletrônicos incluída pelo relator foi derrubada por
  destaque do PSB; segundo o governo, o pacote reforçaria a
  receita da União em R$ 18 bilhões em 2027, abaixo dos
  R$ 22 bilhões inicialmente estimados. Autoria do líder do
  governo Paulo Pimenta (PT-RS), relatoria de Claudio
  Cajado (PP-BA) na Câmara e Renan Filho (MDB-AL) no Senado.
- **FII/Fiagro, precisão nova:** a Emenda nº 6 aprovada
  prevê IRRF definitivo de 5% sobre rendimentos de FII e
  Fiagro nos títulos abrangidos pelo art. 36 do projeto,
  preservada a isenção das distribuições a cotistas pessoas
  físicas que cumprem os requisitos legais (Virtual
  Contábil).

### 3. IPCA de novembro de 2026 — fonte primária, ainda sem entrada nos docs

O IBGE divulgou em 11/12/2026 (Agência de Notícias do
IBGE, lida integralmente em 13/12/2026): IPCA de novembro
de **0,36%** (outubro: 0,14%), acumulado no ano de 4,47% e
**4,82% em 12 meses**; em novembro de 2025 a variação havia
sido de 0,18%. Alimentação e bebidas subiu 1,70%, maior
alta do grupo desde abril de 2022 (2,06%), com tomate
+43,36% como maior impacto individual (0,16 p.p.). INPC de
novembro: 0,41%, 4,89% em 12 meses. Próxima divulgação
(dezembro de 2026): 12/01/2027. Contexto já registrado: o
Copom manteve a Selic em 13,75% a.a. em 09/12/2026
(§10.33) — dois dias antes desta divulgação. Para a
leitura dos agregados: M1 nominal praticamente estável em
out/2026 (§10.51) com inflação de 4,82% em 12 meses
significa M1 real em queda; os docs registram os dois
números lado a lado sem transformar isso em conclusão
monetária.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| M1/M2/M3/M4 fim de período, out/2026 | 650.687.929 / 7.910.949.081 / 14.266.116.876 / 16.173.898.265 (R$ mil) — idênticos | BCB SGS 27791/27810/27813/27815, API direta 13/12/2026 |
| Base restrita e K, out/2026 | 438.019.276 (R$ mil); K = 1,47 — idênticos | BCB SGS 1788/7534 |
| M1 ajuste sazonal; poupança diária 23/24/25 | set/2026; 13/11/2026; 13/11/2026; 10/12/2026 (0,6447) — sem avanço | BCB SGS 27841/23/24/25 |
| Trava de DTA do Senado | Adicionada em 10/12, derrubada pela Câmara na madrugada de 11/12/2026; emendas do Senado 2, 4, 6–9 aprovadas, 1, 3, 5 rejeitadas | Ruthes Explica (act. 11/12); Daily Journal (act. 12/12) |
| Prazo de sanção do PL 6.155/2026 | 15 dias úteis → 04/01/2027; sanção tácita se não houver decisão (art. 66, §§ 1º e 3º) | Daily Journal (act. 12/12/2026) |
| Situação em 12/12/2026 | Divergente: "enviado à sanção" (Ruthes, Daily Journal) vs. ficha da Câmara "aguardava envio à sanção" (Virtual Contábil, revisão de 12/12) | Fontes citadas |
| Cide-Digital | 5% sobre receitas abrangidas; limiares cumulativos € 750 mi global e R$ 100 mi no Brasil (ano anterior) | Virtual Contábil (act. 12/12); Daily Journal |
| IPCA novembro de 2026 | 0,36% no mês; 4,47% no ano; 4,82% em 12 meses; divulgação 11/12/2026 | IBGE, Agência de Notícias (lida 13/12/2026) |

Não verificado: texto primário do PL/redação final; sanção
ou veto; se o envio à sanção ocorreu em 11/12 ou ainda
aguardava em 12/12; efeito de uma eventual sanção tácita em
04/01/2027 sobre a anterioridade do IR de 5%; itens de
fonte única do Daily Journal (Sistema S 3,5%→7%, R$ 18 bi
vs. R$ 22 bi).

### Referências desta seção

- Banco Central do Brasil (2026), SGS — séries 1788,
  27791, 27810, 27813, 27815, 7534, 27841, 23, 24, 25,
  consultadas diretamente via API em 13/12/2026
  (`api.bcb.gov.br/dados/serie/bcdata.sgs.{código}/dados/ultimos/3`).
- Ruthes Explica (dez/2026, atualizado em 11/12/2026),
  "PL 6.155/2026: IR de 5% inclui FIIs/Fiagros e vai à
  sanção" —
  `https://ruthesexplica.com.br/pacote-fiscal-dezembro-2026-iof-lci-lca-debentures-o-que-muda/`
  — lido integralmente em 13/12/2026.
- Daily Journal (11/12/2026, atualizado em 12/12/2026),
  "Câmara aprova projeto que taxa big techs; texto segue
  para sanção presidencial" —
  `https://dailyjournal.news/news/2026-12-11/camara-aprova-projeto-que-taxa-big-techs-e-eleva-csll-de-bancos`
  — lido integralmente em 13/12/2026.
- Virtual Contábil (11/12/2026, atualizado em 12/12/2026),
  "Cide-Digital 2027, FII e Fiagro: entenda o PL 6.155" —
  `https://virtualcontabil.com.br/artigos/cide-digital-2027-publicidade-marketplaces-custos`
  — lido integralmente em 13/12/2026.
- IBGE (11/12/2026), "Com alta em Alimentação e bebidas,
  inflação acelera para 0,36% em novembro", Agência de
  Notícias do IBGE —
  `https://agenciadenoticias.ibge.gov.br/agencia-noticias/2012-agencia-de-noticias/noticias/49020-com-alta-em-alimentacao-e-bebidas-inflacao-acelera-para-0-36-em-novembro`
  — lido integralmente em 13/12/2026.
- Log da ronda: `docs/research/2026-12-13-round-150.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (c) Fontes independentes novas nos docs
(Ruthes Explica, Daily Journal, Virtual Contábil — lidas
integralmente em 13/12/2026) acrescentam à §10.51 a queda
da trava de DTA do Senado, o placar das emendas do Senado,
os limiares da Cide-Digital, o prazo de sanção de
04/01/2027 com sanção tácita e a divergência sobre o envio
à sanção em 12/12; (a/c) IPCA de novembro de 2026 divulgado
pelo IBGE em 11/12/2026 (0,36% no mês, 4,82% em 12 meses),
ainda sem entrada nos docs. Os agregados idênticos não são
fato novo. Esta ronda PODE ser proposta para um lote de
upload nomeando estes fatos — sujeita ao upload hold
vigente do BankProof (lote local entrelaça material
excluído; nada proposto nem enviado agora).

## 10.55 Décima sexta volta MED/SPI (dez/2026): os quatro payloads idênticos pela quinta coleta; uma fonte independente nova (aktium.com.br) confirma os números do MED e traz a comparação jan–out 2025→2026 que faltava; instabilidade de canal na noite de 12/12 sem evento do SPI

Décima sexta volta da fila, actualizando a ronda 141
(décima quinta volta, §10.52). Re-coleta directa na fonte
primária (BCB/Olinda) em 13/12/2026, ~02h15 -03.
**FATO NOVO: SIM** — fonte independente nova confirmando
os números do MED com comparação interanual ainda sem
entrada nos docs, e incidentes de canal datados posteriores
à ronda 141 (critérios a/c do gate de 09/12/2026, 22h08).
Os payloads primários, em si, não mudaram.

Os quatro payloads seguem **byte a byte idênticos** aos das
rondas 111, 121, 131 e 141: `EstatisticasFraudesPix`
(58 meses, jan/2022–out/2026; SHA-256 `2c3953ad…61386` —
quinta coleta seguida imóvel, ~39 horas desde a ronda 111,
sem sexta onda; nov/2026 continua por publicar, divulgação
esperada 28/12/2026), `PixLiquidadosAtual` (2.230 dias,
03/11/2020–11/12/2026; SHA-256 `2cb6d891…9da` — o dia
12/12/2026, sábado, ainda não estava publicado às ~02h15
-03 de 13/12, e 11/12 não foi revisto nesta coleta, ao
contrário do padrão provisório das rondas 41/61/91/111/141;
a confirmar na próxima coleta se 11/12 sobe quando 12/12
entrar), `PixDisponibilidadeSPI` (69 meses,
fev/2021–out/2026, out/2026 = 99,99176%; SHA-256
`12793fe2…8ef`) e `PixInterrupcaoSPI` (só 22/08/2026,
10m55s; SHA-256 `11a78425…d91`). Nota de método: o host
`was-p.bcnet.bcb.gov.br` recusou as quatro ligações nesta
ronda (fecho sem resposta, 3 tentativas cada); a coleta
fez-se pelo host público `olinda.bcb.gov.br`, com hashes
idênticos aos registados — a falha foi de transporte, não
de conteúdo, e não é facto novo sobre o SPI.

Fonte independente nova: **aktium.com.br, "MED do Pix: o
que é e como funciona a devolução"** (actualizado há
2 dias face a 13/12/2026; declara ter consultado as
Estatísticas de Fraude no Pix do BCB em 11/12/2026; via
busca). Confirma os números já registados (jan–out/2026:
31,67 milhões de Pix contestados; R$ 6,49 bi aceitos;
R$ 855 milhões devolvidos, 13,2%; out/2026: 4,07 milhões
de contestações, ~350 mil aceitas) e acrescenta a
comparação interanual que os docs ainda não tinham:
jan–out/2025 foram 14,96 milhões de contestados e
3,32 milhões de aceitas. Verificado nesta ronda contra a
fonte primária: jan–out/2025 = **14.957.075 contestados,
3.322.622 aceitas**; jan–out/2026 = **31.664.874
contestados (+111,7%), 2.876.335 aceitas (−13,4%)**;
out/2026 = 4.072.650 contestados, 350.141 aceitas. Ou
seja: as contestações mais do que duplicaram em um ano
enquanto as aceitações caíram — a taxa de aceitação caiu
de 22,2% para 9,1%. Para o BankProof, é a medida de que o
MED se tornou um canal de contestação de massa com filtro
cada vez mais apertado, não um mecanismo de devolução
proporcional; qualquer prova pública sobre fraude Pix tem
de separar contestado, aceito e devolvido, porque as três
séries movem-se em direcções opostas.

Imprensa secundária: a instabilidade de canal continuou na
noite de 12/12/2026, depois da ronda 141, sem virar evento
do trilho. A Kraken reportou falha de depósitos/saques em
reais via Pix (statusstack.com/pingoru.io, via busca:
investigação 21h10 UTC, resolvido 23h45 UTC de 12/12/2026,
2h35). A monitorização D24 (statusstack.com, via busca)
regista incidentes de conversão Pix por erro de home
banking na Caixa (identificado 22h09, resolvido 22h30 de
12/12) e no Itaú (identificado 23h54 de 12/12, resolvido
00h55 de 13/12; horários como reportados pela fonte). O
endpoint oficial de interrupções segue sem evento novo:
consistente com falha de canal das instituições, não do
SPI. Sem confirmação oficial, fica como observação
secundária. Um resultado de busca (staging.ecloudms.com)
voltou a aparecer datado no futuro ("segunda (14)") e foi
descartado como não fiável, como nas rondas 131 e 141. As
peças sobre o MED (creditometro.com.br, americonunesblog,
piki.digital) repetem o já registado. Nenhuma publicação
nova do BCB sobre MED/SPI localizada.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| MED jan–out/2025 → jan–out/2026 | contestados 14.957.075 → 31.664.874 (+111,7%); aceitas 3.322.622 → 2.876.335 (−13,4%); taxa de aceitação 22,2% → 9,1% | BCB Olinda `EstatisticasFraudesPix`, soma própria 13/12/2026; comparação trazida por aktium.com.br |
| MED mensal | 58 meses até out/2026, idêntico às rondas 111/121/131/141 (5ª coleta) | BCB Olinda, SHA-256 `2c3953ad…61386` |
| SPI diário | 2.230 dias até 11/12/2026, idêntico à ronda 141; 12/12 por publicar às ~02h15 -03 de 13/12; 11/12 sem revisão nesta coleta | BCB Olinda `PixLiquidadosAtual`, SHA-256 `2cb6d891…9da` |
| Disponibilidade/interrupções SPI | 69 meses, out/2026 99,99176%; só 22/08/2026, 10m55s — idênticos | BCB Olinda `PixDisponibilidadeSPI`/`PixInterrupcaoSPI` |

### Referências desta secção

- Banco Central do Brasil (2026), dados abertos Olinda —
  `EstatisticasFraudesPix`, `PixLiquidadosAtual`,
  `PixDisponibilidadeSPI`, `PixInterrupcaoSPI` — consultados
  directamente em 13/12/2026, ~02h15 -03 (host público
  `olinda.bcb.gov.br`; o host `was-p.bcnet.bcb.gov.br`
  recusou as ligações); arquivos brutos e SHA-256 no log da
  ronda (`docs/research/2026-12-13-round-151.md`).
- aktium.com.br (dez/2026, actualizado ~11/12/2026), "MED
  do Pix: o que é e como funciona a devolução" —
  `https://aktium.com.br/blog/med-do-pix` — via busca;
  declara consulta às Estatísticas de Fraude no Pix do BCB
  em 11/12/2026.
- statusstack.com / pingoru.io (12/12/2026) — incidente
  Kraken "BRL PIX Funding Issues" (21h10–23h45 UTC) e
  incidentes D24 Caixa/Itaú — via busca; degradações de
  canal, sem confirmação oficial de falha do SPI.
- creditometro.com.br, americonunesblog.com.br,
  piki.digital — re-verificados por busca, sem números
  novos. staging.ecloudms.com — datado no futuro,
  descartado.
- Log da ronda: `docs/research/2026-12-13-round-151.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (c) Fonte independente nova nos docs
(aktium.com.br) confirma os números do MED e traz a
comparação jan–out 2025→2026, verificada contra a fonte
primária nesta ronda (contestados +111,7%, aceitas
−13,4%); (a/c) incidentes de canal datados da noite de
12/12/2026 (Kraken via Pix; D24 Caixa/Itaú) sem evento
oficial do SPI. Os quatro payloads idênticos não são facto
novo. Esta ronda PODE ser proposta para um lote de upload
nomeando estes factos — sujeita ao upload hold vigente do
BankProof (lote local entrelaça material excluído; nada
proposto nem enviado agora).

## 10.56 Décima sexta volta Drex (dez/2026): página oficial imóvel na décima primeira leitura; fonte nova nos docs (CriptoMedios, 09/12/2026) detalha o enquadramento da Open BRL — reserva só em moeda e títulos do emissor (Res. BCB 520, art. 2º), proibição de reserva algorítmica (art. 65), ambiguidade cambial da Res. 521 e nenhuma licença SPSAV aprovada até 03/12/2026

Décima sexta volta da fila original (#3), atualizando a
ronda 142 (§10.53). **FATO NOVO: SIM** — (c) fonte
independente nova nos docs, lida integralmente em
13/12/2026, traz detalhes do enquadramento regulatório e
do desenho da Open BRL que as §§10.44, 10.47, 10.50 e
10.53 não tinham. Sujeita ao upload hold do BankProof
(lote local entrelaça material excluído); nada foi enviado
ao GitHub.

### 1. Página oficial do piloto Drex — décima primeira leitura idêntica (13/12/2026)

Re-leitura ao vivo de
`bcb.gov.br/estabilidadefinanceira/piloto-drex` em
13/12/2026, 02h45–02h47 -03, incluindo as seções
recolhidas expandidas: "Fase 1 (Encerrada)" e "Fase 2
(Encerrada)"; "Relatório do Piloto Drex fase 2 (em
construção)" como título, sem link; nenhuma ocorrência de
2025, 2026, 2027, "Fase 3", "lançamento", "gravame" ou
"Etapa 2"; "Notas à imprensa" com 2 itens com título
visível (e dois links sem texto entre eles, sem título de
item correspondente — registado como observado, sem
interpretação); "Notícias" com 4 itens. Décima primeira
leitura seguida sem alteração de conteúdo. Re-verificação
idêntica, por si só, não é facto novo. A data estimada de
15/12/2026 para o relatório (§10.50) segue sem confirmação
oficial: a agenda da CriptoNoticias BR lida por busca nesta
ronda mantém o cartão como "Data estimada · sem
confirmação no calendário oficial", agora a 2 dias da data.

### 2. Open BRL — enquadramento e desenho, fonte nova (CriptoMedios, 09/12/2026)

CriptoMedios, "Open BRL: la stablecoin de B3 y seis bancos"
(publicado em 09/12/2026; lido integralmente em
13/12/2026), síntese das entrevistas de Luiz Masagão (B3)
a Valor Econômico, Folha de S.Paulo (via Folhapress/
Diário do Comércio, 30/11/2026), Brazil Journal e Reuters
(via InfoMoney), todas de 27–30/11/2026. O que entra de
novo nos docs:

- **A reserva tem enquadramento normativo explícito**: a
  Resolução BCB 520, art. 2º, define stablecoin como ativo
  virtual lastreado por reservas para manter o valor
  atrelado a moeda fiduciária e só aceita como reserva
  essa moeda e os títulos públicos do governo que a emite
  — uma carteira de títulos federais de curto prazo com
  taxa flutuante mais caixa (desenho já registado na
  §10.47) cumpre o requisito. O art. 65 proíbe às
  prestadoras oferecer stablecoins com reservas
  controladas por algoritmos. Para o BankProof: a regra
  já delimita o objeto da prova (moeda + títulos do
  emissor soberano), mas continua sem exigir prova
  pública contínua da composição — a exigência de provas
  de reservas reportadas ao BCB segue como proposta do
  voto de 22/09/2026 (§10.53), com dispositivos previstos
  para 01/01/2027.
- **Ambiguidade cambial e permissão sem prazo**: a
  Resolução BCB 521 inclui no mercado de câmbio a compra,
  venda ou troca de stablecoins pelas prestadoras, sem
  distinguir dólar de real; pagar com Open BRL dentro da
  bolsa exigiria ainda uma permissão do BCB que, segundo
  Masagão à Folha, não tem prazo. E o regulador vai
  devagar: até 03/12/2026 nenhuma licença SPSAV tinha sido
  aprovada, e a B3 Digitas, do mesmo grupo, seguia em
  exame (CriptoMedios, via a sua nota sobre licenças
  SPSAV). Registado como reportado, não verificado na
  fonte primária nesta ronda.
- **Duas datas de imprensa, nenhuma oficial**: Valor,
  Brazil Journal e Reuters falam do 1º trimestre de 2027
  (já registado); a Folha situa o início da distribuição
  na primeira metade de 2027, após testes de capacidade,
  contratos e capital dos sócios. Emitir e resgatar terá
  custo, ainda sem cifras, e não se sabe para onde irão
  os juros dos títulos da reserva — duas perguntas
  económicas centrais (quem paga o resgate, quem fica com
  o rendimento do lastro) sem resposta pública.
- **Distribuição fechada**: pelo divulgado (InvestNews via
  CriptoMedios), a Open BRL não será vendida em bancos nem
  exchanges; o anúncio não explica como chegaria a uma
  carteira pessoal, apesar de Masagão falar em pagamentos
  do dia a dia. Outras instituições poderão entrar desde o
  arranque, mas os usos propostos passam por um comitê —
  controlo que Masagão relacionou à prevenção de lavagem
  de dinheiro. Até 08/12/2026 a B3 não tinha publicado
  regras de acesso para empresas estrangeiras, e a rede
  (privada ou pública com permissão) segue por anunciar.
- **Precedente interno atrasado**: a B3RL, outra
  stablecoin anunciada pela B3 em 2025, devia sair em
  agosto ou setembro de 2026 (InvestNews) e segue sem
  data — o histórico do próprio emissor recomenda tratar
  o 1º trimestre de 2027 como estimativa.
- **Motivação declarada**: as conversas entre os sócios
  levavam cerca de três meses quando o acordo se tornou
  público; a B3 quer abrir em 2027 uma plataforma de ações
  tokenizadas e precisa de dinheiro na mesma cadeia para
  liquidação em um só passo, inclusive de madrugada
  (investidores asiáticos citados). Cada sócio mantém os
  seus projetos internos; a B3 oferece-se como terreno
  neutro porque um banco pode não querer receber a
  stablecoin de outro.

### 3. Não-novidades verificadas

- **3º Encontro do GTT da CVM (16/12/2026)**: Let's Money
  e Livecoins repetem a pauta já registada (§§10.38,
  10.50, 10.53); a ANCORD confirma participação (já na
  §10.50). Ler o encontro depois de 16/12.
- **Drex na imprensa**: CryptoGuardz (documentos
  conferidos em 11/12/2026, §10.53), Vault Capital,
  Investidor10 e Silverbullet repetem o registado; nenhum
  anúncio oficial novo do BCB sobre o Drex localizado.
- Sem afirmação de solvência sobre nenhuma instituição
  nomeada; dados sintéticos apenas no projecto.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Página oficial do piloto Drex | Fases 1 e 2 "Encerrada"; relatório da fase 2 "em construção" sem link; sem 2025/2026/2027/"Fase 3"/"lançamento"/"gravame"/"Etapa 2"; 2 notas à imprensa, 4 notícias | BCB, lida ao vivo em 13/12/2026 02h45–02h47 -03 (11ª leitura idêntica) |
| Reserva de stablecoin — regra | Só moeda fiduciária e títulos públicos do governo emissor; reserva algorítmica proibida | Res. BCB 520, arts. 2º e 65, via CriptoMedios (09/12/2026) |
| Licenças SPSAV | Nenhuma aprovada até 03/12/2026; B3 Digitas em exame | CriptoMedios (09/12/2026) — reportado, não verificado primariamente |
| Open BRL — datas de imprensa | 1º tri/2027 (Valor/Brazil Journal/Reuters) vs. 1ª metade de 2027 (Folha); nenhuma oficial | CriptoMedios (09/12/2026) |
| Open BRL — custo e juros do lastro | Custo de emissão/resgate sem cifras; destino dos juros desconhecido | CriptoMedios (09/12/2026) |
| B3RL | Anunciada em 2025, esperada ago–set/2026, segue sem data | InvestNews via CriptoMedios |

Não verificado: a data de 15/12/2026 para o relatório da
fase 2 (estimativa de terceiros, §10.50); o estado das
licenças SPSAV na fonte primária; composição final da
reserva, regra e custo de resgate, destino dos juros e
rede da Open BRL; autorização do BCB/CVM.

### Referências desta secção

- Banco Central do Brasil (2026), "Piloto Drex" —
  `https://www.bcb.gov.br/estabilidadefinanceira/piloto-drex`,
  lida ao vivo em 13/12/2026.
- CriptoMedios (09/12/2026), "Open BRL: la stablecoin de
  B3 y seis bancos" —
  `https://criptomedios.com/open-brl-stablecoin-real-b3-bancos/`,
  lida integralmente em 13/12/2026; fontes nela citadas:
  comunicado da B3, Valor Econômico, Folha de S.Paulo via
  Folhapress/Diário do Comércio (30/11/2026), Brazil
  Journal, Reuters via InfoMoney, InvestNews, The Investor
  (28/11/2026), Resoluções BCB 520 e 521 (nov/2025).
- CriptoNoticias BR (2026), agenda — via busca, cartão de
  15/12/2026 inalterado (§10.50).
- Let's Money e Livecoins (dez/2026), 3º Encontro do GTT
  — via busca, pauta já registada.
- Log da ronda: `docs/research/2026-12-13-round-152.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (c) Fonte independente nova nos docs
(CriptoMedios, 09/12/2026, lida integralmente) detalha o
enquadramento da Open BRL: reserva só em moeda e títulos
do emissor (Res. BCB 520, art. 2º), proibição de reserva
algorítmica (art. 65), ambiguidade cambial da Res. 521,
permissão do BCB sem prazo e nenhuma licença SPSAV
aprovada até 03/12/2026; segunda data de imprensa (1ª
metade de 2027, Folha), custo de resgate e destino dos
juros do lastro sem resposta, distribuição fechada e o
precedente atrasado da B3RL. A página oficial imóvel (11ª
leitura) não é, por si, facto novo. Esta ronda PODE ser
proposta para um lote de upload nomeando estes factos —
sujeita ao upload hold vigente do BankProof (lote local
entrelaça material excluído; nada proposto nem enviado
agora).

## 10.57 Décima sétima volta SGS (dez/2026): sem mês novo confirmado; a divergência sobre o envio do PL 6.155/2026 à sanção estreita, a EC 143/2026 entra nos docs e as estimativas fiscais e a redução da Cide-Digital divergem entre fontes

Décima sétima volta da fila original (#1), atualizando a
ronda 150 (§10.54); as rondas 150–159 fecharam a décima
sexta volta. **FATO NOVO: SIM** — (c/e) fontes
independentes novas nos docs estreitam a divergência da
§10.54 sobre o envio à sanção e trazem a Emenda
Constitucional 143/2026, promulgada em 11/12/2026, ainda
sem entrada nos docs; (c) as estimativas do pacote fiscal
e o teto de redução da Cide-Digital divergem entre fontes
lidas integralmente nesta ronda. Sujeita ao upload hold do
BankProof; nada foi enviado ao GitHub.

### 1. Agregados M1–M4 e K — sem re-coleta primária nesta ronda

A tentativa de leitura direta da série SGS 27791 pela API
oficial do BCB em 13/12/2026 (~06h45 -03) devolveu HTTP
503; a coleta não foi repetida nesta ronda. Portanto esta
ronda **não** afirma re-verificação idêntica dos agregados:
os últimos valores primários nos docs continuam os da
ronda 150 (out/2026: base 438.019.276; M1 650.687.929;
M2 7.910.949.081; M3 14.266.116.876; M4 16.173.898.265,
R$ mil; K 1,47). O calendário de divulgação estatística
do BCB, via busca, mantém as Estatísticas monetárias e de
crédito de referência novembro de 2026 para 28/12/2026; a
página primária lida diretamente devolveu apenas o
invólucro do portal, sem a tabela. Fontes secundárias via
busca (Trading Economics) continuam a mostrar out/2026
para M0/M2/M3 nos mesmos valores arredondados; o M1
secundário (653.296 milhões) segue divergente do SGS
(650.688 milhões), divergência já registada (§10.20) e
não resolvida aqui.

### 2. Envio à sanção — divergência estreitada, não fechada na fonte primária

A §10.54 registou divergência: "enviado à sanção"
(Ruthes Explica, Daily Journal) contra a ficha da Câmara
"aguardava envio à sanção" em 12/12 (Virtual Contábil).
Fontes novas nos docs, lidas integralmente em 13/12/2026:

- **ENNW (publicado 13/12/2026, 08h42 UTC)**: o registo
  legislativo do Congresso Nacional identifica agora a
  proposta como enviada à sanção presidencial, com fim do
  prazo em 04/01/2027; fontes citadas: registo do
  Congresso, Agência Brasil (11/12) e Câmara dos
  Deputados.
- **X-Apps (fontes consultadas em 11/12/2026)**: cita
  entre as fontes primárias consultadas a situação e
  tramitação do PL 6155/2026, o texto final enviado à
  sanção e a **Mensagem 68/2026, de 11/12/2026** — um
  identificador concreto do ato de envio que os docs não
  tinham.
- Via busca, Burbytech afirma que, segundo a ficha de
  tramitação, os autógrafos seguiram para a sanção em
  11/12/2026.

Leitura: o peso desloca-se para envio em 11/12/2026, e a
leitura da Virtual Contábil em 12/12 pode refletir ficha
desatualizada; mas o registo primário (Mensagem 68/2026,
ficha do Congresso) continua sem leitura direta, por isso
o item fica estreitado, não fechado. Nenhuma sanção ou
veto foi localizado até 13/12/2026.

### 3. EC 143/2026 e estimativas — o pacote tem duas metades e três contas

- **Emenda Constitucional 143/2026**, promulgada pelo
  Congresso em 11/12/2026 (Agência Brasil, republicada
  12/12/2026; UOL Economia, 11/12/2026, identifica a
  origem como PEC 26/2026): mecanismos de contenção de
  despesas quando a dívida sobe em relação ao PIB —
  crescimento real das despesas primárias limitado a
  1,8% ao ano com o gatilho acionado, corte de 30% no
  custeio administrativo (saúde e manutenção do ensino
  preservados), corte de 10% nas emendas parlamentares,
  redução de 20% nos benefícios tributários, corte de
  30% no Fundo Eleitoral (referência 2026, corrigido pela
  inflação) e pessoal corrigido só pelo IPCA com o
  gatilho acionado (Agência Brasil). O relator na Câmara,
  Mauro Benevides Filho, estima impacto de até R$ 1
  trilhão em dez anos (Agência Brasil — estimativa do
  relator, não fato).
- **Estimativas divergentes, registadas como divergência.**
  Original do governo: alívio de R$ 100 bilhões em 2027
  (R$ 78 bilhões de gastos + R$ 22 bilhões de tributos).
  Versão aprovada segundo a Agência Brasil: R$ 70 bilhões
  (R$ 60 bilhões + R$ 10 bilhões). UOL Economia detalha
  outra conta: gastos de R$ 78,4 bilhões para R$ 59
  bilhões (ministro do Planejamento, Bruno Moretti, fala
  em torno de R$ 70 bilhões com outras mudanças da PEC) e
  arrecadação de R$ 22 bilhões para R$ 18 bilhões, perda
  que Moretti nega; cálculos preliminares, números finais
  ainda não apresentados pela equipe econômica. NOTH POST
  (atualizado 13/12/2026) repete cerca de R$ 18 bilhões em
  2027 e atribui ao relator Claudio Cajado impacto de
  R$ 645 bilhões em quatro anos. O ENNW (13/12/2026) cita
  economia de aproximadamente R$ 78 bilhões anuais a
  partir de 2027 para o pacote mais amplo — valor que
  corresponde à metade original de gastos, não à versão
  aprovada segundo Agência Brasil/UOL. Para o BankProof:
  o R$ 18 bilhões da §10.54 deixa de ser fonte única, mas
  passa a ser um número contestado (R$ 10 bilhões na
  conta da Agência Brasil); nenhum dos três deve ser
  citado como resultado.

### 4. Cide-Digital e DTA — detalhes novos e uma divergência de alíquota

- **Redução por mão de obra: 75% ou 50%?** X-Apps, UOL e
  NOTH POST falam em redução de até 75% (alíquota mínima
  de 1,25%); a Agência Brasil (12/12/2026) fala em redução
  de até 50%, para 2,5%. Divergência registada e não
  resolvida sem o texto primário.
- **Base e retenção (X-Apps, fontes de 11/12/2026):** no
  marketplace a taxa incide sobre a comissão da
  plataforma, não sobre o valor da venda; empresa
  brasileira que paga serviço tributado a fornecedor no
  exterior fica responsável pela retenção, e o retido
  conta como parte da taxa devida pela plataforma no mês;
  o governo pode baixar a alíquota e voltar a subi-la até
  5% por ato próprio, com cada alta valendo noventa dias
  após a publicação; a Receita Federal publicará a lista
  dos grupos enquadrados, sem data; o regulamento, sem
  prazo no texto, definirá conversão do limite em euros,
  desconto e retenção. A cobrança começa no primeiro dia
  do quarto mês após a publicação: publicada em dezembro,
  01/04/2027; em janeiro, 01/05/2027, com a dúvida de
  anterioridade já registada na §10.54 e a pergunta nova
  de X-Apps sobre se a EC 143/2026 abre exceção.
- **Isenções e destinação (UOL Economia, 11/12/2026):**
  serviços financeiros e plataformas que produzam conteúdo
  jornalístico próprio ficam isentos; os recursos vão a
  proteção de crianças na internet, combate a golpes
  virtuais, proteção de dados, saúde mental e apoio ao
  jornalismo (destinação declarada, não evidência de
  gasto).
- **DTA com horizonte:** as regras de compensação de
  perdas com empréstimos não pagos têm efeitos previstos
  entre 2027 e 2040 (UOL); NOTH POST formula como
  conversão em créditos tributários compensáveis
  gradualmente até 2040. É o horizonte que um atestado de
  solvência precisa declarar ao valorar DTA: regra,
  prazo de compensação e dependência de lucro futuro.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Agregados out/2026 (último primário) | Base 438.019.276; M1 650.687.929; M2 7.910.949.081; M3 14.266.116.876; M4 16.173.898.265 (R$ mil); K 1,47 — sem re-coleta (API SGS HTTP 503 em 13/12/2026) | Ronda 150; tentativa 13/12/2026 |
| Próxima divulgação (nov/2026) | 28/12/2026 | Calendário BCB via busca; página primária sem tabela na leitura direta |
| Envio à sanção do PL 6.155/2026 | Registo do Congresso identifica envio; Mensagem 68/2026 de 11/12/2026 citada; prazo até 04/01/2027; sem sanção/veto localizado | ENNW 13/12/2026; X-Apps (fontes 11/12/2026) |
| EC 143/2026 | Promulgada 11/12/2026; gatilho dívida/PIB; despesa real ≤1,8% a.a. com gatilho | Agência Brasil 12/12/2026; UOL 11/12/2026 |
| Estimativas 2027 | Original R$ 100 bi (78+22); aprovada R$ 70 bi (60+10, Agência Brasil) vs. gastos R$ 59–70 bi e arrecadação R$ 18 bi contestada (UOL) | Agência Brasil; UOL; NOTH POST; ENNW |
| Redução da Cide-Digital | Até 75% (1,25%) vs. até 50% (2,5%) — divergência aberta | X-Apps/UOL/NOTH POST vs. Agência Brasil |
| Compensação de perdas (DTA) | Efeitos 2027–2040, gradual | UOL 11/12/2026; NOTH POST act. 13/12/2026 |

Não verificado: texto primário do PL 6.155/2026 e da
Mensagem 68/2026; sanção ou veto; teto real de redução da
Cide-Digital; números fiscais finais da equipe econômica;
agregados de novembro de 2026 (esperados 28/12/2026).

### Referências desta secção

- ENNW (13/12/2026), "Brazil's Congress sends
  digital-platform levy and bank tax package for
  presidential sanction" —
  `https://ennw.org/brazil-congress-digital-platform-levy-presidential-sanction-december-2026/`
  — lido integralmente em 13/12/2026.
- X-Apps (dez/2026, fontes consultadas em 11/12/2026),
  "Taxa das big techs vai à sanção" —
  `https://x-apps.com.br/taxa-das-big-techs-vai-a-sancao/`
  — lido integralmente em 13/12/2026.
- Agência Brasil (12/12/2026), "Entenda o que muda com o
  pacote de ajuste fiscal", republicado por Cidadão
  Consumidor —
  `https://cidadaoconsumidor.com.br/entenda-o-que-muda-com-o-pacote-de-ajuste-fiscal/`
  — lido integralmente em 13/12/2026.
- UOL Economia (11/12/2026), "Big techs, bancos e
  investimentos: entenda o que muda com o ajuste fiscal" —
  `https://economia.uol.com.br/noticias/redacao/2026/12/11/entenda-pacote-fiscal-2.htm`
  — lido integralmente em 13/12/2026.
- NOTH POST (11/12/2026, atualizado 13/12/2026), "Câmara
  aprova projeto que taxa big techs, bancos e títulos
  isentos; texto vai à sanção" —
  `https://www.nothpost.com.br/2026/12/camara-aprova-projeto-que-taxa-big.html`
  — lido integralmente em 13/12/2026.
- Banco Central do Brasil (2026), calendário de
  divulgação estatística e Portal de Dados Abertos
  (série 27791) — via busca e leitura direta em
  13/12/2026; API SGS devolveu HTTP 503 nesta ronda.
- Log da ronda: `docs/research/2026-12-13-round-160.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (c/e) Fontes novas nos docs estreitam a
divergência sobre o envio do PL 6.155/2026 à sanção
(registo do Congresso segundo ENNW, 13/12/2026; Mensagem
68/2026 de 11/12/2026 citada por X-Apps) e trazem a EC
143/2026 promulgada em 11/12/2026; (c) estimativas do
pacote divergem (R$ 70 bilhões com R$ 10 bilhões de
tributos na Agência Brasil contra R$ 18 bilhões
contestados na UOL) e o teto de redução da Cide-Digital
diverge (75% contra 50%); horizonte de compensação de
DTA 2027–2040 entra nos docs. A falha da API do SGS
(HTTP 503) e a ausência de mês novo não são, por si,
fato novo. Esta ronda PODE ser proposta para um lote de
upload nomeando estes fatos — sujeita ao upload hold
vigente do BankProof (lote local entrelaça material
excluído; nada proposto nem enviado agora).

## 10.58 Décima sétima volta MED/SPI (dez/2026): o dia 12/12 do SPI entra (265,94 milhões de Pix num sábado, R$ 41,79 bi) e 11/12 é revisto em alta (+48.729 Pix); MED imóvel pela sexta coleta; novo incidente de canal D24 na madrugada de 13/12 sem evento do SPI

Coleta direta da API Olinda do BCB em 13/12/2026 ~07h14 -03
(host público `olinda.bcb.gov.br`), comparada byte a byte e
campo a campo com a ronda 151 (~02h15 -03 do mesmo dia):

- **MED (`EstatisticasFraudesPix`)**: payload idêntico ao da
  ronda 151 (SHA-256
  `2c3953ad3627c785b14128d3829fbf69727f7563e1d61b62dc56599689461386`;
  58 meses, jan/2022–out/2026) — sexta coleta idêntica, sem
  sexta onda de revisão; nov/2026 segue por publicar
  (divulgação esperada em 28/12/2026). Isto, por si, não é
  fato novo.
- **Disponibilidade e interrupções do SPI**: payloads
  idênticos (69 meses, out/2026 99,99176%; única interrupção
  registrada 22/08/2026, 10m55s) — nenhum evento novo do
  trilho.
- **Série diária do SPI (`PixLiquidadosAtual`)**: mudou —
  2.230 → 2.231 dias. O dia **12/12/2026** (sábado) foi
  publicado: **265.944.638 Pix** (canal primário
  265.226.986; secundário 717.652), **R$ 41,79 bilhões**,
  média de R$ 157,14 — padrão de sábado (05/12/2026:
  300.465.484 Pix, R$ 58,78 bi; 28/11/2026: 255.612.371;
  13/12/2025: 227.287.489, ou seja +17,0% ano a ano no
  sábado comparável). Dez/2026 parcial (1–12 dez):
  3.388.191.883 Pix, média diária de 282,3 milhões; o
  recorde segue 04/12/2026 (330.506.576 Pix, R$ 188,2 bi).
- **Revisão de 11/12/2026**: o dia publicado na ronda 141
  subiu de 300.893.205 para **300.941.934 Pix**
  (+48.729, todos no canal primário; total R$ 150,17 bi →
  R$ 150,18 bi; média R$ 499,07 → R$ 499,03) — fecha o item
  aberto da ronda 151 ("confirmar se 11/12 sobe quando 12/12
  entrar": subiu, na mesma coleta em que 12/12 entrou,
  repetindo o padrão de 10/12 na ronda 141, +47.217). A
  série diária, portanto, também revisa o dia anterior ao
  publicar o seguinte — uma prova diária de estoque não pode
  tratar o último dia como final.
- **Canal, não trilho**: incidente D24 novo após a ronda
  151 — Santander, home banking, Pix afetado, identificado
  13/12/2026 05h06 e resolvido 05h57 (horários como
  reportados pelo statusstack.com, via busca). Sem evento
  correspondente no endpoint oficial de interrupções do SPI:
  falha de canal da instituição, não do trilho. As buscas
  também mostraram incidentes D24 de 12/12 não registrados
  nas rondas anteriores (Banco Inter 17h08–17h28; Bradesco
  05h30–05h50, horários como reportados) e repetiram
  material conhecido do MED (creditometro, aktium, ecarts,
  guardardinheiro/seucreditodigital sobre a projeção
  Silverguard de ~39 milhões de contestações em 2026). O hit
  futuro-datado "segunda (14)" do staging.ecloudms.com foi
  descartado de novo. Nenhuma publicação nova do BCB sobre
  MED/SPI localizada.

Fontes: Banco Central do Brasil (2026), API Olinda —
`Pix_DadosAbertos/EstatisticasFraudesPix`,
`SPI/PixLiquidadosAtual`, `SPI/PixDisponibilidadeSPI`,
`SPI/PixInterrupcaoSPI`, coletadas diretamente em
13/12/2026; statusstack.com (incidentes D24 Santander,
Banco Inter, Bradesco), via busca web em 13/12/2026. Log:
`docs/research/2026-12-13-round-161.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (b) Valor novo/alterado face à última
coleta: dia 12/12/2026 do SPI publicado (265.944.638 Pix,
R$ 41,79 bi) e 11/12/2026 revisto em alta (+48.729 Pix);
(e) item aberto da ronda 151 fechado (11/12 subiu quando
12/12 entrou); (a/c) incidente de canal D24 Santander na
madrugada de 13/12/2026 sem evento do SPI. MED imóvel pela
sexta coleta e disponibilidade/interrupções idênticas não
são, por si, fato novo. Esta ronda PODE ser proposta para
um lote de upload nomeando estes fatos — sujeita ao upload
hold vigente do BankProof (lote local entrelaça material
excluído; nada proposto nem enviado agora).

## 10.59 Décima sétima volta Drex (dez/2026): página oficial imóvel na décima segunda leitura; fonte nova nos docs (Vault Capital, coleta de 04/12/2026) quantifica a fila SPSAV — 120 pedidos, 119 em exame, 1 indeferido, 0 autorizados — e separa os 25 do art. 22

Décima sétima volta da fila original (#3), atualizando a
ronda 152 (§10.56). **FATO NOVO: SIM** — (c) fonte
independente nova nos docs, lida em 13/12/2026, confirma
com números datados o "nenhuma licença SPSAV aprovada até
03/12/2026" da §10.56 e traz a composição da fila, a
divergência interna do único indeferimento e a distinção
entre pedidos SPSAV e instituições do art. 22, que as
§§10.44–10.56 não tinham. Sujeita ao upload hold do
BankProof (lote local entrelaça material excluído); nada
foi enviado ao GitHub.

### 1. Página oficial do piloto Drex — décima segunda leitura idêntica (13/12/2026)

Re-leitura ao vivo de
`bcb.gov.br/estabilidadefinanceira/piloto-drex` em
13/12/2026, 07h45–07h46 -03, incluindo as seções
recolhidas expandidas: "Fase 1 (Encerrada)" e "Fase 2
(Encerrada)"; "Relatório do Piloto Drex fase 2 (em
construção)" como título, sem link; nenhuma ocorrência de
2025, 2026, 2027, "Fase 3", "lançamento", "gravame" ou
"Etapa 2"; "Notas à imprensa" com 2 itens com título
visível (e links vazios/duplicados sem título, como nas
leituras anteriores); "Notícias" com 4 itens. Décima
segunda leitura seguida sem alteração de conteúdo.
Re-verificação idêntica, por si só, não é facto novo. A
data estimada de 15/12/2026 para o relatório (§10.50)
segue sem confirmação oficial: a agenda da CriptoNoticias
BR lida por busca nesta ronda mantém o cartão como "Data
estimada · sem confirmação no calendário oficial", agora
a 2 dias da data, e o 3º Encontro do GTT da CVM
(16/12/2026) como extraído da cobertura.

### 2. A fila SPSAV quantificada — fonte nova (Vault Capital, coleta de 04/12/2026)

Vault Capital, "Corretoras cripto no Banco Central:
pedidos e autorizações" (página semanal; coleta de
04/12/2026 sobre a lista oficial do BCB; lida em
13/12/2026). O que entra de novo nos docs:

- **Os números datados**: em 04/12/2026 a lista do BCB
  tinha **120 pedidos de SPSAV — 119 em exame, 1 indeferido
  (Higherway Tech Soluções Ltda., intermediária) e 0
  autorizados**; por modalidade, 73 de intermediária, 46
  de corretora e 1 de custodiante (SRM Trust). A lista de
  pedidos traz "Última atualização: 06/11/2026" e não mudou
  desde então (mesmos 120 nomes e modalidades nas leituras
  de 06/11, 11/11 e 04/12). A B3 Digitas consta como
  corretora, "em exame" — confirma, com modalidade e data,
  o registo da §10.56. Para o BankProof: o emissor da
  Open BRL opera, por ora, sem nenhuma SPSAV autorizada no
  sistema — a prova de reservas, quando existir, nasce num
  regime em que a autorização ainda é transição (art. 88
  da Res. BCB 520: quem protocolou até 30/10/2026 pode
  continuar operando até a decisão, sem mudar de
  modalidade).
- **Duas listas, dois regimes**: outras **25 instituições
  já autorizadas** pelo BCB comunicaram atuação com ativos
  virtuais pelo art. 22 da Res. BCB 520 (17 só
  intermediação, 8 custódia e intermediação); não são
  SPSAVs e seguem com a autorização que já tinham. A única
  mudança entre 11/11 e 04/12 foi a entrada da OZ Sociedade
  CC S.A. nessa segunda lista (24 → 25), sem data de
  inclusão publicada pelo BCB. A soma que circulou em
  06/11/2026 (143) juntava os 119 pedidos em exame com as
  24 do art. 22 — não eram 143 pedidos de licença.
- **Andamento interno e uma divergência**: nos dados
  abertos do BCB (data-base 30/11/2026, consultados em
  04/12/2026), 72 processos estavam "Em Agenda" e 48 "Em
  Exame" — termos que o BCB não define na página e que a
  fonte, corretamente, não interpreta como aprovação nem
  atraso. E o único indeferido diverge entre fontes do
  próprio BCB: a Higherway aparece "Indeferido" na lista
  oficial de pedidos, mas "Em Exame" na consulta do
  processo e nos dados abertos, sem explicação publicada.
  Registado como divergência não resolvida; não se afirma
  recurso nem encerramento. Para uma prova pública, é o
  exemplo em miniatura do problema: duas superfícies
  oficiais do mesmo regulador a dizer estados diferentes
  do mesmo processo, sem carimbo que decida qual vale.

### 3. Não-novidades verificadas

- **Open BRL**: buscas de 13/12/2026 repetem o anúncio de
  27/11/2026 e as datas de imprensa já registadas
  (1º tri/2027; 1ª metade de 2027 na Folha, §10.56);
  OneSafe, ChainAIWire, Bit2Me, Be The Investor
  (10/12/2026) e Planet Earth News (actualizado
  12/12/2026) não acrescentam reserva, resgate, rede ou
  autorização. Nenhum anúncio novo da B3 ou do BCB sobre a
  Open BRL localizado.
- **3º Encontro do GTT da CVM (16/12/2026)**: Livecoins,
  Let's Money, Brasil Inovador (ANCORD) e The Token Times
  repetem a pauta já registada (§§10.38, 10.50, 10.53,
  10.56). Ler o encontro depois de 16/12.
- **Drex na imprensa**: CryptoGuardz (documentos
  conferidos em 11/12/2026, §10.53), Vault Capital,
  Investidor10, JornalBits e Silverbullet repetem o
  registado; uma página educativa de 11/12/2026
  (educacaoemfinancas.com) descreve a fase 2 como em
  expansão em 2026, em contradição com a página oficial —
  registada como fonte desactualizada, sem valor de facto.
  Nenhum anúncio oficial novo do BCB sobre o Drex
  localizado.
- Sem afirmação de solvência sobre nenhuma instituição
  nomeada; dados sintéticos apenas no projecto.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Página oficial do piloto Drex | Fases 1 e 2 "Encerrada"; relatório da fase 2 "em construção" sem link; sem 2025/2026/2027/"Fase 3"/"lançamento"/"gravame"/"Etapa 2"; 2 notas à imprensa, 4 notícias | BCB, lida ao vivo em 13/12/2026 07h45–07h46 -03 (12ª leitura idêntica) |
| Pedidos de SPSAV | 120 (73 intermediária, 46 corretora, 1 custodiante); 119 em exame, 1 indeferido, 0 autorizados; lista com "Última atualização: 06/11/2026" | Vault Capital, coleta de 04/12/2026 sobre a lista do BCB, lida em 13/12/2026 |
| Instituições do art. 22 | 25 (17 só intermediação, 8 custódia e intermediação); entrada da OZ Sociedade CC S.A. entre 11/11 e 04/12 | Vault Capital (04/12/2026) |
| Andamento interno (dados abertos) | 72 "Em Agenda", 48 "Em Exame" (data-base 30/11/2026); termos não definidos pelo BCB | Vault Capital (04/12/2026) |
| Divergência Higherway | "Indeferido" na lista oficial vs. "Em Exame" no processo/dados abertos, sem explicação do BCB | Vault Capital (04/12/2026) |

Não verificado: a data de 15/12/2026 para o relatório da
fase 2 (estimativa de terceiros, §10.50); o estado das
licenças SPSAV na fonte primária (a coleta é de
04/12/2026, via fonte secundária); composição final da
reserva, regra e custo de resgate, destino dos juros e
rede da Open BRL; autorização do BCB/CVM.

### Referências desta secção

- Banco Central do Brasil (2026), "Piloto Drex" —
  `https://www.bcb.gov.br/estabilidadefinanceira/piloto-drex`,
  lida ao vivo em 13/12/2026.
- Vault Capital (2026), "Corretoras cripto no Banco
  Central: pedidos e autorizações" —
  `https://vaultcapital.com.br/blog/corretoras-cripto-no-banco-central-pedidos-e-autorizacoes`,
  coleta de 04/12/2026, lida em 13/12/2026; fontes nela
  citadas: lista oficial de pedidos de SPSAV e dados
  abertos do BCB, Resoluções BCB 519 e 520.
- CriptoNoticias BR (2026), agenda — via busca, cartões de
  15/12 e 16/12/2026 inalterados (§10.50).
- Livecoins, Let's Money, Brasil Inovador, The Token
  Times (dez/2026), 3º Encontro do GTT — via busca, pauta
  já registada.
- OneSafe, ChainAIWire, Bit2Me, Be The Investor
  (10/12/2026), Planet Earth News (12/12/2026), Open BRL —
  via busca, material conhecido repetido.
- CryptoGuardz, Investidor10, JornalBits, Silverbullet,
  educacaoemfinancas.com (11/12/2026), Drex — via busca,
  material conhecido repetido (a última desactualizada).
- Log da ronda: `docs/research/2026-12-13-round-162.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (c) Fonte independente nova nos docs
(Vault Capital, coleta de 04/12/2026, lida em 13/12/2026)
confirma com números datados que nenhuma SPSAV estava
autorizada e traz o que faltava: 120 pedidos (119 em
exame, 1 indeferido, 0 autorizados), lista imóvel desde
06/11/2026, 25 instituições do art. 22 separadas dos
pedidos, andamento interno 72/48 sem definição oficial e a
divergência Higherway entre superfícies do próprio BCB.
A página oficial imóvel (12ª leitura) não é, por si, facto
novo. Esta ronda PODE ser proposta para um lote de upload
nomeando estes factos — sujeita ao upload hold vigente do
BankProof (lote local entrelaça material excluído; nada
proposto nem enviado agora).

## 10.60 Décima oitava volta SGS (dez/2026): agregados idênticos em out/2026 com a API de volta; fontes novas resolvem a essencialidade (rejeitada), quantificam a Cide-Digital (R$ 7 bi em 2027) e trazem o Imposto Seletivo incorporado ao PL 6.155/2026

Décima oitava volta da fila original (#1), atualizando a
ronda 160 (§10.57); as rondas 160–169 fecharam a décima
sétima volta. **FATO NOVO: SIM** — (c) fontes
independentes novas nos docs, lidas integralmente em
13/12/2026, confirmam/contestam afirmações anteriores:
a essencialidade como critério de redução da Cide-Digital
foi rejeitada (só mão de obra), o que estreita a
divergência de 75% contra 50% da §10.57; a arrecadação
esperada da Cide-Digital entra quantificada; e o Imposto
Seletivo incorporado ao PL (MP 1.399/2026) entra nos docs
com calendário e conta orçamentária. Sujeita ao upload
hold do BankProof; nada foi enviado ao GitHub.

### 1. Agregados M1–M4 e K — API de volta, valores idênticos (não é facto novo)

A API oficial do SGS, que devolveu HTTP 503 na ronda 160
(~06h45 -03), respondeu em 13/12/2026 (~11h44 -03) às
séries 1788 (base restrita), 27791 (M1), 27810 (M2),
27813 (M3), 27815 (M4) e 7534 (K). Última observação
continua out/2026, com valores idênticos aos da ronda
150: base 438.019.276; M1 650.687.929; M2 7.910.949.081;
M3 14.266.116.876; M4 16.173.898.265 (R$ mil); K 1,47.
Re-coleta idêntica não é facto novo pelo gate; regista-se
apenas que o item aberto da ronda 160 (disponibilidade da
API) se fechou nesta leitura e que novembro de 2026 segue
esperado para 28/12/2026 (calendário BCB via busca na
ronda 160; nenhuma fonte desta ronda anuncia mês novo).

### 2. Cide-Digital: essencialidade rejeitada; redução só por mão de obra

- **Método Crítico (12/12/2026, 10 fontes citadas)** e
  **RadarDigital (publicado 12/12/2026, atualizado
  13/12/2026 05h07 UTC)**, lidos integralmente: a emenda
  nº 1 do Senado (senador Efraim Filho), que permitia a
  redução de até 75% também pela essencialidade do
  serviço, foi rejeitada pela Câmara, junto com as
  emendas 3 e 5; as outras seis foram aprovadas. O texto
  enviado à sanção prevê a redução (5% → 1,25%) só para
  quem emprega muita mão de obra com carteira assinada
  no Brasil, conforme regulamentação.
- **Divergência nova dentro da mesma fonte:** Gestão em
  Foco (13/12/2026) afirma num trecho que Cajado rejeitou
  a ampliação por essencialidade, mas noutro trecho diz
  que empresas de serviços essenciais poderão ter a
  alíquota reduzida em até 75% — inconsistência interna
  registada como tal; o peso de Método Crítico e
  RadarDigital é pela rejeição.
- Efeito sobre a §10.57: três fontes novas alinham nos
  75%/1,25% por mão de obra; a leitura de 50%/2,5% da
  Agência Brasil (12/12/2026) fica isolada, mas a
  divergência só se fecha com o texto primário, ainda
  não lido. Nenhuma sanção ou veto foi localizado até
  13/12/2026 (~11h44 -03); prazo até 04/01/2027 (§10.54).

### 3. As contas da Cide-Digital e do pacote — números que faltavam

- **Cide-Digital isolada (Método Crítico, citando o
  quadro da Fazenda e a Agência Câmara):** R$ 7 bilhões
  em 2027 e R$ 29,6 bilhões até 2030 (Fazenda); cerca de
  R$ 29 bilhões em quatro anos (Agência Câmara). O
  rendimento depende da lista da Receita Federal e das
  reduções concedidas — estimativas, não resultados.
- **Pacote total (Gestão em Foco, 13/12/2026):** receita
  +R$ 18 bilhões em 2027 (estimativa inicial R$ 22
  bilhões); pacote completo (PL + PEC de despesas) cerca
  de R$ 88 bilhões de melhoria em 2027, contra R$ 100,4
  bilhões no desenho original. É uma quarta conta ao lado
  das três da §10.57 (R$ 100 bi original; R$ 70 bi
  Agência Brasil; gastos R$ 59–70 bi + arrecadação R$ 18
  bi contestada na UOL) — registada como divergência,
  não como resultado.
- **Retirada rural quantificada (Método Crítico; Gestão
  em Foco):** a exclusão da renda rural do imposto
  mínimo de pessoas físicas acima de R$ 600 mil/ano
  retirou cerca de R$ 6 bilhões da arrecadação esperada
  em 2027.
- **OSET (12/12/2026)**, citando Agência Senado e
  Agência Brasil (11/12/2026): títulos emitidos e
  integralizados até 31/12/2026 preservam a isenção
  inclusive se negociados depois (já registado na
  §10.51); o alcance exato (CRI/CRA) segue por confirmar
  na publicação da lei.

### 4. Imposto Seletivo incorporado — entra nos docs

Gestão em Foco (13/12/2026), lido integralmente: o PL
6.155/2026 incorporou quase integralmente a MP
1.399/2026, que regulamenta o Imposto Seletivo da
reforma tributária. Alíquotas mantidas para veículos,
aeronaves, embarcações, bebidas alcoólicas e açucaradas
e cigarros; 0,5% sobre loterias e apostas; alíquota zero
para minérios extraídos em 2027; tratamento diferenciado
para pequenos produtores de bebidas alcoólicas. Cobrança
a partir de 02/02/2027; o governo deve enviar ao
Congresso, até 31/05/2027, projeto com as alíquotas a
valer a partir de 2028. O Orçamento de 2027 prevê R$
41,99 bilhões com o Imposto Seletivo; começar em
fevereiro, e não em janeiro, pode reduzir cerca de R$
3,8 bilhões (parecer na Câmara, segundo a fonte). Para o
BankProof: é mais um tributo com calendário próprio
dentro do mesmo texto que muda CSLL bancária e DTA —
um atestado de solvência precisa declarar a versão da
lei e a data de vigência de cada regra que valora.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Agregados out/2026 (re-coleta) | Base 438.019.276; M1 650.687.929; M2 7.910.949.081; M3 14.266.116.876; M4 16.173.898.265 (R$ mil); K 1,47 — idênticos à ronda 150; API respondeu após HTTP 503 na ronda 160 | BCB SGS API direta, 13/12/2026 ~11h44 -03 |
| Essencialidade na Cide-Digital | Emenda 1 do Senado rejeitada pela Câmara (com 3 e 5); redução até 75% (1,25%) só por mão de obra | Método Crítico 12/12/2026; RadarDigital act. 13/12/2026 |
| Cide-Digital esperada | R$ 7 bi em 2027; R$ 29,6 bi até 2030 (Fazenda) / ~R$ 29 bi em 4 anos (Agência Câmara) | Método Crítico 12/12/2026 |
| Pacote 2027 (quarta conta) | Receita +R$ 18 bi; total ~R$ 88 bi vs. R$ 100,4 bi original | Gestão em Foco 13/12/2026 |
| Imposto Seletivo no PL | MP 1.399/2026 incorporada; cobrança 02/02/2027; Orçamento 2027 R$ 41,99 bi, −~R$ 3,8 bi pelo início em fevereiro; alíquotas 2028 via projeto até 31/05/2027 | Gestão em Foco 13/12/2026 |
| Sanção/veto do PL 6.155/2026 | Nenhum localizado até 13/12/2026 ~11h44 -03; prazo 04/01/2027 | Buscas desta ronda; §10.54 |

Não verificado: texto primário do PL 6.155/2026 e da
Mensagem 68/2026; sanção ou veto; teto real de redução
da Cide-Digital (75% contra 50% isolado); números fiscais
finais; agregados de novembro de 2026 (esperados
28/12/2026).

### Referências desta secção

- Banco Central do Brasil (2026), SGS API — séries 1788,
  27791, 27810, 27813, 27815, 7534, leitura direta em
  13/12/2026 (~11h44 -03).
- Método Crítico (12/12/2026), "El Congreso de Brasil
  aprobó un tributo del 5% sobre los ingresos de las
  grandes tecnológicas y lo envió a Lula para su
  sanción" —
  `https://metodocritico.com.ar/2026/12/12/congreso-brasil-aprobo-tributo-5-sobre-ingresos-grandes-tecnologicas/`
  — lido integralmente em 13/12/2026.
- RadarDigital (12/12/2026, atualizado 13/12/2026),
  "Congresso aprova Cide-Digital de 5% sobre plataformas
  digitais" —
  `https://www.radardigital.ai/artigos/congresso-aprova-cide-digital/`
  — lido integralmente em 13/12/2026.
- Gestão em Foco (13/12/2026), "Ajuste fiscal: Câmara
  aprova projeto que taxa big techs e aumenta tributo de
  bancos; texto vai à sanção" —
  `https://gestaoemfoco.com/2026/12/13/ajuste-fiscal-camara-aprova-projeto-que-taxa-big-techs-e-aumenta-tributo-de-bancos-texto-vai-a-sancao/`
  — lido integralmente em 13/12/2026.
- OSET (12/12/2026), "Tributação de big techs e bancos:
  PL 6.155 vai à sanção" —
  `https://oset.com.br/pl-6155-cide-digital-csll-bancos-irrf-titulos/`
  — lido integralmente em 13/12/2026.
- Via busca apenas: ENNW (13/12/2026, já na §10.57),
  Fato no Ar (13/12/2026), Vetted Media Brazil watch
  (13/12/2026), Zigg, CG em Foco, Agronews, Ranking dos
  Políticos, PT.org.br — repetem o estado acima, sem
  sanção; GoldWebNexus/Itaú/UOL sobre IPCA, Selic e
  poupança de novembro — contexto já registado.
- Log da ronda: `docs/research/2026-12-13-round-170.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (c) Fontes independentes novas nos
docs (Método Crítico 12/12/2026; RadarDigital atualizado
13/12/2026; Gestão em Foco 13/12/2026; OSET 12/12/2026)
confirmam que a essencialidade foi rejeitada e a redução
da Cide-Digital é só por mão de obra (até 75%, 1,25%),
quantificam a Cide-Digital esperada (R$ 7 bilhões em
2027; R$ 29,6 bilhões até 2030), trazem uma quarta conta
do pacote (~R$ 88 bilhões em 2027) e o Imposto Seletivo
incorporado ao PL (MP 1.399/2026; cobrança 02/02/2027;
R$ 41,99 bilhões no Orçamento de 2027). A re-coleta
idêntica dos agregados e a ausência de sanção não são,
por si, facto novo. Esta ronda PODE ser proposta para um
lote de upload nomeando estes fatos — sujeita ao upload
hold vigente do BankProof (lote local entrelaça material
excluído; nada proposto nem enviado agora).

## 10.61 Décima oitava volta MED/SPI (dez/2026): quatro payloads idênticos aos da ronda 161; fonte participante nova (DataRunk, 09/12/2026) detalha a agenda de segurança 2027 da 29ª plenária do Fórum Pix; incidentes de canal D24 Itaú em 13/12 sem evento do SPI e correcção de fuso dos horários D24

Décima oitava volta da fila original (#2), atualizando a
ronda 161 (§10.58). Coleta direta da API Olinda do BCB em
13/12/2026 ~12h14 -03 (host público `olinda.bcb.gov.br`),
comparada byte a byte com a ronda 161 (~07h14 -03):

- **Os quatro payloads estão idênticos**: MED
  (`EstatisticasFraudesPix`, 58 meses, jan/2022–out/2026,
  SHA-256 `2c3953ad…61386` — sétima coleta idêntica, sem
  nova onda de revisão; nov/2026 segue por publicar,
  divulgação esperada em 28/12/2026); série diária do SPI
  (`PixLiquidadosAtual`, 2.231 dias, último dia 12/12/2026,
  SHA-256 `cea2b6f5…94a3` — o dia 13/12, domingo, ainda não
  foi publicado ao meio-dia, e 12/12 não foi revisto nesta
  coleta); disponibilidade (69 meses, out/2026 99,99176%) e
  interrupções (única: 22/08/2026, 10m55s) idênticas. Isto,
  por si, não é fato novo.

### 1. A agenda de segurança 2027 vista por um participante (DataRunk, 09/12/2026)

DataRunk, "Fórum Pix: o que muda na segurança do Pix em
2027" (publicado em 09/12/2026; lido integralmente em
13/12/2026) — relato de participante da 29ª Reunião
Plenária do Fórum Pix (26/11/2026), fonte nova nos docs.
A §10.12 já registava a agenda em traços largos; o que
entra de novo:

- **Calendário e natureza**: plenárias de 2027 marcadas
  para 25/03 e 25/11/2027; o Fórum é consultivo — nada do
  que lá se apresenta vale como regra até o BCB publicar
  resolução, instrução normativa ou nova versão de manual.
  As apresentações das plenárias são públicas no site do
  BCB (a da 29ª plenária não foi lida diretamente nesta
  ronda).
- **Balanço de 2026 com peças que faltavam**: o MED 2.0 em
  produção ganhou, além dos fluxos de recuperação, um
  **grafo de rastreamento dos recursos** e um **algoritmo
  para priorizar casos**; a **Resolução BCB nº 603/2026**
  disciplinou a oferta de crédito durante a iniciação do
  Pix (regras e reporte ao SCR a partir de 01/07/2027); a
  **Resolução BCB nº 597/2026** proibiu Pix destinado a
  apostas de quota fixa; começou o **estudo de viabilidade
  de interligação do Pix ao TIPS** (sistema de pagamentos
  instantâneos do Banco Central Europeu), com continuação
  em 2027.
- **Produtos 2027 com datas**: cobrança híbrida
  (boleto + QR Pix no mesmo documento) em 01/02/2027;
  autoatendimento do MED (contestação pelo próprio usuário
  no app, com triagem estruturada) em 01/03/2027; Pix
  Automático a partir da conta-salário em 01/07/2027;
  regulamentação dos **intermediários** em 2027, sem data —
  o BCB descreve o problema como falta de clareza sobre o
  recebedor final, uso de **contas bolsão** e dificuldade
  de aplicar o MED quando o dinheiro passa por entidades
  não reguladas; mascaramento de mensagens inapropriadas
  com requisitos no 2º semestre de 2027; devolução por erro
  do pagador sem data.
- **Segurança 2027 em quatro frentes**: (i) **indicador de
  probabilidade de fraude** por transação, calculado pelo
  BCB com modelo de machine learning já testado com uma
  amostra, previsão para o **2º semestre de 2027**, partilhado
  com o participante — a decisão de autorizar ou rejeitar
  continua da instituição; (ii) **critérios mínimos**
  objetivos para "fundada suspeita" e "suspeita" de fraude
  (rejeitar transações, bloqueio cautelar), com subgrupo de
  trabalho iniciado em 01/12/2026 e proposta final até
  31/01/2027, incluindo comunicação ativa ao cliente
  marcado e regras de marcar/desmarcar; (iii) **gestão de
  chaves no DICT** — novos fluxos para o BCB atuar
  diretamente no diretório (alterar o estado de chaves
  inconsistentes ou irregulares) e **monitoramento de
  ataques de leitura ao DICT**: consultas em excesso,
  consultas a chaves inexistentes e consultas que não
  terminam em ordem de pagamento, padrões típicos de
  varredura de dados; (iv) **fiscalização dos controles** —
  questionário de autoavaliação de segurança revisto para
  cobrir gestão de risco de fraudes, análise de respostas de
  uma amostra com ferramenta interna que aponta controles
  falhos e medidas preventivas para quem estiver em
  desconformidade. Para 2028 ou depois: alerta de golpe ao
  pagador, regras de segurança do Pix Automático,
  refinamento da tipologia de fraude no DICT e selo visual
  para chaves verificadas.
- **Leitura para o BankProof**: o desenho de 2027 desloca o
  peso para **explicar cada decisão antifraude com
  evidência** — indicador central partilhado, critérios
  objetivos de marcação, trilha por caso e o recebedor final
  atrás das contas bolsão. É a mesma exigência, no trilho de
  pagamentos, que uma prova de solvência impõe ao balanço:
  número sem trilha de evidência versionável não defende
  ninguém perante o regulador. E a consulta ao diretório
  como superfície de ataque (varredura de chaves) é o
  análogo, na camada de identidade, da leitura massiva de
  saldos que um registo público de passivos teria de
  limitar por desenho.

### 2. Canal, não trilho — e uma correcção de fuso

Incidentes D24 novos após a ronda 161, lidos diretamente
em statusstack.com em 13/12/2026: **Itaú**, home banking,
Pix afetado — identificado às 10h31 e resolvido às 10h51;
e de novo identificado às 11h51, com recaída às 12h12
("presenting once again issues") e resolução às 12h43
(horários como reportados). Também consta um incidente
**Caixa** na madrugada de 13/12 (identificado 03h20,
resolvido 03h41) e outro às 02h47–03h17, não registados
nas rondas anteriores. Sem evento correspondente no
endpoint oficial de interrupções do SPI: falha de canal
das instituições, não do trilho.

**Correcção de leitura (fuso)**: as páginas do
statusstack.com não declaram o fuso dos horários, e as
rondas anteriores registaram-nos como se fossem hora
local. Nesta ronda, a página do segundo incidente Itaú foi
lida às 15h15 UTC (12h15 -03) já mostrando resolução às
12h43 — impossível em America/Sao_Paulo; a leitura
consistente é que os horários da página estão em **UTC**
(12h43 UTC = 09h43 -03). Os horários D24 registados nas
rondas 141–161 devem, portanto, ser lidos como UTC até
confirmação em contrário — por exemplo, o incidente
Santander da ronda 161 (05h06–05h57) corresponde a
02h06–02h57 -03. A conclusão substantiva não muda (canal,
não trilho); muda a hora local atribuída a cada incidente.

As buscas repetiram material conhecido do MED
(creditometro, aktium, ecarts, seucreditodigital/
guardardinheiro sobre a projeção Silverguard de ~39
milhões) e a republicação coreana (jemin.com, 13/12/2026)
do incidente Kraken já registado na ronda 151 — os
horários dela são conversão de fuso do mesmo evento
(12/12 22h10 UTC → 13/12 00h45 UTC), não um incidente
novo. Nenhuma publicação nova do BCB sobre MED/SPI
localizada.

Fontes: Banco Central do Brasil (2026), API Olinda —
`Pix_DadosAbertos/EstatisticasFraudesPix`,
`SPI/PixLiquidadosAtual`, `SPI/PixDisponibilidadeSPI`,
`SPI/PixInterrupcaoSPI`, coletadas diretamente em
13/12/2026; DataRunk (09/12/2026), "Fórum Pix: o que muda
na segurança do Pix em 2027" —
`https://datarunk.com/blog/forum-pix-seguranca-pix-2027/` —
lido integralmente em 13/12/2026; statusstack.com
(incidentes D24 Itaú e Caixa, 13/12/2026), lidos
diretamente em 13/12/2026. Log:
`docs/research/2026-12-13-round-171.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (c) Fonte independente nova nos docs
(DataRunk, 09/12/2026, participante da 29ª plenária, lida
integralmente) detalha a agenda de segurança 2027 —
indicador de probabilidade de fraude no 2º semestre de
2027 com decisão da instituição, subgrupo de critérios
mínimos até 31/01/2027, monitoramento de varredura do
DICT, contas bolsão/intermediários, Res. BCB 603/2026,
estudo Pix–TIPS e plenárias de 25/03 e 25/11/2027; (a)
incidentes de canal D24 Itaú em 13/12/2026 após a ronda
161, sem evento do SPI; (d) correcção de fuso dos
horários D24 (UTC, não hora local). Os quatro payloads
idênticos não são, por si, fato novo. Esta ronda PODE ser
proposta para um lote de upload nomeando estes fatos —
sujeita ao upload hold vigente do BankProof (lote local
entrelaça material excluído; nada proposto nem enviado
agora).

## 10.62 Décima oitava volta Drex (dez/2026): página oficial imóvel na décima terceira leitura; a nota oficial do BCB de 11/12/2026 que publica a página das PSAV entra nos docs — pedido em exame não é autorização, encerramento em até 30 dias (art. 18 da Res. BCB 519/2025) — e uma fonte nova (cripto.press, 12/12/2026) diverge na contagem: 118 em exame + 1 arquivada, contra 119 + 1 da coleta de 04/12/2026

Décima oitava volta da fila original (#3), atualizando a
ronda 162 (§10.59). **FATO NOVO: SIM** — (c) fonte
primária nova nos docs, lida diretamente em 13/12/2026: a
nota do Banco Central do Brasil de 11/12/2026 que divulga a
página pública das Prestadoras de Serviços de Ativos
Virtuais (PSAV), com a declaração da chefe do Deorf,
Carolina Pancotto Bohrer, e o prazo de encerramento de até
trinta dias — material que as §§10.44–10.61 não tinham
(a nota é de 11/12/2026, anterior à ronda 162; entra agora
porque nenhuma ronda anterior a tinha registado, não porque
tenha sido publicada depois dela); e (c) fonte independente
nova (cripto.press, 12/12/2026) que contesta a contagem da
§10.59. Sujeita ao upload hold do BankProof (lote local
entrelaça material excluído); nada foi enviado ao GitHub.

### 1. Página oficial do piloto Drex — décima terceira leitura idêntica (13/12/2026)

Re-leitura ao vivo de
`bcb.gov.br/estabilidadefinanceira/piloto-drex` em
13/12/2026, 12h45–12h46 -03, incluindo as seções
recolhidas expandidas: "Fase 1 (Encerrada)" e "Fase 2
(Encerrada)"; "Relatório do Piloto Drex fase 2 (em
construção)" como título, sem link (o da fase 1 é link);
nenhuma ocorrência de 2025, 2026, 2027, "Fase 3",
"lançamento", "gravame" ou "Etapa 2"; "Notas à imprensa"
com 2 itens com título visível; "Notícias" com 4 itens.
Décima terceira leitura seguida sem alteração de conteúdo.
Re-verificação idêntica, por si só, não é facto novo. A
data estimada de 15/12/2026 para o relatório (§10.50)
segue sem confirmação oficial: a agenda da CriptoNoticias
BR lida por busca nesta ronda mantém o cartão como "Data
estimada · sem confirmação no calendário oficial", agora
a 2 dias da data.

### 2. A página das PSAV na fonte primária — nota do BCB de 11/12/2026

Banco Central do Brasil, "Banco Central divulga página com
informações sobre instituições que operam no mercado de
ativos virtuais" (nota de 11/12/2026; lida diretamente em
13/12/2026). O que entra de novo nos docs:

- **Duas listas, com estatuto declarado**: a página das
  PSAV reúne (i) as SPSAV que declararam estar em atividade
  no Brasil e solicitaram autorização para funcionamento
  (Resolução BCB 519/2025 e art. 88 da Resolução BCB
  520/2025) e (ii) as instituições financeiras e demais
  instituições autorizadas pelo BC aptas a prestar serviços
  de ativos virtuais (arts. 21 e 22 da Resolução BCB
  520/2025). O conteúdo "tem caráter informativo e
  corresponde à data da última atualização" — ou seja, a
  própria fonte primária declara que a lista vale para a
  data da última atualização, sem carimbo de frescor
  contínuo. Para o BankProof: é o padrão que uma prova
  pública tem de superar — estado publicado sem data de
  validade explícita por registo é exatamente o modo de
  falha registado na divergência Higherway (§10.59).
- **Pedido em exame não é autorização**, na voz do
  regulador: Carolina Pancotto Bohrer, chefe do
  Departamento de Organização do Sistema Financeiro
  (Deorf), declara que a divulgação dá publicidade a quais
  instituições podem prestar serviços de ativos virtuais e
  lembra que as instituições com pedido em exame "ainda não
  são autorizadas a funcionar pelo BC", podendo os pedidos
  ser deferidos, indeferidos ou arquivados na análise de
  mérito. Quem já atuava em 02/02/2026 e pediu até
  30/10/2026 pode continuar prestando os serviços já
  oferecidos até a conclusão da análise, sem ampliar para
  novas modalidades (transição já registada na §10.59; a
  formulação oficial entra agora).
- **Encerramento em até trinta dias**: se o pedido for
  indeferido ou arquivado definitivamente, a instituição
  deve encerrar, em até trinta dias, a prestação de
  serviços de ativos virtuais e de outros serviços sujeitos
  à autorização do BC (art. 18 da Resolução BCB 519/2025) —
  prazo e fundamento que os docs ainda não tinham. É o
  relógio de saída do regime de transição: uma prova de
  reservas de um emissor em transição tem, no limite, uma
  data de validade imposta por este artigo.
- **Instituições já autorizadas**: as regras de início ou
  continuidade para instituições financeiras elegíveis
  estão nos arts. 21 a 23 da Resolução BCB 520/2025,
  detalhadas pela **Instrução Normativa BCB 701/2026**
  (primeira entrada nos docs); após a análise documental,
  cabe ao BC decidir se a instituição pode iniciar ou
  continuar prestando os serviços.
- A nota não traz contagens: os números da fila continuam
  a vir das coletas secundárias (§10.59 e §3 abaixo). A
  página das PSAV ligada pela nota não foi lida diretamente
  nesta ronda (a leitura de texto não extraiu conteúdo);
  o estado na fonte primária segue por verificar.

### 3. Uma contagem divergente — cripto.press (12/12/2026)

cripto.press, "Banco Central publica listas de empresas de
cripto e avisa que pedido em exame não é autorização"
(publicado em 12/12/2026, com fonte declarada Livecoins;
lido integralmente em 13/12/2026): 120 sociedades
solicitaram autorização, das quais **118 seguem em exame,
uma teve o pedido indeferido e outra consta como
arquivada**; segunda lista com 25 instituições. Diverge da
coleta da Vault Capital de 04/12/2026 (§10.59: 119 em
exame, 1 indeferido, 0 arquivadas, lista com "Última
atualização: 06/11/2026"). A própria peça é internamente
inconsistente: mais adiante afirma que, até a consulta de
sexta-feira (11/12/2026), apenas uma corretora havia tido
o pedido indeferido e os demais casos seguiam sob exame —
sem mencionar a arquivada. E a consulta do Livecoins de
11/12/2026, lida diretamente nesta ronda, diz o mesmo:
apenas um pedido indeferido, os outros sob exame, sem
contagem de arquivadas. Registado como divergência não
resolvida entre fontes secundárias (118+1+1 vs. 119+1);
não se afirma arquivamento nenhum sem a lista primária.
Se um pedido tiver de facto passado a "arquivada" entre
04/12 e 11/12/2026, é a primeira mudança de estado da fila
desde 06/11/2026 — e o art. 18 da Res. BCB 519/2025
(§2 acima) passaria a correr para essa sociedade.

### 4. Não-novidades verificadas

- **Open BRL**: buscas de 13/12/2026 repetem o anúncio de
  27/11/2026 (CriptoMedios 09/12/2026, OneSafe, ChainAIWire,
  criptoView com fontes de 06/12/2026); nenhuma reserva,
  resgate, rede ou autorização nova. Nenhum anúncio novo da
  B3 ou do BCB sobre a Open BRL localizado.
- **3º Encontro do GTT da CVM (16/12/2026)**: Livecoins,
  Let's Money, Brasil Inovador (ANCORD) e The Token Times
  repetem a pauta já registada (§§10.38, 10.50, 10.53,
  10.56, 10.59). Ler o encontro depois de 16/12.
- **Drex na imprensa**: CryptoGuardz (documentos conferidos
  em 11/12/2026), Vault Capital, Investidor10, Silverbullet
  e datanomik.com (07/12/2026) repetem o registado. Nenhum
  anúncio oficial novo do BCB sobre o Drex localizado.
- Sem afirmação de solvência sobre nenhuma instituição
  nomeada; dados sintéticos apenas no projecto.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Página oficial do piloto Drex | Fases 1 e 2 "Encerrada"; relatório da fase 2 "em construção" sem link; sem 2025/2026/2027/"Fase 3"/"lançamento"/"gravame"/"Etapa 2"; 2 notas à imprensa, 4 notícias | BCB, lida ao vivo em 13/12/2026 12h45–12h46 -03 (13ª leitura idêntica) |
| Página das PSAV | Duas listas públicas (SPSAV em atividade que pediram autorização; instituições autorizadas aptas, arts. 21–22 da Res. BCB 520/2025); caráter informativo, vale para a data da última atualização | BCB, nota de 11/12/2026, lida diretamente em 13/12/2026 |
| Encerramento após indeferimento/arquivamento definitivo | Em até trinta dias, serviços de ativos virtuais e outros sujeitos à autorização do BC | BCB (11/12/2026), art. 18 da Resolução BCB 519/2025 |
| Regras das instituições já autorizadas | Arts. 21 a 23 da Res. BCB 520/2025, detalhadas pela IN BCB 701/2026 | BCB, nota de 11/12/2026 |
| Contagem divergente da fila SPSAV | 120 pedidos: 118 em exame, 1 indeferido, 1 arquivada; 25 instituições na segunda lista | cripto.press, 12/12/2026 (fonte declarada: Livecoins), lido em 13/12/2026 — internamente inconsistente, não verificado na lista primária |

Não verificado: o estado atual da fila SPSAV na lista
primária (a página das PSAV não foi lida diretamente nesta
ronda; 119+1 em 04/12/2026 vs. 118+1+1 em 12/12/2026); a
data de 15/12/2026 para o relatório da fase 2 (estimativa
de terceiros, §10.50); composição final da reserva, regra
e custo de resgate, destino dos juros e rede da Open BRL;
autorização do BCB/CVM.

### Referências desta secção

- Banco Central do Brasil (2026), "Banco Central divulga
  página com informações sobre instituições que operam no
  mercado de ativos virtuais" (11/12/2026) —
  `https://www.bcb.gov.br/detalhenoticia/21358/noticia`,
  lida diretamente em 13/12/2026.
- Banco Central do Brasil (2026), "Piloto Drex" —
  `https://www.bcb.gov.br/estabilidadefinanceira/piloto-drex`,
  lida ao vivo em 13/12/2026.
- cripto.press (2026), "Banco Central publica listas de
  empresas de cripto e avisa que pedido em exame não é
  autorização" (12/12/2026; fonte declarada: Livecoins) —
  `https://cripto.press/banco-central-publica-listas-empresas-cripto-pedido-exame-nao-autorizacao/`,
  lido integralmente em 13/12/2026.
- Livecoins (2026), "Banco Central do Brasil tem 2 listas
  de empresas de criptomoedas e dá 30 dias para reprovadas
  fecharem" (11/12/2026) — lido diretamente em 13/12/2026;
  consulta de 11/12/2026: um pedido indeferido, demais sob
  exame.
- Mundo das Fintechs (2026), "BC abre página pública com as
  prestadoras de ativos virtuais em atividade e aptas no
  país" (11/12/2026; fonte: nota do BCB de 11/12/2026) —
  lido em 13/12/2026.
- CriptoNoticias BR (2026), agenda — via busca, cartão de
  15/12/2026 inalterado (§10.50).
- Livecoins, Let's Money, Brasil Inovador, The Token Times
  (dez/2026), 3º Encontro do GTT — via busca, pauta já
  registada.
- CriptoMedios (09/12/2026), OneSafe, ChainAIWire,
  criptoView (fontes de 06/12/2026), Open BRL — via busca,
  material conhecido repetido.
- CryptoGuardz, Vault Capital, Investidor10, Silverbullet,
  datanomik.com (07/12/2026), Drex — via busca, material
  conhecido repetido.
- Log da ronda: `docs/research/2026-12-13-round-172.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (c) Fonte primária nova nos docs (nota
do BCB de 11/12/2026, lida diretamente em 13/12/2026)
publica a página das PSAV com as duas listas, o aviso de
que pedido em exame não é autorização (Carolina Pancotto
Bohrer, Deorf), o encerramento em até trinta dias após
indeferimento ou arquivamento definitivo (art. 18 da Res.
BCB 519/2025) e a IN BCB 701/2026 nos arts. 21–23 da Res.
BCB 520/2025; (c) fonte independente nova (cripto.press,
12/12/2026) contesta a contagem da §10.59 (118 em exame +
1 indeferida + 1 arquivada vs. 119 + 1), divergência não
resolvida e internamente inconsistente na própria peça. A
página oficial imóvel (13ª leitura) não é, por si, facto
novo. Esta ronda PODE ser proposta para um lote de upload
nomeando estes factos — sujeita ao upload hold vigente do
BankProof (lote local entrelaça material excluído; nada
proposto nem enviado agora).

## 10.63 Décima nona volta SGS (dez/2026): agregados idênticos em out/2026 e calendário primário confirma 28/12; fonte nova detalha o texto do PL 6.155/2026 artigo por artigo e outra, posterior, volta a tratar serviços essenciais como elegíveis à redução

Décima nona volta da fila original (#1), abrindo a volta
após a décima oitava (#1–#10, rondas 170–179) e
atualizando a ronda 170 (§10.60). **FATO NOVO: SIM** —
(c) fonte independente nova nos docs (Gerador DANFE,
publicada em 09/12/2026 e atualizada em 13/12/2026 às
14h57 UTC, lida integralmente nesta ronda) confirma a
essencialidade rejeitada da §10.60 e traz o mapa de
artigos do texto enviado à sanção, que os docs não
tinham; (c) fonte posterior (RaniNewsTV, publicada em
13/12/2026 às 18h39 UTC, lida integralmente) contesta
esse ponto ao voltar a incluir serviços essenciais entre
os elegíveis à redução. Sujeita ao upload hold do
BankProof; nada foi enviado ao GitHub.

### 1. Agregados M1–M4 e K — re-coleta direta idêntica

API SGS do BCB consultada diretamente em 13/12/2026
(~16h45 -03), séries 1788, 27791, 27810, 27813, 27815 e
7534, três últimas observações de cada uma: a última
observação continua sendo out/2026, com os mesmos
valores das rondas anteriores — base restrita
438.019.276; M1 650.687.929; M2 7.910.949.081; M3
14.266.116.876; M4 16.173.898.265 (R$ mil); K 1,47.
Re-verificação idêntica não é, por si, fato novo. O
calendário de divulgação estatística do BCB foi lido
diretamente nesta ronda (na §10.57 a leitura direta só
devolvera o invólucro do portal e a data vinha via
busca): Estatísticas monetárias e de crédito de
referência novembro de 2026 em 28/12/2026, às 03h30;
referência dezembro de 2026 em 28/01/2027. O M1
secundário do Trading Economics (653.296 milhões,
out/2026) segue divergente do SGS 27791 (650.688
milhões), divergência já registrada e não resolvida.

### 2. O texto enviado à sanção, artigo por artigo (fonte nova)

Gerador DANFE, "CIDE-Digital: o que muda para quem vende
online" (publicado em 09/12/2026, atualizado em
13/12/2026; lido integralmente nesta ronda) declara ter
lido o texto final enviado à sanção (autógrafo de
11/12/2026) e separa o que o PL 6.155/2026 diz do que é
previsão. O autógrafo primário não foi lido diretamente
nesta ronda (a leitura de texto do domínio da Câmara
falhou); tudo abaixo é a leitura dessa fonte secundária,
não verificação primária. Detalhes que os docs não
tinham:

- **Mapa de artigos do pacote:** Cide-Digital nos arts.
  2º, 7º e 9º (hipóteses), art. 3º (objetivo), art. 13
  (destinação, incluindo digitalização do SUS, que a
  §10.57 não listava); perdas de crédito dos bancos
  (DTA) nos arts. 14 e 15; CSLL dos bancos de 20% para
  25% no art. 16; alíquotas do Imposto Seletivo de 2027
  nos arts. 17 a 34; Sistema S no art. 35; IR de 5% na
  fonte sobre LCI, LCA, CRI, CRA e LIG emitidas a partir
  de 2027 nos arts. 36 a 38; vigência da Cide-Digital no
  art. 40, I (primeiro dia do quarto mês após a
  publicação; no projeto original era o art. 18);
  pagamento mensal até o último dia útil do mês seguinte
  (art. 10).
- **Redução só por mão de obra, com artigo:** redução de
  até 75% (5% → 1,25%) para uso intensivo de mão de obra
  com carteira assinada no Brasil, nos termos de
  regulamento ainda inexistente (art. 9º, § 3º); o Senado
  tentou incluir a essencialidade do serviço e a Câmara
  rejeitou — confirma, com o dispositivo, a conclusão da
  §10.60. O Executivo pode baixar a alíquota por decreto
  e depois restabelecê-la (art. 9º, §§ 1º e 2º).
- **Base e exclusões nomeadas:** a base é a receita da
  plataforma; o art. 7º, § 1º, IV exclui valores que
  circulam na contabilidade e não pertencem à pessoa
  jurídica, deixando na intermediação apenas a
  remuneração auferida. O parágrafo único do art. 2º
  exclui, entre outros: serviços financeiros e de
  pagamento de instituição autorizada pelo BCB ou pela
  CVM (I), telecomunicações (II), venda de estoque
  próprio (III), criação de publicidade sem compra de
  espaço nem uso de dados (IV), conteúdo licenciado
  próprio (V), publicidade em site jornalístico próprio
  (VI), intermediação de atividade física e bem-estar
  (VII) e segurança da informação como atividade
  principal (VIII). Receitas já sujeitas à
  Cide-Tecnologia (Lei nº 10.168/2000) ficam fora
  (art. 9º, § 4º). O contribuinte é o grupo (receita
  global ≥ € 750 milhões e ≥ R$ 100 milhões no Brasil,
  art. 2º, VI); cada empresa do grupo paga sobre a
  própria receita (art. 5º, § 1º) e a Receita Federal
  publicará a lista dos enquadrados (art. 5º, § 5º). A
  retenção por empresa brasileira que paga plataforma
  domiciliada no exterior (art. 4º, §§ 2º e 3º) já estava
  na §10.57, agora com o dispositivo.
- **Base constitucional:** a EC 143/2026 acrescenta o
  § 5º ao art. 149 da Constituição (contribuição sobre
  agentes de grande porte que prestem serviços digitais,
  com a regra do art. 177, § 4º, I, a mesma da Cide dos
  combustíveis — é ela que permite baixar e restabelecer
  a alíquota por ato do Executivo, respeitados os 90
  dias). Até 13/12/2026 o texto consolidado ainda não
  estava no site do Planalto, segundo a fonte. Na leitura
  do autor, se a lei for publicada só em 2027, a cobrança
  fica para 2028 (anterioridade anual); o parecer do
  relator no Senado registrou a pressa como forma de
  preservar a anterioridade para 2027. Leitura de autor,
  não fato.
- **Estimativa de empresa e teto de repasse:** segundo a
  fonte, citando reportagem do InvestNews (09/12/2026)
  com declarações da empresa, o Mercado Livre estima que
  a contribuição lhe custaria R$ 1,5 bilhão em 2027 e já
  avisou que repassaria parte do custo aos lojistas —
  estimativa da própria empresa, não fato. O teto
  aritmético do repasse integral (cálculo da fonte, não
  previsão): manter a receita líquida após 5% exige
  aumento de cerca de 5,26% (1 ÷ 0,95); com 1,25%, cerca
  de 1,27%.

### 3. Fonte posterior contesta a essencialidade

RaniNewsTV, "Câmara aprova taxa de 5% para big techs e
imposto maior para bancos" (publicada em 13/12/2026 às
18h39 UTC, lida integralmente nesta ronda), afirma que a
redução de até 75% vale para empresas que empregam muita
gente com carteira assinada no Brasil **ou prestam
serviços considerados essenciais**. É a mesma leitura
internamente inconsistente da Gestão em Foco registrada
na §10.60, agora repetida por fonte nova e posterior às
fontes que registram a rejeição da emenda de
essencialidade (Método Crítico e RadarDigital, §10.60;
Gerador DANFE, §2 acima). Registrado como contestação
não resolvida na fonte primária: três fontes com o
dispositivo ou o histórico da emenda contra duas que
repetem a elegibilidade ampla. A mesma peça repete a
estimativa de reforço de cerca de R$ 18 bilhões na
receita da União em 2027, abaixo dos R$ 22 bilhões
estimados inicialmente — conta já registrada nas
§§10.57 e 10.60. Nenhuma sanção ou veto do PL
6.155/2026 foi localizado até 13/12/2026 (~16h45 -03);
prazo até 04/01/2027.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Agregados out/2026 (re-coleta) | Base 438.019.276; M1 650.687.929; M2 7.910.949.081; M3 14.266.116.876; M4 16.173.898.265 (R$ mil); K 1,47 — idênticos | API SGS do BCB, direta, 13/12/2026 |
| Próxima divulgação (nov/2026) | 28/12/2026, 03h30 | Calendário do BCB, lido diretamente em 13/12/2026 |
| Mapa de artigos do PL 6.155/2026 | Cide arts. 2º/7º/9º/13; DTA arts. 14–15; CSLL art. 16; Imposto Seletivo arts. 17–34; Sistema S art. 35; IR títulos arts. 36–38; vigência art. 40, I | Gerador DANFE, atualizado em 13/12/2026 (secundária; autógrafo não lido) |
| Redução da Cide-Digital | Até 75% (1,25%) só por mão de obra formal (art. 9º, § 3º); essencialidade rejeitada | Gerador DANFE, 13/12/2026 |
| Contestação posterior | Redução também para serviços essenciais | RaniNewsTV, 13/12/2026 18h39 UTC |
| Estimativa de empresa | R$ 1,5 bilhão em 2027 (Mercado Livre, via InvestNews 09/12/2026) | Gerador DANFE, citando InvestNews — estimativa, não fato |
| Sanção/veto | Nenhum localizado até 13/12/2026 ~16h45 -03; prazo 04/01/2027 | Buscas desta ronda |

Não verificado: texto primário do PL 6.155/2026
(autógrafo de 11/12/2026) e da Mensagem 68/2026;
sanção ou veto; elegibilidade de serviços essenciais na
fonte primária; números fiscais finais; agregados de
novembro de 2026 (esperados em 28/12/2026).

### Referências desta seção

- Banco Central do Brasil (2026), API SGS, séries 1788,
  27791, 27810, 27813, 27815, 7534 — consultadas
  diretamente em 13/12/2026; última observação out/2026.
- Banco Central do Brasil (2026), "Calendário de
  divulgação estatística" —
  `https://bcb.gov.br/estatisticas/notas_calendario`,
  lido diretamente em 13/12/2026.
- Gerador DANFE (2026), "CIDE-Digital: o que muda para
  quem vende online" (publicado em 09/12/2026,
  atualizado em 13/12/2026) —
  `https://www.geradordanfe.com.br/artigos/cide-digital-pl-6155-2026`,
  lido integralmente em 13/12/2026.
- RaniNewsTV (2026), "Câmara aprova taxa de 5% para big
  techs e imposto maior para bancos" (13/12/2026) —
  `https://raninewstv.com.br/camara-aprova-taxa-5-big-techs-imposto-bancos`,
  lido integralmente em 13/12/2026.
- Trading Economics (2026), M0/M1/M2/M3 do Brasil —
  via busca em 13/12/2026; M1 divergente já registrado.
- Log da ronda: `docs/research/2026-12-13-round-180.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (c) Fonte independente nova nos docs
(Gerador DANFE, atualizada em 13/12/2026) confirma a
essencialidade rejeitada com o dispositivo (art. 9º,
§ 3º) e traz o mapa de artigos do texto enviado à
sanção, as exclusões nomeadas do art. 2º, a base do
art. 7º, § 1º, IV, a destinação do art. 13 com
digitalização do SUS e a base constitucional (art. 149,
§ 5º, com o art. 177, § 4º, I); (c) fonte posterior
(RaniNewsTV, 13/12/2026 18h39 UTC) contesta a
essencialidade ao voltar a tratar serviços essenciais
como elegíveis. A re-coleta idêntica dos agregados e a
ausência de sanção não são, por si, fato novo. Esta
ronda PODE ser proposta para um lote de upload nomeando
estes fatos — sujeita ao upload hold vigente do
BankProof (lote local entrelaça material excluído; nada
proposto nem enviado agora).

## 10.64 Décima nona volta MED/SPI (dez/2026): a série histórica do MED foi revista para baixo em 28 meses entre as coletas de 12h14 e ~17h14 de 13/12, sem mês novo; SPI imóvel

Coleta direta em 13/12/2026 (~17h14 -03) dos quatro
payloads do BCB, comparada byte a byte e campo a campo
com a ronda 171 (13/12/2026 ~12h14 -03):

### 1. Revisão histórica silenciosa do MED (fato novo)

`EstatisticasFraudesPix(Database='')` continua com 58
meses (jan/2022–out/2026), sem novembro de 2026, mas o
payload **mudou**: SHA-256
`4469b47fd092b96b31c4cdd3f7293833f709459df5d0b59b5a7fb5c499d2836e`
contra `2c3953ad…61386` da ronda 171 — e uma re-coleta
imediata reproduziu o hash novo exatamente, afastando
artefato de transporte. **28 dos 58 meses foram revistos,
todos para baixo**, de mai/2022 a out/2026. Totais da
série inteira, ronda 171 → ronda 181: Pix contestados
72.893.840 → 72.893.748 (**−92**); contestações aceitas
15.852.209 → 15.852.195 (−14); rejeitadas −78; usuários
com marcação de fraude −68; chaves com marcação −67;
valor contestado aceito −R$ 52.596,47; devoluções
integrais −4 (valor −R$ 1.351,80); parciais −5 (valor
−R$ 6.365,89); residual não devolvido −R$ 24.712,04;
não devolvidos por saldo insuficiente −4
(−R$ 19.166,74); motivos diversos −1 (−R$ 1.000,00).
O mês mais recente, out/2026, concentra a maior parte:
contestados 4.072.650 → 4.072.635 (−15), aceitas
350.141 → 350.133 (−8), usuários marcados 95.591 →
95.571 (−20), chaves marcadas 98.246 → 98.225 (−21),
valor aceito R$ 775.648.920,42 → R$ 775.630.551,49
(−R$ 18.368,93); o percentual de devolução de out/2026
segue 11,38%. Nos meses antigos o padrão típico é −1
usuário e/ou −1 chave marcados (ex.: mai/2022, jun/2023,
set–out/2023, dez/2023), compatível com remoção posterior
de marcações ou expurgo de registros — **causa não
declarada pelo BCB em fonte localizada nesta ronda;
registrada como hipótese, não fato**. Nenhum campo subiu
em nenhum mês.

Leitura para o BankProof: uma série oficial de fraude
pode ser reescrita retroativamente, em silêncio, horas
depois de sete coletas idênticas — sem nota de revisão
localizada. É exatamente o modo de falha que a ancoragem
externa de hashes de snapshots endereça: quem guardou o
hash `2c3953ad…` prova que o passado publicado mudou;
quem só consulta a API hoje vê apenas o passado novo.
Prova de passivos diária precisa do mesmo: snapshot
assinado e ancorado fora do alcance de quem publica,
com política de revisão declarada, ou a "prova" de ontem
pode ser redefinida hoje sem deixar rastro.

### 2. SPI imóvel

Os três payloads do SPI seguem byte a byte idênticos aos
da ronda 171: série diária com 2.231 dias, último
12/12/2026 (265.944.638 Pix; R$ 41.790.361,41 mil; média
R$ 157,14), SHA-256 `cea2b6f5…294a3` — o dia 13/12 ainda
não publicado às ~17h14 -03; disponibilidade 69 meses,
out/2026 em 99,99176% (mínimo normativo 99,9%), SHA-256
`12793fe2…238ef`; interrupções só o evento de 22/08/2026
de 10min55s, SHA-256 `11a78425…3d91`. Buscas desta ronda
não localizaram novo comunicado do BCB sobre MED/SPI;
resultados secundários (Creditômetro, atualizado há ~6
dias; Cristiano Emidio, 05/12/2026; DigitalPlane;
MeuFin, 13/12/2026) repetem o MED 2.0 obrigatório desde
02/02/2026 e números até out/2026 já nos docs — nenhum
registra a revisão acima.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| MED, meses | 58 (jan/2022–out/2026), sem nov/2026 | BCB Olinda direto, 13/12/2026 |
| MED, hash novo | `4469b47f…2836e` (re-coleta idêntica) | BCB Olinda direto |
| Meses revistos | 28 de 58, todos para baixo | Diff campo a campo vs. ronda 171 |
| Contestados (série) | 72.893.840 → 72.893.748 (−92) | Diff vs. ronda 171 |
| Valor aceito (série) | −R$ 52.596,47 | Diff vs. ronda 171 |
| Out/2026 | 4.072.635 contestados; 350.133 aceitas; devolução 11,38% | BCB Olinda direto |
| SPI diário | 2.231 dias; último 12/12/2026, 265.944.638 Pix — idêntico | BCB Olinda direto |
| Disponibilidade | out/2026 99,99176% — idêntica | BCB Olinda direto |
| Interrupções | Só 22/08/2026, 10min55s — idêntico | BCB Olinda direto |

Não verificado: causa e data exata da revisão do MED
(entre 12h14 e ~17h14 -03 de 13/12/2026); se haverá nota
oficial de revisão; dados de nov/2026 (esperados em
28/12/2026).

### Referências desta seção

- Banco Central do Brasil (2026), API Olinda,
  `Pix_DadosAbertos/EstatisticasFraudesPix` e
  `SPI/PixLiquidadosAtual`, `PixDisponibilidadeSPI`,
  `PixInterrupcaoSPI` — consultadas diretamente em
  13/12/2026; payloads brutos no `hidden_files/` da meta
  (`*_2026-12-13_round181*.json`).
- Banco Central do Brasil (2026), "Estatísticas do SPI —
  v1", documentação Olinda —
  `https://olinda.bcb.gov.br/olinda/servico/SPI/versao/v1/documentacao`
  (via busca nesta ronda).
- Log da ronda: `docs/research/2026-12-13-round-181.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (b) Valor alterado versus a última
coleta: a série histórica do MED foi revista para baixo
em 28 meses entre as rondas 171 e 181, com hash novo
confirmado em re-coleta. A imobilidade do SPI não é, por
si, fato novo. Esta ronda PODE ser proposta para um lote
de upload nomeando este fato — sujeita ao upload hold
vigente do BankProof (lote local entrelaça material
excluído; nada proposto nem enviado agora).

## 10.65 Décima nona volta Drex (dez/2026): página oficial imóvel na décima quarta leitura; a divergência da fila SPSAV fecha — a arquivada é a Frontrade (decisão de 08/12/2026, DOU de 10/12/2026, art. 16, I, "c" e "e", da Res. BCB 519/2025, sem análise de mérito) — e o art. 18 ganha o rol completo de obrigações de encerramento

Décima nona volta da fila original (#3), atualizando a
ronda 172 (§10.62). **FATO NOVO: SIM** — (e) item aberto
fechado com evidência nova: a identidade e o fundamento
do caso arquivado que a §10.62 registrou como divergência
não resolvida (118 em exame + 1 indeferida + 1 arquivada,
cripto.press 12/12/2026, vs. 119 + 1 da coleta de
04/12/2026); e (c) fontes independentes novas nos docs
(BitNotícias 10/12 e 11/12/2026; Livecoins 12/12/2026;
OneSafe, conferido em 12/12/2026) que confirmam o
arquivamento e detalham regras que os docs não tinham.
Sujeita ao upload hold do BankProof (lote local entrelaça
material excluído); nada foi enviado ao GitHub.

### 1. Página oficial do piloto Drex — décima quarta leitura idêntica (13/12/2026)

Re-leitura ao vivo de
`bcb.gov.br/estabilidadefinanceira/piloto-drex` em
13/12/2026, 17h45–17h47 -03, incluindo as seções
recolhidas expandidas: "Fase 1 (Encerrada)" e "Fase 2
(Encerrada)"; "Relatório do Piloto Drex fase 2 (em
construção)" como título, sem link (o da fase 1 é link);
nenhuma ocorrência de 2025, 2026, 2027, "Fase 3",
"lançamento", "gravame" ou "Etapa 2"; "Notas à imprensa"
com 2 itens; "Notícias" com 4 itens. Décima quarta leitura
seguida sem alteração de conteúdo. Re-verificação idêntica,
por si só, não é fato novo. A data estimada de 15/12/2026
para o relatório (§10.50) segue sem confirmação oficial:
a agenda da CriptoNoticias BR lida por busca nesta ronda
mantém o cartão como "Data estimada · sem confirmação no
calendário oficial", agora a 2 dias da data.

### 2. A arquivada tem nome: Frontrade (08–10/12/2026)

BitNotícias, "Banco Central do Brasil nega pedido de
licença de empresa de criptomoedas e manda encerrar
atividades em 30 dias" (publicado em 10/12/2026; lido
integralmente em 13/12/2026), e Livecoins, "Quem era a
corretora de criptomoedas com capital de R$ 100 mil
arquivada pelo Banco Central" (12/12/2026; lido
integralmente em 13/12/2026), convergem:

- A **Frontrade Sociedade Prestadora de Serviços de
  Ativos Virtuais Ltda.**, que pedira autorização na
  modalidade intermediária e constava "Em exame" na lista
  oficial de 06/11/2026, teve o processo de autorização
  **arquivado por decisão de 08/12/2026, publicada no
  Diário Oficial da União (DOU) em 10/12/2026**, na seção
  de avisos do Deorf (BitNotícias; Livecoins confirma
  datas e órgão). É a segunda baixa pública da fila.
- O fundamento é o **art. 16, inciso I, alíneas "c" e
  "e", da Resolução BCB 519/2025**: arquivamento **sem
  análise de mérito**, por descumprimento de prazos para
  complementar a instrução e entrega de documentos fora
  do formato das normas (Livecoins, 12/12/2026). Arquivar
  difere de indeferir (inciso II: reputação, falsidades,
  omissões, falta de requisitos, com manifestação prévia).
- O aviso oficial foi assinado pelo chefe substituto do
  Deorf, Daniel Brito de Castro Bichuette (Livecoins).
- Com isso, a contagem da cripto.press (118 + 1 + 1,
  §10.62) fica **explicada**: entre a coleta de
  04/12/2026 (119 em exame) e a consulta de 11/12/2026,
  um pedido passou de "em exame" a "arquivado" — a
  primeira mudança de estado da fila desde 06/11/2026.
  A lista primária das PSAV continua sem leitura direta
  nestas rondas; a contagem 118+1+1 segue sendo inferência
  consistente de fontes secundárias, não leitura primária.
- Datas do primeiro caso, que faltavam: a Higherway Tech
  Soluções Ltda. teve o pedido de intermediária
  **indeferido em 25/08/2026, com publicação no DOU em
  28/09/2026** (BitNotícias, 10/12 e 11/12/2026).
- BitNotícias (11/12/2026) registra ainda que levantamento
  próprio de 01/12/2026 identificou pelo menos 37
  companhias com movimentações nos processos ou
  publicações de indicação de administradores — avanço de
  etapa não é aprovação, como a nota do BCB de 11/12/2026
  reforçou (§10.62).

Para o BankProof: o relógio do art. 18 (§10.62) deixou de
ser hipótese — corre, ou correrá, para uma sociedade
nomeada, por falha de instrução, não de mérito. Uma prova
de reservas de emissor em transição precisa carregar o
estado do processo de autorização como dado datado e
verificável, porque o estado muda por ato publicado em
diário oficial sem que a lista pública mude no mesmo dia.

### 3. O rol completo do encerramento (art. 18) e regras adjacentes

BitNotícias, "Após reprovar pedidos de 2 empresas de
criptomoedas para atuar no Brasil, Banco Central faz
alerta a outras instituições" (11/12/2026; lido
integralmente em 13/12/2026), detalha as obrigações do
art. 18 da Resolução BCB 519/2025 no prazo de trinta dias
contado do recebimento da notificação da decisão da qual
não caiba mais recurso: (i) encerrar a prestação de
serviços de ativos virtuais e outros sujeitos à
autorização do BC; (ii) comunicar o encerramento aos
clientes pelos mesmos canais de divulgação dos produtos;
(iii) informar procedimentos e prazos para devolução dos
ativos e liquidação das operações; (iv) transferir as
criptomoedas dos clientes para instituições habilitadas
indicadas pelos titulares; (v) devolver os recursos
financeiros para contas bancárias ou de pagamento de
titularidade dos usuários. Registra-se a divergência de
formulação entre fontes secundárias: algumas contam os
trinta dias da publicação no DOU (10/12/2026), outras da
notificação sem recurso — a segunda é a que o texto do
art. 18, tal como transcrito, sustenta; o termo inicial
exato no caso concreto segue não verificado.

OneSafe, "Brazil's Crypto Provider List: What Companies
Should Check" (conferido em 12/12/2026; lido integralmente
em 13/12/2026), acrescenta regras que os docs não tinham:
as instituições já autorizadas elegíveis são bancos,
Caixa, corretoras e distribuidoras de valores mobiliários
e corretoras de câmbio (estas só para intermediação), nos
arts. 20 a 22 da Resolução BCB 520/2025; instituição
elegível que entra agora só pode iniciar serviços de
ativos virtuais **90 dias após notificar o BCB** (art.
21); e entidades estrangeiras já ativas tiveram 270 dias
(art. 23) para transferir clientes e operações brasileiros
a uma SPSAV brasileira ou instituição elegível, ou cessar
— o prazo venceu em 30/10/2026. A mesma fonte repete a
coleta da Vault Capital de 04/12/2026 sem a atualizar,
confirmando que a contagem circulante continua defasada
em relação ao arquivamento de 08/12/2026.

### 4. Não-novidades verificadas

- **Open BRL**: buscas de 13/12/2026 repetem o anúncio de
  27/11/2026 (criptoView, fontes de 06/12/2026; OneSafe;
  ChainAIWire; CriptoMedios 09/12/2026); nenhuma reserva,
  resgate, rede ou autorização nova. Nenhum anúncio novo
  da B3 ou do BCB sobre a Open BRL localizado.
- **3º Encontro do GTT da CVM (16/12/2026)**: Livecoins,
  Let's Money, Brasil Inovador (ANCORD) e The Token Times
  repetem a pauta já registrada (§§10.38, 10.50, 10.53,
  10.56, 10.59, 10.62). Ler o encontro depois de 16/12.
- **Drex na imprensa**: CryptoGuardz (documentos
  conferidos em 11/12/2026), Vault Capital, Investidor10,
  Silverbullet e datanomik.com (07/12/2026) repetem o
  registrado. Nenhum anúncio oficial novo do BCB sobre o
  Drex localizado.
- Sem afirmação de solvência sobre nenhuma instituição
  nomeada; dados sintéticos apenas no projeto.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Página oficial do piloto Drex | Fases 1 e 2 "Encerrada"; relatório da fase 2 "em construção" sem link; sem 2025/2026/2027/"Fase 3"/"lançamento"/"gravame"/"Etapa 2"; 2 notas à imprensa, 4 notícias | BCB, lida ao vivo em 13/12/2026 17h45–17h47 -03 (14ª leitura idêntica) |
| Arquivamento SPSAV | Frontrade (intermediária): decisão de 08/12/2026, DOU de 10/12/2026, art. 16, I, "c" e "e", da Res. BCB 519/2025, sem análise de mérito | BitNotícias (10/12/2026) e Livecoins (12/12/2026), lidos em 13/12/2026 |
| Indeferimento SPSAV | Higherway Tech Soluções Ltda. (intermediária): indeferido em 25/08/2026, DOU de 28/09/2026 | BitNotícias (10/12 e 11/12/2026) |
| Obrigações de encerramento | 30 dias da notificação sem recurso: cessar serviços, comunicar clientes pelos mesmos canais, informar procedimentos/prazos, transferir cripto a instituições habilitadas indicadas, devolver recursos a contas dos titulares | BitNotícias (11/12/2026), art. 18 da Res. BCB 519/2025 |
| Entrada de instituição já autorizada | Início só 90 dias após notificar o BCB; elegíveis nos arts. 20–22 da Res. BCB 520/2025; estrangeiras: 270 dias para transferir ou cessar (art. 23), vencidos em 30/10/2026 | OneSafe (conferido em 12/12/2026), lido em 13/12/2026 |

Não verificado: o estado atual da fila SPSAV na lista
primária (a página das PSAV não foi lida diretamente
nesta ronda; 118+1+1 é inferência consistente, não
leitura primária); o termo inicial exato dos trinta dias
no caso Frontrade (publicação no DOU vs. notificação sem
recurso); a data de 15/12/2026 para o relatório da fase 2
(estimativa de terceiros, §10.50); composição final da
reserva, regra e custo de resgate, destino dos juros e
rede da Open BRL; autorização do BCB/CVM.

### Referências desta seção

- Banco Central do Brasil (2026), "Piloto Drex" —
  `https://www.bcb.gov.br/estabilidadefinanceira/piloto-drex`,
  lida ao vivo em 13/12/2026.
- BitNotícias (2026), "Banco Central do Brasil nega pedido
  de licença de empresa de criptomoedas e manda encerrar
  atividades em 30 dias" (10/12/2026) —
  `https://bitnoticias.com.br/noticias/banco-central-do-brasil-reprova-empresa-de-criptomoedas/`,
  lido integralmente em 13/12/2026.
- BitNotícias (2026), "Após reprovar pedidos de 2 empresas
  de criptomoedas para atuar no Brasil, Banco Central faz
  alerta a outras instituições" (11/12/2026) —
  `https://bitnoticias.com.br/regulacao/bc-lista-empresas-criptoativos-licenca-em-analise/`,
  lido integralmente em 13/12/2026.
- Livecoins (2026), "Quem era a corretora de criptomoedas
  com capital de R$ 100 mil arquivada pelo Banco Central"
  (12/12/2026) —
  `https://livecoins.com.br/quem-era-a-corretora-de-criptomoedas-com-capital-de-r-100-mil-arquivada-pelo-banco-central/amp/`,
  lido integralmente em 13/12/2026.
- OneSafe (2026), "Brazil's Crypto Provider List: What
  Companies Should Check" (conferido em 12/12/2026) —
  `https://www.onesafe.io/blog/brazil-central-bank-crypto-provider-list-what-companies-check`,
  lido integralmente em 13/12/2026.
- CriptoNoticias BR (2026), agenda — via busca, cartão de
  15/12/2026 inalterado (§10.50).
- Livecoins, Let's Money, Brasil Inovador, The Token Times
  (dez/2026), 3º Encontro do GTT — via busca, pauta já
  registrada.
- criptoView (fontes de 06/12/2026), OneSafe, ChainAIWire,
  CriptoMedios (09/12/2026), Open BRL — via busca, material
  conhecido repetido.
- CryptoGuardz, Vault Capital, Investidor10, Silverbullet,
  datanomik.com (07/12/2026), Drex — via busca, material
  conhecido repetido.
- Log da ronda: `docs/research/2026-12-13-round-182.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (e) Item aberto da §10.62 fechado com
evidência nova: a arquivada da fila SPSAV é a Frontrade,
decisão de 08/12/2026 publicada no DOU em 10/12/2026, art.
16, I, "c" e "e", da Res. BCB 519/2025, sem análise de
mérito (BitNotícias 10/12/2026; Livecoins 12/12/2026), o
que explica a contagem 118+1+1; (c) fontes independentes
novas detalham o rol de obrigações do art. 18, as datas
do indeferimento da Higherway (25/08/2026; DOU
28/09/2026), os 90 dias do art. 21 e os 270 dias do art.
23 da Res. BCB 520/2025. A página oficial imóvel (14ª
leitura) não é, por si, fato novo. Esta ronda PODE ser
proposta para um lote de upload nomeando estes fatos —
sujeita ao upload hold vigente do BankProof (lote local
entrelaça material excluído; nada proposto nem enviado
agora).

## 10.66 Vigésima volta SGS (dez/2026): a API do SGS não respondeu nesta ronda; fonte independente nova detalha penalidades, responsabilidade solidária, testes de localização e a destinação por cinco anos do PL 6.155/2026

Vigésima volta da fila original (#1), abrindo a volta
após a décima nona (#1–#10, rondas 180–189) e
atualizando a ronda 180 (§10.63). **FATO NOVO: SIM** —
(c) fonte independente nova nos docs (PPC Land, lida
integralmente em 13/12/2026) traz material que os docs
não tinham sobre o texto enviado à sanção: penalidades,
responsabilidade solidária das empresas brasileiras do
grupo, testes de localização dos três serviços, interface
digital incluindo assistentes de IA, destinação do
art. 13 por cinco anos e estimativa de empresa nova
(iFood). Sujeita ao upload hold do BankProof; nada foi
enviado ao GitHub.

### 1. Agregados M1–M4 e K — API indisponível nesta ronda

A API SGS do BCB foi consultada diretamente em
13/12/2026 (~21h45–21h50 -03), séries 1788, 27791,
27810, 27813, 27815 e 7534: cinco leituras expiraram
(timeout) e uma devolveu HTTP 502; uma segunda tentativa
na série 27791 devolveu a página "Application is not
available" do portal. **Nenhum valor novo foi coletado
nesta ronda** — os agregados vigentes nos docs seguem os
da re-coleta da ronda 180, no mesmo dia (~16h45 -03):
última observação out/2026, base restrita 438.019.276;
M1 650.687.929; M2 7.910.949.081; M3 14.266.116.876;
M4 16.173.898.265 (R$ mil); K 1,47. A busca desta ronda
repete o Trading Economics com out/2026 (M0 438.019,28
milhões, concordante com a base; M1 653.296 milhões,
divergente do SGS 27791, divergência já registrada).
Novembro de 2026 segue esperado em 28/12/2026, às 03h30
(calendário do BCB lido diretamente na ronda 180). A
indisponibilidade da API é registada como falha de
coleta, não como ausência de mês novo verificada na
fonte primária.

### 2. O texto enviado à sanção — material novo (fonte nova)

PPC Land, "Brazil's Congress passes 5% levy on big
tech's ads, marketplaces and data" (lido integralmente
em 13/12/2026; fontes primárias declaradas: Agência
Senado, 11/12/2026, 11h45, e o projeto como protocolado
em 07/12/2026). O autógrafo primário continua não lido
diretamente; tudo abaixo é a leitura dessa fonte
secundária. Detalhes que os docs não tinham:

- **Identificação e tramitação:** o texto foi enviado à
  sanção como PL 6.155-C/2026, Mensagem 68/2026; a
  urgência foi aprovada em 08/12/2026 (REQ 4638/2026),
  com 41 emendas de plenário na Câmara (09/12) e 22 no
  Senado. A exposição de motivos falava em receita
  global de pelo menos R$ 3 bilhões, mas o texto
  operativo fixou € 750 milhões — inconsistência do
  arquivo original registada pela fonte.
- **Testes de localização (art. 5º):** atenção digital é
  tributável quando o anúncio é exibido em dispositivo
  de usuário localizado no Brasil (o teste é a tela, não
  o anunciante nem quem fatura); intermediação, quando
  ao menos uma parte está no Brasil; exploração de
  dados, quando a pessoa descrita pelos dados está no
  Brasil, ainda que o tomador esteja no exterior.
  "Interface digital" inclui dispositivos conectados e
  assistentes baseados em inteligência artificial.
  Operação que toca mais de uma categoria é atribuída à
  atividade preponderante (art. 7º), sob regras da
  Receita Federal ainda inexistentes.
- **Base — exclusões detalhadas:** saem da receita
  bruta mensal os tributos sobre ela cobrados do
  cliente, descontos incondicionais e serviços
  cancelados, valores repassados a outro contribuinte
  da Cide-Digital pela veiculação do mesmo anúncio, e
  valores de terceiros em trânsito (incluída a parte do
  vendedor no marketplace, §10.63). Na leitura da fonte,
  cada intermediário acima dos limiares paga sobre o
  que retém, não sobre o valor integral já tributado a
  montante.
- **Quem paga — precisão nova:** limiares testados no
  ano-calendário anterior, em base de grupo; o limiar
  brasileiro de R$ 100 milhões é corrigido anualmente
  pelo IPCA; no primeiro ano de atividade os limiares
  são proporcionais aos meses de operação; empresas
  brasileiras do mesmo grupo de contribuinte estrangeiro
  respondem solidariamente pela contribuição, multas e
  juros; contribuinte estrangeiro deve registrar-se na
  Receita Federal, nomear representante legal no Brasil
  e entregar declarações. A retenção do art. 4º, na
  leitura da fonte, alcança qualquer pessoa jurídica
  brasileira que pague entidade estrangeira por esses
  serviços, não só remessas a controladora.
- **Penalidades (não estavam nos docs):** declaração
  atrasada, R$ 100 mil por mês ou fração; informação
  omitida, inexata ou incompleta, 3% do valor envolvido
  com mínimo de R$ 100 mil; teto mensal de 5% da
  receita bruta mensal sujeita à contribuição; valores
  corrigidos anualmente pelo IPCA. Na versão protocolada,
  a Receita Federal pode estimar a base com participação
  estimada de usuários no Brasil, acessos, impressões,
  receita global divulgada e indicadores de mercado.
- **Destinação por cinco anos (art. 13):** conta única
  do Tesouro, vinculada por cinco anos da publicação a
  cinco áreas — proteção de crianças e adolescentes e
  direitos dos brasileiros em ambientes digitais;
  proteção de dados pessoais; prevenção de fraudes e
  crimes por serviços digitais; políticas de saúde, com
  saúde mental e digitalização do SUS em destaque
  (§10.63 já registrava o SUS); e pluralismo online,
  incluída a sustentabilidade econômica do jornalismo.
  A entrega da destinação ganhou, no texto final, linhas
  de financiamento reembolsável sob condições do CMN.
- **Estimativas — divergência registada:** Agência
  Câmara, cerca de R$ 29 bilhões em quatro anos para a
  Cide-Digital (já na §10.60; média de ~R$ 7,25 bilhões
  ao ano é cálculo da fonte); o relator no Senado,
  segundo a Agência Senado citada, falou em cerca de
  R$ 20 bilhões para o projeto inteiro — acima dos
  ~R$ 18 bilhões de reforço de receita em 2027 das
  §§10.57/10.60/10.63. Contas de naturezas e prazos
  distintos, não reconciliadas aqui. Estimativa de
  empresa nova nos docs: o iFood projetou 180 milhões
  de pedidos a menos por ano (via Seletronic, segundo a
  fonte) — projeção da empresa, não fato. A estimativa
  do Mercado Livre (R$ 1,5 bilhão em 2027) já estava na
  §10.63.
- **Essencialidade — quarta fonte com o histórico:** a
  fonte reconstrói a Emenda nº 1 do Senado ("ou da
  essencialidade do serviço", proposta do senador
  Efraim Filho citando aplicativos de entrega e
  transporte, aceita em parte pelo relator) e a
  rejeição na Câmara (emendas 2, 4, 6, 7, 8 e 9
  aprovadas; 1, 3 e 5 rejeitadas). São agora quatro
  fontes com dispositivo ou histórico contra duas que
  repetem a elegibilidade ampla (§10.63). Nenhuma
  sanção ou veto localizado até 13/12/2026 (~21h50
  -03); prazo até 04/01/2027.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Agregados out/2026 | Sem re-coleta: API SGS indisponível (timeouts, HTTP 502, "Application is not available"); valores vigentes são os da ronda 180, mesmo dia | API SGS do BCB, tentativa direta 13/12/2026 |
| Próxima divulgação (nov/2026) | 28/12/2026, 03h30 | Calendário do BCB, ronda 180 |
| Penalidades Cide-Digital | R$ 100 mil/mês (atraso); 3% mín. R$ 100 mil (omissão); teto 5% da receita mensal; correção IPCA | PPC Land, lido 13/12/2026 (secundária) |
| Responsabilidade | Solidária das empresas brasileiras do grupo; registro e representante legal do estrangeiro | PPC Land, 13/12/2026 |
| Destinação art. 13 | Cinco áreas, vinculada por cinco anos da publicação | PPC Land, 13/12/2026 |
| Estimativa projeto inteiro | ~R$ 20 bilhões (relator no Senado via Agência Senado) vs. ~R$ 18 bilhões/2027 já nos docs | PPC Land, 13/12/2026 |
| Estimativa de empresa | 180 milhões de pedidos/ano a menos (iFood via Seletronic) — projeção | PPC Land, 13/12/2026 |
| Sanção/veto | Nenhum localizado até 13/12/2026 ~21h50 -03; prazo 04/01/2027 | Buscas desta ronda |

Não verificado: agregados de novembro de 2026 e
re-coleta de outubro (API indisponível); texto primário
do PL 6.155/2026 (autógrafo de 11/12/2026) e da
Mensagem 68/2026; sanção ou veto; elegibilidade de
serviços essenciais na fonte primária; números fiscais
finais.

### Referências desta seção

- Banco Central do Brasil (2026), API SGS, séries 1788,
  27791, 27810, 27813, 27815, 7534 — tentativa direta em
  13/12/2026, sem resposta (timeouts/502); valores da
  ronda 180 mantidos.
- PPC Land (2026), "Brazil's Congress passes 5% levy on
  big tech's ads, marketplaces and data" —
  `https://ppc.land/brazils-congress-passes-5-levy-on-big-techs-ads-marketplaces-and-data/`,
  lido integralmente em 13/12/2026.
- SeuNegocioAqui (2026), "Funttel R$ 1,43 bi, Dividendos
  RFB e PL 6.155 em PMEs" (13/12/2026) —
  `https://seunegocioaqui.com.br/blog/funttel-143-bi-ia-consulta-rfb-dividendos-pl-6155-cide-digital-pmes-b2b-2026`,
  lido integralmente em 13/12/2026; repete o estado do
  PL (sanção pendente, prazo 04/01/2027), sem material
  novo para esta seção.
- Trading Economics (2026), M0/M1/M2/M3 do Brasil —
  via busca em 13/12/2026; M1 divergente já registrado.
- Log da ronda: `docs/research/2026-12-13-round-190.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (c) Fonte independente nova nos docs
(PPC Land, lida integralmente em 13/12/2026) traz
penalidades, responsabilidade solidária, testes de
localização, interface digital com assistentes de IA,
destinação do art. 13 por cinco anos, estimativa do
projeto inteiro (~R$ 20 bilhões) divergente da já
registrada e estimativa de empresa nova (iFood); e é a
quarta fonte com o histórico da rejeição da
essencialidade. A falha de coleta da API SGS e a
ausência de sanção não são, por si, fato novo. Esta
ronda PODE ser proposta para um lote de upload nomeando
estes fatos — sujeita ao upload hold vigente do
BankProof (lote local entrelaça material excluído; nada
proposto nem enviado agora).

## 10.67 Vigésima volta MED/SPI (dez/2026): o endpoint do MED serve duas versões da série ao mesmo tempo — 12 coletas em minutos alternaram entre o hash pré-revisão e o hash revisto; SPI imóvel

Coleta direta em 13/12/2026 (~22h14–22h16 -03) dos quatro
payloads do BCB, comparada com a ronda 181 (~17h14 -03):

### 1. Duas versões simultâneas da série do MED (fato novo)

A primeira coleta de `EstatisticasFraudesPix(Database='')`
nesta ronda devolveu SHA-256 `2c3953ad…61386` — o hash
**anterior** à revisão silenciosa registada no §10.64
(ronda 181), idêntico ao das rondas 161 e 171. A re-coleta
imediata devolveu `4469b47f…2836e`, o hash revisto da
ronda 181. Dez coletas adicionais em ~37 segundos
(22h15m31–22h16m08 -03, com `Cache-Control: no-cache`,
respostas `X-Cache: CONFIG_NOCACHE`, sem `ETag` nem
`Last-Modified`) alternaram entre os dois: no total de 12
coletas da ronda, **8 devolveram a versão antiga e 4 a
versão revista**. Ambos os payloads têm 62.574 bytes e 58
meses (jan/2022–out/2026, sem nov/2026); diferem nos
mesmos 28 meses (mai/2022–out/2026) e nos mesmos totais
quantificados no §10.64 (contestados −92, aceitas −14,
usuários marcados −68, chaves −67, valor aceito
−R$ 52.596,47 na versão revista).

Isto **corrige a leitura do §10.64**: não houve (apenas)
uma reescrita retroativa entre 12h14 e 17h14 — o endpoint
serve **duas versões da mesma série simultaneamente**,
presumivelmente réplicas/backends dessincronizados atrás
do balanceador (mecanismo é hipótese; a alternância é
fato medido). A hipótese das "ondas" do §10.43 — revisões
em massa que sobem e descem entre coletas — ganha assim
uma explicação mecânica testável: parte das "ondas" pode
ter sido amostragem de réplicas diferentes, não revisões
sucessivas da base. Não decide retroativamente cada onda
passada (os hashes antigos nem sempre foram guardados),
mas muda o protocolo de coleta: **uma coleta única não
identifica "a" série**; é preciso amostrar várias vezes e
registar o conjunto de hashes vivos. Para o BankProof, a
lição reforça e precisa a do §10.64: sem snapshot assinado
e ancorado externamente, nem sequer existe um passado
único publicado — dois verificadores honestos, consultando
a mesma API oficial no mesmo minuto, obtêm passados
diferentes e ambos "oficiais". A prova de passivos precisa
de versão identificável (hash + timestamp de ancoragem),
não de "consultar a fonte".

### 2. SPI imóvel

Os três payloads do SPI seguem byte a byte idênticos aos
da ronda 181: série diária com 2.231 dias, último
12/12/2026 (265.944.638 Pix; R$ 41.790.361,41 mil; média
R$ 157,14), SHA-256 `cea2b6f5…294a3` — o dia 13/12 ainda
não publicado às ~22h14 -03; disponibilidade 69 meses,
out/2026 em 99,99176% (mínimo normativo 99,9%), SHA-256
`12793fe2…238ef`; interrupções só o evento de 22/08/2026
(10m55s), SHA-256 `11a78425…3d91`. Busca secundária nesta
ronda (guias de MED 2.0 atualizados em dez/2026) repete
material já nos docs — MED 2.0 obrigatório desde
02/02/2026, IN BCB 766, bloqueio imediato da Resolução
BCB 559/2026 — sem release novo do BCB sobre MED/SPI
localizado e sem qualquer registo da dupla versão.

### Referências desta seção

- Banco Central do Brasil (2026), API Olinda —
  `Pix_DadosAbertos/EstatisticasFraudesPix(Database='')`
  (12 coletas diretas em 13/12/2026 ~22h14–22h16 -03, dois
  hashes vivos), `SPI/PixLiquidadosAtual`,
  `SPI/PixDisponibilidadeSPI`, `SPI/PixInterrupcaoSPI`
  (coletas diretas na mesma janela). Payloads guardados
  nos `hidden_files/` da meta (`*_2026-12-13_round191*`).
- Banco Central do Brasil, dados abertos — "Estatísticas
  de suspeitas de fraudes no Pix (MED)" (página do
  recurso; dados publicados 30 dias após o fim do mês),
  via busca em 13/12/2026.
- Guias secundários de MED 2.0 (Americo Nunes;
  Creditômetro; Cristiano Emidio, atualizado 05/12/2026;
  Shipay, 02/12/2026; MeuFin, 13/12/2026), via busca em
  13/12/2026 — material já conhecido, sem facto novo.
- Log da ronda: `docs/research/2026-12-13-round-191.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (b) Valor mudou versus a última coleta
— e voltou a mudar dentro da própria ronda: o endpoint do
MED alterna entre duas versões da série (8/12 coletas na
versão pré-revisão, 4/12 na revista); (d) correcção da
leitura do §10.64 (reescrita única → dupla versão
simultânea) e protocolo de coleta revisto. A imobilidade
do SPI não é fato novo. Esta ronda PODE ser proposta para
um lote de upload nomeando estes fatos — sujeita ao upload
hold vigente do BankProof (lote local entrelaça material
excluído; nada proposto nem enviado agora).

## 10.68 Vigésima volta Drex (dez/2026): página oficial imóvel na décima quinta leitura; fonte nova nos docs (CEX Compare, 08/12/2026) traz os prazos de decisão do BCB na transição SPSAV — até 360 dias na fase 1 e 720 dias na fase 2 — e o Voto 108/2026-BCB

Vigésima volta da fila original (#3), atualizando a
ronda 182 (§10.65). **FATO NOVO: SIM** — (c) fonte
independente nova nos docs (CEX Compare, publicado e
verificado em 08/12/2026; lido integralmente em
13/12/2026) detalha regras e datas que os docs não
tinham sobre a transição SPSAV. Sujeita ao upload hold
do BankProof (lote local entrelaça material excluído);
nada foi enviado ao GitHub.

### 1. Página oficial do piloto Drex — décima quinta leitura idêntica (13/12/2026)

Re-leitura ao vivo de
`bcb.gov.br/estabilidadefinanceira/piloto-drex` em
13/12/2026, 22h45–22h47 -03, acordeões expandidos:
"Fase 1 (Encerrada)" e "Fase 2 (Encerrada)";
"Relatório do Piloto Drex fase 2 (em construção)" como
título, sem link; nenhuma ocorrência de 2025, 2026,
2027, "Fase 3", "lançamento", "gravame" ou "Etapa 2";
"Notas à imprensa" com 2 itens; "Notícias" com 4 itens.
Décima quinta leitura seguida sem alteração.
Re-verificação idêntica, por si só, não é fato novo. A
data estimada de 15/12/2026 para o relatório (§10.50)
segue sem confirmação oficial: a agenda da
CriptoNoticias BR lida por busca nesta ronda mantém o
cartão como "Data estimada · sem confirmação no
calendário oficial", agora a 2 dias da data.

### 2. Prazos e regras da transição que os docs não tinham

CEX Compare, "Autorização do Banco Central para
exchanges (SPSAV): lista do BCB e situação de cada
corretora" (publicado em 08/12/2026, dados verificados
em 08/12/2026; lido integralmente em 13/12/2026;
revisado por Jason Lee, segundo a própria página;
conteúdo com links de afiliado, declarado), cruzando a
lista oficial do BCB (atualização de 06/11/2026) com
dez exchanges:

- **Prazos de decisão**: o BCB tem **até 360 dias para
  decidir a fase 1 e até 720 dias para a fase 2** do
  processo de transição de quem já operava em
  02/02/2026 (fase 1: comprovação da atividade,
  controladores e capital mínimo, Res. BCB 519/2025).
  Ou seja, a fila de 118 em exame (§10.65) pode
  legalmente durar anos; "em exame" é um estado de
  longa duração, não um trânsito breve.
- **Proibição de operar com não autorizadas**: desde
  **06/11/2026**, instituições reguladas pelo BCB não
  podem operar com prestadoras de ativos virtuais não
  autorizadas (art. 91 da Res. BCB 520/2025, alterado);
  o **Voto 108/2026-BCB (22/09/2026)** adiou essa
  proibição de 30/10/2026 para 06/11/2026 justamente
  para publicar a lista oficial.
- **Res. BCB 521/2025** (câmbio): pagamentos
  internacionais, transferências para carteiras
  autocustodiadas com titular identificado e compra e
  venda de stablecoins tratadas como câmbio, com
  **limite de US$ 100 mil** quando a contraparte não é
  autorizada a operar câmbio.
- **Res. BCB 520/2025 na transição**: o resumo da fonte
  registra dever de **informar saldos de clientes,
  custódia e prova de reservas** já na transição —
  a prova de reservas nasce como reporte ao regulador,
  não como prova pública verificável (cf. §10.65).
- **Vínculo entidade↔exchange só pelo nome é
  insuficiente**: a fonte recusa afirmar que "BBrasil"
  e "BTGT Brasil" sejam Binance e Bitget (vínculo só
  na imprensa, sem fonte oficial), e marca Gate e
  Payward Brasil (controladora da Kraken) como vínculo
  pelo nome, não confirmado pela exchange; Crypto.com
  e Bitunix não constam da lista. Datas de migração
  citadas: Bybit restringiu serviços em reais a contas
  da Bybit Brasil desde 29/10/2026; Crypto.com encerrou
  a conta em reais em 25/10/2026. A contagem da fonte
  (120 pedidos, 119 em exame, 0 autorizadas até
  08/12/2026) é anterior ao arquivamento da Frontrade
  (§10.65) e não a atualiza.

Para o BankProof: com prazos de 360/720 dias, o estado
do processo de autorização (§10.65) é dado estrutural
de longo prazo do objeto de prova — uma prova de
reservas de emissor em transição precisa carregar fase,
prazo legal restante e o vínculo entidade↔marca com o
seu grau de confirmação, porque nome parecido não é
identidade verificada.

### 3. Não-novidades verificadas

- **Open BRL**: buscas de 13/12/2026 repetem o anúncio
  de 27/11/2026 (criptoView, fontes de 06/12/2026;
  OneSafe; ChainAIWire; stnews.live; tml.news,
  01/12/2026); nenhuma reserva, resgate, rede ou
  autorização nova. Nenhum anúncio novo da B3 ou do BCB
  sobre a Open BRL localizado.
- **3º Encontro do GTT da CVM (16/12/2026)**: Livecoins,
  Let's Money, Brasil Inovador (ANCORD), The Token
  Times, DropsTab e Jornal Bitcoin (11/12/2026) repetem
  a pauta já registrada. Ler o encontro depois de
  16/12.
- **Drex na imprensa**: CryptoGuardz (documentos
  conferidos em 11/12/2026), Silva Lopes Advogados
  (atualizado em 08/12/2026; lido integralmente —
  repete o registrado: 55 participantes e 13 casos de
  uso segundo a imprensa, gravames no 2º sem/2026 sem
  entrega, retomada esperada em 2027), Vault Capital e
  Cointelegraph repetem o conhecido. Nenhum anúncio
  oficial novo do BCB sobre o Drex localizado.
- **Fila SPSAV**: Vault Capital (coleta de 04/12/2026),
  BitNotícias (11/12/2026) e Bitcoin P2P (24/11/2026)
  repetem contagens já registradas; a lista primária
  das PSAV continua sem leitura direta nestas rondas.
- Sem afirmação de solvência sobre nenhuma instituição
  nomeada; dados sintéticos apenas no projeto.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Página oficial do piloto Drex | Fases 1 e 2 "Encerrada"; relatório da fase 2 "em construção" sem link; sem 2025/2026/2027/"Fase 3"/"lançamento"/"gravame"/"Etapa 2"; 2 notas à imprensa, 4 notícias | BCB, lida ao vivo em 13/12/2026 22h45–22h47 -03 (15ª leitura idêntica) |
| Prazos de decisão SPSAV | Até 360 dias (fase 1) e até 720 dias (fase 2) da transição de quem já operava em 02/02/2026 | CEX Compare (08/12/2026), lido em 13/12/2026 |
| Proibição art. 91 | Desde 06/11/2026 instituições do BCB não operam com PSAV não autorizadas; Voto 108/2026-BCB (22/09/2026) adiou de 30/10 para 06/11/2026 | CEX Compare (08/12/2026) |
| Res. BCB 521/2025 | Ativos virtuais como câmbio; limite de US$ 100 mil com contraparte não autorizada a operar câmbio | CEX Compare (08/12/2026) |

Não verificado: o estado atual da fila SPSAV na lista
primária (118+1+1 segue inferência consistente, não
leitura primária); o termo inicial exato dos trinta
dias no caso Frontrade; a data de 15/12/2026 para o
relatório da fase 2 (estimativa de terceiros, §10.50);
composição final da reserva, regra e custo de resgate,
destino dos juros e rede da Open BRL; autorização do
BCB/CVM. Os prazos de 360/720 dias e o Voto 108/2026
vêm de fonte secundária única nesta ronda — conferir no
texto das resoluções/voto quando acessível.

### Referências desta seção

- Banco Central do Brasil (2026), "Piloto Drex" —
  `https://www.bcb.gov.br/estabilidadefinanceira/piloto-drex`,
  lida ao vivo em 13/12/2026.
- CEX Compare (2026), "Autorização do Banco Central
  para exchanges (SPSAV): lista do BCB e situação de
  cada corretora" (publicado e verificado em
  08/12/2026) —
  `https://cex-compare.com/pt-BR/insights/autorizacao-bcb-exchanges/`,
  lido integralmente em 13/12/2026.
- Silva Lopes Advogados (2026), "Drex: o que é o real
  digital e em que fase está o projeto" (atualizado em
  08/12/2026) — `https://silvalopes.adv.br/drex-real-digital-o-que-e/`,
  lido integralmente em 13/12/2026; material conhecido.
- CriptoNoticias BR (2026), agenda — via busca, cartão
  de 15/12/2026 inalterado (§10.50).
- Livecoins, Let's Money, Brasil Inovador, The Token
  Times, DropsTab, Jornal Bitcoin (dez/2026), 3º
  Encontro do GTT — via busca, pauta já registrada.
- criptoView (fontes de 06/12/2026), OneSafe,
  ChainAIWire, stnews.live, tml.news (01/12/2026),
  Open BRL — via busca, material conhecido repetido.
- CryptoGuardz, Vault Capital, Cointelegraph, Drex;
  Vault Capital (04/12/2026), BitNotícias (11/12/2026),
  Bitcoin P2P (24/11/2026), fila SPSAV — via busca,
  material conhecido repetido.
- Log da ronda: `docs/research/2026-12-13-round-192.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (c) Fonte independente nova nos docs
(CEX Compare, 08/12/2026, lido integralmente) traz os
prazos de decisão da transição SPSAV (até 360 dias na
fase 1, até 720 dias na fase 2), a proibição do art. 91
da Res. BCB 520/2025 desde 06/11/2026 com o adiamento
pelo Voto 108/2026-BCB (22/09/2026), o limite de
US$ 100 mil da Res. BCB 521/2025 e o dever transitório
de informar saldos, custódia e prova de reservas. A
página oficial imóvel (15ª leitura) não é, por si, fato
novo. Esta ronda PODE ser proposta para um lote de
upload nomeando estes fatos — sujeita ao upload hold
vigente do BankProof (lote local entrelaça material
excluído; nada proposto nem enviado agora).

## 10.69 Vigésima primeira volta SGS (dez/2026): sem mês novo de agregados localizado; o estoque de passivos dormentes do SVR entra nos docs — R$ 6,3 bilhões a receber em out/2026, crescendo apesar dos resgates — e as estimativas fiscais do PL 6.155/2026 divergem outra vez

Vigésima primeira volta da fila original (#1), abrindo a
volta após a vigésima (#1–#10, rondas 190–199) e
atualizando a ronda 190 (§10.66). **FATO NOVO: SIM** —
(c) fontes independentes novas nos docs, verificadas por
excertos de busca em 14/12/2026 (leituras diretas de duas
páginas expiraram por timeout da ferramenta, sem status
HTTP da fonte; nada abaixo é afirmado como lido
integralmente): a divulgação do BCB de 08/12/2026 sobre o
Sistema de Valores a Receber (SVR) referente a out/2026,
ausente dos docs até aqui, e divergências novas entre
fontes sobre o PL 6.155/2026. Sujeita ao upload hold do
BankProof; nada foi enviado ao GitHub.

### 1. Agregados M1–M4 e K — sem re-coleta primária nesta ronda

Nenhuma busca desta ronda localizou agregados de
nov/2026 nem revisão dos de out/2026; novembro segue
esperado em 28/12/2026, às 03h30 (calendário do BCB lido
na ronda 180). A API SGS não foi re-coletada nesta ronda:
na ronda 190 ela estava indisponível (cinco timeouts, um
HTTP 502, portal "Application is not available") e os
valores vigentes nos docs seguem os da ronda 180
(out/2026: base restrita 438.019.276; M1 650.687.929;
M2 7.910.949.081; M3 14.266.116.876; M4 16.173.898.265
R$ mil; K 1,47). Isto é registado como lacuna de coleta,
não como ausência de mês novo verificada na fonte
primária — a re-coleta fica para a próxima volta SGS ou
para a divulgação de 28/12.

### 2. SVR: o estoque de passivos dormentes (material novo)

Segundo a divulgação do BCB de 08/12/2026, repercutida
pela Agência Brasil (Wellton Máximo, 08/12/2026, 17h59) e
por republicações contábeis de 10/12/2026 com números
idênticos: em out/2026 havia **R$ 6,3 bilhões** disponíveis
para resgate em bancos, administradoras de consórcios e
outras instituições financeiras — 23.628.631 pessoas
físicas com R$ 4,62 bilhões e 2.597.095 empresas com
R$ 1,68 bilhão. O saldo cresceu cerca de 4,5% sobre
set/2026 (R$ 6,03 bilhões), na sequência mai/2026
R$ 6,24 bi; jun R$ 5,12 bi; jul R$ 5,65 bi; ago R$ 5,80 bi;
set R$ 6,03 bi; out R$ 6,3 bi. Desde o início do sistema
foram identificados R$ 23,34 bilhões, dos quais
R$ 17,04 bilhões já devolvidos até out/2026; só em
outubro os resgates somaram aproximadamente R$ 295
milhões — ou seja, o estoque dormente **cresce apesar dos
resgates**, porque novas remessas das instituições superam
as devoluções. Uma fonte única e mais fraca (Alerta
Trabalhador, dez/2026, excerto) distribui os beneficiários
por faixa: 66,94% até R$ 10,00; 20,49% de R$ 10,01 a
R$ 100; 10,22% de R$ 100,01 a R$ 1.000; 2,36% acima de
R$ 1.000 — distribuição **não verificada** em fonte
primária nesta ronda. A mesma fonte menciona solicitação
automática via chave Pix CPF (conta Gov.br prata/ouro) e
devolução via Pix em até 12 dias úteis; também por
verificar na página oficial.

**Lição de desenho para o BankProof:** uma prova de
passivos que cubra só contas ativas subestima o passivo
real. O SVR é evidência pública e quantificada de uma
classe inteira de obrigações — saldos residuais de contas
encerradas, tarifas estornadas, sobras de consórcio, cotas
de cooperativas — que os titulares nem sabem que têm.
Três consequências: (i) o conjunto de passivos provado
precisa incluir contas dormentes/encerradas com saldo,
não só a carteira ativa; (ii) a cauda é longa e miúda
(maioria dos registros, se a distribuição se confirmar,
vale até R$ 10), logo a prova tem de ser barata por folha
e não pode excluir folhas pequenas por materialidade;
(iii) o estoque agregado publicado pelo regulador
(R$ 6,3 bi, com contagem de beneficiários) é um
**termómetro externo** contra o qual a soma das provas
individuais das instituições poderia ser conferida — se a
soma provada dos passivos dormentes divergir do estoque
do SVR, alguém está omitindo folhas. Nenhum dado de banco
real individual é afirmado aqui; são agregados do sistema.

### 3. PL 6.155/2026 — divergências novas, sem sanção localizada

Nenhuma busca desta ronda localizou sanção ou veto; o
estado segue "enviado à sanção em 11/12/2026", prazo de
15 dias úteis (Gerador DANFE, atualizado 13/12/2026,
excerto — fonte já nos docs, §10.63). Fontes novas nos
docs divergem entre si, e a divergência fica registada
sem resolução:

- **Estimativa fiscal 2027:** R$ 22 bilhões mantidos pelo
  governo mesmo após as mudanças do Senado (collector.com.tr,
  republicação de 11/12/2026, excerto) contra "pelo menos
  R$ 17,5 bilhões" de receitas extras (CliqueFatos,
  atualizado 11/12/2026, excerto) — somando-se aos
  ~R$ 18 bilhões e ~R$ 20 bilhões já registados (§10.66).
  Quatro números, nenhum primário lido.
- **Relator no Senado:** Renan Filho (MDB-AL) na maioria
  das fontes (TechnologyNews, dez/2026; collector.com.tr)
  contra Camilo Santana (PT-CE) numa fonte única
  (Simplificando a Informação, 11/12/2026, excerto), que
  também afirma que a Câmara **validou** as mudanças do
  Senado — o contrário do registo consolidado nos docs
  (rejeição das duas mudanças principais). Fonte única
  contra várias: registada como divergência, não adotada.
- **CSLL dos bancos:** 20% → 25% confirmado por fontes
  novas (ContaImpostos/Agência Câmara, 11/12/2026;
  SistemaKF, 11/12/2026), com vigência descrita como
  "a partir de abril de 2027" ou "quatro meses após a
  publicação" — as duas descrições só coincidem se a
  publicação for em dezembro de 2026, o mesmo relógio da
  Cide-Digital (§10.63).

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Agregados out/2026 | Sem re-coleta; valores da ronda 180 mantidos | Buscas de 14/12/2026; lacuna registada |
| SVR out/2026 | R$ 6,3 bi a receber; PF 23.628.631 / R$ 4,62 bi; PJ 2.597.095 / R$ 1,68 bi | BCB 08/12/2026 via Agência Brasil (excerto) |
| SVR evolução | mai 6,24; jun 5,12; jul 5,65; ago 5,80; set 6,03; out 6,3 (R$ bi) | Agência Brasil 08/12/2026 (excerto) |
| SVR acumulado | R$ 23,34 bi identificados; R$ 17,04 bi devolvidos; ~R$ 295 mi resgatados em out/2026 | BCB via republicações 10/12/2026 (excertos) |
| SVR por faixa | 66,94% até R$ 10 — fonte única fraca, não verificado | Alerta Trabalhador, dez/2026 (excerto) |
| PL 6.155 estimativa | R$ 22 bi mantidos vs. ≥R$ 17,5 bi (vs. 18/20 já registados) | collector.com.tr; CliqueFatos (excertos) |
| Sanção/veto | Nenhum localizado até 14/12/2026 ~02h43 -03 | Buscas desta ronda |

Não verificado: agregados de nov/2026 e re-coleta de
out/2026 na API; distribuição do SVR por faixa e
solicitação automática na página oficial do BCB; texto
primário do PL 6.155/2026 e Mensagem 68/2026; sanção/veto;
estimativa fiscal final.

### Referências desta seção

- Agência Brasil (Wellton Máximo, 2026), "Recursos
  esquecidos em bancos chegam a R$ 6,3 bi" (08/12/2026) —
  via excertos de republicações (ibandce.com.br;
  blogdocristianoalves.com.br), consultados em 14/12/2026.
- Asahi Contábil / Planix / Solução Contabil (2026),
  "Banco Central identifica R$ 6,3 bilhões em valores
  esquecidos em outubro" (10/12/2026) — excertos,
  números idênticos aos da Agência Brasil.
- Alerta Trabalhador (2026), "Valores a Receber Banco
  Central: R$ 6,3 Bilhões no Pix" (dez/2026) — excerto;
  distribuição por faixa de fonte única, não verificada.
- TechnologyNews (2026), "Semana que mudou o jogo
  digital" (dez/2026) — excerto; leitura direta expirou.
- ContaImpostos / Agência Câmara (2026), "Câmara conclui
  votação de projeto do ajuste fiscal" (11/12/2026) —
  excerto; leitura direta expirou.
- collector.com.tr (2026), "Câmara aprova PL fiscal e
  rejeita mudanças do Senado sobre bancos e big techs"
  (11/12/2026) — excerto.
- CliqueFatos (2026), "Texto vai à sanção de Lula com
  CSLL dos bancos subindo a 25%" (atualizado 11/12/2026) —
  excerto.
- Simplificando a Informação (2026), "Câmara aprova
  ajuste fiscal e texto vai à sanção de Lula" (11/12/2026)
  — excerto; diverge do registo consolidado.
- Gerador DANFE (2026), "CIDE-Digital: o que muda para
  quem vende online" (atualizado 13/12/2026) — excerto;
  fonte já registada em §10.63.
- Log da ronda: `docs/research/2026-12-14-round-200.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (c) Fontes independentes novas nos docs:
a divulgação do BCB de 08/12/2026 sobre o SVR (estoque
dormente de R$ 6,3 bi em out/2026, contagens de
beneficiários, acumulado identificado/devolvido) entra nos
docs pela primeira vez, com lição de desenho para a prova
de passivos; e divergências novas entre fontes sobre a
estimativa fiscal e a relatoria do PL 6.155/2026 ficam
registadas. A ausência de mês novo de agregados e de
sanção localizada não é, por si, fato novo. Esta ronda
PODE ser proposta para um lote de upload nomeando estes
fatos — sujeita ao upload hold vigente do BankProof (lote
local entrelaça material excluído; nada proposto nem
enviado agora).

## 10.70 Vigésima primeira volta MED/SPI (dez/2026): a dupla versão do MED persiste ~5h depois (7/12 pré-revisão, 5/12 revista); fonte secundária nova nos docs (PayTribune, 06/12/2026) preserva uma terceira fotografia de out/2026, diferente das duas vivas; SPI imóvel

Coleta direta em 14/12/2026 (~03h14 -03) dos quatro
payloads do BCB, comparada com a ronda 191
(13/12/2026 ~22h14 -03), seguindo o protocolo revisto
no §10.67 (amostrar repetidamente e registar o conjunto
de hashes vivos).

### 1. Dupla versão do MED persiste (re-verificação)

Doze coletas de `EstatisticasFraudesPix(Database='')`
em ~50 segundos (03h14m06–03h14m56 -03,
`Cache-Control: no-cache`, `X-Cache: CONFIG_NOCACHE`)
alternaram entre os mesmos dois hashes do §10.67:
**7 devolveram a versão pré-revisão**
(`2c3953ad…61386`) e **5 a versão revista**
(`4469b47f…2836e`), ambas com 62.574 bytes e 58 meses
(jan/2022–out/2026, sem nov/2026). Nenhuma terceira
versão viva foi observada nesta amostragem. A
persistência, ~5 horas depois da descoberta, é
re-verificação com valores idênticos — por si só não é
fato novo pelo gate — mas fecha a hipótese de uma
janela transitória de propagação de minutos: a
dessincronização dura pelo menos horas.

### 2. Terceira fotografia de out/2026 em fonte secundária (fato novo)

Busca secundária trouxe fonte nova nos docs:
PayTribune (2026), "Payments in Brazil: systems,
volumes, fees and regulators", publicado 06/12/2026
(paytribune.com; excerto de busca lido em 14/12/2026 —
a leitura direta da página expirou por timeout,
registado como lacuna). O guia cita, atribuindo aos
dados abertos do BCB: out/2026 com 4.072.790 Pix
contestados, 350.165 contestações aceitas somando
R$ 775,7 milhões e 11,38% do valor contestado
devolvido; e set/2026 com 89.942 usuários e 91.716
chaves com marcações de fraude. **Nenhum desses
valores coincide com qualquer das duas versões vivas**:
out/2026 hoje é 4.072.650 contestados / 350.141
aceitas (pré-revisão) ou 4.072.635 / 350.133
(revista); set/2026 é 87.200 usuários / 88.512 chaves
(pré-revisão) ou 87.191 / 88.503 (revista). O valor
4.072.790 coincide com o registado na ronda 51
(09/12/2026) como valor anterior a uma revisão de −3.
Ou seja: uma publicação secundária datada preserva uma
**terceira fotografia** da mesma série oficial,
anterior às duas vivas — evidência independente de que
a série histórica do MED já teve pelo menos três
estados publicados para os mesmos meses, sem nota de
revisão localizada. Para o BankProof, reforça o
§10.67: quem cita "o número oficial" sem hash e data
de ancoragem cita um alvo móvel; citações secundárias
datadas funcionam, sem querer, como testemunhas de
versões desaparecidas.

### 3. SPI imóvel

Os três payloads do SPI seguem byte a byte idênticos
aos da ronda 191: série diária com 2.231 dias, último
12/12/2026 (265.944.638 Pix; R$ 41.790.361,41 mil;
média R$ 157,14), SHA-256 `cea2b6f5…294a3` — o dia
13/12 ainda não publicado às ~03h14 -03 de 14/12;
disponibilidade 69 meses, out/2026 em 99,99176%,
SHA-256 `12793fe2…238ef`; interrupções só o evento de
22/08/2026 (10m55s), SHA-256 `11a78425…3d91`. Nenhum
release novo do BCB sobre MED/SPI foi localizado na
busca desta ronda; os demais resultados repetem
material já nos docs (MED, agenda de segurança 2027,
indicador de fraude).

### Referências desta seção

- Banco Central do Brasil (2026), API Olinda —
  `Pix_DadosAbertos/EstatisticasFraudesPix(Database='')`
  (12 coletas diretas em 14/12/2026 ~03h14 -03, dois
  hashes vivos), `SPI/PixLiquidadosAtual`,
  `SPI/PixDisponibilidadeSPI`, `SPI/PixInterrupcaoSPI`
  (coletas diretas na mesma janela). Payloads guardados
  nos `hidden_files/` da meta (`*_2026-12-14_round201*`).
- PayTribune (2026), "Payments in Brazil: systems,
  volumes, fees and regulators", 06/12/2026,
  paytribune.com — excerto de busca lido em 14/12/2026;
  leitura direta expirou (timeout), valores citados
  como excerto, não como página verificada.
- Log da ronda: `docs/research/2026-12-14-round-201.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (c) Fonte independente nova nos docs
(PayTribune, 06/12/2026) preserva valores de
out/set/2026 diferentes das duas versões vivas do
endpoint do MED — terceira fotografia da série,
contestando a ideia de um passado oficial único. A
persistência da dupla versão e a imobilidade do SPI
são re-verificações, não fatos novos por si sós. Esta
ronda PODE ser proposta para um lote de upload
nomeando estes fatos — sujeita ao upload hold vigente
do BankProof (lote local entrelaça material excluído;
nada proposto nem enviado agora).

## 10.71 Vigésima primeira volta Drex (dez/2026): página oficial imóvel na décima sexta leitura; a base normativa dos prazos SPSAV entra nos docs — Res. BCB 548/549 fixaram 1.080 dias (360+720), a Res. BCB 594/2026 manteve a autorização inicial e ampliou atos societários para 540 dias, e a Res. BCB 589/2026 reescreveu o art. 91 removendo a exceção de quem está em processo

Vigésima primeira volta da fila original (#3),
atualizando a ronda 192 (§10.68). **FATO NOVO: SIM** —
(c) fontes independentes novas nos docs, lidas
diretamente (Buckingham Capital Consulting, publicado
em 30/10/2026 e revisto em 07/11/2026; Blue Consult,
publicado em 17/11/2026 e atualizado em 01/12/2026;
VASP Tracker, 31/10/2026; SpendNode, 30/11/2026), e
(e) fechamento parcial do item aberto da ronda 192
("confirmar os prazos de 360/720 dias e o Voto
108/2026-BCB nos textos primários"): os prazos ganham
base normativa nomeada e mecânica de relógio, e o
art. 91 ganha a norma que o reescreveu. Os textos
primários das resoluções continuam sem leitura direta
nestas rondas — o que entra é a convergência de fontes
secundárias independentes, registada como tal.
Sujeita ao upload hold do BankProof (lote local
entrelaça material excluído); nada foi enviado ao
GitHub.

### 1. Página oficial do piloto Drex — décima sexta leitura idêntica (14/12/2026)

Re-leitura ao vivo de
`bcb.gov.br/estabilidadefinanceira/piloto-drex` em
14/12/2026, 04h02–04h03 -03, com os seis acordeões
expandidos: "Fase 2 (Encerrada)" e "Fase 1
(Encerrada)"; "Relatório do Piloto Drex fase 2 (em
construção)" como título, sem link; nenhuma ocorrência
de 2025, 2026, 2027, "Fase 3", "lançamento",
"gravame"/"gravames" ou "Etapa 2"; "Notas à imprensa"
com 2 itens; "Notícias" com 4 itens. Décima sexta
leitura seguida sem alteração. Re-verificação
idêntica, por si só, não é fato novo. A data estimada
de 15/12/2026 para o relatório (§10.50) segue sem
confirmação oficial: a agenda da CriptoNoticias BR
lida por busca nesta ronda mantém o cartão como "Data
estimada · sem confirmação no calendário oficial",
agora a 1 dia da data.

### 2. A base normativa dos prazos de decisão (360/720/1.080 dias)

A ronda 192 registou os prazos a partir de fonte
secundária única (CEX Compare) e deixou a confirmação
primária em aberto. Três fontes novas nos docs,
independentes entre si, convergem e nomeiam as normas:

- **Quem fixou o quê.** Os prazos máximos de decisão
  estão nas Resoluções BCB 317/2023 (Quadro I, atos de
  liberação de risco III) e 108/2021 (Anexos I e II),
  na redação das Resoluções BCB 548 e 594/2026
  (Buckingham Capital Consulting, 30/10/2026, revisto
  em 07/11/2026, lido diretamente). A autorização
  inicial de quem já operava soma **até 1.080 dias —
  360 na fase 1 e 720 na fase 2**; a de quem não
  operava, **até 720 dias** (Buckingham; Blue Consult,
  atualizado em 01/12/2026, lido diretamente; Vault
  Capital, guia com normas até 04/12/2026, via busca).
- **Res. BCB 594/2026 (30/09/2026, publicada e em
  vigor em 02/10/2026)** deu nova redação ao Quadro I
  da Res. 317 e aos Anexos I e II da Res. 108, mas
  **manteve** os prazos da autorização inicial fixados
  pelas Res. 548 e 549/2026 (1.080/720 dias) e
  **ampliou de 360 para 540 dias** (+50%) os pedidos
  societários das SPSAV: mudança de modalidade,
  transferência ou alteração de controle, fusão, cisão
  ou incorporação, alteração de objeto social e
  autorização para operar câmbio (Mazzucco & Mello,
  comunicação sobre a Res. 594, via excerto de busca
  lido em 14/12/2026 — página não lida integralmente;
  CriptoNoticias, 02/10/2026, via busca, concordante).
  Pelo art. 3º, os prazos novos valem só para pedidos
  protocolados a partir de 02/10/2026 — ou seja, quase
  toda a fila da transição (protocolo até 30/10/2026)
  já nasceu sob a tabela nova para atos societários,
  mas a autorização inicial não mudou.
- **A mecânica do relógio (Res. BCB 108/2021, art. 2º)**:
  o prazo de análise só começa quando todos os
  elementos estão apresentados; completa a instrução,
  o BC informa o prazo ao interessado; depois, o prazo
  pode ser suspenso **uma única vez** para
  complementação (§ 3º) e de novo apenas se surgir
  fato novo (§ 4º). Faltando elementos, o BC
  "formalizará exigência, concedendo prazo para o
  envio" (§ 1º) — o prazo da exigência não é fixo em
  norma, é o que o ofício marcar (Blue Consult). A
  exigência chega pelo BC Correio e a leitura vale na
  abertura ou no **sexto dia** após a emissão, o que
  vier primeiro (art. 7º, § 1º): o relógio corre mesmo
  sem ninguém abrir a caixa de entrada.
- **O rito das fases (IN BCB 704/2026)**: fase 1
  instruída até 30/10/2026 (art. 9º — declarações de
  controladores, demonstrações auditadas dos três
  últimos exercícios, autorizações de acesso a dados);
  fase 2 em **até 60 dias da manifestação favorável
  sobre a fase 1, prorrogáveis por até 60 dias** a
  pedido justificado (art. 10 e § 1º — capacidade
  econômico-financeira, origem dos recursos, sumário
  do plano de negócios, administradores; relatório de
  asseguração razoável incluído pela IN BCB 739/2026).
  A manifestação sobre a fase 1 encerra o período de
  adequação: depois dela, a prestadora observa
  plenamente a lei e as normas "ainda que não tenha
  havido decisão final" (Res. BCB 520/2025, art. 88,
  §§ 1º e 3º; Blue Consult; VASP Tracker).

Para o BankProof: "em exame" não é um estado com data
de saída — é um relógio que nem sequer começa antes
da instrução completa, que pode suspender, e cuja
leitura de notificações é presumida ao sexto dia. Uma
prova que carregue o estado de autorização de um
emissor precisa de distinguir, no mínimo: protocolado
/ instrução completa (relógio correndo) / suspenso
por exigência / fase 1 decidida (adequação encerrada,
cumprimento pleno sem decisão final) / autorizado —
porque cada estado tem obrigações diferentes, e o
rótulo público único ("em exame") apaga todas elas.

### 3. O art. 91 reescrito: a Res. BCB 589/2026 e o desaparecimento da exceção

A ronda 192 registou a proibição desde 06/11/2026 e o
adiamento pelo Voto 108/2026-BCB. O que faltava era a
norma operante e o que ela mudou no texto:

- A proibição vigente é a do art. 91 da Res. BCB
  520/2025 **na redação da Res. BCB 589, de
  23/09/2026** (VASP Tracker, 31/10/2026, lido
  diretamente; CriptoMedios, via busca: assinada em
  23/09, publicada no DOU dias depois, nova redação
  com efeito desde 01/10/2026 e a vedação a partir de
  06/11/2026). Instituições financeiras, de pagamento
  e demais autorizadas pelo BCB não podem realizar ou
  viabilizar operações de ativos virtuais cuja
  contraparte seja prestadora **não autorizada a
  funcionar no país**, ressalvadas as formas
  expressamente admitidas pela própria resolução. O
  alcance inclui negociação, intermediação e custódia,
  operações de câmbio, abertura e manutenção de contas
  de pagamento e transações usadas para viabilizar
  essas operações.
- **A mudança decisiva**: a redação original do
  art. 91 vedava a partir de 30/10/2026 e excluía as
  prestadoras autorizadas **"ou em processo de
  autorização"**; a redação nova **não menciona mais
  quem está em processo** (VASP Tracker). O Voto
  108/2026 justificou a semana extra (30/10 →
  06/11/2026) para sistematizar e publicar a lista
  oficial das instituições em transição — mas, nas
  palavras da fonte, **nem a resolução nem o voto
  dizem como as instituições devem tratar as empresas
  da lista**. A nota do BCB de 09/11/2026 (§10.62)
  afirma que as listadas podem operar porque pediram
  autorização; o texto da vedação, lido ao pé da
  letra, só admite contrapartes autorizadas. As duas
  afirmações coexistem sem norma que as reconcilie
  localizada até esta ronda.
- **Reporte de reservas com data para mudar**: desde
  o protocolo até a conclusão da fase 1, a sociedade
  envia ao BCB informações de clientes, saldos,
  custódia e **provas de reservas** (Res. 520,
  art. 88, III; Blue Consult; Buckingham). A
  Res. BCB 589 **reformulou esses deveres de reporte
  a partir de 01/01/2027** e estendeu-os a bancos e
  corretoras que prestam serviços de ativos virtuais
  (Buckingham). Ou seja: a prova de reservas como
  reporte ao regulador (§10.68) tem uma segunda
  versão normativa marcada para daqui a 18 dias, cujo
  conteúdo ainda não entrou nestes docs.

Para o BankProof: o estado "em exame na lista de
transição" é juridicamente ambíguo de propósito ou
por omissão — opera por nota interpretativa, não por
exceção textual. Um objeto de prova pública não pode
herdar essa ambiguidade: precisa de declarar a base
do estado que afirma (autorização, lista de transição
com data, nota do regulador) do mesmo modo que
declara a data do saldo. E o reporte de 01/01/2027 é
o próximo marco verificável do desenho oficial de
prova de reservas no Brasil.

### 4. Open BRL: a reserva ganha nome (LFT) e custódia, sem regra nova

SpendNode (30/11/2026, lido diretamente), citando
Broadcast Notícias via Investalk do Banco do Brasil:
o lastro da Open BRL seria **principalmente títulos
públicos federais de curto prazo indexados à Selic
(LFTs)**, com uma alocação em caixa para subscrições
e resgates fora do horário comercial; os títulos
ficariam **em custódia na B3**; o percentual de caixa
não estava decidido e pode variar. A mesma fonte
regista discussão com o BCB sobre uso em liquidação e
garantia nos mercados tradicionais, **sem autorização
concedida** para essa extensão. É detalhe novo nos
docs (LFT e custódia nomeadas), mas continua a ser
intenção reportada de novembro, não regra publicada:
composição final, regra e custo de resgate, destino
dos juros, rede e autorização seguem em aberto
(§10.68). Buscas desta ronda repetem o anúncio de
27/11/2026 sem acréscimo (Alphaday, atualizado em
13/12/2026, via busca; CriptoMedios; criptoView).

### 5. Não-novidades verificadas

- **Drex na imprensa**: CryptoGuardz (documentos
  conferidos em 11/12/2026), Silva Lopes Advogados
  (atualizado em 08/12/2026), Vault Capital e
  Cointelegraph repetem o conhecido. Nenhum anúncio
  oficial novo do BCB sobre o Drex localizado.
- **3º Encontro do GTT da CVM (16/12/2026)**: Let's
  Money, Brasil Inovador (ANCORD), The Token Times e
  Xpectrus (10/12/2026) repetem a pauta já registrada
  (Piloto DLT às 9h40, ações tokenizadas às 11h40,
  programa da CVM de 09/12/2026). Ler o encontro
  depois de 16/12.
- **Fila SPSAV**: nenhuma contagem nova localizada;
  118 em exame + 1 arquivada (Frontrade) + 1
  indeferida (Higherway) segue a inferência
  consistente da §10.65, sem leitura direta da lista
  primária.
- Sem afirmação de solvência sobre nenhuma instituição
  nomeada; dados sintéticos apenas no projeto.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Página oficial do piloto Drex | Fases 1 e 2 "Encerrada"; relatório da fase 2 "em construção" sem link; sem 2025/2026/2027/"Fase 3"/"lançamento"/"gravame"/"Etapa 2"; 2 notas à imprensa, 4 notícias | BCB, lida ao vivo em 14/12/2026 04h02–04h03 -03 (16ª leitura idêntica) |
| Prazos de decisão SPSAV | Até 1.080 dias (360 fase 1 + 720 fase 2) para quem já operava; até 720 dias para nova; base Res. BCB 317/108 na redação das Res. 548/594 | Buckingham (30/10/2026, rev. 07/11/2026) e Blue Consult (atual. 01/12/2026), lidos diretamente |
| Res. BCB 594/2026 | 30/09/2026, em vigor 02/10/2026; mantém autorização inicial; atos societários e câmbio 360 → 540 dias; art. 3º: só pedidos a partir de 02/10/2026 | Mazzucco & Mello (excerto de busca); CriptoNoticias 02/10/2026 (busca) |
| Relógio e exigência | Prazo começa com instrução completa; suspensão uma vez + fato novo; leitura no BC Correio presumida ao 6º dia | Blue Consult (Res. BCB 108/2021, art. 2º e art. 7º), lido diretamente |
| Fase 2 do pedido | Até 60 dias da manifestação favorável na fase 1, prorrogáveis por 60 | Blue Consult (IN BCB 704/2026, art. 10), lido diretamente |
| Art. 91 vigente | Redação da Res. BCB 589/2026 (23/09/2026); vedação desde 06/11/2026; exceção "em processo de autorização" removida; tratamento das listadas não dito na norma nem no voto | VASP Tracker (31/10/2026), lido diretamente |
| Reporte de reservas | Saldos, custódia e provas de reservas ao BCB desde o protocolo até o fim da fase 1 (Res. 520, art. 88, III); deveres reformulados pela Res. 589 a partir de 01/01/2027, estendidos a bancos/corretoras | Blue Consult; Buckingham, lidos diretamente |
| Reserva da Open BRL | Principalmente LFTs (curto prazo, Selic) + caixa para resgate fora de hora; títulos em custódia na B3; % de caixa indeciso | SpendNode (30/11/2026, citando Broadcast), lido diretamente |

Não verificado: os textos primários das Res. BCB
548/549/589/594/2026 e do Voto 108/2026-BCB (a
convergência é de fontes secundárias independentes);
o conteúdo dos deveres de reporte que a Res. 589
faz vigorar em 01/01/2027; o estado atual da fila
SPSAV na lista primária; a data de 15/12/2026 para o
relatório da fase 2 (estimativa de terceiros, §10.50);
composição final da reserva, regra e custo de
resgate, destino dos juros e rede da Open BRL.

### Referências desta seção

- Banco Central do Brasil (2026), "Piloto Drex" —
  `https://www.bcb.gov.br/estabilidadefinanceira/piloto-drex`,
  lida ao vivo em 14/12/2026.
- Buckingham Capital Consulting (2026), "Brazil
  Crypto Licence 2026: BCB VASP Authorisation"
  (publicado em 30/10/2026, revisto em 07/11/2026) —
  `https://www.buckinghamcapitalconsulting.com/post/brazil-crypto-licence-2026`,
  lido diretamente em 14/12/2026.
- Blue Consult (2026), "Ofício de exigência do BC e a
  fase 2 do pedido de PSAV" (publicado em 17/11/2026,
  atualizado em 01/12/2026) —
  `https://blueconsult.com.br/oficio-exigencia-banco-central-fase-2-psav/`,
  lido diretamente em 14/12/2026.
- VASP Tracker (2026), "Brazil's Crypto Authorisation
  Deadline Passes Without Extension" (31/10/2026) —
  `https://vasptracker.com/en/news/2026-10-31-brazil-crypto-authorisation-deadline-passes-without-extension/`,
  lido diretamente em 14/12/2026.
- SpendNode (2026), "B3 and Six Financial Firms Plan
  Real Stablecoin for 24/7 Settlement" (30/11/2026) —
  `https://www.spendnode.io/blog/b3-and-six-financial-firms-plan-real-stablecoin-for-24-7-settlement/`,
  lido diretamente em 14/12/2026.
- Mazzucco & Mello (2026), "Resolução BCB nº 594
  Revisa Prazos de Análise do Banco Central e Amplia
  para 540 dias os de Operações Societárias de
  Prestadoras de Serviços de Ativos Virtuais" —
  `https://br-mm.com/resolucao-bcb-no-594/`, excerto
  de busca lido em 14/12/2026 (página não lida
  integralmente).
- CriptoNoticias (02/10/2026), Res. BCB 594; Vault
  Capital (normas até 04/12/2026), prazos; CriptoMedios,
  Res. BCB 589 e Open BRL; Alphaday (atualizado em
  13/12/2026), Open BRL — via busca, concordantes ou
  material conhecido repetido.
- CryptoGuardz (conferido em 11/12/2026), Silva Lopes
  Advogados (08/12/2026), Vault Capital, Cointelegraph,
  Drex; Let's Money, Brasil Inovador, The Token Times,
  Xpectrus (10/12/2026), 3º Encontro do GTT; CriptoNoticias
  BR, agenda (cartão de 15/12/2026 inalterado) — via
  busca, material conhecido repetido.
- Log da ronda: `docs/research/2026-12-14-round-202.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (c) Fontes independentes novas nos
docs, lidas diretamente (Buckingham, 30/10/2026;
Blue Consult, atualizado em 01/12/2026; VASP Tracker,
31/10/2026; SpendNode, 30/11/2026), e (e) fechamento
parcial do item aberto da ronda 192: os prazos de
360/720 dias ganham base normativa (Res. BCB 317/108
na redação das Res. 548/594; total de 1.080 dias; nova
SPSAV 720 dias), a Res. BCB 594/2026 (30/09/2026)
mantém a autorização inicial e amplia atos
societários/câmbio para 540 dias só para pedidos a
partir de 02/10/2026, o relógio da Res. 108 só corre
com instrução completa e suspende uma vez (+ fato
novo) com leitura presumida ao sexto dia, a fase 2 é
instruída em 60+60 dias (IN BCB 704, art. 10), o
art. 91 vigente é a redação da Res. BCB 589/2026
(23/09/2026) sem a exceção de quem está em processo
de autorização — e nem a norma nem o Voto 108/2026
dizem como tratar as empresas da lista de transição
—, o reporte de saldos/custódia/provas de reservas
(Res. 520, art. 88, III) é reformulado pela Res. 589
a partir de 01/01/2027, e a reserva da Open BRL ganha
nome e custódia (LFTs + caixa, títulos na B3, % de
caixa indeciso). A página oficial imóvel (16ª
leitura) não é, por si, fato novo. Esta ronda PODE
ser proposta para um lote de upload nomeando estes
fatos — sujeita ao upload hold vigente do BankProof
(lote local entrelaça material excluído; nada
proposto nem enviado agora).

## 10.72 Vigésima segunda volta SGS (dez/2026): sem mês novo de agregados localizado; fonte secundária nova confirma os agregados de out/2026 arredondados e outra detalha a decomposição fiscal do PL 6.155/2026 (R$ 18 bi em 2027, R$ 76,2 bi até 2030)

Vigésima segunda volta da fila original (#1), abrindo a
volta após a vigésima primeira (#1–#10, rondas 200–209) e
atualizando a ronda 200 (§10.69). **FATO NOVO: SIM** —
(c) fontes independentes novas nos docs, lidas diretamente
em 14/12/2026: Aposente aos 40 (página atualizada há
3 dias segundo o índice de busca; URL datada de jan/2026,
conteúdo com dados de out/2026) e CG em Foco (matéria
sobre a conclusão da votação em 11/12/2026). Sujeita ao
upload hold do BankProof; nada foi enviado ao GitHub.

### 1. Agregados M1–M4 e K — confirmação secundária, sem mês novo

Nenhuma busca desta ronda localizou agregados de
nov/2026 nem revisão dos de out/2026; novembro segue
esperado em 28/12/2026, às 03h30 (calendário do BCB lido
na ronda 180). A API SGS não foi re-coletada nesta ronda
(lacuna registada, como na ronda 200; valores vigentes
nos docs seguem os da ronda 180: base restrita
438.019.276; M1 650.687.929; M2 7.910.949.081;
M3 14.266.116.876; M4 16.173.898.265 R$ mil; K 1,47).

A fonte nova Aposente aos 40, "Quanto Dinheiro Existe no
Mundo? Valores em Dólar e Real" (aposenteaos40.org, lida
diretamente em 14/12/2026), atribui às estatísticas
monetárias oficiais do BCB de out/2026: base monetária
R$ 438 bilhões; M1 R$ 650,7 bilhões; M2 R$ 7,9 trilhões
(poupança R$ 1,0 tri); M3 R$ 14,3 trilhões (cotas de
fundos R$ 6,0 tri); M4 R$ 16,2 trilhões (títulos públicos
federais com o público R$ 1,9 tri). Os valores arredondados
coincidem com a coleta primária da ronda 180 — confirmação
independente (critério c), não valor novo. Os componentes
arredondados (poupança, fundos, títulos) entram como
ordem de grandeza secundária, não verificados na fonte
primária nesta ronda. As estimativas globais da mesma
página (broad money mundial ~US$ 144 tri etc.) não são
adotadas: sem metodologia primária citada por agregado.

Lição mantida: a razão M4/base (~37×) e M1/base (K 1,47)
mostram que a maior parte do "dinheiro amplo" é passivo
do sistema financeiro e títulos públicos em poder do
público — exatamente o perímetro que uma prova de
passivos precisa declarar (quais agregados cobre, quais
não), sob pena de provar M1 e anunciar M4.

### 2. PL 6.155/2026 — decomposição fiscal nova, sem sanção localizada

Nenhuma busca desta ronda localizou sanção ou veto; o
estado segue "enviado à sanção em 11/12/2026", prazo de
15 dias úteis até 04/01/2027 (já registado). A fonte nova
CG em Foco, "Câmara conclui votação da Cide-Digital;
texto vai à sanção" (cgemfoco.com.br, lida diretamente em
14/12/2026), decompõe a estimativa do governo de forma
ausente dos docs: **R$ 18 bilhões em 2027 e R$ 76,2
bilhões acumulados até 2030**; só a alta da CSLL dos
bancos (20%→25%) renderia R$ 5 bilhões em 2027; o IR de
5% sobre rendimentos de FII/Fiagro, R$ 4 bilhões; a
retenção do Sistema S (3,5%→7%), R$ 1,5 bilhão em 2027.
O total de R$ 18 bi coincide com uma das estimativas já
registadas e diverge dos R$ 22 bi / ≥R$ 17,5 bi da ronda
200 — divergência mantida sem resolução. A mesma fonte
regista: conversão de perdas (DTA) restrita, no texto do
Senado, aos empréstimos rurais, com aproveitamento
escalonado 2027–2040; Imposto Seletivo com efeitos a
partir de 02/02/2027 e 0,5% sobre concursos de
prognósticos; e a PEC 26/2026 (corte de despesas) já
aprovada em primeiro turno na Câmara, aguardando o
segundo turno e destaques — estado não registado nos
docs até aqui (a PEC só constava como origem, §10.57).

### 3. SVR — sem divulgação nova localizada

As buscas desta ronda só devolveram a divulgação de
out/2026 (BCB 08/12/2026, §10.69) e republicações dela
(ex.: O Especialista/Safra, excerto, com os mesmos
R$ 6,3 bi / R$ 23,34 bi / R$ 17,04 bi) e a de set/2026
(R$ 6,03 bi, divulgada 10/11/2026). Nenhum estoque de
nov/2026 localizado — ausência de busca, não ausência
verificada na página primária.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (c) Fontes independentes novas nos
docs, lidas diretamente (Aposente aos 40, confirmando os
agregados de out/2026 arredondados e seus componentes;
CG em Foco, decompondo a estimativa fiscal do
PL 6.155/2026 e registando o primeiro turno da
PEC 26/2026 na Câmara). Sem mês novo de agregados, sem
sanção/veto e sem SVR novo localizados — isso, sozinho,
não seria fato novo. Esta ronda PODE ser proposta para
um lote de upload nomeando estes fatos — sujeita ao
upload hold vigente do BankProof (lote local entrelaça
material excluído; nada proposto nem enviado agora).

## 10.73 Vigésima segunda volta MED/SPI (dez/2026): surge uma terceira versão viva da série do MED (hash `83157d70…b6625`, 8/12 coletas) ao lado da revista (4/12), sem a pré-revisão na amostragem; o SPI publica 13/12 e revê 12/12 em alta

Coleta direta em 14/12/2026 (~08h14–08h16 -03) dos
quatro payloads do BCB, comparada com a ronda 201
(14/12/2026 ~03h14 -03), seguindo o protocolo do
§10.67 (amostrar repetidamente e registar o conjunto
de hashes vivos).

### 1. Terceira versão viva do MED (fato novo)

Doze coletas de `EstatisticasFraudesPix(Database='')`
em ~63 segundos (08h14m58–08h16m01 -03,
`Cache-Control: no-cache`, `X-Cache: CONFIG_NOCACHE`)
alternaram entre dois hashes, mas **não os mesmos do
§10.70**: **8 devolveram um hash novo nos docs,
`83157d70516f…91b6625`**, e **4 a versão revista
`4469b47f…2836e`**; a versão pré-revisão
`2c3953ad…61386`, dominante nas rondas 191 e 201, não
apareceu nesta amostragem. Todas com 62.574 bytes e
58 meses (jan/2022–out/2026, sem nov/2026).

A versão nova difere da revista em apenas **12 campos
em 5 meses** (mar, jul, ago, set e out/2026), todos
pequenas reduções de contagens: out/2026 passa de
4.072.635 para **4.072.634 Pix contestados**
(rejeitadas 3.722.502 → 3.722.501; aceitas imóveis em
350.133); set/2026 de 3.746.703 para 3.746.702;
ago/2026 de 3.177.230 para 3.177.228; jul/2026 de
3.128.705 para 3.128.704 (usuários marcados 85.815 →
85.814, chaves 86.942 → 86.941); mar/2026 de
2.925.075 para 2.925.074. Face à pré-revisão, a versão
nova acumula as revisões em baixa já registadas e
acrescenta estas. Ou seja, em ~29 horas o endpoint
serviu pelo menos **três versões vivas** da mesma
série histórica, sem nota de revisão localizada — e a
amostragem de 12 coletas não prova que a pré-revisão
desapareceu, só que não foi servida nesta janela.
Para o BankProof, é a demonstração empírica continuada
do §10.67: sem snapshot ancorado por hash e instante,
"o número oficial" do MED não é um valor, é uma
distribuição de versões.

### 2. SPI: dia novo e revisão do dia anterior (fato novo)

A série diária avançou: **13/12/2026 publicado** com
199.100.898 Pix (canal primário 198.488.783, secundário
612.115), total R$ 25.131.719,63 mil, média R$ 126,23;
série com 2.232 dias, SHA-256 `6f124a89…4644fa6`. E
**12/12/2026 foi revisto em alta**: 265.944.638 →
265.983.356 Pix (+38.718, todo no canal primário),
total R$ 41.790.361,41 mil → R$ 41.800.755,20 mil,
média R$ 157,14 → R$ 157,16 — o padrão já registado de
o dia mais recente subir quando o seguinte entra.
Disponibilidade (69 meses, out/2026 em 99,99176%,
SHA-256 `12793fe2…238ef`) e interrupções (só
22/08/2026, 10m55s, SHA-256 `11a78425…3d91`) seguem
byte a byte idênticas às da ronda 201.

### 3. Busca secundária

A busca desta ronda não trouxe release novo do BCB
sobre MED/SPI; os resultados repetem material já nos
docs (prazos do MED/MED 2.0, agregados jan–out/2026
já registados, ex.: aktium.com.br, consultado
11/12/2026, cujos agregados conferem com a versão
nova da série: jan–out/2026 soma 31.664.778
contestados e 2.876.323 aceitas).

### Referências desta seção

- Banco Central do Brasil (2026), API Olinda —
  `Pix_DadosAbertos/EstatisticasFraudesPix(Database='')`
  (12 coletas diretas em 14/12/2026 ~08h14 -03, dois
  hashes vivos, um novo nos docs),
  `SPI/PixLiquidadosAtual`, `SPI/PixDisponibilidadeSPI`,
  `SPI/PixInterrupcaoSPI` (coletas diretas na mesma
  janela). Payloads guardados nos `hidden_files/` da
  meta (`*_2026-12-14_round211*`).
- Log da ronda: `docs/research/2026-12-14-round-211.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (a/b) Terceira versão viva da série
do MED servida pelo endpoint (hash novo, valores
alterados em 5 meses face à versão revista) e, no SPI,
publicação de 13/12/2026 com revisão em alta de
12/12/2026. Disponibilidade e interrupções imóveis são
re-verificação, não fato novo. Esta ronda PODE ser
proposta para um lote de upload nomeando estes fatos —
sujeita ao upload hold vigente do BankProof (lote local
entrelaça material excluído; nada proposto nem enviado
agora).

## 10.74 Vigésima segunda volta Drex (dez/2026): página oficial imóvel na décima sétima leitura; o conteúdo do reporte de 2027 entra nos docs — IN BCB 713/2026 (documentos 5711 diário e 5710 mensal de provas de reservas), arts. 90-A/90-B, a virada de 31/12/2026–08/01/2027 sem regra de transição localizada e o reporte cambial C212

Ronda 212 (14/12/2026, ~08h44 -03), vigésima segunda
volta da fila, item #3 (atualiza a ronda 202, §10.71).
Fecha parcialmente o item aberto da ronda 202 — "o
conteúdo dos deveres de reporte que a Res. 589 faz
vigorar em 01/01/2027" — por fontes secundárias
independentes lidas diretamente (Blue Consult, dois
artigos publicados em 19/10 e 23/11/2026, ambos
atualizados em 01/12/2026; Pinheiro Neto Advogados,
alerta sobre as Res. BCB 588/589, lido diretamente).
Os textos primários seguem sem leitura direta.

### 1. Página oficial do piloto Drex — décima sétima leitura idêntica

Lida ao vivo em 14/12/2026, 08h44–08h46 -03, seis
acordeões expandidos: "Fase 1 (Encerrada)" e "Fase 2
(Encerrada)"; "Relatório do Piloto Drex fase 2 (em
construção)" sem link clicável; nenhuma menção a
2025/2026/2027, "Fase 3", "lançamento", "gravame" ou
"Etapa 2" (só "Etapa 1: Iniciada"); 2 notas à
imprensa e 4 notícias. Idêntica à leitura da ronda
202 — re-verificação, não fato novo. O cartão de
agenda de 15/12/2026 (CriptoNoticias, data estimada
e sem confirmação oficial) segue inalterado na
busca desta ronda; a imprensa do Drex (CryptoGuardz
conferido em 11/12/2026, Silva Lopes atualizado em
08/12/2026, Vault Capital, Cointelegraph) repete o
conhecido.

### 2. O reporte que já existe: IN BCB 713/2026, documentos 5711 e 5710

A data de 01/01/2027 não inaugura o envio (Blue
Consult, 19/10/2026, atual. 01/12/2026). A SPSAV que
já operava em 02/02/2026 e protocolou o pedido envia
dados desde o protocolo até a conclusão da fase 1
(Res. BCB 520/2025, art. 88, III), detalhados pela
**Instrução Normativa BCB 713/2026, de 27/02/2026**,
em dois documentos XML pelo Sistema de Transferência
de Arquivos, com cadastro no Unicad, diretor
responsável e empregado apto a responder ao
supervisor (art. 6º):

- **Documento 5711 (custódia)**: apurado todo dia às
  23h59 (Brasília), enviado em até 3 dias úteis;
  total custodiado por conta própria ou de terceiros,
  no país ou no exterior, em quantidade e valor
  financeiro, total por cliente e saldos contábeis
  nas rubricas da norma (entre elas as contas
  1.8.4.45 de operações com ativos virtuais).
- **Documento 5710 (provas de reservas e staking)**:
  apurado no último dia de cada mês, enviado em até
  5 dias úteis; demonstrações verificáveis das
  reservas por ativo e total de ativos de clientes
  destinados a staking, se houver.

A alínea "a" do mesmo inciso manda ainda os dados de
clientes e usuários ao Cadastro de Clientes do
Sistema Financeiro Nacional. Para o BankProof, o
desenho relevante: a prova de reservas brasileira já
nasce **mensal, por ativo, ao supervisor, com
defasagem de até 5 dias úteis** — não pública, sem
tolerância normativa para diferença entre registro
próprio e carteira na rede (Blue Consult,
23/11/2026: a prova mede existência e a norma não
fixa tolerância), e com teto de 5% para ativo
próprio admitido dentro da carteira de clientes,
livre e identificado (Res. 520, art. 30, § 3º).

### 3. O que muda em 01/01/2027: arts. 90-A e 90-B, sem periodicidade no texto

A Res. BCB 589/2026 (23/09/2026, DOU de 25/09/2026)
tem duas vigências (art. 2º): 01/10/2026 para o
art. 91 (§10.71) e **01/01/2027** para o resto. O
rol das alíneas "b" a "e" do art. 88, III (saldos
contábeis, custódia discriminada por ativo e por
cliente, provas de reservas por ativo, staking) não
muda — Pinheiro Neto confirma que a 589 não altera
o rol; o que sai do texto são as periodicidades
"diariamente"/"mensalmente". O novo **art. 90-B**
remete forma e demais condições à disciplina do
BCB, e o novo **art. 90-A** estende o dever às
instituições elegíveis do art. 20 (bancos, Caixa,
DTVM, CTVM e corretoras de câmbio): a partir do
início da prestação do serviço (art. 21) ou
imediatamente, para quem já atuava em 02/02/2026
(art. 22). O motivo, no Voto 108/2026-BCB
(22/09/2026) segundo a Blue Consult: periodicidades
fixas impedem ajustar a frequência às necessidades
de supervisão e a padronização melhora a
comparabilidade. Espera-se nova IN alterando ou
substituindo a 713 (Pinheiro Neto); na consulta da
Blue Consult ao sistema de normativos em
15/11/2026, nenhuma norma definia ainda
periodicidade, formato (5710/5711 mantidos ou
substituídos) ou transição.

### 4. A virada do ano é o ponto cego: 31/12/2026 vence depois da vigência nova

Com os prazos da IN 713: última data-base sob as
regras atuais em 31/12/2026 (quinta-feira); o 5711
desse dia vence em 06/01/2027 e o **5710 de dezembro
vence em 08/01/2027 — já sob o regime reescrito**,
sem regra de transição localizada que diga se essa
remessa segue a IN 713 ou o regime novo (Blue
Consult, 23/11/2026; contagem sem feriado bancário
local, 01/01/2027 como feriado nacional). É o mesmo
padrão do art. 91 (§10.71): a norma muda o dever e
deixa a fronteira entre regimes para confirmação
caso a caso com o supervisor. Para um objeto de
prova, a lição é direta: **toda série de provas
precisa de regra de fronteira versionada** — qual
regime rege a data-base, qual rege o envio, e o que
acontece com a remessa que atravessa a virada.

### 5. O terceiro conjunto: reporte cambial C212 desde as operações de 03/11/2026

Separado do reporte de custódia, o arquivo cambial
mensal (documento C212/ACAM212) vence até o dia 5
do mês seguinte para operações a partir de
**03/11/2026** (Res. BCB 277/2022, art. 82-A, na
redação da Res. BCB 574/2026, de 18/06/2026, DOU de
22/06/2026; IN BCB 756/2026 ajustou a IN 693/2025
para a data-base de novembro de 2026), alcançando
também as SPSAV em transição (Res. 520, art. 29,
§ 5º). Conteúdo: data, cliente, ativo, quantidade e
valor de referência em reais; finalidade e
contrapartes no exterior nos pagamentos
internacionais; identificação do proprietário da
carteira autocustodiada e se é origem ou destino
(art. 76-A, § 5º — autocustódia não vira irregular,
vira visível ao supervisor); total mensal de
compras, vendas e trocas de stablecoins por cliente.
A primeira remessa (operações de novembro) venceu em
dezembro de 2026. Deveres vizinhos que não são envio
ao BCB: travel rule entre prestadoras (art. 44;
implantação em duas etapas de 365 dias, art. 89,
obrigatória para SPSAV autorizadas a partir de
02/02/2028), auditoria independente bienal com
relatório público no site da prestadora (art. 30,
III e § 1º) e guarda de registros por no mínimo
cinco anos (art. 45, II) — todos novos nos docs
nesta ronda.

### 6. Não-novidades verificadas

- **Fila SPSAV**: nenhuma contagem nova; Vault
  Capital (lista consultada em 04/12/2026: 120
  pedidos, 119 em exame, 1 indeferido, 0 autorizados,
  73 intermediárias/46 corretoras/1 custodiante, 25
  instituições do art. 22) e CEX Compare (08/12/2026)
  repetem o registrado; lista primária segue sem
  leitura direta e a inferência 118+1+1 da §10.65
  segue sem reconciliação com a contagem 119+1.
- **Open BRL**: buscas repetem o anúncio de
  27/11/2026 e a reserva LFT + caixa da §10.71
  (CriptoMedios, Alphaday atualizado em 13/12/2026,
  OneSafe, criptoView); sem regra nova de reserva,
  resgate, rede ou autorização localizada.
- Sem afirmação de solvência sobre nenhuma
  instituição nomeada; dados sintéticos apenas no
  projeto.

### Valores verificados nesta ronda

| Item | Valor | Fonte |
|---|---|---|
| Página oficial do piloto Drex | Fases 1 e 2 "(Encerrada)"; relatório da fase 2 "(em construção)" sem link; sem 2025/2026/2027/"Fase 3"/"lançamento"/"gravame"/"Etapa 2"; 2 notas, 4 notícias | BCB, lida ao vivo em 14/12/2026 08h44–08h46 -03 (17ª leitura idêntica) |
| Documentos de reporte atuais | 5711 diário (23h59, até 3 dias úteis) e 5710 mensal de provas de reservas/staking (último dia do mês, até 5 dias úteis), XML via STA, Unicad + diretor responsável | Blue Consult (19/10/2026, atual. 01/12/2026), lido diretamente; IN BCB 713/2026, de 27/02/2026 |
| Regime de 01/01/2027 | Rol das alíneas "b"–"e" inalterado; periodicidades fora do texto; art. 90-B remete forma/condições ao BCB; art. 90-A estende às elegíveis do art. 20 (início do serviço ou imediatamente) | Blue Consult (19/10 e 23/11/2026) e Pinheiro Neto, lidos diretamente; Res. BCB 589/2026, DOU 25/09/2026 |
| Virada do ano | Última data-base atual 31/12/2026; 5711 vence 06/01/2027; 5710 de dezembro vence 08/01/2027, já sob o regime novo, sem transição localizada | Blue Consult (23/11/2026, atual. 01/12/2026), lido diretamente |
| Reporte cambial | C212 mensal até o dia 5, operações desde 03/11/2026; autocustódia identificada; stablecoins por cliente/mês | Blue Consult (19/10/2026); Res. BCB 277/2022 art. 82-A na redação da Res. 574/2026; IN BCB 756/2026 |
| Deveres vizinhos | Travel rule obrigatória p/ autorizadas desde 02/02/2028 (arts. 44/89); auditoria bienal pública (art. 30, III); registros ≥5 anos (art. 45, II); ativo próprio em carteira de clientes ≤5% (art. 30, § 3º) | Blue Consult (19/10 e 23/11/2026), lidos diretamente |

Não verificado: textos primários das Res. BCB
548/549/574/588/589/594/2026, da IN BCB 713/2026 e
do Voto 108/2026-BCB (convergência de secundárias
independentes); se o BCB já publicou a disciplina
do art. 90-B depois de 15/11/2026; o estado atual
da fila SPSAV na lista primária; a data de
15/12/2026 para o relatório da fase 2 (estimativa
de terceiros); composição final, resgate, juros e
rede da Open BRL.

### Referências desta seção

- Banco Central do Brasil (2026), "Piloto Drex" —
  `https://www.bcb.gov.br/estabilidadefinanceira/piloto-drex`,
  lida ao vivo em 14/12/2026.
- Blue Consult (2026), "Supervisão do BC a partir de
  2027: o que a SPSAV vai reportar" (publicado em
  19/10/2026, atualizado em 01/12/2026) —
  `https://blueconsult.com.br/supervisao-banco-central-2027-o-que-spsav-reporta/`,
  lido diretamente em 14/12/2026.
- Blue Consult (2026), "Prova de reservas em
  01/01/2027: o que preparar em dezembro" (publicado
  em 23/11/2026, atualizado em 01/12/2026) —
  `https://blueconsult.com.br/prova-de-reservas-01-01-2027-preparar-dezembro/`,
  lido diretamente em 14/12/2026.
- Pinheiro Neto Advogados (2026), alerta sobre as
  Resoluções BCB nº 588 e nº 589 —
  `https://www.pinheironeto.com.br/conhecimento-juridico/alerta/banco-central-publica-as-resolucoes-bcb-no-588-e-no-589-com-alteracoes-a-regulacao-do-mercado-de-ativos-virtuais`,
  lido diretamente em 14/12/2026.
- CriptoNoticias BR, agenda (cartão de 15/12/2026
  inalterado); CryptoGuardz (conferido em
  11/12/2026), Silva Lopes Advogados (08/12/2026),
  Vault Capital, Cointelegraph, Drex; Vault Capital
  (04/12/2026) e CEX Compare (08/12/2026), fila
  SPSAV; CriptoMedios, Alphaday (13/12/2026),
  OneSafe, criptoView, Open BRL — via busca,
  material conhecido repetido.
- Log da ronda: `docs/research/2026-12-14-round-212.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (c) Fontes independentes novas nos
docs, lidas diretamente (Blue Consult, 19/10 e
23/11/2026, atualizados em 01/12/2026; Pinheiro
Neto, alerta Res. 588/589), e (e) fechamento parcial
do item aberto da ronda 202: o conteúdo do reporte
de 2027 — IN BCB 713/2026 com documentos 5711
(diário) e 5710 (mensal, provas de reservas por
ativo), rol inalterado com periodicidades removidas,
arts. 90-A/90-B estendendo o dever às elegíveis e
remetendo forma/condições ao BCB, virada
31/12/2026–08/01/2027 sem transição localizada,
reporte cambial C212 desde operações de 03/11/2026,
travel rule obrigatória desde 02/02/2028, auditoria
bienal pública e teto de 5% de ativo próprio. A
página oficial imóvel (17ª leitura) não é, por si,
fato novo. Esta ronda PODE ser proposta para um
lote de upload nomeando estes fatos — sujeita ao
upload hold vigente do BankProof (lote local
entrelaça material excluído; nada proposto nem
enviado agora).

## 10.75 Vigésima terceira volta SGS (dez/2026): a base monetária de nov/2026 já aparece em média diária (R$ 437,9 bi, +0,54% sobre out) antes dos agregados M1–M4; o PL 6.155/2026 ganha o desenho do crédito compensável e a crítica de referibilidade da Cide-Digital

Ronda 220 (14/12/2026, ~12h43 -03), vigésima terceira
volta da fila, item #1 (atualiza a ronda 210, §10.72).
**FATO NOVO: SIM** — (b) valor de mês novo para a base
monetária em média diária e (c) fontes independentes
novas nos docs, lidas diretamente em 14/12/2026
(CEIC Data; Lacerda Gama Advogados, publicado
14/12/2026; Consultor Jurídico/ConJur, publicado
14/12/2026). Sujeita ao upload hold do BankProof;
nada foi enviado ao GitHub.

### 1. Base monetária de nov/2026 em média diária — mês novo, agregados ainda não

A CEIC Data, "Brazil Monetary Base: Daily Average"
(ceicdata.com, fonte declarada: Banco Central do
Brasil; página recolhida em 13/12/2026, lida
diretamente em 14/12/2026), já apresenta **nov/2026:
R$ 437.908,920 milhões em média diária**, contra
R$ 435.548,291 milhões em out/2026 — alta de
**+0,54%** no mês (cálculo desta ronda). Componentes
em média diária de nov/2026: moeda emitida
R$ 384.453,446 milhões e reservas bancárias
R$ 53.455,474 milhões, cuja soma reproduz o total.
A mesma página lista, para nov/2026, moeda emitida
de R$ 389.278,970 milhões e reservas bancárias de
R$ 53.061,536 milhões (soma R$ 442.340,506 milhões;
a página não rotula explicitamente "fim de período"
nesses dois itens relacionados — inferência desta
ronda, não adotada como saldo oficial).

Isto não contradiz o calendário da ronda 180
(agregados de novembro esperados em 28/12/2026):
a base tem divulgação semanal (IES) e a média diária
do mês fecha antes da nota mensal de agregados.
O que segue **sem mês novo localizado** é o bloco
M1–M4/K de nov/2026 — nenhuma busca desta ronda o
localizou, e os valores vigentes nos docs seguem os
de out/2026 da ronda 180 (base restrita fim de
período 438.019.276; M1 650.687.929; M2
7.910.949.081; M3 14.266.116.876; M4
16.173.898.265 R$ mil; K 1,47), confirmados em
arredondamento na ronda 210. A API SGS não foi
re-coletada nesta ronda (lacuna registada).

Lição para o objeto de prova: "o mês fechou" não é
um instante único — cada série tem a sua cadência de
publicação (semanal para a base, mensal para os
agregados), e uma prova datada precisa declarar
**qual vintage de cada série** ela usa, sob pena de
misturar base de novembro com M1 de outubro no mesmo
denominador do multiplicador K.

### 2. PL 6.155/2026 — o crédito compensável desenhado e o prazo que pode vencer antes do regulamento

Sem sanção ou veto localizado nesta ronda; o estado
segue "enviado à sanção em 11/12/2026" (Mensagem
68/2026, prazo até 04/01/2027, já registado). A fonte
nova Lacerda Gama Advogados, "PL nº 6.155/2026 vai à
sanção" (publicado em 14/12/2026, lido diretamente),
detalha o que os docs só nomeavam:

- **Crédito compensável (perdas com créditos
  inadimplidos):** opção até **31/12/2026**,
  irrevogável, sobre todo o saldo não excluído nessa
  data; vedada a instituições sob intervenção,
  liquidação, RAET ou falência; efeitos a partir de
  2027; Fazenda com cinco anos para verificar.
  Utilização por compensação limitada a **5% do valor
  original ao ano de 2027 a 2030 e 8% de 2031 a
  2040**, sem atualização e sem cessão; ressarcimento
  do saldo a partir de 2041 com desconto de 50%; em
  falência/liquidação, vira crédito presumido da
  Lei 12.838/2013. O texto não define se o crédito é
  calculado com CSLL de 20% ou de 25%, nem trata de
  compensação com contribuições previdenciárias/CBS.
  Regulamentação por Receita Federal, CMN e BCB em
  até 30 dias da publicação — **se a lei sair no fim
  de dezembro, a opção pode ter de ser exercida antes
  do regulamento**.
- **Cide-Digital:** redução de até **75%** por
  regulamento para uso intensivo de mão de obra com
  vínculo no Brasil (art. 9º) — resolve em favor dos
  75% uma das divergências registadas; penalidades de
  R$ 100 mil/mês de atraso de declaração e 3% do
  omitido (mínimo R$ 100 mil, teto de 5% da receita
  mensal); arrecadação à **Conta Única do Tesouro**,
  sem fundo próprio (art. 13).
- **Calendário de efeitos:** Cide-Digital e CSLL dos
  bancos no primeiro dia do quarto mês após a
  publicação; Sistema S e IRRF sobre títulos em
  01/01/2027; Imposto Seletivo em 02/02/2027.
  Publicada a lei só em 2027, Cide-Digital, IRRF e IS
  (anterioridade anual) só poderiam ser exigidos em
  2028, a opção pelo crédito compensável perderia o
  objeto e a CSLL (só noventena) não seria afetada.
- Estimativa citada do relator no Senado: até
  **R$ 20 bilhões em 2027** — mais um número no
  conjunto divergente já registado (17,5/18/22),
  mantido sem resolução.

### 3. A crítica de referibilidade — ConJur, 14/12/2026

O Consultor Jurídico, "Tributaristas apontam furos
jurídicos em PL que taxa big techs" (publicado em
14/12/2026, lido diretamente), ouve Leandro Martins
(FGV-SP) e Alina Miyake (Tendências/USP): o critério
de "uso intensivo" de mão de obra não é definido em
lei (risco de legalidade/isonomia e de discriminação
contra estrangeiras); a incidência sobre exploração
de dados mesmo sem serviço prestado no Brasil
(art. 5º, III) levanta dúvida territorial; a
responsabilidade solidária de empresas do mesmo
grupo (art. 5º, § 3º) contrariaria o CTN por exigir
vínculo direto com a operação; o arbitramento da
base pela Receita (usuários, acessos, receita global)
é frágil em legalidade/capacidade contributiva; e,
sobretudo, a **referibilidade**: no Tema 914 (2025,
Cide-Tecnologia), o STF validou a Cide pela
finalidade da intervenção e pela aplicação integral
na área prevista — aqui a arrecadação vai à Conta
Única, sem fundo nem percentuais por área, e parte
financia digitalização do SUS/saúde mental, próximas
de serviço público geral. Para o BankProof, o
paralelo é o mesmo do §10.74: **destinação declarada
sem mecanismo de verificação é promessa, não prova**
— vale para a Cide e vale para qualquer prova de
solvência que declare finalidade sem trilha auditável
do uso.

Não verificado: textos primários do PL/autógrafo e
da Mensagem 68/2026; sanção/veto; M1–M4/K de
nov/2026 na fonte primária (esperados em
28/12/2026); saldo de fim de período da base em
nov/2026 na fonte primária; SVR de nov/2026 (sem
busca dedicada nesta ronda). Sem afirmação de
solvência sobre nenhuma instituição nomeada.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (b) Base monetária de
nov/2026 em média diária (R$ 437.908,920 milhões,
+0,54% sobre out/2026; CEIC/fonte BCB, lida
diretamente) — mês novo antes dos agregados
M1–M4/K; (c) fontes independentes novas lidas
diretamente (Lacerda Gama, 14/12/2026: desenho do
crédito compensável, opção até 31/12/2026 podendo
preceder o regulamento, redução de 75% da
Cide-Digital, Conta Única sem fundo, calendário de
efeitos e consequência de publicação em 2027;
ConJur, 14/12/2026: crítica de referibilidade sob o
Tema 914/STF). Sem sanção/veto e sem M1–M4 de
novembro localizados — isso, sozinho, não seria fato
novo. Esta ronda PODE ser proposta para um lote de
upload nomeando estes fatos — sujeita ao upload hold
vigente do BankProof (lote local entrelaça material
excluído; nada proposto nem enviado agora).

## 10.76 Vigésima terceira volta MED/SPI (dez/2026): coleta primária idêntica à da ronda 211 (mesmos dois hashes vivos do MED, SPI imóvel); fonte independente nova nos docs (creditometro.com.br, 07/12/2026) confirma os agregados arredondados, mas o seu "cerca de três quartos por saldo insuficiente" não confere com a série primária (46,9%)

Coleta direta em 14/12/2026 (~13h14 -03) dos quatro
payloads do BCB, comparada com a ronda 211
(14/12/2026 ~08h14 -03), seguindo o protocolo do
§10.67 (amostrar repetidamente e registar o conjunto
de hashes vivos).

### 1. Coleta primária — re-verificação, não fato novo

Doze coletas de `EstatisticasFraudesPix(Database='')`
em ~38 segundos (13h14m14–13h14m52 -03,
`Cache-Control: no-cache`, `X-Cache: CONFIG_NOCACHE`)
alternaram entre os **mesmos dois hashes** da ronda
211: **7 devolveram `83157d70516f…91b6625`** e **5 a
versão revista `4469b47f…2836e`**; a pré-revisão
`2c3953ad…61386` outra vez não apareceu na amostragem
(ausência na amostragem, não prova de desaparecimento).
Todas com 62.574 bytes e 58 meses (jan/2022–out/2026,
sem nov/2026). O SPI também está imóvel: série diária
com 2.232 dias até 13/12/2026 (199.100.898 Pix,
SHA-256 `6f124a89…4644fa6`), disponibilidade com
69 meses até out/2026 (99,99176%, SHA-256
`12793fe2…238ef`) e interrupções só com 22/08/2026
(10m55s, SHA-256 `11a78425…3d91`) — byte a byte
idênticos aos da ronda 211. Ou seja: ~5 horas depois,
o conjunto de versões vivas do MED não mudou e nenhum
dia novo do SPI entrou (14/12 ainda não publicado às
13h14 -03). Isto é re-verificação com valores
idênticos — **não é fato novo** pelo gate.

### 2. Fonte independente nova nos docs — creditometro.com.br (07/12/2026)

Lida diretamente nesta ronda: "Golpe do Pix: como
pedir o dinheiro de volta pelo MED"
(creditometro.com.br, publicado em 07/12/2026;
números declarados como conferidos em 07/12/2026
contra os dados abertos do BCB). Não constava nos
docs. O que ela confirma, em valores arredondados,
contra a soma própria desta ronda sobre as duas
versões vivas da série primária (jan–out/2026):

- Contestados: 31,67 milhões na fonte; soma primária
  31.664.778 (versão `83157d70…`) / 31.664.784
  (versão `4469b47f…`) — confere no arredondamento, e
  o arredondamento esconde a diferença de 6 casos
  entre as duas versões vivas.
- Aceitas: 2,88 milhões (9,1%) na fonte; soma primária
  2.876.323 nas duas versões — confere.
- Valor aceito: R$ 6,49 bilhões na fonte; soma
  primária R$ 6.488.275.431,43 — confere.
- Devolvido: R$ 855,1 milhões (13,2%) na fonte; soma
  primária (integral + parcial) R$ 855.086.826,76,
  13,18% do valor aceito — confere. A fonte diz ainda
  que em 2025 a parcela devolvida foi 9,0%; a soma
  primária de jan–dez/2025 dá 8,96% — confere no
  arredondamento.
- Bloqueio cautelar de out/2026: a fonte diz que os
  bancos liberaram R$ 5,01 bilhões bloqueados por
  cautela e devolveram R$ 159 milhões; a série
  primária regista R$ 5.014.556.252,65 liberados
  (1.346.019 Pix) e R$ 158.963.474,78 devolvidos
  (1.080.401 Pix) — confere.

O que **não confere**: a fonte afirma que "cerca de
três quartos do valor aceito não voltaram por saldo
insuficiente". Na soma primária jan–out/2026, o valor
não devolvido por saldo insuficiente é
R$ 3.043.509.348,67, ou seja **46,9% do valor
aceito** — o maior motivo isolado, mas longe de três
quartos (o total não devolvido por todos os motivos é
86,8% do aceito; o saldo insuficiente é 54,0% desse
total não devolvido, também não três quartos). A
divergência fica registada como tal: a fonte
secundária acerta nos agregados que cita da base e
erra na fração que interpreta dela. Para o BankProof,
é o mesmo padrão dos instantâneos divergentes já
registados (§10.43 e seguintes): citação secundária
sem hash nem instante de coleta não substitui a série
primária ancorada — e mesmo a série primária, como
mostra o item 1, só é um valor com snapshot.

A fonte cita ainda, como referência do fluxo do MED,
o "Guia de implementação dos procedimentos de
devolução no Pix, com ênfase no MED", versão 4.4
(jul/2026), do BCB — referência que não constava nos
docs; o texto primário do guia não foi lido nesta
ronda (fica como item aberto).

### Referências desta seção

- Banco Central do Brasil (2026), API Olinda —
  `Pix_DadosAbertos/EstatisticasFraudesPix(Database='')`
  (12 coletas diretas em 14/12/2026 ~13h14 -03, dois
  hashes vivos, os mesmos da ronda 211),
  `SPI/PixLiquidadosAtual`, `SPI/PixDisponibilidadeSPI`,
  `SPI/PixInterrupcaoSPI` (coletas diretas na mesma
  janela, byte a byte idênticas às da ronda 211).
  Payloads guardados nos `hidden_files/` da meta
  (`*_2026-12-14_round221*`).
- creditometro.com.br (2026), "Golpe do Pix: como
  pedir o dinheiro de volta pelo MED", publicado em
  07/12/2026, lido diretamente em 14/12/2026 —
  https://www.creditometro.com.br/blog/golpe-do-pix-como-pedir-dinheiro-de-volta-med
- Log da ronda: `docs/research/2026-12-14-round-221.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (c) Fonte independente nova
nos docs, lida diretamente (creditometro.com.br,
07/12/2026), confirmando os agregados jan–out/2026 e
o bloqueio cautelar de out/2026 em valores
arredondados, com uma divergência registada (o "cerca
de três quartos por saldo insuficiente" contra os
46,9% da soma primária) e a referência nova ao Guia
do MED v4.4 (jul/2026). A coleta primária idêntica à
da ronda 211 é re-verificação, não fato novo. Esta
ronda PODE ser proposta para um lote de upload
nomeando estes fatos — sujeita ao upload hold vigente
do BankProof (lote local entrelaça material excluído;
nada proposto nem enviado agora).

## 10.77 Vigésima terceira volta Drex/tokenização (dez/2026): página oficial imóvel na décima oitava leitura; Portaria CVM/PTE nº 269/2026 (10/12/2026, DOU de 14/12/2026) amplia o Grupo de Trabalho de Tokenização para 150 dias contados da publicação da Resolução CVM 249

### 1. Página oficial do piloto Drex — décima oitava leitura idêntica (14/12/2026)

Leitura ao vivo em 14/12/2026, 13h44–13h45 -03, seis
acordeões expandidos: "Fase 1 (Encerrada)" e "Fase 2
(Encerrada)"; "Relatório do Piloto Drex fase 2 (em
construção)" sem link; sem 2025/2026/2027/"Fase 3"/
"lançamento"/"gravame"/"Etapa 2"; 2 notas à imprensa,
4 notícias; nenhuma data de lançamento. Idêntica à
ronda 212 — re-verificação, **não é fato novo**.

### 2. Portaria CVM/PTE nº 269/2026 — fato datado novo

BitNotícias (publicado em 14/12/2026, lido diretamente
nesta ronda) noticia a Portaria CVM/PTE nº 269, de
10/12/2026, publicada no Diário Oficial da União em
14/12/2026 e assinada pelo presidente da CVM, Otto
Eduardo Fonseca de Albuquerque Lobo. O texto primário
da portaria não foi lido diretamente (o link da fonte
leva à página geral da Imprensa Nacional); o conteúdo
abaixo é o da fonte secundária, registado como tal:

- O Grupo de Trabalho de Tokenização (GTT), criado
  pela Portaria CVM/PTE nº 177 (17/07/2026) com
  duração original de 120 dias da instalação (+30 de
  prorrogação), passa a ter duração de **150 dias
  contados da publicação da Resolução CVM nº 249**
  (14/10/2026) — ou seja, até 13/03/2027 por cálculo
  desta ronda (a fonte diz "aproximadamente meados de
  março de 2027"), prorrogável por mais 30 dias
  mediante solicitação fundamentada da coordenação
  (até 12/04/2027 no mesmo cálculo; a fonte diz
  "extensão até abril").
- O marco inicial muda: o encerramento vincula-se à
  resolução do Programa Piloto DLT, não à instalação
  do grupo. O GTT reúne 14 componentes organizacionais
  da CVM, com participação possível de entidades
  governamentais, associações, autorreguladores e
  especialistas; atribuições incluem experiências
  internacionais, sandbox, riscos cibernéticos e
  possíveis mudanças legais/regulatórias.
- Contexto já registado nos docs e repetido pela
  fonte: 11 propostas recebidas para o Piloto DLT;
  token não muda a natureza jurídica do valor
  mobiliário; participação no piloto não é autorização
  comercial; operações experimentais sem efeitos
  jurídicos/patrimoniais fora do ambiente; relatório
  público de avaliação previsto na Resolução 249.

Para o BankProof: enquanto a página do Drex segue
imóvel e sem relatório da fase 2, a frente de
tokenização que anda com norma, prazo e atas é a da
CVM — e agora com prazo reancorado numa data pública
verificável (14/10/2026 + 150 dias). É o mesmo padrão
do §10.74: o objeto de prova útil nasce de obrigação
com data-base e prazo, não de anúncio. O 3º Encontro
com o Mercado do GTT (16/12/2026, já registado)
ocorre dois dias depois desta publicação.

Não novo nesta ronda: buscas Drex/Open BRL/SPSAV
repetem material registado (CryptoGuardz conferido
11/12/2026; Silva Lopes atualizado 08/12/2026; Vault
Capital; CriptoMedios/CoinMarketCap/CoinDesk sobre o
anúncio Open BRL de 27/11/2026; Blue Consult sobre
5710/5711 e a virada de 01/01/2027, já no §10.74);
card estimado da CriptoNoticias para 15/12/2026
(relatório da fase 2) segue sem confirmação oficial;
nenhum anúncio novo do BCB sobre Drex localizado;
nenhuma disciplina nova do art. 90-B localizada nas
buscas desta ronda.

### Referências desta seção

- Banco Central do Brasil (2026), "Piloto Drex" —
  `https://www.bcb.gov.br/estabilidadefinanceira/piloto-drex`,
  lida ao vivo em 14/12/2026, 13h44–13h45 -03 (18ª
  leitura idêntica).
- BitNotícias (2026), "CVM amplia prazo para
  desenvolvimento de regras de tokenização",
  publicado em 14/12/2026, lido diretamente em
  14/12/2026 —
  https://bitnoticias.com.br/regulacao/cvm-agenda-tokens-2027-11-propostas/
  (noticia a Portaria CVM/PTE nº 269, de 10/12/2026,
  DOU de 14/12/2026; texto primário não lido).
- Log da ronda: `docs/research/2026-12-14-round-222.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (a) Evento datado novo desde
a ronda 212: Portaria CVM/PTE nº 269/2026 publicada no
DOU em 14/12/2026, reancorando o prazo do GTT em 150
dias da publicação da Resolução CVM 249 (até
13/03/2027, +30 possíveis), via fonte secundária lida
diretamente, com texto primário ainda por ler. A
página oficial imóvel é re-verificação, não fato novo.
Esta ronda PODE ser proposta para um lote de upload
nomeando estes fatos — sujeita ao upload hold vigente
do BankProof (lote local entrelaça material excluído;
nada proposto nem enviado agora).

## 10.78 Vigésima quarta volta SGS (dez/2026): a decomposição de fluxo da base monetária de nov/2026 fecha em +R$ 4.321,232 mi (excluído o subconjunto fundos) — candidato a Δ de fim de período, a confirmar no SGS primário; M1–M4/K de novembro seguem por publicar e o PL 6.155/2026 segue sem sanção localizada

Coleta de 14/12/2026, ~17h43 -03 (ronda 230, abre a
vigésima quarta volta da fila no #1). A ronda 220
registou a média diária da base de nov/2026
(R$ 437.908,920 mi) e os componentes não rotulados
moeda emitida R$ 389.278,970 mi + reservas bancárias
R$ 53.061,536 mi (soma R$ 442.340,506 mi, inferência
de fim de período). Esta ronda lê directamente a
página de fluxo da mesma família CEIC (fonte declarada:
Banco Central do Brasil; página rastreada em
13/12/2026), ausente dos docs:

| Factor condicionante (nov/2026) | R$ mi |
|---|---:|
| Títulos federais — mercado secundário | +78.122,685 |
| Títulos federais — mercado primário | −81.373,083 |
| Depósitos — total | +40.841,829 |
| — dos quais: fundos de investimento | +8.841,575 |
| Títulos do Tesouro (Treasury Securities) | −16.891,541 |
| Operações do sector externo | −17.822,566 |
| Outras contas | +1.383,910 |
| Assistência financeira de liquidez | +59,998 |

Aritmética desta ronda: somando todos os factores
**excepto** o subconjunto "fundos de investimento"
(que está dentro de "depósitos — total"; somá-lo
duplicaria), o total é **+R$ 4.321,232 mi**. Se esse
total for a variação de fim de período da base
(identidade padrão dos factores condicionantes), o
saldo implícito de out/2026 seria
442.340,506 − 4.321,232 = R$ 438.019,274 mi e, com a
moeda emitida de out/2026 já registada
(R$ 382.055,285 mi), as reservas bancárias implícitas
de out/2026 seriam R$ 55.963,989 mi. Isto é
**inferência registada como tal, não facto oficial**:
nem o rótulo "fim de período" dos componentes de
novembro nem o saldo de outubro foram lidos numa
fonte primária nesta ronda; a confirmação exige a
recolha primária no SGS (lacuna que se mantém desde
a ronda 220). O que é facto da fonte: os oito valores
de fluxo acima, com o secundário a inverter de
−R$ 6.404,622 mi (out/2026) para +R$ 78.122,685 mi
(nov/2026), quase anulado pelo primário
(−R$ 81.373,083 mi): a expansão líquida de novembro,
na leitura da CEIC, veio sobretudo de depósitos
(+R$ 40.841,829 mi), não de títulos.

Para o BankProof: é a mesma lição de desenho das
rondas anteriores, agora com números — um total
publicado sem a decomposição assinada e sem o
denominador (média diária vs fim de período) não é
verificável por terceiros; a prova tem de carregar
factores, sinais, subconjuntos marcados como
subconjuntos e a identidade que os liga ao Δ do
saldo, ou o verificador soma o subconjunto duas
vezes e "confirma" um número errado com aritmética
certa.

Não novo nesta ronda: nenhum M1–M4/K de nov/2026
localizado (valores de out/2026 da ronda 180 mantêm-se,
K 1,47; nota mensal esperada em 28/12/2026); nenhuma
sanção/veto do PL 6.155/2026 localizada (prazo
04/01/2027 já registado; ppc.land, onesafe.io e
ennw.org repetem material já nos docs); a média diária
da CEIC repete os valores da ronda 220 sem alteração.

### Referências desta seção

- CEIC Data (2026), "Brazil Monetary Base: Change:
  Federal Securities: Secondary Market" (fonte
  declarada: Central Bank of Brazil; página rastreada
  em 13/12/2026), lida directamente em 14/12/2026 —
  https://www.ceicdata.com/en/brazil/monetary-base-flow/monetary-base-change-federal-securities-secondary-market
- Log da ronda: `docs/research/2026-12-14-round-230.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (b) Valores novos/mudados
face à última recolha do tópico: a decomposição de
fluxo da base de nov/2026 (oito factores, secundário
+R$ 78.122,685 mi contra −R$ 6.404,622 mi em outubro)
não constava dos docs; a soma sem o subconjunto
fundos (+R$ 4.321,232 mi) e os saldos implícitos de
outubro são cálculo/inferência desta ronda, marcados
como tal. Esta ronda PODE ser proposta para um lote
de upload nomeando estes factos — sujeita ao upload
hold vigente do BankProof (lote local entrelaça
material excluído; nada proposto nem enviado agora).

## 10.79 Vigésima quarta volta MED/SPI (dez/2026): coleta primária outra vez idêntica (mesmos dois hashes vivos, agora 6/6; SPI imóvel); alegação de falha do SPI na manhã de 14/12 só numa fonte staging sem corroboração — registada como não verificada; fonte nova nos docs (cristianoemidio.adv.br, 05/12/2026) traz a camada judicial do MED, com o "9,3% em 2025" já reconciliado no §10.18

Coleta direta em 14/12/2026 (~18h15 -03) dos quatro
payloads do BCB, comparada com a ronda 221
(14/12/2026 ~13h14 -03), seguindo o protocolo do
§10.67.

### 1. Coleta primária — re-verificação, não fato novo

Doze coletas de `EstatisticasFraudesPix(Database='')`
em ~45 segundos (18h14m59–18h15m44 -03) alternaram
entre os **mesmos dois hashes** das rondas 211/221:
**6 devolveram `83157d70516f…91b6625`** e **6 a versão
revista `4469b47f…2836e`** (na ronda 221 foram 7/5);
a pré-revisão outra vez não apareceu na amostragem
(ausência na amostragem, não prova de
desaparecimento). Todas com 62.574 bytes e 58 meses
(jan/2022–out/2026, sem nov/2026). O SPI também está
imóvel: série diária com 2.232 dias até 13/12/2026
(SHA-256 `6f124a89…4644fa6`), disponibilidade com
69 meses até out/2026 (99,99176%, SHA-256
`12793fe2…238ef`) e interrupções só com 22/08/2026
(10m55s, SHA-256 `11a78425…3d91`) — byte a byte
idênticos aos das rondas 211/221. Re-verificação com
valores idênticos — **não é fato novo** pelo gate.

### 2. Alegação de falha do SPI em 14/12 — não verificada

Buscas desta ronda devolveram, datada de hoje, uma
peça em staging.ecloudms.com ("Pix está fora do ar?
Usuários relatam problema em transação nesta segunda
(14)", via busca; rastreada ~2h antes da coleta)
afirmando reclamações no Downdetector entre 9h e 12h
(Banco Central 1.908; Nubank 1.260; Inter 447; Banco
do Brasil 431; Itaú 364; Bradesco 355; Caixa 304;
Santander 152; PicPay 109) e que o BCB confirmou em
comunicado problemas técnicos no SPI na manhã de
14/12, já resolvidos. **Nenhuma corroboração foi
localizada**: buscas pela nota do BCB e pela frase
atribuída só devolveram a própria peça; o endpoint
oficial de interrupções coletado às ~18h15 -03 segue
só com 22/08/2026; e a mesma fonte já apareceu datada
no futuro nas rondas 131/141 e foi descartada como não
fiável. Fica registada como **alegação não verificada
de fonte única staging**, não como evento do trilho:
se houve interrupção do SPI na manhã de 14/12, ela
ainda não consta do endpoint oficial nem de nota
localizável do BCB — acompanhar na próxima volta #2
se o endpoint ganha o evento ou se surge confirmação
primária. Para o BankProof é o padrão já registado:
relato de canal e alegação de trilho são objetos
diferentes, e só o segundo, ancorado, entra na prova.

### 3. Fonte nova nos docs — a camada judicial do MED

Lida diretamente nesta ronda: Cristiano Emidio,
"De cada R$ 100 levados em golpe no Pix, só R$ 9
voltam. Para onde vai o resto? (Banco Central)"
(cristianoemidio.adv.br, publicado/atualizado em
05/12/2026). Não constava nos docs. O número de
cabeçalho — "em 2025, foram recuperados em média
9,3% do valor contestado", atribuído ao BCB — já
está reconciliado no §10.18 (ronda 23/§10.18: é a
média do período até 14/10/2025; a soma primária
jan–dez/2025 desta ronda dá 8,96% do valor aceito,
R$ 696.090.316,06 sobre R$ 7.770.162.785,29, igual
nas duas versões vivas) — repetição, não fato novo.
O que a fonte acrescenta aos docs, como relato
secundário com textos primários por ler (sem números
de processo na página): (i) TJMT, em 2026, manteve
condenação de banco que não impediu sequência de nove
Pix fraudulentos — devolução de R$ 14,8 mil e
R$ 5 mil de danos morais; (ii) Terceira Turma do STJ,
em julho/2026, no golpe da falsa central: sem
transações incompatíveis com o perfil do cliente, o
banco não responde; (iii) TJSP divulgou caso de golpe
do falso advogado com R$ 10 mil de danos morais por
vítima além do ressarcimento; (iv) o enquadramento
CDC art. 14 + Súmula 479 do STJ e o Manual de
Penalidades do Regulamento do Pix como as duas vias
de consequência (perante o BCB e perante o cliente).
Para o BankProof: a prova de solvência não decide
responsabilidade por fraude, mas o desenho do objeto
tem de saber que o trilho já aloca perda por três
camadas — MED (devolve o que restou), penalidade
regulatória e responsabilidade civil objetiva
temperada pelo perfil — e que o protocolo do MED com
data/hora é, na prática judicial relatada, a peça
probante central: o mesmo requisito de âncora temporal
que a prova exige dos saldos.

Não novo nesta ronda: aktium/ecarts/creditometro/
seucreditodigital repetem material registado; D24 via
busca regista degradações de canal de instituições em
14/12/2026 (home banking), sem confirmação oficial de
falha do SPI; nenhum mês novo do MED (nov/2026
esperado em 28/12/2026).

### Referências desta seção

- Banco Central do Brasil (2026), API Olinda —
  `Pix_DadosAbertos/EstatisticasFraudesPix(Database='')`
  (12 coletas diretas em 14/12/2026 ~18h15 -03, dois
  hashes vivos, os mesmos das rondas 211/221),
  `SPI/PixLiquidadosAtual`, `SPI/PixDisponibilidadeSPI`,
  `SPI/PixInterrupcaoSPI` (coletas diretas na mesma
  janela, byte a byte idênticas às das rondas 211/221).
  Payloads guardados nos `hidden_files/` da meta
  (`*_2026-12-14_round231*`).
- Emidio, Cristiano (2026), "De cada R$ 100 levados em
  golpe no Pix, só R$ 9 voltam. Para onde vai o resto?
  (Banco Central)", cristianoemidio.adv.br,
  publicado/atualizado em 05/12/2026, lido diretamente
  em 14/12/2026 —
  https://cristianoemidio.adv.br/conteudos/golpes-e-bancos/golpe-no-pix-por-que-o-dinheiro-quase-nunca-volta
  (casos TJMT/STJ/TJSP como relatados; textos primários
  não lidos, sem números de processo na página).
- staging.ecloudms.com (2026), "Pix está fora do ar?
  Usuários relatam problema em transação nesta segunda
  (14)", via busca em 14/12/2026 —
  http://staging.ecloudms.com/materia/pdf/9791
  (alegação não verificada, fonte única; ver item 2).
- Log da ronda: `docs/research/2026-12-14-round-231.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (c) Fonte independente nova
nos docs, lida diretamente (cristianoemidio.adv.br,
05/12/2026), acrescentando a camada judicial do MED
(TJMT 2026, STJ Terceira Turma jul/2026, TJSP, como
relatados, primários por ler), com o "9,3% em 2025"
conferido contra a soma primária (8,96% jan–dez/2025)
e já reconciliado no §10.18. A coleta primária
idêntica e a alegação staging de falha do SPI em
14/12 (não verificada, sem corroboração) não são
fato novo. Esta ronda PODE ser proposta para um lote
de upload nomeando estes fatos — sujeita ao upload
hold vigente do BankProof (lote local entrelaça
material excluído; nada proposto nem enviado agora).

## 10.80 Vigésima quarta volta Drex/tokenização (dez/2026): sem anúncio novo do BCB localizado; fonte nova nos docs (OpenZcash, lida diretamente) põe a privacidade/sigilo da Open BRL como a pergunta sem resposta — divulgação seletiva por chave de visualização como desenho — e outra fonte nova (cryptoregulations.net, revista em 14/12/2026) traz itens de gestão de risco do CMN ainda ausentes dos docs, com contagens SPSAV já defasadas

Coleta de 14/12/2026, ~18h44 -03 (ronda 232, vigésima
quarta volta da fila, #3; atualiza a ronda 222).

### 1. Fonte nova nos docs — OpenZcash sobre a Open BRL

"Open BRL e a privacidade de dados" (openzcash.org,
lido diretamente em 14/12/2026; autor e data de
publicação não constam na página como lida). O anúncio
de 27/11/2026 e a divisão de papéis repetem material
registado; o que a fonte acrescenta aos docs é a
análise, registada como análise da fonte, não como
fato oficial:

- **Concentração de papéis**: a mesma entidade operaria
  a negociação, o registro/depósito central, a emissão
  da moeda de liquidação (via seu banco) e a custódia
  dos títulos públicos do lastro, com regras definidas
  por comitê dos participantes incumbentes; quem entra
  depois segue padrão que não ajudou a construir.
- **Float**: nada no material divulgado indica
  remuneração do detentor; com lastro em títulos
  indexados à Selic, o rendimento das reservas tende a
  ficar na estrutura do emissor/sócios (leitura da
  fonte).
- **Rede não nomeada**: pública ou permissionada segue
  sem resposta no material divulgado; cada caminho
  resolve um problema e cria outro (composição com
  protocolos abertos vs. circuito institucional fechado).
- **Privacidade como pergunta central**: em rede
  pública, posições/estratégias seriam reconstruíveis
  por observadores (risco de front-running, tensão com
  o sigilo do art. 1º da Lei Complementar 105/2001 e
  com a LGPD, Lei 13.709/2018); em rede permissionada,
  a exposição passa a valer entre concorrentes no
  mesmo livro. O anúncio trata de prevenção à lavagem
  e segurança cibernética, não de sigilo transacional —
  "foi exatamente nesse ponto que o Drex parou"
  (avaliação da fonte).
- **Desenho proposto pela fonte**: provas de
  conhecimento zero com chaves de visualização
  (entrada; completa sem poder de gasto) como
  divulgação seletiva por construção — sigilo perante
  terceiros, acesso integral à supervisão, em paralelo
  ao desenho da LC 105/2001 (sigilo não oponível ao
  Banco Central). Opinião/compliance da fonte, não
  norma nem compromisso do emissor.

Para o BankProof: é a mesma distinção que o objeto de
prova precisa — provar solvência sem expor posições
individuais, com acesso de supervisão separado do
acesso público. A fonte confirma, de fora, que
"transparência total" e "sigilo" não são os únicos
dois estados: há um terceiro, divulgação seletiva
verificável, e é nele que a prova de passivos vive.
Nenhum compromisso de privacidade da Open BRL é
afirmado aqui; a pergunta segue aberta para o
1º trimestre de 2027.

### 2. Fonte nova nos docs — cryptoregulations.net (revista em 14/12/2026)

"Brasil Cryptocurrency Regulation 2026" (lido
diretamente em 14/12/2026; página declara revisão em
14/12/2026). Itens ausentes dos docs, como relatados
pela fonte secundária, textos primários não lidos:

- Atas publicadas em 16/11/2026 mostrariam aprovação
  pelo CMN, em 24/09/2026, de regra alterando a
  Resolução 4.557 (operações com ativos virtuais e
  tokens e prestação de serviços de ativos virtuais
  entram na estrutura de gestão de riscos) e a
  Resolução 4.606 (perfil de risco simplificado), com
  a resolução resultante **ainda não publicada até
  14/12/2026** segundo a fonte.
- Resolução CMN 5.349, de 25/11/2026, vigência
  01/07/2027, retiraria as SPSAV do âmbito das
  Resoluções 4.557/4.606, deixando sua gestão de
  riscos às regras do BCB (como relatado).
- Solução de Consulta Cosit 218 (05/11/2026, publicada
  06/11/2026): comprar/vender/trocar stablecoins no
  exterior não seria, por si, operação de câmbio para
  fins do imposto sobre operações de câmbio (como
  relatado).

Divergência registada: as contagens SPSAV da fonte
(120 pedidos, 119 em exame, 1 recusado; 24 instituições
do art. 22) estão defasadas face aos docs — a fila já
tem 118 em exame + 1 arquivada (Frontrade, decisão de
08/12/2026) + 1 indeferida, e 25 instituições do
art. 22 (§10.65 e rondas seguintes). "Revista em
14/12" não significa coletada em 14/12: a data de
revisão da página não é data-base dos números.

### 3. Não-novidades verificadas

- Nenhum anúncio novo do BCB sobre Drex, relatório da
  fase 2 ou disciplina nova do art. 90-B localizado nas
  buscas desta ronda; card estimado da CriptoNoticias
  para 15/12/2026 segue sem confirmação oficial.
- Programa do 3º Encontro do GTT (16/12/2026, 9h–13h,
  Insper, híbrido) conferido na página da ANBIMA lida
  diretamente: painéis e palestrantes batem com o já
  registado (a página numera dois "Painel 3", 11h e
  11h40 — detalhe tipográfico da fonte, sem efeito).
- Fila SPSAV: Vault Capital atualizada com coleta de
  14/12/2026 repete 120 pedidos (118 em exame, 1
  indeferido, 1 arquivado Frontrade, 0 autorizados) e
  25 instituições do art. 22 — idêntico ao registado;
  re-verificação, não fato novo.
- Buscas Drex/Open BRL repetem CryptoGuardz (conferido
  11/12/2026), Silva Lopes (08/12/2026), Vault Capital
  e CriptoMedios sobre o anúncio de 27/11/2026.

### Referências desta seção

- OpenZcash (2026), "Open BRL e a privacidade de
  dados", openzcash.org, lido diretamente em
  14/12/2026 (autor/data não constam na página como
  lida) — https://openzcash.org/legal/read/open-brl-privacidade-de-dados
- cryptoregulations.net (2026), "Brazil
  Cryptocurrency Regulation 2026: Laws and Licensing",
  página revista em 14/12/2026, lida diretamente em
  14/12/2026 — https://cryptoregulations.net/brazil
  (itens CMN/Cosit como relatados; primários não
  lidos; contagens SPSAV defasadas, ver item 2).
- ANBIMA (2026), "Participe do 3º encontro do GT de
  Tokenização da CVM", lido diretamente em 14/12/2026 —
  https://www.anbima.com.br/pt_br/noticias/participe-do-3-encontro-do-gt-de-tokenizacao-da-cvm.htm
- Log da ronda: `docs/research/2026-12-14-round-232.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (c) Fontes independentes
novas nos docs, lidas diretamente: OpenZcash (análise
de privacidade/sigilo da Open BRL e desenho de
divulgação seletiva por chave de visualização) e
cryptoregulations.net revista em 14/12/2026 (itens
CMN 4.557/4.606, Resolução CMN 5.349 e Cosit 218 como
relatados, primários por ler; contagens SPSAV da fonte
defasadas face aos docs). Sem anúncio novo do BCB
localizado; programa do GTT e fila SPSAV são
re-verificação. Esta ronda PODE ser proposta para um
lote de upload nomeando estes fatos — sujeita ao
upload hold vigente do BankProof (lote local entrelaça
material excluído; nada proposto nem enviado agora).

## 10.81 Vigésima quinta volta SGS (dez/2026): a recolha primária no SGS fecha a lacuna das rondas 220/230 — em 14/12 o SGS mensal ainda termina em out/2026, enquanto a CEIC já publica nov/2026; e o perímetro metodológico da Nota Técnica nº 48 entra nos docs (sistemas emissores, cooperativas, exclusões do M2/M3/M4)

Coleta de 14/12/2026, ~23h13–23h20 -03 (ronda 240,
abre a vigésima quinta volta da fila no #1). Três
resultados, por ordem de força:

### 1. Recolha primária SGS: sem novembro no SGS mensal; identidade de outubro exacta

API primária do BCB (`api.bcb.gov.br`, padrão
documentado no Portal de Dados Abertos), séries
1786, 1787, 1788, 27791 (M1), 27810 (M2), 27815 (M4)
e 7534 (K), lidas directamente nesta ronda: **todas
terminam em 01/10/2026** — nenhum valor de
nov/2026 no SGS mensal em 14/12/2026, coerente com
a nota mensal esperada em 28/12/2026. As séries
1785 (base média) e 27813 (M3) devolveram HTTP 403
na leitura de texto desta ronda (lacuna registada,
sem recuperação por browser; os valores de outubro
já constam dos docs). Valores primários de
out/2026 (R$ mil): papel-moeda em circulação
(1786) 382.055.285; reservas bancárias (1787)
55.963.991; base restrita (1788) 438.019.276;
M1 650.687.929; M2 7.910.949.081;
M4 16.173.898.265; K 1,47. A identidade fecha ao
milhar: 382.055.285 + 55.963.991 = 438.019.276.
Isto confirma, na fonte primária, o saldo de
outubro que a ronda 230 tinha apenas inferido da
decomposição de fluxo da CEIC (implícito
438.019,274 R$ mi e reservas implícitas
55.963,989 R$ mi — diferença de 0,002 R$ mi,
R$ 2 mil, face ao primário, atribuível a
arredondamento dos factores). E expõe a assimetria
de canal: a CEIC (fonte declarada BCB) já publica
componentes e fluxos de nov/2026 (§10.75, §10.78)
que o SGS mensal ainda não serve — "publicado"
depende do canal, e uma prova que cite "o BCB"
sem canal, série e data-base não é reproduzível.
O candidato de fim de período de novembro
(442.340,506 R$ mi) continua inferência até o SGS
o servir.

### 2. Perímetro metodológico (Nota Técnica nº 48) — ausente dos docs até aqui

Fontes novas nos docs, lidas directamente:
Sago Investimentos, "Agregados Monetários: O Que
São M1, M2, M3 e M4" (publicado 06/12/2026);
Ipeadata, série BM12_M2NCN12 (fonte
Bacen/Notas Imprensa/Moeda, actualizada
07/12/2026; M2 out/2026 R$ 7.910.949,081 mi —
confere com o primário, re-verificação); e os
metadados primários do Portal de Dados Abertos
do BCB para as séries novas de meios de pagamento
amplos (dataset 27807-sgs). O que entra de novo:

- A classificação segue a **Nota Técnica nº 48 do
  BCB**, revisão metodológica divulgada em 2018:
  séries novas a partir da Nota de Imprensa de
  ago/2018 (data-base jul/2018), revisão histórica
  desde dez/2001 (metadados primários). O comentário
  do Ipeadata data a reformulação de forma
  divergente ("implantada a partir do levantamento
  dos saldos de julho de 2001", séries desde
  jul/1988) — divergência registada sem resolução;
  o texto primário da Nota 48 não foi lido nesta
  ronda.
- O critério de ordenamento deixou de ser o grau
  de liquidez e passou a ser o **sistema emissor**
  (Ipeadata): M1–M4 são perímetros de emissores,
  não degraus puros de liquidez — uma prova sobre
  "liquidez" que trate M4 como "M1 mais líquido
  alargado" lê mal o agregado.
- **Cooperativas de crédito dentro do perímetro**:
  depósitos à vista de cooperativas no M1 e
  depósitos a prazo de cooperativas no M2
  (Ipeadata; Sago confirma o M1).
- **Exclusões do M2**: LFs, LCAs e LCIs em custódia
  das instituições financeiras emissoras ficam fora,
  e títulos privados em poder de **não residentes**
  são excluídos (metodologia MFSM 2016, via
  Ipeadata). O Sago regista a exclusão análoga no
  M4 (carteira de residentes do sector não
  financeiro; não residentes fora).
- **M3 não é "todos os fundos"**: só as modalidades
  cambial, renda fixa e multimercado; fundos de
  acções, de dívida externa e de quotas de fundos
  (FIC) estão excluídos por não serem emissores de
  liquidez (metadados primários BCB).
- **M4 só com títulos federais registados no
  Selic**, e o reconhecimento como quase-moeda é
  deliberadamente restrito porque o Tesouro não
  integra o SFN (metadados primários BCB).

Para o BankProof: o perímetro é parte do enunciado.
Um total M2/M3/M4 sem a lista de inclusões e
exclusões (cooperativas dentro, não residentes
fora, modalidades de fundos, só Selic) não é
verificável — dois verificadores honestos com
perímetros diferentes "confirmam" totais diferentes
com a mesma aritmética, tal como no subconjunto
fundos da §10.78.

### 3. Divergência didáctica sobre a base — PMPP vs papel-moeda em circulação

Duas fontes didácticas novas nos docs, lidas
directamente, divergem na definição da base:
Capriata Cursos, "Moeda e Política Monetária"
(actualizado ~30/11/2026 pela contagem da busca;
data não lida na página) define BM = PMPP +
reservas bancárias; Quebrando Questões (Q2),
"Funções da moeda e agregados monetários M1 a M4"
(actualizado 09/12/2026), na questão FGV 2024,
define a base como papel-moeda **emitido** (em
poder do público e nos caixas dos bancos) +
reservas no BCB. Os metadados primários (datasets
1786/1788-sgs) dizem: base = moeda **em
circulação** + reservas bancárias. As duas
definições didácticas só coincidem se "reservas"
incluir o encaixe em espécie dos bancos
(BM = PMPP + encaixes = PMC + reservas no BCB);
sem declarar onde o caixa dos bancos entra, a
mesma fórmula soma-o uma vez, duas ou nenhuma.
É a versão definicional do erro de subconjunto da
§10.78, e fica registada como tal; nenhuma das
fontes didácticas é autoridade sobre a série.

Não novo nesta ronda: nenhum M1–M4/K de nov/2026
no SGS nem nas buscas (out/2026 mantém-se, K 1,47;
nota esperada 28/12/2026); nenhuma sanção/veto do
PL 6.155/2026 localizada (prazo 04/01/2027 já
registado; cgemfoco, lucascanuto, bittarantunes,
dailyjournal e onesafe repetem material já nos
docs); CEIC repete os valores de nov/2026 das
§10.75/§10.78 sem alteração; Ipeadata M0 média
(BM12_M0MN12, actualizada 07/12/2026) termina em
out/2026 (435.548,291 R$ mi), idêntico ao registado.

### Referências desta seção

- Banco Central do Brasil (2026), SGS API — séries
  1786, 1787, 1788, 27791, 27810, 27815, 7534
  (últimas 3–10 observações; 1785 e 27813 com
  HTTP 403 nesta leitura), lidas directamente em
  14/12/2026 — https://api.bcb.gov.br/dados/serie/bcdata.sgs.1786/dados/ultimos/10?formato=json
  (padrão documentado em
  https://dadosabertos.bcb.gov.br/dataset/1786-sgs).
- Banco Central do Brasil (2026), Portal de Dados
  Abertos — datasets 1786-sgs, 1788-sgs e
  27807-sgs (metadados das séries novas de meios
  de pagamento amplos; Nota de Imprensa ago/2018,
  revisão desde dez/2001; modalidades de fundos do
  M3; só Selic no M4), lidos directamente em
  14/12/2026 — https://dadosabertos.bcb.gov.br/dataset/27807-sgs
- Sago Investimentos (2026), "Agregados Monetários:
  O Que São M1, M2, M3 e M4", publicado
  06/12/2026, lido directamente em 14/12/2026 —
  https://www.sagoinvestimentos.com.br/post/agregados-monetarios
  (Nota Técnica nº 48; cooperativas no M1; M4 só
  residentes do sector não financeiro).
- Ipeadata (2026), "Meio de pagamento ampliado -
  M2 - fim de período" (BM12_M2NCN12; fonte
  Bacen/Notas Imprensa/Moeda; actualizado
  07/12/2026), lido directamente em 14/12/2026 —
  https://www.ipeadata.gov.br/series/BM12_M2NCN12?limit=120
  (sistema emissor; cooperativas; exclusões
  LF/LCA/LCI em custódia do emissor e não
  residentes, MFSM 2016; datação divergente da
  reformulação).
- Capriata Cursos (2026), "Moeda e Política
  Monetária: o que você precisa entender", lido
  directamente em 14/12/2026 —
  https://capriatacursos.com.br/blog/moeda-e-politica-monetaria/
  (BM = PMPP + reservas).
- Quebrando Questões (2026), "Funções da moeda e
  agregados monetários M1 a M4", actualizado
  09/12/2026, lido directamente em 14/12/2026 —
  https://cursos.quebrandoquestoes.com.br/blog/conhecimentos-bancarios/moeda-politica-monetaria-politica-fiscal/moeda-funcoes-e-agregados-monetarios.html
  (base = papel-moeda emitido incl. caixas dos
  bancos + reservas no BCB, via questão FGV 2024).
- Log da ronda: `docs/research/2026-12-14-round-240.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (e) Fecho da lacuna de
recolha primária aberta desde a ronda 220: o SGS
mensal lido directamente em 14/12/2026 ainda
termina em out/2026 em todas as séries lidas, a
identidade de outubro fecha ao milhar e o saldo
inferido na ronda 230 fica confirmado a R$ 2 mil;
a assimetria CEIC (novembro) vs SGS (outubro) fica
documentada. (c) Fontes independentes novas nos
docs, lidas directamente: Sago (06/12/2026),
Ipeadata BM12_M2NCN12 (07/12/2026), Capriata e
Quebrando Questões (09/12/2026), mais os metadados
primários 27807-sgs — perímetro da Nota Técnica
nº 48 (sistemas emissores, cooperativas dentro,
exclusões do M2/M3/M4) ausente dos docs até aqui, e
a divergência didáctica PMPP vs papel-moeda em
circulação. Esta ronda PODE ser proposta para um
lote de upload nomeando estes factos — sujeita ao
upload hold vigente do BankProof (lote local
entrelaça material excluído; nada proposto nem
enviado agora).

## 10.82 Vigésima quinta volta MED/SPI (dez/2026): MED serve 12/12 coletas num só hash e o SPI segue imóvel; a alegação de falha do SPI na manhã de 14/12 continua sem evento oficial; fontes novas nos docs — Pardi e Morais (14/12/2026) contrasta os ~90% relatados num desvio interno com os 13,4% do MED e propõe o percentual devolvido por instituição, e a TripleTrad (21/11/2026) é conferida na soma primária

Coleta direta em 14/12/2026 (~23h44 -03) dos quatro
payloads do BCB, comparada com a ronda 231
(14/12/2026 ~18h15 -03), seguindo o protocolo do
§10.67.

### 1. Coleta primária — distribuição muda, valores não

Doze coletas de `EstatisticasFraudesPix(Database='')`
devolveram **todas o mesmo hash**
`83157d70516f…91b6625` (62.574 bytes, 58 meses,
jan/2022–out/2026, sem nov/2026) — nas rondas
211/221 o mesmo endpoint alternava entre esse hash e
a versão revista `4469b47f…2836e` (6/6 na ronda
231). A versão revista **não apareceu nesta
amostragem**; ausência numa amostragem de 12 não
prova desaparecimento (pode ser afinidade de
balanceamento ou janela), e nenhum valor novo entrou:
o hash servido é um dos dois já registados. O SPI
segue byte a byte idêntico às rondas 211/221/231:
série diária com 2.232 dias até 13/12/2026 (SHA-256
`6f124a89…4644fa6`), disponibilidade com 69 meses
até out/2026 (99,99176%, SHA-256 `12793fe2…238ef`)
e interrupções só com 22/08/2026 (10m55s, SHA-256
`11a78425…3d91`). Em particular, **~14 horas depois
da alegada falha da manhã de 14/12 (§10.79, item 2),
o endpoint oficial de interrupções continua sem
nenhum evento de 14/12**, e as buscas desta ronda
não localizaram nota do BCB nem corroboração
independente — só a mesma peça staging, agora
datada de 15/12 no cabeçalho. A alegação segue
**não verificada**; o que mudou é só o tempo
decorrido sem ancoragem oficial, o que enfraquece,
sem refutar, a hipótese de interrupção do trilho
(degradações de canal D24 em 14/12 seguem registadas
à parte). Re-verificação — **não é fato novo** pelo
gate, salvo como registo de amostragem.

### 2. Fonte nova nos docs — recuperação assimétrica

Lida diretamente nesta ronda: Danilo Pardi e Afonso
Morais, "Golpe contra o banco: 90% volta. Contra
você, 13%" (pardimorais.com.br, publicado em
14/12/2026). O caso de fundo — desvio de ~R$ 140
milhões de conta interna via Pix com ~90%
recuperados segundo a imprensa, sem confirmação
oficial de valores — já está nos docs (§11.6.14 do
doc 11 e voltas seguintes); o que a peça acrescenta
é a **síntese comparativa e a proposta**: jan–set/
2026 do MED somam, na conta dos autores, R$ 5,74 bi
reconhecidos e R$ 766,8 mi devolvidos (13,4%), com
R$ 2,77 bi não devolvidos por saldo insuficiente —
**conferido nesta ronda na soma primária da versão
servida**: R$ 5.712.644.879,94 aceitos e
R$ 766.815.325,44 devolvidos, 13,42% (a diferença
no aceito é da ordem da revisão entre versões da
série, §10.67). A tese dos autores — o dinheiro é
rastreável, mas não é rastreado com a mesma força
quando o prejuízo é do cliente — é opinião
argumentada, não fato; registam eles próprios os
contra-argumentos (escala, Polícia Federal, detecção
pelo próprio banco, 90% vindo da imprensa). A
proposta concreta, nova nos docs: o BCB publicar,
**por instituição, o percentual de valor devolvido
no MED**, e não só contagens de contestações. Para
o BankProof é o mesmo princípio do objeto de prova
aplicado ao trilho de fraude: agregado sem
decomposição por instituição não permite distinguir
esforço de recuperação de sorte de saldo — uma prova
de solvência diária e um percentual de devolução por
instituição são, neste sentido, o mesmo desenho de
transparência. A peça cita ainda, via Portal 6
(13/12/2026, primário não lido), indenização de
R$ 5 mil a morador de Goiânia cuja chave Pix de CPF
exibia alerta de golpe sem prova das marcações —
o erro simétrico do sistema antifraude, registado
como relato secundário.

### 3. Fonte nova nos docs — TripleTrad conferida

Lida diretamente nesta ronda: Eky Barradas,
"Golpes do Pix: 100 estatísticas de fraudes digitais
em 2026" (tripletrad.com.br, 21/11/2026). Não
constava nos docs. O número de cabeçalho — R$ 7,94
bi reconhecidos em 12 meses até set/2026, 12,0%
devolvidos — confere em ordem e percentual com a
soma primária desta ronda (out/2025–set/2026:
R$ 7.915.857.329,72 aceitos, R$ 951.310.234,21
devolvidos, 12,02%; a diferença de ~R$ 24 mi no
aceito é compatível com a versão da série vigente
em novembro, antes das revisões registadas no
§10.67). O restante da peça é compilação de fontes
já nos docs ou fora do objeto (Anuário FBSP 2026,
estelionato por UF) e não foi incorporado além deste
registo de conferência.

Não novo nesta ronda: creditometro/aktium/ecarts/
cristianoemidio repetem material registado; nenhum
mês novo do MED (nov/2026 esperado em 28/12/2026).

### Referências desta seção

- Banco Central do Brasil (2026), API Olinda —
  `Pix_DadosAbertos/EstatisticasFraudesPix(Database='')`
  (12 coletas diretas em 14/12/2026 ~23h44 -03, um só
  hash, um dos dois das rondas 211/221/231),
  `SPI/PixLiquidadosAtual`, `SPI/PixDisponibilidadeSPI`,
  `SPI/PixInterrupcaoSPI` (coletas diretas na mesma
  janela, byte a byte idênticas às das rondas
  211/221/231). Payloads guardados nos `hidden_files/`
  da meta (`*_2026-12-14_round241*`).
- Pardi, Danilo; Morais, Afonso (2026), "Golpe contra
  o banco: 90% volta. Contra você, 13%",
  pardimorais.com.br, publicado em 14/12/2026, lido
  diretamente em 14/12/2026 —
  https://pardimorais.com.br/golpe-caixa-90-por-cento-med-13/
  (caso dos ~R$ 140 mi e Portal 6 como relatados;
  primários não lidos nesta ronda).
- Barradas, Eky (2026), "Golpes do Pix: 100
  estatísticas de fraudes digitais em 2026",
  tripletrad.com.br, publicado/atualizado em
  21/11/2026, lido diretamente em 14/12/2026 —
  https://www.tripletrad.com.br/golpes-do-pix/
- Log da ronda: `docs/research/2026-12-14-round-241.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (a)/(c) Publicação nova
de 14/12/2026 lida diretamente (Pardi e Morais),
ausente dos docs, trazendo a síntese 90% relatados
vs 13,4% do MED (conferido: 13,42% na soma
primária), a proposta de percentual devolvido por
instituição e o relato Portal 6 de 13/12/2026; (c)
fonte independente nova nos docs (TripleTrad,
21/11/2026) conferida na soma primária (12,02% em
12 meses até set/2026). A coleta primária sem
valores novos (12/12 num só hash já conhecido; SPI
imóvel; alegação de falha de 14/12 ainda sem evento
oficial) não é fato novo. Esta ronda PODE ser
proposta para um lote de upload nomeando estes fatos
— sujeita ao upload hold vigente do BankProof (lote
local entrelaça material excluído; nada proposto nem
enviado agora).

## 10.83 Vigésima quinta volta Drex/tokenização (dez/2026): nenhum relatório da fase 2 localizado na data estimada de 15/12; fonte nova nos docs distingue depósito tokenizado, stablecoin e ponte — recibos BRL1/BRL1.p de novembro mostram o que uma prova on-chain prova e o que não prova

### 1. Sem anúncio novo do BCB localizado

Buscas em 15/12/2026 (~00h13 -03, madrugada do dia da
data estimada) não localizaram relatório da fase 2 do
piloto Drex, anúncio novo do BCB, nem disciplina do
art. 90-B. O card da CriptoNoticias para 15/12/2026
segue marcado "Data estimada · sem confirmação no
calendário oficial", sem selo oficial — a estimativa
continua não confirmada, e a ausência na madrugada
não a refuta nem a confirma; verificar ao longo do
dia e na próxima volta #3. O 3º Encontro GTT da CVM
segue marcado para 16/12/2026 (programa já registado).
A Portaria CVM/PTE nº 269/2026 (10/12/2026, DOU
14/12/2026) continua conhecida só pela BitNotícias
(primário não lido; buscas repetem o material
registado: GTT por 150 dias desde a publicação da
Resolução CVM 249 em 14/10/2026, +30 possíveis).
Tracker SPSAV da Vault Capital coletado em
14/12/2026 repete 120 pedidos (118 em exame,
1 indeferido, 1 arquivado, 0 autorizados) e 25
instituições do art. 22 — sem mudança, não é fato
novo.

### 2. Fonte nova nos docs — depósito tokenizado ≠ stablecoin ≠ ponte

Lida diretamente nesta ronda: "Which blockchains do
financial institutions use for tokenized deposits?"
(abvere624344.substack.com, publicado em
12/12/2026; autor não identificado na página lida).
Não constava nos docs. O que entra:

- **Distinção de objeto de prova.** Depósito
  tokenizado continua passivo do banco emissor;
  stablecoin vale pela reserva, estrutura jurídica e
  promessa de resgate do emissor (distinção atribuída
  a discurso publicado pelo BIS em junho de 2026,
  primário não lido nesta ronda). A cadeia diz onde
  procurar o registo; os termos do produto dizem quem
  deve o quê a quem. Para o BankProof: a prova de
  passivos de um depósito tokenizado e a prova de
  reserva de uma stablecoin são objetos diferentes,
  e um recibo on-chain não substitui nenhum dos dois.
- **Três arquiteturas lado a lado** (como relatadas):
  JPM Coin em Ethereum/Base com acesso restrito a
  contrapartes vetadas (infraestrutura pública, uso
  restrito); Tokenised Deposit Service do HSBC em
  blockchain privada do próprio banco; piloto Drex
  em Hyperledger Besu com transações de atacado
  simuladas (nota técnica do BCB citada, primário não
  lido nesta ronda) — exemplo de piloto, separado dos
  dois serviços bancários.
- **Ponte BRL1/BRL1.p com recibos casados.** A fonte
  casa, pelo ID de mensagem LayerZero (GUID), dois
  eventos independentes de novembro de 2026:
  16/11/2026, 20 BRL1 travados no cofre-ponte na
  Polygon e 20 BRL1.p cunhados na Rayls; 23/11/2026,
  302,908512 BRL1.p queimados e exatamente
  302,908512 BRL1 libertados para uma carteira
  (valor bruto 302908512000000000000 unidades
  mínimas, 18 decimais em cada token, segundo a
  fonte). Não é uma viagem de ida e volta: são duas
  mensagens distintas. Limites declarados pela
  própria fonte: os registos públicos mostram a
  ponte a devolver BRL1 na Polygon; não mostram a
  rota de depósito Sovereign da Rayls, crédito em
  conta fiduciária, nem o lastro agregado da ponte
  ao longo do tempo. Aviso de leitura de explorador:
  filtrar pelo contrato emissor além do nome do
  evento (o recibo de retorno também tem movimentos
  USDr com evento "Transfer").

Para o BankProof, a lição é de desenho de prova: um
par de recibos casados prova um evento de ponte
naquele instante; não prova solvência, reserva
agregada nem resgatabilidade em reais. É a mesma
fronteira entre prova de um evento e prova de um
estado que a árvore de soma de Merkle com âncora
diária tenta fechar — e que nenhum explorador de
blocos fecha sozinho.

### 3. Segunda fonte nova — mapa regional de CBDCs

Lida diretamente: Finthy, "Central Bank Digital
Currencies in Latin America" (finthy.com, publicado
04/08/2025, atualizado 08/12/2026). Não constava nos
docs. Confirma, com ligações aos documentos dos
próprios bancos centrais, o estado já registado do
Drex (fase 1 jul/2023–out/2024, 16 consórcios;
prioridade estratégica sem data de lançamento no
relatório de riscos de 2025 do BCB; sem carteira
para o público) e acrescenta o contraste regional:
México em pesquisa/Project Agorá sem peso digital;
Chile sem decisão de emitir (relatórios de mai/2022
e mar/2024); CBDCs de varejo vivas só no Caribe
(Sand Dollar, Bahamas, nacional desde out/2020;
JAM-DEX, Jamaica, desde 2022), com adoção como a
parte difícil. Nenhuma grande economia latino-
americana lançou CBDC até ao fim de 2026, segundo a
fonte. Registado como testemunha independente
secundária; primários citados não relidos nesta
ronda.

### Referências desta seção

- "Which blockchains do financial institutions use
  for tokenized deposits?" (2026),
  abvere624344.substack.com, publicado em
  12/12/2026, lido diretamente em 15/12/2026 —
  https://abvere624344.substack.com/p/which-blockchains-do-financial-institutions
  (recibos Polygon/Rayls/LayerZero como relatados
  pela fonte; primários on-chain não relidos nesta
  ronda).
- Finthy (2025, atualizado 08/12/2026), "Central
  Bank Digital Currencies in Latin America",
  finthy.com, lido diretamente em 15/12/2026 —
  https://finthy.com/blog/categories/regulations/central-bank-digital-currencies/
- CriptoNoticias, Agenda Cripto e Regulatória
  (card de 15/12/2026 estimado, sem confirmação
  oficial, visto em busca em 15/12/2026) —
  https://www.criptonoticias.com.br/agenda
- Log da ronda: `docs/research/2026-12-15-round-242.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (c) Fontes independentes
novas nos docs lidas diretamente em 15/12/2026: o
artigo de 12/12/2026 sobre depósitos tokenizados
(distinção depósito/stablecoin/ponte e recibos
BRL1/BRL1.p de 16 e 23/11/2026 com limites
declarados) e o mapa Finthy revisto em 08/12/2026
(contraste regional de CBDCs). Não é fato novo: a
ausência de relatório da fase 2 na madrugada de
15/12, o card estimado inalterado, a Portaria
269/2026 só via BitNotícias e a contagem SPSAV
idêntica de 14/12. Esta ronda PODE ser proposta
para um lote de upload nomeando estes fatos —
sujeita ao upload hold vigente do BankProof (lote
local entrelaça material excluído; nada proposto
nem enviado agora).

## 10.84 Vigésima sexta volta SGS (dez/2026): a nota metodológica primária da reformulação de 2001 entra nos docs e resolve a divergência de datação da §10.81 — são duas reformulações, não uma; posição de custódia, Cosif e perímetro versionado

Coleta de 15/12/2026, ~04h13–04h20 -03 (ronda 250,
abre a vigésima sexta volta da fila no #1). Valores
mensais sem novidade (re-verificação, não é fato
novo): SGS primário lido diretamente — 1786
(papel-moeda em circulação) termina em 01/10/2026
com 382.055.285; 27791 (M1) out/2026 650.687.929;
27810 (M2) out/2026 7.910.949.081; 7534 (K)
out/2026 1,47 (R$ mil onde aplicável) — idênticos
aos da §10.81, sem nov/2026 no SGS mensal. A série
27815 (M4) devolveu HTTP 403 nesta leitura (lacuna
registada; valor de outubro já consta dos docs).

### 1. Fonte primária nova nos docs — a reformulação de 2001

Lida diretamente nesta ronda: Banco Central do
Brasil, "Reformulação dos Meios de Pagamento —
Notas Metodológicas" (bcb.gov.br, PDF
nm-meiospagamplp.pdf; data de publicação não lida
na página extraída — o texto descreve a
reformulação implantada a partir dos saldos de
julho de 2001, com séries históricas desde julho
de 1988). Não constava nos docs. O que entra:

- **Resolve a divergência da §10.81.** A §10.81
  registou sem resolução que o Ipeadata data a
  reformulação em jul/2001 (séries desde jul/1988)
  enquanto os metadados primários das séries novas
  falam da Nota de Imprensa de ago/2018 (revisão
  desde dez/2001) e a Nota Técnica nº 48. A nota
  primária de 2001 confirma a datação do Ipeadata
  para a **primeira** reformulação: foi ela que
  trocou o critério de ordenamento do grau de
  liquidez para os **sistemas emissores** (M1 =
  instituições emissoras de haveres estritamente
  monetários; M2 acrescenta emissões primárias de
  instituições depositárias; M3 acrescenta fundos
  de renda fixa e compromissadas registradas no
  Selic; M4 acrescenta títulos públicos de alta
  liquidez). A revisão de 2018 (Nota Técnica nº 48,
  séries novas) é uma **segunda** reformulação
  sobre a primeira. Corrigir a leitura da §10.81
  que atribuía o critério de sistema emissor à
  Nota 48: o critério é de 2001; 2018 ampliou
  instituições e instrumentos (metadados primários
  já registados).
- **Perímetro da época ≠ perímetro atual.** Na nota
  de 2001: cooperativas de crédito **ainda não
  incluídas** no consolidado monetário "por
  restrições operacionais" (hoje estão dentro do
  M1/M2, §10.81); M4 incluía tesouros nacional,
  estaduais e municipais (hoje só títulos federais
  registrados no Selic, §10.81); fundos eram só os
  de renda fixa supervisionados pelo BCB com
  demonstrativos Cosif, excluídos os recursos do
  governo central (hoje cambial, renda fixa e
  multimercado, §10.81); instituições depositárias
  listadas nominalmente, e financeiras não
  depositárias (arrendamento mercantil, corretoras,
  distribuidoras) tratadas como empresas do setor
  produtivo. Ou seja: "M2" sem vintage metodológico
  não é um objeto único — a mesma sigla cobre
  perímetros diferentes em 2001 e em 2018+.
- **Posição de custódia, não de carteira.** A
  reformulação adotou a posição de custódia do
  público não emissor para todos os haveres,
  porque o critério de carteira subestimava quem
  detém títulos via compromisso de revenda: o
  detentor relevante é quem pode demandar moeda,
  líquido de compromissos de recompra/revenda.
  Para o BankProof: um total de passivos também
  precisa declarar a posição (custódia vs carteira,
  bruto vs líquido de compromissos) — dois totais
  honestos diferem só pela posição, como diferem
  pelo perímetro.
- **Fonte contábil e preço dos haveres.** Dados
  contábeis do Cosif como fonte principal (antes:
  informações extracontábeis diárias e mapas de
  detentores); títulos prefixados pelo valor
  presente ajustado por competência (antes valor
  de face com conta retificadora); cotas de fundos
  pelo patrimônio líquido ajustado (PL + resultado
  a apropriar), porque o lucro só se apropria nos
  balanços semestrais. Foi, segundo a nota, a
  alteração de maior impacto quantitativo. Para o
  BankProof: a regra de avaliação (face vs presente,
  PL vs PL ajustado) é parte do enunciado da prova,
  não detalhe de implementação.
- **Por que títulos públicos no M4.** A nota
  justifica a inclusão da dívida mobiliária pública
  (incomum internacionalmente) pelas
  especificidades brasileiras e restringe o
  reconhecimento: só registrados no Selic, porque
  o Tesouro não integra o SFN — a mesma frase que
  os metadados de 2018 repetem (§10.81), ou seja,
  herdada de 2001, não criada em 2018.

### 2. Leitura para o BankProof

Um agregado monetário publicado carrega pelo menos
quatro coordenadas sem as quais não é reproduzível:
canal/série/data-base (§10.81), perímetro de
emissores e exclusões (§10.81), **vintage
metodológico** (2001 vs 2018, esta seção) e
**posição e avaliação** (custódia vs carteira;
face vs valor presente; PL vs PL ajustado, esta
seção). A prova de passivos do BankProof deve
declarar as quatro: `methodology_vintage`,
`holder_position_basis` e `valuation_basis` ao lado
do perímetro já registado. Sem isso, um verificador
de 2001 e um de 2018 "confirmam" M2 diferentes com
a mesma aritmética — e nenhum dos dois está errado,
estão a provar objetos diferentes com o mesmo nome.

Não novo nesta ronda: nenhum valor mensal de
nov/2026 no SGS (out/2026 mantém-se; nota esperada
28/12/2026 já registada); buscas repetem Sago,
Capriata e Quebrando Questões já nos docs; o
Copom de 09/12/2026 (Selic mantida, segundo a
imprensa localizada) é contexto macro já fora do
perímetro desta fila e não foi adotado como fato
desta ronda.

### Referências desta seção

- Banco Central do Brasil, "Reformulação dos Meios
  de Pagamento — Notas Metodológicas" (série Notas
  Técnicas; reformulação implantada a partir dos
  saldos de jul/2001, séries históricas desde
  jul/1988; data de publicação não lida na página
  extraída), lido diretamente em 15/12/2026 —
  https://www.bcb.gov.br/ftp/infecon/nm-meiospagamplp.pdf
  (critério de sistemas emissores; cooperativas
  fora do consolidado monetário por restrições
  operacionais; M4 com tesouros estaduais e
  municipais; posição de custódia do público não
  emissor; Cosif; valor presente; PL ajustado).
- Banco Central do Brasil (2026), SGS API — séries
  1786, 27791, 27810, 7534 (últimas observações;
  27815 com HTTP 403 nesta leitura), lidas
  diretamente em 15/12/2026 —
  https://api.bcb.gov.br/dados/serie/bcdata.sgs.1786/dados/ultimos/10?formato=json
  (padrão documentado no Portal de Dados Abertos).
- Log da ronda: `docs/research/2026-12-15-round-250.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (e) Fecho da divergência
de datação deixada aberta na §10.81: a nota
metodológica primária da reformulação de 2001,
lida diretamente em 15/12/2026, confirma que o
critério de sistemas emissores é de 2001 (séries
desde jul/1988) e que a revisão de 2018/Nota
Técnica nº 48 é uma segunda reformulação — com
correção da atribuição registada na §10.81.
(c) Fonte primária nova nos docs com material
ausente: perímetro de 2001 (cooperativas fora,
tesouros estaduais/municipais no M4, governo
central excluído dos fundos), posição de custódia
vs carteira, Cosif e regras de avaliação (valor
presente, PL ajustado). Não é fato novo: os
valores mensais idênticos de out/2026 e a ausência
de nov/2026 no SGS. Esta ronda PODE ser proposta
para um lote de upload nomeando estes fatos —
sujeita ao upload hold vigente do BankProof (lote
local entrelaça material excluído; nada proposto
nem enviado agora).

## 10.85 Vigésima sexta volta MED/SPI (dez/2026): o SPI publica nov/2026 a 100,00000% e a janela de interrupções esvazia — o evento de 22/08/2026 sai da janela de três meses; MED imóvel 12/12; fontes novas nos docs (advogadossa.com.br, 09/12/2026; Pouyam, 11/12/2026)

Coleta direta em 15/12/2026 (~04h43 -03) dos quatro
payloads do BCB/Olinda, comparada com a ronda 241
(14/12/2026 ~23h44 -03), seguindo o protocolo do
§10.67.

### 1. Coleta primária — mês novo do SPI, MED imóvel

- **Disponibilidade do SPI: mês novo.** O payload
  `PixDisponibilidadeSPI` passou de 69 para **70
  meses** (fev/2021–nov/2026; SHA-256
  `b2e7fb3a…ef93d4`): **nov/2026 = 100,00000%**
  (mínimo normativo 99,90%), com out/2026 inalterado
  em 99,99176%. É a publicação mensal de novembro,
  antes da data de 28/12/2026 registada para os
  dados do MED — os dois calendários não coincidem:
  a descrição do recurso no Portal de Dados Abertos
  (lida via busca nesta ronda) diz que os eventos de
  indisponibilidade são divulgados mensalmente até o
  dia 20 de cada mês. Como o índice é apurado sobre
  os últimos três meses (§11.5 do doc 11), nov/2026
  a 100% é aritmeticamente consistente com o evento
  de 22/08/2026 (10m55s) saindo da janela set–nov:
  ele explica ago–out/2026 (~99,991%) e já não entra
  em novembro.
- **Interrupções: janela vazia.** `PixInterrupcaoSPI`
  passou de 2 registos (evento de 22/08/2026 +
  TOTAL 10m55s, SHA-256 `11a78425…3d91`) para **1
  registo** — só a linha TOTAL, com interrupção "-"
  (SHA-256 `e7c56a88…05d2`). Ou seja: na janela de
  três meses agora servida não há evento nenhum. A
  alegada falha do SPI na manhã de 14/12/2026
  (§10.79/§10.82, fonte staging única) continua sem
  evento oficial e sem nota do BCB localizada nas
  buscas desta ronda — mas com uma ressalva nova de
  método: se a divulgação de eventos é mensal (até
  dia 20), a ausência de um evento de 14/12 num
  payload de 15/12 é evidência mais fraca do que as
  rondas anteriores supunham; a verificação decisiva
  é o payload de janeiro (janela out–dez/2026). A
  alegação segue **não verificada**, nem confirmada
  nem refutada por esta coleta. Degradações de canal
  D24 em 14/12 (excertos de busca: Inter, Itaú,
  Bradesco) seguem registadas à parte, como
  incidentes de instituição, não do trilho.
- **MED: imóvel.** Doze coletas de
  `EstatisticasFraudesPix(Database='')` devolveram
  todas o mesmo hash `83157d70516f…91b6625`
  (62.574 bytes, 58 meses, jan/2022–out/2026, sem
  nov/2026) — segunda amostragem seguida 12/12 num
  só dos dois hashes conhecidos; a versão revista
  `4469b47f…2836e` outra vez não apareceu, o que
  continua sem provar desaparecimento. Série diária
  do SPI byte a byte idêntica à da ronda 241
  (2.232 dias até 13/12/2026, SHA-256
  `6f124a89…4644fa6`; 14/12 ainda não publicado).

### 2. Fonte nova nos docs — a escada pós-negativa

Lida diretamente nesta ronda: "MED negado: como
contestar e recuperar o Pix em 2026"
(advogadossa.com.br, publicado em 09/12/2026; autor
não identificado na página lida). Não constava nos
docs. Os números de cabeçalho repetem a compilação
eCarts de 05/12/2026 já registada (jan–out/2026:
31,7 milhões de pedidos, 90,92% rejeitados,
R$ 855,1 milhões devolvidos de R$ 6,49 bilhões
reconhecidos, R$ 3,04 bilhões não devolvidos por
saldo insuficiente) — conferem com a soma primária
já registada, sem valor novo. O que a peça acrescenta
é a **escada de escalonamento pós-negativa** como
desenho institucional: motivo da negativa por
escrito com linha do tempo → reanálise com boletim
de ocorrência → ouvidoria (até 10 dias úteis, Res.
CMN 4.860/2020 e Res. BCB 28/2020, citados pela
peça) → reclamação ao BCB (inclusive contra a
instituição recebedora, sem conta nela; a reclamação
não bloqueia valores, mas entra na supervisão) →
consumidor.gov.br/Procon → Juizado Especial Cível
(Súmula 479 do STJ, CDC art. 14). Para o BankProof:
é a mesma lição do §10.82 vista do outro lado — sem
registo ancorado e motivo declarado por instituição,
cada degrau da escada reconstrói a prova do zero; um
percentual devolvido por instituição e uma negativa
com motivo padronizado são objetos de transparência
complementares. Registado como relato secundário,
não verificado nos primários nesta ronda: prejuízo
médio de R$ 1.960 por golpe (atribuído a pesquisa
GASA/INCC divulgada em dez/2026) e a leitura de que
a Lei nº 15.397/2026 (já nos docs, §11.6 do doc 11)
dispensou desde 04/05/2026 a autorização formal para
investigar estelionato.

### 3. Fonte nova nos docs — taxonomia de evidência de pane

Lida diretamente nesta ronda: "Pix fora do ar? Como
verificar se uma transferência caiu" (pouyam.com,
publicado em 11/12/2026; autor não identificado na
página lida). Não constava nos docs. Sem números
novos; o que entra é a **taxonomia de evidência**
aplicável às alegações de pane que estas voltas vêm
registando: relatos de usuários (Downdetector,
10/12/2026 10h54, no exemplo da peça) medem
experiência reportada, sem denominador nem método de
amostragem; disponibilidade do SPI, do DICT e do app
de uma instituição são componentes distintos e não
intercambiáveis; um índice alto num período é
compatível com interrupção curta dentro dele; e uma
alegação robusta de pane exige intervalo, componente
e constatação atribuível. É o critério que separa,
nestes docs, "degradação de canal D24" de "evento do
SPI" — agora com fonte externa nomeada em vez de só
prática interna das rondas.

Não novo nesta ronda: creditometro/aktium/ecarts/
cristianoemidio/tripletrad/pardimorais repetem
material registado; nenhum mês novo do MED
(nov/2026 esperado em 28/12/2026); buscas não
localizaram nota do BCB sobre 14/12.

### Referências desta seção

- Banco Central do Brasil (2026), API Olinda —
  `SPI/PixDisponibilidadeSPI` (70 meses, nov/2026
  100,00000%), `SPI/PixInterrupcaoSPI` (1 registo,
  TOTAL "-"), `SPI/PixLiquidadosAtual` (2.232 dias,
  idêntico à ronda 241),
  `Pix_DadosAbertos/EstatisticasFraudesPix(Database='')`
  (12 coletas, um só hash conhecido), coletados
  diretamente em 15/12/2026 ~04h43 -03. Payloads
  guardados nos `hidden_files/` da meta
  (`*_2026-12-15_round251*`).
- Banco Central do Brasil, Portal de Dados Abertos —
  recurso "Eventos de indisponibilidade do SPI"
  (divulgação mensal até o dia 20 de cada mês),
  descrição lida via busca em 15/12/2026 —
  https://dadosabertos.bcb.gov.br/fr/dataset/estatisticas-do-spi-sistema-de-pagamentos-instantaneos/resource/65257f46-4e20-475c-93d9-f769a3722d1d
- "MED negado: como contestar e recuperar o Pix em
  2026", advogadossa.com.br, publicado em
  09/12/2026, lido diretamente em 15/12/2026 —
  http://advogadossa.com.br/artigos/med-negado-recuperar-pix/
  (números via eCarts 05/12/2026; GASA/INCC e Lei
  15.397/2026 como relatados, primários não lidos).
- "Pix fora do ar? Como verificar se uma
  transferência caiu", pouyam.com, publicado em
  11/12/2026, lido diretamente em 15/12/2026 —
  https://www.pouyam.com/pt/guides/brazil-pix-bank-app-outage-transfer-status
- Log da ronda: `docs/research/2026-12-15-round-251.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (b) Valor novo na coleta
primária: nov/2026 da disponibilidade do SPI
publicado a 100,00000% (69→70 meses) e janela de
interrupções esvaziada (o evento de 22/08/2026 saiu
da janela de três meses; TOTAL "-"), com a ressalva
de método de que a divulgação mensal até o dia 20
enfraquece a leitura da ausência de evento de
14/12/2026 neste payload. (c) Fontes independentes
novas nos docs, lidas diretamente: advogadossa.com.br
(09/12/2026, escada pós-negativa do MED) e Pouyam
(11/12/2026, taxonomia de evidência de pane). Não é
fato novo: MED 12/12 no mesmo hash, série diária
idêntica, ausência de nov/2026 do MED. Esta ronda
PODE ser proposta para um lote de upload nomeando
estes fatos — sujeita ao upload hold vigente do
BankProof (lote local entrelaça material excluído;
nada proposto nem enviado agora).

## 10.86 Vigésima sexta volta Drex/tokenização (dez/2026): nenhum relatório da fase 2 localizado na manhã de 15/12; fontes novas nos docs — Silva Lopes Advogados (atualizado 08/12/2026) e Coindaro sobre a Open BRL — separam o que é estado registado, o que é expectativa de mercado e o que continua sem regra de emissor

**Estado em 15/12/2026 ~05h13 -03.** Buscas pt/en
(Drex relatório fase 2; Portaria CVM/PTE 269/2026;
Brazil Drex 15/12/2026) não localizaram relatório
da fase 2 nem anúncio novo do BCB. O card da
CriptoNoticias para 15/12 continua marcado como
data estimada, sem confirmação no calendário oficial
— a ausência na manhã do dia estimado não confirma
nem refuta uma publicação posterior no mesmo dia;
fica registada como verificação com hora, não como
facto sobre o dia inteiro. A Portaria CVM/PTE
nº 269/2026 continua conhecida só via BitNotícias
(14/12/2026); o texto primário no DOU continua por
ler nesta ronda.

### Silva Lopes Advogados (atualizado 08/12/2026)

Fonte independente nova nos docs, lida diretamente
em 15/12/2026 (publicado 09/06/2026, atualizado
08/12/2026). Confirma o estado registado — piloto
encerrado, plataforma desligada em nov/2025, sem
carteira nem pagamentos em Drex para o público,
retomada esperada pelo mercado em 2027 com foco em
reconciliação de gravames — e acrescenta duas
precisões úteis ao desenho BankProof:

1. **Gravame como problema de unicidade.** A fonte
   define a reconciliação como cruzamento de
   registos dispersos (registradoras, depositárias,
   cartórios, instituições) para evitar que o mesmo
   ativo seja dado em garantia mais de uma vez. É o
   análogo, no lado do colateral, do problema de
   completude no lado dos passivos: uma prova sobre
   um registo só vale com o perímetro dos registos
   cruzados declarado — `collateral_registry_scope`
   e `double_pledge_check_scope` como campos, não
   como narrativa.
2. **Expectativa ≠ cronograma oficial.** A fonte
   atribui a retomada em 2027 à imprensa
   especializada e regista que não há data definida
   para versão pública; a previsão de segundo
   semestre de 2026 para a primeira entrega é
   apresentada como anúncio de ago/2025, sem
   confirmação de cumprimento. Nos docs, datas
   deste tipo entram com `date_basis`
   (anunciada/esperada/confirmada) e
   `date_source`, nunca como prazo firme.

Limite da fonte: página institucional de escritório
de advocacia, sem autor individual identificado na
leitura; serve como confirmação independente do
estado, não como fonte primária do BCB.

### Coindaro — Open BRL (lido diretamente 15/12/2026)

Fonte independente nova nos docs. Sintetiza Valor
Econômico/CoinDesk/BitNotícias/Cointelegraph sobre
a Open BRL (anúncio 27/11/2026; meta 1º tri/2027
atribuída a executivo da B3 via Valor, sem data no
comunicado conjunto). Pontos que acrescentam aos
docs, todos como relatados pela fonte (primários
não lidos nesta ronda):

1. **Governança em camadas com estado.** B3 opera
   a plataforma no lançamento; comité dos
   participantes define governança, regras,
   padrões e preços; possível cisão para empresa
   independente quando a rede crescer; financiamento
   pelos participantes sem valor divulgado. Para o
   BankProof: `operator`, `governance_body`,
   `pricing_authority` e `spin_off_state` são
   campos separados — quem opera não é quem fixa
   preço nem quem audita.
2. **Predecessor sem destino declarado.** O projeto
   anterior (anunciado 16/12/2025 para o 1º sem/
   2026, referido como B3RL) não é mencionado no
   comunicado da Open BRL, e a fonte relata que a
   B3 não respondeu se a Open BRL o substitui ou
   coexiste. Campo: `predecessor_disposition`
   (substituído/coexistente/sem resposta) — a
   ausência de resposta é um estado registável, não
   um vazio a preencher por inferência.
3. **Liquidação de ações tokenizadas pode nascer
   lenta.** Segundo a fonte (via Cointelegraph),
   ações tokenizadas na B3 começariam no início de
   2027 no mesmo livro das ações ordinárias,
   mantendo a liquidação em dois dias úteis no
   início. Ou seja: tokenização do ativo sem
   atomicidade do pagamento — o DvP atómico é uma
   propriedade a provar por operação, não uma
   consequência do formato token.
4. **Vazio regulatório do emissor, nomeado.** As
   Resoluções BCB 519/520/521/2025 (vigência
   02/02/2026) regulam prestadores, não emissores
   locais de stablecoin em reais; a forma jurídica
   da Open BRL (produto equiparado a depósito,
   instrumento de pagamento ou outra) continua
   aberta na fonte, e é ela que decide regras de
   reserva e quem pode deter o token. Campo:
   `issuer_legal_form_state` (definida/pendente),
   porque a prova de reservas exigível depende
   dessa classificação prévia.
5. **Contagens de mercado divergentes, preservadas
   como divergência.** A fonte justapõe, via
   CoinDesk: oferta de moedas pareadas ao real
   acima de US$ 140 mi (Fintrender, maio) contra
   ~US$ 71 mi verificados on-chain em cinco moedas
   (DIA) — perímetros diferentes, não erro a
   corrigir escolhendo um número. Nos docs entram
   os dois com perímetro e fonte, nunca uma média.

Não reproduzidos: nomes de instituições parceiras
além do já registado nos docs, valores de mercado
de terceiros sem verificação primária nesta ronda,
e qualquer alegação sobre solvência de instituição
nomeada (nenhuma foi feita pelas fontes lidas).

### Referências desta seção

- Silva Lopes Advogados (2026), "Drex: o que é o
  real digital e em que fase está em 2026",
  publicado 09/06/2026, atualizado 08/12/2026, lido
  diretamente em 15/12/2026 —
  https://silvalopes.adv.br/drex-real-digital-o-que-e/
- Coindaro (2026), "Brazil real stablecoin Open
  BRL: B3 and six banks, 2027", lido diretamente em
  15/12/2026 (data de publicação não lida na página
  extraída) —
  https://www.coindaro.com/b3-open-brl-brazil-real-stablecoin/
- CriptoNoticias, Agenda Cripto e Regulatória
  (card Drex 15/12/2026, data estimada sem
  confirmação oficial), via busca em 15/12/2026 —
  https://www.criptonoticias.com.br/agenda
- Log da ronda: `docs/research/2026-12-15-round-252.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (c) Fontes independentes
novas nos docs, lidas diretamente: Silva Lopes
Advogados (atualizado 08/12/2026 — gravame como
unicidade de registo, expectativa 2027 sem data
oficial) e Coindaro (Open BRL — governança em
camadas, predecessor B3RL sem destino declarado,
liquidação T+2 inicial relatada, vazio de regra do
emissor, contagens divergentes preservadas). Não é
fato novo: ausência de relatório da fase 2 na manhã
de 15/12, Portaria 269/2026 ainda só via
BitNotícias. Esta ronda PODE ser proposta para um
lote de upload nomeando estes fatos — sujeita ao
upload hold vigente do BankProof (lote local
entrelaça material excluído; nada proposto nem
enviado agora).

## 10.87 Vigésima sétima volta SGS/meios de pagamento (dez/2026): M1 mensal imóvel em out/2026; o fato novo é de perímetro estatístico — EPAE passa a somar TED ao Pix a partir da divulgação de 15/12/2026 e a IN BCB 793/2026 impõe retificação retroativa de dados de pagamentos desde o 1º tri/2023

Ronda 260, 15/12/2026. SGS série 27791 (M1, saldo em
final de período) relida diretamente na API do BCB em
15/12/2026: último mês continua out/2026,
650.687.929 (R$ mil), idêntico à ronda 250 — não é
fato novo, é re-verificação; nenhum valor de nov/2026
localizado nesta ronda. Os fatos novos são de
metodologia/perímetro das estatísticas de pagamentos,
que é a mesma família de problema dos agregados
(§10.84: vintage, perímetro e base de posição):

1. **EPAE amplia o perímetro: Pix + TED.** O BCB
   anunciou em 11/12/2026 que, a partir da divulgação
   das 9h30 de 15/12/2026, as Estatísticas de
   Pagamento por Atividade Econômica (EPAE) passam a
   contemplar, além do Pix, as operações liquidadas
   via TED; o próprio BCB avisa que Pix e TED têm
   perfis de uso distintos e que a participação
   relativa dos setores pode mudar (nota do BCB de
   11/12/2026, reproduzida por LegisMap e lida
   diretamente em 15/12/2026; a página primária
   bcb.gov.br/detalhenoticia/21356/nota não extraiu
   texto nesta leitura — lacuna registada). Let's
   Money (12/12/2026, lido diretamente) acrescenta o
   contexto: EPAE mensal desde out/2025, só Pix até
   agora, dados desde nov/2020, 23 setores (21 seções
   CNAE + pessoas físicas + "Outros"), até 529 fluxos
   mensais; a versão só-Pix exclui canceladas/
   devolvidas, saques, mesmo titular e Pix
   intra-instituição (só SPI). Não localizado nesta
   ronda: se a série histórica será recalculada com
   TED ou se haverá quebra de série declarada.
   Lição BankProof: toda série publicada carrega
   `perimeter_vintage` e `break_in_series` — somar
   um instrumento novo sem declarar a quebra faz uma
   mudança de perímetro parecer mudança de
   comportamento, exatamente o risco que uma prova de
   passivos corre ao mudar o perímetro de contas.
2. **Retificação retroativa obrigatória (IN BCB
   793/2026).** BitNotícias (15/12/2026, lido
   diretamente; primário DOU não lido nesta ronda)
   relata: Instrução Normativa BCB nº 793, de
   14/12/2026, vigência 04/01/2027, atualiza o
   leiaute do Documento 6209 (informações de
   pagamentos de varejo e canais ao Decem) para a
   versão V2.0.8; reclassifica canais (descrição de
   operações via API, identificação de agência/posto
   físico) e cria a categoria 99 (processos internos,
   rotinas sistémicas, operações por colaboradores em
   nome de clientes, obrigações próprias); adequação
   do 1º tri/2027 até 01/04/2027 e retificação
   histórica desde o 1º tri/2023 até 30/07/2027;
   classificada de baixo impacto, sem AIR. Lição
   BankProof: o regulador trata reclassificação como
   evento com prazo e alcance retroativo declarados —
   uma prova pública precisa do equivalente:
   `layout_version`, `reclassification_scope`,
   `restatement_deadline` e a regra de que valores
   republicados nunca apagam a versão anterior
   (append-only com supersessão declarada).

### Referências desta seção

- Banco Central do Brasil (2026), "BC amplia
  estatísticas de pagamentos e passa a incluir
  operações via TED", nota de 11/12/2026, reproduzida
  em LegisMap, "Notícias BC, em 11.12.2026", lida
  diretamente em 15/12/2026 —
  https://legismap.com.br/conteudos/artigos-e-noticias/noticias-bc-em-11-12-2026
  (primário: https://www.bcb.gov.br/detalhenoticia/21356/nota,
  texto não extraído nesta leitura).
- Let's Money (2026), "A partir do dia 15, BC soma
  TED ao Pix em dados de pagamento", publicado
  12/12/2026, lido diretamente em 15/12/2026 —
  https://www.letsmoney.com.br/banco-central/bc-ted-estatisticas-pagamento-atividade-economica/
- BitNotícias (2026), "Banco Central publica novas
  regras que afetam informações do Pix e exige
  revisão de dados desde 2023", publicado
  15/12/2026, lido diretamente em 15/12/2026 —
  https://bitnoticias.com.br/noticias/banco-central-publica-novas-regras-que-afetam-o-pix/
- BCB SGS série 27791 via API, lida diretamente em
  15/12/2026 (out/2026: 650687929) —
  https://api.bcb.gov.br/dados/serie/bcdata.sgs.27791/dados/ultimos/3?formato=json
- Log da ronda: `docs/research/2026-12-15-round-260.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (a) Publicações datadas
novas nos docs: ampliação da EPAE (anúncio
11/12/2026, efeito na divulgação de 15/12/2026) e
IN BCB 793/2026 (14/12/2026, vigência 04/01/2027,
retificação desde o 1º tri/2023). Não é fato novo:
M1 de out/2026 idêntico à ronda 250. Esta ronda
PODE ser proposta para um lote de upload nomeando
estes fatos — sujeita ao upload hold vigente do
BankProof (lote local entrelaça material excluído;
nada proposto nem enviado agora).

## 10.88 Vigésima sétima volta MED/SPI (dez/2026): a série diária publica 14/12/2026 com queda de 13,4% na contagem vs a segunda-feira anterior — primeira evidência quantitativa primária sobre a alegada falha do SPI de 14/12, ainda sem nota do BCB localizada; MED e disponibilidade imóveis

Coleta direta em 15/12/2026 (~23h20 -03) dos quatro
payloads do BCB/Olinda, comparada com a §10.85
(ronda 261, 15/12/2026 ~04h43 -03).

### 1. O dia 14/12 entrou na série diária — e destoa

- `PixLiquidadosAtual` passou de 2.232 para **2.233
  dias**: o dia novo é **14/12/2026 (segunda-feira),
  253.104.957 transações liquidadas, R$ 180,43 bi,
  ticket médio R$ 712,86**. Contra a segunda-feira
  anterior (07/12/2026: 292.350.878 transações,
  R$ 187,60 bi), a contagem cai **13,4%** e o valor
  cai 3,8%. Contra 30/11/2026 (294.313.817;
  R$ 231,60 bi, recorde de valor) a contagem cai
  14,0%. Nas dez segundas-feiras anteriores da série
  primária, contagens abaixo de 254 milhões só
  ocorreram em 12/10 (191,9 mi, feriado), 19/10
  (216,1 mi), 26/10 (211,0 mi), 02/11 (180,3 mi,
  feriado), 16/11 (241,3 mi) e 23/11 (238,9 mi) —
  ou seja, 14/12 está abaixo das duas segundas
  imediatamente anteriores por margem larga, mas
  dentro da faixa histórica de segundas de
  outubro/novembro. Leitura honesta: é **evidência
  quantitativa primária compatível** com uma manhã
  de degradação (a alegação da §10.79/§10.82/§10.85
  era falha na manhã de 14/12, reclamações 9h–12h),
  mas **não é prova** de falha do SPI: a série é
  diária e agregada, não separa manhã de tarde, e
  variação de calendário/demanda não foi controlada.
  O ticket médio mais alto (R$ 712,86 vs R$ 641,70
  em 07/12) é consistente com perda concentrada em
  transações pequenas (varejo da manhã), mas também
  é consistente com composição de fim de ano; fica
  registado como observação, não como conclusão.
- A fonte staging única (ecloudms/RBMT, atualizada
  15/12/2026) continua a ser a **única** localizada
  que afirma comunicado do BCB confirmando
  "problemas técnicos no SPI" na manhã de 14/12,
  com reclamações Downdetector 9h–12h (Banco
  Central 1.908; demais instituições na casa das
  centenas/milhar). Buscas desta ronda pela frase
  do alegado comunicado não localizaram nota do BCB
  nem segunda fonte independente com a confirmação.
  Registos D24 de 14/12 localizados são de
  instituição (canal/home banking afetando Pix),
  não do trilho. A alegação segue **não verificada**
  quanto à confirmação oficial; o que mudou é que
  agora existe um número primário do próprio dia
  para confrontar, e ele aponta para baixo.
- A verificação decisiva continua a ser o payload
  de interrupções de janeiro (janela out–dez/2026),
  pela divulgação mensal até o dia 20 (§10.85).

### 2. Imóveis — MED, disponibilidade, interrupções

- **MED imóvel:** três coletas de
  `EstatisticasFraudesPix(Database='')` (serviço
  `Pix_DadosAbertos`) devolveram o mesmo hash
  `83157d70516f…` (62.574 bytes, 58 meses,
  jan/2022–out/2026), idêntico ao da §10.85. Sem
  nov/2026 (esperado ~28/12/2026, 30 dias após o
  fim do mês, conforme a descrição do recurso no
  Portal de Dados Abertos lida nesta ronda).
- **Disponibilidade imóvel:** `PixDisponibilidadeSPI`
  byte a byte idêntico (SHA-256 `b2e7fb3a…`, 70
  meses, nov/2026 = 100,00000%).
- **Interrupções imóveis:** `PixInterrupcaoSPI`
  idêntico (SHA-256 `e7c56a88…`, 1 registo TOTAL
  "-"): janela de três meses ainda vazia, como
  esperado antes da divulgação de janeiro.
- Fontes secundárias relidas (aktium, creditometro,
  ecarts, guardardinheiro — dez/2026) repetem os
  números jan–out/2026 já registados (31,67 mi
  contestados; 90,92% rejeitados; R$ 855,1 mi
  devolvidos de R$ 6,49 bi aceitos, 13,18%); nenhum
  valor novo. A projeção Silverguard de ~39 mi de
  contestações em 2026 (via Agência O Globo,
  07/12/2026) já constava do material registado;
  projeção não é dado primário e não entra como
  fato.

### 3. Lição para o BankProof

A sequência 14/12 mostra o custo de um trilho sem
prova contínua pública: três dias de alegação
(14–15/12) sustentada por uma fonte staging e por
reclamações sem denominador, enquanto o primeiro
número primário do dia só aparece na série diária
seguinte e mesmo assim não separa hora, componente
nem causa. Um objeto de prova horário por
instituição e um índice de disponibilidade do
trilho com janela curta e denominador declarado
teriam resolvido a pergunta "foi o SPI ou foram os
canais?" no próprio dia, sem depender de comunicado
posterior. É a mesma lição da taxonomia de evidência
da §10.85, agora com o dado do dia na mesa.

Fontes desta ronda:

- BCB/Olinda, coleta direta 15/12/2026:
  `SPI/PixLiquidadosAtual` (2.233 dias; 14/12/2026:
  253.104.957 transações, R$ 180,43 bi),
  `SPI/PixDisponibilidadeSPI` (70 meses, hash
  `b2e7fb3a…`), `SPI/PixInterrupcaoSPI` (1 registo,
  hash `e7c56a88…`),
  `Pix_DadosAbertos/EstatisticasFraudesPix(Database='')`
  (58 meses, hash `83157d70…`, 3 coletas idênticas).
- BCB, Portal de Dados Abertos, descrição do recurso
  Estatísticas de suspeitas de fraudes no Pix (MED)
  (publicação 30 dias após o fim do mês), lida via
  busca em 15/12/2026 —
  https://dadosabertos.bcb.gov.br/dataset/pix/resource/7eb5efdd-d4dd-47da-a74a-d93ce68ea185
- RBMT/ecloudms (staging), "Pix está fora do ar?
  Usuários relatam problema em transação nesta
  segunda (14)", atualizado 15/12/2026 — fonte única
  da alegada confirmação do BCB, não verificada.
- Buscas de 15/12/2026 pela frase do alegado
  comunicado e por instabilidade em 15/12: nenhuma
  nota do BCB localizada; registos D24 de 14/12 são
  de instituição.
- Log da ronda: `docs/research/2026-12-15-round-287.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (b) Valor novo na série
primária: 14/12/2026 publicado em
`PixLiquidadosAtual` (253.104.957 transações,
-13,4% vs 07/12), primeira evidência quantitativa
primária sobre o dia da alegada falha. Não é fato
novo: MED, disponibilidade e interrupções idênticos
à §10.85; números secundários jan–out/2026
repetidos. Alegação de confirmação oficial segue
não verificada e registada como tal.

## 10.89 Vigésima sétima volta Drex/tokenização (dez/2026): nenhum relatório da fase 2 localizado depois da data estimada de 15/12; fontes novas nos docs — QiTech (atualizado 15/12/2026) com o escalonamento completo das duplicatas escriturais e Dias & Bretones (2026), artigo académico que confirma de forma independente a prova de reservas da Res. BCB 520 e separa transferência do token de transferência do título

**Estado em 16/12/2026 ~00h20 -03.** Buscas pt/en
(Drex relatório fase 2; BCB Drex anúncio 15/12/2026;
Open BRL dezembro 2026; Portaria CVM/PTE 269/2026;
Brazil Drex 16/12/2026) não localizaram relatório
da fase 2 nem anúncio novo do BCB. O card da
CriptoNoticias continua a marcar 15/12 como data
estimada, sem confirmação no calendário oficial
(§10.83/§10.86); passada a data estimada, a ausência
nas buscas desta ronda fica registada como verificação
com hora, não como prova de que nada foi publicado.
O 3º Encontro com o Mercado do GTT da CVM é hoje,
16/12, das 9h às 13h (§10.38) — ainda não tinha
ocorrido à hora desta ronda; a prévia da BitNotícias
(15/12/2026, via busca) confirma a pauta (ações
tokenizadas e avanços do Piloto DLT) e o resultado
fica para rondas seguintes. O valor de mercado no
título dessa prévia não foi verificado e não entra
nos docs como facto. A Portaria CVM/PTE nº 269/2026
continua conhecida via BitNotícias (14/12/2026);
o texto primário no DOU continua por ler.

### QiTech — tendências 2027 (atualizado 15/12/2026)

Fonte independente nova nos docs, lida diretamente
em 16/12/2026 (publicado 15/01/2025, atualizado
15/12/2026 às 23h05 UTC). A secção 8, "Tokenização
de garantias e a nova fase do Drex", confirma o
estado registado — Drex não lançado ao público,
plataforma de testes desligada em nov/2025, foco
em tokenização de ativos para garantia de crédito —
e acrescenta:

1. **Escalonamento completo das duplicatas
   escriturais.** Segundo a fonte, citando o BCB
   (primário não lido nesta ronda), a adoção
   obrigatória é escalonada por porte: grandes
   empresas em meados de 2027, pequenas em meados
   de 2028. Os docs já tinham o marco das grandes
   (§10.35); o das pequenas é novo. Para o
   BankProof: um registo de garantias em fase de
   adoção obrigatória tem perímetro variável no
   tempo — `registry_mandate_phase` (porte, data,
   base normativa) acompanha qualquer prova sobre
   esse registo, porque "não consta" significa
   coisas diferentes antes e depois de cada fase.
2. **Registo de garantias à frente da moeda
   digital.** O juízo de tendência da fonte para
   2027 é que o registo digital de garantias e
   recebíveis avança mais rápido que a moeda
   digital em si, com projetos de tokenização
   independentes do Drex a seguir no mercado.
   É opinião de mercado, registada como tal; o
   desenho BankProof não depende dela — depende
   de o perímetro do registo cruzado ser declarado
   (§10.86, gravame como unicidade).

Limite da fonte: página institucional de empresa
de infraestrutura financeira, sem autor individual
identificado na leitura; serve como confirmação
independente do estado e do escalonamento relatado,
não como fonte primária do BCB.

### Dias & Bretones (2026) — artigo académico

Fonte académica nova nos docs, lida diretamente em
16/12/2026: Fernanda Dias e Lucas Bretones,
"Managing risk and novelty in nascent markets: an
overview of the regulation of digital assets, smart
contracting, tokenisation and legaltech in Brazil",
TalTech Journal of European Studies, 16(1), 2026,
DOI 10.2478/bjes-2026-0010. Pontos que acrescentam
ou confirmam de forma independente:

1. **Prova de reservas na Res. BCB 520, confirmada
   por fonte académica.** Segundo o artigo, as
   SPSAV devem segregar ativos de clientes dos
   próprios, adotar prova de reservas e controlos
   relacionados, e passar por auditorias
   independentes periódicas com garantia razoável
   (reasonable assurance) sobre posições próprias
   e de clientes. Confirma, por via independente,
   o que os docs já registavam da prova de
   reservas brasileira (§10.56 e anteriores) — e
   nomeia o nível de garantia exigido, que é o
   denominador contra o qual uma prova BankProof
   pública e verificável por estranhos se compara:
   `reserve_proof_basis` (reporte ao regulador,
   auditoria com garantia razoável, prova pública
   verificável) são três estados diferentes, não
   sinónimos.
2. **Reserva de stablecoin e proibição algorítmica,
   outra confirmação independente.** O artigo
   regista a definição de ativo virtual referenciado
   a moeda fiduciária (Res. BCB 520, art. 2º, II)
   com reservas limitadas à moeda de referência e
   a títulos do mesmo soberano, e a proibição de
   oferta/listagem, por SPSAV, de tokens cuja
   reserva seja controlada por algoritmo — o mesmo
   conteúdo já registado via CriptoMedios (§10.56),
   agora com testemunha académica.
3. **Transferência do token ≠ transferência do
   título.** No plano do direito privado, segundo o
   artigo, a transferência on-chain não substitui
   as formalidades de transmissão do ativo
   subjacente (endosso nos títulos à ordem, cessão
   civil nos demais recebíveis); falhar a formalidade
   pode comprometer cadeia de título e
   exequibilidade, e a documentação deve ligar a
   transferência on-chain à cessão/endosso legal,
   com reconciliação pronta entre registos on-chain
   e off-chain. Para o BankProof:
   `title_formality_state` e
   `on_off_chain_reconciliation_state` são campos
   da prova de colateral, porque uma prova sobre o
   token não prova, sozinha, quem detém o direito.
4. **Fronteira funcional, não formal.** A fronteira
   entre stablecoin, depósito tokenizado e token
   com natureza de valor mobiliário é funcional:
   se o token incorpora direitos de valor
   mobiliário ou de securitização, aplica-se o
   perímetro da CVM. Reforça, com fonte académica,
   o campo `issuer_legal_form_state` da §10.86 —
   a classificação prévia decide qual prova é
   exigível e perante quem.

Limite da fonte: artigo de revisão/overview, com
acesso ao Drex registado em 01/12/2025 nas
referências; serve como confirmação académica do
quadro regulatório, não como fonte do estado atual
do piloto.

### Fonte desatualizada registada como tal: Coinbax

O FAQ da Coinbax sobre o real digital, lido
diretamente em 16/12/2026 (sem data visível na
página extraída), descreve o Drex como estando
atualmente em fase piloto sobre DLT, com soluções
de privacidade em desenvolvimento — estado anterior
ao desligamento da plataforma em nov/2025 registado
nos docs. Não é usado como facto; fica registado
como exemplo de fonte secundária desatualizada sem
data, e a lição é mecânica: toda a fonte secundária
entra com `source_date` e `source_freshness_state`,
ou não entra.

Não reproduzidos: nomes de instituições parceiras
além do já registado nos docs, valores de mercado
sem verificação primária nesta ronda, e qualquer
alegação sobre solvência de instituição nomeada
(nenhuma foi feita pelas fontes lidas).

### Referências desta seção

- QiTech (2026), "Tendências do mercado financeiro
  para 2027", publicado 15/01/2025, atualizado
  15/12/2026, lido diretamente em 16/12/2026 —
  https://qitech.com.br/blog/tendencias-mercado-financeiro/
- Dias, Fernanda; Bretones, Lucas (2026), "Managing
  risk and novelty in nascent markets: an overview
  of the regulation of digital assets, smart
  contracting, tokenisation and legaltech in
  Brazil", TalTech Journal of European Studies,
  16(1), DOI 10.2478/bjes-2026-0010, lido
  diretamente em 16/12/2026 —
  https://reference-global.com/download/article/10.2478/bjes-2026-0010.pdf
- Coinbax (sem data visível), "Digital Real and
  Crypto Asset Regulation FAQ", lido diretamente em
  16/12/2026 e registado como desatualizado —
  https://www.coinbax.com/global-frameworks/resources/brazil-bcb-faq/
- BitNotícias (15/12/2026), prévia do 3º Encontro
  do GTT da CVM, via busca em 16/12/2026 —
  https://bitnoticias.com.br/regulacao/b3-cvm-tokens-acoes-entidades-setor/
- CriptoNoticias, Agenda Cripto e Regulatória
  (card Drex 15/12/2026, data estimada sem
  confirmação oficial), via busca em 16/12/2026 —
  https://www.criptonoticias.com.br/agenda
- Log da ronda: `docs/research/2026-12-16-round-288.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (c) Fontes independentes
novas nos docs, lidas diretamente: QiTech
(atualizado 15/12/2026 — escalonamento completo
das duplicatas escriturais até às pequenas empresas
em meados de 2028, relatado via BCB) e Dias &
Bretones (2026 — confirmação académica da prova de
reservas e da auditoria com garantia razoável na
Res. BCB 520, da reserva limitada e da proibição
algorítmica, e da separação entre transferência do
token e transferência do título). Não é fato novo:
ausência de relatório da fase 2 nas buscas depois da
data estimada, prévia do encontro do GTT de hoje,
Portaria 269/2026 ainda só via BitNotícias, FAQ da
Coinbax desatualizado. Esta ronda pode ser proposta
para upload nomeando estes fatos, a partir de clone
limpo sincronizado com origin/main e respeitando as
exclusões permanentes.

## 10.90 Vigésima oitava volta SGS (dez/2026): agregados mensais imóveis em out/2026; o fato novo é a troca da plataforma que os publica — nova versão do SGS em 15/12/2026, SOAP descontinuado em 15/01/2027, API OData como caminho automatizado — e o fechamento primário das lacunas da §10.87 (nota EPAE e texto da IN BCB 793/2026)

Ronda 296, 16/12/2026. Recolha primária direta na API
do BCB em 16/12/2026: M1 (27791) out/2026
650.687.929, M2 (27810) 7.910.949.081, M4 (27815)
16.173.898.265, base restrita (1788) 438.019.276
(todos R$ mil, saldo de fim de período), K (7534)
1,47 em set e out/2026, M1 com ajuste sazonal (27841)
ainda em set/2026 (650.724.890) — nenhum valor de
nov/2026, nenhuma revisão: re-verificação, não fato
novo. A leitura de M3 (27813) falhou com HTTP 403
nesta ronda e fica registada como lacuna de leitura,
não como ausência de dado.

1. **A plataforma de publicação muda debaixo das
   séries.** Comunicado BCB nº 46.468, de 09/12/2026
   (relatado diretamente por FAS Advogados, boletim
   de dezembro atualizado em 14/12/2026; nota primária
   do BCB de 09/12/2026 localizada, mas a extração de
   texto da página primária voltou vazia nesta
   leitura — lacuna registada): nova versão do
   Sistema Gerenciador de Séries Temporais (SGS)
   disponível a partir de 15/12/2026, no mesmo
   endereço, mantendo integralmente as séries; o
   serviço web SOAP é descontinuado e permanece
   acessível só até 15/01/2027; integrações
   automatizadas devem migrar para a API no padrão
   OData da nova plataforma. Ou seja: os agregados
   M1–M4/K continuam os mesmos, mas o canal
   máquina-legível que um verificador externo usaria
   para recolhê-los tem data de desligamento
   declarada e substituto nomeado, com um mês de
   transição. Lição BankProof: uma prova pública que
   cita séries externas precisa registar
   `retrieval_channel`, `channel_version` e
   `channel_sunset_date` — quando o canal morre, a
   citação antiga só continua verificável se o
   substituto for nomeado antes do desligamento,
   exatamente o desenho que o BCB fez aqui
   (anúncio 09/12, plataforma nova 15/12, SOAP até
   15/01/2027). Sem isso, "verifique você mesmo"
   apodrece em link morto.
2. **Lacunas primárias da §10.87 fechadas.** (a) A
   nota primária do BCB sobre a EPAE (11/12/2026)
   agora extraiu texto e confirma, na fonte, o que a
   §10.87 só tinha via reprodução: a partir da
   divulgação das 9h30 de 15/12/2026 a EPAE contempla
   Pix e TED, com aviso expresso de que a
   participação relativa dos setores pode mudar;
   continua não localizado se a história será
   recalculada ou se haverá quebra declarada — fonte
   nova lida diretamente (Fintechs, 15/12/2026)
   regista o mesmo ponto em aberto e o risco de
   comparabilidade entre séries com e sem TED.
   (b) O texto da IN BCB nº 793, de 14/12/2026
   (DOU 15/12/2026), foi lido diretamente em
   reprodução integral: art. 1º atualiza o leiaute
   do Documento 6209 para V2.0.8; art. 2º manda o
   anexo descrever as inovações em comparação com a
   última versão; art. 3º fixa adequação em
   01/04/2027 (1º tri/2027) e retificação desde o
   1º tri/2023 até 30/07/2027; art. 4º, vigência em
   04/01/2027. O art. 2º é o detalhe de desenho que
   faltava: a norma obriga um diff declarado contra
   a versão anterior do leiaute — o equivalente
   regulatório de um changelog assinado, e o modelo
   para `layout_version` + `diff_against_previous`
   numa prova pública versionada.

### Referências desta seção

- Banco Central do Brasil (2026), "BC moderniza
  Sistema de Séries Temporais e disponibiliza nova
  plataforma a partir de 15 de dezembro", nota de
  09/12/2026 (Comunicado nº 46.468) — primário
  localizado, extração de texto vazia nesta leitura:
  https://www.bcb.gov.br/detalhenoticia/21351/nota
- FAS Advogados (2026), "Mercado Financeiro:
  principais notícias do mês de Dezembro", atualizado
  em 14/12/2026, lido diretamente em 16/12/2026 —
  https://fasadv.com.br/pt/bra/publication/mercado-financeiro-principais-noticias-do-mes-de-dezembro
- Banco Central do Brasil (2026), "BC amplia
  estatísticas de pagamentos e passa a incluir
  operações via TED", nota de 11/12/2026, lida
  diretamente (primário) em 16/12/2026 —
  https://www.bcb.gov.br/detalhenoticia/21356/nota
- Fintechs (2026), "Pix e TED: BC soma as duas em
  estatística por setor econômico", 15/12/2026, lido
  diretamente em 16/12/2026 —
  https://fintechs.com.br/pix-ted-banco-central-soma-estatisticas-pagamentos-atividade-economica/
- Instrução Normativa BCB nº 793, de 14/12/2026
  (DOU 15/12/2026), texto lido diretamente em
  reprodução integral em 16/12/2026 —
  http://noticonfisc.blogspot.com/2026/12/federal-banco-central-do-brasil_01159140451.html
- BCB SGS séries 27791, 27810, 27815, 1788, 7534,
  27841 via API, lidas diretamente em 16/12/2026
  (out/2026; 27841 em set/2026; 27813 HTTP 403) —
  https://api.bcb.gov.br/dados/serie/bcdata.sgs.27791/dados/ultimos/3?formato=json
- Log da ronda: `docs/research/2026-12-16-round-296.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (a) Publicação datada nova
nos docs: Comunicado BCB nº 46.468 (09/12/2026) —
nova plataforma do SGS em 15/12/2026, SOAP até
15/01/2027, API OData; (e) fechamento de itens
abertos da §10.87 com evidência nova: nota primária
da EPAE lida na fonte e texto integral da IN BCB
793/2026 (incl. o diff obrigatório do art. 2º). Não
é fato novo: M1–M4/base/K de out/2026 idênticos,
sem nov/2026. Esta ronda pode ser proposta para
upload nomeando estes fatos, a partir de clone limpo
sincronizado com origin/main e respeitando as
exclusões permanentes.

## 10.91 Vigésima oitava volta MED/SPI (dez/2026): série diária ainda termina em 14/12 e disponibilidade/interrupções imóveis; fonte nova nos docs (Paggo, consultado 15/12/2026) traz a taxonomia de rejeição do Pix — três barreiras (arts. 38, 35, 39/39-A), bloqueio cautelar do art. 39-B estendido a pessoa jurídica pela Res. BCB 506/2025 e notificação de infração do art. 78-F até para transação rejeitada

Coleta direta em 16/12/2026 (~04h45 -03) dos payloads
do BCB/Olinda, comparada com a §10.88 (ronda 287,
15/12/2026 ~23h20 -03).

### 1. Primário imóvel — e uma lacuna de leitura

- `PixLiquidadosAtual` (10 dias mais recentes lidos):
  o dia mais recente continua **14/12/2026,
  253.104.957 transações, R$ 180,43 bi, ticket médio
  R$ 712,86** — valores idênticos aos da §10.88; o
  dia 15/12 ainda não entrou na série nesta leitura.
  Os dias 05–13/12 relidos conferem com os valores
  já registados (ex.: 07/12, 292.350.878; 12/12,
  265.983.356; 13/12, 199.137.550). Sem revisão e
  sem dia novo: nenhum número novo na série diária.
- `PixDisponibilidadeSPI` imóvel: 70 meses,
  nov/2026 = **100,00000%** (mínimo normativo 99,9).
- `PixInterrupcaoSPI` imóvel: 1 registo TOTAL "-",
  janela de três meses vazia, como esperado antes da
  divulgação de janeiro (janela out–dez/2026), que
  segue sendo a verificação decisiva sobre 14/12.
- **Lacuna registada:** `EstatisticasFraudesPix
  (Database='')` (serviço `Pix_DadosAbertos`)
  devolveu HTTP 403 nesta leitura (duas tentativas,
  com e sem `$top`); o MED não foi relido na fonte
  primária nesta ronda. Nov/2026 segue esperado
  ~28/12/2026 (30 dias após o fim do mês, §10.88).
  As fontes secundárias relidas repetem jan–out/2026
  (31,67 mi contestados; 90,92% rejeitados;
  R$ 855,1 mi devolvidos de R$ 6,49 bi aceitos,
  13,18%); nenhum valor novo.
- A fonte staging única da alegada confirmação do
  BCB sobre a manhã de 14/12 continua única e sem
  corroboração localizada; a alegação segue **não
  verificada** quanto à confirmação oficial.

### 2. Fonte nova: onde um Pix pode ser recusado

Paggo (2026), "Pagamento rejeitado pelo PSP do
recebedor: o que fazer", lido diretamente em
16/12/2026 (texto consolidado do Regulamento do Pix
consultado pela fonte em 15/12/2026). Nada disto
constava dos docs (busca por 506/2025, 78-F, 39-A e
39-B sem ocorrências). Leitura secundária: o texto
do regulamento não foi relido na fonte primária
nesta ronda, e os artigos abaixo são os citados
pela fonte.

- **Três barreiras, três responsáveis:** PSP do
  pagador (art. 38 — autenticação, fundada suspeita
  de fraude, tempo de autorização); SPI do BCB
  (art. 35 — tempos máximos do Manual de Tempos do
  Pix, aplicados pelo Regulamento do SPI); PSP do
  recebedor (arts. 39 e 39-A — suspeita de fraude,
  identificação do recebedor, divergência com a
  cobrança). Mesma instituição dos dois lados:
  liquidação nos sistemas do participante (art. 34).
  A mensagem de erro nomeia a barreira — é um
  diagnóstico de componente, não só um sintoma.
- **Art. 39/39-A, cinco hipóteses de rejeição no
  destino:** fundada suspeita de fraude (I),
  problema de identificação do recebedor (II),
  saque/troco sem agente habilitado (III), Pix
  Automático fora dos parâmetros (IV) e Pix
  Cobrança divergente (39-A, facultativa). O motivo
  exato fica registado no PSP do recebedor.
- **Rejeitado ≠ bloqueado ≠ devolvido:** rejeição
  (arts. 38/39/39-A) nunca liquida; bloqueio
  cautelar (art. 39-B) credita e retém até 72 horas
  para avaliação; devolução (art. 40 e MED) só
  alcança valor já disponível na conta do recebedor
  — não existe "Pix rejeitado a devolver".
- **Res. BCB nº 506/2025** revogou o § 7º do
  art. 39-B: o bloqueio cautelar deixou de ser
  exclusividade de conta de pessoa natural e hoje
  alcança recebimento de empresa por até 72 horas,
  com novos critérios de avaliação de fraude
  (segundo a fonte; texto da resolução não relido
  na fonte primária nesta ronda).
- **Art. 78-F:** notificação de infração pode ser
  aberta até para transação rejeitada, e a
  quantidade de notificações ligadas ao recebedor
  entra na avaliação de suspeita de fraude dos Pix
  seguintes (art. 39-B) — rejeição alimenta o
  escore futuro mesmo sem liquidação. Rejeição por
  suspeita não prova fraude do recebedor.
- Peso do canal empresa (BCB via Agência Gov,
  16/11/2026, citado pela fonte): pagamentos de
  pessoas para empresas = 45% das transações em
  out/2026; entre empresas = 52% do valor (período
  do segundo dado não informado na notícia).

### 3. Lição para o BankProof

A taxonomia das três barreiras é o mapa de
atribuição que faltava ao lado da lição da §10.88:
"foi o SPI ou foram os canais?" tem, no desenho do
Pix, uma resposta por componente — cada barreira
rejeita por hipóteses próprias e a mensagem nomeia
a barreira. O que falta é a mesma atribuição em
forma pública e verificável: um objeto de prova
por instituição deveria declarar, por janela, não
só solvência, mas também contagens de rejeição por
barreira e hipótese (sem dado de cliente), bloqueio
cautelar aberto/fechado e devolução — os três
estados que o extrato confunde. E o art. 78-F mostra
o risco simétrico: sinal de risco gerado por
transação que nunca liquidou, sem prova pública do
denominador — exatamente o tipo de alegação que um
registo verificável com denominador declarado
disciplina.

Fontes desta ronda:

- BCB/Olinda, coleta direta 16/12/2026:
  `SPI/PixLiquidadosAtual` (10 dias mais recentes;
  último dia 14/12/2026: 253.104.957 transações,
  R$ 180,43 bi, média R$ 712,86),
  `SPI/PixDisponibilidadeSPI` (70 meses,
  nov/2026 = 100,00000%), `SPI/PixInterrupcaoSPI`
  (1 registo TOTAL "-").
  `Pix_DadosAbertos/EstatisticasFraudesPix
  (Database='')`: HTTP 403 nesta leitura — lacuna
  registada, MED não relido na fonte primária.
- Paggo (2026), "Pagamento rejeitado pelo PSP do
  recebedor: o que fazer", lido diretamente em
  16/12/2026 — https://www.paggo.com.br/blog/pagamento-rejeitado-psp
  (fontes citadas pela página: Resolução BCB
  nº 1/2020 e Regulamento do Pix, arts. 34/35/38/
  39/39-A/39-B/40/78-F; Resolução BCB nº 506/2025;
  Agência Gov, 16/11/2026 — nenhum destes textos
  relido na fonte primária nesta ronda).
- Buscas de 16/12/2026 por MED/SPI em dez/2026:
  fontes secundárias repetem jan–out/2026 já
  registados; fonte staging de 14/12 segue única e
  sem corroboração da alegada confirmação oficial.
- Log da ronda: `docs/research/2026-12-16-round-297.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (c) Fonte independente
nova nos docs (Paggo, 2026, regulamento consultado
em 15/12/2026) com material ausente: taxonomia de
rejeição em três barreiras (arts. 34/35/38/39/39-A),
bloqueio cautelar do art. 39-B estendido a pessoa
jurídica pela Res. BCB 506/2025, notificação de
infração do art. 78-F para transação rejeitada e a
distinção rejeitado/bloqueado/devolvido (art. 40).
Não é fato novo: série diária ainda em 14/12 com
valores idênticos, disponibilidade e interrupções
imóveis, números MED jan–out/2026 repetidos; leitura
primária do MED falhou (HTTP 403) e fica registada
como lacuna. Esta ronda pode ser proposta para
upload nomeando estes fatos, a partir de clone limpo
sincronizado com origin/main e respeitando as
exclusões permanentes.

## 10.92 Vigésima oitava volta Drex/tokenização (dez/2026): nenhum relatório da fase 2 localizado; fonte nova nos docs (Kaleidos, atualizado há ~8h à leitura de 16/12/2026) detalha as quatro arquiteturas de privacidade da fase 1 — duas descartadas — e a tensão anonimato × visibilidade do supervisor como tese, não bug

**Estado em 16/12/2026 ~05h13 -03.** Buscas pt/en
(Drex relatório fase 2/tokenização; CVM GTT
16/12/2026; Brazil Drex dezembro 2026) não
localizaram relatório da fase 2 nem anúncio novo
do BCB depois da §10.89. O 3º Encontro com o
Mercado do GTT da CVM é hoje, 16/12, das 9h às
13h — ainda não tinha ocorrido à hora desta
ronda; o resultado fica para rondas seguintes.
A ausência nas buscas fica registada como
verificação com hora, não como prova de que nada
foi publicado.

### Kaleidos — o cronograma que escorrega (dez/2026)

Fonte independente nova nos docs, lida
diretamente em 16/12/2026 (página de agência de
marketing de fintech; sem autor individual nem
data de publicação visíveis na leitura, busca
indicava atualização há ~8h). Confirma o estado
registado — plataforma Hyperledger Besu das
fases 1 e 2 desligada em nov/2025, sem Drex
disponível ao cidadão e sem data oficial de
lançamento — e acrescenta material ausente dos
docs:

1. **Quatro arquiteturas de privacidade, duas
   descartadas.** Segundo a fonte, citando o
   relatório da fase 1 (26/02/2025) e cobertura
   da Agência Brasil (primários não relidos nesta
   ronda), a fase 1 avaliou prova de conhecimento
   zero (ZKP), segregação de redes, computação
   confidencial e privacidade por controle de
   acesso; as duas últimas foram descartadas.
   Os docs registavam o desligamento por
   privacidade não resolvida, mas não o inventário
   das arquiteturas nem quais caíram. Para o
   BankProof: `privacy_architecture_state`
   (avaliada, descartada, em teste, adotada) é
   campo de qualquer prova que dependa de camada
   de confidencialidade — "privacidade em
   desenvolvimento" sem dizer qual arquitetura
   sobreviveu não é estado verificável.
2. **Anonimato que funciona tira a visibilidade
   do supervisor.** O achado central relatado:
   as soluções de anonimato funcionaram, mas ao
   funcionar também retiravam do próprio BC a
   visibilidade operacional necessária à
   supervisão; as autoridades precisam de
   visibilidade e controle sobre o token para
   cumprir obrigações legais. É a mesma tensão
   sigilo × supervisão já registada em abstrato
   nos docs, agora com o mecanismo nomeado: não
   foi falha de implementação, foi desenho — as
   duas propriedades não couberam juntas, em
   escala, em nenhuma arquitetura testada. Para
   o BankProof, que prova solvência sem expor
   clientes: `supervisor_visibility_state`
   declara quem vê o quê (público, auditor,
   supervisor) em cada camada da prova; uma
   prova que esconde tudo de todos e uma que
   esconde dos pares mas não do supervisor são
   objetos diferentes e não podem partilhar o
   mesmo nome.
3. **Dívida de conteúdo: piloto comunicado como
   roadmap, roadmap como lançamento.** A leitura
   de mercado da fonte: cada anúncio do regulador
   gerou material construído como se a etapa
   anterior estivesse confirmada, e quem amarrou
   narrativa a data pública de terceiro reescreveu
   a história pelo menos três vezes desde
   ago/2023. A regra prática proposta — nomear a
   variável em aberto dentro do argumento, não
   em nota de rodapé — traduz-se mecanicamente
   para o objeto de prova: `dependency_state`
   (piloto, roadmap, lançamento, desligado) e
   `open_variable` acompanham qualquer afirmação
   que dependa de infraestrutura de terceiro;
   afirmação sem esses campos é promessa, não
   prova. Reforça, por via independente, a lição
   de frescura de fonte da §10.89
   (`source_date`, `source_freshness_state`).
4. **Natureza jurídica inalterada, segunda
   testemunha.** A fonte cita a afirmação pública
   de 26/08/2026 do chefe do Departamento de
   Regulação do BC, em painel da Febraban Tech
   via Exame (primário não lido nesta ronda):
   tokenizar não muda a natureza jurídica do
   ativo — duplicata escritural tokenizada
   continua duplicata. Confirma, por fonte nova,
   o que os docs já registavam (§10.86 e
   anteriores) e o campo
   `issuer_legal_form_state`: o token herda o
   regime do ativo, não cria um.

Limite da fonte: página institucional de agência,
interesse comercial em comunicação de fintech,
sem autor nem data visíveis; serve como fonte
nova do inventário de arquiteturas e da leitura
de mercado, não como fonte primária do BCB nem
do relatório da fase 1. Nomes de ferramentas e
empresas citadas pela fonte não são reproduzidos
além do necessário; nenhuma alegação sobre
solvência de instituição nomeada foi feita ou
registada.

### Referências desta seção

- Kaleidos (2026), "Drex: o que muda no marketing
  de fintech quando o cronograma escorrega", lido
  diretamente em 16/12/2026 —
  http://kaleidos.com.br/blog/drex-o-que-muda-no-marketing-de-fintech?lang=en
  (fontes citadas pela página: InfoMoney,
  04/11/2025; Agência Brasil sobre o relatório
  da fase 1, 26/02/2025; Exame, 26/08/2026 —
  nenhum destes textos relido na fonte primária
  nesta ronda).
- Buscas de 16/12/2026 por Drex/tokenização e
  CVM GTT: sem relatório da fase 2 nem anúncio
  novo localizado; encontro do GTT hoje 9h–13h
  ainda não ocorrido à hora da ronda.
- Log da ronda: `docs/research/2026-12-16-round-298.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (c) Fonte independente
nova nos docs (Kaleidos, dez/2026) com material
ausente: inventário das quatro arquiteturas de
privacidade da fase 1 com duas descartadas
(computação confidencial e controle de acesso),
mecanismo da tensão anonimato × visibilidade do
supervisor e a regra de nomear a variável em
aberto (`dependency_state`/`open_variable`).
Não é fato novo: ausência de relatório da fase 2
nas buscas e estado do Drex repetido. Esta ronda
pode ser proposta para upload nomeando estes
fatos, a partir de clone limpo sincronizado com
origin/main e respeitando as exclusões
permanentes.

## 10.93 Vigésima nona volta SGS (dez/2026): agregados imóveis em out/2026 e M3 volta a responder; fontes novas nos docs medem os limites da API que publica as séries — janela de 10 anos recusada com HTTP 406, `ultimos/N` limitado a 20, sem endpoint de metadados — e desenham o bloco de proveniência que uma citação verificável precisa

Ronda 306, 16/12/2026. Recolha primária direta na API
do BCB em 16/12/2026, todas HTTP 200: M1 (27791)
out/2026 650.687.929, M2 (27810) 7.910.949.081,
M3 (27813) 14.266.116.876, M4 (27815)
16.173.898.265, base restrita (1788) 438.019.276
(todos R$ mil, saldo de fim de período), K (7534)
1,47 em set e out/2026, M1 com ajuste sazonal
(27841) ainda em set/2026 (650.724.890) — nenhum
valor de nov/2026, nenhuma revisão: re-verificação,
não fato novo. A leitura de M3, que falhou com
HTTP 403 na ronda 296 (§10.90), respondeu nesta
ronda com o mesmo valor já registado: a lacuna de
leitura fecha-se, sem mudar o número.

1. **Os limites da API são parte do dado citado.**
   Fonte nova nos docs (projeto comunitário
   bcb-br-mcp, página atualizada em 05/12/2026,
   lida diretamente em 16/12/2026; cliente
   independente, sem afiliação com o BCB, limites
   declarados como medidos contra a API viva, não
   inferidos de documentação): janela diária acima
   de 10 anos é recusada com HTTP 406, e janela
   aberta também (sem `dataFinal`, a API assume
   hoje — o limite aplica-se à janela implícita);
   `dados/ultimos/N` é limitado a 20 em qualquer
   periodicidade; não há endpoint de metadados por
   série (`/metadados` responde 404), pelo que a
   frequência é inferida do espaçamento das
   observações e a unidade não vem de fonte
   nenhuma da API. Lição BankProof: citar "SGS
   27791, out/2026" sem registar a janela pedida e
   o canal é citação incompleta — o mesmo pedido
   pode ser recusado, truncado a 20 pontos ou
   respondido sem unidade conforme a forma da
   consulta. Campos: `query_window`,
   `query_form` (ultimos/janela), `unit_source`
   (portal/inferida/ausente).
2. **Bloco de proveniência por resposta, não por
   documento.** A mesma fonte descreve um bloco de
   proveniência em cada resposta: fonte, URL
   canónica que reproduz a consulta, vintage dos
   dados, instante real de extração e licença —
   com três cuidados que estes docs ainda não
   tinham nomeado: (a) `retrieved_at` é o instante
   real da extração, não "agora" (resposta servida
   de cache de 24h reporta a hora em que o índice
   foi de facto buscado); (b) um bloco por
   proveniência, nunca fundidos (índice do portal
   e catálogo próprio separados); (c) uma
   observação SGS é só `{data, valor}` — a data de
   série mensal é o primeiro dia do período de
   referência e algumas séries já chegam acumuladas
   (só o nome o diz), e o SGS não guarda cópia
   as-first-published: o valor citado é a versão
   publicada no instante da extração, revisões
   posteriores apagam a anterior. Valores calculados
   pela fonte são marcados `derived: true` com as
   convenções; valor publicado pelo BCB volta
   verbatim. É o desenho que falta a uma prova que
   cita séries externas: `retrieved_at_real`,
   `as_first_published_available: false`,
   `derived` por campo, proveniências separadas.
3. **Licença não é domínio público.** A mesma fonte
   regista que os dados do BCB são publicados sob
   ODbL v1.0 (4.259 dos 4.260 datasets do portal
   declaram `license_id: "odc-odbl"`, segundo a
   fonte) — atribuição, share-alike em bases
   derivadas e cláusula anti-DRM; não é CC0 nem
   CC BY. Quem republica agregados dentro de uma
   prova pública herda a licença do dado citado:
   campo `data_licence` ao lado de cada série
   externa, distinto da licença do código.
4. **Migração SOAP→OData já tem ecossistema, e ele
   cobra.** Fonte nova nos docs (Oliveira,
   10/12/2026, lida diretamente): um intermediário
   comercial já vende acesso às séries do SGS
   (endpoints pagos por chamada, em USDC) com
   "driver OData primário pronto para ativar quando
   o BCB publicar a documentação em 15/12/2026",
   fallback REST e assinatura ECDSA das respostas.
   Registado como alegação do vendedor, não
   verificado: nem os preços nem a assinatura
   foram testados nesta ronda. O ponto estrutural
   é outro: entre o anúncio (09/12) e o
   desligamento do SOAP (15/01/2027, §10.90) nasce
   uma camada paga de intermediação sobre dado
   público — quem não migrar a tempo passa a
   depender dela ou fica sem canal automatizado.
   Para uma prova pública, depender de
   intermediário pago para o verificador reler a
   série citada quebra o "verifique você mesmo"
   gratuito: o canal primário gratuito tem de estar
   nomeado e testado antes do sunset, não depois.
   Fonte adicional nova (Inovação Financeira,
   15/12/2026, lida diretamente) confirma de forma
   independente a data de 15/12/2026 da nova
   plataforma e regista que a publicação do BCB
   não detalhou cada recurso do novo ambiente —
   segunda testemunha da data, e do limite do que
   foi anunciado.

### Referências desta seção

- BCB SGS séries 27791, 27810, 27813, 27815, 1788,
  7534, 27841 via API, lidas diretamente em
  16/12/2026 (todas HTTP 200; out/2026, 27841 em
  set/2026) —
  https://api.bcb.gov.br/dados/serie/bcdata.sgs.27791/dados/ultimos/3?formato=json
- Projeto bcb-br-mcp (2026), "Banco Central do
  Brasil (BCB) — SGS Time Series MCP Server",
  página atualizada em 05/12/2026, lida diretamente
  em 16/12/2026 — https://ai.tn/mcp/io-github-sidneybissoli--bcb-br-mcp
  (cliente comunitário independente; limites da
  API declarados como medidos contra a API viva;
  nenhum dado pessoal da página é reproduzido).
- Oliveira, T. C. (2026), "Migrating from BCB SGS
  SOAP to REST, OData, and MCP Before Jan 15,
  2027", DEV Community, 10/12/2026, lido
  diretamente em 16/12/2026 —
  https://community.benhalpern.com/oliveiratc/migrating-from-bcb-sgs-soap-to-rest-odata-and-mcp-before-jan-15-2027-19l1
  (material de vendedor; preços e assinaturas não
  verificados).
- Inovação Financeira (2026), "Banco Central
  atualiza sistema de dados financeiros e prepara
  nova plataforma", 15/12/2026, lido diretamente
  em 16/12/2026 —
  https://inovacaofinanceira.com.br/banco-central-atualiza-sistema-dados-financeiros-nova-plataforma
- Log da ronda: `docs/research/2026-12-16-round-306.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (c) Fontes independentes
novas nos docs lidas diretamente — limites medidos
da API do SGS (HTTP 406 acima de 10 anos/janela
aberta, `ultimos/N` ≤ 20, sem endpoint de
metadados), desenho do bloco de proveniência por
resposta (`retrieved_at` real, sem cópia
as-first-published, `derived` por campo), licença
ODbL dos dados e camada paga de intermediação
nascida na janela de migração SOAP→OData; (e)
fechamento da lacuna de leitura do M3 da ronda
296 (HTTP 403 → HTTP 200, mesmo valor). Não é
fato novo: M1–M4/base/K de out/2026 idênticos,
sem nov/2026. Esta ronda pode ser proposta para
upload nomeando estes fatos, a partir de clone
limpo sincronizado com origin/main e respeitando
as exclusões permanentes.

## 10.94 Vigésima nona volta MED/SPI (dez/2026): dia 15/12 entra na série diária (270.514.339 transações, R$ 170,58 bi) e o dia 14/12 é revisado para cima (+33.235 transações); a leitura primária do MED volta a responder (HTTP 403 da ronda 297 fechado) com out/2026 ainda como último mês

Coleta direta em 16/12/2026 (~09h50 -03) dos payloads
do BCB/Olinda, comparada com a §10.91 (ronda 297,
16/12/2026 ~04h45 -03).

### 1. Série diária: dia novo e revisão do dia anterior

- `PixLiquidadosAtual` (10 dias mais recentes lidos):
  o dia mais recente agora é **15/12/2026,
  270.514.339 transações, R$ 170,58 bi, ticket médio
  R$ 630,59** (canal primário 269.117.832; canal
  secundário 1.396.507) — dia que ainda não constava
  na leitura da ronda 297.
- **14/12/2026 foi revisado:** 253.104.957 →
  **253.138.192 transações (+33.235)**, total
  R$ 180,43 bi (180.433.792,07 R$ mil), ticket médio
  R$ 712,86 → **R$ 712,79**. É a primeira revisão
  registada nesta sequência de voltas para o dia da
  alegada falha da manhã de 14/12; a revisão é
  pequena (0,013% da quantidade) e para cima, o que
  não confirma nem refuta a alegação — liquidação
  diária agregada não resolve uma janela de horas.
  A fonte staging única da alegada confirmação
  oficial do BCB continua única e sem corroboração
  localizada; a alegação segue **não verificada**.
- Os dias 09–13/12 relidos conferem com os valores
  já registados (ex.: 13/12, 199.137.550; 12/12,
  265.983.356; 11/12, 300.941.934).

### 2. Disponibilidade, interrupções e MED

- `PixDisponibilidadeSPI` imóvel: nov/2026 =
  **100,00000%** (mínimo normativo 99,9); out/2026
  99,99176%, set/2026 99,99100%.
- `PixInterrupcaoSPI` imóvel: 1 registo TOTAL "-",
  janela de três meses vazia. A divulgação de
  janeiro (janela out–dez/2026) segue sendo a
  verificação decisiva sobre 14/12.
- **Lacuna da ronda 297 fechada:**
  `EstatisticasFraudesPix (Database='')` voltou a
  responder (HTTP 200) nesta leitura. Último mês
  segue **out/2026**: 4.072.588 contestados,
  350.127 aceitos, 3.722.461 rejeitados, valor
  aceito R$ 775,54 mi, percentual de devolução
  11,38% — sem nov/2026, esperado ~28/12/2026
  (30 dias após o fim do mês, §10.88). Set/2026
  relido: 3.746.627 contestados, 274.793 aceitos,
  devolução 14,50%.
- Fontes secundárias relidas nesta ronda repetem
  jan–out/2026 já registados (31,67 mi contestados;
  R$ 855,1 mi devolvidos de R$ 6,49 bi aceitos,
  13,18%) e o quadro MED 2.0 / IN BCB 766 já
  documentado (§10.15 e seguintes); nenhum valor
  novo nelas.

### 3. Lição para o BankProof

A revisão de 14/12 é o caso concreto da regra que
a §10.93 desenhou para o SGS: série pública sem
cópia as-first-published muda debaixo da citação.
Quem citou 253.104.957 às 04h45 e quem cita
253.138.192 às 09h50 citam "o mesmo" dia com
números diferentes, e nenhum dos dois payloads
carrega vintage, motivo da revisão ou carimbo de
extração. Um objeto de prova verificável precisa
declarar, por valor, o instante de coleta e o
hash do payload coletado — sem isso, uma revisão
legítima de 0,013% é indistinguível, para quem
verifica depois, de um erro de transcrição de quem
citou. O mesmo vale para o MED: a lacuna HTTP 403
fechou sem aviso; só o registo datado da falha
impede ler a ausência de leitura como ausência de
mudança.

Fontes desta ronda:

- BCB/Olinda, coleta direta 16/12/2026:
  `SPI/PixLiquidadosAtual` (10 dias mais recentes;
  último dia 15/12/2026: 270.514.339 transações,
  R$ 170,58 bi, média R$ 630,59; 14/12/2026
  revisado para 253.138.192, média R$ 712,79),
  `SPI/PixDisponibilidadeSPI` (nov/2026 =
  100,00000%), `SPI/PixInterrupcaoSPI` (1 registo
  TOTAL "-"), `Pix_DadosAbertos/
  EstatisticasFraudesPix (Database='')` (HTTP 200;
  último mês out/2026: 4.072.588 contestados,
  350.127 aceitos, devolução 11,38%).
- Buscas de 16/12/2026 por MED/SPI em dez/2026:
  fontes secundárias repetem jan–out/2026 e o
  quadro MED 2.0 / IN BCB 766 já registados; fonte
  staging de 14/12 segue única e sem corroboração
  da alegada confirmação oficial.
- Log da ronda: `docs/research/2026-12-16-round-307.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (a) Dia novo na série
diária primária (15/12/2026, 270.514.339
transações, R$ 170,58 bi, média R$ 630,59);
(b) valor alterado versus a coleta anterior —
14/12/2026 revisado de 253.104.957 para
253.138.192 transações (+33.235), média
R$ 712,86 → R$ 712,79; (e) fechamento da lacuna
de leitura do MED da ronda 297 (HTTP 403 →
HTTP 200, último mês out/2026 confirmado na fonte
primária). Não é fato novo: disponibilidade
nov/2026 e interrupções imóveis, MED sem nov/2026,
números secundários jan–out/2026 repetidos. Esta
ronda pode ser proposta para upload nomeando estes
fatos, a partir de clone limpo sincronizado com
origin/main e respeitando as exclusões permanentes.

## 10.95 Vigésima nona volta Drex/tokenização (dez/2026): nenhum relatório da fase 2 localizado; o 3º Encontro do GTT da CVM decorre hoje (16/12, 9h–13h) e fonte nova nos docs dimensiona o perímetro que a tokenização herdaria — mercado regulado de R$ 57,18 tri no 3º tri/2026 (Boletim Econômico da CVM, via imprensa) — e separa token de direito de acionista

**Estado em 16/12/2026 ~10h13 -03.** Buscas pt/en
(Drex relatório fase 2/tokenização; CVM GTT
16/12/2026; Brazil Drex dezembro 2026) não
localizaram relatório da fase 2 nem anúncio novo
do BCB depois da §10.92. O 3º Encontro com o
Mercado do GTT da CVM está a decorrer nesta
manhã (16/12, 9h–13h, híbrido, transmissão no
canal da CVM); à hora desta ronda ainda não há
resultado publicado localizado — fica para a
próxima volta. A ausência nas buscas fica
registada como verificação com hora, não como
prova de que nada foi publicado.

### Fonte nova: o tamanho do perímetro e o limite do token

Fonte independente nova nos docs, lida
diretamente em 16/12/2026 (BitNotícias, matéria
de véspera do encontro, sem autor individual
visível na leitura). Material ausente dos docs:

1. **Perímetro regulado dimensionado.** Citando o
   Boletim Econômico da CVM do 3º trimestre de
   2026 (primário não relido nesta ronda): valor
   total estimado do mercado regulado de
   R$ 57,18 tri ao fim de set/2026 incluindo
   nocional de derivativos; R$ 19,65 tri sem
   nocionais; fundos R$ 12,17 tri; capitalização
   acionária R$ 5,24 tri; 93.426 registos ativos
   de participantes selecionados; emissões
   jan–set/2026 de R$ 708,2 bi. Para o BankProof:
   qualquer prova sobre ativo tokenizado declara
   `perimeter_state` — se o denominador inclui
   nocional, fundos e derivativos ou só o ativo
   subjacente; "mercado de R$ 57 tri" e "mercado
   de R$ 19,65 tri" são o mesmo mercado com
   perímetros diferentes, e um rácio sem perímetro
   declarado não é verificável.
2. **Token não é direito de acionista.** A matéria
   regista, em termos gerais, que a existência de
   representação tokenizada de uma ação não
   garante por si só os mesmos direitos
   económicos, políticos e jurídicos de um
   acionista tradicional — dependem da estrutura
   de emissão, custódia e regulamentação de cada
   produto. Confirma por via nova a separação já
   registada (transferência do token ≠
   transferência do título, §10.89) e pede campo
   próprio: `rights_bundle_state` (quais direitos
   o token carrega, quais ficam no registo
   tradicional, quem os exerce).
3. **Capacidade de supervisão como variável.**
   Especialista citado (ex-procurador do BC,
   opinião atribuída, não dado primário) aponta
   autarquia com pouco menos de 600 servidores
   para esse perímetro, com custo em tempo de
   análise e seletividade da fiscalização; as
   frentes do GTT incluem infraestrutura para
   acompanhar operações em DLT, cibersegurança e
   novos modelos de supervisão. Para o BankProof:
   `supervisor_capacity_state` não é premissa
   gratuita — uma prova desenhada para ser
   verificada por máquina, sem leitura humana
   caso a caso, é resposta a uma restrição real
   de capacidade, não preferência estética.
4. **Volume tokenizado alegado, não verificado.**
   Executivo de plataforma estrangeira citado
   afirma volume de ações tokenizadas acima de
   US$ 10 bi até 09/12/2026 e mais de 17 milhões
   de transações on-chain desde 24/08/2026, com
   previsão sobre agentes de IA até ao fim de
   2027. Alegação de parte interessada, sem
   fonte primária relida: registada como alegação
   datada, não como facto; nenhum número dela
   entra em cálculo dos docs.

Limite da fonte: imprensa especializada de
criptoativos, sem autor visível, números da CVM
citados de segunda mão e alegações de executivos
sem verificação independente. Serve como fonte
nova do dimensionamento e da separação
token/direitos, não como fonte primária da CVM
nem do BCB. Nenhuma alegação sobre solvência de
instituição nomeada foi feita ou registada.

### Referências desta seção

- BitNotícias (dez/2026), "CVM se reúne amanhã
  para debater o futuro das ações tokenizadas no
  Brasil em mercado de R$ 57 trilhões", lido
  diretamente em 16/12/2026 —
  https://bitnoticias.com.br/regulacao/b3-cvm-tokens-acoes-entidades-setor/
  (fontes citadas pela matéria: Boletim
  Econômico da CVM, 3º tri/2026; Ofício Circular
  CVM/SEP nº 8/2026; declarações de executivos e
  de especialista — nenhum destes textos relido
  na fonte primária nesta ronda).
- Buscas de 16/12/2026 por Drex/tokenização e
  CVM GTT: sem relatório da fase 2 nem anúncio
  novo localizado; encontro do GTT a decorrer
  9h–13h, resultado ainda não localizado à hora
  da ronda.
- Log da ronda: `docs/research/2026-12-16-round-308.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (c) Fonte independente
nova nos docs (BitNotícias, dez/2026) com
material ausente: dimensionamento do mercado
regulado no 3º tri/2026 com e sem nocional de
derivativos (R$ 57,18 tri / R$ 19,65 tri, via
Boletim Econômico da CVM citado), separação
token ≠ direitos de acionista
(`rights_bundle_state`) e capacidade de
supervisão como variável de desenho. Não é fato
novo: ausência de relatório da fase 2 nas buscas,
encontro do GTT já registado e estado do Drex
repetido. Esta ronda pode ser proposta para
upload nomeando estes fatos, a partir de clone
limpo sincronizado com origin/main e respeitando
as exclusões permanentes.

## 10.96 Trigésima volta SGS (dez/2026): agregados imóveis em out/2026, sem nov/2026 nem revisão; o fato novo é a camada cliente que se forma sobre a troca SOAP→OData — catálogo OData v4 com metadados onde o REST não os tem, cache com intervalos de cobertura e revalidação de cauda, e truncamento silencioso como risco de citação

**Estado em 16/12/2026 ~14h13 -03.** Coleta direta
na API do BCB (HTTP 200 nas sete séries): os
estoques de fim de período seguem a terminar em
out/2026 — M1 (27791) 650.687.929, M2 (27810)
7.910.949.081, M3 (27813) 14.266.116.876, M4
(27815) 16.173.898.265, base restrita (1788)
438.019.276 (R$ mil), K (7534) 1,47 em set e
out/2026, M1 dessazonalizado (27841) ainda
set/2026 em 650.724.890. Sem valor de nov/2026,
sem revisão dos valores registados na §10.93 —
re-verificação, não fato novo.

### Fontes novas: três clientes, três estados que a citação precisa declarar

Fontes independentes novas nos docs, lidas
diretamente em 16/12/2026:

1. **bcb-mcp 0.2.1 (PyPI, ficheiros publicados
   15/12/2026).** Servidor MCP em Python,
   contrapartida do pacote R GetBCBData. Declara
   três origens públicas distintas: REST de séries
   (`api.bcb.gov.br`), catálogo OData v4 do SGS
   (`www3.bcb.gov.br/sgspub/rest/odata`) e Olinda
   OData para o Focus. Isto refina a §10.93: o
   REST de observações não tem endpoint de
   metadados, mas o catálogo OData v4 é pesquisável
   ao vivo (nomes em português) e devolve nome,
   unidade, frequência e fonte — metadado existe,
   só não na mesma interface que a observação.
   Para o BankProof: `metadata_source` passa a
   distinguir `rest_observation` de
   `odata_catalog`, e uma citação que junta valor
   REST com unidade do catálogo declara as duas
   origens e os dois instantes.
2. **Cache como parte do dado citado.** O mesmo
   cliente guarda cada consulta em parquet,
   acompanha intervalos de cobertura (pedir
   2010–2024 tendo 2015–2024 baixa só 2010–2014),
   revalida a cauda (últimos 3 dias, no máximo a
   cada 60 min por omissão) quando o pedido chega
   ao presente, e limita datas futuras a hoje para
   não marcar como guardado o que ainda não existe.
   Revisões do BCB só aparecem dentro dessa janela
   de revalidação. Para o BankProof:
   `cache_state` (cobertura, idade da cópia,
   janela de revalidação) entra no bloco de
   proveniência da §10.93 — dois leitores com o
   mesmo código de série podem estar a citar
   cópias de idades diferentes, e a diferença é
   invisível sem esse campo.
3. **Truncamento e transformação declarados ou
   não.** O cliente limita por omissão a 1.000
   observações por série e oferece transformações
   (`diff`, `pct_change`, `yoy`, `acc12m`,
   `index100`) e reamostragem no mesmo caminho da
   recolha. Uma série diária longa citada a partir
   daí pode vir cortada ou já transformada sem que
   o número o denuncie. Para o BankProof:
   `truncation_state` (limite aplicado, linhas
   devolvidas vs existentes) e o `derived` por
   campo da §10.93 estendem-se a qualquer
   transformação do cliente, não só às do autor.
   O dicionário curado de 151 séries com aliases
   PT/EN é outra camada de seleção: série fora do
   dicionário só aparece pela pesquisa ao catálogo,
   pelo que `dictionary_state` (curado vs catálogo
   completo) também é perímetro.
4. **GetBCBData (R, README lido diretamente).**
   Descreve o acesso ao SGS como API OData v4
   oficial, com portal e documentação Swagger
   (`www3.bcb.gov.br/sgspub/rest/swagger-ui/`),
   pesquisa ao catálogo com filtros de estado,
   frequência e recência, consulta de metadados
   sem baixar observações, cache com TTL opcional
   e inspeção/limpeza, descarga paralela e
   reintentos com erro por série sem abortar o
   lote. A página Swagger foi pedida nesta ronda e
   respondeu sem texto extraível — limite
   registado, documentação primária da API nova
   continua por ler diretamente.
5. **Análise Macro (atualizado 12/12/2026, código
   reexecutado com python-bcb 0.5.0).** Mostra o
   caminho Python estabelecido: `sgs.get()` por
   código e período, data mensal no dia 1 do mês
   de referência (confirma a §10.93 por via nova),
   conversor de moedas por raspagem (277 moedas
   no teste de dez/2026 — raspagem, não API, com a
   fragilidade que isso implica) e OData por
   `describe()` de endpoints antes da consulta.
   Para o BankProof: `access_mode` distingue API
   de raspagem; dado raspado não tem contrato de
   esquema e a citação deve dizê-lo.

Limite das fontes: páginas de projeto e artigo de
uso, não documentação primária do BCB; números de
uso/desempenho são dos próprios projetos. Nenhuma
alegação sobre solvência de instituição nomeada
foi feita ou registada.

### Referências desta seção

- bcb-mcp 0.2.1 (2026), página do projeto no PyPI,
  ficheiros publicados 15/12/2026, lida diretamente
  em 16/12/2026 — https://pypi.org/project/bcb-mcp/
- GetBCBData (msperlin), repositório e README,
  lidos diretamente em 16/12/2026 —
  https://github.com/msperlin/GetBCBData
- Análise Macro (2026), "Dados do Banco Central
  com Python: SGS, FOCUS e OData", atualizado
  12/12/2026, lido diretamente em 16/12/2026 —
  https://analisemacro.com.br/economia/indicadores/coletando-dados-do-banco-central-com-python/
- BCB/SGS, coleta direta 16/12/2026: séries 27791,
  27810, 27813, 27815, 1788, 7534, 27841, todas
  HTTP 200, valores idênticos aos da §10.93.
- Buscas de 16/12/2026 por agregados de nov/2026:
  sem valor novo localizado; páginas encontradas
  repetem definições M1–M4 já registadas.
- Log da ronda: `docs/research/2026-12-16-round-316.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (a) Publicação datada
nova desde a última volta do tema: bcb-mcp 0.2.1
no PyPI em 15/12/2026; (c) fontes independentes
novas nos docs (bcb-mcp, GetBCBData, Análise
Macro/python-bcb) com material ausente: catálogo
OData v4 pesquisável com metadados onde o REST
não os tem (`metadata_source`), cache com
intervalos de cobertura e revalidação de cauda
(`cache_state`), limite de 1.000 linhas e
transformações do cliente (`truncation_state`,
`derived`), dicionário curado vs catálogo
(`dictionary_state`) e raspagem vs API
(`access_mode`). Não é fato novo: agregados
imóveis em out/2026, K imóvel, ausência de
nov/2026 e definições M1–M4 repetidas. Esta ronda
pode ser proposta para upload nomeando estes
fatos, a partir de clone limpo sincronizado com
origin/main e respeitando as exclusões
permanentes.

## 10.97 Trigésima volta MED/SPI (dez/2026): quarta versão viva da série do MED (`969c51e7…`, 10/12 coletas) ao lado da terceira (`83157d70…`, 2/12) — 145 campos em 26 meses separam as duas; série diária ainda termina em 15/12 e disponibilidade/interrupções imóveis

Coleta direta em 16/12/2026 (~14h45–14h55 -03) dos
payloads do BCB/Olinda, comparada com a §10.94
(ronda 307, 16/12/2026 ~09h50 -03) e com o protocolo
de amostragem da §10.67/§10.73.

### 1. Quarta versão viva do MED (fato novo)

Doze coletas de `EstatisticasFraudesPix(Database='')`
em ~45 segundos alternaram entre dois hashes de
62.574 bytes e 58 meses (jan/2022–out/2026, sem
nov/2026): **10 devolveram um hash ainda não
registrado nos docs,
`969c51e7ebdd55e505916495e709d8608199c64bb11d14f552e9a29078ca4cdf`**,
e **2 a terceira versão da §10.73,
`83157d70516f…91b6625`**. Na amostragem de
14/12/2026 (§10.73) a distribuição era inversa em
espírito: `83157d70…` dominava 8/12 contra a versão
revista `4469b47f…` (4/12), que nesta janela não
apareceu — o que, como registrado antes, prova só
que ela não foi servida nesta janela, não que
desapareceu.

A versão nova é sistematicamente **menor** que a
terceira: 145 campos diferem, espalhados por 26
meses (nov/2022 a out/2026), quase todos reduções
pequenas de contagens e valores. Exemplos:
out/2026 tem 4.072.588 contestados / 350.127
aceitas / 3.722.461 rejeitadas / valor aceito
R$ 775.538.047,04 na versão nova, contra
4.072.634 / 350.133 / 3.722.501 /
R$ 775.630.551,49 na terceira — ou seja, os
números que a §10.94 registrou às 09h50 eram os
desta quarta versão, então ainda sem hash
identificado; set/2026: 3.746.627 / 274.793 contra
3.746.702 / 274.797. Na soma jan–out/2026:
31.664.589 contestados e 2.876.289 aceitas
(R$ 6.488.153.497,79 aceitos) na versão nova,
contra 31.664.778 / 2.876.323
(R$ 6.488.275.431,43) na terceira — diferença de
189 contestados, 34 aceitas e R$ 121.933,64, sem
nota de revisão localizada. Percentual de
devolução de out/2026 imóvel nas duas: 11,38%.

Para o BankProof, o ponto aperta: em ~2 dias o
mesmo endpoint serviu pelo menos quatro versões
vivas da mesma série histórica (§10.67, §10.70,
§10.73 e esta), e a versão dominante troca entre
amostragens. "O número oficial do MED" sem hash e
instante de coleta não é um valor citável — é uma
amostra de uma distribuição de versões, e duas
citações honestas no mesmo dia podem divergir em
145 campos. Um objeto de prova que cite série
pública precisa ancorar payload, hash e instante,
ou a divergência é indistinguível de erro de quem
citou (§10.94).

### 2. SPI: sem dia novo, disponibilidade imóvel

- `PixLiquidadosAtual` (2.234 dias, SHA-256
  `1d4ef1b2…` nesta coleta) ainda termina em
  **15/12/2026: 270.514.339 transações,
  R$ 170,58 bi, média R$ 630,59** — idêntico à
  §10.94; 14/12 segue revisado em 253.138.192,
  média R$ 712,79. O dia 16/12 ainda não entrou
  (esperado na coleta de 17/12). A alegação de
  falha do SPI na manhã de 14/12 continua apoiada
  numa única fonte staging, sem corroboração
  localizada — **não verificada**.
- `PixDisponibilidadeSPI` imóvel: nov/2026 =
  **100,00000%** (mínimo normativo 99,9),
  out/2026 99,99176%, set/2026 99,99100%.
- `PixInterrupcaoSPI` imóvel: 1 registo TOTAL "-",
  janela de três meses vazia. A divulgação de
  janeiro (janela out–dez/2026) segue a
  verificação decisiva sobre 14/12.
- Fonte nova nos docs (status.cielo.com.br, lida
  diretamente): intermitência pontual na geração
  de QR Pix de um participante em 16/12/2026,
  investigando às 09h57 -03 e normalizado às
  11h40 -03, afetando "Transacional (Pix)". É
  incidente de participante, não do SPI — e é
  exatamente a distinção que a disponibilidade do
  SPI, média de três meses, não faz: o usuário vê
  "Pix fora do ar" onde o índice oficial lê
  100,00000%. Um objeto de prova de disponibilidade
  precisa declarar a camada (participante vs
  infraestrutura central) ou o número certo
  responde à pergunta errada.
- Fonte nova nos docs (lucaskaram.com.br, atualizado
  15/12/2026, lida diretamente): a camada de
  rejeição por tempo — o Manual de Tempos do Pix
  manda rejeitar o Pix comum não concluído em 40
  segundos; quem rejeita por estouro de tempo no
  sistema central é o SPI (Regulamento do SPI,
  Res. BCB 195/2022, arts. 37 e 42), e o MED por
  falha não se aplica ao débito sem acerto contábil
  (Manual Operacional do DICT, item 17.1) — quem
  corrige é o próprio banco do pagador. Complementa
  a taxonomia da §10.91: rejeição, devolução,
  análise e bloqueio cautelar são estados distintos
  com responsáveis distintos, e um comprovante de
  rejeição não prova pagamento.

Fontes desta ronda:

- BCB/Olinda, coleta direta 16/12/2026:
  `Pix_DadosAbertos/EstatisticasFraudesPix
  (Database='')` (12 coletas; 10× hash
  `969c51e7…cdf`, 2× `83157d70…b6625`; diff de
  145 campos em 26 meses; out/2026 4.072.588 vs
  4.072.634 contestados), `SPI/PixLiquidadosAtual`
  (último dia 15/12/2026, 270.514.339 transações),
  `SPI/PixDisponibilidadeSPI` (nov/2026 =
  100,00000%), `SPI/PixInterrupcaoSPI` (1 registo
  TOTAL "-").
- status.cielo.com.br, incidente de 16/12/2026
  (09h57–11h40 -03) — lido diretamente.
- lucaskaram.com.br, "Pix rejeitado" (atualizado
  15/12/2026) — lido diretamente; cita Regulamento
  do SPI (Res. BCB 195/2022, arts. 37 e 42), Manual
  de Tempos do Pix e Manual Operacional do DICT
  item 17.1 (textos primários não relidos nesta
  ronda — limite registrado).
- Buscas de 16/12/2026 por MED/SPI em dez/2026:
  fontes secundárias repetem jan–out/2026 e o
  quadro MED 2.0 / IN BCB 766 já registados; fonte
  staging de 14/12 segue única.
- Log da ronda: `docs/research/2026-12-16-round-317.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (b) Valores alterados
versus a coleta anterior — quarta versão viva da
série do MED (hash `969c51e7…cdf`, 10/12 coletas,
145 campos em 26 meses abaixo da terceira versão
`83157d70…b6625`; jan–out/2026 31.664.589 vs
31.664.778 contestados), identificando a versão
que a §10.94 leu sem hash; (a) incidente datado
novo de participante (QR Pix, 16/12/2026
09h57–11h40 -03) e fonte nova de 15/12/2026 sobre
rejeição por tempo (arts. 37/42 do Regulamento do
SPI, DICT 17.1). Não é fato novo: série diária sem
16/12, disponibilidade e interrupções imóveis, MED
sem nov/2026, números secundários repetidos. Esta
ronda pode ser proposta para upload nomeando estes
fatos, a partir de clone limpo sincronizado com
origin/main e respeitando as exclusões permanentes.

## 10.98 Trigésima volta Drex/tokenização (dez/2026): a rede de tokenização da Anbima é admitida no Programa Piloto DLT da CVM (15/12/2026) com os números da primeira fase — 7.954 transações simuladas, 654 conferências sem divergência, 106 recusas automáticas — e o supervisor ganha acesso à rede; relatório da fase 2 do Drex continua não localizado

**Estado em 16/12/2026 ~15h13 -03.** Buscas pt
(Drex relatório fase 2; CVM GTT 16/12/2026;
tokenização Brasil 16/12/2026) não localizaram
relatório da fase 2 do Drex nem anúncio novo do
BCB depois da §10.95, e ainda não localizaram
resultado publicado do 3º Encontro do GTT da CVM
de hoje (9h–13h) — a ausência fica registada como
verificação com hora, não como prova de que nada
foi publicado. O fato novo da volta é datado de
ontem e vem de fonte primária lida diretamente.

### Fonte primária nova: admissão da rede da Anbima

Anbima (15/12/2026), comunicado lido diretamente
em 16/12/2026. Material ausente dos docs:

1. **Admissão e acesso do supervisor.** A rede do
   Projeto-Piloto de Tokenização gerida pela
   Anbima, com mais de 50 instituições, foi
   admitida no Programa Piloto DLT da CVM; a
   autarquia passa a ter acesso à rede para
   acompanhar as movimentações dos participantes.
   Os testes continuam na MainNet (ambiente
   definitivo da rede) com simulações de emissão,
   negociação e liquidação de debêntures e fundos.
   Para o BankProof: é um modelo de supervisão por
   acesso direto ao registo (`supervisor_access_state`
   = nó/observador do supervisor dentro da rede),
   distinto de prova pública verificável por
   qualquer um sem acesso — os dois modelos
   respondem a perguntas diferentes, e uma prova
   deve declarar qual deles a sustenta.
2. **Números da primeira fase (abr–out/2026,
   TestNet).** Mais de 50 instituições em 20
   grupos, roteiro comum de dez passos: 7.954
   transações simuladas, 95 debêntures, 55 fundos
   aprovados, 170 usuários ativos; 654 conferências
   de saldos e posições sem divergências; 106
   operações recusadas automaticamente por não
   atenderem às regras definidas; liquidação
   simultânea de ativos e pagamentos validada, sem
   transações concluídas pela metade. Resultados
   preliminares, só simulações com dados e recursos
   fictícios, sem movimentação de ativos ou valores
   reais — o comunicado diz isto expressamente.
   Para o BankProof: contagens de conferência e de
   recusa são evidência de imposição de regra
   (`reconciliation_checks`, `rule_rejections`),
   mas valem dentro do perímetro simulado
   (`simulation_state` = TestNet/MainNet simulada,
   dados fictícios); transportar o número sem o
   estado de simulação seria a mesma falha de
   perímetro da §10.95.
3. **O gargalo declarado não é a tecnologia.** A
   leitura da própria Anbima: a tecnologia funcionou
   nas condições testadas; o principal desafio é
   coordenação entre instituições — padronização e
   qualidade dos dados, integração entre sistemas,
   definição de responsabilidades. Nas debêntures,
   foi preciso transformar informações das escrituras
   de emissão em dados estruturados processáveis
   pela rede; e a confiabilidade de informações
   externas (taxas e índices) foi reforçada como
   ponto crítico. Para o BankProof: a prova herda a
   qualidade da estruturação do documento-fonte
   (`structured_source_state`: quem estruturou a
   escritura, com que conferência) e a dos oráculos
   de taxa/índice — o registo consistente de um dado
   mal estruturado continua consistente e errado.
4. **Calendário.** Conclusões oficiais no relatório
   final, previsto para o 1º trimestre de 2027;
   em paralelo, o Grupo de Trabalho de Tokenização
   analisa resultados e questões regulatórias para
   propostas de adequação da regulamentação. Nada
   disto é autorização generalizada de negociação
   (limite já registado na §10.95).

### Fonte secundária nova, atribuída

Página atualizada em 16/12/2026 (brasilbitcoin.com.br,
lida diretamente) regista, sem leitura primária nesta
ronda: em 15/12/2026, infraestrutura europeia para
notas comerciais tokenizadas (mercado de cerca de
€ 300 bi, primeiras emissões previstas para esta
semana) e liberação, pela equipa da SEC, de fundo
com cotas tradicionais e tokenizadas no mesmo fundo.
Registado como alegação datada de fonte secundária,
não como facto verificado; nenhum número dela entra
em cálculo dos docs. O mesmo texto confirma o estado
já registado do Drex (plataforma de testes desligada
em 2025, sem oferta pública de títulos tokenizados).

Limites: comunicado de parte interessada (a gestora
da rede) sobre os próprios testes, sem auditoria
independente lida nesta ronda; números preliminares
e simulados; resultado do encontro do GTT de hoje e
relatório da fase 2 do Drex não localizados nas
buscas desta hora. Nenhuma alegação sobre solvência
de instituição nomeada foi feita ou registada.

### Referências desta seção

- Anbima (15/12/2026), "Rede de Tokenização da
  Anbima é admitida no Programa Piloto DLT da CVM",
  lido diretamente em 16/12/2026 —
  https://www.anbima.com.br/pt_br/imprensa/rede-de-tokenizacao-da-anbima-e-admitida-no-programa-piloto-dlt-da-cvm.htm
- Let's Money (16/12/2026), "Rede da Anbima entra no
  piloto de tokenização da CVM", lido diretamente —
  https://www.letsmoney.com.br/noticias/anbima-tokenizacao-piloto-dlt-cvm/
  (confirma os mesmos números a partir do comunicado;
  admissões de outras redes já registadas nos docs).
- brasilbitcoin.com.br, "Tokenização de ativos: o que
  é, como funciona e o caso do Drex", atualizado em
  16/12/2026, lido diretamente —
  https://brasilbitcoin.com.br/blog/tokenizacao-de-ativos/
  (itens internacionais de 15/12/2026 sem leitura
  primária nesta ronda).
- Buscas de 16/12/2026 por Drex/tokenização e CVM
  GTT: sem relatório da fase 2, sem anúncio novo do
  BCB e sem resultado do encontro de hoje localizados.
- Log da ronda: `docs/research/2026-12-16-round-318.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (a) Evento datado novo:
admissão da rede da Anbima no Programa Piloto DLT da
CVM em 15/12/2026, com acesso do supervisor à rede e
continuidade das simulações na MainNet; (c) fonte
primária nova nos docs (comunicado da Anbima,
15/12/2026) com os números da primeira fase
(7.954 transações simuladas, 654 conferências sem
divergência, 106 recusas automáticas, liquidação
simultânea sem transações pela metade) e o gargalo
declarado de coordenação/dados estruturados. Não é
fato novo: ausência de relatório da fase 2 do Drex,
encontro do GTT já registado e estado do Drex
repetido. Esta ronda pode ser proposta para upload
nomeando estes fatos, a partir de clone limpo
sincronizado com origin/main e respeitando as
exclusões permanentes.

## 10.99 Trigésima primeira volta SGS (dez/2026): agregados imóveis em out/2026; o risco de dicionário da §10.96 deixa de ser hipótese — um catálogo de cliente para agentes de IA rotula 27788–27791 como M1–M4 e 27815 como multiplicador, e a aritmética primária o refuta

**Estado em 18/12/2026 ~06h05 -03.** Coleta direta
na API do BCB (HTTP 200 nas dez séries): estoques
de fim de período ainda em out/2026, idênticos à
§10.96 — M1 (27791) 650.687.929, M2 (27810)
7.910.949.081, M3 (27813) 14.266.116.876, M4
(27815) 16.173.898.265, base restrita (1788)
438.019.276 (R$ mil), K (7534) 1,47 em set e
out/2026, M1 dessazonalizado (27841) ainda
set/2026 em 650.724.890. Nov/2026 continua
esperado ~28/12/2026; a base de nov/2026 inferida
de agregadores já registrada nos docs não entrou
no SGS. Re-verificação, não fato novo.

### Fonte nova: dicionário curado errado, medido contra o primário

A §10.96 registrou `dictionary_state` como risco:
série fora do dicionário curado só aparece pelo
catálogo. Esta rodada mediu o risco inverso e
pior — série dentro do dicionário, com rótulo
errado. O projeto aberto bcb-br-mcp (servidor MCP
do SGS para assistentes de IA, página do projeto
lida diretamente em 18/12/2026) promete números
exatos com proveniência, vindos ao vivo da API do
BCB, e o seu catálogo de "Monetary Aggregates"
lista: 1788 base monetária, "27788-27791 Money
supply M1, M2, M3, M4" e "27815 Money multiplier".

Conferência contra o primário na mesma coleta:

- 27788 é M1 em média dos dias úteis
  (638.228.514 em out/2026), não o M1 de fim de
  período; 27789 é papel-moeda em poder do público
  (334.122.529); 27790 é depósitos à vista
  (316.565.399); 27791 é o M1 de fim de período.
  Oráculo aritmético independente de qualquer
  rótulo: 334.122.529 + 316.565.399 = 650.687.928,
  o M1 publicado (650.687.929) a menos de R$ 1 mil
  de arredondamento — os três códigos são os
  componentes e o total do M1, não quatro
  agregados.
- 27815 é o M4 (16.173.898.265 R$ mil). O
  multiplicador K é a série 7534, 1,47. Um agente
  que cite "multiplicador" a partir do catálogo
  recebe um estoque de R$ 16,2 trilhões no lugar
  de um número adimensional perto de 1,5.
- Magnitudes do erro se os rótulos forem seguidos:
  "M2" via 27789 entrega 4,2% do M2 real, "M3" via
  27790 entrega 2,2%, "M4" via 27791 entrega 4,0%.
  O único erro de aparência plausível é o primeiro:
  M1 médio no lugar do M1 de fim de período difere
  só −1,9% em out/2026 — pequeno o bastante para
  passar por qualquer checagem de sanidade que não
  declare média vs fim de período.

### Lição para o BankProof

Proveniência de transporte não é proveniência de
significado. A resposta vem mesmo ao vivo da API
oficial, com código e instante — e mesmo assim
está errada, porque o mapa código→conceito vive no
cliente e ninguém o assina. Três consequências
para o bloco de proveniência das §§10.93/10.96:

1. `dictionary_state` ganha estado medido:
   `curated_unverified` vs `catalog_primary`. Rótulo
   de dicionário curado só entra numa citação depois
   de conferido contra o catálogo primário (nome,
   unidade, frequência) ou contra uma identidade
   aritmética que o rótulo implica.
2. Identidade como oráculo barato: componentes que
   somam o total, agregados aninhados
   (M1 ⊆ M2 ⊆ M3 ⊆ M4) e faixas adimensionais
   (K perto de 1,5, nunca 10^10) refutam este
   catálogo inteiro sem ler documentação nenhuma.
   É o mesmo desenho do verificador do BankProof:
   não confiar no rótulo declarado, recomputar a
   relação que ele promete.
3. O erro perigoso não é o absurdo, é o plausível:
   média vs fim de período (−1,9%) sobrevive a
   checagem de magnitude. `stock_convention`
   (média dos dias úteis / fim de período /
   dessazonalizado) é campo obrigatório da citação,
   não detalhe de rodapé — três séries distintas do
   SGS respondem por "M1 de outubro" com três
   valores diferentes.

Limite da fonte: página do projeto lida
diretamente; não foi verificado se o código em
execução usa exatamente a tabela da página, nem
versão datada do catálogo — o fato registrado é o
catálogo publicado em 18/12/2026. Nenhuma alegação
sobre solvência de instituição nomeada.

### Referências desta seção

- bcb-br-mcp (SidneyBissoli), página do projeto,
  lida diretamente em 18/12/2026 —
  https://www.skillget.dev/listings/sidneybissoli-bcb-br-mcp?lang=en
  (repositório: https://github.com/SidneyBissoli/bcb-br-mcp)
- BCB/SGS, coleta direta 18/12/2026: séries 27788,
  27789, 27790, 27791, 27810, 27813, 27815, 1788,
  7534, 27841, todas HTTP 200; valores de out/2026
  idênticos aos da §10.96 onde se sobrepõem.
- BCB, Portal de Dados Abertos, conjunto 27791-sgs
  (metadados: M1 fim de período, mensal, milhares
  de unidades monetárias correntes), consultado em
  18/12/2026 — https://dadosabertos.bcb.gov.br/dataset/27791-sgs
- Log da rodada: `docs/research/2026-12-18-round-326.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** Critério (c): fonte
independente nova nos docs (bcb-br-mcp), lida
diretamente, cujo catálogo publicado rotula errado
os códigos dos agregados (27788–27791 como M1–M4;
27815 como multiplicador), refutada nesta rodada
pela aritmética primária do SGS — primeira instância
medida do risco de dicionário da §10.96, com campos
novos (`curated_unverified`, `stock_convention`) e
identidade aritmética como oráculo. Nenhum evento
datado de 17–18/12/2026 nos agregados foi
localizado, e isso fica dito. Não é fato novo:
agregados imóveis em out/2026, K imóvel, ausência
de nov/2026 no SGS e a base de nov/2026 de
agregadores já registrada.

## 10.100 Trigésima primeira volta MED/SPI (dez/2026): quinta versão viva da série do MED (`6467cab9…`, 12/12 coletas) — contestados de jan–out/2026 sobem 10.286 e aceitas caem; série diária ganha 16 e 17/12 e revisa 15/12 para cima (+42.179)

Coleta direta em 18/12/2026 (~12h07–12h12 -03) dos
payloads do BCB/Olinda, comparada com a §10.97
(ronda 317, 16/12/2026).

### 1. Quinta versão viva do MED, desta vez uniforme (fato novo)

Doze coletas de `EstatisticasFraudesPix(Database='')`
devolveram, todas, o mesmo payload de 62.574 bytes e
58 meses (jan/2022–out/2026, ainda sem nov/2026), com
um hash ainda não registrado nos docs:
`6467cab98cc507b29110db7016ca5e9d220a5dd42639473c771b48a689ef949f`.
É a primeira amostragem uniforme registrada — na
§10.97 a janela alternava 10/2 entre a quarta versão
(`969c51e7…cdf`) e a terceira (`83157d70…b6625`) — mas
uniformidade numa janela prova só o que foi servido
nela, não convergência da série.

E não é a mesma série com outra ordem: os valores
diferem das duas versões da §10.97, e não ficam de um
lado só. Out/2026 tem 4.072.618 contestados — entre a
quarta (4.072.588) e a terceira (4.072.634) — com
350.120 aceitas, abaixo das duas (350.127 / 350.133),
3.722.498 rejeitadas e valor aceito de
R$ 775.502.103,04, R$ 35.944,00 abaixo da quarta.
Set/2026: 3.746.675 / 274.791 contra 3.746.627 /
274.793. Na soma jan–out/2026 o sinal mistura de vez:
31.674.875 contestados, **10.286 acima** da quarta
versão, com 2.876.278 aceitas (11 abaixo) e
R$ 6.488.116.823,79 aceitos (R$ 36.674,00 abaixo), sem
nota de revisão localizada. Percentual de devolução de
out/2026 imóvel: 11,38%. Limite registrado: o diff
campo a campo contra a quarta versão não foi
recalculado nesta ronda (payload anterior não
arquivado nesta frente), e o salto de jan–out não é
atribuído aqui a um mês específico.

Para o BankProof, a lição da §10.97 ganha um corolário:
a revisão silenciosa não é monotônica. Quem assumisse
"a versão nova é sistematicamente menor" — verdade da
quarta contra a terceira — erraria o sinal em dois dias.
Um objeto de prova que cite série pública não pode
carregar regra de reconciliação do tipo "aceitar se
menor/mais recente": só payload, hash e instante de
coleta ancorados distinguem revisão oficial de erro de
quem citou, e uma amostragem uniforme não dispensa o
hash — ela só esconde, naquela janela, que houve outras
versões.

### 2. SPI: dois dias novos e revisão do dia anterior

- `PixLiquidadosAtual` (2.236 dias, SHA-256
  `8d1589de…0d4d0` nesta coleta) ganha **16/12/2026:
  261.594.892 transações, R$ 149,12 bi, média
  R$ 570,03** e **17/12/2026: 261.682.294,
  R$ 160,70 bi, média R$ 614,11** (canal secundário de
  987.796 e 1.052.024 transações, respectivamente).
- **15/12 foi revisado para cima**: 270.514.339 →
  270.556.518 (+42.179 transações), total R$ 170,59 bi,
  média R$ 630,59 → R$ 630,52 — mesmo padrão da §10.94,
  em que 14/12 subira +33.235 na coleta seguinte; 14/12
  segue imóvel em 253.138.192. Ou seja: também a série
  diária é provisória no dia da publicação, e citar o
  último dia sem instante de coleta repete, em escala
  diária, o problema de versões do MED.
- `PixDisponibilidadeSPI` imóvel: nov/2026 =
  **100,00000%** (mínimo normativo 99,9), out/2026
  99,99176%, set/2026 99,99100%. `PixInterrupcaoSPI`
  imóvel: 1 registro TOTAL "-". A alegação de falha do
  SPI na manhã de 14/12 continua apoiada numa única
  fonte staging, sem corroboração localizada — **não
  verificada**; a divulgação de janeiro (janela
  out–dez/2026) segue a verificação decisiva. Relatos de
  agregadores de status e de usuários sobre 17/12 são
  camada de participante/reclamação (§10.97), sem
  comunicado do BCB sobre o SPI localizado nas buscas
  de 18/12 — não entram como evento do SPI.
- Secundários de 17–18/12/2026 repetem o já registrado:
  IN BCB 774 / Manual v7.4 (contestação do MED a partir
  de 01/03/2027), IN BCB 766, ferramenta de devolução
  de Pix enviado por engano anunciada na 29ª Reunião do
  Fórum Pix (26/11/2026) e IN BCB 793 (§10.87). Nenhuma
  regra nova do BCB sobre o MED datada de 17–18/12/2026
  foi localizada; o incidente de dados do Pix
  comunicado em 16/12/2026 está na ronda 323 (docs/11).

Fontes desta ronda:

- BCB/Olinda, coleta direta 18/12/2026 ~12h07–12h12 -03
  (host público `olinda.bcb.gov.br`, HTTP 200):
  `Pix_DadosAbertos/EstatisticasFraudesPix(Database='')`
  (12 coletas, 12× hash `6467cab9…949f`; out/2026
  4.072.618 contestados / 350.120 aceitas),
  `SPI/PixLiquidadosAtual` (2.236 dias; 17/12/2026
  261.682.294 transações; 15/12 revisado a 270.556.518),
  `SPI/PixDisponibilidadeSPI` (nov/2026 = 100,00000%),
  `SPI/PixInterrupcaoSPI` (1 registro TOTAL "-").
- Buscas de 18/12/2026 por MED/SPI de 17–18/12/2026:
  secundários repetem IN 774/766/793 e a agenda do Fórum
  Pix já registradas; agregadores de status sem
  comunicado do BCB; fonte staging de 14/12 segue única.
- Log da ronda: `docs/research/2026-12-18-round-327.md`.

**Classificação do gate (decisão de 09/12/2026, 22h08):
FATO NOVO: SIM.** (b) Valores alterados — quinta versão
viva do MED (hash `6467cab9…949f`, 12/12 coletas;
jan–out/2026 31.674.875 contestados, +10.286 contra a
quarta versão, aceitas abaixo) e 15/12 da série diária
revisado +42.179; (a) dias novos 16 e 17/12/2026 no SPI
(261.594.892 e 261.682.294 transações). Não é fato novo:
disponibilidade e interrupções imóveis, MED sem
nov/2026, secundários repetidos, relatos de participante
não verificados como evento do SPI. Esta ronda pode ser
proposta para upload nomeando estes fatos, a partir de
clone limpo sincronizado com origin/main e respeitando
as exclusões permanentes.

## 10.101 Trigésima primeira volta Drex/tokenização (dez/2026): fecha o item aberto do 3º Encontro do GTT — a CVM publica em 16/12/2026, depois da §10.98, oito propostas aprovadas automaticamente de 11 inscritas, testes em sete redes DLT desde 03/12 e primeiro relatório de seis projetos; Drex segue sem relatório da fase 2 nem anúncio novo do BCB

**Estado em 18/12/2026 ~18h -03.** A §10.98
(16/12/2026 ~15h13) registrou como não localizado o
resultado do 3º Encontro com o Mercado do Grupo de
Trabalho de Tokenização (GTT) da CVM daquele dia.
Duas publicações primárias da CVM do próprio
16/12/2026 — uma às 15h09, outra às 17h42, esta
depois da leitura da §10.98 — fecham esse item com
evidência nova. Buscas de 18/12/2026 (relatório da
fase 2 do Drex; comunicado do BCB sobre Drex/
tokenização em 17–18/12; stablecoin/SPSAV em
dezembro de 2026) não localizaram relatório da
fase 2, anúncio novo do BCB sobre o Drex nem
autorização nova de SPSAV: os secundários repetem
o estado já registrado (fases 1 e 2 encerradas,
relatório da fase 2 "em construção", sem data de
lançamento; fila SPSAV de 14/12/2026 com 120
pedidos, 118 em exame, 1 indeferido, 1 arquivado,
0 autorizados — §§ anteriores). Ausência registrada
como verificação com hora, não como prova de que
nada foi publicado.

### Fontes primárias novas: as duas notícias da CVM de 16/12/2026

1. **Oito de 11, aprovação automática, sete redes.**
   CVM (16/12/2026 17h42), lida diretamente em
   18/12/2026: o GTT registrou a aprovação
   automática de oito propostas de projetos para
   testes em redes de ativos tokenizados no
   Programa Piloto DLT, de 11 projetos inscritos;
   já há testes em andamento em sete redes DLT. O
   art. 9º da Resolução CVM 249 (publicada em
   14/10/2026) previa aprovação automática das
   propostas adequadas aos requisitos e documentos
   exigidos. Os testes começaram oficialmente em
   3 de dezembro; o período de avaliação das
   operações experimentais poderá se estender até
   3 de fevereiro (a notícia não escreve o ano
   nessa frase; o contexto é 2027, confirmado só
   pela imprensa abaixo). Ativos em teste: ações,
   debêntures, notas comerciais, cotas de fundos
   de investimento e certificados de recebíveis.
   Propostas aceitas até o momento, na lista
   oficial: ABcripto; ABFintech; ABToken
   multichain; ABToken em Stellar; ANBIMA; B3;
   BEE4 & Nuclea; CSD. A notícia não publica o
   mapa projeto→rede nem nomeia as três propostas
   não aceitas até aqui — nenhum dos dois é
   inferido nestes docs.
2. **Experimental, não real; governança, não
   mercado.** Na mesma notícia, a coordenação do
   GTT declara que a Resolução CVM 249 não criou
   um ambiente de tokenização no mercado, e sim
   uma governança para a CVM acompanhar testes já
   em funcionamento, e que são operações
   experimentais, não operações reais. O programa
   institucionaliza a participação da autarquia em
   redes e ambientes de teste do mercado para
   avaliar viabilidade técnica, operacional e
   jurídica, testar interoperabilidade, identificar
   riscos e lacunas e subsidiar propostas
   normativas. Isto confirma, por fonte primária
   do próprio regulador, o limite que a §10.98
   registrou a partir do comunicado da gestora de
   uma rede: admissão ao piloto não é autorização
   de negociação com investidores reais.
3. **Relatórios com buraco de completude
   declarado.** Ao longo dos testes, os
   participantes deverão emitir quatro relatórios;
   a CVM já recebeu o primeiro relatório de seis
   projetos participantes. Oito propostas aceitas,
   sete redes em teste, seis primeiros relatórios
   recebidos: três contagens diferentes do mesmo
   programa, na mesma notícia, sem que nenhuma
   seja erro. Os relatórios conclusivos irão ao
   Colegiado em documento final de avaliação
   (resultados, riscos, recomendações normativas
   ou legais), sob o Comitê Gestor da CVM. Das
   quatro frentes do GTT, a Regulatória e Normativa
   encerrou a missão com a resolução (proposta
   entregue no prazo de 60 dias); seguem
   Infraestrutura e Cibersegurança; Governança,
   Estudos e Articulação Institucional; e
   Supervisão de mercado.
4. **Supervisão de dentro, atas auditáveis, sem
   escolher vencedores.** A presidência da CVM
   declara, na notícia das 17h42, que a autarquia
   vai acompanhar os testes "de dentro, com acesso
   direto aos dados", que pela primeira vez todas
   as reuniões produzem atas auditáveis, que não
   escolherá vencedores de infraestrutura e que
   haverá uma "futura Resolução" além da 249 —
   **sem data na fonte primária**. A divisão de
   tecnologia financeira lista as perguntas que o
   piloto já rendeu: papel da blockchain,
   titularidade e identidade, liquidação, acesso
   de supervisão, privacidade, automação de
   contratos, recuperação de ativos e perda de
   chaves, saída de participantes, resiliência,
   criptoagilidade e interoperabilidade.
5. **O encontro em si (15h09).** CVM (16/12/2026
   15h09), lida diretamente: 3º Encontro com o
   Mercado do GTT em São Paulo, em parceria com o
   Insper, quatro painéis (estratégia regulatória;
   Piloto DLT como experimentação regulatória;
   novas possibilidades tecnológicas para
   emissores; ações tokenizadas e impactos sobre
   emissores), GTT reunindo 14 superintendências,
   gravação no canal da CVM. Nenhum número novo
   além dos da notícia das 17h42; vale como
   registro primário do evento que a §10.98 não
   tinha.

### Imprensa, rotulada como tal

BitNotícias (17/12/2026), lido diretamente, relata
do evento de 16/12 o que a primária não escreve:
nova resolução de tokenização prevista para
janeiro de 2027, sem conteúdo detalhado; cronograma
apresentado com encerramento inicial dos testes em
04/01/2027, prorrogável até 03/02, relatórios
conclusivos das gestoras até 22/02 se houver
prorrogação e relatório final ao Colegiado até o
fim daquele mês; intenção de tornar permanente a
estrutura de discussão do GTT; proposta regulatória
podendo alcançar normas, leis ou orientações.
Registrado como relato de imprensa sobre falas no
evento, **não verificado** em texto primário nesta
ronda: em particular, "janeiro de 2027" não está na
notícia oficial, que só anuncia uma futura
resolução sem data. Nenhum prazo da imprensa entra
nestes docs como prazo oficial.

### Lição para o BankProof

- **Projeto ≠ rede ≠ relatório.** Oito propostas,
  sete redes, seis primeiros relatórios: uma prova
  de solvência sobre ativos tokenizados precisa
  declarar três identificadores separados
  (`project_id`, `network_id`, `report_state`) e a
  data de cada um. Contar redes como projetos
  subestima o perímetro; contar projetos aceitos
  como projetos reportados inventa completude que
  a própria notícia nega (6 de 8).
- **Aprovação automática é checagem de
  conformidade, não de mérito.** O art. 9º da
  Resolução 249 aprova quem entrega requisitos e
  documentos. É o análogo regulatório de uma prova
  que verifica forma (assinaturas, somas, formato)
  sem verificar a verdade econômica das folhas:
  o estado a declarar é
  `admission_state = automatic_conformity`, nunca
  "aprovado pelo regulador" sem o qualificador.
  Transportar a admissão sem o qualificador é a
  mesma falha de perímetro das §§10.95/10.98.
- **Passivos fragmentados entre registros.** Se um
  mesmo emissor tiver obrigações em mais de uma
  das sete redes e ainda no registro tradicional,
  nenhuma árvore de uma rede só prova o total de
  passivos: a prova precisa de um inventário de
  registros declarado (`ledger_inventory`), com
  regra contra dupla contagem do mesmo título em
  duas redes e contra omissão da perna
  tradicional. Sem inventário, "soma das folhas
  desta rede" é um número exato sobre um perímetro
  não declarado — consistente e incompleto, como
  o dado mal estruturado da §10.98.
- **Acesso do supervisor não substitui prova
  pública, e a lista de perguntas da CVM vira
  checklist de folhas.** "De dentro, com acesso
  direto" generaliza para sete redes o modelo da
  §10.98 (`supervisor_access_state`); quem está
  fora continua sem verificar nada. E três
  perguntas oficiais têm consequência direta no
  desenho de uma folha de passivo: recuperação de
  ativos/perda de chaves (a folha sobrevive à
  troca de chave do titular? quem assina a
  recuperação?), saída de participantes (o que
  acontece às folhas de quem sai da rede no meio
  do período provado?) e criptoagilidade (a prova
  declara algoritmo e versão, para continuar
  verificável depois de uma migração?). São
  estados a declarar, não detalhes de
  implementação.

Limites: notícias do próprio regulador sobre o
próprio programa, sem os relatórios dos projetos
(não públicos nesta ronda), sem mapa projeto→rede,
sem as três propostas não aceitas nomeadas e sem
texto da futura resolução; prazos de
janeiro/fevereiro de 2027 só via imprensa, exceto
o "até 3 de fevereiro" sem ano da primária; Drex
sem relatório da fase 2 nem anúncio novo do BCB
localizados nas buscas de 18/12/2026. Nenhuma
alegação sobre solvência de instituição nomeada foi
feita ou registrada; nenhum dado real de cliente.

### Referências desta seção

- CVM (16/12/2026 17h42), "Grupo de Trabalho de
  Tokenização da CVM admite propostas de pilotos e
  já acompanha testes em sete redes DLT", lido
  diretamente em 18/12/2026 —
  https://www.gov.br/cvm/pt-br/assuntos/noticias/2026/grupo-de-trabalho-de-tokenizacao-da-cvm-admite-propostas-de-pilotos-e-ja-acompanha-testes-em-sete-redes-dlt
- CVM (16/12/2026 15h09), "CVM debate avanços da
  tokenização no 3º Encontro com o Mercado do
  GTT", lido diretamente em 18/12/2026 —
  https://www.gov.br/cvm/pt-br/assuntos/noticias/2026/cvm-debate-avancos-da-tokenizacao-no-3o-encontro-com-o-mercado-do-gtt
- BitNotícias (17/12/2026), "CVM prepara resolução
  de tokenização para janeiro e avança na
  regulamentação definitiva do tema no Brasil",
  lido diretamente (imprensa; prazos não
  verificados em primária) —
  https://bitnoticias.com.br/regulacao/cvm-11-propostas-tokens-sete-redes/
- Buscas de 18/12/2026 por relatório da fase 2 do
  Drex, comunicado do BCB de 17–18/12/2026 e
  stablecoin/SPSAV: sem relatório, sem anúncio
  novo e sem autorização nova localizados;
  secundários repetem o estado já registrado.
- Log da ronda: `docs/research/2026-12-18-round-328.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** (a) Publicações datadas
novas desde a §10.98: as duas notícias primárias da
CVM de 16/12/2026 (15h09 e 17h42) com oito de 11
propostas aprovadas automaticamente, testes em sete
redes DLT desde 03/12, quatro relatórios devidos e
primeiro relatório de seis projetos já recebido;
(e) fechamento, com evidência primária, do item
aberto da §10.98 sobre o resultado do 3º Encontro
do GTT; (c) confirmação primária do regulador de
que o piloto é experimental e não criou ambiente
de mercado, limite antes apoiado no comunicado de
uma gestora de rede. Não é fato novo: ausência de
relatório da fase 2 do Drex, estado do Drex e fila
SPSAV repetidos, prazos de janeiro/fevereiro de
2027 só via imprensa. Esta ronda pode ser proposta
para upload nomeando estes fatos, a partir de clone
limpo sincronizado com origin/main e respeitando as
exclusões permanentes.

## 10.102 Trigésima segunda volta SGS (jan/2027): nov/2026 entra na série — e out/2026 é REVISADO em quase todos os agregados; o valor primário também é uma vintage

**Estado em 01/01/2027 ~06h10 -03.** Coleta direta
na API do BCB (HTTP 200 nas dez séries). Duas
mudanças contra a coleta da §10.99 (18/12/2026):

1. **Mês novo (nov/2026), estoques de fim de
   período, R$ mil:** M1 (27791) 665.663.148;
   M2 (27810) 7.936.297.564; M3 (27813)
   14.258.587.167; M4 (27815) 16.201.012.111;
   base restrita (1788) 442.340.506; K (7534)
   1,47; M1 médio (27788) 642.127.770; M1
   dessazonalizado (27841) 664.539.409 — a série
   dessazonalizada, parada em set/2026 na
   §10.99, avança dois meses de uma vez.
2. **Revisão de out/2026** (valor coletado em
   18/12/2026 → valor coletado hoje): M1
   650.687.929 → 647.965.584 (−2.722.345;
   −0,42%); M2 7.910.949.081 → 7.911.096.657
   (+147.576); M3 14.266.116.876 →
   14.259.857.382 (−6.259.494); M4
   16.173.898.265 → 16.164.082.202
   (−9.816.063); base restrita imóvel em
   438.019.276; K de out/2026 1,47 → 1,46;
   M1 médio de out/2026 638.228.514 →
   635.506.169; M1 dessazonalizado de set/2026
   650.724.890 → 650.315.260. Componentes do
   M1 de out/2026 também revisados: papel-moeda
   em poder do público (27789) 334.122.529 →
   334.361.363; depósitos à vista (27790)
   316.565.399 → 313.604.221.

Oráculo aritmético da §10.99 reexecutado sobre
os valores novos: 346.712.442 + 318.950.706 =
665.663.148, o M1 de nov/2026 EXATO (sem o
R$ 1 mil de arredondamento da volta anterior);
334.361.363 + 313.604.221 = 647.965.584, o M1
revisado de out/2026 exato. Aninhamento
M1 ⊆ M2 ⊆ M3 ⊆ M4 vale em nov/2026. Nota de
leitura: o M3 de nov/2026 (14.258.587.167) fica
ABAIXO do M3 revisado de out/2026
(14.259.857.382) — contração mensal de
1.270.215 R$ mil no agregado, registrada como
está na série, sem interpretação adicional.

### Lição para o BankProof

A §10.99 mostrou que o rótulo do cliente pode
estar errado sobre o primário. Esta volta
mostra o complemento: o próprio primário muda
depois de citado. O "M1 de out/2026" das
§§10.96/10.99 (650.687.929) não é mais o M1 de
out/2026 (647.965.584) — diferença de −0,42%,
da mesma ordem do erro plausível média vs fim
de período que a §10.99 temia (−1,9%), e grande
o bastante para virar o K de out/2026 de 1,47
para 1,46. Consequência para o bloco de
proveniência: além de `stock_convention`, toda
citação de série temporal oficial carrega
`vintage` — a data da coleta que produziu
aquele número. Sem vintage, duas citações
corretas do mesmo mês se contradizem e nenhuma
das duas está errada; com vintage, a revisão
vira fato registrável (critério (b) do gate),
não ruído. É o mesmo desenho do snapshot do
BankProof: o objeto citado é o par
(valor, instante da coleta), nunca o valor só.

### Referências desta seção

- BCB/SGS, coleta direta 01/01/2027: séries
  27788, 27789, 27790, 27791, 27810, 27813,
  27815, 1788, 7534, 27841, todas HTTP 200;
  valores brutos guardados no registro interno
  da rodada (bp-round336).
- Coleta anterior comparada: §10.99 e log
  `docs/research/2026-12-18-round-326.md`
  (18/12/2026).
- Log da rodada: `docs/research/2027-01-01-round-336.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** Critérios (a) e (b):
(a) mês novo nov/2026 publicado no SGS com os
estoques acima, e a série dessazonalizada
avançando de set para nov/2026; (b) out/2026
revisado contra a coleta de 18/12/2026 em M1,
M2, M3, M4, K, M1 médio, M1 dessazonalizado e
nos dois componentes do M1 (base restrita
imóvel). Não é fato novo: o método de coleta e
o oráculo aritmético, reexecutados sem mudança
de desenho. Esta rodada pode ser proposta para
upload nomeando estes fatos, a partir de clone
limpo sincronizado com origin/main e
respeitando as exclusões permanentes.

## 10.103 Trigésima segunda volta MED/SPI (jan/2027): o MED ganha nov/2026 (59 meses) e revisa out/2026 para baixo; 18/12/2026 é o novo recorde diário do Pix — 331.309.578 transações, R$ 220,68 bilhões — confirmado no primário

Coleta direta BCB/Olinda em 01/01/2027 ~18:06 -03, só
fontes primárias, comparada à §10.100 (rodada 327,
18/12/2026).

### MED (EstatisticasFraudesPix)

- Sexta versão viva da série: hash SHA-256
  `d97bd372…3db5f0`, 63.660 bytes, uniforme em 6/6
  coletas desta rodada — contra `6467cab9…949f`,
  62.574 bytes, da §10.100.
- (a) Mês novo: nov/2026 entra na série, que passa a
  59 meses (jan/2022–nov/2026). Nov/2026: 3.625.347
  Pix contestados, 342.002 contestações aceitas,
  3.283.345 rejeitadas; valor dos aceitos
  R$ 961.705.904,16; devolvidos integralmente
  R$ 156.576.335,99 e parcialmente R$ 65.987.659,57;
  residual não devolvido R$ 275.475.323,01;
  percentual de devolução 23,14% — bem acima dos
  11,37% de out/2026 na mesma vintage, diferença a
  acompanhar nas próximas vintages antes de qualquer
  leitura estrutural (mês recente tende a concentrar
  devoluções já processadas sobre aceitos ainda
  parciais).
- (b) Revisão para baixo, na direção oposta à da
  §10.100: out/2026 contestados 4.072.618 →
  4.072.269 (−349), aceitas 350.120 → 349.937
  (−183), percentual de devolução 11,38% → 11,37%.
  Jan–out/2026 contestados 31.674.875 → 31.674.027
  (−848). Confirma a lição da §10.100: a revisão
  silenciosa não é monotônica em nenhuma direção;
  só o par (payload, instante da coleta) distingue
  revisão oficial de erro de citação.

### Série diária do SPI (PixLiquidadosAtual)

- (a) Novo recorde diário histórico, confirmado no
  primário: 18/12/2026 com 331.309.578 transações e
  R$ 220.675.354,87 mil (R$ 220,68 bilhões),
  superando o recorde anterior de 04/12/2026
  (330.506.576 transações, R$ 188,19 bilhões). O
  valor circulou em secundárias (Agência Brasil,
  21/12/2026: 331,3 milhões, R$ 220,7 bilhões) e
  confere com o primário nos dois campos.
- (a) A série ganha os dias 18–31/12/2026 (último
  dia: 31/12/2026, 252.136.776 transações,
  R$ 63,45 bilhões).
- (b) 17/12/2026 revisado para cima outra vez:
  261.682.294 → 261.724.110 transações (+41.816),
  R$ 160,70 → R$ 160,71 bilhões — o mesmo padrão de
  revisão pós-publicação de 15/12 na §10.100. A
  série diária é provisória também nos dias
  seguintes, não só no dia da publicação.
- Hashes desta coleta: PixLiquidadosAtual
  `d1a6f648…0d1`, PixDisponibilidadeSPI
  `12793fe2…8ef`, PixInterrupcaoSPI `e7c56a88…5d2`.

### Disponibilidade e interrupções

- Nesta coleta, o endpoint PixDisponibilidadeSPI
  termina em out/2026 (99,99176%, mínimo normativo
  99,9%): nov/2026 ainda não consta da série mensal
  do endpoint. Nenhum valor novo de disponibilidade
  é registrado nesta rodada.
- Interrupções imóveis: um único registro TOTAL
  "-", como em todas as voltas desde a §10.97.

### Referências desta seção

- BCB/Olinda, coleta direta 01/01/2027 ~18:06 -03:
  `Pix_DadosAbertos/EstatisticasFraudesPix(Database='')`
  (6 coletas, HTTP 200, hash único), `SPI/PixLiquidadosAtual`,
  `SPI/PixDisponibilidadeSPI`, `SPI/PixInterrupcaoSPI`
  — todos HTTP 200; payloads brutos no registro
  interno da rodada (bp-round337).
- Coleta anterior comparada: §10.100 e log
  `docs/research/2026-12-18-round-327.md`.
- Secundária conferida contra o primário: Agência
  Brasil (21/12/2026), recorde diário de 18/12/2026.
- Log da rodada: `docs/research/2027-01-01-round-337.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** Critérios (a) e (b):
(a) mês novo do MED (nov/2026), recorde diário novo
de 18/12/2026 e dias 18–31/12/2026 novos na série do
SPI; (b) out/2026 do MED e 17/12/2026 da série
diária revisados contra a coleta de 18/12/2026.
Não é fato novo: interrupções imóveis e a ausência
de nov/2026 no endpoint de disponibilidade. Esta
rodada pode ser proposta para upload nomeando estes
fatos, a partir de clone limpo sincronizado com
origin/main e respeitando as exclusões permanentes.

## 10.104 Trigésima segunda volta Drex/tokenização (jan/2027): o BCB entra como observador no Piloto DLT da CVM por determinação do STF (ADI 7791) — fórum permanente CVM–BC até 15/01/2027; testes sobem de sete para oito redes e o primeiro relatório chega dos oito projetos; a página do Piloto Drex segue imóvel, com o relatório da fase 2 "em construção"

**Estado em 02/01/2027 ~00:07 -03.** A volta
anterior do tema (§10.101, 18/12/2026) fechou o
item do 3º Encontro do GTT com as duas notícias da
CVM de 16/12/2026. Uma terceira notícia primária
da CVM, de 22/12/2026 17:31 — posterior àquela
leitura — muda o arranjo institucional da
tokenização regulada no Brasil, e a página oficial
do Piloto Drex, relida ao vivo nesta rodada, segue
sem nenhuma alteração de estado.

### Fonte primária nova: CVM, 22/12/2026 17:31

1. **O BC entra no GTT como observador.** CVM
   (22/12/2026 17:31), lida diretamente nesta
   rodada: o Grupo de Trabalho de Tokenização
   "receberá a colaboração do Banco Central do
   Brasil"; a autoridade monetária indicará
   técnicos com acesso, como observadores, aos
   ambientes de experimentação aprovados para o
   Piloto DLT CVM e aos documentos recebidos e
   produzidos pelas superintendências envolvidas.
   O objetivo declarado é o BC ajudar a equipe
   técnica da CVM na regulação de ativos
   tokenizados, sobretudo nas matérias de sua
   competência. Observador não aprova nem rejeita
   projeto — o papel é de acompanhamento e leitura,
   não de autorização.
2. **Fórum permanente por ordem judicial, com
   prazo.** Na mesma notícia: no âmbito da ADI
   7791, o ministro Flávio Dino (STF) determinou
   a instituição, até 15 de janeiro de 2027, de um
   fórum permanente entre CVM e BC para coordenar
   a supervisão da tokenização e de criptoativos;
   as duas instituições estão em tratativas para
   formalizá-lo no contexto do Acordo de
   Cooperação Técnica (ACT) já existente. É a
   primeira vez, neste fio de voltas, que a
   coordenação CVM–BC sobre tokenização ganha
   prazo externo e nome de processo — não é
   anúncio de produto nem de lançamento do Drex.
3. **Prazo do próprio GTT.** Portaria do
   presidente da CVM: o GTT funcionará até o fim
   do prazo de 150 dias contados da publicação da
   Resolução CVM 249, de 13/10/2026, prorrogável
   por mais 30 dias pela Presidência, mediante
   solicitação fundamentada da coordenação.
4. **Dois valores mudaram contra a §10.101.**
   Contra o balanço de 16/12/2026 (testes em sete
   redes; primeiro relatório de seis projetos), a
   notícia de 22/12/2026 registra testes em
   andamento em **oito redes DLT** e o primeiro
   relatório já recebido de **oito projetos**
   participantes. As oito propostas aceitas são as
   mesmas já listadas (ABCripto, ABFintech,
   ABToken multichain, ABToken em Stellar, ANBIMA,
   B3, BEE4 & Nuclea, CSD), os testes começaram
   oficialmente em 03/12/2026 e cada participante
   deverá emitir quatro relatórios.

### O Drex em si: página oficial imóvel na virada do ano

Página oficial do Piloto Drex (BCB), relida ao
vivo em 02/01/2027 ~00:06–00:07 -03: títulos
"Fase 2 (Encerrada)" e "Fase 1 (Encerrada)";
"Relatório do Piloto Drex fase 2 (em construção)"
— ainda não publicado; nenhuma menção a fase 3, a
data de lançamento (a palavra "lançamento" não
aparece) ou a gravames; notícias relacionadas
continuam sendo as de 2023–2024 e nenhuma data de
atualização é exibida. Buscas desta rodada por
anúncio novo do BCB sobre Drex/nova fase em
dez/2026–jan/2027 não localizaram nenhum: os
secundários mais recentes (28–31/12/2026) repetem
o estado já registrado — plataforma de testes
desligada em nov/2025 segundo a imprensa, sem
confirmação em publicação do BCB localizada até
aqui, e retomada tratada como expectativa de
fontes de mercado para 2027, não como cronograma
oficial. Ausência registrada como verificação com
hora, não como prova de que nada foi publicado.

### Implicação para o objeto de prova

- **A evidência pública sobre tokenização está
  sendo produzida no piloto da CVM, não no Drex.**
  Com o BC dentro como observador, os quatro
  relatórios por participante do Piloto DLT passam
  a ser lidos também pela autoridade monetária —
  quando publicados, são candidatos a fonte
  primária de evidência sobre liquidação
  tokenizada, na mesma disciplina de citação
  verificável das séries do Pix/SGS.
- **Nada muda na regra de não depender do Drex.**
  Sem relatório da fase 2, sem fase nova anunciada
  e sem data, o Drex continua não sendo fonte de
  dados nem objeto de prova disponível; o desenho
  do BankProof segue ancorado em Pix, SGS e
  demonstrações públicas — o fórum CVM–BC é um
  fato de governança a acompanhar (prazo
  15/01/2027), não uma entrega.

### Referências desta seção

- CVM (22/12/2026 17:31), "Grupo de Trabalho de
  Tokenização da CVM terá colaboração do Banco
  Central", gov.br/cvm — lida diretamente nesta
  rodada (02/01/2027).
- BCB, página oficial do Piloto Drex
  (`bcb.gov.br/estabilidadefinanceira/piloto-drex`),
  relida ao vivo em 02/01/2027 ~00:06–00:07 -03.
- Secundários conferidos contra os primários:
  Livecoins (22/12/2026); Veritum (dez/2026);
  Controle Cripto (28/12/2026); HotBrains
  (30/12/2026); Quasight (31/12/2026).
- Log da rodada: `docs/research/2027-01-02-round-338.md`.

**Classificação do gate (decisão de 09/12/2026,
22h08): FATO NOVO: SIM.** Critérios (a) e (b):
(a) comunicado oficial novo da CVM de 22/12/2026
(colaboração do BC no GTT; fórum permanente
CVM–BC por determinação do STF na ADI 7791, com
prazo de 15/01/2027; prazo de 150+30 dias do GTT);
(b) valores alterados contra o balanço de
16/12/2026 — testes de sete para oito redes e
primeiro relatório de seis para oito projetos.
Não é fato novo: a página do Piloto Drex imóvel
(relida ao vivo, sem alteração de estado) e a
ausência de anúncio novo do BCB sobre o Drex.
Esta rodada pode ser proposta para upload
nomeando estes fatos, a partir de clone limpo
sincronizado com origin/main e respeitando as
exclusões permanentes.
