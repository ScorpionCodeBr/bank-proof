# 12 — Seguro de depósitos: FGC vs FDIC — cobertura, funding e velocidade de pagamento

> Pesquisa teórica, round 10 (7 dez 2026). Tópico #9 da fila.
> Fontes primárias lidas diretamente neste round: FGC (2026),
> *Annual Report 2025*; IADI (2025), *Deposit Insurance in 2025*;
> BCB/YPFS, *Deposit insurance (FGC and FGCoop)*. Números do FDIC
> conferidos na página oficial do *Quarterly Banking Profile, Fourth
> Quarter 2025* (fdic.gov) e no *2025 Annual Report* da FDIC.
> Nenhum dado real de banco, nenhum dado de cliente, nenhuma
> afirmação de solvência/insolvência sobre banco nomeado — conforme
> as regras do projeto. Os números de liquidações abaixo são os
> números do próprio FGC sobre a sua operação de pagamento de
> garantias, publicados no seu relatório anual.

## 12.1 Por que o seguro de depósitos importa para o BankProof

O seguro de depósitos é o dispositivo que, na análise de Diamond
e Dybvig (§9.2), remove o equilíbrio ruim: o depositante não
precisa correr porque, se o banco quebrar, alguém paga. Mas o
seguro só funciona se o depositante *acreditar* nele — e a
crença depende de números verificáveis: quanto cobre, quanto há
no caixa do fundo, e em quanto tempo o dinheiro chega.

Para o BankProof, o fundo garantidor é três coisas ao mesmo
tempo:

1. **O pagador de último recurso dos depósitos segurados.**
   A prova de solvência não substitui o fundo; ela existe para
   que o fundo seja acionado mais raramente e com menos custo.
2. **O usuário natural da prova.** O fundo precisa saber, em
   tempo real, quanto deve a cada depositante de cada instituição
   associada — exatamente o objeto que a prova de passivos
   (§04) constrói.
3. **A medida do custo da opacidade.** Cada liquidação grande
   consome uma fração visível do fundo (o próprio FGC estimou
   que o caso Master, §12.5, poderia consumir cerca de metade
   das suas reservas de caixa). Prevenção verificável é mais
   barata que pagamento.

Os dois sistemas comparados aqui são os dois extremos do desenho
institucional: o **FGC**, associação privada sem fins lucrativos
financiada pelos próprios bancos; e a **FDIC**, agência federal
americana que é ao mesmo tempo seguradora, supervisora e
liquidante (*receiver*). A União Europeia (DGSD) entra como
terceiro ponto de referência, e a IADI (2025) como o panorama
global.

## 12.2 O que os dois fundos são

| | FGC (Brasil) | FDIC (EUA) |
|---|---|---|
| Natureza | Associação privada, sem fins lucrativos, parte do SFN | Agência federal independente |
| Criação | 1995 (30 anos em 2025) | 1933 (Banking Act) |
| Base legal | Resoluções CMN 4.222/2013 e 4.284/2013 (FGCoop); supervisão do BCB | Federal Deposit Insurance Act; 12 USC 1821 |
| Membros | 239 instituições associadas (fim de 2025) | 4.336 instituições seguradas (fim de 2025) |
| Mandato (IADI) | *Paybox plus*: paga garantias e faz operações de assistência | *Loss minimiser / risk minimiser*: seguradora, supervisora e *receiver* |
| Dinheiro público? | Não: a Lei de Responsabilidade Fiscal veda o uso de recursos públicos para socorrer instituições do SFN | Fundo alimentado por contribuições; com *backstop* de empréstimo do Tesouro (ver §12.7) |
| Fundo paralelo | FGCoop (cooperativas de crédito, mesmas regras de cobertura) | NCUA (cooperativas de crédito, US$ 250 mil) — fora do escopo deste round |

O FGC opera administrando o mecanismo de proteção do sistema
financeiro, pagando garantias quando o BCB decreta intervenção
ou liquidação extrajudicial de instituição associada, e
conduzindo operações de assistência de liquidez ou estrutural
quando o custo da assistência é menor que o custo da liquidação
(FGC, 2026, p. 8–10). A FDIC, além de segurar, fecha o banco:
o regulador estadual ou federal decreta o fechamento e nomeia a
FDIC como *receiver* (§9.9.1).

## 12.3 Cobertura: limites e o que entra

### 12.3.1 Os limites, lado a lado

| | FGC | FDIC | UE (DGSD 2014/49) |
|---|---|---|---|
| Limite ordinário | R$ 250 mil por CPF/CNPJ, por conglomerado | US$ 250 mil por depositante, por banco segurado, por categoria de titularidade | € 100 mil por depositante, por banco |
| Teto agregado | R$ 1 milhão por CPF/CNPJ em 4 anos | Sem teto agregado: o limite vale separadamente em cada banco e em cada categoria | Sem teto agregado |
| Contas conjuntas | R$ 250 mil no total, dividido igualmente entre os titulares | US$ 250 mil por cotitular (conta de 2 pessoas: até US$ 500 mil) | € 100 mil por depositante |
| Produto especial | DPGE: até R$ 40 milhões por titular (R$ 400 milhões quando o credor é instituição financeira associada ao FGC) | — | Cobertura temporária elevada (≥ € 500 mil, 6 meses) para depósitos de eventos da vida (imóvel residencial, etc.) |
| Desde quando o limite atual | R$ 250 mil desde 2013; teto de R$ 1 milhão desde 2017 | US$ 250 mil temporário em 2008, permanente pelo Dodd-Frank Act (2010) | € 100 mil desde 2010 (diretiva anterior); DGSD de 2014 |

O limite do FGC subiu em degraus — R$ 20 mil, R$ 60 mil,
R$ 70 mil, R$ 250 mil (2013) — e o limite do DPGE passou de
R$ 20 milhões para R$ 40 milhões (FGC, 2026, linha do tempo).
O limite da FDIC era US$ 100 mil até a crise de 2008.

### 12.3.2 O que é coberto — e o que não é

**FGC (BCB/YPFS; FGC, 2026):** contas correntes, poupança,
CDB, RDB, LCI, LCA, LCD, letras de câmbio, letras hipotecárias,
letras imobiliárias, operações compromissadas com títulos de
empresa ligada, e contas para recebimento de salário, pensão e
aposentadoria. **Não cobre:** recursos captados no exterior,
depósitos judiciais, operações de programas governamentais de
interesse público instituídos por lei, instrumentos com cláusula
de subordinação, créditos de instituições financeiras, entidades
de previdência privada, seguradoras, capitalizadoras, clubes e
fundos de investimento, e cotas de fundos de investimento.

**FDIC:** contas de depósito (corrente, poupança, CDBs, etc.) em
cada categoria de titularidade — conta individual, conjunta,
fiduciária revogável (fórmula: nº de titulares × nº de
beneficiários × US$ 250 mil, até US$ 1,25 milhão por titular),
aposentadoria (IRA), entre outras. Não cobre ações, títulos,
fundos mútuos, seguros de vida, anuidades ou conteúdo de cofre.

### 12.3.3 Quanto dos depósitos está de fato coberto

