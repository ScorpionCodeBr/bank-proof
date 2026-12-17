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
   (FSB, Atributo-Chave 3.1). Uma prova pública e diária de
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
  consegue produzir no momento da avaliação. Ver §14.10.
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

  **O que a Operação Cliente Fantasma alega (round 98;
  relatório de 210 páginas da PF, via Times Brasil | CNBC,
  a partir do documento obtido pelo Estadão; indiciamento
  não é condenação):** o mecanismo teria sido desenhado para
  induzir ao erro quatro destinatários — BCB, Judiciário,
  credores e Coaf — mantendo clientes invisíveis: contas
  alegadamente não informadas ao Cadastro de Clientes do
  Sistema Financeiro (CCS), ou informadas com atraso, com
  mensagens internas tratando o envio ao CCS como medida
  capaz de prejudicar os negócios; protecção patrimonial
  contra bloqueios judiciais alegadamente oferecida como
  diferencial comercial, mediante remuneração, a clientes
  que valorizavam a "não visibilidade perante o sistema";
  informações sobre medidas judiciais e investigações
  sigilosas alegadamente repassadas a clientes e parceiros;
  operações atípicas alegadamente não comunicadas ao Coaf.
  A operação é desdobramento das operações Alcaçaria e
  Tai-Pan, que identificaram movimentações estimadas em
  R$ 25 bilhões ligadas a recursos do crime organizado,
  incluindo mais de R$ 1 bilhão em depósitos em espécie
  entre 2021 e 2024, em parte destinados ao exterior por
  meio de criptoactivos. Os actos documentados remontam
  pelo menos a maio de 2021; a PF avalia enquadramento no
  artigo 5º da Lei nº 7.492/1986 (apropriação ou desvio de
  valores de clientes). Uma inspecção do BCB concluída em
  dezembro de 2024 já tinha identificado 25 apontamentos
  de deficiências nos controlos. O Globo, via Matriz de
  Risco, descreve o arranjo alegado: o saldo do cliente
  era transferido para uma conta garantia e a instituição
  emprestava-lhe o mesmo valor, de modo que a conta
  aparecia zerada para eventuais bloqueios judiciais.
  **O que o balancete público mostra (round 98; Matriz de
  Risco, a partir dos balancetes do BCB, documento 4010):**
  o dinheiro dos clientes estava no balanço — R$ 1,5
  bilhão em contas pré-pagas na SCMEPP em setembro de
  2026, lastreados por R$ 1,6 bilhão em operações
  compromissadas (109%), com o indicador de saldo protegido
  no máximo. O ataque à C&M aparece no balancete: as
  reservas livres da SCMEPP no BCB caíram de R$ 438
  milhões em maio de 2025 para R$ 5 milhões em junho, e o
  resultado de junho foi negativo em R$ 116 milhões na
  SCMEPP e R$ 87 milhões na SCD; cerca de R$ 160 milhões
  dos R$ 541 milhões desviados foram recuperados nas
  primeiras 48 horas. Depois do ataque, a instituição
  encolhe: o saldo das contas caiu do pico de R$ 3,2
  bilhões (outubro de 2024) para R$ 1,5 bilhão (setembro de
  2026), e o volume de transacções de pagamento de R$ 26,9
  bilhões (dezembro de 2025) para R$ 17,4 bilhões
  (setembro de 2026). No segundo semestre de 2025, cerca
  de R$ 118 milhões saíram do património como remuneração
  aos sócios (R$ 55 milhões distribuídos pela SCD em
  novembro, R$ 60 milhões declarados pela SCMEPP em
  dezembro, R$ 56 milhões ainda a pagar em setembro de
  2026). **Mecânica da liquidação (Lei nº 6.024/1974):**
  suspensão das acções e execuções, vencimento antecipado
  das obrigações, aviso do liquidante com prazo de 20 a 40
  dias para declaração dos créditos (arts. 18 e 22), e o
  dinheiro de terceiros não integra o espólio, podendo ser
  recuperado por pedido de restituição (art. 34; Lei
  nº 11,101/2005, art. 85); canal publicado:
  liquidacao@moneyp.com.br, telefone 4003-8389; até às
  21h10 de 4 de dezembro de 2026 não tinha sido localizado
  aviso com prazo específico nos canais oficiais. Os actos
  foram publicados no DOU em 7 de dezembro de 2026
  (Comunicados nº 46.437, 46.438 e 46.439). O BCB abre
  ainda inquérito sobre as causas da liquidação e a
  responsabilidade dos administradores (art. 41).
  **A pegada nos fundos (round 108; UOL Economia, 7 dez
  2026, a partir de documentos enviados à CVM entre 4 e 7
  de dezembro):** pelo menos 54 fundos ou classes já se
  tinham manifestado até 7 de dezembro; nove carteiras
  informaram R$ 1,26 bilhão em créditos endossados pela
  BMP em 30 de novembro, já descontadas as provisões —
  dois fundos ligados à Solfácil concentram R$ 805,4
  milhões desse total (Solfácil VII R$ 728,4 milhões,
  87,5% do património líquido; Solfácil II R$ 77 milhões,
  95,9%), embora nesses dois os devedores paguem
  directamente aos fundos, sem passar pela BMP; a maior
  concentração é a do TKO I, R$ 162,9 milhões, 99,8% da
  Classe A. Pelo menos três fundos (Ironwood Consig Multi
  I, Storrberg, Saque FGTS) informaram que a BMP recebia e
  repassava as parcelas dos devedores e suspenderam novos
  investimentos, amortizações e compras de recebíveis; o
  fundo JP MM pôs a continuidade ou a liquidação a voto
  dos cotistas até 22 de dezembro. Fora dos fundos, a
  Vitrify contou a BMP em pelo menos 105 operações de
  securitização com R$ 8,1 bilhões de saldo devedor em 3
  de dezembro — em 63 (R$ 3 bilhões) como banco
  depositário ou titular das contas de recebimento ou de
  garantia, em 33 (R$ 4,3 bilhões) como credora original
  ou endossante; saldo devedor não é dinheiro depositado
  na BMP, e o levantamento não informa quanto havia
  efectivamente nessas contas. Daniel Coquieri (Liqi),
  citado pelo UOL, contou 168 FIDCs que declararam uma
  entidade BMP como cedente em informações à CVM de
  setembro a novembro, R$ 22 bilhões de património em
  outubro, cerca de R$ 8,9 bilhões em créditos atribuídos
  à BMP nos 135 com percentuais consistentes e BMP com
  pelo menos metade da carteira em 53. As três contagens
  — 157 (PSNA), 168 (Liqi) e 171 (Matriz de Risco) —
  diferem por universo, data e definição de exposição
  (cedente, endossante ou conta de pagamento) e nenhuma
  fonte as reconcilia ainda; concordam no mecanismo: o
  risco corre pelo caminho do pagamento, não pelo
  crédito — se o dinheiro do devedor tinha de passar pelas
  contas da BMP para chegar ao fundo. Do lado dos
  credores, o informativo da Barroso Advogados Associados
  (datado de 9 de dezembro, publicado a 10, lido
  directamente no round 108) regista a liquidação ainda
  em fase inicial — levantamento de activo e passivo e
  identificação de credores antes do aviso oficial — mas
  já é possível protocolar pedidos de restituição, e a
  prova exigida é exactamente uma prova de registo:
  contrato da conta, extractos que provem o saldo em 4 de
  dezembro de 2026, documentos que provem a segregação
  contabilística (o valor registado como passivo perante
  o titular, não como caixa próprio) e memória de cálculo
  de conciliação. Não há prazo estimável de devolução, e
  qualquer previsão divulgada pela instituição não tem
  eficácia jurídica. O aviso do liquidante com prazo
  específico para declaração de créditos continuava por
  localizar nesta ronda.

  **Quarta contagem, mecânica do caminho e ofício da
  ANFIDC (round 118; 11 dez 2026).** A retrospectiva 2026
  da indústria de FIDCs da Uqbar (Ronan Messias, publicada
  a 11 de dezembro de 2026, lida directamente) regista que
  em apenas quatro dias 63 FIDCs publicaram fatos
  relevantes sobre a liquidação da BMP, elevando para pelo
  menos 175 o número de fundos com vínculos identificados
  com o grupo — muitos dos quais não constavam como
  expostos nos informes mensais de outubro. São agora
  quatro contagens por reconciliar (157 PSNA, 168 Liqi,
  171 Matriz de Risco, 175 Uqbar), e a mais recente é a
  maior: exposição que só aparece quando o fundo a anuncia
  não estava em registo nenhum que alguém lesse. Contexto
  da mesma fonte: PL recorde de R$ 959,7 mil milhões em
  outubro de 2026, 4.339 fundos, e 120 fundos operacionais
  (R$ 72,2 mil milhões de último PL conhecido) ausentes da
  base de informes mensais em setembro. Na mecânica, o
  mapeamento da Credit Guide noticiado pelo Televendas &
  Cobrança (dezembro de 2026, lido directamente; origem
  Valor Econômico) mostra por que trocar de bancarizadora
  não liberta o fluxo antigo: nos fundos de antecipação
  do saque-aniversário do FGTS, a Caixa, agente operador
  do FGTS, paga as parcelas não ao fundo mas à conta do
  banco emissor da CCB, que repassa em até um dia útil —
  cinco fundos (Via Invest II, Poupacred, NXFS, Ironwood
  Consig Multi I, FGTS MT II) têm R$ 480 milhões cedidos
  pela BMP, todos com compras e amortizações suspensas até
  assembleia, e a Caixa esclarece em nota que, na
  liquidação extrajudicial, os repasses permanecem
  direcionados à instituição originária, sob gestão do
  liquidante; no Via Invest II, a substituta (QI SCD) só
  assume operações novas, não as CCBs antigas. No NTZ
  Consignado Público, os descontos em folha vão para conta
  escrow em nome da BMP SCMEPP dada em garantia ao fundo,
  e tirar o fluxo de lá exige transferir o código de
  desconto para outra instituição com aprovação dos
  cotistas — até lá, o dinheiro continua a entrar na conta
  da liquidada. A maior exposição de gestora no top-35 da
  Credit Guide era a Régia Capital, cerca de R$ 1,4 mil
  milhões e o maior número de classes, mas só como agente
  bancarizador, sem fluxos financeiros pela BMP e sem
  novas aquisições desde julho de 2026 — exposição no
  nome, não no caminho. Do lado dos credores, a ANFIDC
  (Associação Nacional dos Participantes em FIDCs)
  informou a 9 de dezembro de 2026 (noticiado pelo JBR,
  lido directamente) ter enviado ofício ao liquidante da
  BMP, com cópia ao BCB, pedindo a liberação dos saldos
  dos fundos em contas de pagamento, prazos e
  procedimentos de restituição e esclarecimentos sobre
  pagamentos posteriores ao decreto; o fundamento é o
  art. 12 da Lei nº 12.865/2013 — recursos em contas de
  pagamento são patrimônio separado, não integram os
  activos da liquidada nem pagam as suas dívidas ou
  despesas de liquidação — e a orientação do Manual do
  Liquidante do BCB de transferir a gestão das contas de
  pagamento o mais rapidamente possível ou devolver os
  saldos. A segregação que a lei já declara está a ser
  exigida por ofício, fundo a fundo, depois do facto.
  **O outro lado da mesma liquidação — Conta Pronta e as
  comissões (round 178; Portas, dez 2026, lido directamente):**
  a liquidante da Conta Pronta é a Converse Administração de
  Falências e Empresas em Recuperação Ltda. (Ato nº 1.397/2026;
  termo legal 5 de outubro de 2026), ainda na fase inicial de
  identificação de credores e levantamento de bens e dívidas,
  sem informações individualizadas sobre saldos nem prazos ou
  procedimentos de restituição; o BCB não informou se há falta
  de recursos para cobrir os saldos dos clientes, e o número de
  corretores afectados e o volume de comissões pendentes não
  foram divulgados. O Creci-SP notificou Secovi, Abrainc, CBIC
  e Cofeci defendendo que construtoras e imobiliárias que
  escolheram a Conta Pronta como intermediária assumam as
  comissões que não chegaram aos corretores. A análise jurídica
  ouvida pelo Portas distingue quatro posições do dinheiro —
  já creditado na conta do corretor (património separado, art.
  12 da Lei nº 12.865/2013, sem teto, mas sem garantia de
  reposição se faltarem recursos), em trânsito entre
  instituições (art. 12-A), aguardando liberação da imobiliária,
  ou ainda não pago (aparecer no sistema não prova pagamento) —
  e a responsabilidade muda em cada uma. É a mesma lição do
  BMP vista do lado do credor pequeno: a segregação legal só
  protege quem consegue provar, com registos datados, em que
  estágio e em cuja titularidade o dinheiro estava no instante
  do decreto — exactamente o registo que uma prova pública de
  passivos tornaria verificável antes, não reconstruível depois
  por ofício e por disputa contratual.
  **Contraste europeu — a capacidade de absorver perdas
  também vence (round 188; EBA, dashboard MREL semestral
  de 2 dez 2026, dados de 30 jun 2026, via Valeuroscope,
  dez 2026, lido directamente, e MondoVisione, 2 dez
  2026):** requisitos médios externos de MREL (com o
  combined buffer) de 28,6% dos RWA para G-SIIs, 28,4%
  para top-tier/fished e 24,6% para as restantes;
  recursos externos de cerca de 34,5% do TREA na amostra
  constante, com shortfall agregado de cerca de
  €500 milhões (contra €600 milhões em dez 2025) — mas
  €247 mil milhões de passivos elegíveis (19% do total)
  precisam de ser rolados nos 12 meses seguintes porque
  o prazo residual cai abaixo de um ano e deixam de
  contar para o MREL antes de vencerem contratualmente
  (dashboard anterior: €231 mil milhões). Bail-in é a
  estratégia preferida para 95% dos RWA cobertos, mas
  só 63% das decisões (37% transferência); a variação
  face à edição anterior reflecte sobretudo mudanças de
  estratégia num Estado-Membro, incluindo reclassificação
  para liquidação. Lição para o BankProof: um rácio de
  solvência num instante não diz quando a capacidade de
  absorção expira — o snapshot devia carregar o perfil
  de vencimento/elegibilidade dos passivos que contam
  para a absorção, não só o seu total no dia da foto.
  Perímetros EBA e SRB (dashboard H1 2026 de 11 dez
  2026, já registado) diferem e não se somam.
  **Actualização round 198 (14 dez 2026) — três
  relógios da capacidade de absorção:** (i) *elegibilidade*
  — o requisito médio de subordinação no mesmo dashboard
  EBA é de 21,7% dos RWA para G-SIIs e 21,3% para
  top-tier/fished (SCLA, dez 2026, via excerto de busca;
  anexo estatístico de 1,76 MB não lido), ou seja, nem
  todo o MREL conta igual: a parte subordinada é menor
  que o requisito externo total; (ii) *opção do emissor*
  — AInvest (11 dez 2026, via excerto de busca, citando
  Bloomberg/Morgan Stanley) regista o diferencial de
  yield entre AT1 de reset alto e baixo no nível mais
  estreito em mais de quatro anos, próximo de zero,
  contra mais de 3 pontos percentuais em 2023, com
  dispersão europeia em mínimo recorde: o mercado
  precifica perto de zero a opção do banco de não
  resgatar na primeira call, tratando um perpétuo como
  nota de cinco anos; (iii) *reversibilidade jurídica*
  — no caso Yes Bank (decisão de 15 out 2026 já
  registada), Bar and Bench e The Freedom Press
  (nov 2026, via excertos de busca) registam pedidos de
  revisão do RBI e do banco em 13 nov 2026 e do governo
  central em 17 nov 2026, e petição de contempt do
  trustee dos obrigacionistas protocolada em 6 nov
  2026, com restauração dos títulos ainda pendente.
  Lição: um montante de absorção sem data de perda de
  elegibilidade, sem data/reset de call e sem estado
  jurídico (vigente, anulado, em revisão) é um número
  sem relógio — o snapshot devia carregar os três.

  **Actualização round 208 (14 dez 2026) — o relógio
  jurídico tem data, e o cupão corre sem ele:** no caso
  Yes Bank, a Suprema Corte indiana adiou em 8 dez 2026
  a audiência do contempt do Axis Trustee para a semana
  de 19 jan 2027, depois de informada dos pedidos de
  revisão (13 e 17 nov 2026, já registados na ronda 198)
  (LiveLawBiz, publicado 8 dez 2026, actualizado 9 dez,
  lido directamente; Emerging Market Monitor, 10 dez
  2026, lido directamente). O trustee alegou em audiência
  que o cupão vencido em 26 out 2026 não foi pago e que
  o seguinte vence em 26 dez 2026 — ou seja, a audiência
  cai depois de um segundo cupão; as duas séries pagam
  9% e 9,50% (Emerging Market Monitor). Restaurar, pelo
  aviso do trustee de 28 out 2026 (três dias para
  cumprir), significa repor os títulos nos livros e no
  registo de debenturistas, reactivar os ISIN via
  NSDL/CDSL, reverter write-off e cancelamento e voltar
  a BSE/NSE — nada disso tinha acontecido nas fontes
  lidas, e o banco mantém, pelos termos, discricionariedade
  sobre cupões (divulgação de 24 out 2026, via Emerging
  Market Monitor). Lição de desenho, continuação dos
  três relógios da ronda 198: o estado jurídico de um
  passivo de absorção não é binário (vigente/anulado) —
  tem calendário próprio (revisão pendente, contempt
  adiado, cupões a vencer no intervalo) e um registo
  operacional (ISIN activo/inactivo, em livros/fora de
  livros, cotado/deslistado). Um snapshot que conte o
  AT1 como capacidade sem esses três estados conta como
  absorção um título que o detentor não pode cobrar nem
  vender. **Fecho de item aberto da ronda 198:** a página
  primária da EBA (press release de 2 dez 2026, lida
  directamente nesta ronda) confirma em fonte primária
  a subordinação média de 21,7% dos RWA (G-SIIs) e
  21,3% (top-tier/fished) registada na ronda 198 via
  excerto SCLA, bem como 28,6%/28,4%/24,6%, €247 mil
  milhões (19%) a rolar em 12 meses e bail-in 95% dos
  RWA / 63% das decisões; o anexo estatístico em PDF
  (1,76 MB) continua por ler integralmente.


  **Actualização round 218 (14 dez 2026) — a liquidação
  não desliga as outras habilitações, e o contrato vivo
  fica sem instrução:** dez dias depois da liquidação
  extrajudicial do conglomerado BMP (4 dez 2026, já
  registada), o Ministério do Trabalho e Emprego
  cancelou a habilitação do BMP para oferecer crédito
  consignado com desconto em folha na plataforma
  Crédito do Trabalhador — despacho de 8 dez 2026
  publicado no Diário Oficial da União em 14 dez 2026
  (UOL Notícias, 14 dez 2026, lido directamente). A
  decisão, segundo a fonte, não orienta trabalhadores
  com contratos já assinados, nem informa o que
  acontecerá com parcelas em andamento ou propostas em
  análise. Lição de desenho: a resolução de uma
  instituição não é um acto único — habilitações
  sectoriais noutros órgãos (aqui, um ministério, não
  o BCB) desligam-se em datas próprias, e cada
  desligamento pode deixar contratos vivos sem regra
  pública de transição. Para o snapshot/prova, o
  estado relevante não é só «em liquidação desde X»:
  é o inventário de autorizações por órgão, com data
  de desligamento e regra de transição por produto —
  sem isso, o credor/trabalhador descobre o seu estado
  por ausência de instrução, que é a forma mais cara
  de incerteza. Não verificado nesta ronda: o texto
  integral do despacho no DOU, o número de contratos
  de consignado vivos e o destino das parcelas.

  **Actualização round 228 (14 dez 2026) — receivership
  queniano como contraste de desenho:** o Central Bank of
  Kenya (CBK) nomeou a Kenya Deposit Insurance Corporation
  (KDIC) receiver da African Banking Corporation Limited
  (ABC Bank) por 12 meses, com efeito em 14 dez 2026, ao
  abrigo das Secções 43(1), 43(2) e 53(1) do Kenya Deposit
  Insurance Act Cap. 487C (Kenya News Agency e People
  Daily, 14 dez 2026, lidos directamente; comunicado
  primário do CBK não lido integralmente). Segundo o CBK
  citado, pressões de liquidez desde 26 nov 2026 —
  levantamentos sustentados e aumento de créditos
  não produtivos — e tentativas de liquidez/investidores
  estratégicos insuficientes precederam a incapacidade de
  cumprir obrigações no curso normal em 11 dez 2026; a
  KDIC assume gestão/controlo excluindo o conselho e
  aconselha o CBK sobre a estratégia de resolução.
  Lição comparada: aqui o fundo garantidor é também o
  receiver e o prazo (12 meses) e o gatilho legal são
  públicos no dia da intervenção — três estados que uma
  prova/snapshot deve carregar quando existirem:
  `resolution_authority`, `resolution_deadline` e
  `trigger_basis`, em vez de só «em resolução». Sem
  esses campos, depositantes de jurisdições diferentes
  lêem o mesmo rótulo para regimes com relógios e
  poderes distintos. Não verificado nesta ronda:
  moratória/pagamentos a depositantes, cobertura KDIC
  aplicável ao caso, rácios de liquidez/capital e
  destino (venda, transferência ou liquidação) — números
  de fontes secundárias não lidas directamente ficam
  fora. Nenhuma afirmação de solvência/insolvência além
  do acto regulatório citado.

  **Actualização round 238 (14 dez 2026) — moratória e
  cobertura fecham dois itens abertos da round 228:**
  fontes novas lidas directamente (African Bulletin 24,
  Amina Yusuf, 14 dez 2026; OneSafe, página de orientação
  actualizada 14–15 dez 2026, que cita os documentos
  primários da KDIC sem os reproduzir integralmente;
  Restructuring News, Daniel Vnuk, 14 dez 2026). Segundo
  essas fontes: (i) a KDIC declarou moratória sobre os
  passivos desde 14 dez 2026 (Secção 50(2) segundo a
  OneSafe) — nenhum depósito, de qualquer tipo de conta,
  é pago e nenhuma reclamação de outros credores é
  satisfeita até à retoma das operações normais; os juros
  dos depósitos ficam limitados à Central Bank Rate e os
  prazos de reclamação judicial ficam suspensos;
  (ii) a cobertura KDIC é de até KSh 500.000 por
  depositante por banco (contas no mesmo banco somam uma
  só reclamação), mas o pagamento dos depósitos segurados
  só ocorre se o CBK colocar o banco em liquidação — não
  durante o receivership, porque o banco ainda pode ser
  resolvido por outra via; saldos acima do limite seriam
  pagos depois, a partir de recuperações; (iii) mutuários
  devem continuar a servir os empréstimos nos termos
  existentes durante o receivership. Lição de desenho:
  «em resolução» sem o estado de pagamento é enganador —
  uma prova/snapshot deve carregar, quando existirem,
  `payout_state` (moratória activa desde quando, o que
  está congelado), `insurance_trigger` (o evento que
  dispara o pagamento do fundo — aqui, liquidação, não
  receivership) e `interest_cap_basis`; sem isso, o
  depositante lê «coberto até X» como «recebo X agora»,
  quando o regime diz «recebe X só num ramo do futuro».
  É o mesmo erro de leitura que um FGC sem data de
  pagamento produziria no Brasil. Não verificado nesta
  ronda: os textos primários integrais da KDIC
  (declaração de moratória e comunicado), a estratégia/
  destino escolhido e qualquer calendário de actualizações
  além dos 12 meses. Nenhuma afirmação de
  solvência/insolvência além dos actos regulatórios
  citados; nenhum dado real de clientes.


  **Actualização round 248 (15 dez 2026) — capital
  anunciado não é capital reconhecido, e o tecto em
  projecto não é o tecto vigente:** fonte nova lida
  directamente (BusinessDay NG, Faith Omoboye,
  15 dez 2026) fecha, em termos qualitativos, o item
  dos rácios deixado aberto na round 228: segundo a
  fonte, a deterioração já era visível nas divulgações
  anteriores à intervenção — liquidez abaixo do mínimo
  estatutário meses antes de dezembro, créditos não
  produtivos mais do que duplicados face a dez/2024,
  depósitos em queda entre mar e jun/2026 e capital
  abaixo dos mínimos — e uma emissão de direitos
  anunciada em mar/2026 como subscrita acima do alvo
  tinha, nas divulgações seguintes, a formalização do
  capital ainda em curso. Os valores da instituição
  não são reproduzidos aqui (regra de dados sintéticos
  do projecto); fica a trajectória e a lição de
  desenho: um snapshot/prova deve distinguir
  `capital_announced` de `capital_recognised` (com
  `capital_recognition_state`: subscrito, pago,
  formalizado, aceite pelo supervisor), porque contar
  capital anunciado como capital existente é a forma
  mais educada de inflar o numerador. Segunda fonte
  lida directamente (Kenyan Mirror, 14 dez 2026):
  existe um projecto de subida do tecto de cobertura
  KDIC para o dobro do valor vigente, ainda não
  promulgado — lição gémea: `insurance_cap` deve
  carregar `insurance_cap_state` (vigente vs projecto),
  senão o depositante lê o tecto futuro como protecção
  presente, o mesmo erro de leitura da round 238 com
  outra roupa. Contexto registado pelas duas fontes:
  primeiro receivership de banco comercial queniano
  desde o Chase Bank (abr/2016). Não verificado nesta
  ronda: primários CBK/KDIC integrais, texto do
  projecto de subida do tecto, estratégia/destino.
  Nenhuma afirmação de solvência/insolvência além dos
  actos regulatórios citados; nenhum dado real de
  clientes.


  **Actualização round 258 (15 dez 2026) — perímetro,
  aprovações conjuntivas e calendário de capital:**
  três fontes novas lidas directamente (Khusoko,
  "Central Bank Places ABC Bank Under Receivership",
  14 dez 2026, actualizado 15 dez 2026; Westlands
  Connect, "ABC Bank Receivership and What It Means for
  Depositors", 15 dez 2026; Dealroom News, "Kenya's
  central bank seizes ABC Bank after liquidity crisis",
  dez 2026), ausentes dos docs. Segundo essas fontes:
  (i) **o perímetro da resolução não é o grupo nem o
  nome** — uma corretora queniana com nome semelhante e
  a subsidiária ugandesa do grupo declararam-se
  entidades jurídicas separadas e não afectadas, e o
  Bank of Uganda afirmou que o receivership não se
  estende à subsidiária, que continua operacional e a
  cumprir os requisitos regulatórios (Khusoko); lição:
  `resolution_perimeter` deve listar entidades incluídas
  e excluídas por identificador jurídico, porque
  depositantes lêem o nome comercial, não o CNPJ — é o
  `scope_version`/`scope_exclusions` de §14.11(c)
  aplicado à resolução, não só ao snapshot;
  (ii) **aprovações de mudança de controlo são
  conjuntivas** — a autoridade da concorrência queniana
  aprovou em out/2026 a aquisição de controlo por um
  investidor, mas o CBK nunca aprovou e a operação nunca
  se completou, sem divulgação de participação ou preço
  (Khusoko e Dealroom, concordantes); lição:
  `control_change_state` por autoridade (concorrência,
  supervisor prudencial, outras), porque «aprovado»
  sem dizer por quem lê-se como resgate fechado — gémeo
  do inventário de autorizações por órgão registado
  acima para o BMP; (iii) **o mínimo de capital tem
  calendário** — o receivership caiu 17 dias antes do
  degrau legal de 31 dez 2026 previsto no Business Laws
  (Amendment) Act, 2024, com novo degrau no fim de
  2029, e fontes citadas contam mais de uma dúzia de
  bancos ainda abaixo do degrau de 2026 nas divulgações
  de setembro (Westlands Connect, citando Think Business
  Africa, 12 dez 2026); lição: um snapshot deve carregar
  `capital_requirement_next` e `capital_requirement_date`
  ao lado do mínimo vigente, porque passar hoje e falhar
  um degrau já legislado é uma forma de solvência com
  prazo de validade que a foto do dia esconde;
  (iv) **compensação depositante-mutuário** — segundo a
  Westlands Connect, qualquer pagamento a depositante
  que também tenha empréstimo é reduzido pelo que deve,
  e o receivership não cancela dívidas; lição:
  `payout_basis` deve declarar se o tecto segurado é
  bruto ou líquido de compensação, senão «coberto até X»
  sobrestima o recebimento de quem é simultaneamente
  credor e devedor da mesma instituição. Valores da
  instituição não reproduzidos (regra de dados
  sintéticos); limiares citados são os da lei, não do
  banco. Não verificado nesta ronda: primários CBK/KDIC
  integrais, texto do Business Laws (Amendment) Act,
  2024, estratégia/destino e a alegada tentativa de
  aquisição por banco de primeira linha relatada por
  terceiros com base em fontes internas (não registada
  como facto). Nenhuma afirmação de
  solvência/insolvência além dos actos regulatórios
  citados; nenhum dado real de clientes.
