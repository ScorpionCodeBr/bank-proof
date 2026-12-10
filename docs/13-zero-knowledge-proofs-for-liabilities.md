# 13 — Provas de conhecimento zero para passivos: o estado da arte

*Documento criado na rodada de pesquisa 11 (7 dez 2026), último tópico
da fila original (#10). Actualizado na ronda 39 (8 dez 2026), quarta
volta do tópico #10: fecha os itens em aberto da ronda 11 (autores e
número ePrint do SoK sobre compromissos polinomiais; data exacta do
post de Chu et al.), acrescenta os ataques de Hu et al. (2018) e de
Chalkias et al. (2022) contra a árvore de soma de Merkle ingénua, e
actualiza os zkVMs (SP1 Hypercube, SoK de Yang et al. 2026) e a
sistematização de Skatharoudis (2026/1367). Actualizado na ronda 49
(8 dez 2026), quinta volta do tópico #10: acrescenta a árvore de
soma de Verkle (Falzon et al. 2023), o problema do conluio
fornecedor–cliente e a prova de passivos com permissão (Mohamed &
Karame 2026), o programa de prova de passivos em produção do Rand
Protocol (2026) — o primeiro exemplo implementado com a construção
Maxwell+ exacta e custos medidos —, os benchmarks independentes de
prova no lado do cliente (CSP Q1'26) e a verificação de versões dos
zkVMs de 5 dez 2026 (Wavect). Complementa `docs/04` (a
árvore de soma de Merkle) e `docs/09 §9.5` (a prática de prova de
reservas). Tudo aqui é sobre **como provar** — os sistemas de prova,
as afirmações exactas que eles sustentam e os seus custos. Actualizado
na ronda 59 (9 dez 2026), sexta volta do tópico #10: lê o Notus
directamente (ataque da janela de oportunidade, definição de PoL
dinâmica, avaliação e os dois custos de setup que o tornam
incompatível com a transparência exigida aqui), acrescenta a LPOR
(2026, usabilidade como parâmetro de segurança) e a Pethoa/DPoA
(2026, prova de activos dinâmica), lê o zkFuzz v3 directamente
(aceite no IEEE S&P 2026; 85 de 88 vulnerabilidades; 14 corrigidas),
fecha os itens de Mai 2026 (Orchard/NU6.2 com o registo completo e
os dois bugs do Jolt, corrigidos) e actualiza o rastreador ethproofs
e os benchmarks CSP (resultados de 2 nov 2026, lidos ao vivo a 9 dez)
— o confronto Plonky3-vs-Stwo continua sem verificação
independente, agora com uma razão estrutural registada. Actualizado
na ronda 69 (9 dez 2026), sétima volta do tópico #10: resolve o
evento criptográfico de dezembro em três ameaças distintas (ataque
quântico a reticulados, fraqueza clássica não divulgada em curvas
elípticas, desclassificação da BN254), regista o "modo de guerra"
criptográfico da Ethereum Foundation e a Hegotá para o 1.º trimestre
de 2027, relê o rastreador ethproofs e os benchmarks CSP ao vivo à
noite (75,3% abaixo de 10 s; tabela inalterada, com a coluna de
auditoria agora registada), fecha o registo do RISC Zero 3.1.0 (a
falsificação de recibos Groth16 e o remendo como migração) e dá
local de publicação à LPOR (IEEE ICBC 2026). Actualizado na ronda 90
(10 dez 2026), décima volta do tópico #1 (SGS) com verificação
suplementar do tópico #10: a discrepância da Pethoa fica **resolvida**
— a página do ePrint foi lida directamente após o fim do cooldown e
confirma o registo existente (autores, datas e resumo DPoA), refutando
uma afirmação divergente relatada numa ronda anterior; o PDF continua
por ler (bloqueado), mas o resumo verificado basta para fechar o item.
Nenhum
dado real de banco, nenhuma afirmação sobre a solvência de um banco
nomeado.*

## 13.1 O que a prova de passivos precisa afirmar — e o que o ZK acrescenta

A árvore de soma de Merkle (`docs/04`) já compromete o banco com um
conjunto de folhas e um total. Mas a árvore sozinha tem três buracos
que só uma prova de conhecimento zero (ZK) fecha de forma verificável
por terceiros:

1. **Inclusão.** Cada saldo publicado está na árvore cujo total é o
   total publicado. (A árvore já dá isso, via caminho de Merkle.)
2. **Não-negatividade / intervalo.** Nenhuma folha tem saldo
   negativo — o truque clássico: uma conta falsa com saldo negativo
   cancela uma conta real e encolhe o total aparente. A árvore
   sozinha não impede isso: quem constrói a árvore pode inserir a
   folha negativa e ninguém vê, porque os saldos individuais são
   privados. É preciso provar `0 ≤ saldo < 2^n` para cada folha sem
   revelar o saldo. É o trabalho das *range proofs* (§13.3.4).
3. **Correção da soma.** Cada nó interno é de facto a soma dos seus
   filhos, até à raiz. Numa árvore construída pelo próprio banco, a
   soma é uma afirmação do banco; dentro de um circuito ZK, a soma
   é uma restrição que o verificador pode checar sem refazer o
   cálculo sobre dados privados.
4. **Total vs. ativos.** O total de passivos comprometido é menor ou
   igual ao total de ativos controlados — sem revelar nenhum dos
   dois totais, se for essa a opção de desenho (§13.2, Provisions).

O ponto central, já estabelecido na literatura desde 2015: **a prova
de passivos é a parte difícil**. Provar ativos é assinar com chaves
que se controla; provar passivos é provar uma soma sobre dados
privados que o provador escolheu — e o verificador precisa de uma
razão criptográfica, e não apenas institucional, para acreditar que
nada ficou de fora. O ZK não resolve a completude (um passivo omitido
da folha continua omitido — ver `docs/07`), mas resolve a
*consistência interna verificável*: dada a folha, a soma e a
não-negatividade são garantidas pela matemática, não pela palavra do
banco.

## 13.2 A origem académica: de Maxwell a Provisions

- **Maxwell (2013).** A árvore de soma de Merkle para prova de
  passivos — cada folha é um saldo, cada nó interno carrega a soma
  dos filhos. É a construção que todas as implementações de
  prova de reservas usam até hoje (ver `docs/09 §9.5`). A
  limitação que Maxwell já reconhecia: a árvore vaza somas
  parciais ao longo dos caminhos de inclusão, e não impede folhas
  negativas.
- **Dagher, Bünz, Bonneau, Clark & Boneh (2015).** "Provisions:
  Privacy-preserving Proofs of Solvency for Bitcoin Exchanges",
  *ACM CCS 2015*, doi:10.1145/2810103.2813674. O primeiro
  protocolo de prova de solvência com garantias fortes de
  privacidade: a exchange não revela os seus endereços, nem os
  totais de ativos e passivos, nem qualquer informação sobre os
  clientes. A prova tem duas componentes — prova de passivos
  (compromissos de Pedersen sobre os saldos, somados
  homomorficamente) e prova de ativos (prova de conhecimento das
  chaves privadas dentro de um conjunto de anonimato) — e uma
  extensão que impede que duas exchanges cubram as perdas uma da
  outra. Implementado e medido pelos autores: uma prova diária é
  computável por um único servidor "em poucas horas", com provas
  de menos de 20 GB para a maior exchange da época. O preço da
  privacidade total é o tamanho: dezenas de GB de prova, contra
  quilobytes nos sistemas modernos (§13.3). Provisions é também
  o trabalho que formaliza a exigência de que **cada cliente
  verifique a sua própria inclusão** — sem isso, a prova de
  passivos não é segura.
- **Hu, Zhang & Guo (2018).** "Breaking the Binding: Attacks on
  the Merkle Approach to Prove Liabilities and its Applications",
  IACR ePrint 2018/1139; versão de revista em *Computers &
  Security* 87 (2019), doi:10.1016/j.cose.2019.101585. O trabalho
  que a ronda 11 não tinha: formaliza o protocolo de Maxwell e
  mostra que **não é seguro**. A soma não está ligada
  (*bound*) ao hash do nó — o hash cobre apenas os hashes dos
  filhos, e a soma viaja ao lado, sem protecção — logo uma
  exchange com `n` contas pode apresentar provas válidas que
  incluem apenas **uma** conta, provando passivos muito abaixo
  dos reais. O mesmo ataque afecta o esquema DAM da Zerocash e,
  segundo os autores, o próprio Provisions, que adopta o
  protocolo de Maxwell. Os autores propõem duas correcções e
  provam formalmente a mais próxima do espírito de Maxwell: o
  hash de cada nó tem de ligar os valores e os hashes dos dois
  filhos, `h = H(vl ‖ vr ‖ hl ‖ hr)` — a construção que a
  literatura posterior chama **Maxwell+**. Consequência directa
  para o BankProof: "árvore de soma de Merkle" não chega como
  especificação; só a construção com os valores ligados no hash
  tem a propriedade de *binding* do total (ver `docs/04`, onde
  a ronda 39 regista que o protótipo v0.1 ainda não a implementa).
- **Chalkias, Chatzigiannis & Ji (2022).** "Broken Proofs of
  Solvency in Blockchain Custodial Wallets and Exchanges", IACR
  ePrint 2022/043; *Financial Cryptography 2022 Workshops*,
  LNCS, Springer 2023, doi:10.1007/978-3-031-32415-4_9,
  pp. 106–117. Auditoria das implementações em produção: **todas**
  as ferramentas de prova de solvência analisadas sofriam de uma
  ou mais falhas exploráveis — operações criptográficas fracas
  (hash SHA-1, saídas de hash truncadas para 8 bytes), falta de
  ligação de dados (entradas erradas na árvore, mau uso de
  quadros públicos de avisos) e falta de garantia de unicidade
  dos identificadores de utilizador. O artigo cita ainda, como
  trabalhos aparentados, Chalkias et al. (2019), "Practical
  privacy preserving proofs of solvency" (evento comunitário
  ZKProof); Chalkias et al. (2020), "Distributed auditing proofs
  of liabilities", ePrint 2020/468; e Ji & Chalkias (2021),
  "Generalized proof of liabilities", *ACM CCS 2021* (citados
  via Chalkias et al. 2022, não lidos directamente nesta ronda).
  A lição para o BankProof: a segurança da prova de passivos
  falha mais vezes na engenharia do que na criptografia — a
  especificação tem de fixar o hash, o comprimento da saída, a
  unicidade dos IDs e a construção exacta do nó (§13.5, ponto 8).
- **Buterin (2022).** "Having a safe CEX: proof of solvency and
  beyond", 19 nov 2022 (já citado em `docs/09 §9.5`). Buterin
  propõe duas construções: a árvore de soma de Merkle e um
  protocolo baseado em KZG com um IOP personalizado para a prova
  da soma (o "KZG-Sum IOP"). A segunda existe precisamente
  porque a primeira vaza informação: num caminho de inclusão, o
  utilizador vê as somas dos sub-árvores irmãs.
- **Chu, La Duca & Gomes (2022).** "SNARKed Merkle Sum Tree: A
  Practical Proof-of-Solvency Protocol based on Vitalik's
  Proposal", *Ethereum Research* (ethresear.ch), **12 dez 2022**
  (data confirmada na ronda 39 a partir do carimbo de actualização
  da plataforma — 1 457 dias antes de 8 dez 2026 — e do carimbo
  correspondente da ronda 11; a página lida não mostra a data de
  criação separadamente). Implementação prática da proposta de
  Buterin: a árvore de soma de Merkle colocada dentro de um
  circuito zk-SNARK, de modo que a inclusão, a não-negatividade e
  a correcção da soma passam a ser verificadas pelo circuito, não
  pelo construtor da árvore. Números do post, lidos directamente
  nesta ronda: árvore com Poseidon sobre o corpo Goldilocks;
  inclusão Plonky2 para `2^28` utilizadores provada em segundos e
  verificada em milissegundos; construção da árvore da ordem de
  um minuto para `2^28` hashes; provas individuais de 2–3 MB com
  verificação em menos de um segundo; e a razão para rejeitar o
  KZG-Sum IOP: para mais de 200 milhões de utilizadores seriam
  precisos mais de 400 milhões de elementos no compromisso, o que
  exigiria um *trusted setup* de pelo menos o dobro do maior
  alguma vez feito (Perpetual Powers of Tau, `2^28` ≃ 270
  milhões de elementos). É a ponte directa entre a prática de
  2022 (`docs/09 §9.5.2–§9.5.3`) e a teoria dos sistemas de prova
  (§13.3).
- **Bateni & Kambakhsh (2023).** "Private Proof of Solvency",
  arXiv:2310.13900 (Nobitex Labs). Propõem uma prova de
  solvência privada em que a prova de passivos é uma árvore de
  Merkle com uma folha final que carrega o total, e um circuito
  ZK prova que esse total é a soma correcta das folhas anteriores
  e que nenhuma folha é negativa — **sem revelar o total**. A
  prova de reservas usa provas de estado da própria blockchain
  (o método `eth_getProof` do Ethereum, ou o conjunto de UTXOs
  do Bitcoin). É a formulação mais próxima do problema do
  BankProof, com uma diferença decisiva: para um banco, esconder
  o total de passivos seria esconder precisamente o número que o
  público precisa de ver (§13.5, ponto 5).
