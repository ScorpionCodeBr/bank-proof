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
2. **O usuário natural da prova.** O fundo precisa saber,
   diariamente, quanto deve a cada depositante de cada instituição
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
R$ 5,788 bi; cobertos R$ 2,774 bi; 179 instituições) — não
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
27 out 2026) e censo base **08/2026** (elegíveis R$ 5,788 bi;
cobertos R$ 2,774 bi; 179 instituições); o selector do painel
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
R$ 5,788 bi; cobertos R$ 2,774 bi; 179 instituições); o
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
**Actualização dezembro de 2026 — sexta confirmação
consecutiva (round 85; verificação ao vivo da página de
publicações do FGC em 10/12/2026, 12h38–12h47 UTC):**
balancete e censo **continuam parados em agosto/2026** —
ficheiro "202608-demonstracoes-financeiras_eng" (publicado no
sítio a 27 out 2026, 15h48; activo total R$ 160.774.591 mil,
património líquido R$ 129.416.007 mil) e censo base
**08/2026** (elegíveis R$ 5,788 bi; cobertos R$ 2,774 bi;
179 instituições); o selector do painel lista apenas
01/2026–08/2026. As buscas por "202609", "202610" e "202611"
no sítio devolvem só manuais e trechos de manuais, sem
ficheiros de demonstrações desses meses. Nenhum documento
publicado em 9 ou 10 de dezembro de 2026 foi encontrado
(busca ampla por "fgc": 693 resultados; item mais recente na
1ª página o manual FGC 303 V1.16, de 02/12/2026, 10h47).
Os documentos de indemnizações de 7 dez 2026, 14h22,
continuam sem pré-visualização (Versão 1.0 em todos);
trechos novos da busca mostram a linha "Total Geral"
completa (61.108.595 | 2.142.114 | 1.040.570 | 2.108.546 |
1.019.232 | 13.140.410 | 12.121.178 | 25.261.588) e, em
"Clientes Indenizados — Quantidade Paga", "Soma Total
16.122.286 3.190 4.118 3.194" e "Quantidade Paga 2.142.114"
— mas o cabeçalho da coluna do 61.108.595 continua sem
aparecer no trecho, pelo que o valor **não pode ser
atribuído a uma coluna e não é usado como facto**. O atraso
continua de três meses e meio.
**Actualização dezembro de 2026 — sétima confirmação
consecutiva (round 95; verificação ao vivo da página de
publicações do FGC em 10/12/2026, 22h38–22h51 UTC):**
balancete e censo **continuam parados em agosto/2026** —
ficheiro "202608-demonstracoes-financeiras_eng" (publicado
no sítio a 27 out 2026, 15h48; activo total R$ 160.774.591
mil, património líquido R$ 129.416.007 mil) e censo base
**08/2026** (elegíveis R$ 5,788 bi; cobertos R$ 2,774 bi;
179 instituições); o selector do painel lista apenas
01/2026–08/2026 e o gráfico vai só até agosto/2026.
Setembro/2026 **não existe**: a URL directa do ficheiro
"202609-demonstracoes-financeiras_eng" devolve 404, e as
buscas no sítio por "202609", "202610" e "202611" devolvem
só os manuais FGC302/FGC303. Nenhum documento publicado em
9 ou 10 de dezembro de 2026 foi encontrado (buscas exactas
"10.12.2026" e "09.12.2026" com zero resultados). O painel
do censo foi conferido três vezes nesta sessão. O documento
"Indenizações Pagas e Recuperadas" de 7 dez 2026 foi **lido
directamente nesta ronda** (ver §12.6) — os outros três
documentos de indemnizações continuam por ler. O atraso
continua de três meses e meio.
**Correcção de unidade (round 95):** os blocos de
confirmação escreviam "elegíveis R$ 5,788 tri; cobertos
R$ 2,774 tri" — errado por um factor de 1.000; corrigido
para "bi" em cinco ocorrências neste documento.

Estado registado no §12.9. Sem publicação nova do FGC, este parágrafo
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
**Reverificado via API em 10/12/2026, ~09h40 -03 (round 85):
sem alteração** — as sete falências, os mesmos custos, a
mesma data de referência (30 set 2026); o custo do United
Fidelity continua *null* no registo e o índice da API é o
criado em 07/12/2026; nenhuma falência em dezembro de 2026
até 10/12/2026.
**Reverificado via API em 10/12/2026, ~19h40 -03 (round 95):
sem alteração** — as sete falências, os mesmos custos, a
mesma data de referência (30 set 2026); o custo do United
Fidelity continua *null* no registo e o índice da API é o
criado em 07/12/2026; nenhuma falência em dezembro de 2026
até 10/12/2026.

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

### 12.4.5 Atualização (round 165, 13 dez 2026) — IADI 2026 e os Princípios Centrais revisados de 2025

Fonte nova nos docs: IADI, *Deposit Insurance in 2026 —
Global Trends Report* (março de 2026; Annual Survey 2025,
114 seguradores, dados geralmente de dez/2024; tendências
na subamostra VIDA de 93). O relatório adverte que a maior
cobertura geográfica e revisões de dados explicam desvios
face a edições anteriores — os números abaixo **não** são
diretamente comparáveis, ponto a ponto, com o §12.4.3
(IADI 2025):

- **Mandatos:** *paybox* puro caiu de 29% (2013) para 14%
  (2024), o menor já registado; *paybox plus* é metade dos
  seguradores; *loss/risk minimiser* somam um terço. Na
  América Latina e Caribe, *paybox plus* é 50% e *loss
  minimiser* 27%; na América do Norte não há *paybox* e
  *risk minimiser* é 75% (média global 17%). O FGC
  (*paybox plus*, §12.7) está no mandato modal da sua
  região; a FDIC está no mandato dominante da dela.
- **Resolução:** seguradores envolvidos em resolução
  subiram de 67% (2013) para 82% (2024); 37% identificam-se
  como autoridade de resolução (25% em 2013).
- **Reembolso:** quem **começa** a reembolsar em até sete
  dias mais que duplicou, de 33% (2013) para 70% (2024);
  37% começam em até três dias. **Acesso aos registos dos
  depositantes antes da resolução** acelera o início:
  72% começam em até sete dias, contra 64% de quem só
  acede depois da insolvência. O relatório recomenda
  acesso aos registos "at all times".
- **Cobertura:** em média, pouco mais de 40% do valor dos
  depósitos elegíveis (média simples das jurisdições);
  na agregação global, 54% dos depósitos elegíveis estão
  totalmente protegidos e 96% dos depositantes estão
  totalmente cobertos; os níveis convergem para cerca de
  três vezes o PIB per capita.
- **Financiamento:** fundos *ex ante* somam US$ 404
  bilhões (2024), 2,5% dos depósitos segurados no agregado
  global; prémios diferenciados por risco subiram de 43%
  (2013) para 62% (2024); *backstop* público (governo e/ou
  banco central) existe em 72% (63% em 2013).

**Princípios Centrais revisados (2025)**, conforme o
discurso de Eva Hüpkes, secretária-geral da IADI, no 17th
IFSB Summit (iadi.org, fev/2026, lido diretamente): 18
princípios, distinguindo os do segurador (2–10) dos do
sistema de segurança financeira (11–18); novo Princípio 4
(gestão de continuidade de negócios, incluindo incidentes
cibernéticos); Princípio 11 reforçado (preparação e
simulações de crise); Princípio 14 reforçado (continuidade
de acesso aos depósitos, não só liquidação e pagamento);
**Princípio 15: a maioria dos depositantes segurados
reembolsada em até sete dias úteis** do acionamento, com
plano credível exigido de quem não cumpre e critério
adicional aspiracional de três dias; Princípio 16 (uso do
fundo em resolução: envolvimento precoce do segurador,
contribuição líquida não superior ao custo de liquidação
e pagamento, auditoria independente *ex post*). A revisão
foi motivada pela turbulência de março de 2023 e pela
velocidade da fuga digital de depósitos.

**Leitura para o BankProof (não é fato):** o gargalo que a
IADI mede — acesso prévio aos registos dos depositantes
(72% vs. 64% em sete dias) — é exatamente o objeto que um
compromisso contínuo e verificável de passivos tornaria
pré-posicionado: a lista de credores deixaria de ser
reconstruída após o decreto e passaria a existir, com
total comprometido, antes dele. E o Princípio 15 fixa a
régua externa: sete dias úteis para a maioria, três como
aspiração — contra a qual o prazo brasileiro de até três
dias úteis **após os dados finais do liquidante** (§12.5)
mede outra coisa: o relógio brasileiro começa quando a
lista chega, o da IADI quando o reembolso é acionado.

### 12.4.6 Atualização (round 175, 13 dez 2026) — o terceiro modelo de financiamento: FSCS *ex post* e o teto de levy da PRA

Nem o FGC nem a FDIC esgotam o desenho possível. A
Prudential Regulation Authority (PRA, Reino Unido) publicou
em 8 dez 2026 a consulta **CP18/26** (*Depositor Protection
and further FSCS related policy changes*, bankofengland.co.uk,
lida diretamente), sobre o Financial Services Compensation
Scheme (FSCS), o esquema britânico de garantia de depósitos
(limite de £120.000 desde 2025, conforme a própria CP).
O contraste de financiamento é o ponto:

- **Ex post, "pay as you go":** o FSCS só levanta levy da
  indústria para custos já incorridos ou razoavelmente
  previsíveis, rateado pela proporção de depósitos cobertos
  de cada instituição — não há fundo *ex ante* acumulado
  como o patrimônio do FGC (§12.4.1) ou o DIF (§12.4.2).
  A CP não muda esse princípio: "the costs of firm failures
  are only levied on industry when needed".
- **O teto anual de levy dobraria, de £1,5 bilhão para
  £3 bilhões** (compensação, custos de gestão do DGS e
  pagamentos de recapitalização). O teto vigente data de
  abril de 2013; os depósitos protegidos reportados quase
  dobraram desde então, de £976 bilhões para £1.896 bilhões
  — o ajuste proporcional daria £2,91 bilhões, arredondado
  para £3 bilhões. Os custos anuais de compensação do DGS
  têm média de £5 milhões nos últimos cinco anos: o teto é
  folga para uma falência material ou recapitalização, não
  cobrança imediata, e visa reduzir a chance de o FSCS ter
  de tomar empréstimo (comercial ou do governo) cujo custo
  recairia depois sobre os pagadores de levy.
- **Adiamento de levy mais flexível:** de até seis meses
  para até um ano, prorrogável por períodos de até um ano,
  com juros de 2% ao ano acima da Bank Rate; o valor
  adiado mais juros pode ficar a crédito da classe de
  financiamento (excluídos os que adiaram) ou ser devolvido
  a quem cobriu o déficit. Objetivo declarado: que
  problemas de acessibilidade de poucas firmas não limitem
  o levy levantável da classe inteira.
- **Escopo:** proteção estendida a depósitos de *credit
  unions* (revertendo exclusão de 2015 oriunda da diretiva
  europeia) e de autoridades públicas que não sejam
  pequenas autoridades locais; saldos temporariamente altos
  (THB) para instituições de caridade registadas, limitados
  a doações ou legados únicos de pelo menos £120.000.
- **Calendário:** respostas até 8 mar 2027; regras finais
  esperadas no 1º semestre de 2027; aplicação proposta a
  partir de 1 jul 2027, data em que as instituições teriam
  de atualizar os ficheiros *single customer view* (SCV).

**Status das propostas da FDIC (verificação de 10 dez
2026, BankRegWire, fonte nova nos docs):** as três
propostas de 30 jun 2026 — incluindo a de *assessments* e
do *resolution readiness adjustment* (RIN 3064-AG27,
§12.4.2) — fecharam para comentários (31 ago; a de
divulgação, 5 out) e seguem em análise da equipe, sem
regra final até 10 dez; a reunião do conselho de 10 dez
não as tratou. Em 20 nov 2026 o conselho manteve o
*designated reserve ratio* em 2% para 2027 (91 FR 75323,
citado pela fonte; texto primário não lido nesta ronda).
Uma proposta de novembro para modernizar a determinação de
seguro de depósitos em bancos grandes (Part 370, RIN
3064-AG35, 91 FR 69642) teve comentários prorrogados até
3 fev 2027 (91 FR 77014, citados pela fonte).

**Leitura para o BankProof (não é fato):** os três modelos
respondem de forma diferente à mesma pergunta — quem tem o
dinheiro, e a lista, no dia da falência. FGC e FDIC
pré-financiam (*ex ante*) e mesmo assim o gargalo brasileiro
foi a lista de credores (§12.5.2); o FSCS não pré-financia
e aposta que o levy *ex post* — agora com teto dobrado e
adiamentos precificados a Bank Rate + 2% — chega a tempo,
apoiado no SCV que cada instituição mantém. Nos três, o
ficheiro de depositantes pré-posicionado (SCV britânico,
registos da IADI no §12.4.5, lista do liquidante no Brasil)
é a peça que decide a velocidade; um compromisso contínuo
de passivos é, nessa leitura, um SCV com total
criptograficamente comprometido antes do decreto, em vez
de um ficheiro reconstruído depois dele.

### 12.4.7 Atualização (round 185, 13 dez 2026) — FDIC, regra final do GENIUS Act: depósito tokenizado segurado, reserva de stablecoin sem *pass-through*

Em 10 dez 2026 o conselho da FDIC aprovou a regra final que
implementa o GENIUS Act (Guiding and Establishing National
Innovation for U.S. Stablecoins Act) para as instituições
supervisionadas pela FDIC, com vigência em 18 jan 2027,
coincidindo com a vigência da lei (FDIC, press release de
10 dez 2026, lido diretamente). A regra cria o quadro para
emissão de *payment stablecoins* por subsidiárias
(procedimentos de candidatura, requisitos prudenciais sobre
atividades, ativos de reserva e resgate, capital e gestão de
risco, e requisitos de custódia) e decide duas questões de
seguro de depósitos:

1. **Sem *pass-through* para detentores de stablecoin.** Os
   depósitos mantidos em instituições seguradas como reservas
   de stablecoins não são segurados aos detentores em regime
   de *pass-through* (press release da FDIC). Sullivan &
   Cromwell (memo de dez/2026, lido diretamente) precisa: a
   regra vale para reservas de qualquer stablecoin, seja ou
   não *payment stablecoin* na definição da lei; as reservas
   ficam sujeitas ao limite-padrão (US$ 250.000 por
   depositante, por banco segurado, por categoria de
   titularidade) e agregam-se aos demais depósitos
   corporativos do emissor naquele banco — ou seja, um único
   limite por emissor/banco, não um limite por detentor.
2. **Depósito tokenizado é depósito.** A regra confirma que
   depósitos tokenizados que satisfaçam a definição legal de
   "deposit" são tratados como os demais depósitos nas regras
   de seguro da FDIC (press release). Sullivan & Cromwell
   regista o princípio de neutralidade tecnológica expresso
   na regra: a tecnologia ou o tipo de registo usado para
   registar passivos de depósito não afeta se esses passivos
   são depósitos; abrange desenhos *account-based* (passivo
   registado em conta com DLT) e *instrument-based* (token
   digitalmente nativo sem conta correspondente), e a FDIC
   sinalizou clarificações futuras (outros requisitos de
   registo, *pass-through*, fronteira depósito tokenizado ×
   *payment stablecoin*).

TechTimes (11 dez 2026, lido diretamente) acrescenta, citando
fontes próprias: a proposta de abr/2026 já previa o não
*pass-through*; a lei proíbe comercializar stablecoins como
seguradas ou com respaldo governamental; o presidente da
FDIC, Travis Hill, pediu ao Congresso em testemunho de
1 dez 2026 que clarifique a resolução de um banco não
segurado emissor (secção 11(g)) e defendeu que o Deposit
Insurance Fund não deve custear essa resolução; reservas
1:1, teto de 40% por contraparte (exceções: exposição ao
governo dos EUA e repo com compensação central), relatório
mensal de reservas examinado por firma registada e
certificado por CEO/CFO, resgate em até dois dias úteis,
capital inicial de US$ 5 milhões. Estes detalhes vêm da
fonte secundária e das fontes que ela cita, não do texto
primário da regra, que não foi lido nesta ronda.

**Leitura para o BankProof (não é fato):** a linha divisória
que a FDIC desenhou é jurídica, não tecnológica — o mesmo
dólar é segurado se for passivo de depósito do banco e não
é segurado ao detentor se for reserva de um emissor de
stablecoin. Para um compromisso de passivos, a consequência
é de perímetro: o que entra na árvore tem de ser classificado
pela natureza jurídica do passivo (depósito segurado,
depósito não segurado, reserva de terceiro), porque o
segurador — FGC ou FDIC — paga por essa classificação, não
pelo registo. Um total comprometido que misture reservas de
emissores com depósitos de clientes sem essa etiqueta
reproduz, dentro da prova, exatamente a confusão que a regra
de 10 dez veio desfazer fora dela.

### 12.4.8 Atualização (round 195, 14 dez 2026) — o que substitui o seguro do detentor: prioridade legal, relógio de resgate e perímetro por supervisor

Duas leituras diretas novas sobre a regra de 10 dez 2026
acrescentam o que a §12.4.7 não tinha. Fintech News
(atualizado 13 dez 2026, lido diretamente) identifica a
publicação como **FIL-79-2026** e precisa o relógio de
resgate: os dois dias úteis contam **depois** de recebido o
pedido, concluído o *onboarding* do cliente e satisfeitos os
requisitos legais da regra — cliente ainda não *onboarded*
significa relógio ainda não iniciado — e a FDIC pode prorrogar
o prazo em circunstâncias especificadas. A mesma fonte regista
o perímetro por supervisor: o OCC já adotou a sua regra final
própria; a Federal Reserve propôs o seu quadro para emissores
supervisionados pelo Board em 24 set 2026 e ainda é proposta,
não regra final (um excerto de busca dizia 4 set; vale a
leitura direta, 24 set). Até fechar, a identidade do
supervisor decide que formulário de candidatura existe.

AInvest (12 dez 2026, lido diretamente) acrescenta, citando
fontes próprias: (i) o substituto do seguro para o detentor é
um **crédito prioritário legal** — 12 U.S.C. 5910 dá ao
detentor, na insolvência do emissor, prioridade *pro rata*
sobre as reservas exigidas face ao emissor e demais credores,
e primeira prioridade sobre a massa pelo défice de reservas;
proteção real, mas só vale o que as reservas e a massa
valerem, ao contrário do seguro que paga pelo fundo; (ii)
notificação quando resgates excedem 10% da emissão em 24 h;
(iii) a controladora **desconsolida** a subsidiária emissora
no cálculo do seu capital regulatório; (iv) análise de
impacto da FDIC (via Blockchain Reporter citado): ~10
candidaturas/ano, 5–30 emissores e 30 custodiantes em três
anos, custo de conformidade de primeiro ano estimado em
US$ 167.601 por emissor; (v) no OCC, carta de banco fiduciário
nacional não confere por si autoridade de emissão (Gibson
Dunn citado), *waivers* discricionários até 12 meses,
candidaturas dependentes de formulários aprovados pelo OMB,
aprovação tácita mais cedo em 18 mai 2027. Detalhes de fonte
secundária; texto primário da FIL-79-2026 não lido nesta ronda.

