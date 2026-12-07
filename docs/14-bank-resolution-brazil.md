# 14 — Resolução bancária no Brasil: o regime vigente, o PLP 281/2019 e o que acontece com o depositante

> Pesquisa teórica, round 12 (7 dez 2026). Tópico nº 1 da fila
> renovada (ronda 11). Fontes primárias lidas diretamente neste
> round: EMI nº 57/2019 (Planalto, texto integral); Lei nº 6.024/1974;
> Lei nº 9.447/1997; Resolução CMN nº 5.187/2024; Resolução BCB nº
> 440/2024; comunicado do FGC sobre a liquidação do Banco Master
> (18 nov 2025). Nenhum dado real de banco, nenhum dado de cliente,
> nenhuma afirmação de solvência/insolvência sobre banco nomeado —
> conforme as regras do projeto. Os números de liquidações abaixo
> são atos publicados pelo BCB e comunicados do próprio FGC; os
> valores pagos pelo FGC após novembro de 2025 são os do relatório
> anual do FGC citados no doc 12, §12.5 — os totais divulgados na
> imprensa depois disso divergem entre si por escopo e data e são
> registados aqui como divergentes, não como facto verificado.
>
> **Correcção registada neste round.** A fila renovada proposta na
> ronda 11 citava "Lei 14.650/2023" como a lei de resolução. Isso
> está errado: a **Lei nº 14.650, de 2023, institui o Dia Nacional
> da Diálise**. Não existe lei de resolução com esse número. O
> regime de resolução moderno é o **PLP 281/2019, ainda em
> tramitação** na Câmara (§14.5–14.6). A correcção é feita aqui
> para que nenhum documento do projecto repita o número errado.

## 14.1 Por que a resolução importa para o BankProof

A prova de solvência responde "o banco está solvente agora?". A
resolução responde a pergunta seguinte: "e se a resposta for não —
o que acontece, em que ordem, e quem paga?". As duas perguntas
estão ligadas por três pontos:

1. **O gatilho.** Toda a arquitectura de resolução depende de
   detectar a inviabilidade *antes* da insolvência contabilística
   (FSB, Atributo-Chave 3.1). Uma prova pública e contínua de
   passivos é um sensor para esse gatilho — o oposto do balanço
   trimestral auditado que só revela o buraco depois de feito.
2. **A avaliação.** A indemnização "nenhum credor pior do que na
   liquidação" (§14.5.5) exige uma avaliação credível do que cada
   credor receberia numa liquidação. Essa avaliação precisa de um
   registo de passivos confiável — exactamente o objecto que a
   prova de passivos (§04) constrói.
3. **O plano.** O planeamento de recuperação e resolução (PRSO,
   §14.7) já é obrigatório para os maiores bancos brasileiros,
   mesmo sem a lei nova. O PRSO precisa de dados de passivos por
   depositante, por hierarquia e por vencimento — os mesmos dados
   que a prova publica.

Sem prova, a resolução decide no escuro e tarde. Com prova, a
resolução pode ser decidida cedo, sobre números que qualquer
pessoa pode verificar.

## 14.2 O regime em vigor: três leis de 1974–1997, sem bail-in

O Brasil ainda resolve bancos com o quadro anterior à crise de
2008. A própria exposição de motivos do PLP 281/2019 (§7 da EMI)
diz que a Lei nº 6.024/1974, o Decreto-Lei nº 2.321/1987 e a Lei
nº 9.447/1997 "não são aderentes aos princípios previstos nos
Atributos-Chave para lidar com crises em instituições
sistemicamente relevantes".

### 14.2.1 Lei nº 6.024, de 13 de março de 1974 — intervenção e liquidação extrajudicial

- **Âmbito (art. 1º):** instituições financeiras privadas e
  públicas **não federais**, e cooperativas de crédito. Bancos
  públicos federais estão fora.
- **Intervenção (arts. 2º e ss.):** decretada quando se verificam
  anormalidades nos negócios sociais — má gestão, prejuízos que
  sujeitem a risco os credores, infrações, entre outras hipóteses.
  O interventor assume a gestão.
- **Liquidação extrajudicial (art. 15):** decretada quando a
  instituição é considerada irrecuperável ou há violações graves.
  Os negócios são interrompidos, o liquidante nomeado pelo BCB
  apura activos e passivos e paga os credores na ordem legal.
- **Indisponibilidade de bens (art. 36):** os administradores —
  quem esteve no exercício das funções nos doze meses anteriores
  ao acto — ficam com todos os bens indisponíveis até apuração e
  liquidação final das responsabilidades.
- **Responsabilidade (arts. 39–41):** administradores e membros
  do conselho fiscal respondem pelos actos e omissões; há inquérito
  (art. 41) para apurar responsabilidades.

### 14.2.2 Decreto-Lei nº 2.321, de 25 de fevereiro de 1987 — RAET

O Regime de Administração Especial Temporária aplica-se a
instituições financeiras privadas e públicas não federais. É o
único instrumento do quadro vigente que permite manter a
instituição a funcionar sob administração do BCB — e, na sua
redacção original, prevê a hipótese de a União assumir o controlo
accionário (EMI §7). Foi o regime aplicado ao Banco Master
Múltiplo em 18 nov 2025, enquanto as outras entidades do grupo
iam para liquidação extrajudicial (§14.9).