- **Falzon, Elkhiyaoui, Manevich & De Caro (2023).** "Short
  Privacy-Preserving Proofs of Liabilities", *ACM CCS 2023*,
  pp. 1791–1804, doi:10.1145/3576915.3616645. A resposta
  académica ao vazamento de informação da árvore de soma de
  Merkle: os passivos são guardados numa **árvore de soma de
  Verkle esparsa (SSVT)**, em que cada nó interno é um
  compromisso vectorial que esconde os filhos e a raiz compromete
  a soma de todas as folhas; argumentos de produto interno
  provam a inclusão de um passivo sem revelar nada além da
  própria inclusão. Provas de tamanho `O(log_n N)` para uma
  árvore de aridade `n` e `N` utilizadores; os autores medem
  SSVTs de tamanho `2^256` e de `10^9` (o universo dos números de
  Segurança Social dos EUA). A privacidade segue da
  independência de história da SSVT, do conhecimento zero dos
  argumentos de produto interno e da propriedade de ocultação
  dos compromissos vectoriais. Para o BankProof, a SSVT é a
  alternativa que resolve o vazamento de somas irmãs sem
  recorrer a um circuito SNARK sobre a árvore inteira — ao preço
  de compromissos vectoriais (não só hashes) e de uma
  construção mais complexa que a árvore de soma de Merkle.
- **Xin, Haghighi, Tian & Papadopoulos (2024).** "Notus:
  Dynamic Proofs of Liabilities from Zero-knowledge RSA
  Accumulators", *33rd USENIX Security Symposium*, 14–16 ago
  2024, Filadélfia; versão alargada no IACR ePrint 2024/395.
  Jiajun Xin, Arman Haghighi, Xiangan Tian e Dimitrios
  Papadopoulos (Hong Kong University of Science and Technology).
  **Actualização da ronda 59: artigo completo lido directamente
  (USENIX, sec24fall-prepub-690-xin.pdf).** É o primeiro sistema
  de **prova de passivos dinâmica (DPoL)** para actualizações
  gerais de passivos — e o seu contributo central não é a
  velocidade, é a definição do problema dinâmico. Os sistemas
  estáticos anteriores, estendidos trivialmente a épocas
  sucessivas, sofrem o **ataque da janela de oportunidade**
  (§1, fig. 2): o servidor baixa o passivo de um utilizador
  para 1 na época 2 e repõe-no em 1 000 na época 6; se o
  utilizador só verifica na época 1 e na época 7, a diminuição
  temporária do total nunca é detectada. A única extensão
  anterior que tentava o caso dinâmico, o TAP, só suporta
  passivos **monotonicamente crescentes** — o que exclui
  levantamentos, conversões entre moedas e reembolsos de
  empréstimos. O Notus define a DPoL como um livro-razão
  versionado e só de acrescentar (*append-only*), dividido em
  épocas, em que cada transacção é (identificador do utilizador,
  passivo final após a actualização, época) e o servidor prova,
  em cada época, que a actualização é só de acrescentar, só com
  transacções da época corrente, nunca torna um passivo
  negativo e actualiza a soma de forma consistente. O modelo de
  ameaça admite que o servidor apague ou modifique transacções,
  atrase actualizações, introduza transacções falsas (incluindo
  passivos negativos) e fabrique "utilizadores virtuais"; o
  auditor é assumido honesto e tanto os utilizadores como o
  auditor são curiosos. A construção combina um acumulador RSA
  de conhecimento zero (o primeiro, segundo os autores) com um
  protocolo **ZK-MultiSwap** baseado em SNARKs, que prova a
  execução das actualizações entre épocas consecutivas; dentro
  do acumulador, o histórico de cada utilizador é ligado por uma
  cadeia de hashes, de modo que um utilizador pode verificar o
  seu registo em qualquer momento e qualquer adulteração
  anterior é identificada — com prova de tamanho O(1), tempo de
  verificação O(1) e sobrecarga do auditor O(1) por época.
  Medições (§6): **~3 minutos para a actualização completa de
  uma época com 10^6 utilizadores**, num banco de testes em
  nuvem com oito máquinas de 32 núcleos; **menos de 2 ms para
  verificar o passivo de um utilizador; prova de 256 bytes**; a
  verificação do auditor cabe num contrato inteligente em
  Solidity, com **750 mil gas por época** (270 mil para a prova
  Groth16 e 480 mil para duas provas de exponenciação). A
  comparação com a prática (§1, tabela 1): a OKX prova ~25
  milhões de utilizadores com uma prova STARK de **1,2 GB**; a
  Binance, com 45 milhões de utilizadores, levaria **68 dias**
  num só servidor de 32 núcleos e 64 GB de RAM para gerar a
  prova, e 16 horas mesmo com 100 servidores — contra uma
  extrapolação dos autores de **1 935 segundos** para o Notus
  na mesma configuração, extrapolação que os próprios autores
  classificam de "demasiado simplificada". O acumulador RSA de
  conhecimento zero serve também como sistema de *lookup* de
  conhecimento zero, até três ordens de magnitude mais rápido
  no provador em linha que o Caulk, com tempo offline
  semelhante. Código aberto em
  github.com/notus-project/rsa_accumulator (v0.1.0, Go 1.19+);
  para reproduzir todas as afirmações os autores pedem 128 GB
  de RAM e 32 fios, e avisam que os parâmetros RSA foram
  gerados por eles próprios e não devem ser usados em produção.
  **Dois custos que pesam contra o Notus para o BankProof.**
  Primeiro, o sistema usa um SNARK do tipo Groth16 — que
  **exige um *trusted setup*** (§2: "we use a Groth16-type
  SNARK, which requires a trusted setup"), o que colide com o
  ponto 1 da §13.5. Segundo, o próprio acumulador RSA precisa
  de um setup: por uma parte confiável, por um protocolo
  multipartidário, ou por grupos de classes — que não precisam
  de setup confiável mas são mais lentos e menos estudados. O
  Notus é, ainda assim, a referência que fixa o que "dinâmico"
  tem de significar: **provas ligadas entre épocas, não uma
  série de snapshots independentes** (§13.5, ponto 12).
- **Kim, Upadhayaya, Bator & Le (2026).** "LPOR: A Layered
  Proof of Reserves Framework for Usable and Publicly Auditable
  Solvency Verification", arXiv:2606.08211v1 (jun 2026,
  pré-impressão; aceite no IEEE ICBC 2026 — ver actualização da
  ronda 69 no fim desta entrada). Donggoo Kim, Rajesh Upadhayaya, Milosz Bator e
  Tao Le (Georgia Tech / University of New Mexico). A LPOR não
  compete com os sistemas criptográficos acima em expressividade
  — compete em **usabilidade**, e é esse o seu contributo para
  este documento. A tese: a prova de reservas é um sistema
  sócio-técnico, e a probabilidade de detectar um passivo
  omitido é uma função da participação dos utilizadores; uma
  prova que ninguém verifica é uma prova que falha em silêncio.
  O desenho separa duas camadas: os utilizadores fazem
  verificações leves e legíveis (inclusão e soma), e uma camada
  aberta de auditores volta a calcular os compromissos de
  Merkle. O mecanismo é um **livro de passivos público (PLL)**:
  cada saldo é decomposto por um algoritmo ganancioso em
  fichas de denominações normalizadas (10, 1, 0,1 e 0,01 TBTC;
  um saldo de 3,12 BTC vira três fichas de 1, uma de 0,1 e duas
  de 0,01), cada ficha com um UUID que é o hash dos dados da
  conta, dos atributos da ficha e do identificador da prova — o
  que impõe a não-negatividade por construção e dá uma
  k-anonimidade limitada por denominações partilhadas, ao preço
  de revelar a distribuição aproximada dos saldos. Cada folha
  da árvore é `(UUID, ficha, valor)`; o total é uma soma
  pública sobre o PLL, e qualquer auditor pode voltar a calcular
  a raiz de Merkle. Avaliação quantitativa (um só fio, macOS,
  Python 3.11; verificação pública a 100 Mbps): a 10^4
  utilizadores, prova de 5,10 MB, 0,69 s para gerar, 0,53 s
  para verificar; a 10^6, 510,97 MB, 81,42 s, 54,96 s; a 10^7,
  **5,11 GB, 880,89 s para gerar e 568,76 s para verificar** —
  cerca de 536 bytes por utilizador, com o custo dominado pela
  descarga do PLL e não pela criptografia. Análise de
  detectabilidade de omissão (N = 10^7, k = 100 utilizadores
  omitidos, P = 1 − (1 − p)^k): com a participação típica de
  uma PoR de Merkle (p de 0,01% a 0,1%), a detecção fica entre
  **0,995% e 9,52%**; com a participação que a LPOR alega
  permitir (p de 0,5% a 5%), sobe para **39,35% a 99,41%**.
  Limitação declarada pelos autores, e partilhada com todos os
  sistemas por snapshot: **não impede o empréstimo de reservas
  de curto prazo** ("window dressing"). Para o BankProof, a
  lição é o ponto 13 da §13.5: o total público e a verificação
  barata não são um luxo de comunicação — são o mecanismo que
  faz a completude funcionar. **Actualização da ronda 69:** aceite
  no IEEE ICBC 2026 (Proc. 2026 IEEE International Conference on
  Blockchain and Cryptocurrency (ICBC), Brisbane, Austrália);
  continua só a v1 (submetida a 6 jun 2026) — fecha a linha "sem
  local de publicação revisto por pares" da ronda 59.
- **Zhou, Cai, Chen, Zhang & Kan (2026).** "Pethoa: Dynamic
  Proofs of Assets for Hidden Address Sets on Account-Based
  Blockchains", IACR ePrint 2026/2982, anunciado a 23 nov 2026.
  Yangrui Zhou, Dongliang Cai, Yuxuan Chen, Liang Zhang e Haibin
  Kan. O lado dos activos do problema dinâmico: o **DPoA
  (Dynamic Private Proof of Assets)** prova a posse e a
  pertença ao estado de um conjunto escondido de endereços
  em cadeia, separando a geração da prova numa fase de
  inicialização cara e actualizações incrementais leves — em
  cada época, o provador actualiza o seu estado local a partir
  dos blocos finalizados e gera uma prova de conhecimento zero
  da correcção da actualização, sem regenerar a prova inteira.
  Medições do resumo: gerar uma prova estática convencional
  para milhares de endereços leva **vários minutos numa GPU
  NVIDIA RTX 5090**, enquanto a actualização dinâmica precisa
  de **apenas alguns segundos por bloco e corre inteiramente
  num CPU de 14 núcleos**. Citado aqui via o resumo do ePrint;
  o artigo completo não foi lido directamente nesta ronda.
  **Actualização da ronda 90 — discrepância resolvida; registo
  existente confirmado.** A página do artigo
  (`eprint.iacr.org/2026/2982`) foi lida directamente pelo navegador
  ao vivo em 10 dez 2026, 17:38–17:40 UTC (após o fim do cooldown das
  17:01 UTC; a primeira tentativa devolveu apenas o texto "Your
  request was blocked.", sem widget de Turnstile; a página completa
  carregou depois de a aba mudar para um novo navegador/rota). O que a
  página mostra confirma o registo existente em todos os pontos:
  autores Yangrui Zhou, Dongliang Cai, Yuxuan Chen (Fudan), Liang
  Zhang (HKUST) e Haibin Kan (Fudan); History 2026-11-22 received,
  2026-11-23 approved, sem data separada de publicação ("Preprint.");
  resumo DPoA — prova estática convencional de vários minutos numa GPU
  NVIDIA RTX 5090, actualização dinâmica de apenas alguns segundos por
  bloco num CPU de 14 núcleos — sem menção a árvore de Merkle esparsa
  nem a compromissos de Pedersen. A afirmação divergente relatada na
  ronda anterior (Jintao Zhou et al.; recebido 7 dez, publicado 8 dez;
  resumo com Merkle esparsa e Pedersen) fica **refutada** e é retirada
  dos itens em aberto: tratava-se de um relato de segunda mão não
  verificado, não de um segundo registo da fonte. O item em aberto
  fecha-se nesta ronda. O PDF continua por ler (não foi descarregado
  nesta ronda; o bloqueio do PDF mantém-se como facto separado), por
  isso os detalhes internos da construção além do resumo continuam por
  verificar. Para
  o BankProof, é o complemento do Notus no lado dos activos: a
  cadência diária exige provas que se actualizam, não provas
  que se refazem (§13.5, ponto 12).
- **Mohamed & Karame (2026).** "Mitigating Collusion in Proofs
  of Liabilities", *ACM AsiaCCS 2026*, pp. 1598–1614,
  doi:10.1145/3779208.3805974; arXiv:2603.12990 (mar 2026).
  Malcom Mohamed e Ghassan Karame (Ruhr University Bochum). O
  trabalho que muda o modelo de ameaça da prova de passivos: as
  PoL existentes — académicas e em produção — resistem a um
  fornecedor malicioso que sub-reporte o agregado, mas **não
  resistem ao fornecedor que combina com um cliente existente**.
  Nesse cenário, o cúmplice pode ter a sua conta omitida ou
  inflacionada e nenhuma verificação de terceiros detecta, porque
  a única defesa das PoL actuais é cada utilizador verificar
  independentemente a inclusão do seu próprio saldo — o que
  sobrecarrega os utilizadores, obriga a intervalos de reporte
  longos e falha exactamente quando o verificador é o cúmplice.
  A proposta é o modelo de **PoL com permissão (permissioned
  PoL, PPoL)**: um novo primitivo, o **compromisso vectorial com
  permissão (PVC)**, garante que o vector comprometido só contém
  valores que os utilizadores **assinaram explicitamente**,
  combinando as propriedades homomórficas dos compromissos KZG
  com assinaturas BLS. O protótipo dos autores mostra que,
  apesar da segurança mais forte, a proposta melhora o
  desempenho do servidor até **10×** face às PoL anteriores.
  Consequência directa para o BankProof (§13.5, ponto 9): a
  completude da prova de passivos não pode depender apenas de
  os clientes verificarem a inclusão — o desenho tem de prever
  assinaturas dos titulares sobre os saldos comprometidos, ou
  aceitar explicitamente essa dependência.

## 13.3 Os sistemas de prova — uma genealogia curta

### 13.3.1 Groth16: a referência de prova minúscula