**Leitura para o BankProof (não é fato):** três relógios e
três créditos distintos passam a coexistir sobre o mesmo
dólar tokenizado — depósito segurado (paga o fundo), crédito
prioritário sobre reservas (paga a massa, se houver) e resgate
em dois dias úteis contados do passo mais tardio. Um
compromisso de passivos que só prove o total não distingue
nenhum dos três; a etiqueta de classificação da §12.4.7 ganha
agora um segundo campo obrigatório: o **regime de pagamento**
(seguro / prioridade / resgate contratual) e o evento que
inicia cada relógio. Sem isso, a prova é verdadeira sobre o
montante e muda sobre o que o detentor realmente tem.

### 12.4.9 Atualização (round 205, 14 dez 2026) — anatomia da regra final: Part 350, custódia segregada e o que ainda não foi confirmado no texto final

Duas fontes novas lidas diretamente acrescentam a arquitetura
normativa que as §§12.4.7–12.4.8 não registavam. CoinBrief24
(10 dez 2026, lido diretamente em 14 dez 2026) descreve a regra
final como fusão de duas propostas: cria **12 CFR Part 350**
(subparte A para emissores, subparte B para custodiantes) e
altera as Parts 303 (candidaturas), 324 (capital bancário) e
330 (seguro de depósitos), em aviso de 365 páginas sob
RIN 3064-AG19 e 3064-AG20. No mérito registado pela fonte:
§350.4 exige reservas identificáveis que cubram integralmente
a emissão em circulação em todo o momento, separáveis dos
demais ativos e testadas **por marca** quando há mais de uma;
ativos elegíveis incluem numerário, depósitos em bancos
segurados, títulos do Tesouro, repo sobre esses títulos e
quotas de fundos monetários governamentais, e a versão
tokenizada só qualifica com os mesmos direitos legais do ativo
simples; §350.4(g) impõe limites de diversificação por
contraparte. §350.104 impõe ao custodiante não misturar e
segregar reservas, stablecoins, numerário e demais bens do
cliente dos seus próprios ativos (contas *omnibus* só com
reservas identificáveis). §350.3 fixa o perímetro do emissor
(emitir, resgatar, gerir reservas, custódia conexa, cobrar
taxas, contratar terceiros; o resto exige aprovação), e o
capital do emissor é o património líquido GAAP menos
*goodwill*, outros intangíveis e impostos diferidos líquidos —
dívida subordinada não conta. A mesma fonte regista que a
FDIC **não exerceu** a autoridade legal de limitar a parcela
dos depósitos de um banco que pode ser reserva de stablecoin
("has not proposed or established any limitations", citado),
e detalha custos estimados da análise de impacto (candidatura
de banco pequeno ~80 h/US$ 13.146; sistemas do emissor
378 h/US$ 60.737 de instalação e 905 h/US$ 106.864/ano de
operação; custódia ~8 h/US$ 1.285 por atividade), valores de
fonte secundária sobre a análise da FDIC, não lidos no texto
primário nesta ronda.

Digital Money Times (11 dez 2026, lido diretamente) acrescenta
os ganchos estatutários e um limite de confirmação importante:
o teste do depósito tokenizado é a definição de "deposit" da
secção 3(l) do FDI Act, 12 U.S.C. 1813(l); do outro lado, a
secção 2(22)(B)(ii) da Public Law 119-27 exclui da definição
de *payment stablecoin* o ativo digital que seja depósito,
incluindo o registado em DLT; a secção 4(e)(1) do GENIUS Act
já negava seguro ao token e a 4(e)(2) proíbe representá-lo
como segurado — a regra de 10 dez fecha a lacuna ao nível dos
depósitos de reserva. A fonte **não confirma** que o texto
final manteve a redação proposta em abril para 12 CFR
330.11(a)(3) (reservas como depósitos corporativos do emissor)
e 330.1(e) (neutralidade tecnológica nos registos), porque o
comunicado de 10 dez não repete esse detalhe; fica registado
como por confirmar na publicação no Federal Register, não como
fato. A mesma fonte regista ainda a FIL-81-2026 (10 dez 2026),
que finaliza formulários de reporte semanal e trimestral para
emissores supervisionados pela FDIC (OMB No. 3064-0225, ainda
pendente de aprovação do OMB), e a votação do conselho
(Hill, Gould e Paoletta a favor, sem votos contra nem
abstenções, segundo a página de matérias do conselho citada).

**Leitura para o BankProof (não é fato):** a segregação da
§350.104 e o teste por marca da §350.4 são, em linguagem de
prova, exigências de **partição**: reservas identificáveis por
emissor/marca e bens de cliente separados dos do custodiante.
Um compromisso de passivos análogo precisa da mesma partição
no lado do ativo comprometido — total agregado sem subtotais
por marca/cliente segregado não prova o que a regra exige
provar. E o ponto não confirmado (330.11(a)(3)) lembra o
limite do método: comunicado de imprensa não é texto
normativo; a etiqueta de classificação só fecha com o
Federal Register.

### 12.4.10 Atualização (round 215, 14 dez 2026) — 330.11(a)(3) confirmado por fonte independente; presunção de rendimento retirada

A Canarie (guia de implementação para bancos comunitários,
dez/2026, lido diretamente em 14 dez 2026) fecha — por fonte
secundária independente, ainda não pelo Federal Register lido
diretamente — o item que a §12.4.9 deixara por confirmar:
**12 CFR 330.11(a)(3)** consta da regra final e dispõe que
depósitos em banco segurado mantidos como reserva de
stablecoin (de pagamento ou outra) são depósitos do emissor,
tratados como conta de corporação, agregados aos demais
depósitos corporativos do emissor e segurados até ao máximo
padrão de US$ 250.000, sem cobertura *pass-through* aos
detentores; vale também para emissores supervisionados por
outros reguladores. A mesma fonte regista endereços novos
para os docs: depósito tokenizado em **330.3(k)** (a tecnologia
de registo não muda a natureza de depósito); candidatura do
banco pela subsidiária em **303.252** (30 dias para completude,
120 dias para decisão, silêncio = aprovação presumida;
condições não podem exceder a secção 4 do GENIUS Act);
perímetro da Part 350 em **350.0(b)** (emissores) e
**350.100–350.101** (custodiantes, incluindo quem custodia
chaves de emissão; hardware/software de autocustódia fora);
deveres do custodiante em **350.103** (bem do cliente não é
do banco, proteção contra credores, posse/controlo demonstrável
sem consentimento de terceiros) e as três exceções à segregação
da 350.104 (omnibus identificável, numerário como passivo de
depósito, liquidação/encargos). A Part 330 alcança as 4.247
instituições seguradas (30 jun 2026, citado), não só as 2.667
supervisionadas pela FDIC.

Coindaro (dez/2026, lido diretamente) acrescenta o que mudou
entre proposta e regra final: a **presunção refutável de
rendimento** (recompensas de parceiros tratadas como yield
proibido salvo prova em contrário) foi **retirada** — a
proibição legal fica, o julgamento de parcerias passa a caso a
caso, com poder antievasão da secção 4(h)(1) reservado;
**crédito de liquidação** intradiário/curto prazo não conta
como financiamento proibido da compra da própria moeda;
*backstop* operacional de 12 meses de despesas fora das
reservas (até metade com dívida subordinada ≥5 anos);
demonstrações auditadas anuais só acima de US$ 50 bi em
circulação fora do perímetro SEC; e três peças ainda abertas
antes de 18 jan 2027 (regra BSA/sanções proposta em 5 jun 2026,
identificação de cliente conjunta de 22 jun 2026, formulários
de reporte de 20 jul 2026). Oregon Invest (atualizado
10 dez 2026, lido diretamente) apenas re-verifica o lado FGC
(limites, Res. CMN 5.279/5.295 já nos docs, números do Master
inalterados); nenhuma sanção do PL 2.551/2026 localizada nas
buscas de 14 dez — re-verificação, não fato novo.

**Leitura para o BankProof (não é fato):** 330.11(a)(3)
confirmado mostra a etiqueta de classificação a fechar-se no
texto normativo, não no comunicado — exatamente a disciplina
de citação que estes docs seguem. E a retirada da presunção
de rendimento é o padrão inverso útil: onde a regra não
presume, a prova tem de olhar a substância económica caso a
caso; um compromisso de passivos que só prove forma, sem
partição por emissor/marca e sem substância, repete o erro
que a presunção tentava (mal) corrigir.

### 12.4.11 Atualização (round 225, 14 dez 2026) — FDIC × OCC lado a lado: onde as regras convergem e onde o relógio difere

Komposite News (publicado 12 dez 2026, lido diretamente em
14 dez 2026; a fonte declara ter conferido em 11 dez 2026 o
aviso da regra final da FDIC, incluindo o texto normativo de
12 CFR 303.252, 330.3, 330.11 e Part 350, a regra final do OCC
(91 FR 67000, 23 out 2026, citado) e a proposta de abril da FDIC
(91 FR 18534, citado); declara também usar ferramentas de IA
com aprovação de editor humano desde nov/2026 — fonte
secundária, a tratar com essa cautela) é a segunda fonte
independente nos docs a confirmar **330.11(a)(3)** e **330.3(k)**
no texto final, e acrescenta o comparativo que as §§12.4.7–12.4.10
não tinham. Cinco pontos moveram da proposta de abril para a
regra final, em convergência com o OCC: (i) presunção de
rendimento retirada, restando a proibição legal (12 U.S.C.
5903(a)(11), repetida em 350.3(b)(4)); (ii) capital do emissor
reconstruído — sai a definição bancária CET1/AT1, entra o
património líquido GAAP menos *goodwill*/intangíveis, impostos
diferidos líquidos e a parcela do *backstop* financiada por
capital próprio; (iii) *backstop* de 12 meses com até 50% em
dívida subordinada qualificada (nove condições citadas, incluindo
prazo mínimo de cinco anos e subordinação aos detentores),
custos únicos excluíveis com aprovação da FDIC e despesas do
alvo somadas pelo adquirente; (iv) lista de reservas ganha a
categoria **350.4(f)(8)** — outro ativo federal igualmente
líquido, se a FDIC aprovar; (v) teto de contraparte de 40% passa
a valer para qualquer contraparte, todos os dias (não só dias
úteis), com exceções para o governo dos EUA e repo com
compensação central, e ativos em custódia fora da conta
(350.4(g)).

Duas diferenças de relógio persistem face ao OCC: aviso de
corrida (resgates >10% da emissão em 24 h) é **imediato** na
FDIC (350.5(d)(1), sem definir "imediato" em horas, segundo a
fonte) contra 24 horas no OCC (15.12(d)(1)); e o relatório
mensal de reservas vence ao fecho do expediente do último dia
do mês na FDIC (350.4(h)) contra o meio-dia no OCC (15.11(e)).
A aritmética da fonte ilustra o seguro que resta: emissor com
US$ 1 bi em circulação que mantivesse os 40% máximos
(US$ 400 milhões) em depósito num só banco segurado teria
US$ 250.000 cobertos ali — cerca de 0,06% (cálculo da fonte) —
porque todos os depósitos corporativos do emissor naquele banco
se agregam; o relatório mensal mostra a divisão
segurado/não segurado.

PYMNTS (11 dez 2026, atualizado 14 dez 2026, lido diretamente)
acrescenta o lado da procura e da indústria, ausente dos docs:
pesquisa PYMNTS Intelligence de mar/2026 citada pela matéria —
88% das empresas de médio porte dos EUA que recebiam pagamentos
em stablecoin convertiam de imediato para dólares convencionais;
42% tinham discutido/testado/usado stablecoins, mas só 13%
reportavam uso efetivo; incerteza regulatória/de conformidade
era impedimento para 67% dos CFOs e integração com sistemas
existentes para 43%. Bank Policy Institute, The Clearing House
e Consumer Bankers Association, em declaração conjunta citada,
saudaram o tratamento consistente dos depósitos e manifestaram
preocupação com requisitos AML para intermediários de
stablecoin. A matéria regista ainda, como ilustração, que
tokenizar não aumenta a cobertura: US$ 200.000 convencionais +
US$ 100.000 tokenizados no mesmo banco = US$ 250.000 agregados.

**Leitura para o BankProof (não é fato):** a convergência
FDIC–OCC mostra o padrão a esperar de qualquer etiqueta de
classificação séria — definições harmonizadas entre supervisores,
com as diferenças residuais concentradas em relógios de aviso e
de reporte. Um compromisso de passivos publicado sem carimbo de
tempo do aviso e sem o prazo do relatório reproduz a diferença
que as duas regras ainda não fecharam: o mesmo total, conhecido
em momentos diferentes, não é a mesma prova. E o dado de procura
(88% de conversão imediata, citado) lembra que o detentor típico
não quer o token — quer o depósito; a prova que misturar os dois
sem etiqueta engana exatamente quem a regra de 10 dez tentou
proteger.

### 12.4.12 Atualização (round 235, 14 dez 2026) — publicação no Federal Register e a ficha completa da regra

Duas fontes independentes novas, lidas diretamente em 14 dez
2026 (noite), fecham o item aberto desde a ronda 185 — a
referência oficial da publicação. Factbox (14 dez 2026, a partir
do Federal Register) regista: **FR Doc. 2026-25361, Federal
Register Vol. 91, n.º 238, 14 dez 2026, p. 82356**, RIN
3064-AG19 e 3064-AG20, alterando 12 CFR Parts 303, **324** e 330
e criando a Part 350, vigência 18 jan 2027. A regra funde duas
propostas — candidaturas (19 dez 2025, 90 FR 59409, 39
comentários) e padrões prudenciais (10 abr 2026, 91 FR 18534,
~60 comentários) — e foi assinada em 10 dez 2026 pela secretária
executiva Hanoi Veras. Detalhes novos: §350.4 exige reservas
identificáveis por marca, a valor justo, ≥ emissão em circulação,
com relatório mensal de composição; §350.5 fixa resgate em até
dois dias úteis como teto (não meta), com pedidos acima de 10%
da emissão em 24 h podendo pedir prorrogação à FDIC sem
suspensão automática; §§350.103–350.104 tratam custódia como
propriedade do cliente, sem mistura (exceções limitadas de
contas *omnibus*); quebra do *backstop* operacional exige aviso
em 24 h sem sanção automática; negações de candidatura têm
audiência e recurso ao Office of Supervisory Appeals, decisão
final em 60 dias após a audiência.

Presolt (14 dez 2026, declarando base primária: comunicado FDIC,
**FIL-79-2026**, texto do Federal Register, declaração do
presidente Travis Hill e regra OCC de outubro; oferta via API
DefiLlama lida em 14 dez) acrescenta: lista fechada de reservas
(moeda, saldos no Fed, depósitos à vista segurados, Treasuries
≤93 dias, repo/reverse repo overnight sobre Treasuries curtos,
fundos monetários governamentais só com esses ativos, outros
ativos federais igualmente líquidos com aprovação — nenhum
identificado ainda); reservas tokenizadas sem teto percentual se
os direitos forem idênticos; teto de 40% por contraparte com
exceções (governo dos EUA isento, Federal Reserve Bank **não**
isento, repo com compensação central isento) e decisão de não
limitar quanto um banco pode aceitar em depósitos de reserva;
capital mínimo de US$ 5 milhões (36 meses para novos emissores);
demonstrações auditadas acima de US$ 50 mil milhões; prazos de
candidatura 30 dias para completude (silêncio = completa) e 120
dias para decisão (silêncio = aprovada); oferta total de
stablecoins ~US$ 281 mil milhões em 14 dez 2026 (~US$ 286 mil
milhões um mês antes, ~US$ 305 mil milhões um ano antes; USDT
~US$ 172 mil milhões + USDC ~US$ 70 mil milhões ≈ 86%) — valores
citados da fonte, não conferidos aqui. Re-verificação sem fato
novo: buscas de 14 dez não localizaram sanção do PL 2.551/2026
(fontes de 10 dez ainda tratam a sanção como pendente; 2.º turno
da PELO 23/2026 em 21 dez) nem alteração dos números do FGC.

**Leitura para o BankProof (não é fato):** a ficha completa
mostra que a etiqueta de seguro é só uma de cinco peças —
reserva identificável por marca, teto de concentração, relógio
de resgate com gatilho de estresse de 10%/24 h, *backstop* com
aviso de 24 h e custódia segregada. Um compromisso de passivos
que publique o total sem a marca, sem a concentração por
contraparte e sem o gatilho reproduz exatamente o buraco que a
regra fechou no papel: o total pode estar certo e a prova,
inútil na corrida.

### 12.4.13 Atualização (round 245, 15 dez 2026) — texto primário lido; Canadá e depósitos custodiais

Fecha-se o item aberto desde a ronda 235 — ler o Federal
Register diretamente. O texto oficial (FR Doc. 2026-25361,
Vol. 91 n.º 238, 14 dez 2026, pp. 82356–82452, lido
diretamente em govinfo.gov em 15 dez 2026) confirma, na
parte dispositiva: **§330.1(e)** reescrito — registos de
conta de depósito são os livros da instituição
"independentemente da tecnologia ou do tipo de registo
utilizado"; **§330.3(k)** novo — a tecnologia usada para
registar passivos de depósito não afeta se são "depósitos";
**§330.11(a)(3)** novo — depósitos mantidos como reservas
de uma *payment stablecoin* (definição do GENIUS Act) **ou
de outras stablecoins** são depósitos do emissor, tratados
como contas de uma corporação para efeitos da Part 330
(sem *pass-through* aos detentores). A Part 350 define ainda
"forma tokenizada" (§350.1(b)(28)): registo autoritativo em
DLT **e** direitos legais idênticos aos da forma não
tokenizada; e exclui da definição de *payment stablecoin*
o depósito registado em DLT (§350.1(b)(17)(ii)(B)).
Vigência 18 jan 2027 confirmada no cabeçalho. Ou seja: as
duas confirmações secundárias das rondas 215/225 estavam
certas na substância, e o âmbito de §330.11(a)(3) é mais
largo do que "emissores FDIC" — alcança reservas de
qualquer stablecoin.

Duas fontes novas fora do eixo FDIC×FGC, lidas diretamente
em 15 dez 2026 e ausentes dos docs: (1) **Canadá, Budget
2026** (Torys, via Legal 500; orçamento federal de 5 nov
2026): alterações à *Canada Deposit Insurance Corporation
Act* elevariam a cobertura CDIC para **$250.000** (moeda
não explicitada na fonte lida — presumivelmente CAD, não
confirmado aqui), com cobertura temporária de saldos altos
em eventos de vida (ex.: venda de casa), **sem teto** para
depósitos elegíveis em contas registadas e isentas de
imposto, revisão do quadro a cada 10 anos e acesso da CDIC
a dados de apólices; instituições provinciais só entram
continuando federalmente. É proposta orçamental, não lei
vigente na fonte. (2) **Depósitos custodiais qualificados**
(Goodwin Procter, via Legal 500, 10 dez 2026): proposta
FDIC publicada no Federal Register em 20 nov 2026
implementando a §901 do *21st Century ROAD to Housing Act*
— depósitos colocados para obter seguro para terceiro, até
**20% do passivo total**, em instituição elegível com
menos de US$ 10 mil milhões em ativos e padrões mínimos de
capital/supervisão (ou dispensa), colocados por custodiante
fiduciário formal e sem taxas de colocação, deixariam de
contar como *brokered deposits*; comentários até 19 jan
2027; atualizações de *call report* ainda não propostas
formalmente. Re-verificação sem fato novo: buscas de
15 dez 2026 não localizaram sanção do PL 2.551/2026
(fontes de 10 dez, sanção pendente, 2.º turno da PELO
23/2026 previsto 21–23 dez conforme a fonte) nem novos
números do FGC.