- **Actualização round 322 (17 dez 2026) — Medway
  Credit Union (Reino Unido) em administração, payout
  automático datado:** segundo a FCA (15 dez 2026,
  lido directamente), a Medway Credit Union Limited
  foi colocada em administração em 15 dez 2026 e
  cessou actividade, com administradores conjuntos
  nomeados; é cooperativa de membros regulada por PRA
  e FCA (FRN 213130). Segundo o FSCS (15 dez 2026,
  lido directamente), a instituição está em default,
  o FSCS espera pagar £328.175,73 no total a 399
  membros, a maioria automaticamente em sete dias
  úteis sem necessidade de reclamação, com tecto de
  £120.000 por pessoa por firma autorizada; a FCA
  data o retorno do dinheiro até 24 dez 2026 e o
  FSCS pede contacto se não houver contacto até
  22 dez 2026. Leitura para o BankProof (rotulada):
  o contraste com moratórias/freezes registados
  acima é o relógio público do payout — data-limite,
  canal sem reclamação e valor agregado esperado
  publicados no acto inicial; um snapshot de
  resolução deve carregar `payout_deadline`,
  `payout_channel` (automático vs. reclamação) e
  `payout_aggregate_expected`, porque «coberto até
  X» sem prazo nem canal não diz quando o depositante
  volta a ter o dinheiro. Causa da falha não consta
  dos primários lidos — não registada. Nenhuma
  afirmação de solvência/insolvência além dos actos
  citados; nenhum dado real de clientes. Fontes:
  FCA, "Medway Credit Union Limited enters
  administration", 15 dez 2026
  (fca.org.uk/news/news-stories/medway-credit-union-limited-enters-administration);
  FSCS, "FSCS steps in to protect 399 members of
  Medway Credit Union", 15 dez 2026
  (fscs.org.uk/media/press/fscs-steps-in-to-protect-399-members-of-medway-credit-union/).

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
  Actualização round 98 (10 dez 2026, lida directamente):
  PSNA, "BMP liquidation: what changes for fintechs, FIDCs
  and…", 4 dez 2026 (actualizado 7 dez); Times Brasil |
  CNBC, "PF aponta ocultação de clientes e ativos no BMP"
  (relatório de 210 páginas da Operação Cliente Fantasma,
  via Estadão); Matriz de Risco, "Liquidação do BMP: um
  olhar de fora usando os dashboards do blog" (balancetes
  do BCB, documento 4010); Coletto Advogados, "Liquidação
  da BMP: o que acontece com seu dinheiro?" (canal do
  liquidante; última checagem 4 dez 2026, 21h10).
  Actualização round 178 (13 dez 2026, lida directamente):
  Portas, "Conta Pronta: quem vai pagar as comissões dos
  corretores após a liquidação da fintech?", dez 2026
  (portas.com.br) — liquidante Converse Administração de
  Falências e Empresas em Recuperação Ltda., Ato nº
  1.397/2026, termo legal 5 out 2026, fase inicial sem
  prazos de restituição; Creci-SP notificou Secovi,
  Abrainc, CBIC e Cofeci; quatro posições do dinheiro da
  comissão e responsabilidade em cada uma (arts. 12 e 12-A
  da Lei nº 12.865/2013); número de corretores afectados,
  volume pendente e eventual falta de recursos não
  divulgados. Actualização round 188 (13 dez 2026):
  European Banking Authority, "Latest EBA MREL dashboard
  shows stable requirements and continued preference for
  bail-in as resolution strategy", 2 dez 2026 (dados de
  30 jun 2026), via MondoVisione (2 dez 2026) e
  Valeuroscope, "MREL: bank resolution is decided before
  the crisis, in financial markets and bank governance",
  dez 2026 (valeuroscope.substack.com, lido directamente)
  — requisitos 28,6%/28,4%/24,6% dos RWA, recursos
  ~34,5% do TREA, shortfall ~€500 milhões, €247 mil
  milhões (19%) a rolar em 12 meses por perda de
  elegibilidade abaixo de um ano de prazo residual,
  bail-in 95% dos RWA e 63% das decisões.
  Actualização round 198 (14 dez 2026, via excertos de
  busca — leitura integral indisponível nesta ronda por
  timeout da ferramenta de leitura, registado como tal):
  SCLA, "EBA MREL Dashboard Details Stable Capital
  Requirements, Ongoing Reliance on Bail-In, and EUR
  247 Billion Refinancing Needs", dez 2026
  (scla.world) — subordinação média 21,7% dos RWA
  (G-SIIs) e 21,3% (top-tier/fished), jun 2026;
  AInvest, "Investors in AT1 Bonds Understate Risk of
  Missed Repayments", 11 dez 2026 (ainvest.com),
  citando Bloomberg/Morgan Stanley — diferencial
  high/low-reset mais estreito em >4 anos, perto de
  zero, vs. >3 p.p. em 2023; Bar and Bench, "Yes Bank,
  RBI seek review of Supreme Court verdict quashing
  ₹8,415 crore AT1 bond write-down", nov 2026
  (barandbench.com) e The Freedom Press, "Centre files
  review petition in SC over Yes Bank bonds case",
  20 nov 2026 (thefreedompress.in, via IANS) — revisões
  de 13 e 17 nov 2026, contempt de 6 nov 2026,
  restauração pendente.
  Actualização round 208 (14 dez 2026, fontes lidas
  directamente): European Banking Authority, "Latest EBA
  MREL dashboard shows stable requirements and continued
  preference for bail-in as resolution strategy", press
  release, 2 dez 2026 (eba.europa.eu) — confirma em fonte
  primária subordinação 21,7%/21,3% dos RWA, requisitos
  28,6%/28,4%/24,6%, €247 mil milhões (19%) a rolar,
  bail-in 95% dos RWA/63% das decisões; anexo PDF de
  1,76 MB não lido integralmente. LiveLawBiz, "Yes Bank
  AT-1 Bond Write-Off: Supreme Court Defers Contempt Plea
  Hearing After Review Petitions Filed", publicado 8 dez
  2026, actualizado 9 dez 2026 (livelawbiz.com) —
  adiamento para a semana de 19 jan 2027, cupão de 26 out
  2026 não pago segundo o trustee, próximo em 26 dez
  2026, aviso de 28 out 2026. Emerging Market Monitor,
  "Yes Bank's AT-1 Contempt Hearing Now Lands After the
  December Coupon", 10 dez 2026
  (emergingmarketmonitor.com) — séries a 9% e 9,50%,
  mecânica de restauração (livros, registo, ISIN
  NSDL/CDSL, BSE/NSE), discricionariedade de cupão
  divulgada em 24 out 2026.
  Actualização round 218 (14 dez 2026, fonte lida
  directamente): UOL Notícias, "BMP perde habilitação
  para oferecer consignado após ser liquidado pelo
  BC", 14 dez 2026 (noticias.uol.com.br) — Ministério
  do Trabalho e Emprego cancela habilitação para
  consignado na plataforma Crédito do Trabalhador,
  despacho de 8 dez 2026 publicado no DOU em 14 dez
  2026, sem orientação sobre contratos assinados,
  parcelas em andamento ou propostas em análise;
  texto integral do despacho e número de contratos
  vivos não verificados.
  Actualização round 228 (14 dez 2026, fontes lidas
  directamente): Kenya News Agency (Wangari Ndirangu),
  "CBK places ABC Bank under receivership over liquidity
  pressures", 14 dez 2026 (kenyanews.go.ke); People Daily
  (Ndiritu Wanjiru), "CBK appoints receiver for ABC Bank
  for 12 months amid liquidity crisis", 14 dez 2026
  (peopledaily.digital) — CBK nomeia KDIC receiver da
  African Banking Corporation Limited por 12 meses desde
  14 dez 2026, Secções 43(1), 43(2) e 53(1), Kenya
  Deposit Insurance Act Cap. 487C; pressões desde
  26 nov 2026, incapacidade de cumprir obrigações em
  11 dez 2026 segundo o CBK citado; comunicado primário
  do CBK, moratória, cobertura e destino não verificados.
  Actualização round 238 (14 dez 2026, fontes lidas
  directamente): African Bulletin 24 (Amina Yusuf),
  "Kenya places ABC Bank in receivership and freezes
  deposits for up to 12 months", 14 dez 2026
  (africanbulletin24.com); OneSafe, "ABC Bank in
  Receivership: What Kenyan Businesses Do Now", 2026
  (onesafe.io, documentos verificados 14 dez 2026, cita
  KDIC Declaration of Moratorium e KDIC FAQs de
  14 dez 2026, kdic.go.ke — primários não lidos
  integralmente); Restructuring News (Daniel Vnuk),
  "Kenya's ABC Bank Enters Receivership as NPLs Double",
  14 dez 2026 (restructuring.news) — moratória desde
  14 dez 2026 (sem pagamento de depósitos nem de outros
  credores, juros limitados à Central Bank Rate, prazos
  suspensos), cobertura KDIC até KSh 500.000 por
  depositante por banco pagável só em liquidação, não em
  receivership; estratégia/destino e primários integrais
  não verificados.
  Actualização round 248 (15 dez 2026, fontes lidas
  directamente): BusinessDay NG (Faith Omoboye),
  "Kenya places ABC Bank under receivership after
  liquidity crisis", 15 dez 2026 (businessday.ng) —
  trajectória de deterioração nas divulgações
  anteriores (liquidez abaixo do mínimo meses antes,
  NPLs mais do que duplicados vs dez/2024, depósitos
  em queda mar–jun/2026), emissão de direitos de
  mar/2026 anunciada como oversubscribed com
  formalização ainda em curso nas divulgações
  seguintes, primeiro receivership comercial desde o
  Chase Bank (abr/2016); valores da instituição não
  reproduzidos. Kenyan Mirror, "CBK places ABC Bank
  under receivership, first lender to enter
  receivership since 2016", 14 dez 2026
  (kenyanmirror.com) — projecto de subida do tecto
  KDIC para o dobro, ainda não promulgado.
  Actualização round 258 (15 dez 2026, fontes lidas
  directamente): Khusoko, "Central Bank Places ABC Bank
  Under Receivership", 14 dez 2026, actualizado 15 dez
  2026 (khusoko.com) — afiliadas de nome semelhante e
  subsidiária ugandesa separadas e não afectadas segundo
  o Bank of Uganda citado, aprovação da autoridade da
  concorrência em out/2026 sem aprovação do CBK nem
  conclusão da mudança de controlo; Westlands Connect,
  "ABC Bank Receivership and What It Means for
  Depositors", 15 dez 2026 (westlandsconnect.com) —
  degrau de capital de 31 dez 2026 do Business Laws
  (Amendment) Act, 2024 e novo degrau no fim de 2029,
  mais de uma dúzia de bancos abaixo do degrau nas
  divulgações de setembro segundo Think Business Africa
  (12 dez 2026), pagamento a depositante-mutuário
  reduzido pelo que deve; Dealroom News, "Kenya's
  central bank seizes ABC Bank after liquidity crisis",
  dez 2026 (dealroom.co) — confirma aprovação da
  concorrência sem aprovação do CBK e operação não
  completada. Primários CBK/KDIC integrais e texto da
  lei de 2024 não verificados; valores da instituição
  não reproduzidos.