- **Groth (2016).** "On the Size of Pairing-based
  Non-interactive Arguments of Knowledge", *EUROCRYPT 2016*,
  IACR ePrint 2016/260. A construção conhecida como Groth16: a
  prova tem apenas três elementos de grupo — cerca de 192 bytes
  na curva BLS12-381 — e a verificação são três emparelhamentos
  (pairings), independentemente do tamanho do circuito. É o
  sistema mais compacto em produção e o mais rápido de verificar.
- O custo: **setup confiável específico do circuito**. Cada
  circuito novo exige uma cerimónia nova, e a segurança depende
  de que o "lixo tóxico" da cerimónia tenha sido destruído. Para
  uma prova de passivos que muda sempre que o esquema de contas
  muda, isto é um custo operacional permanente — e uma
  dependência de confiança que o BankProof preferia não ter.

### 13.3.2 Plonk: setup universal e actualizável

- **Gabizon, Williamson & Ciobotaru (2019).** "Plonk:
  Permutations over Lagrange-bases for Oecumenical Noninteractive
  arguments of Knowledge", IACR ePrint 2019/953. Um zk-SNARK
  universal: um único *structured reference string* (SRS) serve
  para qualquer circuito até um tamanho máximo, e o SRS é
  actualizável — novos participantes podem contribuir aleatoriedade
  a qualquer momento. O tempo do provador é significativamente
  menor que o do Sonic, o predecessor universal (7,5 a 20 vezes
  menos exponenciações de grupo, conforme a estrutura do circuito,
  segundo os autores). As variantes TurboPlonk e UltraPlonk
  alimentam zk-rollups como Aztec, zkSync Era, Polygon zkEVM e
  Scroll.
- O custo restante: continua a ser um sistema baseado em
  emparelhamentos (tipicamente KZG), logo continua a precisar de
  um SRS confiável — ainda que universal e actualizável — e
  continua a assentar no logaritmo discreto em curvas elípticas,
  que o algoritmo de Shor quebra (§13.4).

### 13.3.3 STARKs: transparência e resistência quântica

- **Ben-Sasson, Bentov, Horesh & Riabzev (2018).**
  "Scalable, transparent, and post-quantum secure computational
  integrity", IACR ePrint 2018/046. O zk-STARK: sem setup
  confiável (transparente), assente apenas em funções de hash
  resistentes a colisões, com verificação que escala
  exponencialmente mais depressa que o tamanho da base de dados.
  A demonstração original é uma prova de não-pertença numa base
  de dados de ADN — o operador prova um resultado sem publicar
  os registos. O mecanismo de proximidade por trás é o FRI:
- **Ben-Sasson, Bentov, Horesh & Riabzev (2018).** "Fast
  Reed-Solomon Interactive Oracle Proofs of Proximity",
  *ICALP 2018*. O FRI é o teste de proximidade a códigos
  Reed-Solomon que sustenta quase todos os STARKs em produção.
- **Arnon, Chiesa, Fenzi & Yogev (2024).** "WHIR: Reed–Solomon
  Proximity Testing with Super-Fast Verification", IACR ePrint
  2024/1586, 21 nov 2024; *EUROCRYPT 2025*. O sucessor do STIR
  na linhagem FRI: um IOP de proximidade para códigos de
  Reed-Solomon restringidos, que serve directamente de esquema
  de compromisso polinomial e substitui FRI, STIR e Basefold.
  Números dos autores, a 100 bits de segurança: comprometer e
  abrir demora 1,2 s, comunica 63 KiB, e a verificação demora
  360 microssegundos. Implementação de referência em Rust
  (ecossistema arkworks). Para o BankProof, WHIR é o candidato
  actual a compromisso polinomial baseado em hashes com a
  verificação mais rápida — relevante porque o verificador da
  prova de passivos tem de ser barato (§13.5, ponto 7).
- **Skatharoudis (2026).** "SoK: Hash-Based Polynomial
  Commitments and Low-Degree Tests: From FRI to Basefold, STIR,
  and WHIR", IACR ePrint 2026/1367 — autor único, confirmado e
  lido directamente na ronda 39 (a ronda 11 citava-o com
  ressalva; a ressalva cai). Sistematiza sete esquemas ao longo
  de duas linhagens — a de testes de proximidade Reed-Solomon
  (FRI, DEEP-FRI, STIR, WHIR) e a de compromissos tensoriais de
  códigos lineares (Ligero, Brakedown) — que se fundem em
  Basefold e WHIR. Três correcções que importam ao BankProof:
  **(a)** as conjecturas de solidez "até à capacidade" em que
  quase todos os sistemas em produção calibram os parâmetros
  tiveram as suas formas mais fortes — incluindo a conjectura
  de acordo mútuo correlacionado por trás dos esquemas mais
  novos — **refutadas sobre corpos grandes no fim de 2025**; a
  solidez até ao limite de Johnson não é afectada e a
  reprecificação prática é modesta, mas o desconto que o
  ecossistema tinha tacitamente assumido estava, na sua forma
  optimista, errado; **(b)** a solidez FRI até ao limite de
  Johnson pertence a Ben-Sasson et al. (2020, análise de
  *proximity gaps*), não ao artigo original do FRI — um erro de
  atribuição rotineiro; **(c)** o truque DEEP que sobrevive em
  produção (DEEP-ALI, do lado das restrições) é distinto da
  modificação do teste de proximidade com que costuma ser
  confundido. Exemplo quantitativo do artigo: a uma taxa de 1/4
  e 80 bits de segurança, a análise do ethSTARK precisa de 31
  consultas FRI sob a conjectura de capacidade, mas de 79 sob a
  análise provada de Johnson — um factor de 2,5× no tamanho da
  prova. É a confirmação independente, pelo outro lado, do aviso
  de Skatharoudis (2026/1371) em §13.3.7: publicar o sistema
  sem publicar o regime de solidez demonstrável é publicar
  metade da segurança.
- O custo: provas muito maiores que as de um SNARK (dezenas a
  centenas de KB contra ~200 bytes) e um provador mais pesado por
  unidade de computação. É a troca que a OKX aceita na sua prova
  de reservas mensal (`docs/09 §9.5.3`) em troca de não precisar
  de setup confiável.

### 13.3.4 Range proofs: Bulletproofs e a não-negatividade

- **Bünz, Bootle, Boneh, Poelstra, Wuille & Maxwell (2018).**
  "Bulletproofs: Short Proofs for Confidential Transactions and
  More", *IEEE Symposium on Security and Privacy 2018*. Uma
  prova de intervalo sem setup confiável, assente apenas no
  logaritmo discreto: provar que um valor comprometido está num
  intervalo usa apenas `2·log2(n) + 9` elementos de grupo e de
  corpo, onde `n` é o tamanho em bits do intervalo — logo uma
  prova de intervalo de 64 bits tem 21 elementos. As provas
  agregam-se: provar que `m` compromissos estão no intervalo
  custa apenas `O(log m)` elementos a mais que uma prova única.
  A verificação em lote de 32 provas agregadas custa menos que
  verificar 32 assinaturas ECDSA, segundo os autores.
- Para a prova de passivos, o Bulletproof é o instrumento exacto
  do ponto 2 de §13.1: cada folha carrega uma prova de que o
  saldo está em `[0, 2^64)` sem revelar o saldo. A Monero adoptou
  Bulletproofs em Outubro de 2018 para transacções confidenciais
  (fonte secundária). As sucessoras Bulletproofs+ e Bulletproofs++
  reduziram ainda mais o tamanho (fontes secundárias).

### 13.3.5 Recursão e folding: provar todos os dias

Uma prova de passivos de um banco tem milhões de folhas. Gerar uma
prova monolítica sobre todas elas é o que leva a Binance 40–50 horas
(`docs/09 §9.5.2`). A saída é dividir e recombinar: provar lotes
pequenos e depois provar que as provas dos lotes verificam — recursão
— ou dobrar (fold) instâncias umas nas outras sem verificar cada
prova dentro do circuito.

- **Bowe, Grigg & Hopwood (2019).** "Halo: Recursive Proof
  Composition without a Trusted Setup", IACR ePrint 2019/1021.
  O primeiro exemplo prático de composição recursiva de provas
  sem setup confiável, usando apenas ciclos de curvas elípticas
  ordinárias: a verificação cara (o argumento de produto interno)
  é amortizada e adiada até ao fim do ciclo. As provas totalmente
  recursivas têm 3,5 KiB. É a ideia que está por trás do Halo2
  da Zcash e, por essa via, de vários zkEVMs.
- **Kothapalli, Setty & Tzialla (2022).** "Nova: Recursive
  Zero-Knowledge Arguments from Folding Schemes", *CRYPTO 2022*.
  O folding evita SNARKs por completo no passo recursivo: dobrar
  duas instâncias numa só tem custo dominado por duas
  multiexponenciações, e o *overhead* de recursão é constante
  (duas multiplicações escalares em circuito). Não precisa de
  setup confiável nem de FFTs.
- **Acumulação como alternativa à recursão (2026).** A recursão
  verifica cada prova dentro do circuito seguinte; a acumulação
  mantém um estado autenticado que se actualiza a cada segmento
  e só no fim exporta um objecto de verificação convencional.
  Investigação de estudante publicada via competição de
  investigação Ledger N3XT (2026), com o OpenVM como caso de
  estudo e o esquema WARP: o provador WARP central ficou 1,51–
  1,54× mais lento que o provador recursivo equivalente e o
  pipeline completo 1,34–1,37×, mas a prova final ficou 28,6%
  mais pequena, com latência de verificação comparável. Para o
  BankProof, a lição é de arquitectura, não de escolha: a
  composição diária de lotes pode ser feita por recursão ou por
  acumulação, e a acumulação troca provador mais lento por prova
  final mais pequena — a decisão depende de quem paga o custo do
  provador (o banco) contra quem paga o custo da prova (o
  verificador público).
- É esta linhagem que torna a cadência diária possível: a
  PoRv2 da OtterSec/Backpack prova 750 000 utilizadores em 8
  minutos com provas recursivas Plonky2 (`docs/09 §9.5.4`). O
  problema da cadência deixou de ser criptográfico e passou a ser
  de engenharia.

### 13.3.6 zkVMs: escrever o programa, não o circuito

A geração mais recente não pede ao programador que desenhe um
circuito: compila um programa normal (Rust, C) para RISC-V e prova
a execução. Para o BankProof isto importa porque a lógica da prova
— ler o livro-razão, somar, verificar intervalos, reconciliar com
os sistemas de pagamento — é um programa, não um circuito fixo.

- **SP1 (Succinct).** zkVM de uso geral, 100% open-source,
  programas em Rust compilados para RISC-V (rv32im), com
  pré-compilações criptográficas e um pipeline de enrolamento
  recursivo STARK-para-SNARK para verificação em cadeia. Usado
  pela AggLayer da Polygon e pela ponte Blobstream da Celestia,
  entre outros. **Correcção da ronda 39:** a descrição da ronda
  11 ("assente no Plonky3 com o corpo BabyBear") descreve uma
  arquitectura antiga. Desde a **V6 — SP1 Hypercube, em mainnet
  desde 19 fev 2026** — o SP1 assenta inteiramente em polinómios
  multilineares, com o esquema de compromisso "Jagged PCS", que
  só cobra pelas partes do traço efectivamente usadas; é, segundo
  a Succinct, o primeiro zkVM construído inteiramente sobre
  polinómios multilineares. Números do fornecedor (não
  verificados de forma independente): 4× mais rápido que o SP1
  Turbo anterior em cargas de computação intensiva, 2× mais
  rápido na prova de blocos Ethereum com muitas pré-compilações,
  e 99,7% dos blocos Ethereum provados em menos de 12 segundos
  com 16 GPUs RTX 5090. A actualização OP-Succinct Lite na
  mainnet da Celo (26 mai 2026) adoptou o Hypercube com reduções
  esperadas de mais de 75% na latência e mais de 60% no custo.
  Nota de segurança (análise secundária de out 2026 sobre a
  documentação de segurança do SP1): o argumento de memória do
  Hypercube assenta na dificuldade do logaritmo discreto numa
  curva elíptica sobre a extensão de grau 7 do corpo KoalaBear —
  logo não é pós-quântico — e a prova é de ~529 KiB no caso
  esperado e ~887 KiB no pior caso, a 100 bits no regime de
  descodificação única. É também o "provador multilinear baseado
  em sumcheck a chegar à mainnet em 2026" que Skatharoudis
  (2026/1367) cita como exemplo de implementação.
- **Yang, Cheng, Tang, Yang, Zhang & Ren (2026).** "SoK:
  Understanding zkVM: From Research to Practice", IACR ePrint
  2026/525; *AsiaCCS 2026*. A sistematização dos zkVMs que a
  ronda 11 citava apenas via Skatharoudis — agora confirmada e
  lida directamente. Decompõe os zkVMs em três camadas — (1) a
  ISA, que define a semântica das instruções e a geometria do
  traço; (2) a camada da VM, que captura a execução e organiza
  as restrições; (3) a camada de prova, que converte traços em
  restrições algébricas — e avalia experimentalmente zkVMs
  representativos dentro desse quadro. Para o BankProof, o quadro
  de três camadas é a forma certa de comparar candidatos: a
  escolha da ISA decide a geometria do traço e o custo da
  verificação de memória (de verificações Merkle em linha a
  permutações offline, derivadas logarítmicas e argumentos por
  carimbo temporal), e o desempenho de um zkVM não se resume a
  um número de "provas por segundo" sem dizer em que camada
  está o ganho.
- **RISC Zero zkVM.** STARKs sobre RISC-V (corpo Goldilocks),
  também open-source, com um pipeline de recursão próprio e
  verificação em cadeia via Groth16.