### 14.2.3 Lei nº 9.447, de 14 de março de 1997 — responsabilidade solidária

- A responsabilidade solidária dos controladores (art. 15 do
  DL 2.321/1987) estende-se aos regimes da Lei 6.024/1974
  (art. 1º).
- A indisponibilidade de bens estende-se aos controladores
  directos e indirectos (art. 2º).
- O inquérito do art. 41 da Lei 6.024/1974 passa a abranger
  também as empresas de auditoria independente (art. 3º).
- O BCB pode determinar medidas preventivas: capitalização da
  sociedade, transferência do controlo accionário ou reorganização
  societária, incluindo incorporação, fusão ou cisão (art. 5º).

### 14.2.4 O que o regime vigente não tem

Comparado com o padrão FSB (§14.3), faltam: recapitalização
interna (bail-in); instituição de transição (*bridge bank*);
suspensão temporária da exigibilidade de créditos (*stay*);
avaliação independente obrigatória antes de transferir activos;
salvaguarda "nenhum credor pior do que na liquidação"; fundo de
resolução; e um regime único aplicável também aos bancos públicos
federais. A liquidação extrajudicial é, na prática, a única saída
— e é lenta: o artigo da Revista da PGBC (2022) citado na
bibliografia documenta a morosidade do procedimento e a
dificuldade de responsabilização civil de ex-administradores.

## 14.3 O padrão internacional

### 14.3.1 FSB — Atributos-Chave (2011, com anexos de 2014)

O *Key Attributes of Effective Resolution Regimes for Financial
Institutions* foi adoptado pelo FSB em Outubro de 2011 e
endossado pelo G20 na cimeira de Cannes. Em Outubro de 2014
recebeu anexos sectoriais (seguradoras, infra-estruturas de
mercado, protecção de activos de clientes) e orientações de
implementação. Os doze Atributos-Chave: (1) âmbito; (2)
autoridade de resolução; (3) poderes de resolução; (4) compensação,
liquidação de contratos e segregação de activos de clientes; (5)
salvaguardas; (6) financiamento; (7) enquadramento legal da
cooperação transfronteiriça; (8) grupos de gestão de crises; (9)
acordos de cooperação por instituição; (10) avaliações de
resolubilidade; (11) planeamento de recuperação e resolução; (12)
acesso à informação. A metodologia de avaliação do FSB para o
sector bancário é de 19 de Outubro de 2016.

Os pontos que o Brasil ainda não incorporou em lei são
principalmente os de KA 3 (poderes: venda de negócio, *bridge
bank*, separação de activos, bail-in), KA 5 (salvaguarda NCWO) e
KA 6 (financiamento sem depender do contribuinte).

### 14.3.2 União Europeia — BRRD (Directiva 2014/59/UE)

Aprovada pelo Parlamento Europeu em 15 de Abril de 2014, em vigor
a partir de 1 de Janeiro de 2015, com o regime de bail-in a partir
de 2016. Três pilares: preparação e prevenção, intervenção
precoce, e poderes de resolução. O bail-in é a pedra angular. O
art. 44(5) exige que, antes de o fundo de resolução contribuir,
sejam absorvidos pelos accionistas e credores pelo menos **8% do
total de passivos e fundos próprios**. O MREL (*minimum
requirement for own funds and eligible liabilities*, art. 45) é
fixado caso a caso pela autoridade de resolução, com base em
critérios comuns — a contrapartida europeia do TLAC do FSB, que se
aplica apenas aos G-SIBs. Depósitos cobertos pelo seguro de
depósitos estão excluídos do bail-in.

### 14.3.3 Estados Unidos — OLA e SPOE

O Título II do Dodd-Frank Act (2010) criou a *Orderly Liquidation
Authority*: o Secretário do Tesouro pode nomear a FDIC como
*receiver* de instituições financeiras sistemicamente importantes,
com mandato de liquidação e imposição de perdas a accionistas e
credores, sem uso de dinheiro do contribuinte (§214(a)). A FDIC
publicou em 18 de Dezembro de 2013 a sua estratégia de *single
point of entry* (SPOE): só a *holding* entra em liquidação, as
subsidiárias operacionais continuam abertas, recapitalizadas
pela baixa do capital e da dívida da *holding*. O Fed propôs em
2015 a regra de TLAC para os oito G-SIBs americanos. OLA nunca
foi usada até hoje — o que também é um dado: o regime existe como
dissuasão e como plano, não como rotina.

## 14.4 A correcção: a Lei 14.650/2023 não é a lei de resolução

A fila renovada proposta na ronda 11 citava "Lei 14.650/2023" como
a lei do regime de resolução. Verificação neste round:

- **Lei nº 14.650, de 2023: institui o Dia Nacional da Diálise**,
  celebrado na última quinta-feira de Agosto. Nada tem a ver com
  bancos. (Fonte: Agência Senado / resumodigital, que cita a lei
  ao aprovar novos objectivos para a data.)