**Leitura para o BankProof (não é fato):** três desenhos
separam o que a prova de passivos costuma fundir — quem é o
titular segurado (§330.11(a)(3): o emissor, não o detentor),
qual registo conta como autoritativo (§330.1(e)/§350.1(b)(28):
tecnologia neutra, direitos idênticos) e quando o teto deixa
de ser número único (Canadá: teto geral + temporário +
ilimitado por categoria; custodiais: teto de concentração de
20% sobre o passivo). Um compromisso que publique só o total
de passivos não responde a nenhuma das três perguntas.

### 12.4.14 Atualização (round 255, 15 dez 2026) — Canadá ganha texto e preço; NCUA entra em vigor

A ronda 245 registou o Canadá como proposta orçamental sem
texto nem moeda confirmada. Quatro fontes lidas diretamente
em 15 dez 2026, ausentes dos docs, fecham parte disso e
acrescentam o lado do financiamento:

1. **Bill C-43** (análise via Legal 500, publicada 10 dez
   2026; projeto apresentado 26 nov 2026, sem assentimento
   real na fonte): as alterações à *Canada Deposit Insurance
   Corporation Act* elevariam o teto de **$100.000 para
   $250.000**, criariam cobertura temporária de até
   **$1.000.000 por circunstância** para fundos de eventos
   de vida especificados (venda de casa, casamento ou
   separação, reforma, indemnização por despedimento ou
   invalidez, distribuição de herança, pagamento de seguro
   ou compensação), por **seis meses** desde o recebimento,
   e uma nova **Section 13.1** com cobertura integral, sem
   teto por depósito, para depósitos elegíveis em RRSP,
   RESP, TFSA, RRIF, RDSP e FHSA. O projeto está em comissão
   da Câmara dos Comuns conforme a fonte do item 2; teto
   vigente continua $100.000 por categoria e instituição.
2. **Preço do seguro cai enquanto o teto sobe** (Regulation
   Watch, 14 dez 2026, sobre proposta CDIC publicada no
   Canada Gazette em 12 dez 2026; comentários até 11 jan
   2027; vigência proposta 1 mai 2027): a taxa dos membros
   mais bem classificados cairia **87%**, de $75 para $10
   por ano por cada $100.000 de depósitos segurados; as três
   classificações intermédias também pagariam menos e a dos
   mais fracos não mudaria. A CDIC justifica com o fundo ter
   atingido a meta: manter **65–85 cêntimos por cada $100**
   de depósitos segurados; o fundo tinha **$11,9 mil
   milhões em 30 jun** (ano não explicitado na fonte lida),
   ou 90 cêntimos por $100, acima do topo do intervalo, e
   as taxas novas já incorporam o teto proposto mais alto.
   Prémios de 2024–25: $986 milhões; estimativa 2026–27:
   cerca de $1,1 mil milhões. Moeda não explicitada nas
   fontes lidas (contexto canadiano).
3. **Divulgação separada do teto** (CanBonus, atualizado
   7 dez 2026, conferido contra anúncio CDIC de 25 nov 2026
   e o Canada Gazette): o *Deposit Insurance Information
   By-law* alterado foi publicado no Canada Gazette, Part
   II, em 2 dez 2026 (**SOR/2026-252**) — anúncios pagos em
   vídeo sobre depósitos passam a mencionar a condição de
   membro da CDIC, nova ficha de informação substitui o
   folheto "Protecting Your Deposits" e sinais digitais com
   QR code são permitidos. É regra de divulgação, não de
   cobertura; depósitos elegíveis incluem moeda estrangeira
   e GICs, e ficam fora fundos mútuos, ações, obrigações,
   ETFs e criptoativos, incluindo stablecoins.
4. **NCUA: a categoria *trust* simplificada já vigora**
   (NCUA, comunicado de 3 dez 2026, fonte primária): a regra
   final de set 2024 entrou em vigor em **1 dez 2026**,
   fundindo *revocable* e *irrevocable trusts* numa só
   categoria de seguro nas cooperativas de crédito
   federalmente seguradas, com cálculo simplificado
   (detalhe do teto — $250.000 por beneficiário elegível,
   máximo $1.250.000 por titular — conforme fontes
   secundárias lidas nesta ronda). A NCUA espera cobertura
   inalterada para a maioria (saldos abaixo de $1.250.000),
   possível aumento para *irrevocable trusts* com dois ou
   mais beneficiários e possível redução acima de
   $1.250.000 por titular numa só instituição. É o paralelo
   cooperativo do teto FDIC por categoria — e entra em
   vigor na mesma estação em que o Canadá propõe abolir o
   teto por categoria registada.

Re-verificação sem fato novo: buscas de 15 dez 2026 seguem
sem localizar sanção do PL 2.551/2026 (fontes de 10 dez,
sanção pendente) nem números novos do FGC (censo/balancete
parados em ago/2026, §12.9).

**Leitura para o BankProof (não é fato):** o Canadá mostra
as três variáveis a moverem-se em direções opostas ao mesmo
tempo — teto sobe 2,5×, preço para os mais seguros cai 87%,
divulgação aperta por via separada — porque o fundo passou
do topo do intervalo-alvo. Um compromisso de solvência que
publique só passivos segurados não distingue "fundo
sobrefinanciado a devolver preço" de "risco a cair"; o
estado do fundo (saldo ÷ depósitos segurados, posição no
intervalo-alvo) é uma quarta variável que a prova deveria
carregar ao lado de titular, registo autoritativo e teto
(§12.4.13). E a NCUA lembra que "categoria" é decisão
regulatória com data de vigência: o mesmo saldo muda de
cobertura em 1 dez 2026 sem o depositante mexer um dólar —
a prova precisa da versão da regra, não só do saldo.

### 12.4.15 Atualização (round 304, 16 dez 2026) — a saída negociada antes do decreto: federalização descartada, reunião com o FGC sem anúncio

Duas fontes lidas diretamente em 16 dez 2026 registam
eventos datados de 14–15 dez 2026 que os docs ainda não
tinham, no caso já acompanhado nas rondas anteriores
(PL 2.551/2026 aprovado na CLDF em 9 dez, sanção não
localizada):

1. **A compra pela Caixa foi descartada publicamente**
   (Times Brasil/CNBC, 15 dez 2026; SpaceMoney, publicado
   15 dez 2026): em 14 dez o ministro da Fazenda, Dario
   Durigan, afirmou que os estudos da Caixa estavam
   concluídos e que comprar o BRB não era o caminho,
   descartando a aquisição/federalização via Caixa — a
   opção preferencial do texto aprovado na CLDF. A
   SpaceMoney acrescenta, como relato da fonte e sem
   confirmação primária nesta ronda, que de maio a
   outubro de 2026 se discutiu um socorro de
   R$ 6,6 bilhões garantido pelo fundo, a ser quitado
   pelo governo distrital ao longo de décadas, e que o
   acordo não foi adiante; em dezembro, Caixa e BRB
   chegaram a firmar termo de sigilo, mas a Fazenda
   rejeitou a entrega do controle à esfera federal.
2. **Reunião de 15 dez terminou sem anúncio** (Times
   Brasil/CNBC, 15 dez 2026): a nova rodada de
   negociações na Fazenda, com a governadora do DF,
   Celina Leão, o ministro Durigan, o presidente do
   Banco Central, Gabriel Galípolo, o presidente da
   Caixa, Carlos Vieira, o presidente do BRB, Nelson
   Antônio de Souza, e Luiz Carlos Trabuco por
   videoconferência, entre outras autoridades, terminou
   sem anúncio de solução; a assessoria da governadora
   informou que ela não se pronunciaria. A SpaceMoney
   (15 dez 2026, antes da reunião) listava entre os
   esperados o presidente do FGC, Genaro Lins, e o
   diretor de Fiscalização do BC, Ailton Aquino, e
   registava que o conteúdo da proposta em discussão
   seguia sigiloso. O objetivo declarado nas fontes é
   recapitalizar a instituição, viabilizar a divulgação
   dos balanços e evitar uma eventual liquidação —
   registo do que as fontes dizem procurar, não juízo
   deste projeto sobre a solvência de instituição
   alguma. Após a reunião de 14 dez, a governadora
   afirmou que uma solução definitiva deveria ser
   anunciada nos próximos dias (Times Brasil/CNBC).

Re-verificação sem fato novo: buscas de 16 dez 2026
seguem sem localizar sanção do PL 2.551/2026; o Bill
C-43 canadiano continua em comissão após a 2.ª leitura
de 7 dez 2026 (170–152), sem assentimento real; censo e
balancete do FGC continuam em agosto/2026 nas fontes
consultadas.

**Leitura para o BankProof (não é fato):** o seguro de
depósitos aparece aqui antes de qualquer decreto, como
parte da mesa de negociação — o fundo garantidor sentado
com Fazenda, BC e o banco público federal enquanto a
saída é sigilosa e o balanço não é publicado há mais de
um ano (SpaceMoney). É o inverso do desenho da §12.5:
lá, o decreto dispara um processo com lista, prazo e
pagamento; aqui, a ausência de números públicos
auditáveis é o que torna a negociação opaca para o
depositante segurado, que só conhece o teto
(R$ 250 mil) e não o estado que decide se ele será
acionado. Um compromisso contínuo e público de passivos
não resolve recapitalização nem controle acionário, mas
separaria a pergunta do depositante — "quanto devo, a
quem, com que cobertura" — da pergunta societária que a
reunião sigilosa tenta responder.

### 12.4.16 Atualização (round 311, 16 dez 2026) — o tamanho atribuído ao buraco e o dividendo de 2025

Fonte nova, datada de 16 dez 2026 (Isso é Brasil,
publicado 16 dez 2026, 05:42 -03, lido directamente;
a própria fonte atribui a apuração original a outro
blog e a fontes do governo não identificadas — registo
do relato, sem confirmação primária nesta ronda e sem
juízo deste projeto sobre a solvência de instituição
alguma):

1. **Déficit atribuído de até R$ 30 bilhões.** Segundo
   fontes do governo ouvidas pela apuração original, o
   déficit da instituição em negociação (§12.4.15) pode
   alcançar R$ 30 bilhões, o que dificultaria a
   transferência à União; técnicos da Caixa teriam
   analisado os números nos dias anteriores. O número
   é atribuído e não verificado em fonte primária —
   não há balanço publicado há mais de um ano, segundo
   a mesma fonte, pelo que não existe denominador
   público contra o qual conferir a estimativa.
2. **Empréstimo do FGC continua entre as alternativas.**
   Uma das alternativas avaliadas na reunião de 15 dez
   (GDF, Fazenda, BC, presidência da Caixa e FGC) é a
   concessão de empréstimo pelo FGC, com dúvida aberta
   sobre garantia federal à operação. A fonte regista
   ainda que o presidente anterior do fundo, afastado
   dias antes, era contrário à ajuda — facto de
   governança já registado em rondas anteriores; novo
   aqui é a ligação explícita dessa posição a esta
   negociação.
3. **Distribuição de 2025.** Dados obtidos pela Câmara
   Legislativa do DF e analisados por áreas técnicas da
   Caixa, segundo a fonte: em 2025 a instituição
   distribuiu quase 63% do lucro líquido aos acionistas,
   contra média histórica de 39,51% nos anos anteriores,
   usando também pagamentos intermediários de juros
   sobre capital próprio. Registo atribuído, sem leitura
   primária dos dados da CLDF nesta ronda.

Re-verificação sem fato novo: buscas de 16 dez 2026
seguem sem localizar sanção do PL 2.551/2026 (fontes de
9–11 dez tratam a sanção como pendente e o 2.º turno da
PELO 23/2026 como previsto para 21 dez); os números do
FDIC (fundo US$ 163,5 mil milhões, rácio 1,50% em
30 set 2026) e a proposta de corte de prémios são os
já registados no round 301, sem valor novo.

**Leitura para o BankProof (não é fato):** o contraste
desta ronda é entre dois tipos de número. O dividendo
de 2025 é um fluxo passado, em princípio conferível
contra atas e demonstrações; o déficit de até
R$ 30 bilhões é um stock presente estimado por fontes
anónimas, sem balanço público que o confirme ou refute.
Um compromisso contínuo de passivos e capital atacaria
exactamente o segundo tipo: não impediria distribuir
63% do lucro, mas tornaria o efeito dessa distribuição
sobre a almofada visível no momento da decisão, em vez
de estimável apenas por vazamento um ano depois. O
seguro de depósitos, outra vez, aparece como credor
potencial negociando antes do decreto — o fundo que
pagaria o teto de R$ 250 mil é chamado a emprestar
antes de qualquer lista de credores existir.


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

**O tempo efetivo, nos casos de 2026 (round 26):** no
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
  **Actualização dezembro de 2026 — a cauda da BMP por fundo:
  concentração e o segundo levantamento (round 85; FIDC News,
  9 dez 2026, lido directamente; UOL, 7 dez 2026, detalhe por
  fundo via excertos):** levantamento de Beni Akstein (sócio
  da Oriz) apontou **171 fundos com empresas do BMP entre os
  nove maiores cedentes; em 30 deles, a participação chegava
  a pelo menos 90% dos direitos creditórios** — medida
  distinta dos 157 FIDCs com CCBs cedidas pela BMP (UOL):
  presença entre os maiores cedentes vs cessão de CCBs; ambos
  ficam registados, sem substituição. A concentração por
  fundo, em percentagem do património: **Solfácil VII:
  R$ 728,4 milhões, 87,5% do seu património líquido**;
  **Solfácil II: R$ 77 milhões, 95,9% do património**;
  **TKO I: R$ 162,9 milhões, 99,8% do património líquido da
  Classe A**. Detalhe de fluxo: nos dois fundos da Solfácil,
  **os pagamentos dos devedores não passam pela BMP** — são
  depositados directamente em contas dos fundos (Genial e
  Angá); ainda assim, o Solfácil VII suspendeu a 7 de
  dezembro a compra de novos créditos endossados pela BMP.
  **Três fundos suspenderam compras de novos créditos e
  amortizações: Ironwood Consig Multi I, Storrberg e Saque
  FGTS.** O sector de FIDCs chegou a **R$ 952,7 bilhões em
  outubro, 4.282 fundos** em operação, e levantou **R$ 101
  bilhões até outubro, alta de 41,8%** sobre o mesmo período
  do ano anterior (NeoFeed; BP Money). Resposta institucional:
  a Anbima abriu a **18 de novembro uma audiência pública**
  para reclassificar os FIDCs pela natureza económica dos
  direitos creditórios (em vez das quatro categorias actuais,
  com o rótulo "Outros" como balaio); a classificação
  principal teria de aparecer em destaque na capa, contracapa
  ou primeira página dos materiais, com informações
  complementares (perfil de cedentes e devedores, estrutura
  dos créditos, índice de subordinação); contribuições até
  **18 de dezembro de 2026**, versão final das regras
  esperada em 2027. Os informes mensais da CVM, organizados
  por segmento económico, dificultam identificar a exposição
  a um mesmo devedor em fundos diferentes (Alfredo Marrucho,
  Uqbar); e a Res. BCB 609 reforça as exigências de
  informação sobre os activos dessas estruturas (doc 03,
  ronda 83). A cauda ganha a sua terceira medida: saldo
  devedor (R$ 8,1 bi), créditos endossados (R$ 1,26 bi) e
  dependência de origem (171 fundos, 30 com ≥90%).
  **Actualização dezembro de 2026 — as indemnizações lidas:
  o 61.108.595 atribuído (round 95; "Indenizações Pagas e
  Recuperadas - P (2).pdf", actualizado em 04.12.2026,
  publicado no sítio do FGC a 07/12/2026, 17h22 UTC, lido
  directamente por URL directa):** a linha "Total Geral" é
  **61.108.595 | 4.193.160 | (5.741.325) | (175.373) |
  (2.118.078) | 57.267.644** (em R$ mil, valores
  históricos), com as colunas Despesas com Garantia
  Ordinária | Despesas com Garantia Especial - DPGE | Ativos
  Recuperação | Créditos Recebíveis | Créditos Perdidos |
  Saldo em 30.09.2026. O **61.108.595 é o total das despesas
  com garantia ordinária (R$ 61,1 bilhões)** — contra
  60.530.049 na versão de 13 nov 2026, **+R$ 578.546 mil
  (+0,96%)**; o saldo em 30.09.2026 é R$ 57.267.644 mil. A
  linha "Total Geral" dos trechos da ronda 85 fica
  substituída por esta leitura directa. Itemização do
  próprio FGC: **Banco Master R$ 29.124.450 mil**
  (pagamento inicial 19.01.2026); **Banco Master de
  Investimento R$ 11.317.492 mil** (19.01.2026); **Letsbank
  R$ 184.773 mil** (19.01.2026); **Will Bank R$ 6.069.853
  mil** (10.02.2026); **Banco Pleno R$ 4.842.071 mil**
  (20.03.2026); **Simpala CFI R$ 635.274 mil**
  (31.08.2026) — todos sem recuperação nem crédito perdido
  registado, saldo igual à despesa; as seis instituições de
  2026 somam **R$ 52.173.913 mil (≈ R$ 52,2 bi)**. O
  documento traz no rodapé "INFORMAÇÃO RESTRITA", embora
  publicado no sítio público do FGC. **Nota de leitura:** a
  soma ingénua das colunas de fluxo do Total Geral difere
  em R$ 665 mil do saldo publicado — fica como nota em
  aberto, sem valor derivado usado; e o saldo é de
  30.09.2026, pelo que os R$ 52,2 bi não são directamente
  comparáveis com os R$ 54,8 bi pagos noticiados em
  novembro. **Terceira fonte independente da cauda da BMP
  (Inforex, lido directamente em 10/12/2026):** confirma
  Oriz (171 fundos; 30 com ≥90%) e Vitrify (105 operações,
  R$ 8,1 bi, 63 com a BMP como depositário/responsável por
  contas vinculadas) e o sector (~R$ 952 bi em outubro,
  Uqbar); detalhe novo — nos três fundos suspensos
  (Ironwood Consig Multi I, Storrberg, Saque FGTS), **a BMP
  participava do recebimento e do repasse das parcelas**,
  com risco de o dinheiro ficar retido antes de chegar aos
  fundos; os dois fundos da Solfácil somam **R$ 805,4
  milhões** em créditos endossados pela BMP; e o **BC
  observa que o estoque de FIDCs e debêntures segue
  crescendo mais rapidamente que o crédito bancário**.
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