Os dois sistemas cobrem quase todos os *depositantes* e menos
da metade do *valor* — o desenho que a IADI prescreve
(Princípio Central 8: cobertura "limitada, crível, que cubra a
grande maioria dos depositantes mas deixe uma parcela substancial
dos depósitos exposta à disciplina de mercado"):

| Medida | FGC (dez/2025) | Global (IADI, 2024) |
|---|---|---|
| Depósitos elegíveis | R$ 5,53 trilhões | — |
| Depósitos cobertos (até o limite) | R$ 2,65 trilhões (47,93%) | 48% do valor dos depósitos totalmente coberto |
| Contas existentes | 641 milhões | — |
| Contas 100% cobertas | 638,7 milhões (99,65%) | Cobertura por depositante "consistentemente muito alta" em todas as regiões |

Fonte: FGC (2026), *Annual Report 2025*, "System volumes and
FGC coverage (survey)"; IADI (2025), pp. 17–19. O dado global
de 48% é a primeira interrupção da queda desde 2019 (era 52% em
2014); por renda: alta renda 56%, renda média-alta 42%, renda
média-baixa 30%; América Latina e Caribe 30,4% (queda de 3,5%
no ano). No Brasil, 75% dos depósitos elegíveis estão
concentrados em instituições do segmento prudencial S1 (FGC,
2026).

**Atualização junho de 2026 (round 26, FGC, *Relatório
Semestral 2026*, lido diretamente):** depósitos elegíveis
**R$ 5,74 trilhões**; volume coberto **R$ 2,74 trilhões
(47,87%)**; **641 milhões de contas**, das quais **639 milhões
(99,63%)** integralmente cobertas. Composição dos elegíveis:
depósitos a prazo 60,13%, poupança 16,95%, LCI 9,39%, LCA 8%.
O quadro é estável face a dezembro de 2025: quase todas as
contas cabem no limite, menos da metade do dinheiro.

**Atualização agosto de 2026 (round 34, FGC, censo mensal,
painel "EAD — Censo Mensal", base 08/2026, lido directamente
no sítio do FGC):** depósitos elegíveis **R$ 5,79 trilhões**;
volume coberto **R$ 2,77 trilhões (~47,9%)**; **640,9 milhões
de contas** no censo (soma dos segmentos prudenciais: S1
426,1 mi; S2 137,2 mi; S3 68,9 mi; S4 8,6 mi; S5 1.193);
depósitos a prazo **R$ 3,50 trilhões** (~60,4% dos elegíveis,
na mesma ordem dos 60,13% de junho). **179 instituições**
informaram o censo na base 08/2026. A base 08/2026 é a mais
recente publicada no painel — não há censo de setembro,
outubro ou novembro de 2026 disponível no sítio do FGC nesta
data. O quadro mantém-se estável: elegíveis de R$ 5,53 tri
(dez/2025) para R$ 5,74 tri (jun/2026) e R$ 5,79 tri
(ago/2026); a parcela coberta se mantém em ~48%.

**Actualização dezembro de 2026 — o censo continua parado em
agosto (round 55; verificação ao vivo da página de publicações
do FGC em 09/12/2026, 04h37–04h38 -03, terceira confirmação
consecutiva):** o balancete mensal mais recente continua a ser
agosto/2026 (ficheiro "202608-demonstracoes-financeiras_eng")
e o censo mensal continua na base **08/2026** (elegíveis
R$ 5,788 tri; cobertos R$ 2,774 tri; 179 instituições) — não
há balancete nem censo de setembro, outubro ou novembro de
2026. O atraso de publicação é agora de **três meses** e
cresce: em 08/12/2026 já faltavam os mesmos três meses. Sem
publicação nova do FGC, a divergência R$ 2,4 bi vs R$ 923,5 mi
(§12.6) continua sem poder ser fechada. **Metodologia do
censo (FGC, *Guia de uso do Censo de Depósitos*, lido neste
round):** as associadas apuram a posição do último dia útil
de cada mês e enviam-na ao FGC até ao décimo dia útil do mês
seguinte; o saldo coberto é uma medida estatística na data de
referência (soma das faixas até R$ 250 mil + R$ 250 mil ×
clientes das faixas acima); e a classificação de titularidade
muda a partir de **1º de novembro de 2026** — a próxima base
publicada não será estritamente comparável com as anteriores
na decomposição por titularidade. O atraso de três meses, num
painel que por desenho fecha no décimo dia útil, é um atraso
de publicação, não de apuramento.
**Actualização dezembro de 2026 — quarta confirmação
consecutiva (round 65; verificação ao vivo da página de
publicações do FGC em 09/12/2026, 14h37–14h41 -03):** balancete
e censo **continuam parados em agosto/2026** — ficheiro
"202608-demonstracoes-financeiras_eng" (publicado no sítio a
27 out 2026) e censo base **08/2026** (elegíveis R$ 5,788 tri;
cobertos R$ 2,774 tri; 179 instituições); o selector do painel
lista apenas 01/2026–08/2026. As buscas por "202609", "202610"
e "202611" no sítio devolvem só manuais do FGC302 (exemplos de
leiaute), sem ficheiros de demonstrações desses meses. O atraso
é de três meses e meio. **Novidade no sítio, sem número novo:**
a nota de 04/12/2026 enviada às associadas (investigação
interna; afastamento de Daniel Lima) foi publicada no sítio a
**8 dez 2026, 15h19** — o mesmo conteúdo da nota à imprensa de
4 dez, agora como documento do fundo; e a **7 dez 2026, 14h22**,
foram publicados documentos de indemnizações ("Indenizações
Pagas e Recuperadas", "Liquidações — Regime Especial",
"Intervalo de Pagamento", "Clientes Indenizados — Quantidade
Paga"), cujos valores não puderam ser lidos nesta ronda
(pré-visualização indisponível; só trechos da busca) — ficam
como item em aberto para leitura directa numa ronda futura.
Sem balancete novo, a divergência R$ 2,4 bi vs R$ 923,5 mi
(§12.6) continua sem poder ser fechada.
**Actualização dezembro de 2026 — quinta confirmação
consecutiva (round 75; verificação ao vivo da página de
publicações do FGC em 09/12/2026, 23h37–23h43 -03):**
balancete e censo **continuam parados em agosto/2026** —
ficheiro "202608-demonstracoes-financeiras_eng" (publicado no
sítio a 27 out 2026) e censo base **08/2026** (elegíveis
R$ 5,788 tri; cobertos R$ 2,774 tri; 179 instituições); o
selector do painel lista apenas 01/2026–08/2026. Nenhum
documento novo em 9 de dezembro de 2026 e nenhuma nota desde
8 de dezembro de 2026. Os documentos de indemnizações de
7 dez 2026, 14h22, continuam sem pré-visualização; o padrão
de versões mensais está identificado (_082026, _092026,
"P (1)" de 13 nov 2026, versões de 7 dez 2026) e um valor de
trecho ("Indenizações Pagas e Recuperadas": 61.108.595,
contra 60.530.049 na versão de 13 nov) foi visto mas **não
pode ser atribuído a uma coluna e não é usado como facto**.
**Ressalva de método:** a busca do sítio ordena por
relevância e não oferece ordenação por data, e as datas são
metadados não indexados como texto — a conclusão de ausência
baseia-se nas várias buscas realizadas, não numa listagem
ordenada por data. O atraso continua de três meses e meio.

Sem publicação nova do FGC, este parágrafo
não muda por passagem do tempo — só por re-coleta.

A cauda não segurada é onde as corridas começam: no fim de
2022, 94% dos depósitos do Silicon Valley Bank não eram
segurados (IADI, 2025, p. 18, citando a revisão do Inspetor
Geral do Federal Reserve). A prova de passivos importa
sobretudo para quem não tem fundo para segurá-lo.

## 12.4 Funding: quem paga e quanto há no caixa

### 12.4.1 FGC — contribuição mensal sobre os depósitos elegíveis

- **Contribuição ordinária: 0,01% ao mês** (1 ponto-base) sobre
  o saldo de depósitos e instrumentos garantidos — Resolução
  CMN 4.222/2013, com alterações. O valor é fixado pelo
  Conselho de Administração do FGC, com pedido fundamentado ao
  BCB e autorização prévia do CMN.
- **Contribuição adicional:** majoração conforme o valor de
  referência, o patrimônio líquido ajustado e a captação de
  referência da instituição — ou seja, precificação de risco
  (CMN 4.222/2013).
- **Resolução CMN 5.295, de 23/04/2026 (em vigor desde
  01/06/2026; revoga a Res. CMN 5.238/2025) — contribuição
  adicional e alocação compulsória em títulos públicos:**
  o art. 2º-A passa a exigir contribuição adicional quando o
  Valor de Referência (VR) superar **quatro vezes o Patrimônio
  Líquido Ajustado (PLA) e 60% das Captações de Referência
  (CR)**; o novo art. 2º-B obriga a instituição a manter
  montante alocado **exclusivamente em títulos públicos
  federais** quando o VR superar (i) seis vezes o PLA e 80%
  das CR, (ii) dez vezes o PLA, ou (iii) o **Ativo de
  Referência (AR)** — conceito introduzido pela mesma
  resolução, apurado pelo BCB. O montante (MATPF) entra em
  fases: 5% do excedente a partir de 1º jul 2026, 15% em jan
  2027, 30% em jul 2027, 60% em jan 2028 e 100% em jul 2028.
  É o regulador a precificar, por regra, o risco de quem
  capta muito com o selo do FGC em relação ao próprio
  patrimônio — o mesmo princípio que o BankProof quer
  operacionalizar com dados públicos contínuos (§12.8).
  Texto lido diretamente no round 26 (Res. CMN 4.222/2013
  consolidada, fgc.org.br).
- **Contribuição especial (DPGE): 0,03% ao mês** sobre o saldo
  de DPGE **sem cessão fiduciária** de recebíveis; **0,02% ao
  mês** quando o FGC aceita em cessão fiduciária recebíveis de
  operações de crédito e de arrendamento mercantil originadas
  pela instituição emitente — Resolução CMN 4.785, de
  23/03/2020, art. 3º (que alterou a Res. CMN 4.222/2013).
  Confirmado neste round (17) no texto da resolução e no
  material do próprio FGC ("Material para corretoras",
  versão dez/2025); o round 10 registrava a alíquota de
  0,03% apenas via fonte secundária.
- **Outras receitas:** taxas de Recheque (cheque sem fundos),
  recuperações de créditos sub-rogados, remuneração de operações
  com associadas e rendimento das aplicações do fundo.
- **Receitas de contribuições em 2025: R$ 6,318 bilhões**
  (ordinária R$ 6,225 bi; adicional R$ 65 mi; especial/DPGE
  R$ 21 mi; Recheque R$ 7 mi). Em 2024: R$ 5,745 bi.
- **Rendimento financeiro em 2025: R$ 21,833 bilhões**
  (14,26% a.a., 99,39% da Selic média do período). A carteira
  é majoritariamente títulos públicos federais e compromissadas
  com o BCB como contraparte (97% das compromissadas em
  dez/2025).

**Tamanho do fundo (FGC, 2026):**

| Item | Valor (fim de 2025) |
|---|---|
| Patrimônio líquido | R$ 123,2 bilhões |
| Liquidez (regra anterior) | R$ 123,4 bilhões |
| Liquidez (regra nova, Res. CMN 5.279/2026 — deduz a reserva FR de R$ 27,6 bi e passivos reconhecidos) | R$ 81,7 bilhões |
| Liquidez / depósitos elegíveis | 2,23% (2024: 2,26%; 2023: 2,28%; 2022: 2,23%; 2021: 2,11%) |
| Meta de liquidez (regulamento do FGC) | 2,5% dos depósitos elegíveis |
| Resultado do exercício 2025 | Déficit de R$ 17,1 bilhões (2024: superávit de R$ 15,0 bi), pelas provisões do caso Master (§12.5) |
| Despesas operacionais 2025 | R$ 101 milhões (1,60% da receita de contribuições; 0,08% do patrimônio) |

A **Reserva de Resolução (FR)**, criada em 2018, é a reserva
contábil para a qual o FGC aloca recursos quando cumpre o índice
mínimo de liquidez; em dez/2025 somava R$ 27,6 bilhões. A faixa
de liquidez de 2,3%–2,7% dos depósitos elegíveis foi estabelecida
em 2018 (FGC, 2026, linha do tempo). A meta de liquidez é de
**2,5%** dos depósitos elegíveis, com banda de 2,3%–2,7%
(Regulamento, art. 4º); a meta do FR é de **no mínimo 1%** dos
saldos cobertos (art. 6º), destinado a assistência a instituições
S1 ou sistemicamente importantes. O art. 7º do Regulamento
(Res. CMN 5.279/2026) só admite proposta de **redução** das
contribuições quando a liquidez apurada for igual ou superior
ao índice médio por **doze meses consecutivos** e o FR estiver
na meta.

**Atualização junho de 2026 (round 26, FGC, *Relatório
Semestral 2026*, lido diretamente):**

| Item | Valor (fim de jun/2026) |
|---|---|
| Patrimônio líquido | R$ 125,1 bilhões |
| Liquidez | R$ 115,9 bilhões |
| Liquidez / depósitos elegíveis | 2,02% (fim de 2025: 1,48%; meta CMN: 2,5%) |
| Superávit do 1º semestre de 2026 | R$ 1,8 bilhão |
| Contribuições das associadas no semestre | R$ 3,4 bilhões |
| Resultado financeiro dos investimentos | R$ 9,2 bilhões (6,16% no semestre; 90,74% da Selic média) |
| Despesas operacionais no semestre | R$ 61 milhões (3,3% do superávit; 0,05% do patrimônio) |
| Garantias pagas no semestre | R$ 50,4 bilhões (§12.6) |

A recuperação da liquidez (1,48% → 2,02%) incorpora a
antecipação de contribuições de R$ 32 bilhões recebida em
março de 2026 (60 contribuições ordinárias antecipadas, à
escolha das associadas: integral ou parcelada). Pelas
demonstrações financeiras de agosto de 2026, o patrimônio
líquido do FGC era de **R$ 129,4 bilhões** (FGC, 2026,
*Financial Statements — August/2026*).

**Atualização agosto de 2026 (round 34, FGC, *Financial
Statements — August/2026*, lido directamente; é o balancete
mensal mais recente publicado no sítio do FGC — não há
balancete de setembro, outubro ou novembro de 2026 nesta
data):** patrimônio líquido **R$ 129,42 bilhões** (superávit
acumulado R$ 99,48 bi; reserva estatutária R$ 29,94 bi);
ativo total **R$ 160,77 bilhões**; superávit do ano até agosto
**R$ 6,17 bilhões**; despesas com garantias de créditos
sub-rogados no resultado do ano **R$ 11,57 bilhões**;
recuperações de créditos sub-rogados **R$ 0,63 bilhão**.
Leitura contabilística a registar: os **R$ 50,4 bilhões pagos
no 1º semestre** (§12.6) não aparecem como despesa do exercício
— na sua maior parte, foram baixas da **provisão de R$ 40,6
bilhões constituída em dezembro de 2025** para o conglomerado
Master; só os pagamentos sem provisão prévia transitam como
despesa do ano. É por isso que o resultado de 2026 regista
R$ 11,57 bi de despesas com garantias enquanto o caixa pagou
muito mais. A provisão é o mecanismo pelo qual o custo de
uma liquidação é reconhecido no ano do decreto, não no ano do
pagamento — e é também o mecanismo que esconde, no resultado
corrente, a escala do choque.

**Resolução BCB 551, de 03/03/2026 (companheira da Res. CMN
5.279/2026):** permite às associadas **compensar as
contribuições antecipadas ao FGC com os recolhimentos
compulsórios** sobre recursos à vista e a prazo já mantidos
junto ao BCB — ou seja, a antecipação de contribuições
(§12.4.3) pode ser paga com reservas compulsórias, não com
caixa novo. A Instrução Normativa BCB 715, de 06/03/2026,
detalha a mecânica da dedução (parcelas por data de
antecipação; componentes de compulsório à vista e a prazo).
Fonte: Mattos Filho (2026), boletim do 1º tri 2026; IN BCB
715/2026 (DOU).

### 12.4.2 FDIC — *assessments* trimestrais precificados por risco

- **Base de cálculo:** em geral, o ativo total consolidado
  médio menos o patrimônio tangível médio da instituição.
- **Alíquotas-base iniciais** (esquema vigente, com o aumento
  de 2 pontos-base do 1º trimestre de 2023 ainda em vigor),
  em pontos-base ao ano sobre a base: instituições pequenas
  (menos de US$ 10 bi em ativos), pelo método de índices
  financeiros e nota CAMELS — notas 1–2: 5 a 18 pb; nota 3:
  8 a 32 pb; notas 4–5: 18 a 32 pb. Instituições grandes e
  altamente complexas: 5 a 32 pb. Com ajustes (dívida
  quirografária de longo prazo, entre outros), a alíquota-base
  total vai de 2,5 pb (menor risco) a 42 pb (maior risco).
- **Proposta de junho de 2026 (NPR, RIN 3064-AG27):** reduzir
  as alíquotas-base em 2 pb para instituições pequenas e 1 pb
  para grandes e altamente complexas; elevar o limiar
  pequeno/grande de US$ 10 bi para US$ 30 bi em ativos, com
  reajuste quadrienal pela inflação; e criar um ajuste para
  baixo por prontidão de resolução (*resolution readiness*:
  0,5 pb por *virtual data room* testada e 0,5 pb por acesso a
  dados). Proposta em consulta pública em 2026 — não é regra
  vigente.
- **Avaliação especial de 2023:** para recuperar as perdas
  estimadas das falências de 2023 (SVB, Signature — exceção de
  risco sistêmico, §9.9.1), a FDIC cobrou uma avaliação
  especial trimestral; em dezembro de 2025 concluiu a sétima
  de oito coletas e, por regra final provisória, reduziu a
  alíquota da oitava coleta de 3,36 pb para 2,97 pb.

**Tamanho do fundo (FDIC, QBP 4º tri 2025; FDIC, 2025 Annual
Report):**

| Item | Valor |
|---|---|
| Saldo do DIF, 31 dez 2025 | US$ 153,9 bilhões — o maior desde a criação da FDIC em 1933 |
| Variação no 4º tri 2025 | +US$ 3,7 bi (receita de *assessments* +US$ 3,0 bi; juros +US$ 1,2 bi; despesas operacionais US$ 618 mi) |
| *Reserve ratio* (DIF / depósitos segurados) | 1,42% (4º tri 2025); +2 pb no trimestre, +14 pb no ano |
| Mínimo estatutário | 1,35% (Dodd-Frank) — cruzado em junho de 2025; a FDIC saiu do Plano de Restauração no 3º tri 2025 |
| Meta de longo prazo (*designated reserve ratio*) | 2,0% |
| Depósitos segurados | US$ 10,82 trilhões |
| Instituições seguradas | 4.336 (2024: 4.487; 2023: 4.587) |
| Instituições problemáticas | 60 (2024: 66) |
| Histórico do DIF | 2022: US$ 128,2 bi; 2023: US$ 121,8 bi; 2024: US$ 137,1 bi; 2025: US$ 153,9 bi |

A queda de 2022 para 2023 é o custo das falências de 2023 no
fundo; a recuperação desde então veio de *assessments*,
incluindo a avaliação especial. A IADI (2025) registra o mesmo
movimento: o *reserve ratio* do DIF caiu de 1,25% (4º tri 2022)
para 1,11% (2º tri 2023) e voltou a 1,28% no 4º tri 2024.

**Atualização 2026 (round 17, FDIC, QBP 2º e 3º tri 2026,
lidos diretamente em fdic.gov):** o DIF continuou a crescer —
**US$ 161,1 bilhões em 30 jun 2026** (*reserve ratio*
**1,48%**, +5 pb no trimestre, +12 pb no ano; receita de
*assessments* US$ 2,9 bi e juros US$ 1,3 bi no trimestre;
47 instituições problemáticas; 4.238 instituições seguradas)
e **US$ 163,5 bilhões em 30 set 2026** (*reserve ratio*
**1,50%**, +2 pb no trimestre, +10 pb no ano; *assessments*
US$ 3,0 bi e juros US$ 1,3 bi; provisão para perdas com
seguro de US$ 933 mi, perdas não realizadas em títulos
disponíveis para venda de US$ 580 mi e despesas operacionais
de US$ 503 mi no trimestre; depósitos segurados +0,4% no
trimestre e +2,0% no ano; 39 instituições problemáticas;
4 falências no trimestre; 4.205 instituições seguradas).
QBP publicado em 25 ago 2026 (2º tri) e 24 nov 2026 (3º tri).
No mesmo 3º tri, as perdas não realizadas em títulos do
sistema subiram de US$ 326,7 bi para **US$ 486 bi** — ainda
bem abaixo do pico do 3º tri 2023, segundo a FDIC.

**Depósitos segurados em 30 set 2026 — item em aberto do round
17, fechado no round 26 e confirmado na fonte primária no
round 34:** **US$ 10.934.563 milhões (US$ 10,93 trilhões)**,
55,25% do total de depósitos; os não segurados somavam
US$ 8,86 trilhões (44,75%). Valor exacto lido directamente
na **Tabela I-C do QBP 3º tri 2026** (*Insurance Fund
Balances and Selected Indicators*, p. 31 do PDF): depósitos
segurados +2,05% em 12 meses; *reserve ratio* **1,50%**
(2º tri 2026: 1,48%; 3º tri 2025: 1,40%); saldo do DIF
**US$ 163.545 milhões** (início do trimestre US$ 161.147 mi;
+US$ 2,4 bi no trimestre). A conta fecha: 163.545 /
10.934.563 ≈ 1,50%. No trimestre, os segurados subiram
US$ 35,3 bi (+0,3%) e os não segurados US$ 163,0 bi (+1,9%)
— quase todo o crescimento dos depósitos domésticos
(+US$ 163,3 bi) foi dinheiro não segurado. As leituras
secundárias do round 26 confirmam-se: Pocket Plain
(US$ 10,93 tri) e PolicyRix (US$ 10,94 tri, cálculo
independente a partir do BankFind). A mesma análise mostra a
parcela segurada a cair de 58,2% (mar/2023, o trimestre das
falências do SVB e do Signature) para 55,3% (set/2026).
**Ressalva de série:** a série do FRED
(QBPBSTLKDPDOFFDPESTIDP, "domestic office estimated insured
deposits", fonte FDIC) regista US$ 10,87 tri em 30 set 2026 —
é a série de balanço por escritório doméstico, não a Tabela
I-C do QBP usada no cálculo do *reserve ratio*; os dois
números não devem ser misturados. (O absoluto do 2º tri,
US$ 10,90 tri, citado no round 17 via fonte secundária, é
consistente com o *reserve ratio* de 1,48% então divulgado.)

**Falências americanas no 3º tri 2026 (round 34, QBP 3º tri
2026, narrativa "Insurance Fund Indicators" e Tabela II-C):**
**4 instituições** no trimestre (duas delas *community
banks*); **6 no ano até 30 set 2026**, com activos totais de
US$ 1.409 milhões. A 7ª falência de 2026 é o United Fidelity
Bank (27 nov 2026, US$ 1,83 bi de custo estimado para o DIF),
fora do período do QBP — ver o doc de falências (round 29).

**Impacto da falência do United Fidelity Bank no DIF (round
26; o caso em si está no doc de falências, round 20):** o
banco foi fechado pelo OCC em 27 nov 2026 — a 7ª falência
americana de 2026, a maior desde abril de 2024, com
US$ 5,9 bi em ativos e US$ 5,4 bi em depósitos (30 set 2026);
a FDIC estima o custo para o DIF em **US$ 1,83 bilhão**
(31% dos ativos), com a First Citizens a assumir os depósitos
e a maior parte dos ativos. Segundo a cobertura da Banking
Dive (via 567business, 02/12/2026), a FDIC já tinha
provisionado parte da perda no 3º tri e o restante seria
contabilizado no 4º tri — ou seja, o DIF de US$ 163,5 bi em
30 set 2026 ainda não reflete o custo total. Para escala: o
custo é cerca de 1,1% do saldo do DIF e equivale a cerca de
**Custos das falências americanas de 2026 — registados no
conjunto de dados da FDIC (round 55; FDIC, *BankFind Suite:
failures*, API `api.fdic.gov/banks/failures`, consultada
directamente em 09/12/2026; índice criado em 07/12/2026):**
as seis primeiras falências de 2026 já têm custo estimado
para o DIF, com data de referência **30 set 2026**; o
United Fidelity, a 7ª, ainda não tem custo no conjunto de
dados — a estimativa de US$ 1,83 bi existe apenas no press
release PR-94-2026. Valores em US$ milhões (activos e
depósitos na última informação trimestral antes da falência,
campo QBF da FDIC):

| Instituição | Fecho | Activos | Depósitos | Custo estimado p/ o DIF |
|---|---|---|---|---|
| Metropolitan Capital B&T (Chicago) | 30 jan 2026 | 261,2 | 212,2 | 18,6 |
| Community Bank and Trust – West Georgia | 1 mai 2026 | 305,7 | 296,4 | 97,3 |
| Kentland FS&LA (Indiana) | 10 jul 2026 | 3,8 | 3,7 | 1,2 |
| Small Business Bank (Kansas) | 17 jul 2026 | 72,9 | 68,8 | 5,7 |
| Tioga-Franklin Savings Bank (Filadélfia) | 21 ago 2026 | 68,4 | 66,6 | 5,4 |
| Nano Banc (Irvine, CA) | 25 set 2026 | 736,2 | 685,8 | 114,1 |
| United Fidelity Bank, fsb (Evansville, IN) | 27 nov 2026 | 5.915,5 | 5.369,7 | sem estimativa no registo (PR-94-2026: US$ 1,83 bi) |

**Total das seis com estimativa: US$ 242,3 milhões.**
Leitura: as seis falências pequenas juntas custam ao DIF
cerca de um oitavo do custo estimado de uma só falência
grande (United Fidelity, US$ 1,83 bi) — e cerca de 8% das
*assessments* de um trimestre. O custo por dólar de activo
varia muito: Nano Banc 15,5% dos activos; Community Bank
and Trust 31,8%; Metropolitan 7,1%; Kentland 31,4%; Small
Business 7,8%; Tioga-Franklin 8,0%. A dispersão mostra que
o custo de uma falência não é função do tamanho — é função
da qualidade dos activos que ficam para trás. Nenhuma
falência em dezembro de 2026 até 09/12/2026 (o conjunto de
dados da FDIC regista 7 falências em 2026, a última a 27
nov). **Reverificado via API em 09/12/2026, ~14h40 -03
(round 65): sem alteração** — as sete falências, os mesmos
custos, a mesma data de referência (30 set 2026); o custo
do United Fidelity continua *null* no registo e o índice
da API é o criado em 07/12/2026. A página pública "Failed
Bank List" da FDIC, lida
neste round, está desactualizada (última actualização
21 ago 2026; não lista Nano Banc nem United Fidelity) — o
conjunto de dados da API é a fonte que governa.
**Reverificado via API em 09/12/2026, ~23h40 -03 (round 75):
sem alteração** — as sete falências, os mesmos custos, a
mesma data de referência (30 set 2026); o custo do United
Fidelity continua *null* no registo e o índice da API é o
criado em 07/12/2026; nenhuma falência em dezembro de 2026
até 09/12/2026.

a FDIC pode tomar emprestado do Tesouro dos EUA até
**US$ 100 bilhões** em aberto a qualquer momento, sujeito à
aprovação do Secretário do Tesouro, para fins de seguro —
12 U.S.C. § 1824(a)(1). O aumento temporário para até
US$ 500 bilhões só valeu de 20 mai 2009 a 31 dez 2010
(expired). A FDIC também pode tomar emprestado do Federal
Financing Bank (§ 1824(b)). Contraste com o FGC: o fundo
brasileiro não tem *backstop* público — a Lei de
Responsabilidade Fiscal veda o uso de recursos públicos
(§12.2) — e o seu funding de emergência é a antecipação de
contribuições das associadas (§12.4.3).

### 12.4.3 O panorama global (IADI, 2025 — dados do Annual Survey 2024)

- **98%** dos seguradores são financiados *ex ante* (antes da
  falência), por prêmios das instituições associadas.
- **56%** cobram prêmios diferenciados com medidas de risco
  (em 2010 eram 30%); o resumo executivo cita 58% de prêmios
  baseados em risco.
- **Tamanho mediano global dos fundos: 2,2% dos depósitos
  segurados** (dados do exercício 2023, +10% no ano);
  América Latina e Caribe +16%, Ásia +28%, África +10%;
  América do Norte e Europa estáveis em ~1,2%.
- **Total global dos fundos: equivalente a US$ 411 bilhões**;
  o tamanho médio em dólares mais que dobrou na década
  (US$ 2,6 bi → US$ 5,6 bi).
- **Funding de emergência (*backup*):** 75,2% têm acesso a
  *backstop* público (governo e/ou banco central); 64,5%
  governo, 47,6% banco central; 50,4% podem tomar emprestado
  no mercado privado; **72,5% podem mobilizar contribuições
  adicionais ou antecipadas dos associados**; 28,3% têm acesso
  a bancos de desenvolvimento ou organizações internacionais.
  Pelos Princípios Centrais da IADI, qualquer apoio público
  deve ser reembolsado pelas instituições associadas.
- O caso brasileiro de março de 2026 é um exemplo vivo do
  último item: o FGC antecipou **60 contribuições mensais**,
  recebendo **R$ 32,2 bilhões** entre 23 e 25 de março de 2026
  (171 instituições em parcela única, 32 em três parcelas);
  em 2027 e 2028 as associadas repõem o adiantamento com 12
  contribuições adicionais por ano (FGC, 2026). O mecanismo
  existe no regulamento; a escala é que foi inédita.

### 12.4.4 Comparação direta dos fundos

| | FGC (dez/2025) | FDIC (dez/2025) | Mediana global (IADI) |
|---|---|---|---|
| Fundo / depósitos segurados (ou elegíveis) | 2,23% dos elegíveis | 1,42% dos segurados | 2,2% dos segurados |
| Meta | 2,5% dos elegíveis | 2,0% (designado); mínimo legal 1,35% | — |
| Contribuição típica | 0,01% ao mês ≈ 0,12% ao ano sobre elegíveis (+ adicional por risco) | 5–32 pb ao ano (0,05%–0,32%) sobre a base, por risco | — |
| Depósitos cobertos | R$ 2,65 tri (47,93% dos elegíveis) | US$ 10,82 tri | 48% do valor (global) |

Os dois fundos têm a mesma ordem de grandeza relativa (~1,4%–
2,2% dos depósitos). Nenhum dos dois cobre nem de longe o total
segurado: o fundo é uma ponte de confiança, não um cofre com
100% dos depósitos. A diferença está no que acontece quando a
ponte é testada — §12.5. **Atualização:** em 30 set 2026 o DIF
estava em US$ 163,5 bi, com *reserve ratio* de 1,50% — a
trajetória de reconstrução pós-2023 continua (§12.4.2).
**Atualização (ronda 20):** o custo estimado da falência
do United Fidelity Bank, de 27 nov 2026 — US$ 1,83 bi —
é posterior a esse balanço e equivale a mais de 1,1% do
fundo inteiro, numa única resolução.

## 12.5 Velocidade de pagamento: do decreto ao dinheiro

### 12.5.1 FDIC — o fim de semana como unidade de resolução

O desenho americano é construído para a velocidade: o banco é
quase sempre fechado numa **sexta-feira à tarde**; a FDIC
assume como *receiver*, reconcilia as contas no fim de semana
e transfere os depósitos para um banco adquirente
(*purchase and assumption*, o desfecho mais comum). As agências
reabrem em geral no **próximo dia útil** com o nome do
adquirente; cartões, cheques e débitos automáticos continuam
funcionando. Quando não há comprador (*deposit payoff*), a meta
da FDIC é **pagar os depositantes segurados em até dois dias
úteis**, por cheque ou conta nova. Nenhum depositante segurado
perdeu dinheiro desde 1933/1934. Os depósitos não segurados
entram no processo de liquidação (*receivership*) e recebem
conforme a recuperação de ativos — meses ou anos — com
dividendos antecipados em cerca de 30 dias quando a estimativa
preliminar permite. A FDIC é obrigada por lei a escolher o
método de menor custo para o DIF (12 USC 1823(c)(4)), salvo a
exceção de risco sistêmico invocada para SVB e Signature em
março de 2023 (§9.9.1).

### 12.5.2 FGC — o processo em três passos, com o gargalo na lista de credores

O processo do FGC, descrito no seu relatório anual (FGC, 2026,
"How does the guarantee payment process work?"):

1. **Declaração de intervenção ou liquidação** da instituição
   associada pelo BCB.
2. **Envio da lista de credores pelo liquidante** ao FGC.
   Não há prazo legal para o envio; nos últimos 10 anos a
   lista chegou **30 a 60 dias após o decreto de liquidação**.
   O credor então requer a garantia pelo aplicativo (pessoa
   física, com documento, biometria e assinatura do termo de
   sub-rogação) ou pelo portal (pessoa jurídica).
3. **Pagamento** na conta indicada pelo credor, **geralmente
   em até 3 dias úteis** após a assinatura do termo — com
   camadas adicionais de verificação antifraude que podem
   alongar casos individuais. A **Resolução CMN 5.279, de
   22/01/2026** (em vigor desde 23/01/2026; aprovada pelo CMN
   em 22/01/2026, noticiada pela Reuters no mesmo dia),
   alterou o Regulamento do FGC (Anexo II à Res. CMN
   4.222/2013): o prazo de **até três dias úteis** para o
   início do pagamento da garantia ordinária conta, em
   princípio, do recebimento formal, pelo FGC, das
   informações finais do liquidante, e se estende enquanto
   houver divergência ou atraso nessas informações
   (Regulamento, art. 2º, § 12, que remete ao art. 9º,
   §§ 2º e 3º). A mesma resolução exige que o FGC obtenha
   das associadas, diretamente, informações tempestivas,
   precisas e abrangentes sobre os instrumentos garantidos.
   **Correção do round 17:** o round 10 descrevia a regra
   como "resolução do fim de 2025" e deixava número e data
   por conferir; a resolução é de **janeiro de 2026**, não
   do fim de 2025. A mesma resolução incluiu o art. 2º,
   § 11 do Regulamento: a partir da decretação, o valor
   garantido **para de render** pelas taxas do contrato.
   **Confirmação do round 26:** o § 11 foi lido diretamente
   no texto consolidado da Res. CMN 4.222/2013 (Anexo II,
   fgc.org.br): *"A partir da data da decretação dos eventos
   previstos no art. 3º, caput, inciso I, alíneas 'a' e 'b',
   do Estatuto do FGC, o valor objeto da garantia ordinária
   deixa de ser corrigido pelos índices previstos nos seus
   respectivos contratos."* (Incluído pela Res. CMN
   5.279/2026.) O § 12, também lido no original, remete o
   pagamento da garantia ordinária ao art. 9º, §§ 2º, 3º e
   5º — ou seja, o prazo de até três dias úteis, a sua
   prorrogação por divergência ou atraso de informações e a
   correção pelos índices contratuais **até a data do
   decreto**. Fecha-se assim o item em aberto do round 17
   (o texto da resolução). Outras regras da mesma resolução,
   lidas no original no round 26: o limite de cobertura é o
   vigente **na data da decretação** (art. 2º, § 10); o
   representante legal da instituição deve fornecer as
   informações ao FGC e o FGC deve **provisionar os valores
   na data da decretação** (art. 3º e parágrafo único); não
   há ordem de preferência entre garantia ordinária e
   especial (art. 10-A). O decreto, portanto, congela o
   passivo garantido — a lista de credores passa a ser um
   retrato datado, exactamente o objecto que uma prova de
   passivos contínua produziria (§12.8).

**Confirmação do round 34 — texto autónomo da Res. CMN
5.279/2026 lido directamente** (BCB, *Exibe Normativo*,
cópia hospedada em fgc.org.br; fecha o item em aberto do
round 26): além do já registado, a resolução traz (i) o
**art. 11, parágrafo único, do Estatuto** — a associação ao
FGC implica autorizar o **compartilhamento FGC–BCB de
informações** (inclusive protegidas por sigilo, excluídas as
que permitam identificar titulares) para monitorar o risco
das associadas e calcular a suficiência de liquidez do FGC;
a **avaliação, a qualquer tempo, pelo FGC ou por terceiros
contratados, dos sistemas e controles** das associadas sobre
apuração dos valores dos instrumentos garantidos, cálculo e
recolhimento das contribuições, limites de emissão do DPGE e
produção de estatísticas; e a **divulgação ao público de
relatórios consolidados por associada** sobre os instrumentos
garantidos; (ii) o **art. 10, §§ 3º a 5º, do Estatuto** —
valores de contribuições apurados a maior ou a menor são
restituídos ou complementados, corrigidos pela Selic, em até
36 meses, e em até cinco dias úteis contados da requisição ou
da apuração; instituições sob intervenção ou liquidação
**não recolhem contribuições**; (iii) a definição de liquidez
do Regulamento (**art. 4º, § 1º**: caixa + aplicações
financeiras líquidas + títulos públicos federais, deduzidos a
reserva FR e demais passivos e provisões reconhecidos) — é
esta a "regra nova" de liquidez citada no §12.4.1; (iv) o
**art. 36, § 2º, do Estatuto**: demonstrações semestrais e
anuais examinadas por auditores independentes e divulgadas no
sítio do FGC; (v) governança — Conselho de Administração de
5 a 9 membros, sem controladores ou empregados de instituições
financeiras; mandatos de até 3 anos, no máximo 6 consecutivos;
quarentena remunerada de 6 meses, com multa de 12 vezes a
última remuneração em caso de descumprimento; quórum de 2/3
para as excepcionalidades e para a antecipação de
contribuições. A resolução entrou em vigor na data da sua
publicação (art. 4º; DOU de 23/01/2026). O ponto (i) é o mais
relevante para o BankProof: o fundo já tem, por norma, o
poder de auditar os sistemas que produzem os números da
garantia e de publicar relatórios consolidados por associada —
a prova pública e contínua é a forma verificável de exercer
esse poder (§12.8, implicação 10).

Ou seja: o pagamento em si é rápido (3 dias úteis); o gargalo
é a **lista de credores**, que depende do liquidante e leva
30–60 dias. É exatamente aí que uma prova de passivos
contínua e reconciliada muda o jogo: a lista já existiria,
provada, no momento do decreto — ver §12.7. O FGC já opera um
atalho para valores pequenos: em 13 de fevereiro de 2026
começou o **pagamento antecipado de até R$ 1.000** pelo
aplicativo da própria instituição liquidada, para credores
diretos com créditos de até esse valor.

**O tempo real, nos casos de 2026 (round 26):** no
conglomerado Master, liquidado em 18 nov 2025, os pagamentos
começaram em **19 de janeiro de 2026** — cerca de dois meses
depois do decreto; no Banco Pleno, liquidado em 18 fev 2026,
os pedidos foram abertos em **23 de março de 2026**; na
Simpala CFI, liquidada em agosto de 2026, o pagamento começou
em **31 de agosto de 2026** (CCM Advocacia, 2026; FGC, 2026,
*Relatório Semestral 2026*). O prazo legal de três dias úteis
só começa a correr quando a lista chega; na prática, o
depositante espera semanas a meses — e o § 11 congela os
rendimentos nesse intervalo.

### 12.5.3 O padrão internacional

- **UE (DGSD):** reembolso em até **7 dias úteis** desde 2024
  (antes: 20 dias úteis, com fases de 15 em 2019 e 10 em
  2021). A EBA (2026) registra que todos os esquemas nacionais
  atingiram a meta mínima de 0,8% dos depósitos cobertos até
  o fim de 2024; no fim de 2025 os fundos somavam **€ 85
  bilhões** para **€ 9,1 trilhões** de depósitos cobertos
  (+2,9% no ano; fundos +4,9%).
- **IADI (2025):** a parcela de seguradores que **começa o
  reembolso em até sete dias** mais que dobrou, de pouco mais
  de 30% (2013) para **~70% (2024)**; o tempo médio para
  começar o reembolso caiu 57%, de **27 dias (2014) para 12
  dias (2024)**. Em casos reais de reembolso (2016–2021),
  37% dos casos reembolsaram todos os depositantes segurados
  em até sete dias úteis; incluindo *purchase and assumption*,
  49% dos casos (75% dos depositantes; 75% do valor) foram
  reembolsados em sete dias úteis.

| | Início do pagamento | Pagamento típico ao depositante |
|---|---|---|
| FDIC (P&A) | Fim de semana da falência | Próximo dia útil (agências reabrem) |
| FDIC (*payoff*) | Fim de semana da falência | Meta: até 2 dias úteis |
| FGC | Até 3 dias úteis após receber os dados finais do liquidante | Geralmente até 3 dias úteis após o termo; lista leva 30–60 dias |
| UE (DGSD) | — | Até 7 dias úteis |
| Mediana global (IADI) | 12 dias em média (2024) | ~70% começam em até 7 dias |

## 12.6 O teste de estresse de 2025–2026: a maior operação de pagamento do FGC

Os números abaixo são os do próprio FGC sobre a sua operação
de pagamento de garantias, publicados no *Annual Report 2025*
(FGC, 2026). Não há aqui nenhuma afirmação sobre a solvência
de instituição nomeada além do fato público — registrado pelo
próprio FGC — de que o BCB decretou as liquidações
extrajudiciais.

- **Abril de 2025:** operação de assistência financeira do FGC
  a instituições do conglomerado Master, para mitigar o
  impacto da incapacidade de honrar obrigações tempestivamente:
  recursos liberados semanalmente, por emissão de letras
  financeiras, alocados exclusivamente ao pagamento de
  passivos elegíveis à garantia, com limite de captação a taxas
  acima de 100% do DI e condicionamento de novos desembolsos
  a aportes do acionista controlador. Saldo das letras
  financeiras em dez/2025: **R$ 5,7 bilhões**.
- **Novembro de 2025:** liquidações extrajudiciais de Banco
  Master, Banco Master de Investimento e Letsbank (18 nov
  2025). O FGC provisionou **R$ 40,6 bilhões** em garantias a
  pagar no fim de 2025 (Master R$ 29,1 bi; Master de
  Investimento R$ 11,3 bi; Letsbank R$ 184,5 mi).
- **Pagamento:** começou em 17 de janeiro de 2026. Até 6 de
  abril de 2026, **R$ 39,3 bilhões** pagos do conglomerado
  Master (97% do total a pagar, a 698 mil credores, 91% do
  total de credores). No total, **R$ 41 bilhões em garantias
  pagos a quase 800 mil credores, 97% já distribuídos**
  (posição do relatório).
- **Will Financeira (jan/2026) e Banco Pleno (fev/2026):**
  garantias estimadas em R$ 6,3 bi e R$ 4,9 bi,
  respectivamente. Pagamento antecipado (até R$ 1.000) para
  clientes diretos do Will Bank desde 13 fev 2026: R$ 125,7
  milhões (71% do total de antecipações). Garantias do Banco
  Pleno desde 23 mar 2026: R$ 3,5 bilhões (74%, 103 mil
  credores).
- **Custo total estimado: R$ 51,7 bilhões** em garantias;
  **impacto combinado de R$ 57,4 bilhões** nas reservas do
  FGC, incluindo a operação de assistência. O próprio FGC
  registra que a potencial liquidação do conglomerado Master
  poderia ter consumido **cerca de metade das suas reservas
  de caixa**.
- **Primeiro semestre de 2026 (round 26, FGC, *Relatório
  Semestral 2026*, lido diretamente):** foram pagos
  **R$ 50,4 bilhões** em garantias a **cerca de 2,2 milhões
  de beneficiários** (Master, Master de Investimento,
  Letsbank, Will Bank e Banco Pleno). Em agosto de 2026 o BCB
  decretou ainda a liquidação extrajudicial da **Simpala
  S.A. CFI**; o pagamento começou em 31 de agosto e, até ao
  início de setembro, tinham sido pagos R$ 206,7 milhões a
  cerca de 5,5 mil credores (~32,5% do total a desembolsar
  nessa liquidação). Posição dos pagamentos até **10 set
  2026**:

  | Instituição | Valor pago | % do total | Credores pagos |
  |---|---|---|---|
  | Conglomerado Master | R$ 40,2 bi | 98,82% | 722 mil (94,20%) |
  | Will Bank (até R$ 1 mil) | R$ 136,8 mi | 76,91% | 1,3 milhão (21,24%) |
  | Will Bank (acima de R$ 1 mil) | R$ 5,9 bi | 96,51% | 284 mil (91,00%) |
  | Banco Pleno | R$ 4,6 bi | 95,48% | 138 mil (90,53%) |
  | Simpala CFI | R$ 338,6 mi | 53,29% | 9,7 mil (44,61%) |
  | **Total** | **R$ 51,2 bi** | — | **2,5 milhões** |

  A tabela mostra o mesmo padrão do §12.5.2: o pagamento,
  uma vez iniciada a lista, avança depressa (Master a 98,82%
  do valor); o que demora é a lista — a Simpala, a mais
  recente, ia a 53,29% do valor dez dias depois do início.

  **Atualização novembro de 2026 — um ano da liquidação
  (round 34; balanço do FGC de 16 nov 2026, via SBT News e
  G1, 18 nov 2026; detalhamento via Times Brasil/CNBC):**
  o FGC já desembolsou **R$ 54,8 bilhões** no caso Master —
  cerca de **R$ 50 bilhões após a quebra** (Master, Master de
  Investimento, Letsbank, Will Bank, Pleno, Simpala) e
  **R$ 4,3 bilhões de assistência no 1º semestre de 2025**,
  quando o grupo ainda operava (os dois componentes são
  aproximações da fonte e não somam exactamente o total).
  Posição por instituição:

  | Instituição | Valor pago | % do total | Credores pagos |
  |---|---|---|---|
  | Banco Master | R$ 28,8 bi | 98,89% | ~570,5 mil |
  | Master de Investimento | R$ 11,2 bi | 99,30% | ~305 mil |
  | Will Bank | R$ 6,03 bi | — | 1,687 milhão |
  | Banco Pleno | R$ 4,6 bi | 96,23% | 139 mil |
  | Letsbank | R$ 172,4 mi | 93,29% | — |
  | Simpala CFI | R$ 514,5 mi | 81,05% | 15,5 mil |

  **Ainda por pagar: R$ 923,5 milhões** (Times Brasil/CNBC,
  a partir do mesmo balanço): R$ 600 mi a 78,3 mil credores
  do Master, Master de Investimento, Letsbank e Will Bank —
  dos quais R$ 416,5 mi a 53,3 mil clientes da primeira leva
  (18 nov 2025) — mais os pendentes do Pleno e da Simpala
  (Simpala: R$ 120,4 mi a 6,5 mil credores). Desde janeiro,
  o FGC já restituiu R$ 40,1 bi a 941,2 mil clientes das três
  instituições da primeira leva. Um ano depois do decreto,
  **36,4 mil credores do Banco Master (6% do total) ainda
  não receberam**. **Divergência a reconciliar:** o SBT News
  e o Atom noticiam, a partir do mesmo balanço, **R$ 2,4 bi
  ainda por pagar** — número que não reconcilia com os
  R$ 923,5 mi itemizados pelo Times Brasil/CNBC; fica como
  item em aberto até a próxima publicação do FGC.
  **A cauda longa dos micro-créditos:** 4,9 milhões de
  clientes do Will Bank com menos de R$ 1 mil a receber
  **não solicitaram o resgate** de ~R$ 40,2 milhões — cerca
  de 90% deles têm menos de R$ 10 a receber. O gargalo final
  da operação não é o pagamento nem a lista: é o credor
  pedir. Quem atingiu o teto de R$ 250 mil por conglomerado
  no Master não tem valores adicionais a receber do Will Bank
  (mesmo conglomerado). O FGC não respondeu ao Times Brasil
  até a publicação da matéria.
  **Contexto (Metrópoles/UOL, 18 nov 2026, com dados do BC):**
  em 2026 o BC decretou **21 liquidações extrajudiciais** —
  o maior número desde 2002 (24); **11 ligadas ao caso
  Master**; em 2025 foram apenas 4 (todas do conglomerado
  Master); média da última década: 5 por ano. As 10 não
  ligadas ao Master foram por infrações ligadas ao Pix e a
  regras cambiais; as mais recentes: MW Pay (29 out),
  Cooperagre e Consórcios Roma (nov). O Banco Master Múltiplo,
  em RAET desde nov/2025, foi liquidado definitivamente em
  março de 2026. Estimativas de imprensa (não oficiais)
  colocam o prejuízo total do caso em ~R$ 76 bilhões,
  somando FGC, BRB, regimes de previdência e empresas — o
  número não é oficial e não é usado como facto neste
  documento.
  **Actualização dezembro de 2026 — a onda de liquidações
  continua, fora do perímetro do FGC (round 44; BCB, nota de
  4 dez 2026, lida directamente):** em 4 de dezembro de 2026 o
  BC decretou a liquidação extrajudicial das duas entidades do
  conglomerado prudencial BMP — BMP SCMEPP e BMP SCD (Atos do
  Presidente nº 1.395 e 1.396/2026; liquidante José Eduardo
  Victória) — e, no mesmo dia, da Conta Pronta Instituição de
  Pagamento. O total de 2026 sobe de 21 para **24 liquidações**,
  igualando o recorde de 2002. As três instituições **não
  tinham captações por instrumentos cobertos pelo FGC** (BCB,
  nota de 4 dez 2026) — a onda continua, mas os casos novos
  estão fora do perímetro do fundo. A BMP, segmento S5,
  respondia por 0,012% dos activos do SFN; era a infra-estrutura
  de *banking as a service* por trás de contas digitais, Pix,
  cartões e crédito de cerca de 800 empresas (Folha de S.Paulo,
  via PSNA). Um dia antes, a Polícia Federal indiciou sete
  sócios e administradores (Operação Cliente Fantasma; fase
  ostensiva em fev/2026) por gestão fraudulenta, lavagem de
  dinheiro, sonegação de informações ao BC e embaraço à
  investigação — indiciamento não é condenação. Os bens dos
  controladores e ex-administradores ficaram indisponíveis (Lei
  nº 6.024/1974, art. 36).
  **Actualização dezembro de 2026 — a cauda da BMP ganha
  números (round 75; UOL, 7 dez 2026, levantamento com
  documentos enviados à CVM entre 4 e 7 dez; The Startup
  Journal, 8 dez 2026, a mesma pesquisa Vitrify, com detalhe;
  Finsiders Brasil, ~8 dez 2026):** ao menos **54 fundos ou
  classes de fundos** manifestaram-se à CVM sobre o caso em
  três dias; nove carteiras informaram **R$ 1,26 bilhão em
  créditos endossados pela BMP em 30 de novembro** (já
  descontadas as provisões para possíveis perdas); a BMP
  participava de ao menos **105 operações de securitização que
  somavam R$ 8,1 bilhões** em saldo devedor (~US$ 1,424
  bilhão): **80 CRI (~US$ 1,16 bilhão), 22 CRA (~US$ 228
  milhões) e 3 debêntures de securitização (~US$ 35
  milhões)**; por papel, em 63 operações (~US$ 527 milhões)
  a BMP detém as contas vinculadas, de arrecadação ou escrow,
  ou é banco depositário; em 33 (~US$ 756 milhões) actuou
  como bancarizadora; nas 9 restantes (~US$ 147 milhões) é
  cedente, agente de garantias ou credora. Os dois fundos da
  **Solfácil** concentram **R$ 805,4 milhões** em créditos
  endossados (quase dois terços do total das nove carteiras;
  seis CRI de ~US$ 422 milhões com a BMP como endossante
  inicial); o **TKO I** tem a maior concentração individual
  (**R$ 162,9 milhões**). A BMP era **cedente de CCBs de 157
  FIDCs**. Quatro securitizadoras publicaram factos relevantes
  até às 9h de 7 de dezembro (Vert, Canal e Leverage
  detalharam; Riza ainda apurava). Os fundos suspenderam
  compras de créditos, interromperam pagamentos a cotistas e
  avaliam encerrar actividades; o fundo JP MM consultou os
  cotistas sobre a continuidade ou a liquidação (voto até 22
  dez, apuração a 23 dez). Os dados do BC apontam **450
  tomadores de BaaS (280 ligados à SCD, 170 à SCMEPP)** —
  denominador distinto das ~800 empresas atendidas (Folha via
  PSNA, round 65); ambos ficam registados. Nenhuma das duas
  licenças pode captar recursos do público, pelo que ficam
  fora do FGC; os CRI e CRA também não têm a garantia do
  fundo. **Ressalva da fonte:** a Vitrify revistou 15.138
  documentos de emissões de 18 securitizadoras e adverte que
  o saldo devedor não equivale ao depositado na BMP e que o
  total é um piso. **Nota de leitura:** a leitura directa do
  artigo do UOL falhou nesta ronda (`browser.open` devolveu
  `destination_unavailable`); os valores vêm dos excertos da
  busca, corroborados pelo Startup Journal. A cauda não
  coberta da segunda onda mede-se agora nos dois perímetros:
  zero custo para o FGC, R$ 8,1 bi em títulos e R$ 1,26 bi em
  créditos endossados fora dele.
  **A cauda não coberta do caso Master (round 44; JusConsulta,
  17 nov 2026, com dados do BC):** em junho de 2025 o BC
  registava um passivo total de R$ 91,2 bilhões no conglomerado
  Master e instituições vinculadas, dos quais R$ 82,4 bilhões
  em dívidas e compromissos com credores. O FGC pagou R$ 54,8
  bi dentro do teto de cobertura; segundo a matéria, cerca de
  **R$ 50 bilhões em dívidas do conglomerado seguem sem
  ressarcimento** — credores acima do teto de R$ 250 mil
  (fundos de investimento, empresas, regimes próprios de
  previdência — RPPS), que dependem da liquidação e da
  realização dos activos. O número de R$ 50 bi é uma estimativa
  da matéria, não um total oficial, e a aritmética não fecha
  exactamente com os âncoras do BC (91,2 e 82,4 bi) — é
  registado como estimativa de imprensa. O risco fiscal: se os
  RPPS não recuperarem os valores, os governos poderão precisar
  de aportes para pagar aposentadorias e pensões. Sobre quem
  paga a conta do FGC, a matéria regista o debate: Alexandre
  Chaia (Insper) — na prática quem sustenta o seguro são os
  investidores, que aceitam rendimentos menores; Roberto
  Troster — os bancos repassam o custo ao crédito; "todos nós
  pagamos um pouquinho".
  **Correcção de leitura (round 44):** o valor de R$ 1,37 bi
  para o Will Bank, registado no round 34 como "≤ R$ 1 mil" e
  assinalado como provável erro decimal (10x os R$ 136,8 mi do
  round 26), foi lido directamente no artigo do iamonitormews
  (16 nov 2026): a faixa é **"até R$ 1 milhão"** — "os
  pagamentos aos credores com valores acima de R$ 1 milhão
  somam R$ 5,9 bilhões, enquanto os clientes com valores de
  até R$ 1 milhão receberam R$ 1,37 bilhão". A hipótese de
  erro decimal do round 34 **retira-se**. Mas as duas faixas
  somam R$ 7,27 bi, acima do total pago ao Will Bank (R$ 6,03
  bi, Times Brasil/CNBC) — a repartição por faixa continua sem
  reconciliar e **não é usada como facto** neste documento.
  Nota de qualidade da fonte: o artigo é conteúdo com curadoria
  de IA ("IA MonitorNews"), o que limita o seu peso.
  **Reconciliação parcial da divergência R$ 2,4 bi vs R$ 923,5 mi
  (round 44):** as duas itemizações independentes do pendente
  convergem. O Times Brasil/CNBC itemiza R$ 923,5 mi (R$ 600 mi
  Master + Master Inv + Letsbank + Will; R$ 416,5 mi da primeira
  leva; Simpala R$ 120,4 mi). O iamonitormews dá o Master
  sozinho em R$ 324,7 mi pendentes — e a soma fecha com a
  primeira leva: Master R$ 324,7 mi + Master de Investimento
  ~R$ 78 mi (0,70% de R$ 11,2 bi) + Letsbank ~R$ 12,4 mi
  (6,71% de R$ 172,4 mi) ≈ R$ 415 mi, contra R$ 416,5 mi do
  Times. O peso da evidência passa a favorecer os R$ 923,5 mi
  como o total pendente a credores identificados. Os R$ 2,4 bi
  do SBT News continuam sem itemização e sem reconciliação — a
  divergência fica em aberto, mas agora como *outlier* de uma
  única fonte, não como empate.
  **Actualização dezembro de 2026 — a divergência continua em
  aberto (round 55):** nenhuma publicação nova do FGC desde a
  ronda 44 — balancete e censo continuam parados em agosto/2026
  (ver §12.3.3) — por isso não há dado novo para fechar a
  divergência; fica em aberto até ao próximo relatório do FGC.
  **Correcção — a repartição por faixa do Will Bank fecha-se
  (round 65; FGC, release do Relatório Semestral 2026,
  11/09/2026, lido directamente nesta ronda):** a tabela do
  próprio FGC governa — Will Bank até R$ 1 mil: **R$ 136,8
  milhões** (76,91%); acima de R$ 1 mil: **R$ 5,9 bilhões**
  (96,51%); a soma é **R$ 6,0368 bilhões ≈ R$ 6,03 bilhões**,
  o total pago ao Will Bank. O valor de "R$ 1,37 bilhão até
  R$ 1 milhão", lido no iamonitormews no round 44,
  **rejeita-se**: soma R$ 7,27 bi com a outra faixa, impossível
  contra o total de R$ 6,03 bi e contra a tabela do FGC.
  A hipótese de erro decimal do round 34 **reinstala-se** (10x
  os R$ 136,8 mi; "R$ 1 milhão" por "R$ 1 mil") e a retirada
  do round 44 **retira-se**. A repartição por faixa passa a
  ser usada como facto, com a fonte primária; o item em aberto
  das rondas 44 e 55 **fecha-se**. Lição de método: uma fonte
  secundária com curadoria de IA não prevalece sobre a tabela
  do próprio fundo — e o round 44 errou ao retirar a hipótese
  correcta com base nela. (A divergência R$ 2,4 bi vs
  R$ 923,5 mi de "ainda por pagar" **não** se fecha com isto:
  é outro número; continua em aberto por falta de publicação
  do FGC — ver §12.3.3.)
  **Actualização dezembro de 2026 — a cauda não coberta ganha
  números (round 65; Metrópoles, via metroa, actualizado
  04/12/2026 — imprensa, não oficial):** fora do perímetro do
  FGC, o caso Master deixou perdas que o seguro não cobre:
  o BRB provisiona **R$ 8,8 bilhões** para carteiras do
  Master; os regimes de previdência de servidores que
  compraram papéis do grupo perderam **mais de R$ 4 bilhões**
  (só o Rioprevidência, cerca de **R$ 1 bilhão**); empresas
  com títulos do Master, como a Cedae, somam perdas de cerca
  de **R$ 2,2 bilhões**. O mesmo balanço de um ano regista
  que o Banco Master, "no papel" com mais de **R$ 90 bilhões
  em activos**, tinha apenas **R$ 4 milhões em caixa** quando
  a operação foi encerrada — a distância entre o balanço
  declarado e a realidade que uma prova de activos teria de
  medir. No Banco Central, as suspeitas atingiram Paulo Sérgio
  Neves de Souza, ex-director de Fiscalização, e Belline
  Santana, ex-chefe do Departamento de Supervisão Bancária,
  ambos afastados em meio a investigações sobre possíveis
  pagamentos e favorecimento ao Master. Todos os valores
  deste parágrafo são de imprensa, não oficiais, e não entram
  nos totais do fundo; o prejuízo total de ~R$ 76 bilhões
  continua a ser uma estimativa de imprensa, não um total
  oficial.
  **Governação do FGC sob investigação — o caso Master chega
  ao topo do fundo (round 55; FGC, nota de 04/12/2026, via
  g1; revista *piauí*, 02/12/2026, via g1/Investidor10):** a
  2 de dezembro de 2026 a revista *piauí* (reportagem de
  Consuelo Dieguez, a partir de mensagens recuperadas pela
  Polícia Federal no telemóvel de Daniel Vorcaro) revelou que
  Daniel Lima, diretor-presidente do FGC desde 2019 (mandato
  2025–2028), manteve contacto frequente com Daniel Vorcaro,
  fundador do Banco Master, entre 2023 e novembro de 2025:
  **452 mensagens de WhatsApp, 52 chamadas telefónicas (39
  atendidas) e cerca de dez encontros privados** nas
  dependências do banco ou em restaurantes. Segundo a
  reportagem, Lima teria orientado Vorcaro sobre questões
  estratégicas e sobre operações de assistência financeira em
  meio ao agravamento da crise do Master, dado sugestões sobre
  a comunicação pública do banco durante a crise, indicado
  contactos para aquisição de activos e nomes para o conselho
  do banco — e partilhado informação interna, entre ela um
  informe da XP a alertar os assessores sobre o risco de
  crédito do Master e uma nota confidencial de entidades
  bancárias a criticar uma emenda parlamentar de interesse do
  Master. A 4 de dezembro o Conselho de Administração do FGC
  determinou a abertura de uma **investigação interna, sob a
  supervisão de profissionais externos independentes e com o
  apoio de assessores especializados**, e recomendou que Lima
  se afastasse do cargo até à conclusão da investigação; Lima
  aceitou, e o conselheiro **Genaro Dueire Lins** assumiu
  interinamente a presidência. Segundo o FGC, a medida "tem
  caráter preventivo e busca preservar a independência da
  apuração"; não há prazo anunciado para a conclusão.
  **Actualização (round 65):** a nota de 04/12/2026 foi enviada
  às associadas e publicada no sítio do FGC a 8 dez 2026, 15h19
  — o mesmo conteúdo da nota à imprensa, agora como documento
  do fundo; até 09/12/2026, 14h41 -03, não há resultado da
  investigação nem prazo anunciado (verificação ao vivo; todas
  as fontes repetem a notícia de 4 dez). Em
  manifestação após a decisão, Lima afirmou que a sua gestão
  foi sempre pautada pelo compromisso com os interesses da
  instituição, dos bancos associados e da estabilidade do
  sistema financeiro; antes, dissera à *piauí* que a
  interlocução com dirigentes de instituições em dificuldades
  faz parte da actuação do FGC. Nada disto é uma conclusão de
  irregularidade: a investigação está em curso e o afastamento
  é preventivo. **Contexto criminal (novembro de 2026):** a
  28 de novembro a Polícia Federal prendeu Augusto Lima,
  ex-director-geral do Banco Master; a 30 de novembro indiciou
  14 pessoas, entre elas Vorcaro, o pai Henrique Vorcaro e o
  cunhado Fabiano Zettel, por suspeita de participação numa
  estrutura clandestina de monitorização e intimidação
  ("A Turma"), no âmbito da Operação Compliance Zero. Indiciamento
  e prisão não são condenação. Para o BankProof, o episódio é
  o teste de governação do próprio segurador: a operação de
  assistência de abril de 2025 (§12.6) foi decidida pela
  direcção agora sob investigação, e foi precisamente a
  assistência — a decisão discricionária de injectar dinheiro
  público-privado numa instituição em dificuldade, antes do
  decreto — que a proximidade revelada pode ter afectado. Ver
  implicação 12 (§12.8).
- **Resposta de funding:** antecipação de 60 contribuições
  (R$ 32,2 bilhões, §12.4.3). Mesmo após o choque, o FGC
  afirma manter reservas robustas para cenários severos de
  estresse.
- **Para escala:** as liquidações de Portocred e BRK em 2023 —
  os casos anteriores — tiveram provisões de R$ 20,4 milhões
  e R$ 44,4 milhões, respectivamente, quase integralmente
  pagas até o fim de 2025. O caso Master é cerca de **mil
  vezes maior** que os dois casos de 2023 somados.

> O ângulo da resolução — o que o regime vigente conseguiu e não
> conseguiu fazer no caso Master, o PLP 281/2019, o bail-in e o
> que acontece com o depositante — está no doc 14
> (`docs/14-bank-resolution-brazil.md`, round 12).

O contraste com a FDIC é instrutivo: o DIF perdeu
US$ 6,4 bilhões de saldo em 2023 (US$ 128,2 bi → US$ 121,8 bi)
com três falências grandes e se recuperou em dois anos por
*assessments* — incluindo uma avaliação especial. O FGC
absorveu um choque proporcionalmente maior em um único evento
e respondeu com antecipação de contribuições, não com socorro
público. Nos dois casos, o fundo sobreviveu; nos dois casos, o
custo da opacidade prévia foi pago depois, pelos associados.

## 12.7 Mandatos: *paybox*, *paybox plus* e minimizador de perdas

A IADI (2025) classifica os mandatos em quatro tipos. A
tendência global é de expansão: a parcela de seguradores
*paybox* puros (só cobram prêmios e reembolsam) caiu de 25%
(2014) para **11% (2024)**, o menor nível já medido; *paybox
plus* subiu de 36% para **51%**; *loss minimiser* e *risk
minimiser* somam 38%. **89%** dos seguradores têm algum papel
em resolução (75% em 2014); **82%** participam do financiamento
de resolução; **37%** são eles próprios a autoridade de
resolução (25% em 2014). Na América Latina e Caribe, *paybox
plus* é 60% e *loss minimiser* 33%; na América do Norte, todos
são *loss* ou *risk minimisers* (83% *risk minimisers*).

- **FGC — *paybox plus*:** paga garantias e pode fazer
  operações de assistência (liquidez ou reestruturação de
  capital) quando mais baratas que a liquidação — a operação
  de abril de 2025 (§12.6) é o exemplo. Não é autoridade de
  resolução: quem decreta intervenção/liquidação é o BCB.
- **FDIC — *loss minimiser / risk minimiser*:** é a autoridade
  de resolução (*receiver*), escolhe o método de menor custo
  para o DIF, opera *bridge banks* e cobra *assessments*
  precificados por risco. A exceção de risco sistêmico (§9.9.1)
  é a válvula que permite proteger depositantes não segurados
  quando a falência ameaça o sistema — usada para SVB e
  Signature em março de 2023.
- **Tecnologia e resolução são as duas tendências prioritárias**
  para os seguradores no horizonte de 3–5 anos (IADI, 2025):
  tecnologia é a prioridade nº 1 para 44%; resolução, para
  28%. 85% esperam impacto significativo de fintechs e de
  redes sociais; 71%, de inteligência artificial; 78%,
  de resolução.

## 12.8 Implicações para o BankProof (leituras do projeto, não fatos)

1. **A lista de credores é o gargalo — e é o nosso objeto.**
   O FGC paga em ~3 dias úteis; a lista leva 30–60 dias. Uma
   prova de passivos contínua, reconciliada e publicada
   (árvore de Merkle, §04) *é* a lista de credores, pronta no
   momento do decreto. O ganho de velocidade não está no
   pagamento, está na preparação.
2. **O seguro cobre ~48% do valor; a prova precisa cobrir
   100%.** Os não segurados são quem corre primeiro (SVB:
   94% não segurado). A prova de passivos não serve só ao
   pequeno depositante segurado — serve sobretudo a quem não
   tem fundo para segurá-lo.
3. **O fundo é fino por desenho (1,4%–2,2%).** Um único evento
   grande consome metade dele. A função econômica da prova não
   é substituir o fundo, é reduzir a frequência com que ele é
   testado — e dar ao fundo, antes da falência, o preço do
   risco que hoje ele só conhece depois.
4. **Assistência antes da liquidação precisa de números
   confiáveis.** A operação de assistência do FGC de abril de
   2025 foi decidida com as informações disponíveis então; o
   relatório registra que, até a liquidação, as informações
   indicavam que a operação com o BRB poderia reduzir
   significativamente o impacto. Uma prova pública e contínua
   teria dado ao FGC — e ao mercado — os mesmos números, sem
   depender de informação privada.
5. **O fundo já mobiliza funding *ex post* em escala.**
   A antecipação de R$ 32,2 bilhões em 60 contribuições mostra
   que o sistema consegue levantar recursos rapidamente quando
   precisa. O que falta não é o mecanismo de funding — é a
   detecção precoce que permitiria agir antes de precisar
   dele.
6. **Padrão de prova como infraestrutura do segurador.**
   A resolução que exige informações tempestivas, precisas e
   abrangentes das associadas (§12.5.2) aponta na mesma
   direção do BankProof: o segurador quer os dados antes da
   falência. A prova de passivos é a forma criptograficamente
   verificável de entregar esses dados — sem revelar posições
   individuais, via Merkle + prova de conhecimento zero
   (§04, §05).
7. **O regulador já precifica o risco a partir de dados de
   balanço — a prova tornaria esse preço contínuo e público.**
   A Res. CMN 5.295/2026 (§12.4.1) cobra mais de quem capta
   muito com o selo do FGC face ao próprio património e
   obriga-o a alocar o excedente em títulos públicos. É
   precificação de risco com dados declarados, apurados
   mensalmente, visíveis só ao regulador e ao fundo. Uma
   prova de passivos pública e contínua daria o mesmo sinal
   ao mercado, em tempo real, sem esperar pela apuração
   mensal — e sem depender de a instituição declarar
   correctamente o seu Valor de Referência.
8. **O decreto congela o passivo — a prova é o retrato
   congelado.** O § 11 (§12.5.2) fixa o valor garantido na
   data do decreto e corta os rendimentos a partir daí; o
   art. 3º obriga o FGC a provisionar nessa mesma data. Tudo
   no regime vigente assume que existe, no dia do decreto,
   uma lista verdadeira de credores e valores. Hoje essa
   lista é reconstruída depois, pelo liquidante, em 30–60
   dias. A prova de passivos contínua é essa lista, já
   provada, no momento em que o decreto a congela — e o
   facto de o valor parar de render no decreto torna o
   atraso da lista um custo directo para o depositante, não
   uma mera lentidão administrativa.
9. **A última milha não é pagar — é o credor pedir.** Um ano
   depois do decreto, 98,89% do valor do Banco Master estava
   pago, mas 4,9 milhões de clientes do Will Bank com menos
   de R$ 1 mil nunca pediram o resgate — ~90% deles por
   menos de R$ 10. O fundo resolveu o problema dos grandes
   valores e esbarrou no problema dos pequenos: o custo de
   pedir excede o valor a receber. Uma prova de passivos
   pública, com a lista de credores já provada no decreto,
   não resolve sozinha a fricção do pedido — mas muda o seu
   desenho: o credor não precisaria provar o que tem a
   receber, só indicar onde receber. O valor em jogo é
   pequeno em reais (R$ 40,2 mi) e enorme em pessoas
   (4,9 mi) — é a medida de quantos depositantes o sistema
   actual deixa para trás por fricção, não por falta de
   cobertura.
10. **O regulador já constrói o tubo de dados que a prova
    precisa.** A Res. CMN 5.279/2026 (§12.5.2) dá ao FGC o
    poder de auditar os sistemas que apuram os valores
    garantidos e de publicar relatórios consolidados por
    associada; a regulamentação da Res. CMN 5.295/2026
    prevê, a partir de novembro de 2026, informações mais
    detalhadas às associadas sobre investidores e aplicações
    cobertas; e a Res. BCB 551/2026 liga a antecipação de
    contribuições ao compulsório. O regime está a mover-se,
    por via normativa, na direcção de dados por instituição,
    auditáveis e correntes. O que falta é a camada de
    verificação pública: os dados circulam entre regulador,
    fundo e associadas, mas o depositante continua a ver só
    o selo. A prova de passivos é a camada que falta — não
    uma infra-estrutura paralela, mas a publicação
    verificável da infra-estrutura que o regulador já está a
    construir.
11. **A liquidação fora do perímetro do FGC também precisa de
    prova.** As três liquidações de dezembro de 2026 (BMP
    SCMEPP, BMP SCD, Conta Pronta) não tinham captações cobertas
    pelo FGC — o fundo não paga nada, mas os clientes dessas
    instituições continuam sem saber onde está o seu dinheiro:
    a BMP era a infra-estrutura por trás de ~800 empresas. O
    seguro de depósitos protege quem está dentro do perímetro;
    a prova de passivos protege quem está fora dele também,
    porque o passivo existe quer haja garantia, quer não. Num
    regime em que a liquidação se torna rotina (24 em 2026,
    recorde de 2002 igualado), a lista de credores provada faz
    falta mesmo quando não há fundo a pagar — sobretudo quando
    a instituição liquidada é infra-estrutura de outras
    empresas. E a cauda não coberta do Master (~R$ 50 bi de
    dívidas sem ressarcimento, contra R$ 54,8 bi pagos pelo
    FGC) mostra o limite do desenho: o fundo resolve metade do
    problema de credores de um conglomerado; a outra metade
    depende da liquidação — e de saber o que há para
    liquidar.
12. **O segurador também precisa de prova — de independência.**
    O afastamento do diretor-presidente do FGC em dezembro de
    2026 (§12.6) mostra que o risco de governação não está só
    nos bancos segurados: está no próprio fundo. A assistência
    financeira — a decisão discricionária de socorrer uma
    instituição antes do decreto — é o ponto do regime em que
    a confiança depende de pessoas, não de regras: não há
    fórmula que diga quando assistir e quando liquidar, e a
    decisão é tomada com informação privada, em conversas
    privadas. Uma prova de passivos pública e contínua não
    impede contactos privados, mas muda o que eles podem
    decidir: se o passivo, a cobertura e o preço do risco
    estivessem publicados e verificados, a assistência teria
    de ser justificada contra números públicos — e a
    proximidade entre segurador e segurado deixaria de ser o
    canal por onde a informação circula. O episódio também
    mostra o outro lado: a investigação interna foi aberta
    pelo próprio Conselho do FGC, com supervisão externa
    independente — a governação do fundo funcionou como
    desenhada, ainda que tarde. A prova pública é o complemento
    dessa governação, não o substituto: ela dá ao Conselho, ao
    regulador e ao depositante os mesmos números, ao mesmo
    tempo, sem depender de quem fala com quem.
13. **A prova lê a tabela primária, não o resumo (round 65).**
    A correcção da repartição do Will Bank (§12.6) é uma lição
    de ingestão: uma fonte secundária com curadoria de IA
    inventou uma repartição plausível (R$ 1,37 bi "até
    R$ 1 milhão") que sobreviveu a duas rondas porque era
    internamente coerente — e só a tabela do próprio FGC a
    matou. Um parser de divulgação que ingira resumos de
    imprensa herda os erros dos resumos. A ingestão do
    BankProof deve ordenar as fontes (a tabela do fundo acima
    da cobertura secundária) e aplicar o teste aritmético que
    teria apanhado o erro logo: nenhuma repartição pode somar
    mais do que o total que diz repartir (1,37 + 5,9 = 7,27 ≠
    6,03). O erro do round 44 — retirar a hipótese correcta
    com base na fonte errada — mostra que a hierarquia de
    fontes tem de estar escrita, não implícita.
14. **O passivo tem prova; o activo, nem por isso (round 65).**
    O Master tinha, "no papel", mais de R$ 90 bilhões em
    activos e apenas R$ 4 milhões em caixa ao encerrar (§12.6).
    O FGC pagou R$ 54,8 bi não porque o banco tivesse os
    activos, mas porque a garantia é uma promessa sobre
    passivos, paga do balanço do próprio fundo. Uma prova de
    passivos diz o que é devido; não diz o que o banco detém.
    O fosso R$ 90 bi → R$ 4 mi é o buraco do lado do activo
    que uma prova de passivos não preenche — precisa da perna
    de prova de activos (doc 05). O âmbito do BankProof tem de
    ficar explícito: provar o passivo sem provar o activo é
    provar metade da solvência.

## Bibliografia — adições, round 10 (7 dez 2026)

- Fundo Garantidor de Créditos (FGC). *FGC 2025 Annual Report*
  (edição em inglês). São Paulo: FGC, 2026.
  fgc.org.br/documents/54680/54796/FGC_Annual+Report+2025.pdf.
  Lido diretamente neste round: cobertura (R$ 250 mil; teto de
  R$ 1 milhão em 4 anos; DPGE R$ 40 mi / R$ 400 mi), contribuições
  (0,01% a.m.; adicional por risco; DPGE 0,02% a.m.), volumes
  (elegíveis R$ 5,53 tri; cobertos R$ 2,65 tri; 641 mi contas),
  patrimônio líquido R$ 123,2 bi, liquidez R$ 123,4 bi (regra
  anterior) / R$ 81,7 bi (Res. CMN 5.279/2026), meta 2,5%,
  déficit R$ 17,1 bi, operação Master (provisão R$ 40,6 bi;
  R$ 41 bi pagos a ~800 mil credores; custo total estimado
  R$ 57,4 bi), antecipação de 60 contribuições (R$ 32,2 bi),
  processo de pagamento (lista em 30–60 dias; pagamento em
  até 3 dias úteis).
- Federal Deposit Insurance Corporation (FDIC). *Quarterly
  Banking Profile, Fourth Quarter 2025*. Washington: FDIC,
  2026. fdic.gov. DIF US$ 153,9 bi; *reserve ratio* 1,42%;
  depósitos segurados US$ 10,82 tri; 4.336 instituições.
- Federal Deposit Insurance Corporation (FDIC). *2025 Annual
  Report*. Washington: FDIC, 2026. DIF US$ 153,9 bi, o maior
  desde 1933; *reserve ratio* cruzou o mínimo de 1,35% em
  junho de 2025; fim do Plano de Restauração; avaliação
  especial de 2023 (7 de 8 coletas; alíquota da 8ª coleta
  reduzida de 3,36 pb para 2,97 pb). Conferido via GAO
  (GAO-26-107996, 26 mar 2026, auditoria das demonstrações
  de 2025 e 2024) e via resumo do relatório.
- International Association of Deposit Insurers (IADI).
  *Deposit Insurance in 2025 — Global Trends and Key Issues*.
  Basel: IADI, julho de 2025. iadi.org/uploads/
  Deposit-Insurance-in-2025-Global-Trends-Report.pdf. Lido
  diretamente neste round: mandatos (*paybox* 11%, *paybox
  plus* 51%); reembolso em até 7 dias ~70% (2024), média de
  12 dias (vs 27 em 2014); funding *ex ante* 98%, prêmios por
  risco 56–58%; mediana global dos fundos 2,2% dos depósitos
  segurados; total global US$ 411 bi; cobertura de 48% do
  valor (primeira interrupção da queda desde 2019); SVB 94%
  não segurado.
- European Banking Authority (EBA). "EU deposit guarantee
  scheme funds to protect depositors against bank failures
  continue to grow and have reached a volume of €85bn."
  Comunicado à imprensa, 2026 (dados de fim de 2025).
  eba.europa.eu. Fundos € 85 bi; depósitos cobertos € 9,1 tri;
  meta de 0,8% atingida por todos os esquemas.
- Directiva 2014/49/UE (DGSD), de 16 de abril de 2014, relativa
  aos sistemas de garantia de depósitos. Cobertura € 100 mil;
  reembolso em até 7 dias úteis desde 2024; meta de meios
  financeiros de 0,8% dos depósitos cobertos até 3 jul 2024.
- Banco Central do Brasil. "Deposit insurance (FGC and
  FGCoop)." Yale Program on Financial Stability, Resource
  Library. elischolar.library.yale.edu/ypfs-documents/11792.
  Lido diretamente neste round: Resoluções CMN 4.222/2013 e
  4.284/2013; cobertura R$ 250 mil por conglomerado e teto de
  R$ 1 mi em 4 anos; exclusões; vedação de recursos públicos
  (Lei de Responsabilidade Fiscal).
- Federal Deposit Insurance Corporation (FDIC). *Notice of
  Proposed Rulemaking on Assessments Thresholds, Rate
  Schedules, and Adjustments* (RIN 3064-AG27). Memorando à
  Diretoria, 25 jun 2026. Redução proposta de 2 pb (pequenas)
  e 1 pb (grandes); limiar US$ 10 bi → US$ 30 bi; ajuste por
  prontidão de resolução.
- Conselho Monetário Nacional. Resolução CMN 5.279, de 22 de
  janeiro de 2026 (em vigor desde 23/01/2026). Quantificação
  da liquidez do FGC e prazo de até 3 dias úteis para o início
  do pagamento da garantia ordinária (Regulamento do FGC,
  art. 2º, §§ 11 e 12). Número e data conferidos no round 17
  (Reuters, 22 jan 2026; textos secundários que citam o
  regulamento consolidado).
- Federal Deposit Insurance Corporation (FDIC). *Statistics at
  a Glance — Historical Trends, Fourth Quarter 2025*.
  fdic.gov. Série do DIF (2022: US$ 128,2 bi; 2023: US$ 121,8
  bi; 2024: US$ 137,1 bi; 2025: US$ 153,9 bi); instituições
  seguradas e problemáticas.

## Bibliografia — adições, round 17 (7 dez 2026)

- Conselho Monetário Nacional. Resolução CMN 4.785, de 23 de
  março de 2020 (altera a Res. CMN 4.222/2013). Art. 3º:
  contribuição especial de 0,03% a.m. sobre DPGE sem cessão
  fiduciária; 0,02% a.m. com cessão fiduciária de recebíveis.
  Texto lido diretamente neste round (fgc.org.br; versão
  consolidada em normativos.bcb.gov.br).
- Fundo Garantidor de Créditos (FGC). "Material para
  corretoras", versão dezembro/2025. fgc.org.br. Confirma
  0,02% a.m. (DPGE com alienação de recebíveis) e 0,03% a.m.
  (estoque de DPGE sem alienação de recebíveis).
- Federal Deposit Insurance Corporation (FDIC). *Quarterly
  Banking Profile, Second Quarter 2026*. Washington: FDIC,
  25 ago 2026. fdic.gov. Lido diretamente neste round: DIF
  US$ 161,1 bi em 30 jun 2026 (+US$ 3,7 bi no trimestre);
  *reserve ratio* 1,48% (+5 pb no trimestre, +12 pb no ano);
  *assessments* US$ 2,9 bi; juros US$ 1,3 bi; depósitos
  segurados US$ 10,90 tri (Tabela I-C, via maseconomics);
  4.238 instituições; 47 instituições problemáticas.
- Federal Deposit Insurance Corporation (FDIC). *Quarterly
  Banking Profile, Third Quarter 2026*. Washington: FDIC,
  24 nov 2026. fdic.gov. Lido diretamente neste round: DIF
  US$ 163,5 bi em 30 set 2026 (+US$ 2,4 bi no trimestre);
  *reserve ratio* 1,50% (+2 pb no trimestre, +10 pb no ano);
  *assessments* US$ 3,0 bi; juros US$ 1,3 bi; provisão para
  perdas com seguro US$ 933 mi; perdas não realizadas em
  títulos disponíveis para venda US$ 580 mi; despesas
  operacionais US$ 503 mi; depósitos segurados +0,4% no
  trimestre, +2,0% no ano; 39 instituições problemáticas;
  4 falências no trimestre; 4.205 instituições; perdas não
  realizadas em títulos US$ 486 bi (2º tri: US$ 326,7 bi).
- United States Code, 12 U.S.C. § 1824(a)(1) — *Borrowing
  authority*: FDIC autorizada a tomar emprestado do Tesouro
  até US$ 100 bilhões em aberto a qualquer momento, sujeito
  à aprovação do Secretário do Tesouro; aumento temporário
  até US$ 500 bilhões só de 20 mai 2009 a 31 dez 2010.
  Texto lido diretamente neste round (uscode.house.gov;
  fdic.gov, Section 14, *Borrowing Authority*).
- Reuters (2026). "CMN aprova mudanças no estatuto do FGC
  para aprimorar governança e proteção a depositantes",
  22 jan 2026. reuters.com. Aprovação da Res. CMN 5.279/2026
  e prazo máximo de três dias para o início dos pagamentos
  após o recebimento formal das informações dos liquidantes.

## Bibliografia — adições, round 26 (8 dez 2026)

- Conselho Monetário Nacional. Resolução CMN 4.222, de 23 de
  maio de 2013, texto consolidado (versão 19, fgc.org.br).
  Lido diretamente neste round: art. 2º (contribuição
  ordinária 0,01% a.m.); art. 2º-A (contribuição adicional,
  redação da Res. CMN 5.295/2026); art. 2º-B (alocação em
  títulos públicos federais, MATPF, redação da Res. CMN
  5.295/2026, com os factores f', f'' de 0,05 em jul/2026 a
  1,0 em jul/2028); art. 3º (DPGE 0,03%/0,02% a.m.);
  Anexo II (Regulamento), art. 2º, §§ 10, 11 e 12 (limite
  vigente na decretação; cessação da correção contratual a
  partir da decretação; remissão ao art. 9º, §§ 2º, 3º e
  5º), art. 3º (provisionamento na data da decretação),
  arts. 4º e 6º (meta de liquidez 2,5%, banda 2,3%–2,7%;
  meta do Fundo de Resolução ≥1%), art. 7º (redução de
  contribuições só após 12 meses ≥ índice médio e FR na
  meta), art. 9º, §§ 2º, 3º e 5º (DPGE: 3 dias úteis;
  prorrogação; correção até o decreto), art. 10, § 2º e
  art. 10-A.
- Conselho Monetário Nacional. Resolução CMN 5.295, de 23 de
  abril de 2026 (em vigor desde 01/06/2026; revoga a Res.
  CMN 5.238/2025). Contribuição adicional e Ativo de
  Referência. Texto lido diretamente neste round
  (fgc.org.br, PDF da resolução).
- Fundo Garantidor de Créditos (FGC). *Relatório Semestral
  2026* (release de 11 set 2026). fgc.org.br. Lido
  diretamente neste round: PL R$ 125,1 bi e liquidez
  R$ 115,9 bi em 30 jun 2026 (2,02% dos elegíveis; meta
  2,5%; 1,48% no fim de 2025); antecipação de R$ 32 bi em
  março de 2026; superávit de R$ 1,8 bi no semestre;
  contribuições R$ 3,4 bi; resultado financeiro R$ 9,2 bi
  (6,16% no semestre, 90,74% da Selic média); despesas
  operacionais R$ 61 mi; depósitos elegíveis R$ 5,74 tri;
  volume coberto R$ 2,74 tri (47,87%); 641 mi de contas,
  639 mi (99,63%) integralmente cobertas; composição
  (prazo 60,13%, poupança 16,95%, LCI 9,39%, LCA 8%);
  garantias pagas R$ 50,4 bi a ~2,2 mi de beneficiários no
  semestre; liquidação da Simpala CFI (ago/2026) e início
  dos pagamentos em 31 ago 2026; tabela de pagamentos até
  10 set 2026 (total R$ 51,2 bi, 2,5 mi de pessoas).
- Fundo Garantidor de Créditos (FGC). *Relatório Anual 2025*
  (release de 28 abr 2026). fgc.org.br. PL de R$ 123,2 bi
  no fim de 2025; déficit de R$ 17,1 bi no exercício;
  liquidez de R$ 123,4 bi; provisão de R$ 40,6 bi para o
  conglomerado Master; pagamentos iniciados em 17 jan 2026;
  total estimado de garantias R$ 51,7 bi; impacto combinado
  de ~R$ 57,4 bi; ~R$ 49 bi pagos a ~870 mil credores até
  à data do relatório (94,5% do volume); antecipação de
  R$ 32,2 bi recebida em 23–25 mar 2026; PL e liquidez de
  R$ 118,5 bi e R$ 110,9 bi em março de 2026.
- Fundo Garantidor de Créditos (FGC). *Financial Statements
  — August/2026*. fgc.org.br. Patrimônio líquido de
  R$ 129,4 bi em agosto de 2026; superávit acumulado no ano
  de R$ 6,2 bi (valores em milhares de reais, lidos no
  documento).
- Federal Deposit Insurance Corporation (FDIC). *Quarterly
  Banking Profile, Third Quarter 2026*. Washington: FDIC,
  24 nov 2026. fdic.gov (página e comunicado lidos
  diretamente neste round): lucro líquido US$ 84,8 bi;
  ROA 1,28%; depósitos domésticos +US$ 163,3 bi (+0,9%,
  9º trimestre consecutivo de alta); depósitos segurados
  +US$ 35,3 bi (+0,3%) e não segurados +US$ 163,0 bi
  (+1,9%); DIF US$ 163,5 bi; *reserve ratio* 1,50%.
- Pocket Plain (2026). "FDIC Q3 Report: What It Means for
  Savers", nov 2026. pocketplain.com. Leitura do QBP 3º tri
  2026: depósitos segurados ~US$ 10,93 tri (55,25% do
  total); não segurados US$ 8,86 tri (44,75%).
- PolicyRix (2026). "US Bank Deposits: $8.9 Trillion Sit
  Above the…", 02 dez 2026. policyrix.com. Cálculo
  independente a partir dos dados do BankFind da FDIC:
  US$ 10,94 tri segurados e US$ 8,86 tri não segurados em
  30 set 2026 (55,3%); parcela segurada de 58,2% (mar/2023)
  para 55,3% (set/2026).
- Federal Reserve Bank of St. Louis (FRED), série
  QBPBSTLKDPDOFFDPESTIDP (FDIC, QBP). Depósitos segurados
  estimados por escritório doméstico: US$ 10,87 tri em
  30 set 2026; US$ 10,84 tri em 30 jun 2026; US$ 10,95 tri
  em 31 mar 2026. Série distinta da Tabela I-C do QBP —
  registada como tal, não como alternativa ao valor da
  Tabela I-C.
- Federal Deposit Insurance Corporation (FDIC). Press
  release: fecho do United Fidelity Bank, fsb (Evansville,
  Indiana) e aquisição pela First-Citizens Bank & Trust
  Company, 27 nov 2026. fdic.gov (via coberturas
  convergentes: Wikipedia; Propmodo; South Shore Press,
  02 dez 2026; Senate Banking Committee, dez 2026):
  ativos ~US$ 5,9 bi e depósitos ~US$ 5,4 bi em 30 set 2026;
  custo estimado para o DIF de US$ 1,83 bi (31% dos
  ativos); 7ª falência de 2026, a maior desde abril de 2024.
- 567business (2026). "US bank failures hit 7 this year, the
  most since 2017", 02 dez 2026. 567business.com. Sete
  falências em 2026 (oito em 2017); parte da perda do
  United Fidelity provisionada no 3º tri, o restante no
  4º tri (Banking Dive); CET1 de 11% para 4,7% e
  inadimplência de 0,5% para ~71% num trimestre; empréstimos
  multifamiliares ~90% da carteira.
- CCM Advocacia (2026). "Banco liquidado e aplicações acima
  de R$ 250 mil no FGC". ccmadvocacia.com.br. Pagamentos do
  Master desde 19 jan 2026 (~2 meses após o decreto);
  pedidos do Banco Pleno abertos em 23 mar 2026; regras
  mais rígidas desde 01/06/2026 (Res. CMN 5.295/2026).
- Instituto Brasileiro de Executivos de Finanças do Espírito
  Santo — IBEF-ES (2026). "Nota Executiva — Novas regras do
  CMN sobre o uso do FGC na captação de recursos".
  ibefes.org.br. Res. CMN 5.295/2026: Ativo de Referência;
  gatilho anterior (Res. CMN 5.238/2025) de 75% reduzido
  para 60% e majoração da contribuição adicional de 0,01%
  para 0,02%.

## Bibliografia — adições, round 34 (8 dez 2026)

- Federal Deposit Insurance Corporation (FDIC). *Quarterly
  Banking Profile, Third Quarter 2026*. Washington: FDIC,
  24 nov 2026. fdic.gov. **Tabela I-C lida directamente
  neste round** (PDF, p. 31): depósitos segurados estimados
  US$ 10.934.563 mi em 30 set 2026 (+2,05% em 12 meses;
  55,25% do total); *reserve ratio* 1,50% (2º tri 2026:
  1,48%; 3º tri 2025: 1,40%); saldo final do DIF
  US$ 163.545 mi (inicial US$ 161.147 mi). Narrativa
  "Insurance Fund Indicators" (p. 30): 4 falências no 3º
  tri 2026 (duas *community banks*). Tabela II-C (p. 31):
  6 falências em 2026 até 30 set, activos totais
  US$ 1.409 mi.
- Conselho Monetário Nacional. Resolução CMN 5.279, de 22 de
  janeiro de 2026. **Texto autónomo lido directamente neste
  round** (BCB, *Exibe Normativo*, cópia em fgc.org.br):
  art. 1º (alterações ao Estatuto, Anexo I): art. 3º, § 1º
  (sub-rogação); art. 4º, § 1º (operações subsidiadas e
  encargos); art. 10, §§ 3º–5º (restituição/complemento de
  contribuições, Selic, 36 meses, 5 dias úteis; isenção de
  instituições sob intervenção/liquidação); art. 11,
  parágrafo único (compartilhamento FGC–BCB; avaliação de
  sistemas e controles; relatórios consolidados por
  associada); art. 25 (Conselho 5–9 membros, vedações);
  art. 31 (quarentena de 6 meses, multa de 12x); art. 36,
  § 2º (demonstrações auditadas e divulgadas no sítio);
  art. 2º (alterações ao Regulamento, Anexo II): art. 2º,
  §§ 10, 11 e 12; art. 3º e parágrafo único
  (provisionamento na decretação); art. 4º, § 1º (definição
  de liquidez); art. 7º, parágrafo único; art. 10-A;
  art. 4º (vigência na publicação; DOU 23/01/2026).
- Banco Central do Brasil. Resolução BCB 551, de 3 de março
  de 2026; Instrução Normativa BCB 715, de 6 de março de
  2026 (DOU). Compensação de contribuições antecipadas ao
  FGC com recolhimentos compulsórios sobre recursos à vista
  e a prazo. Via Mattos Filho (2026), boletim do 1º tri
  2026, e texto da IN BCB 715 (in.gov.br).
- Fundo Garantidor de Créditos (FGC). *Financial Statements
  — August/2026*. fgc.org.br. **Lido directamente neste
  round** (balancete mensal mais recente publicado; não há
  balancete de set/out/nov 2026 no sítio nesta data): PL
  R$ 129.416.007 mil; ativo total R$ 160.774.591 mil;
  superávit acumulado R$ 99.479.833 mil; reserva
  estatutária R$ 29.936.174 mil; superávit do ano
  R$ 6.167.536 mil; despesas com garantias sub-rogadas
  R$ 11.565.029 mil; recuperações R$ 631.708 mil.
- Fundo Garantidor de Créditos (FGC). Censo mensal de
  depósitos elegíveis, base 08/2026, painel "EAD — Censo
  Mensal". fgc.org.br. **Lido directamente neste round**
  (base mais recente publicada; não há censo de set/out/nov
  2026 no sítio nesta data): elegíveis R$ 5,788 tri;
  cobertos R$ 2,774 tri (~47,9%); contas 640.904.151 (soma
  dos segmentos S1–S5); depósitos a prazo R$ 3.498 tri;
  179 instituições informantes.
- SBT News / G1 (18 nov 2026). Balanço do FGC de 16 nov
  2026: R$ 54,8 bi desembolsados no caso Master (~R$ 50 bi
  após a quebra; R$ 4,3 bi de assistência no 1º sem 2025);
  Banco Master R$ 28,8 bi a ~570,5 mil credores (98,89%);
  Master de Investimento R$ 11,2 bi a ~305 mil (99,30%);
  36,4 mil credores do Master (6%) por receber; R$ 2,4 bi
  ainda por pagar (divergente — ver log do round 34).
  Via Atom Educacional, Melhor Investimento, Midia Cuiabá
  e La Caribe News (2026), que citam o balanço do FGC e o
  G1.
- Times Brasil — Licenciado Exclusivo CNBC (nov 2026).
  "FGC ainda tem R$ 600 milhões a pagar a credores do Banco
  Master e outras instituições". timesbrasil.com.br. Lido
  directamente neste round: pendentes R$ 600 mi a 78,3 mil
  credores (Master, Master de Investimento, Letsbank, Will
  Bank); Will Bank R$ 6,03 bi a 1,687 mi de credores; 4,9 mi
  de clientes com < R$ 1 mil não solicitaram ~R$ 40,2 mi
  (~90% com < R$ 10); primeira leva: 53,3 mil clientes e
  R$ 416,5 mi pendentes; R$ 40,1 bi restituídos a 941,2 mil
  clientes desde janeiro; Pleno R$ 4,6 bi a 139 mil; Simpala
  R$ 514,5 mi a 15,5 mil, pendentes R$ 120,4 mi a 6,5 mil;
  total pendente R$ 923,5 mi; FGC não respondeu até a
  publicação.
- iamonitormews.com.br (nov 2026). "FGC ainda tem R$ 324,7
  milhões a pagar após um ano da liquidação do Banco
  Master". Master R$ 28,8 bi (98,89%); Master de
  Investimento R$ 11,2 bi (99,30%); Pleno R$ 4,6 bi a 139
  mil (96,23%); Will Bank ≤ R$ 1 mi R$ 1,37 bi e > R$ 1 mi
  R$ 5,9 bi; Letsbank R$ 172,4 mi (93,29%); Simpala
  R$ 514,9 mi (81,05%). Nota: o valor de R$ 1,37 bi para o
  Will ≤ R$ 1 mil diverge 10x do registado no round 26
  (R$ 136,8 mi até 10 set 2026) — não usado como facto
  neste documento; provável erro da fonte ou contagem
  diferente.
- Metrópoles / UOL (18 nov 2026). "Com caso Master, Banco
  Central bate recorde de liquidações em 24 anos".
  economia.uol.com.br. 21 liquidações extrajudiciais em
  2026 (maior número desde 2002, 24); 11 ligadas ao Master;
  4 em 2025 (todas do conglomerado Master); média da década
  5/ano; 10 não ligadas ao Master por infrações ligadas ao
  Pix e a regras cambiais; mais recentes MW Pay (29 out),
  Cooperagre e Consórcios Roma (nov); lista mensal das
  liquidações de 2026.
- Mattos Filho (2026). "Boletim de Bancos e Financiamento:
  atualizações do primeiro trimestre de 2026" /
  "Banking and finance newsletter: Brazil Q1 2026 updates".
  mattosfilho.com.br. Res. CMN 5.279/2026 e Res. BCB
  551/2026: avaliação de sistemas e controles das
  associadas; isenção de contribuições sob intervenção/
  liquidação; compensação de antecipações com compulsório.
- Times Brasil — Licenciado Exclusivo CNBC (2026). "BC
  regulamenta regras do CMN para limitar uso do FGC por
  bancos". timesbrasil.com.br. Regulamentação da Res. CMN
  5.295/2026 (Ativo de Referência); a partir de novembro de
  2026, informações mais detalhadas às associadas sobre
  investidores e aplicações cobertas.

## Bibliografia — adições, round 44 (8 dez 2026)

- Banco Central do Brasil. Nota: "Banco Central decreta
  Liquidação Extrajudicial de Sociedade de Crédito ao
  Microempreendedor e à Empresa de Pequeno Porte Ltda (SCMEPP)
  e de Sociedade de Crédito Direto (SCD)", 4 dez 2026.
  bcb.gov.br/detalhenoticia/21344/nota. Texto lido
  directamente neste round: liquidação das duas entidades do
  conglomerado prudencial BMP em 4 dez 2026 (Atos do
  Presidente nº 1.395 e 1.396/2026); segmento S5; 0,012% do
  activo total do SFN; "As entidades liquidadas não possuem
  captações por intermédio de instrumentos cobertos pelo
  Fundo Garantidor de Créditos (FGC)"; violações graves,
  reiteradas e persistentes de deveres legais e
  regulamentares; bens dos controladores e ex-administradores
  indisponíveis.
- PSNA (2026). "BMP liquidation: what changes for fintechs,
  FIDCs and…" psna.com.br, 4 dez 2026. No mesmo dia o BC
  liquidou também a Conta Pronta Instituição de Pagamento;
  total de 2026: 24 liquidações; BMP como infra-estrutura de
  *banking as a service* por trás de contas digitais, Pix,
  cartões e crédito de cerca de 800 empresas (Folha de
  S.Paulo); PF indiciou sete sócios e administradores em
  3 dez 2026 (Operação Cliente Fantasma) por gestão
  fraudulenta, lavagem de dinheiro, sonegação de informações
  ao BC e embaraço à investigação; liquidante José Eduardo
  Victória.
- JusConsulta (17 nov 2026). "Banco Master: R$ 50 bilhões em
  dívidas ainda não foram pagas". jusconsulta.com.br. Texto
  lido directamente neste round: BC registava em jun/2025
  passivo total de R$ 91,2 bi no conglomerado Master e
  instituições vinculadas, dos quais R$ 82,4 bi em dívidas e
  compromissos com credores; FGC estimou inicialmente
  R$ 40,6 bi para ~800 mil credores (Master, Master de
  Investimento, Letsbank); até jul/2026 pagou ~R$ 40,03 bi a
  722 mil investidores (~93% dos beneficiários previstos
  dentro do teto); ~R$ 50 bi em dívidas seguem sem
  ressarcimento (estimativa da matéria); credores acima do
  teto (fundos, empresas, RPPS) dependem da liquidação;
  risco fiscal para os RPPS; debate sobre quem paga a conta
  do FGC (Alexandre Chaia, Insper; Roberto Troster).
- iamonitormews.com.br (16 nov 2026). "FGC ainda tem
  R$ 324,7 milhões a pagar após um ano da liquidação do Banco
  Master". Texto lido directamente neste round: Master
  R$ 28,8 bi (98,89%); Master de Investimento R$ 11,2 bi
  (99,30%); Pleno R$ 4,6 bi (96,23%); Will Bank: credores
  com valores acima de R$ 1 milhão somam R$ 5,9 bi,
  clientes com valores de até R$ 1 milhão receberam
  R$ 1,37 bi; Letsbank R$ 172,4 mi (93,29%); Simpala
  R$ 514,9 mi (81,05%). Nota: artigo com curadoria de IA
  ("IA MonitorNews"); a repartição por faixa do Will Bank
  (R$ 1,37 bi + R$ 5,9 bi = R$ 7,27 bi) excede o total pago
  ao Will Bank (R$ 6,03 bi) e não é usada como facto.
- Fundo Garantidor de Créditos (FGC). Página "Publications
  and statistics", verificada ao vivo em 8 dez 2026
  (17h39 -03): balanço mensal mais recente continua a ser
  agosto/2026 ("202608-demonstracoes-financeiras_eng"); não
  há balanço de set/out/nov 2026; censo mensal mais recente
  continua a ser a base 08/2026 (elegíveis R$ 5,788 bi;
  cobertos R$ 2,774 bi; 179 instituições informantes).
- Federal Deposit Insurance Corporation (FDIC). Press
  release PR-94-2026, 27 nov 2026: United Fidelity Bank,
  fsb (Evansville, Indiana) fechado pelo OCC; First-Citizens
  Bank & Trust assume substancialmente todos os depósitos e
  compra substancialmente todos os activos; activos
  ~US$ 5,9 bi e depósitos ~US$ 5,4 bi em 30 set 2026; custo
  estimado para o DIF de US$ 1,83 bi (~31% dos activos);
  22 agências; 7ª falência de 2026; maior desde abril de
  2024. Já documentado no doc 12 (rounds 26/29); registado
  aqui apenas como confirmação da fonte primária.

## Bibliografia — adições, round 55 (9 dez 2026)

- Fundo Garantidor de Créditos (FGC). Nota à imprensa, 4 dez
  2026 (via g1). Texto lido directamente neste round
  (frontebrasil.com.br, reprodução da nota): a 2 dez 2026 o
  Conselho de Administração tomou conhecimento de notícias
  sobre conversas entre Daniel Vorcaro e o diretor-presidente
  Daniel Lima; determinou investigação interna sob supervisão
  de profissionais externos independentes e com apoio de
  assessores especializados; recomendou o afastamento de Lima
  até à conclusão da investigação; Lima aceitou; o conselheiro
  Genaro Dueire Lins exerce interinamente as funções de
  diretor-presidente. Medida "preventiva", sem prazo anunciado.
- Revista *piauí* (Consuelo Dieguez), reportagem de 2 dez 2026
  (via g1, Investidor10, Brasil Confidencial, Mercado&Consumo).
  A partir de mensagens recuperadas pela Polícia Federal no
  telemóvel de Daniel Vorcaro: 452 mensagens de WhatsApp, 52
  chamadas telefónicas (39 atendidas) e cerca de dez encontros
  privados entre Daniel Lima (FGC) e Daniel Vorcaro (Master)
  entre 2023 e novembro de 2025; alegada orientação sobre
  questões estratégicas e operações de assistência financeira,
  sugestões de comunicação pública, contactos para aquisição de
  activos e nomes para o conselho do banco; partilha de
  informação interna (informe da XP sobre o risco de crédito
  do Master; nota confidencial sobre emenda parlamentar).
  Lima no FGC desde 2019, mandato 2025–2028; também conselheiro
  da Anbima e da IADI. Posição de Lima: a interlocução com
  dirigentes de instituições em dificuldades faz parte da
  actuação do FGC; após o afastamento, afirmou que a sua gestão
  foi pautada pelo compromisso com a instituição, os associados
  e a estabilidade do sistema.
- Brasil Confidencial (dez 2026). "FGC afasta presidente Daniel
  Lima após revelação de diálogos com Daniel Vorcaro".
  Contexto: prisão de Augusto Lima, ex-director-geral do Master,
  pela PF a 28 nov 2026; indiciamento de 14 pessoas a 30 nov
  2026 (Vorcaro, Henrique Vorcaro, Fabiano Zettel) por suspeita
  de participação na estrutura clandestina "A Turma", no âmbito
  da Operação Compliance Zero.
- Federal Deposit Insurance Corporation (FDIC). *BankFind
  Suite: failures* — conjunto de dados de falências,
  `api.fdic.gov/banks/failures`, **consultado directamente
  neste round (09/12/2026; índice criado em 07/12/2026)**:
  7 falências em 2026; custos estimados para o DIF com data de
  referência 30 set 2026 — Metropolitan Capital B&T US$ 18,598
  mil (activos US$ 261,185 mil; depósitos US$ 212,152 mil);
  Community Bank and Trust – West Georgia US$ 97,284 mil
  (US$ 305,716 mil; US$ 296,420 mil); Kentland FS&LA US$ 1,194
  mil (US$ 3,808 mil; US$ 3,656 mil); Small Business Bank
  US$ 5,671 mil (US$ 72,947 mil; US$ 68,773 mil); Tioga-Franklin
  Savings Bank US$ 5,445 mil (US$ 68,444 mil; US$ 66,571 mil);
  Nano Banc US$ 114,106 mil (US$ 736,172 mil; US$ 685,846 mil);
  United Fidelity Bank FSB: activos US$ 5,915,451 mil,
  depósitos US$ 5,369,687 mil, custo **nulo** no registo (a
  estimativa de US$ 1,83 bi existe apenas no PR-94-2026).
  Total das seis com estimativa: US$ 242,298 mil.
- Federal Deposit Insurance Corporation (FDIC). Página
  "Failed Bank List" (`fdic.gov/resources/resolutions/
  bank-failures/failed-bank-list`), lida neste round: última
  actualização 21 ago 2026; não lista Nano Banc (25 set 2026)
  nem United Fidelity (27 nov 2026) — a página está
  desactualizada; o conjunto de dados da API é a fonte que
  governa.
- Fundo Garantidor de Créditos (FGC). Página "Publications and
  statistics", **verificada ao vivo em 9 dez 2026
  (04h37–04h38 -03)**: balanço mensal mais recente continua a
  ser agosto/2026 ("202608-demonstracoes-financeiras_eng");
  não há balanço de set/out/nov 2026; censo mensal mais recente
  continua a ser a base 08/2026 (elegíveis R$ 5,788 bi;
  cobertos R$ 2,774 bi; 179 instituições informantes); o
  selector do painel "EAD — Censo Mensal" lista apenas
  01/2026–08/2026. Terceira confirmação consecutiva do atraso
  de publicação (rounds 34, 44, 55).
- Fundo Garantidor de Créditos (FGC). *Guia de uso do Censo de
  Depósitos*. fgc.org.br. Lido neste round: as associadas
  apuram a posição do último dia útil de cada mês e enviam-na
  ao FGC até ao décimo dia útil do mês seguinte; saldo coberto
  = soma das faixas até R$ 250 mil + R$ 250 mil × clientes das
  faixas acima; mudança da classificação de titularidade a
  partir de 1º de novembro de 2026.
- BrandComparisons (8 dez 2026). "Irvine's Nano Banc left the
  FDIC a $114 million loss when it failed" (leitura secundária
  do conjunto de dados da FDIC, **confirmada neste round
  directamente na API da FDIC**): seis falências de 2026 com
  estimativa de custo, total US$ 242 milhões; United Fidelity
  sem estimativa no registo. Usada apenas como pista para a
  verificação primária.

## Bibliografia — adições, round 65 (9 dez 2026)

- Fundo Garantidor de Créditos (FGC). *Relatório Semestral
  2026* — release de 11 set 2026, **lido directamente neste
  round** (fgc.org.br). Tabela "PAGAMENTO DE GARANTIA —
  actualizações sobre os processos em andamento", posição até
  10/9/2026: Conglomerado Master R$ 40,2 bi (98,82%, 722 mil
  pessoas, 94,20%); Will Bank até R$ 1 mil R$ 136,8 mi
  (76,91%, 1,3 milhão, 21,24%); Will Bank acima de R$ 1 mil
  R$ 5,9 bi (96,51%, 284 mil, 91,00%); Banco Pleno R$ 4,6 bi
  (95,48%, 138 mil, 90,53%); Simpala CFI R$ 338,6 mi (53,29%,
  9,7 mil, 44,61%); total R$ 51,2 bi, 2,5 milhões de pessoas.
  A tabela é a fonte primária que fecha a repartição por faixa
  do Will Bank (soma R$ 6,0368 bi ≈ R$ 6,03 bi). O release
  regista ainda: PL R$ 125,1 bi e liquidez R$ 115,9 bi em
  30 jun 2026 (2,02% dos elegíveis; meta CMN 2,5%); R$ 50,4 bi
  pagos no 1º semestre a ~2,2 milhões de beneficiários;
  antecipação de contribuições de R$ 32 bi (60 contribuições,
  decisão de fev, implementação em mar/2026); superávit de
  R$ 1,8 bi no semestre; resultado financeiro R$ 9,2 bi
  (rentabilidade 6,16% no semestre, 90,74% da Selic média);
  contribuições R$ 3,4 bi; despesas operacionais R$ 61 mi.
- Fundo Garantidor de Créditos (FGC). Página "Publications and
  statistics", **verificada ao vivo em 9 dez 2026
  (14h37–14h41 -03)** (tarefa do navegador
  `browser-task:55f036d8-d0ab-5017-8518-dd9a48632eb1`): balanço
  mensal mais recente continua a ser agosto/2026
  ("202608-demonstracoes-financeiras_eng", publicado no sítio
  a 27 out 2026, 15h48); não há balanço de set/out/nov 2026
  (buscas por "202609", "202610" e "202611" devolvem só
  manuais do FGC302); censo mensal continua na base 08/2026
  (elegíveis R$ 5,788 bi; cobertos R$ 2,774 bi; 179
  instituições); selector do painel lista apenas 01/2026–
  08/2026. **Quarta confirmação consecutiva** do atraso de
  publicação (rounds 34, 44, 55, 65); atraso agora de três
  meses e meio. Novos documentos no sítio sem número novo
  lido: "04/12/2026 Nota enviada às associadas do FGC"
  (202 KB, publicada 8 dez 2026, 15h19 — mesmo conteúdo da
  nota à imprensa de 4 dez) e, a 7 dez 2026, 14h22, documentos
  de indemnizações ("Indenizações Pagas e Recuperadas - P (2)",
  "Liquidações - Regime Especial - P (1) (1)", "Intervalo de
  Pagamento - P (1) (1)", "Clientes Indenizados - Quantidade
  Paga - P (1) (1)") — valores não lidos (pré-visualização
  indisponível), registados como item em aberto.
- Federal Deposit Insurance Corporation (FDIC). *BankFind
  Suite: failures*, `api.fdic.gov/banks/failures`, **consultado
  directamente neste round (09/12/2026, ~14h40 -03; índice
  criado em 07/12/2026)**: sem alteração face ao round 55 —
  7 falências em 2026; custos com data de referência
  30 set 2026 (Metropolitan US$ 18,598 mil; Community Bank and
  Trust US$ 97,284 mil; Kentland US$ 1,194 mil; Small Business
  Bank US$ 5,671 mil; Tioga-Franklin US$ 5,445 mil; Nano Banc
  US$ 114,106 mil; total US$ 242,298 mil); United Fidelity
  Bank FSB (activos US$ 5,915,451 mil; depósitos
  US$ 5,369,687 mil) continua com custo **nulo** no registo.
  Nenhuma falência em dezembro de 2026 até 09/12/2026.
- Banco Central do Brasil. Nota, 4 dez 2026 (Atos do Presidente
  nº 1.395 e 1.396/2026; via busca e cobertura secundária
  convergente — PSNA, Matriz de Risco, Fronteira Econômica):
  liquidação extrajudicial da BMP SCMEPP e da BMP SCD e da
  Conta Pronta Instituição de Pagamento; total de 2026 sobe
  para **24 liquidações** (21 em novembro, maior número desde
  2002); as três instituições **não tinham captações por
  instrumentos cobertos pelo FGC**; BMP segmento S5, ~0,012%
  dos activos do SFN, infra-estrutura de *banking as a
  service* para ~800 empresas; Conta Pronta <0,00015% dos
  activos; liquidante José Eduardo Victória; termo legal
  5 out 2026; PF indiciou sete sócios e administradores a
  3 dez 2026 (Operação Cliente Fantasma) — indiciamento não é
  condenação. Nenhuma liquidação nova entre 5 e 9 dez 2026.
- Metrópoles (via metroa.com.br), "Um ano depois, fraude do
  Banco Master deixou prejuízo de R$ 76 bilhões", publicado
  18 nov 2026, **actualizado 04/12/2026** (lido directamente
  neste round). Âncoras usadas como imprensa, não oficiais:
  FGC desembolsou R$ 54,8 bi no caso Master (~R$ 50 bi após a
  quebra; R$ 4,3 bi de assistência no 1º semestre de 2025);
  só no Banco Master, R$ 28,8 bi a ~570,5 mil credores; mais
  de 1 milhão de credores no grupo; 11 das 21 liquidações de
  2026 ligadas a Vorcaro ou ao seu círculo; BRB provisiona
  R$ 8,8 bi para carteiras do Master; regimes de previdência
  perderam mais de R$ 4 bi (Rioprevidência ~R$ 1 bi); Cedae
  ~R$ 2,2 bi; Master "no papel" com mais de R$ 90 bi em
  activos e apenas R$ 4 mi em caixa ao encerrar; Paulo Sérgio
  Neves de Souza (ex-director de Fiscalização do BC) e Belline
  Santana (ex-chefe do Departamento de Supervisão Bancária)
  afastados em meio a investigações. O prejuízo total de
  ~R$ 76 bi continua a ser uma estimativa de imprensa, não um
  total oficial.
- iamonitormews (16 nov 2026). "Os pagamentos aos credores com
  valores acima de R$ 1 milhão somam R$ 5,9 bilhões, enquanto
  os clientes com valores de até R$ 1 milhão receberam
  R$ 1,37 bilhão" — **rejeitado neste round**: a soma
  (R$ 7,27 bi) é impossível contra o total pago ao Will Bank
  (R$ 6,03 bi) e contra a tabela do próprio FGC
  (R$ 136,8 mi + R$ 5,9 bi); conteúdo com curadoria de IA,
  peso limitado. Registado apenas como a fonte do erro
  corrigido.

## Bibliografia — adições, round 75 (9 dez 2026)

- Fundo Garantidor de Créditos (FGC). Página "Publications and
  statistics", **verificada ao vivo em 9 dez 2026, 23h37–23h43
  -03** (fgc.org.br): balanço mensal mais recente continua
  agosto/2026 (ficheiro "202608-demonstracoes-financeiras_eng",
  publicado no sítio a 27 out 2026, 15h48); censo mensal
  continua na base 08/2026 (elegíveis R$ 5,788 bi; cobertos
  R$ 2,774 bi; 179 instituições); nenhum documento novo em 9
  dez 2026; documentos de indemnizações de 7 dez 2026, 14h22,
  confirmados na busca do sítio, pré-visualização indisponível
  (padrão de versões mensais identificado; valor de trecho
  61.108.595 sem atribuição de coluna, não usado). Quinta
  confirmação consecutiva do atraso de publicação (rondas 34,
  44, 55, 65, 75). Ressalva: a busca do sítio ordena por
  relevância e não oferece ordenação por data.
- UOL Economia. "Liquidação da BMP trava operações de fundos e
  põe pagamentos em risco", 7 de dezembro de 2026 (excertos da
  busca; a leitura directa falhou com
  `destination_unavailable`): levantamento com documentos
  enviados à CVM entre 4 e 7 de dezembro — ao menos 54 fundos
  ou classes de fundos manifestaram-se; nove carteiras
  informaram R$ 1,26 bilhão em créditos endossados pela BMP em
  30 de novembro (já descontadas as provisões); BMP em ao
  menos 105 operações de securitização, R$ 8,1 bilhões em saldo
  devedor (Vitrify); Solfácil R$ 805,4 milhões; TKO I
  R$ 162,9 milhões; quatro securitizadoras com factos
  relevantes até às 9h de 7 dez (Vert, Canal, Leverage;
  Riza a apurar); voto dos cotistas do JP MM até 22 dez,
  apuração a 23 dez.