- **Arun, Setty & Thaler (2024).** "Jolt: SNARKs for Virtual
  Machines via Lookups", *EUROCRYPT 2024*, LNCS 14656, pp. 3–33
  (ePrint 2023/1217). Uma técnica de *front-end* nova: quase todo
  o circuito passa a ser *lookups* numa tabela gigante que só
  depende do conjunto de instruções, provados pelo argumento de
  lookup Lasso (Setty, Thaler & Wahby, EUROCRYPT 2024). O custo
  dominante do provador para RISC-V é inferior a onze elementos
  de corpo de 256 bits comprometidos por passo da CPU. A
  motivação declarada é a auditabilidade: um circuito feito de
  lookups é mais simples de rever que um circuito aritmético
  artesanal — uma propriedade que pesa a favor de Jolt quando o
  verificador é o público e o regulador, não só uma máquina.
- Nota de honestidade: Jolt na sua versão original compromete
  com curvas elípticas (não é pós-quântico); existe uma variante
  *Lattice Jolt* assente em reticulados (a16z, 2026, fontes
  secundárias). Nenhum destes sistemas é, hoje, uma escolha
  fechada para o BankProof — são a prateleira de onde se escolhe.
- **Rand Protocol (2026).** "A proof of liabilities",
  documentação do Rand Protocol, verificada contra o nó
  completo (commit `48dc04b`, cadeia 18) em 30 set 2026. O
  primeiro exemplo **implementado e em produção** de uma prova
  de passivos com a construção Maxwell+ exacta — e o caso de
  estudo que faltava a este documento. O programa, escrito em
  Rust e corrido como programa confidencial na cadeia, constrói
  a árvore de soma dentro do programa, a partir da lista privada
  de contas, e prova três coisas: a raiz publicada no recibo é
  a raiz de uma árvore de soma sobre as contas fornecidas; cada
  soma é a soma verdadeira das duas abaixo, sem overflow; e o
  total na raiz é no máximo o valor de reservas fixado na
  implementação. As hashes, exactas:
  `leaf = SHA-256(be32(0) ‖ id (16 bytes) ‖ be64(balance))` e
  `node = SHA-256(be32(1) ‖ left hash ‖ be64(left sum) ‖ right
  hash ‖ be64(right sum))` — separação de domínio por etiqueta
  0/1, somas ligadas no hash do nó, `checked_add` em `u64`
  (overflow devolve o estado 4 em vez de uma soma enrolada).
  Custos medidos, 12 contas: 7 492 ciclos, 75 compressões
  SHA-256, gás 12 489, prova de 1 911 152 bytes, ~123 s para a
  prova da chamada mais ~112 s de pacote, pico de 6,6 GB de
  RAM; 32 contas (o tecto de uma chamada, por o orçamento de
  compressões ser 128) custam 10 681 ciclos e 95 compressões.
  O caminho de inclusão que o cliente recebe transporta as
  somas irmãs — e a documentação diz plainamente que isso vaza
  a soma do vizinho, que só compromissos no lugar dos números
  escondem. Os autores declaram também, com a mesma franqueza,
  o que a prova **não** dá: as reservas em si (o número precisa
  da sua própria evidência), a completude sem os clientes (a
  conta omitida só é encontrada pelo seu titular), um instante
  que coincida com o das reservas (o custodiante pode pedir
  fundos emprestados para a hora do snapshot) e mais de 32
  contas por chamada. Para o BankProof, o valor deste exemplo é
  triplo: a construção exacta está escrita e medida (é o
  Maxwell+ da §13.2 com números, não com intenções); o tecto de
  32 contas por chamada mostra que a agregação por sub-árvores
  não é um luxo, é um requisito de arquitectura; e a lista de
  limitações é o modelo de honestidade que a nossa própria
  documentação deve imitar.
- **Verificação de versões, 5 dez 2026 (Wavect).** "Zero-Knowledge
  Proofs in 2026: Production-Ready?", Wavect GmbH, publicado
  5 jul 2026 com verificação de versões de 5 dez 2026 (fonte
  secundária — blogue de engenharia, não revisto por pares, mas
  com as versões conferidas contra os repositórios): SP1
  **v6.10.0** (23 out 2026), RISC Zero **v3.1.0** (10 nov 2026),
  OpenVM **v2.1.0** (4 nov 2026; a 2.0 é uma versão de produção
  auditada, com P99 de 9,8 s na prova de blocos Ethereum
  reportado sobre oito GPUs RTX 5090), Jolt ainda em
  **v0.3.0-alpha** (1 out 2025, pré-lançamento, explicitamente
  não recomendado para produção); Noir **1.0.0 estável** desde
  29 out 2026. O mesmo artigo regista o estado da prova de
  blocos Ethereum em tempo real: a especificação da Ethereum
  Foundation (jul 2025) exige menos de 10 s para 99% dos
  blocos, num equipamento até 100 000 dólares, até 10 kW,
  provas abaixo de 300 KiB e sem setup confiável; o custo médio
  por prova de bloco no rastreador público ethproofs caiu de
  1,69 dólares (jan 2025) para menos de 4 cêntimos (dez 2025);
  em 5 dez 2026 o rastreador avaliava 9 provadores, 3 elegíveis,
  com custos por prova lidos entre 0,16 e 0,35 cêntimos — mas
  só 60,6% dos 452 169 blocos avaliados foram sucessos abaixo
  de 10 s, contra a meta de 70% do próprio rastreador. Ou seja:
  a prova em tempo real está demonstrada em equipamentos
  especificados, não universalmente disponível.
- **Medição própria da Wavect, 5 dez 2026.** No mesmo artigo,
  os autores provam a mesma computação de brinquedo
  (`x_{i+1} = x_i³ + 42`, N passos) com dois provadores
  open-source em Rust, num portátil Apple M3 Pro, um só fio:
  winterfell 0.13.1 (STARK transparente baseado em hashes, 95
  bits de segurança conjecturada) e ark-groth16 0.6.0 sobre
  BN254. A prova STARK cresce de 29,6 KB para 85,2 KB enquanto
  o trabalho cresce 256 vezes (N de 1 024 para 262 144); a prova
  Groth16 fica constante em 128 bytes. A STARK verifica mais
  depressa em CPU (menos de 1 ms contra ~1,4 ms do emparelhamento
  Groth16), mas a chave de prova Groth16 cresce linearmente,
  ~448 bytes por passo, até 117,4 MB aos 262 144 passos — um
  custo de transferência que pesa mais num telefone do que o
  tempo de prova. Caveat registado pelos próprios autores, e
  aqui também: as duas bibliotecas usam corpos e níveis de
  segurança diferentes, por isso não é uma classificação de
  velocidade entre sistemas — é uma medição do compromisso
  tamanho-da-prova vs. tamanho-da-chave no mesmo enunciado.
- **Rastreador ethproofs, leitura ao vivo de 9 dez 2026
  (11:38 UTC).** A corrida para zkEVMs de nível mainnet está na
  fase 2 de 5 (o "sprint" de segurança; marco M2 em curso:
  100 bits demonstráveis / 600 KiB). **8 provadores avaliados,
  3 elegíveis** — os mesmos três de 5 dez: ZisK 4x5090, ZisK
  2x5090 e Pico 3.2 4x5090. Desempenho agregado de prova em
  tempo real: **401 560 blocos avaliados, 74,6% de sucessos
  abaixo de 10 s** (1,56% "atordoados", 0,07% "paralisados",
  23,8% offline) — **acima da meta de ≥70% do próprio
  rastreador**, que a 5 dez ainda não era cumprida (60,6%).
  Atenção à comparação: o denominador mudou (452 169 a 5 dez,
  401 560 a 9 dez), por o rastreador trabalhar sobre uma janela
  móvel — os dois números não são duas medições da mesma
  amostra. Na tabela dos elegíveis: ZisK 4x5090, 99,78% abaixo
  de 10 s, 0,0023 dólares por prova; Pico 3.2 4x5090, 99,70%,
  0,0037 dólares; ZisK 2x5090, 99,51%, 0,0017 dólares. Elegibilidade
  semanal: ZisK 4x5090 81% das semanas, zkDTVM 1x5090 19%, ZisK
  2x5090 19%, Pico 3.2 4x5090 15% — e 0% para Pico 3.2 2x5090,
  Airbender v3 2x5090, Succinct Twin Peaks 2x5090 e Ziren
  4x5090. Total de provas 305 754, das quais 299 481 elegíveis
  (97,9%). A revisão de 2025 e o roteiro de 2026 da EthProofs
  (HackMD, 6 dez 2025) dão o contexto: desde o lançamento, a
  28 jan 2025, foram integrados 7 zkVMs e 15 provadores e
  verificados ~200 mil blocos, com a latência a cair 5× e os
  custos 15×; para 2026 o centro de gravidade muda da
  velocidade bruta para a **qualidade, a segurança, a
  diversidade e a resiliência**, com linha de vista para cerca
  de cinco zkEVMs com P99 abaixo de 10 s em hardware de 10 kW.
- **Verificação de versões, 9 dez 2026.** A verificação de 5
  dez da Wavect continua a ser a última publicada por essa
  fonte: SP1 v6.10.0, RISC Zero v3.1.0, OpenVM v2.1.0, Jolt
  v0.3.0-alpha, Noir 1.0.0 — nenhuma versão nova registada
  entre 5 e 9 dez 2026.
- **Rastreador ethproofs, segunda leitura ao vivo de 9 dez 2026
  (21:06 UTC) — actualização da ronda 69.** A corrida continua
  na fase 2 de 5, com os mesmos 8 provadores avaliados e os
  mesmos 3 elegíveis (ZisK 4x5090, ZisK 2x5090, Pico 3.2
  4x5090). Desempenho agregado: **401 488 blocos avaliados,
  75,3% de sucessos abaixo de 10 s** (1,56% "atordoados", 0,07%
  "paralisados", 23,1% offline) — **acima da meta de ≥70%**,
  contra 74,6% na leitura das 11:38 UTC do mesmo dia (401 560
  blocos). Total de provas 308 523, das quais 302 259 elegíveis
  (98%). Elegibilidade semanal inalterada (ZisK 4x5090 81%,
  zkDTVM 1x5090 19%, ZisK 2x5090 19%, Pico 3.2 4x5090 15%, os
  restantes 0%). O aviso da ronda 59 mantém-se: o denominador
  voltou a mexer-se (401 560 → 401 488), por o rastreador
  trabalhar sobre uma janela móvel — a subida de 0,7 pontos
  está dentro do ruído da janela, não é uma tendência medida.

### 13.3.7 A viragem dos corpos pequenos (2022–2026)

A tendência que domina o estado da arte actual não é um sistema
novo, e sim uma escolha de corpo finito: provar sobre corpos cada
vez menores, porque a aritmética de corpos pequenos é a aritmética
que o hardware faz depressa.

- **Plonky2 (Polygon Zero, 2022).** STARK recursivo sobre o corpo
  Goldilocks (primo de 64 bits, `2^64 − 2^32 + 1`), desenhado para
  recursão rápida e hardware.
- **Plonky3 (Polygon, 2024).** Kit modular de construção de
  sistemas de prova: o mesmo protocolo, com o corpo e o hash à
  escolha — BabyBear, KoalaBear, Mersenne31, Goldilocks; Poseidon2,
  BLAKE3, Keccak-256, entre outros; o único esquema de compromisso
  polinomial disponível no lançamento era o FRI. A Polygon
  anunciou em Dezembro de 2024 mais de 2 milhões de hashes por
  segundo num M3 Max, acima dos 500 mil por segundo do Stwo da
  StarkWare na mesma comparação. A comparação directa
  Plonky3-vs-Stwo continua sem verificação independente até à
  ronda 39 (a ronda 11 já o assinalava): o que existe é uma
  comparação padronizada de outro fornecedor — thirdweb, mar
  2026, circuito de pré-imagem SHA-256 com ~22 000 restrições,
  AMD EPYC 7763 — que mede Groth16 192 bytes / ~230 mil gas,
  PLONK 576 bytes / 320 mil, SP1 768 bytes / 350 mil, Halo2
  1,2 KB / 450 mil, Nova 10 KB por passo / 800 mil, e STARK
  bruto 42 KB / ~2,5 milhões de gas (blogue comercial, não
  revisto por pares; ver log da ronda 39). **Actualização da
  ronda 49:** o relatório de benchmarks do lado do cliente
  Q1'26 (ver abaixo) **não inclui nem o Plonky3 nem o Stwo**
  entre os seus 15 sistemas — logo a comparação directa
  continua sem verificação independente, e o item em aberto da
  ronda 11 mantém-se aberto. **Actualização da ronda 59:** a
  actualização dos benchmarks CSP (resultados de 2 nov 2026,
  ver abaixo) **continua sem incluir nem o Plonky3 nem o Stwo**
  — e há agora uma razão estrutural para isso, e não só uma
  lacuna da lista: segundo o levantamento independente de
  8 dez 2026 (zapp.ing, fonte secundária, que leu os
  repositórios directamente), o **Stwo não tem circuito
  SHA-256** (usa Blake2s, Blake3 ou Keccak) nem conhecimento
  zero na biblioteca central, enquanto o Plonky3 tem circuito
  SHA-256 mas nenhum exemplo publicado que combine o circuito
  SHA-256, uma árvore de Merkle SHA-256 e a configuração de
  ocultação — ou seja, os dois sistemas nem sequer partilham
  uma carga de trabalho na qual se possam comparar. O livro de
  benchmarks S-two da Starknet (jul 2025, commit `f27856e`)
  dá, pelo menos, números independentes do **Stwo** (CPU, sem
  GPU): Fibonacci com n = 4 194 304 em 60,9 s de prova; SHA-256
  de 2 048 bytes em 17,7 s — mas não mede o Plonky3, por isso
  o confronto continua por verificar.