**Actualização 9–10 dez 2026 — a relatoria volta e o BRB pode
mudar de dono (round 105).** Dois factos datados, posteriores à
ronda 95: **(1)** Em 10 dez 2026, o presidente do STF, Edson
Fachin, devolveu ao ministro André Mendonça a relatoria da
investigação principal do caso Master (Petição 15.556, decisão
na Petição 16.704), encerrando os 90 dias de custódia excepcional
da Presidência desde 12 set 2026; o plenário mantém as questões
pendentes nas Petições 16.662 e 16.704. No mesmo dia, Fachin
enviou à PGR os relatórios complementares da PF (entregues em
9 dez) sobre menções a quatro ministros — Moraes, Toffoli e
Nunes Marques, com possíveis indícios de relevância penal
apontados pela PF, e Mendonça, sem elementos suficientes de
relevância penal; cabe à PGR pedir inquérito ou arquivamento
(ConJur, UOL e Times Brasil/CNBC, 10 dez 2026). Ser citado não
equivale a ser investigado, e nenhum dos ministros foi condenado
— o registo é do andamento processual, não de culpa. **(2)** Na
noite de 9 dez 2026, a Câmara Legislativa do DF aprovou, em dois
turnos e redação final, o PL 2.551/2026, que autoriza o GDF a
vender ações ou transferir o controle acionário do BRB, com
prioridade para a federalização e, se ela não se concretizar,
venda direta ao setor privado sem licitação, precedida de
avaliação independente e condicionada à preservação dos empregos
dos concursados; a PELO 23/2026 (altera o art. 144 da Lei
Orgânica) passou em primeiro turno por 17 a 7, com segundo turno
previsto para 21 dez 2026 (UOL Economia e CLDF via 360fatos,
10 dez 2026). O PL segue para sanção da governadora. Para o
BankProof, os dois factos são o mesmo ponto por vias distintas:
o custo do caso Master continua a ser decidido — no STF, na PGR
e numa assembleia legislativa — mais de um ano depois da
liquidação, porque a solvência não era verificável antes dela.

**Actualização 11 dez 2026 — cautelares contra ex-diretores do
BRB, TCU acionado e sanção ainda não publicada (round 115).**
Três factos novos face à ronda 105: **(1)** A 1ª Turma Cível do
TJDFT ampliou, em decisão noticiada em 11 dez 2026 (processo
nº 0757569-38.2026.8.07.0000), as medidas cautelares na ação do
próprio BRB contra o ex-presidente e seis ex-diretores pelas
aquisições de carteiras vinculadas ao Master (2024–2025): as
restrições patrimoniais, antes limitadas a três réus e a um teto
de R$ 1 milhão, foram estendidas a outros quatro ex-diretores
(Renajud, indisponibilidade de imóveis via CNIB, identificação
de ativos na B3/CVM), o teto foi afastado, foi determinado o
bloqueio cautelar de ativos financeiros do ex-presidente via
Sisbajud e a indisponibilidade de seis imóveis vinculados a
empresas citadas na decisão; cabe recurso (SEDEP, 11 dez 2026,
lido directamente). É tutela de urgência em exame preliminar —
não é condenação nem apuração final de prejuízo. **(2)** O
Ministério Público junto ao TCU pediu, em 7 dez 2026, liminar
para suspender as negociações entre Caixa e BRB, sob o argumento
de que a Caixa não pode absorver prejuízos sem devido controle
público; segundo O Globo, o TCU só deve analisar após o recesso
(CNN Brasil, 8 dez 2026, via Rádio Corredor, actualizado em
11 dez 2026). **(3)** Até às 10h de 11 dez 2026, a sanção do
PL 2.551/2026 não havia sido publicada no Diário Oficial do DF
(não consta do DODF nº 228 nem da edição extra nº 139-A, de
10 dez, nem do DODF nº 229, de 11 dez); o texto aprovado permite
ainda que o comprador pague assumindo dívidas ou capitalizando
o próprio BRB, em vez de repassar o valor aos cofres do DF, e,
segundo o g1, há acordo de confidencialidade entre BRB e Caixa
sem proposta anunciada (Rádio Corredor, actualizado em 11 dez
2026, lido directamente). Para o BankProof: a recuperação de
ativos contra ex-administradores e o controlo externo da
federalização são, outra vez, mecanismos *ex post* a substituir
a verificação *ex ante* — e o preço da transferência continua
indeterminável enquanto não houver balanços publicados nem
avaliação independente.

**Actualização 12 dez 2026 — redação final do PL 2.551/2026
publicada e fato relevante do BRB (round 125).** Dois factos
novos face à ronda 115: **(1)** A CLDF publicou em 11 dez 2026
a redação final do PL 2.551/2026 (Agora Brasília, 11 dez 2026,
13h46 -03, lido directamente; corroborado por Amarildo Mota,
11 dez 2026). O texto final acrescenta ao já registado: o DF
pode manter participação minoritária após a operação; a
contrapartida do comprador pode incluir, total ou
parcialmente, aporte de capital, **suporte à liquidez** ou
assunção de dívidas e outras obrigações; e a preservação dos
empregos dos concursados deixou de ser cláusula de
"sempre que possível" (texto original do Executivo) para ser
**condição da operação**, abrangendo dispensas sem justa
causa individuais ou coletivas, inclusive por reorganização
ou redução de quadro. A sanção continuava por publicar até à
tarde de 11 dez. **(2)** O BRB confirmou em fato relevante de
10 dez 2026 a aprovação do PL pela CLDF, enquadrando a
autorização na avaliação de alternativas para fortalecer a
sua situação econômica, financeira e patrimonial, sem que
isso represente conclusão de federalização ou privatização
(Times Brasil | CNBC, 10 dez 2026). Para o BankProof: a
contrapartida desenhada como capital/liquidez/assunção de
dívidas — e não como preço em dinheiro ao vendedor — confirma
que o valor da transferência depende de números que só uma
prova contínua de solvência tornaria verificáveis por
terceiros antes da assinatura; sem balanços publicados, nem
o comprador estatal nem o fundo garantidor conseguem precificar
o buraco a partir de dados públicos.

**Atualização 12 dez 2026 — CVM suspendeu o registro do BRB em
23 nov 2026 (fato não registrado nas rondas anteriores) e pedido
da PGR sobre o Instituto Iter encaminhado em 11 dez (round
135).** Dois fatos novos face à ronda 125: **(1)** A Comissão
de Valores Mobiliários suspendeu, em 23 nov 2026, o registro de
companhia aberta do BRB, por atraso superior a 12 meses nas
obrigações periódicas de informação (art. 57 da Resolução CVM
80); a lista oficial da CVM, posição em 12 dez 2026 e lida
diretamente nesta ronda, mantém o BRB entre as 12 empresas com
registro suspenso, com início da situação em 23/11/2026, vedadas
as negociações dos seus valores mobiliários (BSLI3/BSLI4) em
bolsa e balcão. O último resultado divulgado foi o do primeiro
semestre de 2025; o banco já estava em regime especial na B3
desde 31 ago 2026 (Investidor10, 23 nov 2026; EBC, nov 2026;
Brasil Inovador, ~11 dez 2026, lido diretamente). A suspensão
atinge o registro de companhia aberta, não a autorização
bancária: contas e CDBs seguem sob as regras do BCB e a garantia
do FGC, e o próprio banco afirmou que continua operando
normalmente (Seu Crédito Digital, nov 2026). Este fato, de
23 nov, não constava da documentação — as rondas anteriores
registravam a ausência de balanços publicados sem a sanção
formal da CVM. **(2)** Em 11 dez 2026, o ministro Flávio Dino
acolheu parecer do procurador-geral Paulo Gonet, assinado em
2 dez, e enviou ao presidente do STF o pedido da PGR para que a
PF investigue o Instituto Iter, fundado por André Mendonça em
2024, no âmbito de inquérito sobre suposta venda de influência
em tribunais superiores; Fachin afirmou que seguirá o rito
(reunir documentos, ouvir a PGR, levar ao plenário) e que, até
lá, não se cogita mudar a relatoria do caso Master (A Nevasca,
12 dez 2026, lido diretamente, sintetizando Agência Brasil,
Gazeta do Povo, O Tempo, O Povo e Revista Fórum). O pedido
trata da atuação do instituto e não acusa Mendonça. Efeito
prático imediato da devolução da relatoria: o STF retirou de
pauta do plenário virtual o julgamento sobre a manutenção da
prisão preventiva de Augusto Ferreira Lima, ex-sócio de Vorcaro,
marcado até 18 dez; a nova data cabe a Mendonça e o caso vai à
Segunda Turma (A Nevasca, 12 dez 2026, via Brasil 247). Para o
BankProof: a suspensão formal do registro é a admissão
institucional de que, por mais de 12 meses, o mercado não teve
números verificáveis de um banco de capital aberto em crise —
exatamente o vazio que uma prova contínua e pública de
solvência preencheria antes de a única informação restante ser
a sanção do regulador de valores mobiliários.