- Não existe nenhuma lei complementar de resolução promulgada.
  O projecto é o **PLP 281/2019**, em tramitação na Câmara desde
  23 de Dezembro de 2019.

A confusão é compreensível — o número 14.650/2023 circulou em
listas de "leis de 2023" — mas é exactamente o tipo de erro que
este projecto não pode cometer: um número de lei errado, citado
num documento público, destrói a credibilidade de tudo o resto.
Fica registado aqui e na ronda 12.

## 14.5 PLP 281/2019: o que o projecto propõe

Exposição de Motivos Interministerial nº 57/2019 (BACEN/ME), de
22 de Outubro de 2019, assinada por Bruno Serra Fernandes (BCB) e
Paulo Guedes (Ministério da Economia). O projecto foi apresentado
pelo Poder Executivo em 23 de Dezembro de 2019.

### 14.5.1 Dois regimes, três autoridades

- **Art. 2º: só dois Regimes de Resolução** — o Regime de
  Estabilização e o Regime de Liquidação Compulsória.
- **Autoridades de Resolução:** BCB, CVM e Susep, cada uma no seu
  âmbito. O âmbito cobre instituições financeiras e demais
  autorizadas pelo BCB, entidades operadoras de infra-estruturas
  de mercado financeiro, bolsas, seguradoras, resseguradoras,
  entidades de previdência complementar e demais autorizadas pela
  Susep — incluindo as instituições financeiras públicas federais,
  que a Lei 6.024/1974 exclui.
- **Art. 3º (objectivos):** solidez, estabilidade e regular
  funcionamento do SFN, do SPB e do sistema de seguros e
  previdência, com preservação da continuidade das funções
  críticas para a economia real.
- **Art. 4º (gatilhos):** lista ampla de parâmetros que indicam o
  comprometimento do funcionamento normal da instituição — a
  autoridade decreta o regime quando constata pelo menos um.
- **Art. 5º:** a autoridade pode submeter a regime pessoas
  jurídicas fora do seu mercado regulado mas com vínculo de
  interesse com a instituição em resolução.
- **Art. 6º:** poder de exigir Plano de Recuperação e Plano de
  Saída Organizada (KA 11) — o que a Resolução CMN 5.187/2024
  já antecipou por via regulamentar (§14.7).
- **Art. 7º:** medidas de resolubilidade (KA 10) — mudanças em
  práticas de negócio, estrutura ou organização para reduzir a
  complexidade e o custo da resolução.

### 14.5.2 Regime de Estabilização — manter as funções críticas a funcionar

Preferencial para instituições de importância sistémica. Efeitos
da decretação:

- Os administradores perdem os mandatos (salvo se a autoridade
  os mantiver por continuidade); os accionistas têm os direitos
  suspensos; um Administrador do Regime, nomeado pela autoridade
  (podendo ser um conselho director ou pessoa jurídica), exerce os
  direitos de accionista.
- **Art. 29:** continuidade dos contratos com terceiros — a
  entrada em resolução não dispara aceleração ou rescisão
  antecipada de contratos, desde que as obrigações continuem a ser
  cumpridas (KA 4).
- **Art. 30:** suspensão temporária da exigibilidade dos créditos
  contra a instituição, **inclusive depósitos e aplicações, por
  até dois dias úteis** — para evitar uma corrida no momento da
  decretação.
- **Art. 33:** avaliação independente da instituição.
- **Art. 34:** transferência de bens, direitos e obrigações,
  constituição de subsidiária, reorganização societária ou cisão.
- **Não sucessão:** quem adquire funções críticas não sucede a
  instituição cedente em passivos não contratados expressamente —
  nem trabalhistas nem tributários — mesmo que a função transferida
  seja interpretada como fundo de comércio. É a salvaguarda que
  torna a venda rápida juridicamente possível.
- **Instituição de transição (*bridge bank*):** as autoridades
  podem determinar que a pessoa jurídica administradora do Fundo
  de Resolução constitua uma instituição financeira de transição,
  capitalizada pelo fundo, para receber activos e passivos e dar
  continuidade às funções críticas até serem assumidas por
  terceiros ou descontinuadas (arts. 20, II e 21, II).
- **Encerramento:** normalização (reorganização ou transferência
  de controlo) ou decretação de Liquidação Compulsória. Se houver
  transferência sem sucessão de responsabilidades, a cedente vai
  para Liquidação Compulsória e os credores ficam submetidos ao
  regime concursal (art. 50).

### 14.5.3 Recapitalização interna (bail-in) — a cascata de perdas

Secção IV do Capítulo III (EMI §§32–34):

1. **Accionistas, compulsoriamente, primeiro.** Segundo a
   cobertura do projecto no Valor (Alex Ribeiro), a participação
   accionária pode ser reduzida a R$ 1,00.
2. **Credores subordinados** — investidores que, em contrato,
   aceitaram o risco de perder os créditos em caso de quebra. Os
   créditos podem ser convertidos em capital (os investidores
   tornam-se accionistas) ou reduzidos.
3. **Demais credores, só em situações extremas** — medida
   "excepcionalíssima" (EMI §33), a sopesar contra o risco de
   destruir a confiança no sistema financeiro.