- **Benchmarks do lado do cliente, Q1'26 (Privacy & Scaling
  Explorations / EthProofs, 2026).** "Benchmarks Report —
  Q1'26", HackMD, dados em ethproofs.org/csp-benchmarks,
  código aberto em github.com/privacy-ethereum/csp-benchmarks.
  A primeira comparação independente, aberta e reproduzível que
  este documento pode citar: 15 sistemas (8 sistemas de prova
  — Binius, Barretenberg/Noir, Groth16/Circom, Expander,
  Plonky2, ProveKit/Noir, Spartan2, Rookie Numbers — e 7 zkVMs
  — Cairo-M, Jolt, Ligetron, Miden, Nexus, RISC Zero, Stark-V)
  medidos no mesmo hardware fixo de consumo, um AWS mac2.metal
  (Apple M1, 8 núcleos, 16 GB de RAM), em cargas padronizadas
  (SHA-256 e Keccak-256 de 128 a 2 048 bytes, uma assinatura
  ECDSA, Poseidon/Poseidon2 de 2 a 16 elementos), com tempo de
  prova, tempo de verificação, RAM máxima, tamanho da prova e
  tamanho dos artefactos de pré-processamento. Números que
  interessam ao BankProof: para SHA-256 de 2 048 bytes, o
  Binius prova em **103 ms** (Keccak em 40,6 ms) com 160 MB de
  RAM — os corpos binários tratam as operações bit a bit sem o
  custo de as representar em aritmética de corpo primo; só três
  sistemas ficam abaixo de 600 MB de RAM para SHA-256 (Ligetron
  140 MB, Binius 160 MB, Barretenberg 584 MB), e o Miden, que
  prova uma ECDSA em 346 ms, precisa de 11,1 GB para SHA-256;
  o Plonky2 prova Poseidon de 16 elementos em 15,2 ms com
  4,7 MB, mas precisa de 9,42 GB para SHA-256. A prova mais
  pequena em todos os circuitos é a do Circom (Groth16),
  ~1 KB — mas o seu pré-processamento é de 1,25 GB para Keccak
  e 592 MB para SHA-256, contra 492 bytes do Cairo-M; e as
  provas acima de 128 KB não cabem numa só transacção Ethereum
  (teto de calldata do mempool). **11 dos 15 sistemas são
  pós-quânticos** (compromissos baseados em hashes); e só **dois
  combinam conhecimento zero, segurança pós-quântica e 128 bits
  de segurança: ProveKit e Ligetron** — "provas pós-quânticas
  compactas para verificação em cadeia continuam a ser um
  problema em aberto", nas palavras do relatório. A conclusão
  que o relatório tira, e que este documento adopta: nenhum
  sistema domina todas as métricas — os provadores mais rápidos
  tendem a gastar mais memória, as provas mais pequenas vêm de
  sistemas que não são pós-quânticos, e 7 dos 15 sistemas nem
  sequer oferecem conhecimento zero. Para o BankProof, isto
  fixa o método de escolha (§13.5, ponto 10): medir no hardware
  do verificador, não no do fornecedor.
- **Benchmarks do lado do cliente — actualização, resultados de
  2 nov 2026 (lidos ao vivo em ethproofs.org/csp-benchmarks a
  9 dez 2026).** O mesmo hardware fixo (AWS mac2.metal, Apple
  M1, 8 núcleos, 16 GB) e as mesmas cargas padronizadas, com
  uma rotação na lista: **Expander e Nexus saem; Flock e
  ProveKit-Groth16 entram**; continuam 15 sistemas. SHA-256 de
  2 048 bytes: **Binius64 67 ms** de prova, 59 ms de verificação,
  248 MB de RAM, prova de 415 KB, 96 bits, com conhecimento
  zero e pós-quântico; **Flock 34 ms**, 6 ms, 51 MB, 525 KB,
  100 bits — o mais rápido da tabela, mas **sem conhecimento
  zero**; **ProveKit 1,9 s**, 389 ms, 1,12 GB, 3,08 MB, **128
  bits, com conhecimento zero e pós-quântico**; **ProveKit-
  Groth16 2,4 s**, 28 ms, 1,54 GB, **prova de 200 bytes**,
  100 bits, com conhecimento zero mas não pós-quântico; **Jolt
  3,4 s**, 171 ms, 295 MB, 85 KB, 100 bits, com conhecimento
  zero; **Spartan2 542 ms**, 87 ms, 1,91 GB, 77 KB, 128 bits,
  sem conhecimento zero e sem ser pós-quântico; Circom
  (Groth16) 4,8 s, 423 ms, 1,26 GB, ~1 KB, 100 bits;
  **RISC Zero 18,5 s constantes** (custo fixo dominante) em
  todos os tamanhos, 13 ms de verificação, 1,48 GB, 218 KB,
  96 bits, sem conhecimento zero; Ligetron 5,7 s, 1,5 s,
  144 MB, 7,24 MB, 128 bits, sem conhecimento zero; Plonky2
  24,3 s, 820 ms, 9,09 GB, 178 KB, 97 bits; Miden 1 min, 3 ms,
  10,60 GB, 276 KB, 94 bits. A conclusão do Q1'26 mantém-se:
  **só o ProveKit combina conhecimento zero, segurança
  pós-quântica e 128 bits** entre os 15 (a Ligetron, que o
  fazia no Q1'26, aparece agora na tabela como "conhecimento
  zero: não" — a classificação do próprio rastreador mudou, e
  fica aqui registada a divergência, não resolvida nesta
  ronda). E continua a não haver nem Plonky3 nem Stwo na lista.
- **Benchmarks do lado do cliente — segunda leitura, noite de
  9 dez 2026 (actualização da ronda 69).** Os resultados de
  2 nov 2026 estão **inalterados** na releitura ao vivo
  (ethproofs.org/csp-benchmarks, 21:06 UTC): os mesmos 15
  sistemas, os mesmos números. A releitura regista duas colunas
  que a ronda 59 não tinha registado. **Auditoria:** só o
  Plonky2 aparece como "auditado"; o Circom e o RISC Zero como
  "parcialmente auditados"; os outros doze como "não
  auditados" — incluindo o mais rápido da tabela (Binius64,
  67 ms) e o único sistema que combina conhecimento zero,
  segurança pós-quântica e 128 bits (ProveKit). **Manutenção:**
  o Plonky2 e o Cairo-M aparecem como "não mantidos"; os
  restantes como "mantidos". Tabelas de velocidade não são
  tabelas de segurança, e a diferença fica registada onde os
  números vivem. **Pergunta em aberto:** a tabela de
  propriedades indica o **campo/curva BN254** para o ProveKit
  (Spartan+WHIR), o ProveKit-Groth16, o Jolt, a Ligetron, o
  Barretenberg e o Circom. O aviso da EF de 6 dez 2026 diz
  respeito aos logaritmos discretos de emparelhamento; se um
  PCS baseado em hashes (WHIR) sobre o corpo da BN254 é
  afectado por ele é uma pergunta que o aviso não responde —
  fica registada, não respondida (ver §13.5, ponto 14).
- **Diamond & Posen (2023).** "Succinct Arguments over Towers of
  Binary Fields", IACR ePrint 2023/1784, publicado no
  *EUROCRYPT 2025*. O sistema Binius: SNARKs sobre torres de
  corpos binários até ao corpo de dois elementos, F₂ — um bit
  ocupa exactamente um bit de memória do provador, sem
  *embedding overhead*. Adapta o Brakedown (CRYPTO 2023) e o
  HyperPlonk para corpos binários. Protótipos em FPGA citados
  por fontes secundárias fazem multiplicações em corpos binários
  num ciclo de relógio.
- **Skatharoudis (2026).** "The Small-Field Turn in Succinct
  Proofs: A Systematization of Finite-Field Choice in Modern
  SNARKs and STARKs", IACR ePrint 2026/1371. A primeira
  sistematização do movimento: organiza as famílias de corpos em
  produção (Goldilocks de 64 bits, os primos de 31 bits BabyBear
  e KoalaBear, o primo de Mersenne `2^31 − 1` via Circle STARKs, e
  as torres binárias) pelas propriedades estruturais que
  determinam a escolha — ajuste à palavra de máquina, 2-adicidade,
  custo de redução e estrutura de S-box dos hashes algébricos — e
  mostra como cada uma se realiza num provador em produção
  (Plonky2, Plonky3, Stwo, Binius). O aviso central do artigo, e
  o mais importante para o BankProof: **a segurança demonstrável
  (provable) da maioria dos conjuntos de parâmetros FRI em
  produção fica 21 a 63 bits abaixo do nível conjecturado** —
  isto é, o que os sistemas afirmam ter (128 bits) não é o que
  está demonstrado. A escolha de parâmetros FRI é hoje a decisão
  de segurança menos consistentemente reportada do campo. Um
  segundo trabalho de sistematização do mesmo ano e do mesmo
  autor, Skatharoudis (2026), "SoK: Hash-Based Polynomial
  Commitments and Low-Degree Tests: From FRI to Basefold, STIR,
  and WHIR", IACR ePrint 2026/1367 — confirmado e lido
  directamente na ronda 39, ver §13.3.3 — chega à mesma conclusão
  pelo outro lado: o eixo demonstrável-vs.-conjecturado, e não a
  complexidade assintótica, é a dimensão que mais pesa e menos se
  reporta.
- **Haböck, Levit & Papini (2024).** "Circle STARKs", IACR
  ePrint 2024/278 — a construção que leva o primo de Mersenne
  `2^31 − 1` aos STARKs (o Stwo da StarkWare usa-a). Citado aqui
  via Skatharoudis (2026).

## 13.4 Comparação directa

| Sistema | Setup confiável? | Pós-quântico? | Tamanho da prova | Ponto forte | Ponto fraco |
|---|---|---|---|---|---|
| Groth16 (2016) | Sim, por circuito | Não (emparelhamentos) | ~192 bytes | Menor prova, verificação mais rápida | Cerimónia por circuito |
| Plonk (2019) | Sim, universal e actualizável | Não (KZG/emparelhamentos) | ~centenas de bytes | Um SRS para todos os circuitos | Ainda depende do SRS |
| STARK / FRI (2018) | Não | Sim (só hashes) | Dezenas a centenas de KB | Transparente, PQ | Provas grandes, provador pesado |
| Bulletproofs (2018) | Não | Não (log. discreto) | Logarítmica (`2·log2(n)+9`) | Range proofs sem setup | Verificação linear, sem succinctness total |
| Halo / Nova (2019/2022) | Não | Não (curvas elípticas) | KB, recursiva | Recursão barata, cadência diária | Não PQ; complexidade de implementação |
| Plonky3 / Binius (2024/2023) | Não (FRI) | Sim (hashes / corpos binários) | Dezenas de KB | Provador mais rápido do estado da arte | Parâmetros de segurança FRI com margem demonstrável abaixo da conjecturada |
| zkVMs (SP1, RISC Zero, Jolt) | Depende do backend | Depende do backend | Depende do backend | Programa em Rust, não circuito artesanal | O backend é que decide as propriedades |

Duas linhas da tabela merecem destaque. Primeiro, **não há
sistema que seja simultaneamente o mais compacto, transparente e
pós-quântico**: Groth16 ganha em tamanho e perde em confiança e em
futuro quântico; STARK ganha em transparência e futuro quântico e
perde em tamanho. A comparação independente do lado do cliente
Q1'26 confirma-o por medição: nenhum dos 15 sistemas domina todas
as métricas, e só dois (ProveKit e Ligetron) combinam conhecimento
zero, segurança pós-quântica e 128 bits ao mesmo tempo (§13.3.7).
**Actualização da ronda 59:** a actualização dos CSP (resultados
de 2 nov 2026) confirma-o de novo, com os extremos ainda mais
nítidos — o provador mais rápido com conhecimento zero e
pós-quântico (Binius64, 67 ms) fica nos 96 bits, não nos 128; a
prova mais pequena (ProveKit-Groth16, 200 bytes) precisa de
1,54 GB de RAM e de um setup confiável; e só o ProveKit cumpre os
três critérios ao mesmo tempo na tabela actual. **Actualização
da ronda 69:** a releitura nocturna da tabela (9 dez 2026) não
muda esta conclusão — o ProveKit continua a ser o único sistema
que cumpre os três critérios — mas acrescenta-lhe um asterisco:
o campo do ProveKit é a BN254, a curva que a EF declarou
insegura a 6 dez 2026 (ver §13.5, ponto 14).
Segundo, a coluna "pós-quântico" não é um detalhe
futurista para um sistema que pretende guardar provas de solvência
durante anos: uma prova guardada hoje com Groth16 pode ser
re-verificada por um adversário quântico amanhã — o que não invalida
a prova histórica, mas invalida a sua reutilização como garantia
futura. Ver `docs/09 §9.4` para o enquadramento de Basileia e
`docs/11` para a superfície de ataque.

## 13.5 Implicações para o BankProof (leituras do projecto, não factos)

1. **Preferir transparente e baseado em hashes.** A prova de um
   banco não pode depender de uma cerimónia de setup que o público
   não testemunhou nem de um SRS cuja destruição do lixo tóxico
   tem de ser acreditada. STARK/FRI, Plonky3 ou Binius satisfazem
   isto; Groth16 e Plonk, não. A transparência não é um luxo
   criptográfico aqui — é o requisito político do projecto: a
   prova tem de ser verificável por quem desconfia do banco.
2. **A cadência decide o sistema, não o contrário.** A prova tem
   de correr diariamente (`docs/09 §9.5.9`, ponto 3). Isso exclui
   provas monolíticas de 40–50 horas e aponta para recursão ou
   folding (Halo/Nova) ou para um zkVM rápido (SP1/RISC Zero)
   sobre lotes — a arquitectura da PoRv2, não a da Binance.
3. **Range proof por folha é obrigatório, não opcional.** A
   não-negatividade é o buraco que a árvore sozinha não fecha
   (§13.1, ponto 2). Bulletproofs agregados ou a restrição de
   intervalo dentro do circuito STARK cumprem o papel; o que não
   pode acontecer é publicar-se uma árvore sem essa prova.