## 14.11 Anti-window-dressing (fase 2, conselho — Conselheiro 5)

> Deliberação fase 1, item 14 (C3-P4, C5-P1/P2/P3); consenso fase 2
> do Conselheiro 5, item 14 — APLICAR COM EMENDA (parcial). Esta
> secção aplica os sub-itens (a)–(d). O sub-item (e), a tabela de
> consequências, foi **REJEITADO na forma proposta** (desempate
> D3) e sobrevive apenas como proposta de desenho sem números no
> novo `docs/16-enforcement-proposal.md` — não aqui, e nunca com
> os números 50/100 pb como valores calibrados.

Cada sub-item abaixo fecha uma forma distinta de o banco escolher
o instante ou o denominador que o favorece — o *cherry-picking*.
Nenhum deles é uma norma vigente: são requisitos de desenho do
snapshot v0.2, a especificar em `docs/02`, `docs/03`, `docs/05`,
`docs/06` e `spec/` pelos conselheiros responsáveis por esses
arquivos; esta secção regista o desenho económico e a sua
fundamentação, e o que fica em aberto.

### (a) Série de 30 dias no snapshot (C3-P4)

Cada snapshot carrega `cet1_avg_30d`, `cet1_min_30d`,
`lcr_avg_30d`, `lcr_min_30d`. **FAIL se o mínimo de 30 dias violar
o mínimo, ainda que o valor do dia passe.** Sem a série, o banco
só precisa de estar solvente no dia da foto. Precedentes: LIQ1
(LCR como média de observações diárias, DIS85); padrão revisto de
G-SIB de 16 out 2026 (médias no ano, frequência diária para itens
"jogáveis").