4. **Âmbito temporal:** a conversão ou baixa abrange operações
   celebradas a partir da entrada em vigor da lei e deve constar
   expressamente dos instrumentos contratuais (art. 45). Para o
   capital dos accionistas, a utilização para absorção de perdas
   independe da data de constituição ou aquisição.

### 14.5.4 Fundos de resolução e o dinheiro público como último recurso

- **Arts. 8º–23:** fundos garantidores de crédito e fundos de
  resolução, administrados por pessoas jurídicas de direito
  privado constituídas pelas próprias instituições (art. 9º). O
  mesmo conjunto de instituições pode confiar a administração dos
  dois fundos à mesma pessoa jurídica. A administradora sujeita-se
  a autorização do regulador e pode constituir instituição
  financeira, capitalizada com os recursos dos fundos, como
  instrumento operacional (art. 10). Os recursos dos fundos têm
  protecção legal (arts. 12, 14, 15 e 19) e a actuação das
  administradoras é coordenada com as Autoridades de Resolução
  (arts. 13, 16 e 17). Os fundos garantidores existentes terão
  prazo para se adequar (art. 18).
- **Empréstimos da União aos fundos de resolução:** só mediante
  proposta do CMN e se (i) esgotados os recursos privados —
  accionistas e subordinados perderam o capital e o fundo de
  resolução foi exaurido; (ii) a quebra implicar risco sistémico
  ou grave ameaça ao SFN, ao SPB ou ao sistema de seguros e
  previdência; e (iii) a Autoridade de Resolução certificar que
  as medidas do Plano de Recuperação são insuficientes.
  Empresta-se ao **fundo**, não à instituição — e todo o conjunto
  de associados responde pelo reembolso ao Tesouro.
- **Capitalização directa da União na instituição:** só depois de
  ultrapassado o limite máximo de empréstimo do fundo, por
  autorização do CMN, em condições de reembolso definidas pelo
  CMN, podendo ser por subscrição de acções ordinárias ou
  preferenciais (estas com prioridade no reembolso e nos
  dividendos). A União é sempre a última a entrar e a primeira a
  ser ressarcida (EMI §§36–39).
- Na prática: accionistas → subordinados → depositantes grandes
  (se for o caso) → fundo de resolução → empréstimo da União ao
  fundo → capitalização directa da União. Cada degrau só depois
  de esgotado o anterior.

### 14.5.5 Salvaguardas: NCWO, revisão judicial, responsabilidade

- **NCWO (EMI §§54–55):** se for possível determinar que o valor
  recebido por um credor cujos créditos foram convertidos em
  capital é inferior ao que receberia na Liquidação Compulsória,
  cabe à Autoridade de Resolução **indemnizar o credor pela
  diferença**, mediante solicitação administrativa. É a
  transposição do princípio FSB "no creditor worse off than in
  liquidation" — e é também o ponto onde o projecto mais precisa
  de números credíveis: a indemnização depende de uma avaliação
  contrafactual (o que a liquidação pagaria), que hoje ninguém
  consegue produzir em tempo real. Ver §14.10.
- **Revisão judicial (EMI §53, KA 5):** decisões judiciais sobre
  actos da Autoridade de Resolução limitam-se ao exame da
  legalidade, e os recursos têm sempre efeito suspensivo.
- **Responsabilidade (EMI §56, KA 2):** agentes públicos das
  Autoridades de Resolução, Administrador do Regime, Liquidante e
  administradores de instituições de transição e de fundos não
  respondem pessoalmente por actos de boa-fé, salvo dolo ou fraude.
- **Responsabilidade de ex-administradores e controladores
  (Capítulo VII):** apurada em inquérito administrativo e remetida
  ao Ministério Público; controladores e ex-directores ficam com
  todos os bens indisponíveis até completa apuração (EMI §49).
- **Falência (Capítulo VIII):** rito próprio, sempre iniciado por
  determinação da Autoridade de Resolução, para que a falência
  seja decretada logo que o pedido, devidamente instruído, seja
  ajuizado.
- **Cooperação transfronteiriça (Capítulo IX, KA 7):**
  reconhecimento e execução de medidas de resolução de outras
  jurisdições, com recusa possível quando houver risco à
  estabilidade, tratamento não equitativo a credores nacionais,
  impacto fiscal relevante ou contrariedade ao ordenamento.
- **Revogações (EMI §58):** Lei nº 6.024/1974; arts. 1º a 15 e 19
  do DL 2.321/1987; arts. 1º a 8º da Lei nº 9.447/1997; e
  dispositivos de várias outras leis.

### 14.5.6 Liquidação Compulsória — o aperfeiçoamento da liquidação extrajudicial

Capítulo IV: retira a instituição do mercado sob acompanhamento
do regulador, com os credores submetidos ao regime concursal, e
encerra o processo celeremente — por falência (o Judiciário está
melhor preparado para o processo concursal do que as autoridades
administrativas) ou por outros instrumentos de saída rápida.
Novidades face à Lei 6.024/1974: liquidante pessoa natural ou
jurídica; conselho de credores; habilitação da parcela
incontroversa do crédito mesmo havendo discussão judicial; regras
para alienação de activos; credores podem usar os seus créditos
na aquisição de activos; encerramento célere ainda que não seja
possível a satisfação integral dos credores. Regras específicas
para cooperativas de crédito, administradoras de consórcios e
administradoras de fundos de investimento.