**Atualização 12 dez 2026 (noite) — pauta do caso Moraes sem
data assegurada e um balanço distorcendo a estatística do
sistema (round 145).** Três fatos novos face à ronda 135:
**(1)** Fachin afirmou em 11 dez 2026 não descartar a retomada,
na semana seguinte, do julgamento sobre o envolvimento de
Alexandre de Moraes com Daniel Vorcaro, mas sem assegurar a
inclusão na pauta do dia 17: faltam a devolução da vista de
Flávio Dino e a manifestação da PGR, que recebeu o material em
11 dez (um só relatório tem cerca de 220 páginas, segundo
interlocutores da PGR citados pela Folha). A Folha regista o
prazo da vista a encerrar às 23h59 de quarta-feira, 16 dez;
o Leo's Journal (12 dez, com dados de O Globo — coluna de
Lauro Jardim — e Agência Brasil) regista o prazo de 90 dias a
vencer na terça, 15 dez, e a intenção de pautar para
quarta-feira, 16 dez, dependente da devolução dentro do prazo.
Divergência de datas registada como tal, não resolvida nesta
ronda. O placar parcial da questão de ordem de 15 set era 4 a 3
contra juntar os casos de Moraes e Mendonça (Leo's Journal).
**(2)** Análise do Commercial Real Estate Finance Council
(CREFC), divulgada em 8 dez 2026 e lida via Perennial Markets
(9 dez 2026): o United Fidelity, sozinho, respondeu por quase
90% do aumento trimestral (3º tri 2026) dos empréstimos
multifamiliares inadimplentes ou em *non-accrual* de todos os
bancos segurados pelo FDIC — US$ 2,14 bilhões de um aumento de
US$ 2,39 bilhões; excluído ele, a inadimplência grave
multifamiliar do sistema fica perto de 1,13%. Detalhes novos
face às rondas anteriores: *charge-offs* de US$ 362,5 milhões
no trimestre, prejuízo líquido de US$ 246,9 milhões, capital
Tier 1 de US$ 640,4 milhões para US$ 367,7 milhões, e cerca de
94% dos saldos de apartamentos identificados ligados a dois
grupos patrocinadores (CREFC citando Atrium Data; Trepp para os
dados de *Call Report*). **(3)** Detalhe novo do pedido sobre o
Instituto Iter (Zona de Defesa, publicado 11 dez, atualizado
12 dez 15h01 -03, lido diretamente): segundo relatórios da PF
citados, reunião entre Vorcaro e Mendonça em 14 mar 2025 na
sede do instituto articulada pelo deputado Cezinha de Madureira,
opção de compra de 4% do instituto em 17 abr 2025 sem
comprovação localizada de pagamento ou transferência, e
movimentações de R$ 3,98 milhões à sociedade de advocacia de
Valéria Rodrigues Linhares sob escrutínio (R$ 3,25 milhões de
um contrato de R$ 5 milhões ligado ao Master). A mesma fonte
regista que PF e MPF não atribuem crime nem indício de vantagem
indevida a Mendonça, e as negativas de irregularidades dos
citados — alegações registadas como alegações, sem juízo.
Para o BankProof: o item (2) é a versão estatística do
problema — um único balanço concentrado fez a média do sistema
parecer uma crise setorial, e a média sem ele escondia o banco;
nem agregado nem média substituem prova contínua por
instituição, com concentração por patrocinador visível antes do
trimestre em que 0,5% vira ~71%.

**Atualização 13 dez 2026 (madrugada) — terceira data para a
vista e a cronologia supervisória do United Fidelity
(round 155).** **(1)** O g1 (11 dez 2026, 11h35, lido
diretamente via republicação) regista uma terceira data para
o fim da vista de Dino: o prazo de 90 dias terminaria
automaticamente na segunda-feira, 14 dez, cabendo então a
Fachin marcar a retomada; Fachin consultaria os colegas e,
segundo interlocutores citados, indicou aguardar a análise
da PGR sobre os relatórios — o que levaria a questão para
2027, sem prazo fixado para a PGR. Ficam assim três datas
nas fontes para o mesmo prazo (14 dez no g1, 15 dez no
Leo's Journal/O Globo, 23h59 de 16 dez na Folha), divergência
registada e não resolvida. O mesmo texto regista que todos
os ministros citados negam ter beneficiado Vorcaro ou
irregularidades. **(2)** AInvest (11 dez 2026, lido
diretamente) reconstrói a cronologia supervisória do United
Fidelity, ausente dos docs: *consent order* do OCC de
31 out 2023 (gestão de risco e *underwriting*, rácio de
alavancagem mínimo de 9%, programa para a concentração em
CRE); acordo escrito do Federal Reserve com as três
*holding companies* em jun 2024; directiva de acção
correctiva imediata (*prompt corrective action*) de 17 set
2026, emendada em 29 set, declarando o banco
*critically undercapitalized*, vedando novas transacções
cobertas com afiliadas sem aprovação escrita e limitando o
crescimento de depósitos; fecho 59 dias depois da directiva
emendada. A carteira multifamiliar cresceu de US$ 51 milhões
(fim de 2020) para US$ 3,01 bilhões (fim de 2022), financiada
em grande parte por depósitos *brokered*, com margem líquida
de juros negativa por 13 trimestres consecutivos (análise de
*call reports* da Energy News Beat citada). **(3)** Quatro
cartas da senadora Elizabeth Warren no início de dez 2026
pediram ao inspector-geral do Tesouro que avaliasse se cortes
de pessoal e supervisão mais leve no OCC contribuíram para a
falência, e registos ao OCC, FDIC e Federal Reserve; a
revisão material (*material review*) do inspector-geral é
obrigatória para perdas do fundo acima de US$ 50 milhões, o
gabinete aceitou examinar a questão (ABA Banking Journal
citado) e nenhuma conclusão era pública à data do artigo.
Os números de corte de pessoal divergem entre as fontes
citadas (mais de 30% na carta de Warren; cerca de 25% no ABA
Banking Journal) — divergência registada. **(4)** Perímetro
da transferência: a First Citizens assumiu cerca de
US$ 4,5 bilhões de depósitos contra US$ 5,4 bilhões
reportados em 30 set; a diferença de cerca de US$ 900
milhões são certos depósitos *brokered* e outras contas
excluídas da transferência (comunicado da First Citizens
citado) — quem detém CDs via corretor não pode presumir que
está dentro do perímetro. Para o BankProof: a supervisão
identificou o problema anos antes e escalou restrições, mas
a perda só entrou nos números num trimestre; um objecto de
prova útil tem de tornar visíveis, antes desse trimestre, a
concentração por patrocinador/parte relacionada, o
financiamento *brokered* e a margem negativa persistente —
não apenas rácios de capital calculados sobre valores que
ainda não reconheceram a perda.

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
   prova de passivos pública e diária daria o mesmo sinal
   ao mercado, diariamente, com no máximo um dia de lag, sem esperar
   pela apuração mensal — e sem depender de a instituição declarar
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
15. **Quem paga a resolução tem de estar escrito antes da
    falha (round 291).** O depoimento do presidente do FDIC
    de 15 dez 2026 (bibliografia, round 291) expõe um buraco
    de desenho no regime norte-americano de stablecoins: a
    §11(g) do GENIUS Act sugere que o FDIC resolve um
    emissor que seja banco nacional não segurado, mas a lei
    não diz como a resolução é conduzida nem quem paga os
    seus custos — e o presidente do FDIC declara crítico
    que o DIF, pago pelas instituições seguradas, não
    financie a resolução de quem nunca contribuiu para ele,
    pedindo emenda técnica ao Congresso. É a mesma pergunta
    que o caso brasileiro deixou em aberto pelo outro lado:
    no FGC, a assistência discricionária anterior ao decreto
    (§12.8, item 12) gastou o fundo antes de qualquer
    liquidação, com a decisão tomada em informação privada.
    Nos dois regimes, o ponto frágil não é o teto da
    garantia — é a fronteira do fundo: quem pode sacar dele,
    em que evento, e com que publicidade. Uma prova pública
    contínua de passivos não decide essa fronteira, mas torna
    o saque observável em tempo real: se o balanço do fundo e
    os passivos cobertos fossem publicados e verificados, um
    financiamento de resolução fora do perímetro contributivo
    apareceria como movimento de números públicos, não como
    descoberta posterior em depoimento ou investigação. O
    desenho do BankProof deve, por isso, tratar o próprio
    fundo garantidor como mais um publicador provado — o seu
    balanço e os seus compromissos contingentes na mesma
    forma verificável que os passivos dos bancos segurados —
    e não apenas como o pagador silencioso no fim da cadeia.
16. **A meta do fundo é uma variável de política, não um
    invariante (round 301).** A análise do The Global
    Banker de 15 dez 2026 (bibliografia, round 301) mostra
    o FDIC a propor cortar prémios com o rácio de reserva
    em 1,50% — acima do mínimo legal de 1,35%, abaixo da
    meta de longo prazo de 2% que o aumento de 2023 devia
    perseguir "unless and until" ela fosse atingida — e com
    o próprio conselho autorizado a repor até 2 pontos base
    sem nova rulemaking, ou seja, a anular o corte por
    decisão interna. Pelos números citados, o corte adia a
    meta de 2031 para 2035 e a almofada acima do mínimo
    (~US$ 16 mil milhões, cálculo da fonte) é da ordem de
    nove falhas do tamanho do United Fidelity. Para o
    BankProof a lição é de modelação: publicar o saldo do
    fundo garantidor não basta, porque o mesmo saldo é
    "confortável" ou "fino" conforme a meta e a tabela de
    contribuições vigentes — e ambas mudam por decisão,
    não por aritmética. O objecto de prova do fundo deve
    comprometer, em cada publicação, o rácio, a distância
    ao mínimo legal, a meta declarada e a tabela de taxas
    em vigor, de modo que um corte de prémios antes da meta
    apareça como mudança verificável de parâmetros, e não
    como descoberta posterior em depoimento. É o espelho
    norte-americano do problema brasileiro do §12.9: lá o
    fundo publica tarde; aqui publica, mas a régua mexe.

## 12.9 Registo de frescor (dez/2026) — o fundo parado

O balancete mensal e o censo mensal do FGC estão **STALE desde
agosto/2026** (ver §12.3.3, rondas 34/44/55/65/75/85/95 — sete confirmações
consecutivas ao vivo, a última em 10/12/2026 22h38–22h51 UTC). O atraso
é de três meses e meio e cresce, num painel que por desenho fecha no
décimo dia útil do mês seguinte — é um atraso de publicação, não de
apuramento. **Regra de herança:** qualquer afirmação deste documento
que dependa de balancete ou censo do FGC posterior a ago/2026 herda
STALE; a divergência "ainda por pagar" (R$ 2,4 bi vs R$ 923,5 mi,
§12.6) fica em aberto até à próxima publicação do FGC. O documento
de indenizações "Indenizações Pagas e Recuperadas", publicado em
07/12/2026, foi **lido directamente na ronda 95** (Total Geral
61.108.595 atribuído às Despesas com Garantia Ordinária; ver
§12.6) — os outros três documentos de 07/12/2026 ("Liquidações —
Regime Especial", "Intervalo de Pagamento", "Clientes Indenizados —
Quantidade Paga") continuam sem leitura directa e ficam como item em
aberto para uma ronda futura.

## 12.10 A governança do FGC — posição do proponente, fora do núcleo técnico

**Estatuto desta secção (leitura obrigatória antes do conteúdo).**
O que segue é a **posição do proponente** (ScorpionCodeBr, idealizador do
projeto) sobre a governança do Fundo Garantidor de Créditos,
registada com a sua fundamentação completa. **Não é uma recomendação
do projeto nem do Conselho Consultivo.** O conselho adotou, por 7–0,
a formulação fraca: a posição fica registada como posição do
proponente, rotulada e fora do núcleo técnico (deliberação da fase 2,
consenso do conselheiro 7, §6.1). O paper (§8) carrega apenas uma
nota curta atribuída ao proponente — a fundamentação completa é esta
secção. Nada nesta secção é pré-requisito do BankProof: o feed
alimenta o FGC atual (associação privada) e alimentaria um FGC
governado pelo BCB com o mesmo artefato.

### 12.10.1 A posição

O fundo garantidor dos bancos deveria ser governado pelo banco
central e não por agentes privados — no caso brasileiro, o FGC
deveria ser governado pelo Banco Central do Brasil.

### 12.10.2 Os fatos (fundamentação: §12.5.2, §12.6, §12.8 itens 10–12)

1. **O FGC é uma associação privada sem fins lucrativos, mantida
   pelos bancos** (§12.2): criado em 1995; base legal — Resoluções
   CMN 4.222/2013 e 4.284/2013 (FGCoop); 239 instituições associadas
   (fim de 2025); mandato IADI *paybox plus* (paga garantias e faz
   operações de assistência). Não recebe dinheiro público: a Lei de
   Responsabilidade Fiscal veda o uso de recursos públicos para
   socorrer instituições do SFN.
2. **A governança já tem regras de independência — reforçadas em
   2026** (§12.5.2): Res. CMN 5.279/2026 (DOU de 23/01/2026),
   Conselho de Administração de 5 a 9 membros, sem controladores ou
   empregados de instituições financeiras; mandatos de até 3 anos,
   no máximo 6 consecutivos; quarentena remunerada de 6 meses, com
   multa de 12 vezes a última remuneração em caso de
   descumprimento; quórum de 2/3 para as excepcionalidades e para a
   antecipação de contribuições.
3. **O caso Master é o teste de estresse e o teste de governança ao
   mesmo tempo** (§12.6): assistência financeira de abril de 2025
   ao conglomerado Master (letras financeiras, saldo de R$ 5,7 bi
   em dez/2025); liquidações extrajudiciais em 18/11/2025; provisão
   de R$ 40,6 bi no fim de 2025; R$ 54,8 bi desembolsados;
   antecipação de 60 contribuições, R$ 32,2 bi recebidos entre 23 e
   25 de março de 2026. A cauda não coberta é de ~R$ 50 bi de
   dívidas sem ressarcimento, contra R$ 54,8 bi pagos (§12.8
   item 11).
4. **A crise de governança de dezembro de 2026** (§12.6): em
   02/12/2026, a revista *piauí* revelou que o diretor-presidente
   do FGC desde 2019, Daniel Lima (mandato 2025–2028), manteve
   contacto frequente com o fundador do Banco Master, Daniel
   Vorcaro, entre 2023 e novembro de 2025 (452 mensagens de
   WhatsApp, 52 chamadas, cerca de dez encontros privados) e teria
   orientado o banco sobre questões estratégicas e sobre operações
   de assistência financeira em meio ao agravamento da crise. Em
   04/12/2026, o Conselho de Administração determinou a abertura de
   uma **investigação interna, sob a supervisão de profissionais
   externos independentes**, e recomendou o afastamento preventivo
   do diretor-presidente, que aceitou; um conselheiro assumiu
   interinamente a presidência. **Até 10/12/2026, não há
   resultado da investigação nem prazo anunciado (round 85).** Nada disto é
   uma conclusão de irregularidade: a investigação está em curso e
   o afastamento é preventivo. O ponto para o BankProof (§12.8
   item 12) é que a assistência financeira — a decisão
   discricionária de socorrer uma instituição antes do decreto — é
   o ponto do regime em que a confiança depende de pessoas, não de
   regras.
5. **O FGC está sem publicar nada há 3,5 meses** (§12.9): o
   ficheiro de demonstrações mais recente continua a ser o de
   agosto de 2026 e o relatório mais recente é o Semestral 2026
   (11/09/2026; PL R$ 125,1 bi, liquidez R$ 115,9 bi). O fundo que
   pagou R$ 54,8 bi num caso está, no meio da maior crise de
   governança da sua história, sem publicar balancete nem censo
   desde agosto. A transparência do segurador é, hoje, pior que a
   transparência que o BankProof exigiria dos segurados.
6. **O regime já se move na direção de dados correntes e
   auditáveis** (§12.5.2, §12.8 item 10): Res. CMN 5.279/2026,
   art. 11, parágrafo único, do Estatuto — compartilhamento FGC–BCB
   de informações para monitorar o risco das associadas e calcular
   a suficiência de liquidez do FGC; avaliação, a qualquer tempo,
   pelo FGC ou por terceiros contratados, dos sistemas e controles
   das associadas; divulgação ao público de relatórios consolidados
   por associada sobre os instrumentos garantidos. A Res. BCB
   551/2026 liga a antecipação de contribuições ao compulsório. O
   tubo de dados entre BCB e FGC já existe por norma; o que falta é
   a camada de verificação pública.

### 12.10.3 O diagnóstico que o conselho mantém

O conflito de interesse estrutural é real: os segurados governam o
segurador. A crise de dezembro de 2026 é a demonstração empírica de
que a proximidade entre segurador e segurado é o ponto fraco do
regime. E a transparência do fundo — sem publicar nada há 3,5 meses,
no meio da crise — é inaceitável para a instituição que pagou
R$ 54,8 bi. O remédio de primeira ordem, na leitura do conselho, é a
transparência e a verificação pública: se o passivo, a cobertura e o
preço do risco estivessem publicados e verificados, a assistência
teria de ser justificada contra números públicos — e a proximidade
entre segurador e segurado deixaria de ser o canal por onde a
informação circula (§12.8 item 12).

### 12.10.4 A correção factual sobre o precedente invocado: a FDIC não é governada pelo Federal Reserve

A FDIC é uma **agência pública independente** dos Estados Unidos —
12 U.S.C. § 1812 — que é ao mesmo tempo seguradora, supervisora e
liquidante (*receiver*). **Não é governada pelo Federal Reserve.**
O precedente que a posição do proponente invoca é, portanto, um
precedente de **governança pública**, não de governança pelo banco
central — e o paper não pode citá-lo como precedente de governança
pelo banco central. O que o precedente mostra: um fundo governado
pelo Estado, com poderes de supervisão e de liquidação concentrados,
paga mais depressa e não depende da lista do liquidante — porque a
FDIC *é* o liquidante e já tem os dados; a governança pública elimina
o conflito de interesse estrutural do modelo brasileiro e a distância
entre quem tem os dados (o supervisor) e quem paga (o fundo). O que o
precedente não mostra: a FDIC tem *backstop* de empréstimo do Tesouro
e o Brasil veda-o por lei (LRF); e a FDIC concentra supervisor +
segurador + liquidante, enquanto o Brasil separou deliberadamente
essas funções — concentrar tudo no BCB elimina a separação de poderes
que hoje permite que o FGC audite sistemas das associadas *como
contraparte*, não como supervisor.

### 12.10.5 A pergunta aberta: não há precedente direto conhecido

**Existe algum precedente internacional de um fundo de seguro de
depósitos governado *diretamente* pelo banco central?** Até
09/12/2026, o conselho não conhece nenhum — e esta secção não inventa
nenhum. Se não existir precedente direto conhecido, a posição
registada nesta secção **não tem precedente direto conhecido**: é uma
proposta de desenho institucional sem caso de referência, a estudar
com as condições da §12.10.6. A ausência de precedente não refuta a
posição, mas impede que ela seja apresentada como prática
estabelecida.

### 12.10.6 As três condições — anexas como condições para a posição virar recomendação

A posição do proponente só poderia tornar-se recomendação do projeto
se as três condições seguintes estiverem resolvidas — nenhuma delas
está:

1. **Financiamento compatível com a LRF:** regra estatutária de
   financiamento que responda quem paga quando o fundo fica curto.
   Governar pelo BCB sem resolver o financiamento é mudar o
   organograma sem mudar o balanço — e governar pelo BCB *com*
   *backstop* público exigiria mudar a Lei de Responsabilidade
   Fiscal, uma decisão legislativa, não uma decisão do conselho nem
   do BCB.
2. **Separação de poderes dentro do BCB:** desenho que separe
   supervisão, seguro e pagamento em instâncias e
   responsabilidades distintas. Um BCB que é ao mesmo tempo
   supervisor, segurador e pagador é um BCB que audita a si mesmo
   quando a supervisão falha — o mesmo problema de auto-testemunha
   que o BankProof combate, uma camada acima. O desenho não existe.
3. **Transparência pública obrigatória do fundo:** publicações em
   dia, com a mesma regra de frescor que o BankProof exige dos
   bancos (§12.9). Um fundo governado pelo BCB que continuasse sem
   publicar há 3,5 meses teria trocado o governador sem tocar no
   problema.

### 12.10.7 Por que não é recomendação do projeto (três razões)

1. **Incoerência estratégica com a rota de adoção (R12).** O caminho
   de adoção aprovado depende do FGC como **mandante contratual**
   (Res. CMN 5.279/2026). Recomendar a transferência da governança
   do FGC para o BCB enquanto se pede ao FGC que mande o sistema é
   pedir ao mandante que se demita.
2. **O nexo causal não está estabelecido.** A investigação interna
   está em curso, sem resultado nem prazo, e recomendar a mudança
   como resposta ao caso Master seria afirmar que a forma privada
   **causou** a assistência de abril de 2025 — afirmação que nenhuma
   fonte do projeto sustenta.
3. **A captura transfere-se, não se elimina.** O caso Master atingiu
   a supervisão do próprio BCB (o ex-diretor de Fiscalização e a
   ex-chefe do Departamento de Supervisão Bancária foram
   afastados); transferir a governança transfere o ponto de
   captura — a variável que importa é **quem vê os números**. E uma
   conclusão normativa institucional num paper técnico de
   `q-fin.RM` convida o leitor a julgar o paper pela tese
   institucional e a rejeitá-lo por ela.

### 12.10.8 Condição de reabertura

**Se a investigação interna do FGC concluir irregularidade com nexo
causal na assistência de abril de 2025 (caso Master/Daniel Lima), a
decisão reabre-se** — e a recomendação explícita (a transferência da
governança do FGC para o BCB, com as condições da §12.10.6) passa a
ser a posição a defender. Até lá, a posição fica registada como
posição do proponente, nos termos desta secção. A reabertura exige a
conclusão da investigação, não a sua abertura nem o afastamento
preventivo — que, por si, não é conclusão de irregularidade.

### 12.10.9 Rejeição expressa: a retirada da cobertura do FGC como sanção

A retirada da cobertura do FGC como sanção por não-publicação ou por
veredicto adverso fica **rejeitada**. A consequência da recusa é um
sinal com preço (lista pública de não-publicantes, precificação pelo
mercado e pelos subscritores), não a retirada da garantia dos
depositantes — que puniria os depositantes pelo incumprimento do
banco.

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
  2026 no sítio nesta data): elegíveis R$ 5,788 bi;
  cobertos R$ 2,774 bi (~47,9%); contas 640.904.151 (soma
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

## Bibliografia — adições, round 85 (10 dez 2026)

- Fundo Garantidor de Créditos (FGC). Página "Publications and
  statistics", **verificada ao vivo em 10 dez 2026, 12h38–12h47
  UTC** (fgc.org.br): balanço mensal mais recente continua
  agosto/2026 (ficheiro "202608-demonstracoes-financeiras_eng",
  activo total R$ 160.774.591 mil, património líquido
  R$ 129.416.007 mil; publicado no sítio a 27 out 2026, 15h48);
  censo mensal continua na base 08/2026 (elegíveis R$ 5,788 bi;
  cobertos R$ 2,774 bi; 179 instituições); nenhum documento
  publicado em 9 ou 10 dez 2026 (busca ampla por "fgc": 693
  resultados; item mais recente na 1ª página o manual FGC 303
  V1.16, de 02/12/2026, 10h47); documentos de indemnizações de
  7 dez 2026, 14h22, continuam sem pré-visualização (Versão 1.0
  em todos; trechos novos: linha "Total Geral" completa e
  "Quantidade Paga 2.142.114"; o valor 61.108.595 continua sem
  atribuição de coluna e não é usado). Sexta confirmação
  consecutiva do atraso de publicação (rondas 34, 44, 55, 65,
  75, 85). Ressalva: a busca do sítio não oferece ordenação por
  data nem filtro por período.
- FIDC News. "171 FIDCs tinham o BMP entre os maiores cedentes
  e a Anbima mira o rótulo 'Outros'", 09/12/2026, 11h57 UTC
  (**lido directamente**): levantamento de Beni Akstein (Oriz)
  — 171 fundos com empresas do BMP entre os nove maiores
  cedentes, 30 com ≥90% dos direitos creditórios; sector de
  FIDCs com património de R$ 952,7 bilhões em outubro, 4.282
  fundos (NeoFeed), captação de R$ 101 bilhões até outubro,
  +41,8% (BP Money); Ironwood Consig Multi I, Storrberg e
  Saque FGTS suspenderam compras de novos créditos e
  amortizações; Anbima abriu audiência pública a 18 nov 2026
  sobre a classificação dos FIDCs pela natureza económica do
  recebível, contribuições até 18 dez 2026, regras finais
  esperadas em 2027; informes mensais da CVM por segmento
  económico dificultam identificar exposição a um mesmo devedor
  em fundos diferentes (Alfredo Marrucho, Uqbar); Res. BCB 609
  reforça as exigências de informação sobre os activos dessas
  estruturas.
- UOL Economia. "Liquidação da BMP trava operações de fundos e
  põe pagamentos em risco", 7 de dezembro de 2026 (excertos da
  busca; o detalhe por fundo não constava da ronda 75):
  Solfácil VII R$ 728,4 milhões, 87,5% do património líquido;
  Solfácil II R$ 77 milhões, 95,9% do património; TKO I
  R$ 162,9 milhões, 99,8% do património líquido da Classe A;
  nos dois fundos da Solfácil, os pagamentos dos devedores não
  passam pela BMP (Genial; Angá); Solfácil VII suspendeu a 7
  dez a compra de novos créditos endossados pela BMP.
- Federal Deposit Insurance Corporation (FDIC). *BankFind
  Suite: failures*, API consultada directamente em 10 dez 2026,
  ~09h40 -03: 7 falências em 2026, nenhuma em dezembro; custos
  com referência a 30 set 2026 (seis falências, total
  US$ 242,3 mi); United Fidelity Bank FSB sem custo no registo
  (activos US$ 5.915,5 mi; depósitos US$ 5.369,7 mi); índice da
  API criado em 07/12/2026 (o mesmo da ronda 75).
- impostoirpf.com.br (06/12/2026) — **não usado**: rotula
  R$ 115,9 bi como "patrimônio" do FGC; é a liquidez em
  30 jun 2026 (património líquido: R$ 125,1 bi, Relatório
  Semestral 2026).
- Fundo Garantidor de Créditos (FGC). "Indenizações Pagas e
  Recuperadas - P (2).pdf", actualizado em 04.12.2026,
  publicado no sítio a 07/12/2026, 17h22 UTC; lido
  directamente em 10 dez 2026 (round 95): Total Geral
  61.108.595 | 4.193.160 | (5.741.325) | (175.373) |
  (2.118.078) | 57.267.644 (R$ mil; Despesas com Garantia
  Ordinária | DPGE | Ativos Recuperação | Créditos
  Recebíveis | Créditos Perdidos | Saldo em 30.09.2026);
  Banco Master 29.124.450; Banco Master de Investimento
  11.317.492; Letsbank 184.773; Will Bank 6.069.853; Banco
  Pleno 4.842.071; Simpala CFI 635.274.
- Fundo Garantidor de Créditos (FGC), página "Publications
  and statistics" — verificação ao vivo em 10 dez 2026,
  22h38–22h51 UTC (round 95, sétima confirmação
  consecutiva): balanço mensal mais recente agosto/2026
  (ficheiro 202608; activo total R$ 160.774.591 mil;
  património líquido R$ 129.416.007 mil); setembro/2026
  inexistente (URL directa 404); censo base 08/2026
  (elegíveis R$ 5,788 bi; cobertos R$ 2,774 bi; 179
  instituições); nenhum documento de 9 ou 10 dez 2026.
- Inforex. "O efeito BMP nos FIDCs: Anbima quer dar fim à
  categoria 'outros' nos fundos de crédito", lido
  directamente em 10 dez 2026 (round 95): confirma Oriz
  (171 fundos; 30 com ≥90%) e Vitrify (105 operações,
  R$ 8,1 bi, 63 com a BMP como depositário); sector ~R$ 952
  bi em outubro (Uqbar); BMP no recebimento/repasse das
  parcelas nos três fundos suspensos; Solfácil R$ 805,4 mi;
  BC: estoque de FIDCs e debêntures cresce mais rapidamente
  que o crédito bancário.
- Federal Deposit Insurance Corporation (FDIC). *BankFind
  Suite: failures*, API consultada directamente em 10 dez
  2026, ~19h40 -03 (round 95): 7 falências em 2026, nenhuma
  em dezembro; custos com referência a 30 set 2026 (seis
  falências, total US$ 242,3 mi); United Fidelity Bank FSB
  sem custo no registo (activos US$ 5.915,5 mi; depósitos
  US$ 5.369,7 mi); índice da API criado em 07/12/2026 (o
  mesmo da ronda 85).
- PodEmFocoNews (10/12/2026, consultado na round 95) —
  **não usado**: detalhe da defesa de Daniel Lima (contacto
  com instituições em dificuldade como parte da gestão de
  crise); defesa do próprio visado via fonte secundária.

## Bibliografia — adições, round 105 (11 dez 2026)

- Consultor Jurídico (ConJur). "Fachin devolve relatoria de
  inquérito do caso Master a André Mendonça", 10 dez 2026
  (conjur.com.br): devolução da relatoria em 10/12; relatório
  complementar da PF entregue em 9/12 com "insuficiência de
  elementos que demonstrem fato de aparente relevância penal"
  quanto a Mendonça; decisão na Petição 16.704.
- UOL Notícias. "Fachin envia à PGR relatórios da PF sobre
  quatro ministros do STF", 10 dez 2026
  (noticias.uol.com.br): relatórios sobre Mendonça, Moraes,
  Nunes Marques e Toffoli enviados à PGR em 10/12; autos sob a
  Presidência desde 12 set 2026 voltam a Mendonça.
- Times Brasil | CNBC. "Fachin devolve investigação do Master
  a Mendonça", 10 dez 2026 (timesbrasil.com.br): decisão na
  Petição 16.704 restitui a Petição 15.556 e incidentes;
  véspera do fim do prazo de 90 dias; plenário mantém as
  Petições 16.662 e 16.704; PF enviou novos elementos em
  9 dez 2026 após pedido de complementação da PGR de 30 nov.
- UOL Economia. "Câmara do DF aprova projeto que autoriza
  federalizar ou privatizar BRB", 10 dez 2026
  (economia.uol.com.br): aprovação na noite de 9/12 por 17 a 7;
  prioridade à federalização; venda direta sem licitação com
  avaliação independente; segundo turno da mudança na Lei
  Orgânica marcado para 21 dez 2026.
- Câmara Legislativa do DF, via 360fatos. "CLDF aprova
  proposições relacionadas à transferência do controle
  acionário do BRB", 10 dez 2026 (360fatos.com.br): PELO
  23/2026 aprovada em primeiro turno por 17 a 7; PL 2.551/2026
  aprovado em dois turnos e redação final, segue para sanção;
  preservação integral dos empregos dos concursados.
- Daily Journal. "Caso Banco Master", actualizado a 11 dez
  2026 (dailyjournal.news, lido directamente): estado do caso
  em 11/12; PGR com dez dias para pedir inquérito ou
  arquivamento quanto aos relatórios sobre ministros; recesso
  do STF a partir de 20 dez. Usado só como índice de estado,
  com os factos confirmados nas fontes acima.
- Federal Deposit Insurance Corporation (FDIC). *BankFind
  Suite: failures*, API consultada directamente em 11 dez 2026,
  ~05h40 -03: 7 falências em 2026, nenhuma em dezembro; custos
  com referência a 30 set 2026 (seis falências, total
  US$ 242,3 mi); United Fidelity Bank FSB sem custo no registo
  (activos US$ 5.915,5 mi; depósitos US$ 5.369,7 mi); índice da
  API criado em 07/12/2026 (o mesmo das rondas 85 e 95) — sem
  alteração.

## Bibliografia — adições, round 115 (11 dez 2026)

- SEDEP. "TJ/DFT estende medidas cautelares a ex-diretores do
  BRB em ação sobre o Banco Master", 11 dez 2026 (sedep.com.br,
  lido directamente em 11 dez 2026): 1ª Turma Cível do TJDFT,
  processo nº 0757569-38.2026.8.07.0000; extensão das
  restrições patrimoniais a quatro ex-diretores (Renajud, CNIB,
  B3/CVM), afastamento do teto de R$ 1 milhão, bloqueio via
  Sisbajud do ex-presidente, indisponibilidade de seis imóveis;
  cabe recurso.
- Rádio Corredor (Redação). "BRB à venda? Veja como votou cada
  distrital na CLDF", 9 dez 2026, actualizado em 11 dez 2026
  (radiocorredor.com.br, lido directamente): lista nominal
  oficial da Agência CLDF (17 a 7 nas duas propostas); pedido
  do MPTCU de 7 dez 2026 de liminar para suspender as
  negociações Caixa–BRB (CNN Brasil, 8 dez 2026; O Globo,
  9 dez 2026 — TCU só após o recesso); sanção do PL 2.551/2026
  não publicada no DODF até às 10h de 11 dez 2026 (DODF
  nº 228, edição extra nº 139-A e nº 229 verificados);
  comprador pode assumir dívidas ou capitalizar o BRB; acordo
  de confidencialidade BRB–Caixa sem proposta anunciada (g1).
- Federal Deposit Insurance Corporation (FDIC). *BankFind
  Suite: failures*, API consultada directamente em 11 dez 2026,
  ~15h40 -03: última falência United Fidelity Bank FSB,
  27 nov 2026, custo ainda null no registo; 7 falências em
  2026, nenhuma em dezembro; índice da API criado em
  07/12/2026 (o mesmo das rondas 85/95/105) — sem alteração,
  registado como re-verificação, não como fato novo.

## Bibliografia — adições, round 125 (12 dez 2026)

- Agora Brasília (Marcelo Menezes, editor-chefe). "Transferência
  do BRB: projeto de Celina Leão avança", 11 dez 2026, 13h46 -03
  (agorabrasilia.com, lido directamente em 12 dez 2026): CLDF
  publicou em 11 dez a redação final do PL 2.551/2026; DF pode
  manter participação minoritária; contrapartida pode incluir
  aporte de capital, suporte à liquidez ou assunção de dívidas;
  preservação de empregos dos concursados como condição da
  operação (antes: "sempre que possível"); avaliação
  independente e autorização do Banco Central exigidas.
- Times Brasil | CNBC. "BRB recebe aval para possível
  federalização ou privatização", 10 dez 2026
  (timesbrasil.com.br): fato relevante do BRB de 10 dez 2026
  confirmando a aprovação do PL 2.551/2026 pela CLDF (17 a 7),
  sem conclusão de operação.
- Federal Deposit Insurance Corporation (FDIC). *BankFind
  Suite: failures*, API consultada directamente em 12 dez 2026,
  ~00h45 -03: 7 falências em 2026, nenhuma em dezembro; última
  United Fidelity Bank FSB, 27 nov 2026, custo ainda null no
  registo; índice da API criado em 07/12/2026 — sem alteração,
  registado como re-verificação, não como fato novo.

## Bibliografia — adições, round 135 (12 dez 2026)

- Comissão de Valores Mobiliários (CVM). "Registros Suspensos —
  Suspensão de Registro", posição em sábado, 12 de dezembro de
  2026 (sistemas.cvm.gov.br, lido diretamente em 12 dez 2026):
  BRB Banco de Brasília S.A. entre as 12 empresas com registro de
  companhia aberta suspenso por atraso superior a 12 meses na
  obrigação de prestar informações; início da situação
  23/11/2026; negociações vedadas em bolsa e balcão.
- Investidor10. "CVM suspende registro do BRB (BSLI4) e ações
  ficam sem negociação na B3", 23 nov 2026 (excertos da busca):
  suspensão pela SEP com base na Resolução CVM 80; regime
  especial na B3 desde 31 ago 2026; vale para todas as emissões;
  Ambipar, Environmental ESG, K-Infra e Refit suspensas na mesma
  data.
- EBC. "BSLI3: o que muda com a suspensão do BRB pela CVM",
  nov 2026 (excertos da busca): art. 57 da Resolução CVM 80;
  último resultado divulgado, 1º semestre de 2025; pendentes o
  3º trimestre de 2025, as demonstrações anuais de 2025 e os
  trimestres de 2026; contas, poupança e CDBs seguem sob BCB e
  FGC.
- Brasil Inovador. "BRB tem venda ou federalização aprovada pela
  CLDF para sanar perdas bilionárias com o Banco Master",
  ~11 dez 2026 (brasilinovador.com.br, lido diretamente em
  12 dez 2026): cronologia com a suspensão do registro pela CVM
  em novembro de 2026 por atraso superior a 12 meses no balanço
  de 2025.
- Seu Crédito Digital. "CVM suspende registro do BRB e ações
  ficam bloqueadas", nov 2026 (excertos da busca): suspensão não
  encerra as atividades bancárias; BRB afirmou continuar
  operando normalmente.
- A Nevasca. "Caso Master volta a Mendonça, e PGR pede
  investigação de instituto fundado por ele", 12 dez 2026
  (anevasca.com.br, lido diretamente): em 11 dez 2026 Dino
  acolheu parecer de Gonet (2 dez) e enviou a Fachin o pedido da
  PGR de investigação do Instituto Iter; Fachin seguirá o rito
  até o plenário, sem cogitar mudar a relatoria até lá; STF
  retirou de pauta do plenário virtual o julgamento da prisão
  preventiva de Augusto Ferreira Lima (marcado até 18 dez), que
  passa a Mendonça e à Segunda Turma. Síntese de Agência Brasil,
  Gazeta do Povo, O Tempo, O Povo, Revista Fórum e Brasil 247.
- Federal Deposit Insurance Corporation (FDIC). *BankFind
  Suite: failures*, API consultada diretamente em 12 dez 2026,
  ~10h40 -03: 7 falências em 2026, nenhuma em dezembro; última
  United Fidelity Bank FSB, 27 nov 2026, custo ainda null no
  registro; índice da API criado em 07/12/2026 — sem alteração,
  registrado como re-verificação, não como fato novo.

## Bibliografia — adições, round 145 (12 dez 2026)

- Folha de S.Paulo. "Fachin não descarta retomar análise de
  caso Moraes na próxima semana, mas aponta pendências",
  declarações de 11 dez 2026, publicado 12 dez 2026
  (via kiosknews.app, lido diretamente): sem assegurada a
  pauta do dia 17; vista de Dino até 23h59 de 16 dez;
  PGR recebeu o material em 11 dez; um relatório com cerca
  de 220 páginas; três relatórios (Moraes, Toffoli, Nunes
  Marques) em tramitação simultânea.
- Leo's Journal. "Edição nº 53, sábado, 12 de dezembro de
  2026" (leodots.com, lido diretamente), com dados de
  O Globo (coluna de Lauro Jardim) e Agência Brasil:
  intenção de pautar para quarta-feira, 16 dez, dependente
  da devolução da vista; prazo de 90 dias vencendo em
  15 dez (diverge da Folha); placar parcial 4 a 3 contra
  juntar os casos; nota de Mendonça chamando o pedido
  sobre o Iter de "mais uma tentativa de intimidação".
- Perennial Intelligence. "United Fidelity Bank failure
  distorts multifamily risk", 9 dez 2026
  (perennialmarkets.com, lido diretamente), citando análise
  do Commercial Real Estate Finance Council (CREFC,
  divulgada 8 dez 2026), Trepp e Atrium Data: quase 90% do
  aumento trimestral de multifamiliares inadimplentes/
  non-accrual (US$ 2,14 bi de US$ 2,39 bi); ~1,13% excluído
  o banco; charge-offs US$ 362,5 mi; prejuízo US$ 246,9 mi;
  Tier 1 US$ 640,4 mi → US$ 367,7 mi; ~94% dos saldos ligados
  a dois grupos patrocinadores.
- Zona de Defesa (Carlos Alvarenga). "Flávio Dino encaminha
  pedido da PGR para investigar o Instituto Iter", 11 dez
  2026, atualizado 12 dez 2026 15h01 -03 (zonadedefesa.com.br,
  lido diretamente): reunião de 14 mar 2025, opção de compra
  de 4% em 17 abr 2025 sem pagamento comprovado, R$ 3,98 mi
  sob escrutínio (R$ 3,25 mi ligados ao Master); sem
  atribuição de crime a Mendonça segundo PF/MPF; negativas
  dos citados registadas.
- Buscas de re-verificação (12 dez 2026, noite): nenhuma
  sanção do PL 2.551/2026 localizada (última fonte, 11 dez,
  ainda expectativa); nenhuma liquidação nova do BC desde
  04/12 (BMP ×2 e Conta Pronta, já registadas); lista de
  falências FDIC via fonte secundária datada de 12 dez 2026:
  7 em 2026, última United Fidelity em 27 nov, nenhuma em
  dezembro — re-verificação, não fato novo.

## Bibliografia — adições, round 155 (13 dez 2026)

- g1. "Fachin vai consultar ministros para decidir se retoma
  julgamento de questão de ordem sobre Master", 11 dez 2026,
  11h35 (lido directamente via republicação em
  botecosertanejo.atmun.com, 13 dez 2026): prazo de 90 dias da
  vista terminando automaticamente na segunda-feira, 14 dez
  (terceira data nas fontes, contra 15 dez e 23h59 de 16 dez);
  Fachin consultaria os colegas e indicou aguardar a PGR, sem
  prazo, o que levaria a questão para 2027; negativas dos
  ministros citados registadas.
- AInvest. "The $1.83 Billion Bank Failure Was a Concentration
  Story", 11 dez 2026 (ainvest.com, lido directamente):
  cronologia supervisória do United Fidelity (consent order do
  OCC de 31 out 2023 com alavancagem mínima de 9%; acordo do
  Federal Reserve de jun 2024; directiva de acção correctiva
  de 17 set 2026 emendada em 29 set; fecho 59 dias depois);
  carteira multifamiliar de US$ 51 mi (2020) a US$ 3,01 bi
  (2022) financiada por depósitos brokered, margem negativa
  por 13 trimestres (Energy News Beat citado); quatro cartas
  de Warren no início de dez 2026; revisão material obrigatória
  do inspector-geral acima de US$ 50 mi, aceite, sem conclusão
  pública; cortes de pessoal divergentes entre fontes
  (>30% vs ~25%); cerca de US$ 900 mi de depósitos fora do
  perímetro da transferência (First Citizens citado).
- Buscas de re-verificação (13 dez 2026, madrugada): nenhuma
  sanção do PL 2.551/2026 localizada (fontes mais recentes de
  10 dez ainda tratavam a sanção como passo pendente, com
  2º turno da PELO 23/2026 previsto para 21 dez); FDIC com
  7 falências em 2026, nenhuma em dezembro (fontes secundárias
  de 11–12 dez); números de pagamento do FGC sem alteração nas
  fontes consultadas — re-verificação, não fato novo.

## Bibliografia — adições, round 165 (13 dez 2026)

- International Association of Deposit Insurers (IADI).
  *Deposit Insurance in 2026 — Global Trends Report*.
  Março de 2026 (iadi.org/uploads/IADI-2026-Global-Trends-
  Report.pdf, lido directamente em 13 dez 2026): Annual
  Survey 2025, 114 seguradores, dados geralmente de
  dez/2024, tendências na subamostra VIDA de 93; *paybox*
  29% (2013) → 14% (2024), *paybox plus* metade;
  envolvidos em resolução 67% → 82%, autoridade de
  resolução 37%; início de reembolso em até sete dias
  33% → 70%, em até três dias 37%; acesso prévio aos
  registos dos depositantes 72% vs. 64% em sete dias;
  cobertura média pouco acima de 40% do valor elegível,
  54% dos depósitos elegíveis e 96% dos depositantes
  totalmente cobertos na agregação global; fundos *ex
  ante* US$ 404 bilhões (2024), 2,5% dos depósitos
  segurados; prémios diferenciados por risco 43% → 62%;
  *backstop* público em 72%. Aviso do relatório: maior
  cobertura geográfica e revisões explicam desvios face a
  edições anteriores.
- Hüpkes, Eva (secretária-geral da IADI). *Remarks: 17th
  Islamic Financial Services Board Summit*. IADI,
  fev/2026 (iadi.org/2026/02/remarks-17th-islamic-
  financial-services-board-summit/, lido directamente):
  Princípios Centrais revisados de 2025 — 18 princípios
  (segurador 2–10, sistema 11–18); novo Princípio 4
  (continuidade de negócios); Princípio 11 (preparação e
  simulações de crise); Princípio 14 (continuidade de
  acesso aos depósitos); Princípio 15 (maioria reembolsada
  em até sete dias úteis, critério adicional de três
  dias); Princípio 16 (uso do fundo em resolução com
  teto do custo de liquidação e pagamento e auditoria
  independente *ex post*).
- Buscas de re-verificação (13 dez 2026, manhã): nenhuma
  sanção do PL 2.551/2026 localizada (fontes de 10 dez
  ainda tratavam a sanção como pendente; 2º turno da
  PELO 23/2026 previsto para 21 dez, uma fonte diz
  23 dez); vista de Dino/Fachin/PGR sem fato posterior
  a 11–12 dez nas fontes consultadas; FDIC/United
  Fidelity sem conclusão pública do inspector-geral e
  custo ainda US$ 1,83 bi nas fontes — re-verificação,
  não fato novo.

## Bibliografia — adições, round 175 (13 dez 2026)

- Prudential Regulation Authority (PRA). *CP18/26 –
  Depositor Protection and further Financial Services
  Compensation Scheme (FSCS) related policy changes*.
  Bank of England, dez 2026 (bankofengland.co.uk/
  prudential-regulation/publication/2026/december/
  depositor-protection-and-further-fscs-related-policy-
  changes-consultation-paper, lido diretamente em 13 dez
  2026): FSCS financiado *ex post* ("pay as you go");
  proposta de dobrar o teto anual de levy de £1,5 bi para
  £3 bi (depósitos protegidos £976 bi → £1.896 bi desde
  abr/2013; ajuste proporcional £2,91 bi); custos médios
  de compensação de £5 mi/ano em cinco anos; adiamento de
  levy até um ano prorrogável, juros Bank Rate + 2%;
  escopo estendido a *credit unions*, autoridades públicas
  não pequenas e THB de instituições de caridade
  registadas (doação/legado único ≥ £120.000); respostas
  até 8 mar 2027, regras finais no 1º sem/2027, aplicação
  proposta em 1 jul 2027 com atualização dos ficheiros
  SCV; limite de proteção de £120.000 desde 2025 citado
  na CP.
- Atlas by Pimlico. "PRA proposes doubling FSCS levy limit
  to £3bn and widening depositor cover", 8 dez 2026
  (atlas.pimlicosolutions.com, lido diretamente):
  resumo concordante da CP18/26 usado para localizar a
  fonte primária.
- BankRegWire. "The FDIC's June 30 Proposals"
  (bankregwire.com/fdic-june-2026-rulemaking-package.html,
  lido diretamente; status verificado pela fonte em
  10 dez 2026 contra o Federal Register e a reunião do
  conselho da FDIC de 10 dez): RIN 3064-AG27
  (*assessments*/RRA), AG21 e AG30 sem regra final até
  10 dez; *designated reserve ratio* mantido em 2% para
  2027 em 20 nov 2026 (91 FR 75323, citado); proposta
  Part 370 (RIN 3064-AG35, 91 FR 69642) com comentários
  prorrogados até 3 fev 2027 (91 FR 77014, citado).
- Buscas de re-verificação (13 dez 2026, tarde): nenhuma
  sanção do PL 2.551/2026 localizada (fontes de 10 dez
  ainda tratavam a sanção como pendente; 2º turno da
  PELO 23/2026 previsto para 21 dez, uma fonte diz
  23 dez); STF/Master sem fato posterior a 11–12 dez
  além de matéria de 13 dez 13h00 (Gazeta do Paraná)
  que reembala fatos já registados (recesso em 20 dez,
  PGR sem prazo); FDIC/United Fidelity sem conclusão
  pública do inspector-geral e custo ainda US$ 1,83 bi;
  números do FGC (R$ 54,8 bi pagos, 98,89% do Master)
  já estavam nos docs — re-verificação, não fato novo.

## Bibliografia — adições, round 185 (13 dez 2026)

- Federal Deposit Insurance Corporation (FDIC). *FDIC Board
  Approves Final Rule Implementing the GENIUS Act*. Press
  release, 10 dez 2026 (fdic.gov/news/press-releases/2026/
  fdic-board-approves-final-rule-implementing-genius-act,
  lido diretamente em 13 dez 2026): regra final do GENIUS
  Act para instituições supervisionadas pela FDIC, emissão
  de *payment stablecoins* por subsidiárias; reservas de
  stablecoins sem seguro *pass-through* aos detentores;
  depósitos tokenizados que satisfaçam a definição legal de
  "deposit" tratados como os demais depósitos; vigência
  18 jan 2027, coincidindo com a da lei.
- Sullivan & Cromwell LLP. *FDIC Clarifies Treatment of
  Tokenized Deposits and Stablecoin Reserve Assets*. Memo,
  dez/2026 (sullcrom.com/insights/memo/2026/December/FDIC-
  Clarifies-Treatment-Tokenized-Deposits-Stablecoin-Reserve-
  Assets, lido diretamente): neutralidade tecnológica
  expressa; desenhos *account-based* e *instrument-based*;
  não *pass-through* para reservas de qualquer stablecoin;
  limite-padrão US$ 250.000 agregado aos depósitos
  corporativos do emissor; clarificações futuras sinalizadas.
- TechTimes. "Stablecoins Are Not FDIC Insured, Final Rule
  Confirms: Issuer Reserves Share One $250,000 Limit",
  11 dez 2026 (techtimes.com, lido diretamente): proposta de
  abr/2026; proibição de comercializar stablecoin como
  segurada; testemunho de Travis Hill de 1 dez 2026 sobre a
  secção 11(g) e o DIF; reservas 1:1, teto de 40% por
  contraparte, relatório mensal examinado, resgate em dois
  dias úteis, capital inicial de US$ 5 milhões — detalhes
  via fontes citadas pela matéria, texto primário da regra
  não lido nesta ronda.
- Buscas de re-verificação (13 dez 2026, noite): nenhuma
  sanção do PL 2.551/2026 localizada (fontes de 10 dez ainda
  tratam a sanção como pendente; 2º turno da PELO 23/2026
  em 21 dez, uma fonte 23 dez); números do FGC (R$ 54,8 bi,
  98,89%) e DIF Q3/2026 (US$ 163,5 bi, 1,50%) já nos docs —
  re-verificação, não fato novo. Página da Basisway sobre a
  regra não rendeu conteúdo na leitura direta; não citada
  como lida.

## Bibliografia — adições, round 195 (14 dez 2026)

- Fintech News. "FDIC Stablecoin Rule Ends Pass-Through
  Deposit Insurance", atualizado 13 dez 2026
  (fintechnews.one/article/fdic-stablecoin-rule-ends-pass-
  through-deposit-insurance, lido diretamente em 14 dez
  2026): publicação como FIL-79-2026; resgate em dois dias
  úteis após pedido + *onboarding* concluído + requisitos
  legais, prorrogável pela FDIC; OCC já com regra final;
  Federal Reserve com proposta de 24 set 2026 ainda não
  final.
- AInvest. "What the FDIC's Stablecoin Rule Leaves You
  Holding", 12 dez 2026 (ainvest.com/news/what-the-fdics-
  stablecoin-rule-leaves-you-holding-2612/, lido
  diretamente): crédito prioritário do detentor sob
  12 U.S.C. 5910; notificação de resgates >10% da emissão
  em 24 h; desconsolidação da subsidiária emissora no
  capital da controladora; análise de impacto da FDIC via
  Blockchain Reporter (~10 candidaturas/ano; US$ 167.601
  de custo de primeiro ano por emissor); OCC/Gibson Dunn
  sobre carta fiduciária ≠ autoridade de emissão, *waivers*
  até 12 meses, formulários OMB, aprovação tácita mais
  cedo em 18 mai 2027.