**Questão de desenho em aberto:** se o instante T é intradiário
(ver (b)), a série de 30 dias é a série dos valores **em T**
(instantes aleatórios de cada dia), não dos fechos — a especificar
no snapshot v0.2. Se a série usasse os fechos, o banco poderia
estar solvente em T e insolvente no fecho (ou o inverso), e o
snapshot diria as duas coisas.

### (b) Instante aleatório de snapshot (C5-P1)

> **Snapshot instant (anti-cherry-picking).** The snapshot
> instant T is drawn at random by the independent verifier at the
> start of the publication day from the day's business hours,
> using a seed committed before the day begins and revealed ex
> post with the snapshot. Liabilities **and** assets are frozen
> and signed at the same instant T; a correction is a new
> versioned snapshot that supersedes, never an in-place edit. A
> snapshot whose liabilities and assets carry different instants
> is FAILED (scope). The draw is published with the snapshot
> (`snapshot_instant`, `instant_draw_seed`, `instant_drawn_by`)
> so any third party can check that T was drawn before the numbers
> were known, not chosen after they were seen.

Base: Kim et al. (2025, *IEEE Access* 13, 77445–77455) — snapshot
cherry-picking; `docs/09` §9.5.9 (Binance 09/12/2026: mesmo root,
reservas −300 BTC entre leituras). Protocolo completo — quem
sorteia, onde o compromisso é publicado, quem verifica a revelação
— a escrever em `docs/06` §3.2 antes de o requisito entrar no
snapshot v0.2 (com o compromisso prévio do instante de C2,
`H(instante ‖ nonce)` publicado no início do dia e revelado ex
post). **Custo operacional registado:** congelar passivos e ativos
no mesmo instante T intradiário exige fecho intradiário — a medir
no piloto, não assumido como zero.