- UOL Economia. "Riza avalia impacto da liquidação do Banco BMP
  em operações securitizadas", 7 de dezembro de 2026 (excertos
  da busca): BMP cedente de CCBs de 157 FIDCs; fluxo de
  pagamentos de securitizações passava pela infra-estrutura da
  BMP; clientes sem protecção do FGC; Operação Cliente
  Fantasma: mais de R$ 1 bilhão em depósitos em espécie entre
  2021 e 2024.
- The Startup Journal. "BMP, liquidada por el Banco Central de
  Brasil, figura en títulos de deuda por US$1.424M", 8 de
  dezembro de 2026 (excertos da busca): a mesma pesquisa
  Vitrify — 105 operações, ~US$ 1.424 milhões; 80 CRI
  (~US$ 1.160 milhões), 22 CRA (~US$ 228 milhões), 3
  debêntures (~US$ 35 milhões); 63 operações (~US$ 527
  milhões) com contas vinculadas/escrow ou BMP como banco
  depositário; 33 (~US$ 756 milhões) como bancarizadora; 9
  (~US$ 147 milhões) como cedente/agente/credora; Solfácil
  seis CRI de ~US$ 422 milhões; Vitrify revistou 15.138
  documentos de 18 securitizadoras; total é um piso e saldo
  devedor não equivale ao depositado na BMP; CRI e CRA sem
  garantia do FGC.