- Buscas de re-verificação (14 dez 2026, madrugada):
  nenhuma sanção do PL 2.551/2026 localizada (fontes de
  10 dez ainda tratam a sanção como pendente; 2º turno da
  PELO 23/2026 em 21 dez, uma fonte 23 dez); números do
  FGC (R$ 54,8 bi, 98,89%) inalterados nas fontes —
  re-verificação, não fato novo.

## Bibliografia — adições, round 205 (14 dez 2026)

- CoinBrief24. "The FDIC Finished Its Stablecoin Rule. The
  Insurance Stops at the Issuer", 10 dez 2026
  (coinbrief24.com/news/the-fdic-finished-its-stablecoin-rule-
  the-insurance-stops-at-the-issuer/, lido diretamente em
  14 dez 2026): fusão de duas propostas; 12 CFR Part 350
  (subparte A emissores, B custodiantes) e alterações às
  Parts 303/324/330; aviso de 365 páginas, RIN 3064-AG19 e
  AG20; §350.4 reservas identificáveis integrais, separáveis
  e por marca, ativos elegíveis e diversificação §350.4(g);
  §350.104 segregação pelo custodiante; §350.3 perímetro;
  capital GAAP sem dívida subordinada; autoridade de limitar
  reservas em depósitos bancários não exercida; custos
  estimados por atividade da análise de impacto.