## 14.6 Tramitação: sete anos parado, uma votação falhada por cinco votos

- **23 dez 2019:** apresentação do PLP 281/2019 pelo Poder
  Executivo. Regime de tramitação: prioridade.
- **10 mar 2023:** requerimento de urgência (REQ 1555/2023, Dep.
  Marcelo Queiroz e outros).
- **12 nov 2024:** urgência aprovada no Plenário.
- **18 nov 2024:** designado relator — Dep. Marcelo Queiroz
  (PP/RJ).
- **14 out 2026:** o Plenário rejeitou, por **252 votos a 176**,
  a subemenda substitutiva ao projecto. Faltaram **cinco votos**
  para a maioria absoluta de 257 exigida para lei complementar.
  A rejeição atingiu apenas a subemenda; a votação dos demais
  pontos foi adiada e o projecto original **continua em
  tramitação**, sem deliberação final. O substitutivo de Queiroz,
  segundo a cobertura da votação, previa o capital reduzido a
  R$ 1, a conversão de créditos em acções antes de qualquer
  dinheiro público e um regime de responsabilidade subjectiva com
  inversão do ónus da prova para administradores e controladores.
- **Projectos derivados (2026):** o caso Master (§14.9) gerou
  propostas no Senado — PLP 30/2026 (riscos associados às
  garantias do FGC), PL 1.141/2026 (responsabilidade de
  instituições que distribuem títulos bancários), PL 1.335/2026
  (penas mais duras para fraudes financeiras) e, na Câmara, PL
  373/2026 (governança e actuação preventiva do FGC). Nenhum
  deles é lei; estão em tramitação.

Leitura: o Brasil tem o desenho pronto desde 2019 e a urgência
aprovada desde 2024, mas a lei não passa. O custo dessa paralisia
é visível no §14.9: quando a crise chegou, em 2025–2026, o único
instrumento disponível era a liquidação extrajudicial de 1974.

## 14.7 O que já existe sem a lei: o PRSO

O planeamento de recuperação e resolução — o KA 11 — foi
antecipado por via regulamentar, sem esperar pelo PLP:

- **Consulta pública:** edital de 24 de Janeiro de 2024, aberta
  até 8 de Março de 2024, com minutas de normas sobre o processo
  de planeamento e o Plano de Recuperação e de Saída Organizada
  (PRSO).
- **Resolução CMN nº 5.187, de 28 de Novembro de 2024** (DOU 2
  de Dezembro de 2024, em vigor em 1 de Janeiro de 2025):
  dispõe sobre o processo de planeamento da recuperação e da
  resolução de instituições financeiras e demais autorizadas pelo
  BCB. O **art. 2º** obriga as instituições do Segmento 1 (S1) —
  bancos com porte igual ou maior a 10% do PIB ou actividade
  internacional relevante — a implementar o planeamento e a
  elaborar e remeter o PRSO ao BCB. O **art. 3º** permite ao BCB
  estender a exigência a instituições fora do S1 que desempenhem
  funções críticas. O planeamento abrange todo o conglomerado
  prudencial e as entidades do grupo económico com linhas de
  negócio principais, serviços essenciais ou funções críticas.
- **Resolução BCB nº 440, de 28 de Novembro de 2024:** o mesmo
  regime para instituições de pagamento que desempenhem funções
  críticas, por determinação do BCB, com prazo não inferior a
  doze meses.
- **Instrução Normativa BCB nº 573, de 20 de Dezembro de 2024:**
  fixou as datas do primeiro PRSO — em duas partes, **31 de
  Julho de 2025 e 31 de Dezembro de 2025** — e periodicidade
  bienal a partir daí (próximo plano: 31 de Julho de 2027).
- **Conteúdo mínimo do PRSO:** perfil organizacional, estrutura
  de suporte, governança do processo, estratégias de recuperação
  e de resolução, auto-avaliação da capacidade de recuperação e
  da resolubilidade, plano de acção para eliminação ou mitigação
  de barreiras e riscos, e plano de comunicação — com cenários de
  stresse abrangentes (desvalorização de activos, escassez de
  liquidez, crises reputacionais). O Itaú Unibanco, por exemplo,
  descreve o seu PRSO no relatório Pilar 3 do 1º trimestre de
  2025: o plano é revisto anualmente e submetido à aprovação do
  Conselho de Administração.

Ou seja: o Brasil já exige o plano. O que falta é o poder — o
bail-in, a instituição de transição e o fundo de resolução só
existem no projecto de lei. O plano sem o poder é um mapa sem
estrada.

## 14.8 O que acontece com o depositante

### 14.8.1 Hoje, na liquidação extrajudicial

1. O BCB decreta a liquidação; os negócios são interrompidos e
   as movimentações suspensas.