4. **Manter o sistema de prova substituível.** O campo move-se
   depressa demais para uma escolha definitiva em 2026: Binius é
   de 2023, Plonky3 de 2024, e a sistematização de Skatharoudis
   (2026) mostra que até os parâmetros de segurança dos sistemas
   em produção estão a ser reavaliados. O protocolo deve fixar a
   *afirmação* (inclusão, intervalo, soma, total vs. activos) e
   deixar o *sistema de prova* como um módulo com versão, com a
   prova antiga sempre re-verificável.
5. **No caso dos bancos, o total deve ser público.** Aqui o
   BankProof diverge de Provisions e de Bateni & Kambakhsh, que
   escondem o total de passivos por privacidade comercial. Um
   banco que esconde o seu total de depósitos esconde o número
   que o público e o segurador (FGC) mais precisam — e o FGC, como
   mostra a ronda 10, só consegue pagar depressa se a lista de
   credores já existir. Privacidade por conta, transparência no
   total: é essa a combinação que o desenho deve fixar.
6. **Exigir os parâmetros, não só o sistema.** A lição de
   Skatharoudis (2026): dizer "usamos FRI" não diz nada sobre a
   segurança real. A especificação do BankProof deve publicar,
   para cada prova, o sistema, o corpo, o hash, os parâmetros FRI
   e o nível de segurança *demonstrável* — e um verificador
   independente deve poder re-calcular esse nível.
7. **A verificação tem de ser barata e aberta.** Uma prova que só
   um servidor do banco consegue verificar não repara confiança
   nenhuma. O verificador tem de ser open-source, correr numa
   máquina comum, e o formato da prova tem de ser público —
   exactamente como o verificador de inclusão da OKX e o código
   aberto da PoRv2 (`docs/09 §9.5.3–§9.5.4`).
8. **Especificar a construção da árvore, não só "uma árvore".**
   A lição de Hu et al. (2018) e de Chalkias et al. (2022): a
   árvore de soma de Merkle ingénua — hashes dos filhos no nó,
   somas ao lado sem protecção — não liga o total à raiz, e as
   implementações em produção falharam por SHA-1, truncamento
   de hash a 8 bytes e IDs não únicos. A especificação do
   BankProof tem de fixar: hash do nó a ligar valores e hashes
   dos dois filhos (`h = H(vl ‖ vr ‖ hl ‖ hr)`, Maxwell+); hash
   de saída completa, sem truncamento; identificadores de conta
   únicos e pseudónimos; folhas ordenadas deterministicamente; e
   provas de inclusão que transportem as somas irmãs, para o
   verificador poder re-somar o caminho. Sem isto, a prova de
   passivos é uma fachada com a forma certa e o conteúdo errado
   — e o protótipo v0.1 ainda não cumpre este ponto (ver
   `docs/04`).
9. **O modelo de ameaça inclui o conluio com um cliente.**
   Mohamed & Karame (2026): uma prova de passivos que depende
   de cada cliente verificar a sua própria inclusão falha quando
   o banco combina com um cliente — a conta do cúmplice pode
   ser omitida ou inflacionada sem que nenhum verificador
   detecte. A resposta académica é o compromisso vectorial com
   permissão: cada valor comprometido tem de ser assinado pelo
   seu titular. Para o BankProof, isto é um requisito de desenho
   em aberto: ou a especificação prevê assinaturas dos titulares
   sobre os saldos comprometidos (com o custo operacional que
   isso implica para milhões de contas), ou aceita
   explicitamente que a completude depende da verificação de
   todos os clientes — e diz isso ao público, em vez de vender
   a prova como completa por si só.
10. **Medir no hardware do verificador, não no do fornecedor.**
    A lição dos benchmarks do lado do cliente Q1'26: nenhum
    sistema domina todas as métricas, e o número que o fornecedor
    anuncia (hashes por segundo, blocos por segundo) esconde os
    constrangimentos que decidem a escolha — RAM máxima, tamanho
    da prova, tamanho dos artefactos de pré-processamento,
    tempo de verificação. A escolha do BankProof deve ser feita
    contra os constrangimentos do verificador (um telefone com
    4 GB de RAM, uma prova que tem de caber em 128 KB de
    calldata, um verificador que tem de correr numa máquina
    comum), com as três métricas publicadas lado a lado — e
    contra a matriz de segurança (conhecimento zero, pós-quântico,
    128 bits), onde só 2 de 15 sistemas cumprem os três critérios
    ao mesmo tempo.