- Digital Money Times. "FDIC Final Rule: Tokenized Deposits
  vs. Stablecoin Reserves", 11 dez 2026
  (digitalmoneytimes.com/2026/12/11/fdic-final-genius-rule-
  tokenized-deposits-stablecoin-reserves/, lido diretamente):
  votação do conselho sem votos contra; teste 12 U.S.C.
  1813(l); exclusão da secção 2(22)(B)(ii) da Public Law
  119-27; secções 4(e)(1)–(2) do GENIUS Act; redação proposta
  330.11(a)(3)/330.1(e) **não confirmada** no texto final pela
  fonte; FIL-81-2026 e formulários de reporte (OMB
  3064-0225, aprovação pendente); derivação da vigência de
  18 jan 2027 da secção 20 da lei.
- Barbieri Advogados. "FGC: limite de R$ 250 mil e liquidação
  do Banco Master (2026)", atualizado dez 2026
  (barbieriadvogados.com/fundo-garantidor-creditos-fgc-
  limite-liquidacao/, lido diretamente): cronologia e limites
  já registados nos docs (R$ 250 mil/conglomerado, teto
  R$ 1 milhão/4 anos, relatório semestral de 11 set 2026 com
  R$ 50,4 bi pagos, PL R$ 125,1 bi, liquidez R$ 115,9 bi) —
  re-verificação, não fato novo. Buscas de 14 dez 2026 não
  localizaram sanção do PL 2.551/2026 nem alteração dos
  números do FGC nas fontes consultadas.

## Bibliografia — adições, round 215 (14 dez 2026)

- Canarie. "FDIC GENIUS Act Rule: A Setup Guide for Community
  Banks", dez/2026 (canarie.ai/blog/fdic-genius-act-rule-
  community-banks, lido diretamente em 14 dez 2026): confirma
  12 CFR 330.11(a)(3) na regra final (reserva = depósito
  corporativo do emissor, agregado, US$ 250.000, sem
  pass-through, inclusive emissores de outros reguladores);
  330.3(k), 303.252, 350.0(b), 350.100–350.104; Part 330 alcança
  4.247 instituições seguradas vs 2.667 supervisionadas
  (30 jun 2026). Fonte secundária; Federal Register ainda não
  lido diretamente.
- Coindaro. "FDIC GENIUS Act final rule: what bank stablecoins
  must meet", dez/2026 (coindaro.com/fdic-genius-act-final-
  rule-stablecoins-banks/, lido diretamente): presunção de
  rendimento retirada, proibição mantida e julgamento caso a
  caso; crédito de liquidação fora da proibição de
  financiamento; backstop de 12 meses; auditoria acima de
  US$ 50 bi; peças BSA/CIP/formulários ainda abertas.
- Oregon Invest (Equipe Oregon). "FGC: o que é e qual o
  limite", atualizado 10 dez 2026 (blog.oregoninvest.com.br/
  fgc/, lido diretamente) — re-verificação dos limites e das
  Res. CMN 5.279/5.295 já registadas; buscas de 14 dez 2026
  não localizaram sanção do PL 2.551/2026 nem alteração dos
  números do FGC (R$ 54,8 bi, 98,89%) — não é fato novo.

## Bibliografia — adições, round 225 (14 dez 2026)

- Komposite News. "The FDIC Finished Its Stablecoin Rule by
  Moving to the OCC's Text: Five Changes From April, Two
  Differences That Remain and $250,000 of Insurance",
  12 dez 2026 (kompositenews.com/policy/fdic-genius-act-final-
  rule-matches-occ-stablecoin-text/, lido diretamente em
  14 dez 2026): segunda confirmação independente de
  330.11(a)(3)/330.3(k) no texto final; cinco mudanças face à
  proposta de abril (presunção de rendimento, capital GAAP,
  backstop com dívida subordinada, 350.4(f)(8), teto de 40%
  diário); diferenças FDIC×OCC de relógio (aviso imediato
  350.5(d)(1) vs 24 h; relatório mensal ao fecho vs meio-dia);
  exemplo aritmético US$ 1 bi/40%/US$ 250.000 ≈ 0,06%.
  Fonte secundária com uso de IA declarado; texto primário
  citado mas não lido diretamente nesta ronda.
- PYMNTS. "FDIC Hands Banks a Competitive Advantage in
  Digital Payments", 11 dez 2026, atualizado 14 dez 2026
  (pymnts.com/legal/2026/fdic-stablecoin-rule-clarifies-the-
  scope-of-deposit-insurance/, lido diretamente): pesquisa
  PYMNTS Intelligence mar/2026 (88% conversão imediata, 13%
  uso efetivo, 67% incerteza regulatória); declaração conjunta
  BPI/The Clearing House/CBA; tokenização não aumenta cobertura
  agregada (ilustração US$ 200.000 + US$ 100.000).
- Buscas de re-verificação (14 dez 2026, tarde): nenhuma
  sanção do PL 2.551/2026 localizada (fontes de 10–11 dez ainda
  tratam a sanção como pendente; 2º turno da PELO 23/2026 em
  21 dez); números do FGC (R$ 54,8 bi, 98,89%) inalterados nas
  fontes consultadas — re-verificação, não fato novo.

## Bibliografia — adições, round 235 (14 dez 2026)

- Factbox. "FDIC finalizes stablecoin issuance and custody
  rules for bank subsidiaries", 14 dez 2026
  (factbox.net/s/fdic-finalizes-stablecoin-issuance-and-custody-
  rules-for-bank-subsidiaries, lido diretamente em 14 dez 2026):
  FR Doc. 2026-25361, Federal Register Vol. 91 n.º 238,
  p. 82356; RIN 3064-AG19/AG20; Parts 303/324/330 + nova 350;
  fusão das propostas 90 FR 59409 (39 comentários) e 91 FR 18534
  (~60); §§350.4/350.5/350.103–104; assinatura de Hanoi Veras,
  10 dez 2026. Fonte secundária a partir do texto oficial; o
  Federal Register em si ainda não foi lido diretamente.
- Presolt. "FDIC GENIUS Act Final Rule: What It Means for
  Stablecoins", 14 dez 2026 (blog.presolt.com/fdic-genius-act-
  final-rule-bank-stablecoins/, lido diretamente): base primária
  declarada (comunicado FDIC, FIL-79-2026, Federal Register,
  declaração de Travis Hill, regra OCC); lista de reservas,
  teto de 40% e exceções, capital de US$ 5 milhões, prazos
  30/120 dias, oferta ~US$ 281 mil milhões via DefiLlama
  (citada, não conferida nesta ronda).
- Buscas de re-verificação (14 dez 2026, noite): nenhuma sanção
  do PL 2.551/2026 localizada; números do FGC inalterados nas
  fontes consultadas — re-verificação, não fato novo.

## Bibliografia — adições, round 245 (15 dez 2026)

- Federal Deposit Insurance Corporation. "Approval
  Requirements for Issuance of Payment Stablecoins by
  Subsidiaries of FDIC-Supervised Insured Depository
  Institutions and GENIUS Act Requirements and Standards
  for FDIC-Supervised Permitted Payment Stablecoin Issuers
  and Insured Depository Institutions", Federal Register
  Vol. 91 n.º 238, 14 dez 2026, pp. 82356–82452, FR Doc.
  2026-25361, RIN 3064-AG19/AG20
  (govinfo.gov/content/pkg/FR-2026-12-14/html/2026-25361.htm,
  lido diretamente em 15 dez 2026): parte dispositiva
  §§330.1(e), 330.3(k), 330.11(a)(3), 350.1(b)(17)/(28);
  vigência 18 jan 2027. Fecha o item "ler o Federal
  Register diretamente" aberto desde a ronda 235.
- Torys LLP, Financial Services Regulatory Group. "Torys
  On Budget 2026: Financial Services And Banking", via
  Legal 500 (legal500.com/intelligence/canada/finance-and-
  banking/torys-on-budget-2026-financial-services-and-
  banking, lido diretamente em 15 dez 2026): Budget 2026
  canadiano (5 nov 2026) propõe cobertura CDIC de
  $250.000, cobertura temporária de saldos altos, sem teto
  em contas registadas/isentas, revisão decenal. Proposta,
  não lei; moeda do teto não explicitada na fonte.
- Goodwin Procter LLP. "FDIC Proposes Rule Granting
  Qualifying Custodial Deposits Relief From Brokered
  Deposit Restrictions", 10 dez 2026, via Legal 500
  (legal500.com/intelligence/united-states/finance-and-
  banking/fdic-proposes-rule-granting-qualifying-custodial-
  deposits-relief-from-brokered-deposit-restrictions, lido
  diretamente em 15 dez 2026): proposta FDIC de 20 nov
  2026 (§901 ROAD to Housing Act), teto de 20% do passivo,
  instituições < US$ 10 mil milhões, comentários até
  19 jan 2027.
- Buscas de re-verificação (15 dez 2026): nenhuma sanção
  do PL 2.551/2026 localizada; números do FGC inalterados
  nas fontes consultadas — re-verificação, não fato novo.

## Bibliografia — adições, round 255 (15 dez 2026)

- "Bill C-43: Implementing Budget 2026 In The Financial
  Services Sector", via Legal 500
  (legal500.com/intelligence/canada/finance-and-banking/
  bill-c-43-implementing-budget-2026-in-the-financial-
  services-sector, publicado 10 dez 2026, lido diretamente
  em 15 dez 2026): Bill C-43 apresentado 26 nov 2026, sem
  assentimento real; teto CDIC $100.000 → $250.000,
  cobertura temporária até $1.000.000 por circunstância de
  evento de vida por seis meses, nova Section 13.1 sem teto
  para RRSP/RESP/TFSA/RRIF/RDSP/FHSA.
- Regulation Watch. "Deposit insurer proposes 87 per cent
  rate cut for top-rated members", 14 dez 2026
  (regulationwatch.ca, lido diretamente em 15 dez 2026):
  proposta CDIC no Canada Gazette de 12 dez 2026,
  comentários até 11 jan 2027, vigência proposta 1 mai
  2027; taxa máxima $75 → $10 por $100.000 segurados/ano
  (−87%), mais fracos sem alteração; fundo $11,9 mil
  milhões em 30 jun (ano não explicitado), 90 cêntimos por
  $100 vs intervalo-alvo 65–85; prémios 2024–25 $986
  milhões, estimativa 2026–27 ~$1,1 mil milhões.
- CanBonus. "CDIC deposit insurance could rise to $250,000:
  what's changing and what isn't", atualizado 7 dez 2026
  (canbonus.ca/blog/cdic-deposit-insurance-250000, lido
  diretamente em 15 dez 2026): teto vigente $100.000 por
  categoria; anúncio CDIC 25 nov 2026; Deposit Insurance
  Information By-law alterado, Canada Gazette Part II,
  2 dez 2026, SOR/2026-252 (divulgação, não cobertura).
- National Credit Union Administration (NCUA). "New
  Simplified Share Insurance Coverage for Trust Accounts
  Effective December 1st", comunicado de 3 dez 2026
  (ncua.gov/newsroom/press-release/2026/new-simplified-
  share-insurance-coverage-trust-accounts-effective-
  december-1st, lido diretamente em 15 dez 2026): regra
  final de set 2024 em vigor 1 dez 2026, categoria única
  de trust accounts; maioria abaixo de $1.250.000 sem
  alteração esperada. Teto $250.000/beneficiário, máximo
  $1.250.000/titular conforme fontes secundárias da ronda.
- Buscas de re-verificação (15 dez 2026): nenhuma sanção
  do PL 2.551/2026 localizada; números do FGC inalterados
  nas fontes consultadas — re-verificação, não fato novo.

## Bibliografia — adições, round 291 (16 dez 2026)

- Federal Deposit Insurance Corporation. "Oversight of
  Prudential Regulators", depoimento escrito do presidente
  Travis Hill ao Senate Banking Committee, 15 dez 2026
  (fdic.gov/news/speeches/2026/oversight-prudential-
  regulators-1, lido directamente em 16 dez 2026): secção
  "GENIUS Act—Resolution" — a §11(g) sugere que um emissor
  de payment stablecoin que seja um banco nacional não
  segurado será resolvido pelo FDIC, enquanto emissores
  não-bancários (incl. subsidiárias de instituições
  seguradas) vão, em geral, ao Bankruptcy Code; a lei não
  responde como essa resolução seria conduzida nem como os
  seus custos seriam financiados; o FDIC considera uma
  rulemaking de transparência sobre como conduziria tal
  resolução; posição expressa do presidente: é crítico que
  o DIF não esteja disponível para financiar essa
  resolução, porque o DIF é pago por instituições seguradas
  e não por instituições não seguradas; encorajamento forte
  ao Congresso para rever a disposição e considerar
  emendas técnicas que clarifiquem a intenção e reduzam o
  risco de impugnação judicial por ambiguidade estatutária.
  O mesmo depoimento regista que, em 10 dez 2026, o FDIC
  publicou formulários semanais/trimestrais revistos para
  PPSIs supervisionados, para novo período de comentários
  de 30 dias.
- PANews. "US FDIC Chair and Senator Hagerty Plan to Amend
  GENIUS Act to Clarify Resolution Rules for Failed
  Stablecoin-Issuing Banks", 16 dez 2026
  (panews.io/articles/01a27cc1-8aae-74a0-96e5-9ac1223abb5b,
  lido directamente em 16 dez 2026; fonte declarada: Crypto
  Briefing): em 15 dez 2026, o senador Bill Hagerty disse
  estar disposto a ajudar o FDIC a avançar a emenda
  legislativa técnica sobre a §11(g). Fonte secundária; a
  declaração de Hagerty não foi lida directamente.