2. O liquidante levanta o património e organiza a lista de
   credores. O FGC só paga depois de receber do liquidante a
   lista consolidada de credores com direito à garantia — o
   gargalo do processo (doc 12, §12.5.2). O prazo médio para o
   início dos pagamentos é de cerca de 30 dias (comunicado do
   FGC, 18 nov 2025); não há prazo legal.
3. O FGC paga até **R$ 250 mil por CPF ou CNPJ, por
   conglomerado**, com tecto de **R$ 1 milhão em 4 anos**, nos
   produtos cobertos (conta, CDB, LCI, LCA, entre outros).
4. O que excede o tecto, ou está fora da cobertura, entra na fila
   de credores da massa liquidanda — e recebe se sobrar dinheiro
   depois da venda dos activos, na ordem de prioridade da lei.
   Pode levar anos.
5. Bens de controladores e ex-administradores ficam
   indisponíveis (Lei 6.024/1974, art. 36; Lei 9.447/1997).

### 14.8.2 No PLP 281/2019, se aprovado

- A parcela dos depósitos até R$ 250 mil — a coberta pelo seguro
  — está salva do bail-in, segundo a cobertura do projecto no
  Valor; a EMI, por seu lado, classifica a extensão do bail-in
  aos demais credores como "excepcionalíssima" (§33). Os dois
  textos apontam na mesma direcção, mas a redacção final da lei
  é que fixará o tratamento exacto — **não citar como facto
  fechado até a lei ser aprovada**.
- Depósitos acima do tecto podem ser chamados a absorver perdas
  ou a recompor o capital — mas o BCB pode dispensá-los para
  evitar contágio de bancos saudáveis; nesse caso, a solução pode
  (não necessariamente deve) usar dinheiro público, depois de
  esgotados os fundos privados.
- Na Estabilização, os depósitos podem ficar suspensos por até
  dois dias úteis (art. 30) — o preço da continuidade das funções
  críticas.
- Na Liquidação Compulsória, o depositante continua a ser credor
  da massa, mas com um processo desenhado para encerrar depressa
  e com o FGC a pagar a parcela garantida a partir da lista do
  liquidante.

A diferença prática entre os dois mundos é esta: hoje, o
depositante descobre a quebra pela imprensa e espera meses pelo
FGC; no regime projectado, o depositante de até R$ 250 mil tem a
sua posição protegida por desenho, e o banco pode continuar a
funcionar enquanto é resolvido.

## 14.9 O caso Master como teste de estresse do regime vigente

O caso é tratado do ângulo do fundo garantidor no doc 12, §12.5
(números do relatório anual do FGC). Aqui, apenas o ângulo da
resolução — o que o regime vigente conseguiu e não conseguiu
fazer. Nenhuma afirmação de solvência ou insolvência sobre banco
nomeado é feita pelo projecto: os factos abaixo são actos do BCB
e comunicados do FGC.

- **18 nov 2025:** o BCB decretou a liquidação extrajudicial do
  Banco Master S.A., do Banco Master de Investimento S.A., do
  Banco Letsbank S.A. e da Master S.A. Corretora de Câmbio
  (Atos do Presidente nº 1.369, 1.371, 1.372 e 1.373), por grave
  crise de liquidez, comprometimento significativo da situação
  económico-financeira e graves violações às normas do SFN; e o
  RAET do Banco Master Múltiplo S.A., por haver possibilidade
  concreta de solução que preservasse o funcionamento da sua
  controlada Will Financeira. O conglomerado representava 0,57%
  dos activos totais e 0,55% das captações do SFN (BCB).
- **FGC:** base estimada de 1,6 milhão de credores elegíveis,
  cerca de R$ 41 bilhões a pagar (comunicado do FGC, 18 nov
  2025). Os valores efectivamente pagos depois disso, divulgados
  na imprensa, divergem por escopo e data (R$ 28,8 bi só no
  Master a ~570 mil credores; R$ 32,5 bi até ao fim de Janeiro de
  2026; R$ 40,5 bi no primeiro semestre de 2026; R$ 54,8 bi no
  total do grupo) — ver doc 12, §12.5, para os números do
  relatório anual do FGC, que são a âncora.
- **21 jan 2026:** liquidação extrajudicial do Will Bank.
- **2026:** 21 liquidações extrajudiciais decretadas até Novembro
  (11 ligadas ao círculo do Master, segundo a imprensa); a
  **4 dez 2026**, mais três — BMP Sociedade de Crédito Direto,
  BMP Sociedade de Crédito ao Microempreendedor e à Empresa de
  Pequeno Porte (Atos nº 1.395 e 1.396; violações graves,
  reiteradas e persistentes) e Conta Pronta Instituição de
  Pagamento (situação económico-financeira comprometida) —
  elevando o total de 2026 para **24**. Nenhuma das três tinha
  captações por instrumentos cobertos pelo FGC; o conglomerado
  BMP representava 0,012% dos activos do SFN e a Conta Pronta
  menos de 0,00015%.