11. **Auditoria não basta — orçamentar fuzzing, fixação de
    versão e recompensas.** A lição da secção de segurança da
    Wavect (2026), com as fontes que ela cita: a ferramenta
    zkFuzz encontrou 85 bugs, incluindo 59 zero-days, 39
    confirmados pelos programadores, em 452 circuitos públicos
    (arXiv:2504.11961, citado via Wavect); a RISC Zero pagou uma
    recompensa de 50 000 dólares por um bug de solidez encontrado
    depois de auditorias; em mai 2026 encontraram e corrigiram
    um bug crítico de solidez do verificador no Jolt, ainda em
    alfa, e uma falha de solidez com quatro anos no Orchard da
    Zcash exigiu mitigação de emergência e a actualização de rede
    NU6.2; e os primeiros exploits de ZK documentados em
    produção visaram cerimónias Groth16 mal geridas, não a
    matemática da prova. Para o BankProof, isto significa que o
    plano de segurança tem de incluir auditoria **e** fuzzing de
    circuitos, fixação de versão dos sistemas de prova,
    programa de recompensas e resposta a incidentes — e que a
    escolha de um sistema transparente (ponto 1) elimina logo
    uma classe inteira de falhas, a da cerimónia.
    **Actualização da ronda 59 — os dois casos de Mai 2026 agora
    fechados com o registo completo.** (a) **Zcash Orchard /
    NU6.2:** a 29 mai 2026 o investigador Taylor Hornby,
    numa auditoria assistida por IA encomendada pela Shielded
    Labs, encontrou uma vulnerabilidade crítica de solidez no
    circuito da Orchard Action — uma restrição de igualdade em
    falta na multiplicação escalar de base variável do
    `halo2_gadgets` (usar `assign_advice()` onde era preciso
    `copy_advice()`), que quebrava a ligação que impede o
    gasto duplo e podia permitir contrafacção indetectável de
    ZEC. A falha existia desde a activação da Orchard (NU5,
    mai 2022) — **mais de quatro anos** — apesar de várias
    auditorias; não há exploração confirmada em cadeia. Resposta
    em cinco dias: um *soft fork* de emergência a 2 jun 2026
    (bloco 3 363 426; zcashd v6.12.5, zebra v4.5.3) desligou
    temporariamente as acções Orchard, e a actualização de rede
    **NU6.2, activada a 3 jun 2026 às 00:05 EDT (bloco
    3 364 600; zebra v5.0.0)**, voltou a ligá-las com o circuito
    corrigido e uma nova chave de verificação
    (`FixedPostNu6_2`) — um *hard fork* foi necessário porque
    corrigir um circuito ZK obriga a trocar a chave de
    verificação fixada (ZIP 257, estado Final, criado 9 jun
    2026; Zcash Foundation, 3 jun 2026). O ZEC caiu ~40% na
    semana. A lição é a mesma do ponto 11, mas com um número:
    quatro anos de exposição silenciosa num sistema auditado.
    (b) **Jolt, Mai 2026:** a QED encontrou dois bugs — um de
    solidez no verificador (`TrustedAdvice<T>`: o verificador
    não ligava a execução do programa convidado ao compromisso
    público do conselho confiável quando a fase 7 da redução
    era saltada, permitindo provar com um valor e verificar
    com o compromisso de outro) e um de completude no
    rastreador (RV64 `REMW`, o caso limite `i32::MIN % 0`,
    rejeitava uma execução honesta) — **ambos corrigidos** pela
    equipa do Jolt (incluindo o caminho `zk` análogo, PR
    #1485). A isto junta-se uma classe inteira: a OtterSec
    encontrou falhas de ligação Fiat–Shamir em **seis zkVMs**
    entre set 2025 e mar 2026 (o Jolt foi reportado em set 2025
    e corrigido a 3 out 2025, PR #981; cada correcção tinha uma
    ou duas linhas) — valores que deviam entrar no transcript
    e não entravam, permitindo forjar provas de afirmações
    impossíveis. O contraponto em curso: a LayerZero Research
    verificou formalmente em Lean a expansão de bytecode do
    Jolt (60 das 67 instruções RISC-V, ~2,5 meses de trabalho)
    contra um modelo de referência derivado da especificação
    Sail — a verificação formal de zkVMs deixou de ser uma
    aspiração e passou a ser um programa em execução.
    **Actualização da ronda 69 — o RISC Zero 3.1.0 e o remendo
    como migração.** A 10 nov 2026 o RISC Zero publicou a
    versão 3.1.0 do seu zkVM para corrigir cinco falhas do
    sistema de prova, a mais crítica uma **substituição de
    alegação em recibos Groth16** (GHSA-g6qg-9j8p-7j87,
    Crítica): o verificador Groth16 aceitava um recibo cuja
    síntese de alegação tinha sido substituída pela síntese de
    outra alegação à escolha do atacante — quem produzisse um
    único recibo Groth16 válido podia ver aceite qualquer
    alegação, incluindo outro identificador de imagem, outro
    diário e outro código de saída, sob a mesma raiz de
    controlo. A causa foram duas decomposições de bits sem
    restrição de intervalo no caminho da prova até à síntese
    pública da alegação; a mesma versão corrigiu uma S-box do
    Poseidon254 que não era uma permutação (`x^8` → `x^7`),
    um traço que podia conter mais do que uma execução, uma
    verificação de intervalo de palavras do anfitrião e um
    enchimento de conhecimento zero. A correcção exigiu **um
    novo setup confiável (2026-10-20.1), uma nova chave de
    verificação e um novo verificador em cadeia (selector
    `0xe71e6620`)** — e os recibos gerados antes da 3.1.0 não
    verificam com a 3.1.0, nem vice-versa: não há solução
    alternativa, é preciso regenerar todos os recibos em que
    se confia. É o caso de Mai 2026 com a lição completa: a
    falha não estava na matemática da prova, estava na **cola
    entre a prova e a alegação** — a prova era válida, já não
    estava ligada à afirmação que devia provar — e o remendo
    foi uma migração, exactamente como o ponto 11 prevê para
    uma versão fixada do sistema de prova. O OpenVM v2.1.0
    (5 nov 2026) soma o outro lado da mesma lição: verificação
    STARK opcional com um **verificador Swirl certificado em
    Lean** e cinco avisos corrigidos, dois de severidade Alta.
    E o ataque quântico a reticulados de 30 nov não mudou os
    parâmetros do Lattice Jolt (Thaler, 2 dez 2026): os
    parâmetros, não o nome da família, carregam a segurança.
12. **A prova tem de ligar as épocas, não só fotografar cada
    uma.** A lição do Notus (2024, §13.2): snapshots mensais
    independentes — o modelo da Binance e da OKX — não detectam
    a subdeclaração temporária entre duas verificações de um
    utilizador. Para um banco com cadência diária, isto é uma
    exigência de desenho, não um detalhe: cada época tem de
    provar que a actualização foi só de acrescentar, que só
    trouxe transacções da época corrente, que nenhum passivo
    ficou negativo e que a soma foi actualizada de forma
    consistente com as transacções — e a verificação do auditor
    tem de ser barata o suficiente para correr em cada época
    (o Notus mostra que cabe num contrato inteligente: 750 mil
    gas por época). Do lado dos activos, a Pethoa/DPoA (2026)
    mostra o mesmo padrão: inicialização cara, actualizações
    incrementais leves. Uma especificação BankProof que exija
    apenas "uma prova por dia" sem exigir a ligação entre os
    dias está a especificar o ataque da janela de
    oportunidade.
13. **A usabilidade é um parâmetro de segurança, não de
    comunicação.** A lição da LPOR (2026, §13.2): a
    probabilidade de detectar um passivo omitido é
    `1 − (1 − p)^k`, onde `p` é a probabilidade de um
    utilizador verificar e `k` o número de omitidos — com a
    participação típica de uma PoR de Merkle (0,01%–0,1%), cem
    omissões em dez milhões de utilizadores são detectadas com
    1%–10% de probabilidade; com verificação legível (0,5%–5%),
    com 39%–99%. Isto liga directamente os pontos 5 e 9: o
    total público (ponto 5) e as assinaturas dos titulares ou a
    verificação por todos os clientes (ponto 9) só funcionam se
    alguém efectivamente verificar. A especificação tem de
    publicar um total legível por humanos e uma verificação que
    um cliente comum consiga fazer — e medir a participação,
    não apenas a correcção criptográfica.
14. **A curva é um parâmetro substituível, não uma
    constante — a BN254 caiu em 6 de dezembro de 2026.**
    A Ethereum Foundation declarou a BN254 insegura,
    inclusive contra atacantes clássicos (Drake & Sanso,
    2026): a curva por defeito dos zk-SNARKs no Ethereum —
    Tornado Cash, RAILGUN, Privacy Pools — e o corpo da
    medição Groth16 da Wavect citada no §13.3.7. A BN254 já
    estava estimada em ~78 bits (desenhada para ~128; EIP-2537
    atribuía-lhe ~80, contra mais de 120 da BLS12-381), e os
    avanços rumorados podem levá-la para perto dos 60 bits
    (Buterin, 2026). Consequência para o BankProof: nenhuma
    curva de emparelhamento pode ser fixada na especificação
    como definitiva — a prova deve indicar a curva, a versão
    e o nível de segurança demonstrável (ponto 6), e prever a
    troca de curva com as provas antigas re-verificáveis
    (ponto 4). As provas baseadas em hashes (STARK/FRI,
    ponto 1) não dependem de curva de emparelhamento e não
    são atingidas por este aviso — a escolha transparente
    passa a ser também uma mitigação de um risco datado. A
    BLS12-381, usada no Groth16 de referência do §13.3.1,
    partilha a família de ataque STNFS e está sob a mesma
    reavaliação (Botrel, 2026), pelo que também ela é um
    parâmetro, não uma constante.
    **Actualização da ronda 69 — a segunda semana do evento de
    dezembro.** O evento resolve-se agora em **três ameaças
    distintas**, e só uma delas é accionável para a escolha de
    um sistema de prova hoje. (a) O ataque quântico a
    reticulados de 30 nov 2026 (quatro artigos da Anthropic):
    quase-polinomial, mas "galáctico" na avaliação do grupo de
    21 criptógrafos que o reviu — teoricamente real, muito
    impraticável nos parâmetros do ML-KEM e do ML-DSA — e a
    OpenAI e a Anthropic afirmam que os seus achados não
    afectam as normas pós-quânticas do NIST; os parâmetros do
    Lattice Jolt não mudaram. (b) A fraqueza clássica não
    divulgada em criptografia de curvas elípticas: a Anthropic
    identificou-a em outubro, a OpenAI reproduziu-a em
    novembro, e **nenhuma das duas empresas nomeou
    publicamente as curvas afectadas** (declaração conjunta de
    5 dez 2026; New York Times, 7 dez). O que existe de
    nomeação são duas leituras com ressalvas: Justin Drake
    (X, 2–3 dez) nomeia a **secp256k1** — "can no longer be
    considered unconditionally safe" — com os números
    explicitamente "speculative best guesses" (um ataque
    2^{n/3} degradaria a segurança para ~85 bits); e o aviso
    da NSA de 2 dez assinala as curvas elípticas "other than
    P-384 or P-521", o que cobre todas as curvas de 256 bits
    (leitura de Valsorda). Nenhum método de ataque, custo ou
    artigo foi publicado; nenhum laboratório ou agência
    confirmou o ataque. (c) A BN254, já registada acima. A
    resposta institucional veio a 8 dez no blogue da EF
    ("PQAI #2: Cryptographic War Mode", lido directamente):
    **modo de guerra até o Ethereum ser pós-quântico na
    mainnet**, PQAI como prioridade máxima de toda a fundação,
    Hegotá com lançamento na mainnet previsto para o 1.º
    trimestre de 2027 (segurança PQAI completa em protocolo na
    camada de execução), parâmetros do leanSPHINCS e do
    leanXMSS a congelar "nos próximos dias", e três devnets já
    a correr (hegota-devnet-0, Daisugi — as primeiras
    transacções de utilizador à prova quântica, EIP-8288 sobre
    EIP-8141 — e pq-devnet-1, camada de consenso por XMSS
    baseado em hashes). A pq-devnet-2 arrancou no mesmo dia
    com 65.536 validadores em 182 nós sobre leanXMSS desde o
    génesis — meia hora inicial difícil (80 de 160 slots
    saltados, participação de 16%) e estável a 98% cerca de
    duas horas depois. Buterin propôs a 8 dez acelerar a
    EIP-8288 e o leanPCS para junho de 2027 ("today there's no
    good option for doing $100m-scale things privately") e a
    BLS12-381 — a curva das assinaturas dos validadores — "is
    no longer comfortably safe". Consequência para o BankProof:
    a lista de curvas sob reavaliação cresceu de uma (BN254)
    para três (BN254, BLS12-381, secp256k1 — esta última com
    ressalvas), e a resposta certa continua a ser a mesma do
    ponto 14: nenhuma curva fixada como definitiva, versão e
    nível demonstrável registados, troca de curva prevista com
    as provas antigas re-verificáveis — e as provas baseadas
    em hashes continuam fora do alcance do aviso. Fica em
    aberto se o aviso à BN254 afecta um PCS baseado em hashes
    (WHIR) sobre o corpo da BN254: o único sistema da tabela
    CSP que combina conhecimento zero, segurança pós-quântica
    e 128 bits (ProveKit) corre sobre esse corpo, e o aviso
    diz respeito a logaritmos discretos de emparelhamento, não
    a PCS baseados em hashes (ver §13.3.7).

## Bibliografia — adições, ronda de pesquisa 11 (7 dez 2026)

1. Maxwell, G. (2013). Árvore de soma de Merkle para prova de
   passivos (proposta original; ver também Dagher et al. 2015,
   §2.2, e `docs/09 §9.5`).
2. Dagher, G. G., Bünz, B., Bonneau, J., Clark, J. & Boneh, D.
   (2015). "Provisions: Privacy-preserving Proofs of Solvency for
   Bitcoin Exchanges". *Proceedings of the 22nd ACM SIGSAC
   Conference on Computer and Communications Security (CCS '15)*,
   doi:10.1145/2810103.2813674. Versão completa no IACR ePrint.
3. Groth, J. (2016). "On the Size of Pairing-based Non-interactive
   Arguments of Knowledge". *EUROCRYPT 2016*, IACR ePrint
   2016/260.
4. Ben-Sasson, E., Bentov, I., Horesh, Y. & Riabzev, M. (2018).
   "Scalable, transparent, and post-quantum secure computational
   integrity". IACR ePrint 2018/046.
5. Ben-Sasson, E., Bentov, I., Horesh, Y. & Riabzev, M. (2018).
   "Fast Reed-Solomon Interactive Oracle Proofs of Proximity".
   *ICALP 2018*.
6. Bünz, B., Bootle, J., Boneh, D., Poelstra, A., Wuille, P. &
   Maxwell, G. (2018). "Bulletproofs: Short Proofs for
   Confidential Transactions and More". *IEEE Symposium on
   Security and Privacy 2018*.
7. Gabizon, A., Williamson, Z. J. & Ciobotaru, O. (2019). "Plonk:
   Permutations over Lagrange-bases for Oecumenical Noninteractive
   arguments of Knowledge". IACR ePrint 2019/953.
8. Bowe, S., Grigg, J. & Hopwood, D. (2019). "Halo: Recursive
   Proof Composition without a Trusted Setup". IACR ePrint
   2019/1021.
9. Buterin, V. (2022). "Having a safe CEX: proof of solvency and
   beyond", 19 nov 2022 (blogue; já citado em `docs/09 §9.5`).
10. Chu, S., La Duca, S. & Gomes, B. (2022). "SNARKed Merkle Sum
    Tree: A Practical Proof-of-Solvency Protocol based on Vitalik's
    Proposal". *Ethereum Research* (ethresear.ch), 12 dez 2022
    (data confirmada na ronda 39; ver §13.2).
11. Kothapalli, A., Setty, S. & Tzialla, I. (2022). "Nova:
    Recursive Zero-Knowledge Arguments from Folding Schemes".
    *CRYPTO 2022*.
12. Bateni, H. & Kambakhsh, K. (2023). "Private Proof of Solvency".
    arXiv:2310.13900 (Nobitex Labs).
13. Diamond, B. E. & Posen, J. (2023). "Succinct Arguments over
    Towers of Binary Fields". IACR ePrint 2023/1784; publicado no
    *EUROCRYPT 2025*, LNCS 15604, pp. 93–122.
14. Arun, A., Setty, S. & Thaler, J. (2024). "Jolt: SNARKs for
    Virtual Machines via Lookups". *EUROCRYPT 2024*, LNCS 14656,
    pp. 3–33 (ePrint 2023/1217). Companion: Setty, S., Thaler, J.
    & Wahby, R. S. (2024). "Unlocking the lookup singularity with
    Lasso". *EUROCRYPT 2024* (ePrint 2023/1216).
15. Haböck, U., Levit, D. & Papini, S. (2024). "Circle STARKs".
    IACR ePrint 2024/278.
16. Polygon Zero / Polygon Labs (2024). "Open Source Polygon
    Plonky3 Is Once Again the Fastest ZK Proving System",
    polygon.technology, 12 dez 2024 (benchmark do fornecedor).
17. Succinct Labs (2024–2026). SP1 — zkVM de uso geral,
    open-source, RISC-V (documentação do projecto). **Actualização
    da ronda 39:** desde a V6 (SP1 Hypercube, mainnet 19 fev 2026)
    o SP1 assenta em polinómios multilineares com Jagged PCS; a
    descrição "sobre Plonky3" da ronda 11 está desactualizada.
18. Skatharoudis, C. (2026). "The Small-Field Turn in Succinct
    Proofs: A Systematization of Finite-Field Choice in Modern
    SNARKs and STARKs". IACR ePrint 2026/1371.
19. Skatharoudis, C. (2026). "SoK: Hash-Based Polynomial
    Commitments and Low-Degree Tests: From FRI to Basefold, STIR,
    and WHIR". IACR ePrint 2026/1367. Autor e número confirmados
    e texto lido directamente na ronda 39 (a ressalva da ronda 11
    cai).

## Bibliografia — adições, ronda de pesquisa 39 (8 dez 2026)

20. Hu, K., Zhang, Z. & Guo, K. (2018). "Breaking the Binding:
    Attacks on the Merkle Approach to Prove Liabilities and its
    Applications". IACR ePrint 2018/1139; *Computers & Security*
    87 (2019), doi:10.1016/j.cose.2019.101585.
21. Chalkias, K., Chatzigiannis, P. & Ji, Y. (2022). "Broken
    Proofs of Solvency in Blockchain Custodial Wallets and
    Exchanges". IACR ePrint 2022/043; *Financial Cryptography
    2022 Workshops*, LNCS, Springer 2023,
    doi:10.1007/978-3-031-32415-4_9, pp. 106–117. Trabalhos
    aparentados citados via este artigo: Chalkias et al. (2019),
    "Practical privacy preserving proofs of solvency" (ZKProof);
    Chalkias et al. (2020), "Distributed auditing proofs of
    liabilities", ePrint 2020/468; Ji & Chalkias (2021),
    "Generalized proof of liabilities", *ACM CCS 2021*.
22. Arnon, G., Chiesa, A., Fenzi, G. & Yogev, E. (2024). "WHIR:
    Reed–Solomon Proximity Testing with Super-Fast Verification".
    IACR ePrint 2024/1586, 21 nov 2024; *EUROCRYPT 2025*.
23. Yang, Y., Cheng, Y., Tang, H., Yang, G., Zhang, B. & Ren, K.
    (2026). "SoK: Understanding zkVM: From Research to Practice".
    IACR ePrint 2026/525; *AsiaCCS 2026*.
24. Succinct Labs (2026). SP1 Hypercube — anúncio de mainnet,
    19 fev 2026 (via cobertura secundária: zkMesh, Celo Forum
    26 mai 2026, documentação SP1 V6). Números de desempenho
    citados como alegação do fornecedor.
25. Ledger N3XT Research Competition (2026). "Accumulation vs
    Recursion in zkVM Proof Aggregation" (investigação de
    estudante; caso de estudo OpenVM/WARP), ledger.com.
26. Thirdweb (2026). "ZK Proof Gas Costs: 2026 Developer
    Benchmarks Guide", blog.thirdweb.com, mar 2026 (comparação
    padronizada de um fornecedor; circuito SHA-256, ~22 000
    restrições, AMD EPYC 7763).

## Bibliografia — adições, ronda de pesquisa 49 (8 dez 2026)

27. Falzon, F., Elkhiyaoui, K., Manevich, Y. & De Caro, A.
    (2023). "Short Privacy-Preserving Proofs of Liabilities".
    *Proceedings of the 2023 ACM SIGSAC Conference on Computer
    and Communications Security (CCS 2023)*, pp. 1791–1804,
    doi:10.1145/3576915.3616645.
28. Xin, J., Haghighi, A., Tian, X. & Papadopoulos, D. (2024).
    "Notus: Dynamic Proofs of Liabilities from Zero-knowledge
    RSA Accumulators". *Proceedings of the 33rd USENIX Security
    Symposium*, 14–16 ago 2024, Filadélfia. Verificado via o
    registo do USENIX e via Mohamed & Karame (2026); artigo
    completo não lido directamente nesta ronda.
29. Mohamed, M. & Karame, G. (2026). "Mitigating Collusion in
    Proofs of Liabilities". *Proceedings of the ACM Asia
    Conference on Computer and Communications Security
    (AsiaCCS 2026)*, pp. 1598–1614,
    doi:10.1145/3779208.3805974; arXiv:2603.12990 (mar 2026).
    Ruhr University Bochum.
30. Rand Protocol (2026). "A proof of liabilities".
    Documentação do Rand Protocol, randprotocol.org/docs/
    proof-of-liabilities/ — lida directamente; verificada
    contra o nó completo (commit `48dc04b`, cadeia 18) em
    30 set 2026.
31. Privacy & Scaling Explorations / EthProofs (2026).
    "Benchmarks Report — Q1'26". HackMD
    (@clientsideproving/report-q1); dados em
    ethproofs.org/csp-benchmarks; código em
    github.com/privacy-ethereum/csp-benchmarks. 15 sistemas,
    hardware fixo AWS mac2.metal (Apple M1, 8 núcleos, 16 GB).
32. Wavect GmbH (2026). "Zero-Knowledge Proofs in 2026:
    Production-Ready?". wavect.io/blog/
    zero-knowledge-proofs-production-2026/ — publicado 5 jul
    2026, com verificação de versões de 5 dez 2026 (fonte
    secundária: blogue de engenharia; versões conferidas contra
    os repositórios). A especificação de prova em tempo real da
    Ethereum Foundation (jul 2025) e os números do rastreador
    ethproofs são citados via este artigo.
33. zkFuzz (2026), arXiv:2504.11961 — 85 bugs, 59 zero-days,
    39 confirmados, em 452 circuitos públicos. Citado via
    Wavect (2026); artigo não lido directamente nesta ronda.
    **Correcção da ronda 59 (artigo lido directamente, v3):**
    a v3 é de 23 mai 2026 e o artigo foi **aceite no IEEE
    Symposium on Security and Privacy 2026**; os números são
    85 bugs, 59 zero-days, **39 confirmados e 14 corrigidos**,
    e o enquadramento da avaliação é **85 de 88
    vulnerabilidades detectadas** (90% dos bugs em 100 segundos,
    segundo as lâminas do autor). A introdução acrescenta dois
    exemplos concretos: um bug de sub-restrição no zkSync que
    permitia extrair 1,9 mil milhões de dólares ao preço da
    divulgação, e um bug de sobre-restrição na RISC Zero que
    rejeitava silenciosamente traços de execução válidos; e
    regista que as categorias que o trabalho anterior ignorava
    (sobre-restrição e terminação anormal) representam quase
    50% dos bugs reais. Código em github.com/Koukyosyumei/zkFuzz.

## Bibliografia — adições, ronda de pesquisa 59 (9 dez 2026)

34. Xin, J., Haghighi, A., Tian, X. & Papadopoulos, D.
    (2024). "Notus: Dynamic Proofs of Liabilities from
    Zero-knowledge RSA Accumulators". *Proceedings of the 33rd
    USENIX Security Symposium*, 14–16 ago 2024, Filadélfia;
    versão alargada no IACR ePrint 2024/395. Artigo completo
    lido directamente nesta ronda (USENIX,
    sec24fall-prepub-690-xin.pdf); apêndice de artefacto lido
    (código em github.com/notus-project/rsa_accumulator,
    v0.1.0).
35. Kim, D., Upadhayaya, R., Bator, M. & Le, T. (2026).
    "LPOR: A Layered Proof of Reserves Framework for Usable and
    Publicly Auditable Solvency Verification". arXiv:2606.08211v1
    (jun 2026). Pré-impressão; artigo completo lido directamente
    nesta ronda.
36. Zhou, Y., Cai, D., Chen, Y., Zhang, L. & Kan, H. (2026).
    "Pethoa: Dynamic Proofs of Assets for Hidden Address Sets
    on Account-Based Blockchains". IACR ePrint 2026/2982,
    anunciado a 23 nov 2026. Citado via o resumo do ePrint e a
    notícia do IACR; artigo completo não lido directamente
    nesta ronda.
37. Zcash Improvement Proposals (2026). ZIP 257, "Deployment
    of the Orchard Temporary Vulnerability Mitigation and NU6.2
    Network Upgrade", estado Final, criado 9 jun 2026
    (zips.z.cash/zip-0257). Lido directamente; complementado
    pela Zcash Foundation, "Zebra 4.5.3 and 5.0.0: Emergency
    Soft Fork and NU6.2 Activation", 3 jun 2026 (zfnd.org), e
    pela análise da BlockSec, "Zcash Orchard Soundness Bug
    Analysis" (jun 2026) — ambas lidas via resultados de
    pesquisa, não directamente.
38. QED (2026). "Two bugs in Jolt" (qedaudit.io/blog/
    two-bugs-in-jolt/). Divulgação de um bug crítico de solidez
    no verificador (`TrustedAdvice<T>`) e de um bug de
    completude no rastreador (RV64 `REMW`), ambos corrigidos.
    Lido directamente; a data de Mai 2026 é a da síntese da
    Wavect (2026), pois a página da QED não mostra data.
39. Privacy & Scaling Explorations / EthProofs (2026).
    "Client-side proving benchmarks" — actualização com
    resultados de 2 nov 2026, lida ao vivo em
    ethproofs.org/csp-benchmarks a 9 dez 2026. 15 sistemas;
    Flock e ProveKit-Groth16 entram, Expander e Nexus saem;
    continua sem Plonky3 nem Stwo.
40. EthProofs / Ethereum Foundation (2026). "Race to
    mainnet-grade L1 zkEVMs" — rastreador de prova em tempo
    real, lido ao vivo em ethproofs.org a 9 dez 2026 (11:38
    UTC): 8 provadores avaliados, 3 elegíveis; 401 560 blocos,
    74,6% abaixo de 10 s, contra a meta de ≥70%. Ver também
    EthProofs (2025), "Ethproofs 2025 Review & 2026 Roadmap",
    HackMD, 6 dez 2025.
41. Zapp.ing (2026). "Spend-proof survey · hash-only
    zero-knowledge provers for Zapping", 8 dez 2026
    (zapp.ing/survey/). Fonte secundária: levantamento que leu
    os repositórios directamente — Stwo sem circuito SHA-256 e
    sem conhecimento zero na biblioteca central; Plonky3 com
    circuito SHA-256 mas sem exemplo combinado publicado.
    Citado via resultados de pesquisa.
42. Starknet (2025). "Benchmarks Report", livro S-two
    (docs.starknet.io/learn/S-two-book/benchmarks): medições
    de CPU de jul 2025 (commit `f27856e`) com jolt, sp1,
    openvm, r0, stone e stwo. Citado via resultados de
    pesquisa.
43. OtterSec / HexaLabs (2026). Falhas de ligação Fiat–Shamir
    em seis zkVMs (set 2025–mar 2026); Jolt reportado em set
    2025, corrigido a 3 out 2025 (PR #981). Citado via a
    taxonomia de rya-sge.github.io (jun 2026) e o HexaLabs
    (14 abr 2026) — fontes secundárias, não lidas directamente
    nesta ronda. Ver também LayerZero Research (2026),
    verificação formal em Lean da expansão de bytecode do
    Jolt (60 de 67 instruções), citada via CryptoBriefing
    (fonte secundária).

## Bibliografia — adições, ronda de pesquisa 67 (9 dez 2026)

44. Drake, J. & Sanso, A. (2026). "A security warning about
    the BN254 curve", Ethereum Foundation Blog, 6 dez 2026
    (blog.ethereum.org/2026/12/06/bn254-security-warning).
    Aviso primário: a BN254 "should now be treated as
    insecure, including against classical, non-quantum
    attackers"; utilizadores do Tornado Cash devem retirar os
    fundos ao longo das próximas semanas; RAILGUN e Privacy
    Pools remetidos para as suas próprias orientações;
    rollups, pontes e aplicações com provas BN254 devem
    reexaminar a defesa em profundidade; a L1 do Ethereum e
    as carteiras comuns não são afectadas. Lido directamente
    nesta ronda (resumo do blogue e confirmação via The
    Block, 06/12/2026).
45. Buterin, V. (2026). Publicação na rede X, 6 dez 2026,
    sobre o aviso da BN254 (citado via Cointelegraph,
    CoinCentral e seedcrypt): o aviso não se baseia num
    ataque novo; a BN254 já estaria nos ~78 bits de segurança
    efectiva (desenhada para ~128) e os avanços rumorados
    poderiam levá-la para perto dos 60 bits. Citado via
    fontes secundárias, não lido directamente nesta ronda.
46. Gabizon, A., Williamson, Z. J. & Ciobotaru, O. (2019).
    EIP-2537, "Precompile for BLS12-381 curve operations",
    fev 2020 (co-autoria de Antonio Sanso): atribui ~80 bits
    de segurança à BN254, contra mais de 120 bits à
    BLS12-381. Citado via ethnews (06/12/2026).
47. Botrel, G. (2026). "Twisted Towers: Fully Costed Special
    Tower NFS Attacks on BLS12-381 and BN254". Análise de
    custo completa do ataque STNFS às duas curvas. Citado via
    The CyberSec Guru (dez 2026); artigo não lido
    directamente nesta ronda.
48. The Block (2026). "Ethereum Foundation says widely used
    cryptography is weak, urges Tornado Cash users to withdraw
    funds", 6 dez 2026: as quatro pools de ETH do Tornado Cash
    detinham cerca de 306.483 ETH (~US$ 444 milhões) no
    domingo do aviso; a fundação aponta meados de 2028 como
    objectivo de resistência quântica e a ataques descobertos
    por IA. Lido via resultados de pesquisa.

## Bibliografia — adições, ronda de pesquisa 69 (9 dez 2026)

49. Ethereum Foundation (2026). "PQAI #2: Cryptographic War
    Mode", EF Blog, 8 dez 2026 (blog.ethereum.org/2026/12/08/
    pqai-2). Modo de guerra até o Ethereum ser pós-quântico na
    mainnet; Hegotá com lançamento na mainnet previsto para o
    1.º trimestre de 2027 (segurança PQAI completa em protocolo
    na camada de execução); parâmetros do leanSPHINCS e do
    leanXMSS a congelar nos próximos dias; devnets hegota-
    devnet-0, Daisugi e pq-devnet-1. Lido directamente nesta
    ronda.
50. EthProofs (2026). Rastreador de prova em tempo real —
    segunda leitura ao vivo de 9 dez 2026 (21:06 UTC):
    8 provadores avaliados, 3 elegíveis; 401.488 blocos, 75,3%
    abaixo de 10 s (meta ≥70% cumprida); total de provas
    308.523, elegíveis 302.259 (98%); elegibilidade semanal
    inalterada.
51. EthProofs (2026). Benchmarks de prova do lado do cliente —
    releitura ao vivo de 9 dez 2026 (21:06 UTC): resultados de
    2 nov 2026 inalterados; coluna de auditoria (só o Plonky2
    auditado; Circom e RISC Zero parcialmente; os outros doze
    não auditados); manutenção (Plonky2 e Cairo-M não
    mantidos); campo/curva BN254 para o ProveKit, o
    ProveKit-Groth16, o Jolt, a Ligetron, o Barretenberg e o
    Circom.
52. RISC Zero (2026). Notas de lançamento do risc0-zkvm v3.1.0,
    10 nov 2026 23:26 UTC: cinco falhas do sistema de prova; a
    mais crítica, a substituição de alegação em recibos Groth16
    (GHSA-g6qg-9j8p-7j87, Crítica); S-box do Poseidon254 `x^8`
    → `x^7`; novo setup confiável 2026-10-20.1 e nova chave de
    verificação; novo verificador em cadeia (selector
    `0xe71e6620`); recibos anteriores não verificam com a
    3.1.0. Lidas via o espelho newreleases.io do lançamento no
    GitHub (espelho secundário de um texto primário).
53. OpenVM v2.1.0 (2026). Verificador STARK certificado em Lean
    (Swirl); cinco avisos corrigidos, dois de severidade Alta
    (5 nov 2026). Citado via o arquivo ZK Tech do B3Pay Blog
    (fonte secundária).
54. Drake, J. (2026). Publicações na rede X, 2–3 dez 2026:
    ataque clássico melhorado ao logaritmo discreto de curvas
    elípticas encontrado por superinteligência matemática; a
    secp256k1 "can no longer be considered unconditionally
    safe"; números "speculative best guesses" (2^{n/3} →
    ~85 bits); titulares com menos de US$ 10 milhões sem acção
    por agora; custodiantes com migração em 8–12 semanas.
    Citado via knowingbitcoin.com, crypto.news e The Block /
    TradingView (fontes secundárias).
