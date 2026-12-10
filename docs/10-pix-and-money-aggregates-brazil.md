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
  `docs/research/2026-12-09-round-71.md`).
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
  `docs/research/2026-12-09-round-72.md`).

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
| 09/12/2026, 20h37 | **Oitava volta: página oficial re-verificada ao vivo** — imóvel desde 08/12, 15h37, quarta leitura seguida sem alteração de texto, contagem ou estrutura; primeira carga com erro, 1 recarregamento (como na ronda 62); data de cabeçalho de 19/11/2026 (JornalBits) **não confirmada pela 2ª vez**; sem aviso sobre golpes de falso "Drex"; testemunha independente do estado da página em 20/11/2026 (Investidor10: fases encerradas, relatório da fase 2 "em construção"); substitutivo do PL 4.212/2025 com o seu conteúdo (retira aprovação legislativa por etapa; transparência e auditorias; coexistência com o papel-moeda; proibição de discriminação; acesso a dados só por ordem judicial) — **data da aprovação na CDE contestada** (10/06 vs 12/06; 10/06/2026 foi quarta-feira, não terça); texto original do PL 3.341/2024 (7 artigos) e o trecho de acesso do BCB a dados suprimido; API da Câmara indisponível pela 6ª vez; piloto DLT da CVM com prazo de 60+30 dias e lista completa dos 11 proponentes (incl. Real Price e Registro de Imóveis do Brasil); Resolução BCB 584/2026 (trava de 24h, > US$ 10 mil; vigência 01/01/2027) como adjacência; TCU 7ª busca sem registo do relatório semestral | §10.32; BCB (página oficial, lida diretamente); Investidor10 (20/11/2026); Cointelegraph Brasil (10/06/2026); Crypto Adventure (15/06/2026); gncrypto (15/06/2026); Cointelegraph (out/2024); Cripto.press (Livecoins, 05/12/2026); BitNotícias (06/12/2026); VPBG (11/09/2026) |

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
  podem ser citadas no `BankProofChallenge.lean` (ou na sua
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
  citadas no `BankProofChallenge.lean` (ou na sua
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
`BankProofChallenge.lean` pode enunciar a partição dos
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
  (+32.820); Total R$ 187.595.221,40 → R$ 187.602.126,52
  (+R$ 6.905,12); média R$ 641,75 → R$ 641,70. É a **segunda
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
| BCB/SGS — agregados monetários (M1 27791, M2 27810, M3 27813, M4 27815, base 1788, K 7534) | Mensal, ~4 semanas de lag | out/2026 (publicado 27/11/2026); M1 R$ 650,7 bi | **FRESH** (dentro da cadência; próxima divulgação esperada 28/12/2026, 11:30 GMT — data confirmada por fonte secundária, MQL5, ronda 70) | 09/12/2026 21:40 UTC (re-coleta SGS API, séries 27791/27810/27813/27815/1788/7534 + médias e coeficientes; oitava coleta idêntica) |
| BCB/Olinda — MED, `EstatisticasFraudesPix` (58 meses, jan/2022–out/2026) | Mensal, 30 dias após o fim do mês | out/2026; série revisada 2× em 09/12/2026 (141, depois 186 campos); **estável na re-coleta de 09/12/2026 ~19h40 -03 (0 campos revistos)** | **FRESH com revisão detetada** | 09/12/2026 (rondas 51, 61 e 71) |
| BCB/Olinda — SPI diário, `PixLiquidadosAtual` | Diária | 08/12/2026 (último dia completo); recorde 04/12/2026: 330.506.576 Pix; **sem dia novo e sem revisão na re-coleta de 09/12/2026 ~19h40 -03** | **FRESH** | 09/12/2026 (ronda 71; rondas 41 e 61 detetaram revisões diárias) |
| FGC — balancete mensal | Mensal | ago/2026 (`202608-demonstracoes-financeiras_eng`, publicado 27/10/2026) | **STALE** — 3,5 meses de silêncio | 09/12/2026 14h37–14h41 -03 (ronda 65, 4ª confirmação consecutiva) |
| FGC — censo mensal de depósitos (base 08/2026: elegíveis R$ 5,788 tri; cobertos R$ 2,774 tri; 179 instituições) | Mensal (apuramento até ao 10º dia útil do mês seguinte) | base 08/2026 | **STALE** — 3,5 meses; próxima base não será estritamente comparável (nova classificação de titularidade desde 01/11/2026) | 09/12/2026 14h37–14h41 -03 (ronda 65) |
| DASFN Pilar 3 (Olinda, recurso `pilar3`) | Trimestral (por instituição) | 9.955 recursos declarados, 247 instituições; só 15 com entradas 2026-3 | **STALE por cobertura** — o catálogo prova declarações, não entrega (HTTP 520, redirecionamento, 200+`{}` observados) | 08/12/2026 (rondas 18/35/45; `docs/03` §3.4.3) |
| Drex — relatório da fase 2 | Sem cadência publicada | Fases 1 e 2 "Encerrada"; relatório "em construção"; janela do 2º sem/2026 fechada sem entrega de gravames | **MISSING** | 09/12/2026 20h37–20h38 -03 (ronda 72) |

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
  dia: 08/12/2026, 262.983.149 Pix, R$ 137.371.920,29,
  média R$ 522,36. Dez/2026 parcial (1–8 dez) inalterado:
  2.250.052.852 Pix, R$ 1.044.686.063,14. Nov/2026
  inalterado: 7.278.057.906 Pix, R$ 3.263.348.411,10.
  Recorde diário de 04/12/2026 confirmado:
  330.506.576 Pix, R$ 188.188.204,21.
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

## 10.36 Décima volta SGS (dez/2026): nenhum mês novo nos agregados — décima coleta seguida idêntica; séries diárias da poupança paradas em 13/11, remuneração avança um dia

Fonte primária: **Banco Central do Brasil, SGS**, séries
consultadas directamente na API do BCB
(`api.bcb.gov.br/dados/serie/bcdata.sgs.{código}/dados`) em
10/12/2026, ~14h40 -03. Log completo da ronda:
`docs/research/2026-12-10-round-90.md`.

### 1. Agregados — nenhum mês novo, nenhuma revisão

A última observação de todas as séries de agregados continua
a ser **out/2026**, com os valores **idênticos aos da ronda 70** (décima coleta seguida idêntica):

| Agregado | SGS | Out/2026 (R$ mil) |
|---|---|---|
| Base monetária restrita (fim de período) | 1788 | 438.019.276 |
| M1 (fim de período) | 27791 | 650.687.929 |
| M2 (fim de período) | 27810 | 7.910.949.081 |
| M3 (fim de período) | 27813 | 14.266.116.876 |
| M4 (fim de período) | 27815 | 16.173.898.265 |
| Multiplicador K | 7534 | 1,47 |

Médias nos dias úteis (mai–out/2026), componentes e
coeficientes C/D/R1/R2/K — todos idênticos às coletas anteriores. A
última divulgação do BCB continua a ser a de 27/11/2026
(dados de outubro); nenhuma nota de imprensa nova sobre
Estatísticas Monetárias e de Crédito foi localizada nesta
ronda. A data da próxima divulgação (novembro) continua sem
confirmação oficial — a expectativa de 28/12 continua por confirmar.

### 2. M1 com ajuste sazonal — continua um mês atrás

A série 27841 continua parada em 01/09/2026 (650.724.890),
como nas rondas anteriores.

### 3. Séries diárias da poupança — 23 e 24 paradas em 13/11; a 25 avança um dia

As séries diárias 23 (saldo) e 24 (fluxo líquido diário)
continuam a parar em **13/11/2026**, sem dia novo e sem
revisão. A série 25 (remuneração diária) avançou um dia desde a coleta anterior: última observação agora **09/12/2026
(0,6697)**, contra 08/12/2026 na coleta anterior — avanço
rotineiro de uma série diária, não um facto novo sobre os
agregados.

### Referências desta secção

- Banco Central do Brasil (2026), Sistema Gerenciador de
  Séries Temporais (SGS) — séries 1788, 27791, 27810, 27813,
  27815, 7534, 27788, 1785, 27786, 27787, 1783, 1784, 27789,
  27790, 27841, 23, 24 e 25 — consultadas directamente na API
  do BCB em 10/12/2026, ~14h40 -03.
- Log da ronda: `docs/research/2026-12-10-round-90.md`.