- **4 dez 2026:** o FGC afastou preventivamente o seu
  director-presidente, Daniel Lima, após a divulgação de
  mensagens trocadas com Daniel Vorcaro entre 2023 e 2025
  (452 mensagens de WhatsApp, 52 ligações e cerca de dez
  encontros presenciais, segundo a imprensa). Há investigação
  interna em curso, supervisionada por profissionais externos
  independentes; a existência das mensagens, por si só, não
  comprova irregularidades. O episódio é relevante para o
  projecto porque o PLP 281/2019 prevê que a mesma pessoa
  jurídica que administra o fundo garantidor administre também o
  fundo de resolução (§14.5.4) — a governança do fundo é parte do
  regime de resolução, não um detalhe.

O que o caso mostra, do ponto de vista da resolução:

1. **O regime vigente consegue liquidar, mas não consegue
   estabilizar.** Não há instrumento para manter funções críticas
   a funcionar enquanto se procura um comprador — a única
   alternativa foi o RAET do Master Múltiplo, desenhado para
   outro fim. Num banco maior, com funções críticas reais
   (pagamentos, Pix, contas de milhões de pessoas), a liquidação
   pura seria a descontinuidade abrupta que o FSB manda evitar.
2. **O custo caiu sobre o fundo garantidor.** O FGC — e, por
   trás dele, as instituições associadas que o financiam —
   absorveu a maior operação da sua história. O fundo de
   resolução do PLP existe precisamente para que a factura da
   resolução não caia sobre o fundo de garantia dos depósitos.
3. **A fraude foi detectada tarde.** O BCB identificou operações
   estruturadas de cerca de R$ 11,5 bilhões entre Julho de 2023
   e Julho de 2024 que considerou incompatíveis com as regras
   prudenciais (segundo a imprensa), e o FGC destinou R$ 4,3
   bilhões em operações de assistência entre Maio e Outubro de
   2025. Um registo público e contínuo de passivos — a prova que
   este projecto propõe — não impede a fraude contabilística, mas
   torna muito mais difícil escondê-la durante dois anos: os
   números deixam de ser uma declaração do banco e passam a ser
   uma afirmação verificável por terceiros.
4. **A paralisia legislativa tem custo.** O PLP 281/2019 estava
   pronto em 2019; a votação falhou por cinco votos em Outubro
   de 2026, um ano depois da liquidação do Master.

## 14.10 Implicações para o BankProof

1. **A prova é um insumo do gatilho (art. 4º do PLP).** Os
   parâmetros que disparam a resolução dependem de detectar a
   inviabilidade cedo. Um banco que publica diariamente uma prova
   de passivos verificável dá à autoridade um sinal contínuo —
   e ao mercado um sinal que não depende da palavra do banco.
2. **A prova é um insumo da avaliação independente (art. 33).**
   A avaliação que precede transferências e bail-in precisa de um
   balanço credível. A prova de passivos, combinada com a prova
   de activos (§05), é a matéria-prima dessa avaliação.
3. **A prova é um insumo da indemnização NCWO (§14.5.5).** A
   indemnização por "pior do que na liquidação" exige comparar o
   que o credor recebeu com o que receberia na liquidação. Sem
   um registo de passivos auditável e granular, esse contrafactual
   é uma estimativa contestável; com ele, é um cálculo.
4. **A prova é um insumo do PRSO.** O plano de recuperação e
   saída organizada exige o mapa de passivos por hierarquia,
   vencimento e depositante. O objecto de prova do BankProof é
   esse mapa, em forma verificável — o PRSO pode referenciá-lo
   em vez de o reconstruir a cada dois anos.
5. **O bail-in precisa de um registo de passivos em que se
   confie.** Converter créditos em capital exige saber, sem
   ambiguidade, quem são os credores, quanto cada um tem e em que
   posição da hierarquia está. A árvore de Merkle com soma
   (§04) é essa lista, com prova de inclusão por depositante.
6. **A fronteira dos R$ 250 mil precisa de agregação por
   depositante.** Proteger a parcela garantida exige somar todos
   os produtos cobertos de cada CPF/CNPJ por conglomerado — o
   tecto de R$ 1 milhão em 4 anos exige ainda o histórico. A
   prova de passivos já agrega por depositante; a extensão para o
   histórico de garantias pagas é um requisito a especificar.
7. **A prova não substitui a resolução — e não deve prometer
   isso.** A prova detecta e documenta; a resolução decide e
   executa, com poderes que só a lei dá. O projecto deve dizer
   isto com clareza: BankProof é o sensor e o registo, não o
   juiz. E deve dizer também o seu limite honesto: a prova
   verifica que os números declarados satisfazem as invariantes
   (passivos = soma das contas; activos ≥ passivos); não verifica
   que os números declarados são verdadeiros — essa é a função da
   auditoria e da supervisão, que a prova torna mais eficaz mas
   não substitui (doc 07).

## Bibliografia — round 12

- Banco Central do Brasil; Ministério da Economia. Exposição de
  Motivos Interministerial nº 57/2019 (BACEN/ME), 22 out 2019.
  Planalto. Lida integralmente neste round (58 parágrafos):
  âmbito, dois regimes, autoridades, fundos, bail-in, NCWO,
  União como último recurso, revogações.