### (c) Denominador declarado e versionamento de âmbito (C5-P3)

Campos obrigatórios no snapshot (em
`spec/balance-sheet.schema.json` + `docs/02` §2.5):

```json
"liabilities_basis": "gross",
"netted_items": [],
"scope_version": "v0.1",
"scope_exclusions": []
```

Regras: `liabilities_basis` é `"gross"` ou `"net"`; se `"net"`,
`netted_items` lista cada item compensado com valor e fundamento.
`scope_version` identifica a versão do âmbito (que entidades, que
produtos, que jurisdições entram em L); `scope_exclusions` lista
cada exclusão com justificação. **Mudança de âmbito ou de
denominador sem justificação publicada → FAILED — Inv. 8
(scope).** Base: relatório Mazars de dez/2022 sobre a Binance
(101% vs ~97% conforme o denominador); Bybit retirou o USDe do
relatório de 01/12/2026 sem explicação. O denominador é onde a
mentira mais barata mora — mudar o que se conta sem mudar os
números.

### (d) Qualidade das reservas / grupo próprio (C5-P2, Invariante 10c)

Campos novos no snapshot, por classe material de ativo e no total
(em `docs/05`, `src/bankproof/ratios.py` e `docs/02`, Inv. 10c):

```json
"own_group_share": 0.0,
"cet1_ex_group": 0.0,
"hqla_ex_group": 0.0,
"related_party_note": ""
```

