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
- **Contribuição especial (DPGE): 0,02% ao mês** para
  instituições com saldo de DPGE emitido com garantia de
  alienação fiduciária de recebíveis.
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
em 2018 (FGC, 2026, linha do tempo).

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
ponte é testada — §12.5.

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
   alongar casos individuais. Uma resolução recente determina
   que o processo de pagamento da garantia ordinária **comece
   em até três dias úteis** após o FGC receber as informações
   finais do liquidante, e exige que o segurador obtenha das
   associadas, diretamente, informações tempestivas, precisas
   e abrangentes sobre os instrumentos garantidos (número e
   data exatos da resolução não conferidos neste round — ver
   log do round 10).

Ou seja: o pagamento em si é rápido (3 dias úteis); o gargalo
é a **lista de credores**, que depende do liquidante e leva
30–60 dias. É exatamente aí que uma prova de passivos
contínua e reconciliada muda o jogo: a lista já existiria,
provada, no momento do decreto — ver §12.7. O FGC já opera um
atalho para valores pequenos: em 13 de fevereiro de 2026
começou o **pagamento antecipado de até R$ 1.000** pelo
aplicativo da própria instituição liquidada, para credores
diretos com créditos de até esse valor.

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
- Conselho Monetário Nacional. Resolução CMN 5.279, de janeiro
  de 2026 (quantificação da liquidez do FGC). Citada via FGC
  (2026), *Annual Report 2025*.
- Federal Deposit Insurance Corporation (FDIC). *Statistics at
  a Glance — Historical Trends, Fourth Quarter 2025*.
  fdic.gov. Série do DIF (2022: US$ 128,2 bi; 2023: US$ 121,8
  bi; 2024: US$ 137,1 bi; 2025: US$ 153,9 bi); instituições
  seguradas e problemáticas.
