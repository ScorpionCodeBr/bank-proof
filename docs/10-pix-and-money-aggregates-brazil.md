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
  `docs/research/2026-12-07-round-14.md`).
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
  `docs/research/2026-12-07-round-04.md`).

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
| 2025 | 22.233.492 | 3.933.681 | 17,7% | R$ 7,77 bi | R$ 0,70 bi | 9,0% | R$ 4,06 bi (52,3%) |
| 2026* | 31.665.310 | 2.876.398 | 9,1% | R$ 6,49 bi | R$ 0,86 bi | 13,2% | R$ 3,04 bi (46,9%) |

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
R$ 654.222 mi vs SGS R$ 651.614 mi. O padrão novo desta
ronda: **a diferença é exatamente R$ 2.608 milhões nos dois
meses** (+2.608 em setembro e +2.608 em outubro), enquanto
em julho e agosto de 2026 o TE coincidia com o SGS
(jul: 644,05 bi nos dois; ago: 652,9 bi nos dois).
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