Regra: por classe material, declarar a fração de créditos contra
o próprio grupo, controladores e partes relacionadas
(`own_group_share`, 0–1). Publicar `CET1_ex_group` (CET1
excluídos os créditos contra o grupo próprio) e `HQLA_ex_group`
(HQLA excluídos os mesmos). Se `own_group_share > 10%` em
qualquer classe material, ou no total, o snapshot carrega a flag
`RELATED_PARTY_CONCENTRATION` e o dashboard exibe os rácios
ex-grupo ao lado dos rácios cheios — o rácio cheio sem o ex-grupo
é a forma de esconder concentração. Base: Backpack/BP, 31,39% das
reservas (`docs/09` §9.5.11); caso Master como forma extrema
(ativos "no papel" contra o próprio grupo). Ressalva: "grupo
próprio / parte relacionada" precisa de definição normativa (a
propor: a do conglomerado prudencial do BCB) — até lá, o campo usa
a definição declarada pelo banco no próprio snapshot
(`related_party_note`), e a mudança da definição sem justificação
é FAILED (scope), como em (c).

### Relevância para a resolução

Os quatro sub-itens são insumos do gatilho de resolução (§14.1,
art. 4º do PLP 281/2019) e da avaliação independente (art. 33):
um gatilho que o banco pode escolher o instante ou o denominador
não é um gatilho — é uma fotografia posada. A série de 30 dias
impede a solvência de um só dia; o instante aleatório impede a
escolha do instante; o denominador versionado impede a mudança
silenciosa do que se conta; os rácios ex-grupo impedem que a
solvência seja um empréstimo a si próprio. Nenhum deles substitui
a resolução — que decide e executa, com poderes que só a lei dá
(§14.10.7).