- Buscas de re-verificação (16 dez 2026): nenhuma sanção
  do PL 2.551/2026 localizada (fontes de 9–10 dez ainda
  tratam a sanção como pendente e o 2º turno da PELO
  23/2026 como previsto para 21–23 dez); balancete mensal
  do FGC continua em agosto/2026 nas fontes consultadas
  (fgc.org.br, demonstrações de ago/2026); Bill C-43
  canadiano continua em comissão após a 2ª leitura de
  7 dez 2026 (170–152), sem assentimento real —
  re-verificação, não fato novo.

## Bibliografia — adições, round 301 (16 dez 2026)

- The Global Banker. "FDIC plans a premium cut its board
  could offset without a new rule, and its fund's cushion
  is about $16bn", 15 dez 2026, atualizado 16 dez 2026
  (theglobalbanker.com/fdic-plans-a-premium-cut-its-board-
  could-offset-without-a-new-rule-and-its-funds-cushion-is-
  about-16bn, lido directamente em 16 dez 2026): o plano de
  corte de prémios do FDIC (proposto em junho, comentários
  encerrados em 31 ago, ainda em análise) foi exposto no
  depoimento escrito ao Senate Banking Committee de
  15 dez; o conselho pode elevar a tabela de taxas-base,
  uniformemente, até 2 pontos base sem nova rulemaking —
  tanto quanto o corte proposto para instituições pequenas
  (< US$ 30 mil milhões de activos; poupança anual estimada
  pelo FDIC em ~US$ 917 milhões, 7,5% do total) e o dobro
  do corte de 1 pb para as grandes (que podem ganhar mais
  1 pb por um ajustamento de prontidão: data room virtual
  rápido e acesso a prestadores/sistemas). O rácio de
  reserva era 1,50% em 30 set 2026 contra mínimo legal de
  1,35% e meta de longo prazo de 2%, sem ano no depoimento
  para atingir a meta; o aumento de 2 pb de jan/2023, do
  plano de restauração, devia durar "unless and until the
  reserve ratio meets or exceeds 2 percent", salvo acção
  do conselho, e o plano terminou quando o rácio passou o
  mínimo (1,36% no fim de jun/2025). Cálculo da própria
  fonte (rotulado como cálculo, não número oficial): fundo
  de US$ 163,5 mil milhões a 1,50% implica depósitos
  segurados de ~US$ 10,9 biliões e almofada de ~US$ 16 mil
  milhões acima do mínimo legal; a Better Markets cita
  estimativa do FDIC de menos US$ 22,6 mil milhões de
  receita acumulada até 2031 e projecção de atingir 2% no
  fim de 2031 às taxas actuais contra só em 2035 com o
  corte; redução anual de prémios de ~US$ 4 mil milhões
  segundo a mesma organização. O custo estimado da falha
  do United Fidelity Bank (fechado em 27 nov, ~US$ 5,9 mil
  milhões de activos) é US$ 1,83 mil milhões — ~11% da
  almofada de setembro pelo cálculo da fonte, parte já
  reflectida nos números de setembro e o resto no 4.º
  trimestre. O fundo cresceu US$ 2,4 mil milhões no
  3.º trimestre após provisão de US$ 933 milhões; lista de
  problem banks em 39.
- Buscas de re-verificação (16 dez 2026): nenhuma sanção
  do PL 2.551/2026 localizada (fontes de 9–10 dez ainda
  tratam a sanção como pendente e o 2.º turno da PELO
  23/2026 como previsto para 21–23 dez); Bill C-43
  canadiano continua em comissão após a 2.ª leitura de
  7 dez 2026 (170–152), sem assentimento real; números do
  FGC inalterados nas fontes consultadas (censo e
  balancete base ago/2026) — re-verificação, não fato novo.

## Bibliografia — adições, round 304 (16 dez 2026)

- Times Brasil | CNBC. "Funcionários do BRB protestam
  contra privatização do banco"
  (timesbrasil.com.br/brasil/funcionarios-do-brb-protestam-
  contra-privatizacao-durante-negociacoes-com-a-fazenda/,
  15 dez 2026, lido diretamente em 16 dez 2026): em
  14 dez 2026 o ministro da Fazenda, Dario Durigan,
  descartou a aquisição do BRB pela Caixa; a reunião de
  15 dez na Fazenda (Celina Leão, Durigan, Gabriel
  Galípolo, Carlos Vieira, Nelson Antônio de Souza,
  Luiz Carlos Trabuco por videoconferência, entre
  outras autoridades) terminou sem anúncio de solução e
  sem pronunciamento da governadora; o governo do DF
  busca recapitalizar a instituição, viabilizar a
  divulgação dos balanços e evitar eventual liquidação;
  após a reunião de 14 dez, a governadora afirmou que
  uma solução definitiva deveria ser anunciada nos
  próximos dias. Registo do relato da fonte, sem juízo
  sobre solvência de instituição alguma.
- SpaceMoney. "Durigan e Celina Leão voltam a negociar
  saída para o BRB" (spacemoney.com.br/economia/brb-
  reuniao-solucao-sigilosa/, publicado 15 dez 2026, lido
  diretamente em 16 dez 2026): Durigan afirmou, horas
  antes da reunião de 14 dez, que os estudos da Caixa
  estavam concluídos e comprar o BRB não era o caminho;
  relato da fonte, sem confirmação primária nesta ronda,
  de socorro de R$ 6,6 bilhões garantido pelo fundo,
  discutido de maio a outubro de 2026 e não levado
  adiante; termo de sigilo Caixa–BRB em dezembro e
  rejeição da Fazenda à entrega do controle à esfera
  federal; entre os esperados na reunião de 15 dez, o
  presidente do FGC, Genaro Lins, e o diretor de
  Fiscalização do BC, Ailton Aquino; proposta em
  discussão sigilosa; mais de um ano sem publicação de
  balanços e registro suspenso na CVM, segundo a fonte.
- Buscas de re-verificação (16 dez 2026): nenhuma sanção
  do PL 2.551/2026 localizada; Bill C-43 canadiano
  continua em comissão após a 2.ª leitura de 7 dez 2026
  (170–152), sem assentimento real; números do FGC
  inalterados nas fontes consultadas (censo e balancete
  base ago/2026) — re-verificação, não fato novo.

## Bibliografia — adições, round 311 (16 dez 2026)

- Isso é Brasil. "Déficit do BRB pode chegar a R$ 30
  bilhões e dificulta transferência à União", 16 dez
  2026, 05:42 -03 (issoebrasil.com.br/2026/12/
  deficit-do-brb-pode-chegar-r-30-bilhoes.html, lido
  directamente em 16 dez 2026): déficit que pode
  alcançar R$ 30 bilhões segundo fontes do governo
  ouvidas pela apuração original (blog não identificado
  no texto lido); reunião de 15 dez ampliada para BC,
  presidência da Caixa e FGC; empréstimo do FGC entre
  as alternativas, com dúvida sobre garantia federal;
  presidente anterior do FGC, afastado dias antes, era
  contrário à ajuda; distribuição de quase 63% do lucro
  líquido em 2025 contra média histórica de 39,51%,
  segundo dados obtidos pela CLDF e analisados por
  áreas técnicas da Caixa, com JCP intermediário;
  operação de R$ 6,6 bilhões de maio–outubro de 2026
  não avançou. Números atribuídos, sem confirmação
  primária nesta ronda; nenhum juízo de solvência.
- Buscas de re-verificação (16 dez 2026): nenhuma sanção
  do PL 2.551/2026 localizada; FDIC sem valor novo além
  do registado no round 301 (fundo e rácio de
  30 set 2026, proposta de corte de prémios em análise)
  — re-verificação, não fato novo.

## Actualização — round 314 (16 dez 2026)

FATO NOVO: SIM. Regra final da NCUA "Accuracy of
Advertising and Notice of Insured Status" (91 FR 73430,
FR Doc. 2026-23288, RIN 3133-AF75, publicada 16/11/2026)
entrou em vigor em 16/12/2026: elimina a declaração
publicitária oficial (12 CFR 740.5 removido); a exigência
do sinal oficial (740.4) não foi alterada. Fonte primária
lida diretamente (govinfo, FR-2026-11-16, doc. 2026-23288).
Proposta de 29/12/2025 (90 FR 60588), 19 comentários,
adotada sem alteração; a NCUA reconhece risco de confusão
com entidades não seguradas, mas julga que o sinal nos
pontos de transação e o padrão de publicidade precisa e
não enganosa (740.2) protegem o membro. Contraste FDIC
por fonte secundária lida diretamente (Smart Money Daily,
19/11/2026): declaração "Member FDIC" (12 CFR 328.6) segue
obrigatória; aviso "not federally insured" segue obrigatório
para instituições sem seguro federal (12 U.S.C. 1831t(b)).
Cobertura inalterada (US$ 250.000 por titular/categoria).
Implicação BankProof: ausência de declaração não prova
ausência de seguro e presença voluntária não prova cobertura
do produto anunciado — prova pública verificável, não selo
publicitário, é o discriminador.

## Bibliografia — adições, round 314 (16 dez 2026)

- NCUA (2026). "Accuracy of Advertising and Notice of
  Insured Status", regra final, Federal Register Vol. 91
  n.º 219, 16/11/2026, pp. 73430-73434, FR Doc. 2026-23288
  (govinfo.gov/content/pkg/FR-2026-11-16/html/2026-23288.htm,
  lido diretamente em 16/12/2026).
- Smart Money Daily (2026). "Credit Union Ads Can Drop
  'Federally Insured by NCUA' on Dec. 16", 19/11/2026
  (lido diretamente em 16/12/2026).

## Atualização — round 324 (17 dez 2026)

FATO NOVO: SIM. Dois eventos datados desde o round 314:

- Proposta relatada em 17/12/2026 (UOL Economia, lido
  diretamente): o ministro da Fazenda apresentaria ao
  relator no STF uma proposta de segregação de parte dos
  passivos de um banco controlado por ente distrital — pelo
  menos R$ 24 bilhões de depósitos judiciais a devolver aos
  tribunais, mais outros passivos a detalhar no acordo — a
  administrar pelo governo distrital com instrumentos
  próprios, inclusive fundos constitucionais; sem
  federalização, sem garantia do Tesouro Nacional, banco
  federal só em apoio operacional, limites de liquidez do
  banco central a cumprir; a participação do fundo
  garantidor com algum aporte de liquidez era possibilidade
  a discutir na audiência, não valor acordado. Relato
  atribuído; nenhum texto primário de acordo foi lido nesta
  rodada; nenhum juízo de solvência sobre instituição
  alguma.
- NCUA, 17/12/2026 (primário, lido diretamente): quatro
  regras finais de desregulamentação — referências obsoletas
  a reservas regulares removidas (12 CFR 700/704/725/741),
  alívio de capital da COVID-19 expirado removido (Part
  702), correções técnicas do CECL restaurando disposições
  omitidas por engano quando a regra de capital baseada em
  risco entrou em vigor em 01/01/2022 e corrigindo o valor
  da transição de três anos do CECL, e a IRPS 02-3 revogada.
  A agência afirma que nada disso muda nem cria exigências
  atuais para cooperativas de crédito com seguro federal.
  Cobertura inalterada.

Conferência primária (FAQ do FGC, lido diretamente em
17/12/2026): depósitos judiciais expressamente NÃO são
cobertos pela garantia ordinária, e a finalidade declarada
do fundo inclui também operações de assistência financeira e
de liquidez com instituições associadas — logo, um eventual
aporte de liquidez e a cobertura ordinária de pagamento são
instrumentos diferentes sobre perímetros de passivo
diferentes, e nunca devem ser confundidos.

Implicação BankProof: mudança de perímetro de passivos é
evento relevante para a prova. Se passivos são segregados
para outro administrador, uma prova de solvência posterior
sobre o perímetro menor não é comparável a uma anterior,
salvo se o objeto da prova / a publicação declarar, com
data: (1) quais classes de passivo saíram do perímetro e
para quem; (2) se eram seguradas, não seguradas (ex.:
depósitos judiciais) ou mistas; (3) o valor por classe, não
só um total de manchete; e (4) que nenhuma folha de
depositante desapareceu em silêncio — o registro deve mostrar
uma entrada de mudança de perímetro, nunca uma raiz que muda
quieta. Do mesmo modo, assistência de liquidez do garantidor
não é cobertura: a prova não pode apresentar uma linha de
liquidez possível ou efetiva do fundo garantidor como se
passivos não segurados tivessem virado segurados. Limpezas
técnicas de regra que o regulador diz não mudar nenhuma
exigência atual (NCUA, 17/12) também não mudam nenhum campo
da prova; registra-se, não se reversiona.

## Bibliografia — adições, round 324 (17 dez 2026)

- UOL Economia (coluna Jessica Sant'Ana), 17/12/2026
  (economia.uol.com.br/colunas/jessica-sant-ana/2026/12/17/durigan-levara-ao-stf-proposta-para-salvar-brb-com-segregacao-de-dividas.htm,
  lido diretamente): proposta relatada de segregação de
  passivos descrita acima; relato atribuído, sem texto
  primário de acordo nesta rodada, sem juízo de solvência.
- NCUA. "NCUA Announces Four Final Rules for Deregulation",
  comunicado, Alexandria, VA, 17/12/2026
  (ncua.gov/newsroom/press-release/2026/ncua-announces-four-final-rules-deregulation,
  primário, lido diretamente).
- FGC. FAQ (em inglês), fgc.org.br/en/faq (primário, lido
  diretamente em 17/12/2026: depósitos judiciais fora da
  cobertura; finalidade de assistência de liquidez; limite
  de R$ 250.000).

## Atualização — round 334 (31 dez 2026)

FATO NOVO: SIM, critérios (a) e (e).

- **Homologação do acordo do BRB (18 dez 2026).** O que a
  round 324 registou como proposta relatada (17 dez) foi
  homologado pelo relator no STF, ministro Luiz Fux, em
  18 dez 2026, segundo a Agência Brasil (lida nesta rodada
  por republicação integral; o texto primário da decisão
  não foi lido nesta rodada — camada de fonte registada).
  Termos relatados: o BRB permanece público sob controle
  do GDF, sem federalização; empréstimo da Caixa ao BRB de
  R$ 3 bilhões, 10 anos, juros limitados a 100% do CDI,
  pago por cessão de direitos creditórios ou outros ativos
  do GDF; fundo de reserva para os depósitos judiciais
  formado pelo incremento nominal anual do FCDF, com
  segunda linha de crédito ao GDF ainda sem valor definido
  e sem garantias do Tesouro Nacional, se o fundo for
  insuficiente; empresa pública não financeira nova do GDF
  assume obrigações ligadas a cerca de R$ 24 bilhões em
  depósitos judiciais e administrativos, precatórios, RPVs
  e fianças; Caixa administra os pagamentos e participa da
  governança; comitê gestor com CNJ, Caixa e Executivo
  distrital. **Condição pendente relatada:** a adesão
  integral de cinco tribunais (TJDFT, Alagoas, Bahia,
  Maranhão, Paraíba), com contratos novos com a Caixa de
  prazo mínimo de 15 anos e remuneração limitada a 75% da
  Selic; até a decisão, Alagoas, Maranhão e Paraíba haviam
  manifestado concordância, a Bahia pediu mais prazo e o
  TJDFT ainda não respondeu. Nenhum juízo de solvência.
- **Apuração do incidente do próprio FGC concluída
  (15 dez 2026).** Em atualização de 15 dez 2026, o FGC
  informou ter concluído a investigação do acesso não
  autorizado a ambientes dos seus processos de garantia
  (suspeita identificada em 26 out 2026, nota primária de
  05 nov 2026 já registada nas rondas de cibersegurança),
  sem evidências de extração de dados para fora dos seus
  ambientes, de perda financeira ou de fraude decorrente
  do episódio, mantida a recomendação de cautela com
  contactos que usem dados verdadeiros de credores. Lido
  nesta rodada por fonte secundária que reproduz a nota
  (Bolso Atento, atualizado 16 dez 2026); a página primária
  do comunicado não foi aberta nesta rodada — camada
  registada. Isto fecha, com a conclusão relatada, o item
  que estava aberto desde a nota de 05 nov.

Re-verificações, **não** fato novo: limites do FGC
inalterados (R$ 250 mil por CPF/CNPJ por instituição ou
conglomerado; teto de R$ 1 milhão / 4 anos); demonstrações
mensais do FGC mais recentes localizadas seguem as de
ago/2026; FDIC sem valor novo além do Q3 2026 já registado
(DIF US$ 163,5 bilhões, rácio 1,50% em 30 set 2026); o
testemunho de Hill de 01 dez 2026 sobre a secção 11(g) e a
regra final do GENIUS Act de 10 dez 2026 já estavam
registados (rounds 185 e seguintes).

Implicação BankProof: a mudança de perímetro da round 324
ganhou data e ato (homologação), mas **não** ganhou
completude: enquanto a adesão dos tribunais estiver
incompleta, a entrada de mudança de perímetro no registo
da prova deve ser marcada como condicional/pendente de
adesão, com a lista das classes e dos titulares que ainda
não aderiram — uma raiz nova que tratasse a transferência
como consumada esconderia exatamente a parte do passivo
cuja saída ainda não ocorreu. Do mesmo modo, a segunda
linha de crédito sem valor definido e sem garantia do
Tesouro não é cobertura nem garantia: regista-se como
compromisso contingente não quantificado, nunca como
reforço do fundo. E o fecho da apuração do incidente do
garantidor mostra o outro lado da lição da round 333: o
estado operacional do próprio garantidor (incidente aberto
ou concluído, e com que conclusão) faz parte do estado
divulgado na data de referência da prova, porque a lista
de credores que a prova resume é produzida dentro dos
processos desse garantidor.

## Bibliografia — adições, round 334 (31 dez 2026)

- Agência Brasil (Wellton Máximo), 17–18 dez 2026,
  acordo e homologação do BRB (segregação de cerca de
  R$ 24 bilhões, empréstimo Caixa de R$ 3 bilhões, fundo
  de reserva do FCDF, adesão dos tribunais) — lido nesta
  rodada por republicação integral (barramansa.rio.br,
  publicado 18 dez 2026, 18:03 -03); texto primário da
  decisão do STF não lido nesta rodada.
- FGC, nota de atualização sobre incidente de segurança,
  15 dez 2026 (conclusão da apuração; sem evidências de
  extração, perda financeira ou fraude) — lida nesta
  rodada por Bolso Atento, "Recebeu garantia do FGC?
  Nota de 15/12 conclui apuração de acesso a dados",
  atualizado 16 dez 2026 (bolsoatento.com.br); página
  primária fgc.org.br/comunicado não aberta nesta rodada.
- FGC, "Nota de esclarecimento — incidente de segurança",
  São Paulo, 05 nov 2026 (fgc.org.br, PDF primário) —
  suspeita identificada em 26 out 2026; base do item que
  a nota de 15 dez encerra.