- Congresso Nacional. Projeto de Lei Complementar nº 281/2019.
  Ementa e tramitação. Em tramitação; urgência aprovada 12 nov
  2024; relator Dep. Marcelo Queiroz (PP/RJ); subemenda
  substitutiva rejeitada em 14 out 2026 por 252 votos a 176.
- Lei nº 6.024, de 13 de março de 1974. Intervenção e liquidação
  extrajudicial de instituições financeiras. Arts. 1º, 2º, 15,
  36, 39–41.
- Decreto-Lei nº 2.321, de 25 de fevereiro de 1987. Regime de
  Administração Especial Temporária.
- Lei nº 9.447, de 14 de março de 1997. Responsabilidade
  solidária de controladores; indisponibilidade de bens;
  auditoria independente no inquérito. Arts. 1º–5º.
- Lei nº 14.650, de 2023. Institui o Dia Nacional da Diálise.
  Citada apenas para corrigir a confusão com a lei de resolução.
- Conselho Monetário Nacional. Resolução CMN nº 5.187, de 28 de
  novembro de 2024 (DOU 2 dez 2024). Planeamento da recuperação
  e da resolução; PRSO; S1. Arts. 2º–4º.
- Banco Central do Brasil. Resolução BCB nº 440, de 28 de
  novembro de 2024. PRSO para instituições de pagamento com
  funções críticas.
- Banco Central do Brasil. Instrução Normativa BCB nº 573, de 20
  de dezembro de 2024. Datas do primeiro PRSO. Citada via
  levantamento secundário (Line4, verificado em 20 nov 2026).
- Banco Central do Brasil. Edital de Consulta Pública, 24 jan
  2024 (aberta até 8 mar 2024). Propostas de normas sobre
  recuperação e resolução e PRSO.
- Financial Stability Board. *Key Attributes of Effective
  Resolution Regimes for Financial Institutions*, out 2011
  (anexos sectoriais e orientações de implementação, out 2014).
  Metodologia de avaliação para o sector bancário, 19 out 2016.
- Parlamento Europeu e Conselho. Directiva 2014/59/UE (BRRD),
  15 mai 2014. Bail-in a partir de 2016; art. 44(5) (mínimo de
  8% de passivos e fundos próprios); art. 45 (MREL).
- European Banking Authority. *Final Draft Regulatory Technical
  Standards on criteria for determining the minimum requirement
  for own funds and eligible liabilities*, EBA/RTS/2015/05,
  3 jul 2015.
- Dodd-Frank Wall Street Reform and Consumer Protection Act,
  Título II (Orderly Liquidation Authority), 2010. FDIC,
  *Single Point of Entry* — aviso no Federal Register, 18 dez
  2013. Wilmarth, A. E. (2016), "SPOE + TLAC = More Bailouts
  for Wall Street", *Banking & Financial Services Policy
  Report* 35(3).
- Fundo Garantidor de Créditos. *Comunicado ao Mercado:
  Pagamento de Garantias — Liquidação extrajudicial do Banco
  Master, Banco Master de Investimento, Banco Letsbank e Master
  Corretora de Câmbio*, 18 nov 2025. Atos do Presidente do BCB
  nº 1.369, 1.371, 1.372 e 1.373; ~1,6 milhão de credores
  elegíveis; ~R$ 41 bilhões; prazo médio de 30 dias para início
  dos pagamentos.
- Fundo Garantidor de Créditos (2026). *Annual Report 2025*.
  Números do caso Master citados via doc 12, §12.5 (provisão
  R$ 40,6 bi; R$ 29,1 bi a pagar até ao fim de 2025; 698 mil
  credores).
- Itaú Unibanco Holding S.A. *Gerenciamento de Riscos e Capital
  — Pilar 3*, 1º trimestre de 2025. Secção "Plano de Recuperação
  e Saída Organizada" (Resolução CMN 5.187/2024).
- Revista da PGBC, v. 16, n. 2, dez 2022. "Regime de Liquidação
  Extrajudicial de Instituições Financeiras Regulado pelo BC:
  uma análise sob os aspectos da morosidade e da
  responsabilização civil de ex-administradores".
- Ribeiro, A. "Lei amplia arsenal do BC contra quebra de bancos".
  Fundação Astrojildo Pereira (síntese do projecto no Valor).
  Cascata de perdas; capital reduzido a R$ 1,00; depósitos até
  R$ 250 mil salvos; fundo de resolução gerido pelo FGC.
- Câmara dos Deputados / imprensa, out–nov 2026. Votação de 14
  out 2026 (252–176); projectos derivados PLP 30/2026, PL
  1.141/2026, PL 1.335/2026, PL 373/2026. Via Gazeta do Paraná,
  TV7 e Cidadão Consumidor (Nov 2026).
- Imprensa, dez 2026. Liquidações de 4 dez 2026 (BMP SCD, BMP
  SCMEPP, Conta Pronta; total de 2026 passa de 21 para 24) e
  afastamento do director-presidente do FGC (Daniel Lima).
  Via Gazeta Mercantil, PSNA, Marca Legal, Investidor10,
  Atom Educacional e Cláudio Dantas — registado como
  reportado na imprensa, não verificado em fonte primária.
