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
   what "knowing M1, M2, … in real time" means in practice —
   not a new currency, but a *proven* one.
4. **A Brazilian pilot is the natural first pilot.** No other
   country has a central-bank instant-payment system with Pix's
   penetration (86% of adults). Brazil is where a real-time
   proof of bank liabilities would be most legible to the
   most people, most quickly.

## 10.6 What BankProof does NOT do here

- It does not issue a currency, a stablecoin, or "Pix money".
- It does not replace the BCB's monetary statistics (SGS) —
  it gives them a bank-level, daily, verifiable source.
- It does not publish individual Pix transactions or
  individual depositors. Pix transaction data stays with the
  BCB and the banks; only aggregates and commitments are public.
- It does not change monetary policy. Knowing M1 in real time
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
  `docs/research/2026-12-08-round-31.md`).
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
  log em `docs/research/2026-12-08-round-32.md`).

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
coletada diretamente da API do BCB em 07/12/2026. A série é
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
| 2026* | 31.665.306 | 2.876.398 | 9,1% | R$ 6,49 bi | R$ 0,86 bi | 13,2% | R$ 3,04 bi (46,9%) |

\* 2026 = janeiro a outubro (a série vai até out/2026; dados de
nov/2026 ainda não publicados). No período inteiro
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
   Usuários com marcações de fraude no mês: 50.594 (dez/2022),
   115.915 (dez/2025), 97.212 (out/2026); chaves marcadas:
   55.768, 114.290 e 100.323 nos mesmos meses.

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
  posteriores (nesta coleta, os totais de jan–out/2026 diferem
  em 41 contestações de uma compilação secundária da mesma
  série feita dias antes). É o mesmo padrão de defasagem dos
  agregados monetários (§10.8): o BankProof propõe a prova
  diária justamente para encurtar esse intervalo.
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
| nov/2025 | Imprensa (Finsiders Brasil, 04/11/2025, citando Blocknews; Forbes Brasil) informa que o BCB desligaria a plataforma de testes em 10/11/2025; **o BCB não comentou nem publicou nota** | Vault Capital (lido 25/11/2026) |
| nov/2025 | Presidente do BCB, Gabriel Galípolo, diz (segundo a imprensa) que, após quatro anos, a tecnologia "não se revelou viável" | WB3News (2026) |
| 24/12/2025 | Plano estratégico do BCB 2026–2029 mantém "desenvolver o Drex e a tokenização de ativos" entre as prioridades de inovação | BCB (via Vault Capital, 2026) |
| 11/02/2026 | **TCU, Acórdão 288/2026-Plenário** (TC 008.229/2024-4, relator Min. Jhonathan de Jesus, AudTI): governança adequada; privacidade é o principal desafio em aberto; duas listas de verificação de boas práticas (CBDC e DLT/blockchain); BCB deve enviar relatórios semestrais de andamento e cópias dos relatórios de fim de cada fase | TCU — ficha-síntese do acórdão, lida diretamente neste round |
| nov/2026 | Página oficial do BCB marca as duas fases como "Encerrada" e o relatório da fase 2 como "em construção"; nenhuma data de lançamento | BCB (via Vault Capital, Investidor10 e JornalBits, consultas de 19–25/11/2026) |
| 24/03/2026 | RIG 2025 aprovado (Voto 179/2026-GRC): fase 1 encerrada em 2024; em 2025, mais de 70 empresas em grupos de trabalho sobre 13 temas; Selic Digital com TPFt; silêncio sobre o desligamento de nov/2025 e sobre gravames | BCB, RIG 2025, pp. 102–104 (lido diretamente na ronda 15) |
| 31/03/2026 | LIFT Day 2026 (Brasília): BCB reafirma o novo desenho — primeira entrega sem blockchain, foco na reconciliação de gravames, restrita a instituições | Jusdocs (29/06/2026); Azify (25/08/2026) |
| 07/12/2026 | Segunda volta: o "chamamento 2026" é a reciclagem do chamamento de 2024 (fonte BC: 10/10/2024); entrega de gravames do 2º sem/2026 sem comunicado do BCB até 12/11/2026; relatório da fase 2 segue "em construção" (última verificação 20/11/2026); verificação ao vivo da página do BCB bloqueada (acesso pendente de aprovação) — **bloqueio resolvido na terceira volta, §10.16** | §10.13; Legismap; Blog do Bitcoin (12/11/2026) |
| 07/12/2026, 21h38 | **Terceira volta: página oficial verificada ao vivo** — fases 1 e 2 "Encerrada"; relatório da fase 2 ainda "em construção"; sem menção a gravames, lançamento ou 2026; janela do 2º sem/2026 fechada sem entrega; PL 4.212/2025 aprovado na CDE em 10/06/2026 (segue para CFT e CCJ); piloto DLT da CVM formalizado (Res. CVM 249, 13–14/10/2026), sem menção ao Drex | §10.16; BCB (página oficial, lida diretamente); Cointelegraph (10/06/2026); CVM (17/11/2026) |
| 08/12/2026, 05h38 | **Quarta volta: página oficial re-verificada ao vivo** — inalterada; corpo ainda diz "a segunda fase do Piloto Drex está em execução desde setembro de 2024", contradizendo o título "Fase 2 (Encerrada)"; notícias relacionadas todas de 2023–2024; PL 3.341/2024 resolvido por cronologia (Coinstats é de 27/05/2026; aprovado na CDE, Jusdocs 29/06/2026); CVM admite as duas primeiras redes de teste do piloto DLT (ABToken, 06/12/2026), com DvP e chave de auditoria | §10.19; BCB (página oficial, lida diretamente); Coinstats (27/05/2026); BitNotícias (06/12/2026) |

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
  relator Min. Jhonathan de Jesus): **terceira busca sem
  registo público** (rondas 15, 24 e 32). A ficha-síntese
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
- **Início exacto dos testes do piloto DLT da CVM**
  (09/11 vs 05/11 — ver §3).
- **Texto da IN BCB 766** (segue por ler directamente;
  fontes secundárias convergentes desde a ronda 23).
- **Relatório da fase 2 do Piloto Drex**: segue "em
  construção" desde pelo menos nov/2026; quando
  publicado, é a próxima fonte primária a ler para este
  tópico.

### Leituras para o projecto (não são factos do BCB)

- A contradição interna da página oficial (título
  "Encerrada" vs corpo "em execução") é um **novo tipo
  de ruído**: até aqui o problema era o silêncio ou a
  reciclagem; agora a própria fonte primária diz duas
  coisas incompatíveis. Uma prova que lesse só o título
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