- Finsiders Brasil. "Caso BMP acende alerta sobre riscos para
  empresas que usam o BaaS", ~8 de dezembro de 2026 (excertos
  da busca): dados do BC apontam 450 tomadores de BaaS (280
  SCD, 170 SCMEPP); nenhuma das duas licenças pode captar
  recursos do público, pelo que ficam fora do FGC; prazo de
  adaptação dos contratos antigos termina a 31 de dezembro de
  2026.
- Federal Deposit Insurance Corporation (FDIC). *BankFind
  Suite: failures*, API consultada directamente em 9 dez 2026,
  ~23h40 -03: 7 falências em 2026, nenhuma em dezembro; custos
  com referência a 30 set 2026 (seis falências, total
  US$ 242,3 mi); United Fidelity Bank FSB sem custo no registo
  (activos US$ 5.915,5 mi; depósitos US$ 5.369,7 mi); índice da
  API criado em 07/12/2026.
- Times Brasil | CNBC. "FGC ainda tem R$ 600 milhões a pagar a
  credores do Banco Master e outras instituições", ~19 nov 2026,
  **relido directamente neste round**: o detalhamento (Simpala
  R$ 514,5 mi a 15,5 mil; R$ 923,5 mi pendentes; 53,3 mil
  clientes da primeira leva; R$ 416,5 mi; 4,9 milhões de
  clientes do Will Bank sem resgatar R$ 40,2 mi) já constava do
  doc 12 desde a ronda 34 — re-verificação, não facto novo.