55. NSA / CISA (2026). Declaração conjunta e aviso da NSA,
    2 dez 2026: "immediately accelerate" a transição
    pós-quântica; descobertas que afectam "the security of some
    cryptography currently in use", sem "immediate and
    widespread threat"; aviso assinala curvas elípticas "other
    than P-384 or P-521". Citado via o blogue da Kaspersky
    (7 dez 2026), knowingbitcoin.com e Medium (fontes
    secundárias). Leitura de Valsorda (via Kaspersky): curvas
    de 256 bits "likely broken or significantly weaker than
    thought".
56. OpenAI & Anthropic (2026). Declaração conjunta, 5 dez 2026:
    as fraquezas "are in the underlying mathematics and have
    always existed", sem nomear os algoritmos; "do not affect
    NIST's post-quantum standards and they aren't an immediate
    threat to the public"; migrações próprias antecipadas para
    o primeiro semestre de 2027. Citado via crypto.news e
    knowingbitcoin.com (fontes secundárias).
57. The New York Times (2026), 7 dez 2026: a Anthropic
    identificou a fraqueza em outubro, a OpenAI reproduziu-a em
    novembro; "serious mathematical attack" contra a
    criptografia de curvas elípticas, extensão por esclarecer;
    curvas específicas não nomeadas. Citado via crypto.news
    (fonte secundária).
58. Buterin, V. (2026). Publicação na rede X, 8 dez 2026:
    acelerar a EIP-8288 e o leanPCS para junho de 2027; "today
    there's no good option for doing $100m-scale things
    privately"; a BLS12-381 "is no longer comfortably safe".
    Citado via meta-force.space, analyticsinsight.net e
    particle.news (fontes secundárias).
59. pq-devnet-2 (2026). Lançamento a 8 dez 2026, 18:30 hora de
    Pequim: 65.536 validadores em 182 nós, leanXMSS desde o
    génesis, oito clientes de consenso; 80 de 160 slots
    saltados e participação de 16% na primeira meia hora,
    estável a 98% cerca de duas horas depois. Citado via
    elebank, particle.news e xshorts.news (fontes secundárias).
60. Anthropic (2026). Quatro artigos sobre reticulados,
    30 nov 2026: algoritmo quântico quase-polinomial para
    certos problemas de reticulados; avaliação do Cryptography
    Incident Review Group ("galactic" — sem ameaça prática nos
    parâmetros do ML-KEM e do ML-DSA). Citado via o blogue da
    Kaspersky e Medium (fontes secundárias). Thaler, J. (2026):
    os parâmetros do Lattice Jolt não mudam com o ataque
    (via B3Pay Blog, 2 dez 2026, fonte secundária).
61. Kim, Upadhayaya, Bator & Le (2026). LPOR, arXiv:2606.08211:
    aceite no IEEE ICBC 2026 (Proc. 2026 IEEE International
    Conference on Blockchain and Cryptocurrency (ICBC),
    Brisbane, Austrália, 2026); continua só a v1 (submetida a
    6 jun 2026). Verificado via a página do arXiv (resultado
    de pesquisa).
