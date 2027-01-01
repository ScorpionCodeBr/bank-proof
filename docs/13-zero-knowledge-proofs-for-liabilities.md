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
local de publicação à LPOR (IEEE ICBC 2026). Actualizado na ronda
79 (10 dez 2026), oitava volta do tópico #10: publica-se a
especificação leanSPHINCS (9 dez 2026, repositório
ethereum/lean-sphincs — esquema de assinaturas baseado em hashes,
formalizado em Lean 4, com os números primários registados e a
inversão da imprensa secundária corrigida), a Anthropic bloqueia a
criptanálise assistida por IA nos seus modelos (9 dez 2026), o
prazo do Chrome para as chaves de AC em ECDSA P-256 fica datado
(15 mar 2027), o aviso da NSA ganha número (PP-26-4956) e o
calendário CNSA 2.0, e o rastreador ethproofs é relido ao vivo de
manhã (75,7% abaixo de 10 s; tabela CSP inalterada pela terceira
leitura seguida). Actualizado na ronda 89 (10 dez 2026), nona volta
do tópico #10: a ACDC #193 (10 dez) corta quatro EIPs da Hegotá e
discute o pq-orbit (o caminho mais rápido para o consenso
pós-quântico, Q1 2027); o repositório leanSPHINCS mexe-se (nova
commit, gas de execução revisto para ≤ 82 988); a PQ-EL Breakout #1
(8 dez) salta a Bogota DevNet 3 e escolhe o SETSELFDELEGATE; a
EIP-8141 passa a referir a leanSPHINCS (PR #12826) e nasce a
EIP-8291 (privacy pool pós-quântica); o rastreador ethproofs é
relido ao vivo à tarde (75,7% abaixo de 10 s; tabela CSP inalterada
pela quarta leitura seguida); o PDF da Pethoa continua bloqueado
(Turnstile em três sessões/rotas nesta ronda; leitura directa do
PDF devolveu 403; a página do artigo entrou em cooldown no
iacr.org até às 17:01 UTC, por isso a verificação de uma
discrepância no registo da Pethoa fica para a próxima ronda).
Actualizado na ronda 90 (10 dez 2026), décima volta do
tópico #1 (SGS) com verificação suplementar do tópico #10: a
discrepância da Pethoa fica **resolvida** — a página do ePrint
foi lida directamente após o fim do cooldown e confirma o
registo da ronda 79 (autores, datas e resumo DPoA), refutando
a afirmação divergente da ronda 89; o PDF continua por ler
(bloqueado), mas o resumo verificado basta para fechar o item.
Actualizado na ronda 99 (11 dez 2026, 02:37 UTC), décima volta do
tópico #10: a especificação da hegota-devnet-0 é lida directamente
(alvo: sexta-feira 11 dez; ainda por lançar às 02:37 UTC; a
ratificação do âmbito EL fica para a ACDE #251, 17 dez, e não para
a ACDE de 10 dez, como a ronda 89 deixava em aberto); o repositório
leanSPHINCS mexe-se de novo (gas de execução revisto para
≤ 82 952) e ganha uma primeira implementação independente em Rust
(`leansphincs` 0.1.0, Symbolic Software, 10 dez); a figura dos
7 740 bytes fica esclarecida — é a versão do rascunho da EIP-8141,
não a especificação nova — o que corrige o enquadramento de
"inversão" das rondas 79/89; Buterin propõe (X, 10 dez) passar as
duas camadas para SHA3-384 em 2027–2028, com ramos de Merkle de
48 bytes; o rastreador ethproofs é relido ao vivo (75,7% abaixo de
10 s; tabela CSP inalterada pela quinta leitura seguida); e um
artigo novo (Tan et al., arXiv 2611.04701) mede o risco de
miscompilação nos zkVMs SP1 e Jolt.
Actualizado na ronda 109 (11 dez 2026, 12:37 UTC), décima
primeira volta do tópico #10: a Banca d'Italia publica (9 dez)
o Estudo n.º 98 da série "Mercati, infrastrutture, sistemi di
pagamento" — modelo de transferências interbancárias
confidenciais com provas ZK e divulgação selectiva ao
supervisor, com protótipo Groth16/BN254 medido (Tiberi,
Marcelli & Lasorella, arXiv 2608.28529); a hegota-devnet-0
avança na checklist (EELS#4161 e EELS#4084 fundidos, imagens de
sete clientes EL e quatro CL publicadas) mas o lançamento
continua por confirmar às 12:37 UTC, com o test release EELS e
a Hive pendentes; as notas da ACDC #193 (EIPsInsight, 11 dez)
confirmam SFI/DFI, a EIP-8483 como headliner, o PQ-DC fora do
caminho próximo e a escolha PQ-Gasper vs PQ Orbit em paralelo;
o repositório leanSPHINCS mexe-se outra vez (116 commits, novo
directório `audit/`, gas inalterado) e nasce um desafio C/Plutus
para verificar leanSPHINCS (improve.blue #76, 11 dez), adiado
por decisão expressa até ao fim da auditoria; o rastreador
ethproofs é relido ao vivo (75,7% abaixo de 10 s; tabela CSP
inalterada pela sexta leitura seguida). Actualizado na ronda
119 (11 dez 2026, 22:37 UTC), décima segunda volta do tópico
#10: a checklist da hegota-devnet-0 fecha quase toda — EIP-8141
congelada em `2a8d5a46` (PR-12912 fundido a 11 dez, leanSPHINCS
presa ao commit e03316d, verificador P256 removido), EELS#4167 e
EELS#4175 fundidos, test release `tests-hegota-devnet@v0.1.0`
publicado a 11 dez e cinco CL a passar — mas a página continua
sem registar o lançamento às 22:37 UTC, com sys-asm#60 aberto e
a corrida Hive v0.1.0 pendente; o directório `audit/` da
leanSPHINCS é lido (um único ficheiro, `audit-scope.md`, com
nove perguntas e uma exclusão expressa: adversários multi-chave
e quânticos ficam para módulos separados) e o repositório mexe-se
(commit e9adf0e, 123 commits); o rastreador ethproofs é relido
ao vivo (75,7% abaixo de 10 s; tabela CSP inalterada pela sétima
leitura seguida). Actualizado na ronda 129 (12 dez 2026,
07:37 UTC), décima terceira volta do tópico #10: a
hegota-devnet-0 continua sem registo primário de lançamento
na manhã seguinte ao dia-alvo (checklist inalterada:
sys-asm#60 aberto, corrida Hive v0.1.0 pendente, cinco CL a
passar); menos de duas horas depois de a EIP-8141 ficar
presa à leanSPHINCS de hashes de 18 bytes, o PR #90 do
repositório (kevaundray, 11 dez 21:01 UTC) propõe hashes de
20 bytes — 159 bits, assinatura de 6 732 B, limites de
assinatura muito mais apertados — e continua por fundir,
com a main ainda nos 18 bytes (commit ed97c8c, 124
commits); o rastreador ethproofs é relido ao vivo (75,8%
abaixo de 10 s; tabela CSP inalterada pela oitava leitura
seguida). Actualizado na ronda 139 (12 dez 2026, 17:37 UTC),
décima quarta volta do tópico #10, que **fecha a décima
quarta volta da fila**: o PR #90 continua por fundir mas a
discussão mexeu-se a 12 dez (contraproposta de tag
`leanSPHINCS:160-v1`; tabela de asn-d6 com limites de vida
útil a bits de segurança reduzidos) e a main avançou para
127 commits sem mudar parâmetros; a GenLayer Foundation
prometeu (11 dez) 1 000 000 GEN ao ethpq.org (1 179
resultados fundidos de 202 contribuidores a 10 dez); regista-se
o exemplo de produção da Bitso (certificado mensal zk-SNARK
via Proven, só BTC/ETH, árvore de Merkle de passivos —
descrição da empresa, sem afirmação de solvência aqui); a
hegota-devnet-0 continua sem registo primário de lançamento
(5.ª leitura) e a tabela CSP está inalterada pela nona leitura.
Actualizado na ronda 149 (13 dez 2026, 03:37 UTC), décima
quinta volta do tópico #10, que **fecha a décima quinta volta
da fila**: nasce a proposta E-SHRINCS (12 dez 2026, tópico
30740 no Ethereum Magicians — chave-raiz leanSPHINCS sem estado
mais uma chave efémera WOTS+C rotativa por cadeia, payload de
autenticação de 606 B no L1 contra 7 812 B da leanSPHINCS pura,
com patches de prova de conceito para go-ethereum, Rabby e
Viem); as notas da PQ-CL Breakout #9 (11 dez) fixam o
congelamento da API do contrato de registo para terça-feira,
devnets 5 (Gasper) e 6 (Orbit) para a semana seguinte e a
decisão do caminho de consenso apontada à ACDC de 22 dez; o
PR #90 da leanSPHINCS continua por fundir e a hegota-devnet-0
continua sem registo primário de lançamento (6.ª leitura).
Actualizado na ronda 159 (13 dez 2026, 09:14 UTC), décima
sexta volta do tópico #10, que **fecha a décima sexta volta
da fila**: uma análise independente nova (Alphaday, sobre a
entrevista de Ferrante ao Bankless de 7 dez) disseca a
alegação de que a prova ZK diária da Backpack permite a
qualquer pessoa provar a sua solvência — a criptografia
prova o lado dos passivos (soma e não-negatividade, sem
garantia de inclusão de todos os utilizadores), enquanto o
lado dos activos é a soma que a própria empresa faz das
carteiras listadas, com o token próprio BP a 32,56% das
reservas declaradas; a prova de 13 dez 00:20 UTC foi
verificada directamente no servidor da OtterSec (válida,
total de passivos US$ 384 228 928,87). E a ERC-8553
(chaves Winternitz encadeadas, actualização de 12 dez)
fixa duas regras de rotação — sem recurso ao antecessor
quando a resolução não está em vigor, e ausência de anúncio
não é permissão para continuar a assinar — contrastando o
seu modelo de recuperação com o do E-SHRINCS. A
hegota-devnet-0 continua sem registo primário de lançamento
(7.ª leitura). Actualizado na ronda 169 (13 dez 2026,
14:14 UTC), décima sétima volta do tópico #10, que **fecha
a décima sétima volta da fila**: fonte independente nova
(Pigfox, 12 dez 2026) formula a prova de solvência como
controlo estreito de engenharia — modelo contabilístico e
fronteira de entidade antes da criptografia, balanço por
categorias com provas por categoria, folha de passivos com
separação de domínio e unidades menores, controlo de
activos distinto de conhecimento de endereços, e passagem
de atestações pontuais a garantia contínua com séries
históricas; ZK melhora privacidade e compressão, não
corrige contabilidade fraca. Hegota-devnet-0 relida
directamente: sem registo primário de lançamento (8.ª
leitura). Actualizado na ronda 179 (13 dez 2026,
19:15 UTC), décima oitava volta do tópico #10, que **fecha a
décima oitava volta da fila**: dois avaliadores independentes
divergem sobre a mesma prova diária (um aprova-a como
critério de segurança; outro, revisto em 12 dez, regista
ausência de publicação padrão de prova de reservas), e o
fundo de seguro/backstop por trás dela é de tamanho não
divulgado e não auditado, com socialização de perdas em
out/2025 segundo a fonte nova; entra também a ZKSL
(Oliveira, nov/2025, Zenodo), zkTLS+zkVM para crédito a
PME brasileiras, cuja prova autentica a origem dos dados,
não a sua completude nem verdade. Hegota-devnet-0 relida:
sem registo primário de lançamento (9.ª leitura).
Actualizado na ronda 189 (13 dez 2026), décima nona volta
do tópico #10, que **fecha a décima nona volta da fila**:
a fonte primária citada na ronda 179 (Tekedia, 14 out
2025) foi lida directamente e confirma os números, mas
descreve liquidação da própria equidade negativa, não
socialização entre utilizadores — e uma segunda fonte
(Phemex, 21 out 2025) regista a investigação da empresa
a negar perdas socializadas e a anunciar compensação;
o TLSNotary (17 jun 2026) fixa que zkTLS é protocolo de
verificador designado: a prova só convence a testemunha,
e a portabilidade vem da atestação assinada de um
notário em quem se confia; e a regra final do OCC
(Bulletin 2026-50, 21 out 2026, eficaz 18 jan 2027)
mostra a regulação de stablecoins a exigir reservas,
relatórios e auditorias sem nomear tecnologia ZK — a
prova ZK fica camada entre atestações, não substituta.
Hegota-devnet-0 relida: sem registo primário de
lançamento (10.ª leitura).
Nenhum dado real de banco, nenhuma afirmação sobre a solvência
de um banco nomeado.*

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
  Yangrui Zhou, Dongliang Cai, Yuxuan Chen (Universidade de
  Fudan), Liang Zhang (Universidade de Ciência e Tecnologia de
  Hong Kong) e Haibin Kan (Universidade de Fudan). Pré-impressão;
  recebido a 22 nov 2026, aprovado a 23 nov 2026; licença CC BY;
  categoria Applications. O lado dos activos do problema dinâmico: o **DPoA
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
  num CPU de 14 núcleos**. **Actualização da ronda 79:** o
  resumo foi lido directamente na página do ePrint
  (10 dez 2026, via navegador) e os dados acima — autores,
  afiliações, datas de recepção/aprovação, licença, categoria
  e palavras-chave (Proof of Assets, Zero knowledge proof,
  Blockchain) — ficam agora verificados contra a fonte
  primária, não só contra a notícia do IACR. O PDF continua
  bloqueado pelo Cloudflare Turnstile (várias tentativas em
  dois navegadores nesta ronda, com reinício do desafio sem
  sucesso), por isso os detalhes internos da construção além
  do resumo continuam por verificar; o resumo não menciona
  árvores de Merkle nem prova de passivos como construção
  separada. **Actualização da ronda 89 — PDF continua bloqueado
  e surge uma discrepância por verificar.** O PDF foi tentado
  de novo nesta ronda: a leitura directa devolveu HTTP 403, e
  o navegador ao vivo encontrou o Cloudflare Turnstile em três
  sessões/rotas distintas (cliques repetidos na caixa "Verify
  you are human" sem sucesso; Ray IDs a67db16319cbc777,
  a67db2b7cd42c777, a67db5581c19f177, entre outros), sem que o
  PDF abrisse. **Discrepância por verificar, NÃO registada
  como facto:** o agente do navegador afirmou ter lido a página
  do artigo e relatou autores, datas e resumo diferentes dos
  verificados na ronda 79 (Jintao Zhou, Jiajun Cai, Yan Chen,
  Shuo Zhang e Qiuhong Kan; recebido a 7 dez, publicado a
  8 dez; resumo com árvore de Merkle esparsa, compromissos de
  Pedersen e medições de 37,5 s / 0,6 s por entrada / 0,13 s).
  Isto contradiz o registo da ronda 79, lido directamente na
  página do ePrint (Yangrui Zhou, Dongliang Cai, Yuxuan Chen,
  Liang Zhang, Haibin Kan; recebido a 22 nov, aprovado a
  23 nov; DPoA com minutos em RTX 5090 vs segundos por bloco
  em CPU de 14 núcleos). Uma tentativa de verificação da página
  do artigo foi bloqueada porque o iacr.org entrou em cooldown
  após bloquear acesso automatizado, até às 17:01 UTC de
  10 dez (14:01 -03). O registo da ronda 79 mantém-se como o
  verificado; a afirmação divergente NÃO entra nos docs até
  ser confirmada por leitura directa da página — a verificação
  fica para a próxima ronda, após o fim do cooldown. **Actualização
  da ronda 90 — discrepância resolvida; registo da ronda 79
  confirmado.** A página do artigo
  (`eprint.iacr.org/2026/2982`) foi lida directamente pelo
  navegador ao vivo em 10 dez 2026, 17:38–17:40 UTC (após o fim
  do cooldown das 17:01 UTC; a primeira tentativa devolveu
  apenas o texto "Your request was blocked.", sem widget de
  Turnstile; a página completa carregou depois de a aba mudar
  para um novo navegador/rota). O que a página mostra confirma
  o registo da ronda 79 em todos os pontos: autores Yangrui
  Zhou, Dongliang Cai, Yuxuan Chen (Fudan), Liang Zhang (HKUST)
  e Haibin Kan (Fudan); History 2026-11-22 received,
  2026-11-23 approved, sem data separada de publicação
  ("Preprint."); resumo DPoA — prova estática convencional de
  vários minutos numa GPU NVIDIA RTX 5090, actualização
  dinâmica de apenas alguns segundos por bloco num CPU de 14
  núcleos — sem menção a árvore de Merkle esparsa nem a
  compromissos de Pedersen. A afirmação divergente da ronda 89
  (Jintao Zhou et al.; recebido 7 dez, publicado 8 dez; resumo
  com Merkle esparsa e Pedersen) fica **refutada** e é retirada
  dos itens em aberto: tratava-se de um relato de segunda mão
  não verificado, não de um segundo registo da fonte. O item
  aberto da ronda 89 fecha-se nesta ronda. O PDF continua por
  ler (não foi descarregado nesta ronda; o bloqueio do PDF
  mantém-se como facto separado), por isso os detalhes internos
  da construção além do resumo continuam por verificar. Para
  o BankProof, é o complemento do Notus no lado dos activos: a
  cadência diária exige provas que se actualizam, não provas
  que se refazem (§13.5, ponto 12).
- **Ruiter (2026).** "Proving the Assets Behind a Token: Daily
  NAV Pushes on Ethereum, and a Zero-Knowledge Reserve Proof
  over Custodian-Signed Statements", 4 nov 2026 (scottruiter.com).
  Uma raiz de confiança diferente para a prova de reservas de
  fundos tokenizados: em vez de confiar nos feeds de NAV/reserva
  assinados pela rede de oráculos (Chainlink) sobre a palavra do
  emissor — 31 rondas de seis feeds, cada um a actualizar
  aproximadamente de 24 em 24 horas — o custodiante assina
  declarações de detenção por conta, como já faz para o
  administrador do fundo, e o emissor prova em conhecimento zero
  que declarações recentes e distintas suficientes para o activo
  certo somam pelo menos a oferta em cadeia do token. Os números
  das contas e o tamanho de cada detenção ficam privados. O
  circuito é construído para 8 declarações (EdDSA, Poseidon,
  Groth16) e medido; o artigo discute ainda o zkTLS para
  custodiantes que não queiram assinar. Para o BankProof, é a
  variante "declarações assinadas pelo custodiante" da prova de
  activos — aplicável onde existe um custodiante que já assina,
  e um contraste útil com a Pethoa (que prova a posse contra o
  estado público da cadeia, sem custodiante). Citado via a página
  do autor; o artigo completo não foi lido directamente nesta
  ronda. **Actualização da ronda 89:** fonte localizada nesta
  ronda; o trabalho é de 4 nov 2026, anterior à ronda 79, e entra
  agora como uma construção independente nova para os docs.
- **Eati (2026).** Eati, Hari Priya, "A Comparative Study of
  Proof of Reserve Schemes with Post-Quantum Security Analysis",
  dissertação de mestrado, Youngstown State University, 2026
  (OhioLINK ETD). Revisão exaustiva de quinze esquemas de prova
  de reserva de bolsas de criptomoedas contra quatro critérios
  (completude e outros) e três problemas abertos que nenhum
  sistema actual resolve em simultâneo: o problema do ataque de
  exclusão, o problema do setup de confiança e o problema da
  computação quântica. A comparação de zk-SNARK, zk-STARK,
  Bulletproofs e Plonky2/3 conclui que **só o Plonky2/3 cumpre
  os requisitos da era pós-quântica e do setup de confiança** e
  constitui uma abordagem viável para a completude de passivos
  pelo compromisso de contagem de utilizadores; a validação é
  feita por benchmarking em Rust no Ohio Supercomputer Center.
  **Atenção:** o texto completo tem a divulgação adiada a
  pedido do autor até 1 maio 2027 — citado aqui apenas pelo
  resumo e pelos metadados do OhioLINK, não pelo texto. A
  conclusão "só Plonky2/3" é a tese do autor, não um resultado
  verificado por esta ronda; fica registada como tal, e em
  tensão aparente com o §13.3.7 (o Plonky2 é o único sistema
  auditado da tabela CSP, mas aparece como "não mantido").
  **Actualização da ronda 89:** fonte localizada nesta ronda.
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
- **Verificação de versões, 10 dez 2026 (actualização da ronda
  79).** A verificação de 5 dez da Wavect continua a ser a
  última publicada (página relida via pesquisa nesta ronda;
  a mesma lista: SP1 v6.10.0 de 23 out, RISC Zero v3.1.0 de
  10 nov, OpenVM v2.1.0 de 4 nov, Jolt v0.3.0-alpha de 1 out
  2025) — nenhuma versão nova de zkVM registada entre 5 e
  10 dez 2026. O arquivo ZK Tech do B3Pay confirma a mesma
  linha até 6 dez; nada mais recente foi localizado nesta
  ronda.
- **Verificação de versões, 10 dez 2026 (actualização da ronda
  89).** A verificação de 5 dez da Wavect continua a ser a
  última publicada — nenhuma versão nova de zkVM registada
  entre 5 e 10 dez 2026. A comparação de zkVMs do B3Pay, relida
  directamente nesta ronda, confirma a mesma linha até 16 out
  2026 (SP1 v6.9.0, RISC Zero 3.0, OpenVM v2.0.2, Jolt alpha) e
  não acrescenta nenhuma versão mais recente. **Jolt com hashes
  perto de concluído (1 dez 2026, Justin Thaler, a16z Frontier,
  via TokenTrace/WEEX):** a versão de Jolt baseada em hashes
  está perto de concluída, com provas esperadas de várias
  centenas de KB; a versão Grid Jolt de conhecimento zero
  (baseada em reticulados) dará conhecimento zero estatístico.
  É um estado de desenvolvimento, não um lançamento — não muda
  a verificação de versões acima — e é anterior à ronda 79,
  localizado agora.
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
- **Rastreador ethproofs, terceira leitura ao vivo, manhã de
  10 dez 2026 (06:37 UTC) — actualização da ronda 79.** A
  corrida continua na fase 2 de 5, com os mesmos 8 provadores
  avaliados e os mesmos 3 elegíveis (ZisK 4x5090, ZisK 2x5090,
  Pico 3.2 4x5090). Desempenho agregado: **401 496 blocos
  avaliados, 75,7% de sucessos abaixo de 10 s** (1,56%
  "atordoados", 0,07% "paralisados", 22,7% offline) — **acima
  da meta de ≥70%**, contra 75,3% na leitura das 21:06 UTC de
  9 dez (401 488 blocos). Total de provas 310 226, das quais
  303 966 elegíveis (98%). Elegibilidade semanal inalterada
  (ZisK 4x5090 81%, zkDTVM 1x5090 19%, ZisK 2x5090 19%, Pico
  3.2 4x5090 15%, os restantes 0%). Custos dos líderes
  inalterados (ZisK 4x5090 US$ 0,0023; Pico 3.2 4x5090
  US$ 0,0037; ZisK 2x5090 US$ 0,0017). O aviso das rondas 59
  e 69 mantém-se: o denominador voltou a mexer-se (401 488 →
  401 496), por o rastreador trabalhar sobre uma janela móvel
  — a subida de 0,4 pontos está dentro do ruído da janela,
  não é uma tendência medida.
- **Rastreador ethproofs, quarta leitura ao vivo, tarde de
  10 dez 2026 (16:38 UTC) — actualização da ronda 89.** A
  corrida continua na fase 2 de 5, com os mesmos 8 provadores
  avaliados e os mesmos 3 elegíveis (ZisK 4x5090, ZisK 2x5090,
  Pico 3.2 4x5090). Desempenho agregado: **401 488 blocos
  avaliados, 75,7% de sucessos abaixo de 10 s** (1,56%
  "atordoados", 0,07% "paralisados", 22,7% offline) — **acima
  da meta de ≥70%**, igual aos 75,7% da leitura das 06:37 UTC
  do mesmo dia (401 496 blocos). Total de provas 310 231
  (eram 310 226), das quais 303 987 elegíveis (98%; eram
  303 966). Elegibilidade semanal inalterada (ZisK 4x5090 81%,
  zkDTVM 1x5090 19%, ZisK 2x5090 19%, Pico 3.2 4x5090 15%, os
  restantes 0%). Custos dos líderes inalterados (ZisK 4x5090
  US$ 0,0023; Pico 3.2 4x5090 US$ 0,0037; ZisK 2x5090
  US$ 0,0017). O aviso das rondas 59, 69 e 79 mantém-se: o
  denominador voltou a mexer-se (401 496 → 401 488), por o
  rastreador trabalhar sobre uma janela móvel — os totais
  mexeram-se por unidades e o sub-10 s ficou idêntico, ou
  seja, ruído da janela, não tendência medida.
- **Rastreador ethproofs, quinta leitura ao vivo, madrugada de
  11 dez 2026 (02:37 UTC) — actualização da ronda 99.** A
  corrida continua na fase 2 de 5, com os mesmos 8 provadores
  avaliados e os mesmos 3 elegíveis (ZisK 4x5090, ZisK 2x5090,
  Pico 3.2 4x5090). Desempenho agregado: **401 392 blocos
  avaliados, 75,7% de sucessos abaixo de 10 s** (1,57%
  "atordoados", 0,07% "paralisados", 22,7% offline) — **acima
  da meta de ≥70%**, igual aos 75,7% das leituras de 10 dez
  (401 488 blocos às 16:38 UTC). Total de provas 310 161
  (eram 310 231), das quais 303 871 elegíveis (98%; eram
  303 987). Elegibilidade semanal inalterada (ZisK 4x5090 81%,
  zkDTVM 1x5090 19%, ZisK 2x5090 19%, Pico 3.2 4x5090 15%, os
  restantes 0%). Custos dos líderes inalterados (ZisK 4x5090
  US$ 0,0023; Pico 3.2 4x5090 US$ 0,0037; ZisK 2x5090
  US$ 0,0017). O aviso das rondas 59, 69, 79 e 89 mantém-se: o
  denominador voltou a mexer-se (401 488 → 401 392), por o
  rastreador trabalhar sobre uma janela móvel — os totais
  mexeram-se por unidades e o sub-10 s ficou idêntico, ou
  seja, ruído da janela, não tendência medida.
- **Rastreador ethproofs, sexta leitura ao vivo, 11 dez 2026
  (12:37 UTC) — actualização da ronda 109.** Mesmos 8
  provadores avaliados e mesmos 3 elegíveis (ZisK 4x5090,
  ZisK 2x5090, Pico 3.2 4x5090), fase 2 de 5. Desempenho
  agregado: **401 464 blocos, 75,7% abaixo de 10 s** (1,57%
  "atordoados", 0,07% "paralisados", 22,6% offline) — acima
  da meta de ≥70%, igual aos 75,7% da madrugada. Total de
  provas 310 295 (eram 310 161), elegíveis 303 976 (98%;
  eram 303 871). Elegibilidade semanal e custos dos líderes
  inalterados. O denominador mexeu-se outra vez
  (401 392 → 401 464): janela móvel, ruído, não tendência.
- **Rastreador ethproofs, sétima leitura ao vivo, 11 dez 2026
  (22:37 UTC) — actualização da ronda 119.** Mesmos 8
  provadores avaliados e mesmos 3 elegíveis, fase 2 de 5.
  Desempenho agregado: **401 424 blocos, 75,7% abaixo de 10 s**
  (1,58% "atordoados", 0,06% "paralisados", 22,6% offline) —
  acima da meta de ≥70%. Total de provas 310 299 (eram
  310 295), elegíveis 303 970 (98%; eram 303 976).
  Elegibilidade semanal e custos dos líderes inalterados. O
  denominador desceu (401 464 → 401 424): janela móvel, ruído,
  não tendência.
- **Rastreador ethproofs, oitava leitura ao vivo, 12 dez 2026
  (07:37 UTC) — actualização da ronda 129.** Mesmos 8
  provadores avaliados e mesmos 3 elegíveis, fase 2 de 5.
  Desempenho agregado: **401 432 blocos, 75,8% abaixo de 10 s**
  (1,56% "atordoados", 0,06% "paralisados", 22,6% offline) —
  acima da meta de ≥70%; o sub-10 s sobe 0,1 p.p. face às
  três leituras anteriores (75,7%). Total de provas 310 356
  (eram 310 299), elegíveis 304 086 (98%; eram 303 970).
  Elegibilidade semanal e custos dos líderes inalterados.
  Janela móvel: variação registada como mudança de valor,
  não como tendência medida.
- **Rastreador ethproofs, nona leitura ao vivo, 12 dez 2026
  (17:37 UTC) — actualização da ronda 139.** Mesmos 8
  provadores avaliados e mesmos 3 elegíveis, fase 2 de 5.
  Desempenho agregado: **401 448 blocos, 75,8% abaixo de 10 s**
  (1,55% "atordoados", 0,01% "paralisados", 22,6% offline).
  Total de provas 310 610 (eram 310 356), elegíveis 304 388
  (98%; eram 304 086). Janela móvel: mudança de valor, não
  tendência.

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
- **Benchmarks do lado do cliente — terceira leitura, manhã de
  10 dez 2026 (actualização da ronda 79).** Os resultados de
  2 nov 2026 estão **inalterados** na releitura ao vivo
  (ethproofs.org/csp-benchmarks, 06:38 UTC): os mesmos 15
  sistemas, os mesmos números — terceira leitura seguida sem
  mudança (rondas 59, 69 e 79). As colunas de auditoria e de
  manutenção confirmam-se (só o Plonky2 "auditado"; Plonky2 e
  Cairo-M "não mantidos"; ProveKit com campo BN254). A tabela
  continua sem Plonky3 nem Stwo, e a divergência Ligetron
  (Q1'26 diz conhecimento zero sim; a tabela diz não) continua
  sem resolução.
- **Benchmarks do lado do cliente — quarta leitura, tarde de
  10 dez 2026 (actualização da ronda 89).** Os resultados de
  2 nov 2026 estão **inalterados** na releitura ao vivo
  (ethproofs.org/csp-benchmarks, 16:38 UTC): os mesmos 15
  sistemas, os mesmos números — quarta leitura seguida sem
  mudança (rondas 59, 69, 79 e 89). As colunas de auditoria e de
  manutenção confirmam-se (só o Plonky2 "auditado"; Plonky2 e
  Cairo-M "não mantidos"; ProveKit com campo BN254; Ligetron
  "não" em conhecimento zero). A tabela continua sem Plonky3
  nem Stwo, e a divergência Ligetron continua sem resolução. A
  linha "last updated" da página voltou a sair truncada na
  leitura e não é afirmada aqui.
- **Benchmarks do lado do cliente — quinta leitura, madrugada de
  11 dez 2026 (actualização da ronda 99).** Os resultados de
  2 nov 2026 estão **inalterados** na releitura ao vivo
  (ethproofs.org/csp-benchmarks, 02:38 UTC): os mesmos 15
  sistemas, os mesmos números — quinta leitura seguida sem
  mudança (rondas 59, 69, 79, 89 e 99). As colunas de auditoria e de
  manutenção confirmam-se (só o Plonky2 "auditado"; Plonky2 e
  Cairo-M "não mantidos"; ProveKit com campo BN254; Ligetron
  "não" em conhecimento zero). A tabela continua sem Plonky3
  nem Stwo, e a divergência Ligetron continua sem resolução. A
  linha "last updated" da página voltou a sair truncada na
  leitura e não é afirmada aqui.
- **Tan, Xuan et al. (2026).** "Proving the Wrong Program:
  Miscompilations as a Threat to zkVM Guarantees", arXiv
  2611.04701v1, submetido a 3 nov 2026 — o primeiro estudo
  empírico do risco de miscompilação para as garantias dos
  zkVMs. Um zkVM prova que o binário compilado correu bem; se
  o compilador compila mal, um zkVM correcto produz uma prova
  válida de um cálculo diferente do código-fonte do
  programador. Os autores reúnem 88 miscompilações conhecidas
  do rustc e do LLVM com reprodutores em Rust (recuperando os
  gatilhos de 60 dos 124 bugs de LLVM reportados só como LLVM
  IR, com um agente de LLM); 48 das 88 fazem o guest
  comprometer um output errado no SP1 e 46 no Jolt, incluindo
  os mesmos 15 bugs do rustc nos dois. Para o BankProof, isto
  pesa directamente na decisão em aberto entre adoptar um zkVM
  (SP1/RISC Zero/Jolt) e construir um circuito à mão (§13.6,
  Stage 2): a garantia do zkVM herda a correcção do
  compilador, e o custo de um erro do compilador é uma prova
  válida de um programa errado — um modo de falha que um
  circuito escrito à mão não tem (mas que troca por risco de
  erro de implementação próprio). Citado via o resumo do
  arXiv; o texto completo não foi lido directamente nesta
  ronda.
- **Benchmarks do lado do cliente — sexta leitura, 11 dez 2026
  (actualização da ronda 109).** Resultados de 2 nov 2026
  **inalterados** na releitura ao vivo (12:37 UTC): mesmos 15
  sistemas, mesmos números — sexta leitura seguida sem mudança
  (rondas 59, 69, 79, 89, 99 e 109). Só o Plonky2 "auditado";
  Plonky2 e Cairo-M "não mantidos"; ProveKit com campo BN254;
  Ligetron "não" em conhecimento zero. Sem Plonky3 nem Stwo.
- **Benchmarks do lado do cliente — sétima leitura, 11 dez 2026
  (actualização da ronda 119).** Releitura ao vivo (22:37 UTC)
  **inalterada**: mesmos 15 sistemas e mesmos números (Binius64
  67 ms, Flock 34 ms, ProveKit 1,9 s, ProveKit-Groth16 200
  bytes, Jolt 3,4 s, RISC Zero 18,5 s, todos a 2 048 B) —
  sétima leitura seguida sem mudança (rondas 59, 69, 79, 89,
  99, 109 e 119). Só o Plonky2 "auditado"; sem Plonky3 nem Stwo.
- **Benchmarks do lado do cliente — oitava leitura, 12 dez
  2026 (actualização da ronda 129).** Releitura ao vivo
  (07:37 UTC) **inalterada**: mesmos 15 sistemas e mesmos
  números (Binius64 67 ms, Flock 34 ms, ProveKit 1,9 s,
  ProveKit-Groth16 200 bytes, Jolt 3,4 s, RISC Zero 18,5 s,
  todos a 2 048 B) — oitava leitura seguida sem mudança
  (rondas 59, 69, 79, 89, 99, 109, 119 e 129). Só o
  Plonky2 "auditado"; sem Plonky3 nem Stwo.
- **Benchmarks do lado do cliente — nona leitura, 12 dez
  2026 (actualização da ronda 139).** Releitura ao vivo
  (17:37 UTC) **inalterada**: mesmos 15 sistemas e mesmos
  números — nona leitura seguida sem mudança. Só o Plonky2
  "auditado"; sem Plonky3 nem Stwo.
- **Banca d'Italia (2026), Estudo n.º 98 — um banco central
  desenha ZK interbancário (actualização da ronda 109).**
  Marcelli, Lasorella & Tiberi, "Trasferimenti interbancari
  riservati con prove a conoscenza zero (Zero-Knowledge
  Proofs) e divulgazione selettiva", série *Mercati,
  infrastrutture, sistemi di pagamento*, 9 dez 2026 (anúncio
  lido directamente em bancaditalia.it; texto em inglês, 37
  pp. segundo a Spaziocrypto). Modelo, não sistema adoptado
  nem piloto: opiniões dos autores. Confidencialidade
  regulada, não anonimato — quem origina o pagamento fica
  publicamente identificável e responsável; destinatário e
  montante ficam escondidos dos observadores não autorizados;
  conservação de valor, ausência de dupla despesa e
  autorização são verificáveis a partir do registo sem revelar
  os dados; os dados cifrados estão ligados por um vínculo
  criptográfico aos valores verificados pela prova, para o
  supervisor reconstruir montante e contraparte com a garantia
  de que correspondem ao pagamento liquidado. O protótipo dos
  mesmos autores (Tiberi, Marcelli & Lasorella, "Relaxed
  Sender Anonymity for CBDC Interbank Settlement: A
  Zero-Knowledge Approach on Permissioned EVM", arXiv
  2608.28529, submetido a 28 ago 2026, v2 a 4 set; resumo lido
  directamente) corre em Hyperledger Besu/QBFT com Groth16
  sobre BN254, compromissos Poseidon numa árvore de Merkle
  incremental, cifragem ECIES multi-destinatário e um contrato
  NoteRegistry append-only; cinco nós (três bancos comerciais,
  operador banco central, depositária de valores); liquidação
  ponta-a-ponta 8–16 s, verificação ~1 ms (~220 mil gas),
  geração da prova 4–12 s em ARM comum. Limites declarados
  pelos autores: confidencialidade do destinatário só ao nível
  do protocolo — o NoteRegistry do protótipo usa eventos
  indexados pelo dono, o que expõe o destinatário (corrigível
  com difusão uniforme de eventos); Groth16 exige setup de
  confiança por circuito; e, segundo a leitura da
  Spaziocrypto, a chave do supervisor decifra o registo
  inteiro (não é divulgação mínima campo a campo) e é o alvo
  de maior valor do desenho — os autores recomendam cifragem
  por limiar, rotação, revogação e registo de auditoria das
  decifragens, fora do âmbito do estudo. Para o BankProof há
  duas leituras: (i) a arquitectura "público verifica a
  validade, supervisor vê o detalhe, ninguém vê o resto" é a
  mesma forma da prova de passivos com divulgação selectiva —
  agora com assinatura de autores de um banco central; (ii) a
  escolha Groth16/BN254 colide com o aviso de insegurança da
  BN254 de 6 dez registado no §13.5, ponto 14 — um desenho de
  2026 sobre uma curva marcada insegura na mesma semana em que
  o estudo sai é exactamente o risco de longevidade que o
  ponto 14 regista.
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
insegura a 6 dez 2026 (ver §13.5, ponto 14). **Actualização da
ronda 79:** a terceira leitura (manhã de 10 dez 2026) confirma
a tabela sem mudança — o ProveKit continua a ser o único
sistema triplo, com o mesmo asterisco da BN254. A mesma semana
traz um paralelo fora da tabela: a especificação leanSPHINCS,
publicada a 9 dez 2026, é um esquema de assinaturas baseado em
hashes com a especificação formal escrita em Lean 4 e provas
anexadas — o mesmo padrão "hashes + Lean" que o ponto 1 do
§13.5 recomenda para a prova de passivos, aplicado agora a
assinaturas. Não é um sistema de prova de passivos e não muda
a prateleira; mostra que o padrão recomendado já está a ser
usado pela Ethereum Foundation para a peça que substitui as
curvas (ver §13.5, ponto 14).
**Actualização da ronda 89:** a quarta leitura (tarde de
10 dez 2026) confirma a tabela sem mudança — o ProveKit
continua a ser o único sistema triplo, com o mesmo asterisco
da BN254. A mesma tarde traz um paralelo novo fora da tabela:
a EIP-8291 (9 dez 2026, Cyimon), a primeira privacy pool
pós-quântica proposta para o Ethereum, usa provas STARK de
propriedade (Cairo/Stwo) verificadas em cadeia via EIP-8288
(leanPCS), compromissos baseados em hashes, nullifiers e
árvores de Merkle, e cifra ML-KEM-768 + ChaCha20-Poly1305 —
com a autenticação externa a cargo da leanSPHINCS (EIP-8288).
Não é um sistema de prova de passivos e não muda a prateleira;
mostra que a pilha que o ponto 1 do §13.5 recomenda (hashes,
STARK, nada de curvas) já está a ser composta para privacidade
em cadeia (ver §13.5, ponto 14).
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
    verificou formalmente (prova verificada por máquina) a expansão de bytecode do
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
    STARK opcional com um **verificador Swirl com prova
    verificada por máquina** e cinco avisos corrigidos, dois de severidade Alta.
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
    **Actualização da ronda 79 — a terceira semana começa com
    o congelamento a materializar-se.** (a) **A especificação
    leanSPHINCS foi publicada a 9 dez 2026** (repositório
    `ethereum/lean-sphincs`, criado a 7 dez; leitura directa
    do README nesta ronda): esquema de assinaturas sem estado,
    baseado em hashes, derivado do SLH-DSA, com WOTS+C e
    Keccak-256; especificação normativa em Lean 4
    (`formal/Scheme/Spec.lean`), com prova de segurança
    anexada, assinador de referência em Python e verificador
    de referência em EVM. Parâmetros: FORS `k=16, a=10`,
    hipertree `h=18+5+5`, WOTS+C `v=36, w=16, T=340`;
    **143 bits SUF-CMA no modelo da permutação aleatória**;
    assinatura de **5 646 bytes**; chaves de 36 bytes
    (pública) e 32 bytes (semente secreta); mensagem de 36
    bytes; execução em EVM ≤ 82 109 gas (812 chamadas
    Keccak-256); piso de calldata de 390 040 gas (após
    Glamsterdam, absorve a execução); limites de 340 000
    assinaturas (utilizadores comuns) / 32 610 000
    (utilizadores automatizados). O repositório avisa: **sob
    auditoria, pode mudar por razões de segurança, não usar
    em produção** — as auditorias começaram a 10 dez
    (Trent Van Epps, via CryptoNews). **Correcção de um erro
    da imprensa secundária, registada aqui para não herdar o
    número errado:** a Crypto Briefing (9 dez, 21:56 UTC)
    escreve que as assinaturas da nova especificação têm
    ~7 740 bytes e são ~27% menores do que a versão da
    EIP-8141 — está invertido; 5 646 é que é ~27% menor do
    que 7 740, e a CryptoNews e o resumo da ACDT #106 (\"~5,7
    KB\") confirmam o número primário. A chave pública de
    32 bytes que alguma imprensa cita é a semente secreta; a
    pública tem 36 bytes. (b) **ACDT #106, 7 dez 2026:**
    congelamento suave das duas especificações até ao fim do
    dia; XMSS de camada única; 144 bits de segurança
    (resumo da reunião — o repositório diz 143 bits SUF-CMA,
    que é o número autoritativo para a especificação);
    retirada da FOCIL da Hegotá (EthLabs, 3 dez) e da EIP
    7709; três EIPs essenciais (8298, 8151, 8163); discutiu-se
    lançamento em março com mainnet em abril — em tensão com
    a meta de 1.º trimestre de 2027 do blogue da EF, que
    continua a ser a data registada. A hegota-devnet-0 é
    esperada para 11 dez (ainda não lançada nesta ronda).
    (c) **A Anthropic bloqueou a criptanálise assistida por IA
    nos seus modelos (9 dez 2026, Aviatrix):** as políticas de
    uso passam a proibir o desenvolvimento de novos ataques
    contra algoritmos criptográficos largamente usados e os
    seus fundamentos matemáticos, no Claude Opus 5.5, Fable
    5.2 e Mythos 5.2. É a primeira resposta operacional de um
    dos dois laboratórios que vai além da declaração conjunta
    de 5 dez — e é uma resposta de contenção da capacidade,
    não de divulgação do achado. (d) **O prazo do Chrome para
    a P-256 fica datado: 15 mar 2027.** A partir dessa data o
    Chrome deixa de confiar em chaves de autoridade de
    certificação em ECDSA P-256 (secp256r1); os sítios cujas
    cadeias dependam dessas AC mostram um interstitial de
    página inteira. O detalhe que importa: a regra atinge as
    chaves de AC na cadeia, não o certificado folha do sítio
    — uma folha P-256 emitida por uma intermédia P-384 ou RSA
    continua a funcionar. Cerca de 27,5% dos novos certificados
    TLS de novembro foram assinados por AC emissoras com
    chaves P-256 (ctlogs.dev, via SQ Magazine); a
    BleepingComputer encontrou chaves de AC P-256 nas cadeias
    da Google, da Cloudflare, da OpenAI, da API da Anthropic
    e do FBI. A Google diz que não existe ataque prático
    contra a P-256; a ligação entre esta decisão e o achado de
    dezembro não está estabelecida (FireCompass, 9 dez 2026).
    A Mozilla publicou o seu próprio plano para acelerar a
    transição pós-quântica do Firefox. (e) **O aviso da NSA
    ganha número e o calendário ganha datas.** O aviso de 2 dez
    é o **PP-26-4956**, \"Immediate Actions to Push Toward
    Post-Quantum\". O NIST declarou a 3 dez que avaliou os
    resultados da Anthropic, mantém a confiança nas suas
    normas pós-quânticas e vai publicar um calendário de
    descontinuação revisto e mais agressivo para os algoritmos
    vulneráveis a quânticos. Duas datas CNSA 2.0 por trás do
    aviso: a partir de 1 jan 2027 as novas aquisições têm de
    ser conformes com a CNSA 2.0 (CNSSP 15), e até 31 dez 2030
    o equipamento que não suportar a CNSA 2.0 tem de ser
    retirado. O destino recomendado: ML-KEM-1024 para
    estabelecimento de chaves, ML-DSA-87 para assinaturas,
    AES-256, SHA-384 ou SHA-512; como recurso provisório,
    P-384 para ECDH e ECDSA, RSA e Diffie-Hellman de 3072 bits
    ou mais. (f) **O grupo que reviu os artigos de
    reticulados fica identificado:** o Cryptography Incident
    Review Group, painel de 21 criptógrafos académicos e da
    indústria, incluindo Dan Boneh e Matthew Green; a Anthropic
    partilhou os resultados com vários membros a 16 nov e o
    grupo publicou a sua avaliação inicial a 30 nov, no mesmo
    dia dos artigos. (g) **Nomeações com ressalvas — nada de
    oficial até à manhã de 10 dez.** Bruce Schneier escreveu
    a 3 dez, citando uma fonte não identificada, que a ECC
    P-256 tinha sido \"quebrada\", com a sua própria ressalva
    de que não conhecia os detalhes técnicos — é um relato de
    fonte única, registado como tal. O director executivo da
    Cloudflare terá dito aos engenheiros para assumirem que o
    RSA também é afectado (via The Next Web). Nenhuma fonte
    oficial nomeou as curvas afectadas até esta ronda; as
    propostas dos programadores do Bitcoin para assinaturas
    resistentes a quânticos continuam previstas para o fim de
    janeiro de 2027. Consequência para o BankProof: a semana
    acrescenta uma **data de acção concreta fora do mundo das
    criptomoedas** (15 mar 2027, Chrome/P-256) e um **artefacto
    formal em Lean 4** (leanSPHINCS) ao mesmo padrão que o
    ponto 1 recomenda — e acrescenta também uma contenção de
    capacidade (o bloqueio da Anthropic) que mostra que o
    risco percebido é a descoberta assistida por IA, não só o
    computador quântico. A lista de curvas sob reavaliação não
    muda (BN254, BLS12-381, secp256k1 com ressalvas); a P-256
    entra agora como a curva com uma data de expiração
    comercial, não como uma curva confirmada como quebrada.
    **Actualização da ronda 89 — o dia em que a Hegotá foi
    cortada e o consenso ganhou um caminho.** (a) **ACDC #193,
    10 dez 2026, 14:00 UTC:** quatro EIPs cortadas da Hegotá —
    EIP-7805 (FOCIL), EIP-8334, EIP-8383 e EIP-8411, todas
    "declined" (Forkcast, 15:05 UTC); EIP-8365 (travar novos
    validadores com credenciais de levantamento 0x00) e
    EIP-8483 (registo de material pós-quântico) passam a
    "scheduled"; EIP-8015 continua agendada; EIP-8148 continua
    em consideração. A FOCIL era a funcionalidade principal da
    fork desde 19 fev; os seus proponentes (Thomas Thiery e
    Jihoon Song) já tinham retirado o apoio na ACDE de 3 dez,
    com o motivo registado nas notas: "novos ataques clássicos
    à criptografia vindos de laboratórios de IA de fronteira".
    Vitalik Buterin, no X após a chamada: os programadores
    concordaram em remover os EIPs não críticos da H* "para
    abrir caminho a uma actualização rápida para o consenso
    PQAI". (b) **pq-orbit, 10 dez 2026, 13:54 UTC (Ethlabs —
    Francesco, Barnabé e Caspar, com contributos de vários
    programadores nucleares incluindo Buterin):** o caminho mais
    rápido conhecido para um consenso pqai, com a Q1 2027 como
    meta. A leanXMSS tem assinaturas de ~2,2 KB contra 96 bytes
    da BLS (~23× maiores) e não agrega nativamente; por isso
    só um número limitado de validadores atesta por época —
    estimativas iniciais de 8 000 a 16 000. Na configuração de
    exemplo, 7 168 validadores com os maiores saldos efectivos
    atestam em cada época e 1 024 são sorteados dos restantes;
    todos continuam a propor blocos e, em média, todos ganham o
    que ganham hoje. A proposta sugere subir o saldo efectivo
    máximo de 2 048 para 8 192 ETH para incentivar a
    consolidação; em rede, 8 000 atestantes por época são ~256
    votos por slot e ~0,55 MB de assinaturas por slot, com um
    tecto de bloco de 1 024 assinaturas (~2,2 MB). A troca é
    segurança económica mais baixa até a participação se
    consolidar — no cenário de baixa consolidação, o núcleo
    detém ~60% da participação e reverter a finalidade custaria
    ~8,8 milhões de ETH contra ~14,3 milhões hoje. É um degrau
    temporário até à leanVM; a alternativa pq-gasper espera
    pela leanVM e atrasa cerca de um trimestre (1.º semestre de
    2027). Ainda não há EIP para o pq-orbit; as especificações
    e uma implementação em Prysm estão em curso. A proposta foi
    discutida longamente na ACDC #193, no mesmo dia. (c)
    **PQ-EL Breakout #1, 8 dez 2026 (leitura directa das notas
    no ethereum-magicians):** a Bogota DevNet 3 é saltada; o
    próximo alvo é a hegota-devnet-0, devnet conjunta EL+CL,
    para o fim da semana (11 dez). A EIP-7851 (SETSELFDELEGATE)
    foi escolhida em vez da EIP-8298 (SETCODEFROM) como
    candidata da Hegotá, por receio dos desconhecidos da
    SETCODEFROM e da pressão do calendário — com a ressalva de
    que a escolha tem de ser validada com carteiras e o
    ecossistema em 1–2 semanas. O congelamento dos parâmetros
    SLH-DSA fica para 11 dez; a Kevaundray começa a procurar
    auditores para a construção e as implementações (Python,
    Solidity/Geese, Lean Sphinx) a 9 dez, com a conclusão
    apontada a sexta-feira (11 dez). A EIP-8288 reserva o
    esquema leanSTARK e mantém-no inválido até se definir o
    hash de que depende. O âmbito EL da Hegotá seria ratificado
    na ACDE de 10 dez. (d) **O repositório leanSPHINCS mexe-se
    desde a ronda 79 (leitura directa, 10 dez 2026, 16:39 UTC):**
    commit actual 1758c48e152ca22317b8e680242301505db44a19 (era
    164608fbb6652e77625b1d024ab85a8c738d808e), 111 commits (eram
    104), 48 estrelas (eram 33), 6 forks (eram 2). O gas de
    execução em EVM foi revisto de ≤ 82 109 para **≤ 82 988
    gas (chamada quente; +2 500 a frio; 812 chamadas
    Keccak-256)**; os restantes parâmetros não mudam
    (assinatura 5 646 B; chaves 36 B pública / 32 B semente
    secreta; 143 bits SUF-CMA). O aviso "sob auditoria" mantém-se.
    Uma medição independente separada (KBryan, via Ethereum
    Research Daily, 9 dez 13:01): o `LEANSPHINCS_VERIFIER`
    custa cerca de 14 k gas por frame de prova — é uma medição
    por frame no contexto da EIP-8141, não o custo de
    verificação de uma assinatura completa do repositório; não
    confundir os dois números. (e) **A EIP-8141 passa a
    referir a leanSPHINCS (PR #12826, fundido a 9 dez 2026,
    11:48):** a EIP passa a especificar a leanSPHINCS pelo seu
    crate leanVM; o rework das claims (#12867) foi fundido a
    9 dez 17:05 e depois revertido; a proposta de subir o
    `MAX_VERIFY_GAS` para 300 000 (#12644) continua em debate.
    (f) **EIP-8291, a primeira privacy pool pós-quântica
    (9 dez 2026, Cyimon, rascunho):** usa chaves baseadas em
    hashes (Cairo Poseidon), provas STARK de propriedade
    geradas com Cairo e Stwo e verificadas em cadeia via
    EIP-8288 (leanPCS), compromissos baseados em hashes,
    nullifiers e árvores de Merkle, e cifra ML-KEM-768 +
    ChaCha20-Poly1305 para as notas; a autenticação externa usa
    a leanSPHINCS (EIP-8288). Requer a EIP-8288 e não redefine
    nem a leanPCS nem a leanSPHINCS. (g) **A meta da EF para o
    fim de 2027 ganha conteúdo (Four Pillars, 10 dez 2026, via
    OneBitBay, leitura directa):** a resistência quântica até
    ao fim de 2027 cobre três sistemas — assinaturas ECDSA das
    contas, assinaturas BLS dos votos dos validadores e
    compromissos KZG dos blobs de dados. Um verificador
    leanSPHINCS seria implantado dentro de um a dois meses, sem
    hard fork. Cerca de 733 000 validadores activos a 9 dez,
    com ~23 000 assinaturas por slot de 12 s. A pq-devnet-1
    (27 nov: 10 000 validadores, 20 nós) e a **pq-devnet-2
    (8 dez: 65 536 validadores, 182 nós, 8 clientes de
    consenso, leanXMSS desde a génese)** ficam confirmadas por
    fonte independente — o lançamento da pq-devnet-2, que a
    ronda 79 deixava por verificar, está agora confirmado. A
    9 dez, 8 510 validadores com ~270 000 ETH ainda tinham
    credenciais de levantamento BLS antigas sem endereço de
    levantamento em camada de execução associado. A equipa
    pós-quântica da EF estima que as contas potencialmente
    abandonadas com chaves públicas expostas detêm cerca de
    0,1% da oferta de ETH; a **EIP-8425** propõe uma via de
    recuperação para essas contas congeladas: o dono provaria
    em conhecimento zero que conhece a seed phrase original
    da carteira, sem a revelar — e recuperar a chave privada a
    partir da chave pública não daria ao atacante essa frase.
    (h) **"Urgent mode" para actualizações (PR de 9 dez 2026,
    Barnabas Busa, aberto, não fundido):** uma actualização de
    segurança chegaria à mainnet 21 dias depois da primeira
    testnet, contra pelo menos 40 dias nas regras actuais, para
    ameaças publicamente conhecidas que só uma actualização de
    protocolo resolve — "por exemplo, um primitivo
    criptográfico como o ECDSA tornar-se praticamente
    quebrável". Nada decidido. (i) **A PANews repete o erro
    dos 7 740 bytes (10 dez):** "as chaves públicas têm 32
    bytes e as assinaturas aproximadamente 7 740 bytes, cerca
    de 27% menores do que a versão citada no rascunho da
    EIP-8141" — a mesma inversão da Crypto Briefing, agora com
    o erro adicional da chave pública de 32 bytes (é a semente
    secreta). A correcção da ronda 79 fica confirmada como
    necessária: o erro está a propagar-se na imprensa
    secundária. (j) **Continua sem nomeação oficial das curvas.**
    A verificação de factos da AInvest (9 dez) confirma que
    nenhuma das duas declarações nomeia algoritmos; o debate
    público continua a ser a inferência de Valsorda a partir da
    linha de inventário da NSA (contestada por Nadim Kobeissi).
    A sha256calc (9 dez) acrescenta que o bloqueio de
    criptanálise da Anthropic afecta menos de 0,006% das sessões
    do Opus, e que o criptógrafo Paul Grubbs (Universidade de
    Michigan) criticou os falsos positivos para investigação
    académica legítima. A hegota-devnet-0 continua por lançar
    nesta ronda (esperada para 11 dez); a próxima chamada de
    consenso está proposta para terça-feira, 22 dez. Consequência
    para o BankProof: o dia 10 dez transforma a semana de
    "congelamento publicado" em "corte de âmbito e caminho de
    consenso datado" — a Hegotá fica mínima (só transacções
    com frames e o SETSELFDELEGATE, na prática) e o consenso
    ganha uma proposta concreta com números (pq-orbit) em vez
    de uma direcção. Para a prova de passivos, o ponto que
    importa é o mesmo da ronda 79, agora com mais uma
    confirmação: a pilha recomendada (hashes + Lean + STARK)
    é a pilha que a Ethereum está a compor em produção — e a
    EIP-8425 mostra um uso de ZK que interessa directamente
    ao projecto: provar o conhecimento de um segredo sem o
    revelar, como via de recuperação. A lista de curvas sob
    reavaliação não muda; a BN254 continua a ser a curva
    marcada como insegura.
    **Actualização da ronda 99 — a véspera do lançamento da
    hegota-devnet-0 e a correcção dos 7 740 bytes.** (a)
    **hegota-devnet-0 — especificação lida directamente
    (notes.ethereum.org, 11 dez 2026, 02:37 UTC):** alvo de
    lançamento sexta-feira 11 dez 2026 (reafirmado na PQ-CL
    #8; a bogota-devnet-3 é saltada); às 02:37 UTC a devnet
    **ainda não tinha lançado** — dois itens da checklist
    pré-lançamento continuam por fechar (a actualização do
    spec/testes `eips/bogota/eip-7851` para a EIPs#12853, via
    EELS#4161, e a precificação dos bytes de frame da EIP-8141
    ao floor, via EELS#4167) e o test release EELS e a suite
    Hive continuam pendentes; só a imagem Lodestar
    (`ethpandaops/lodestar:hegota-devnet-0`) está disponível
    para testes iniciais; a implementação Heze da Prysm
    (EIP-8483) está em revisão (prysm#18028) e a Nimbus aponta
    directamente para sexta-feira no trunk. O âmbito combina a
    Heze reescopada (EIP-8483, EIP-8015, EIP-8365; FOCIL
    removida dos specs da Heze na consensus-specs#5927) com o
    subconjunto Bogota só-PQ (EIP-8141 com `leanSPHINCS` não
    agregada em frames `PROOF`, EIP-7851 `SETSELFDELEGATE`,
    EIP-8151 restrição do `ecRecover`, contratos de sistema e
    execution requests da EIP-8483). A EIP-8483 está alinhada
    nas duas camadas numa leanXMSS de árvore única de **144
    bits** (leanVM `bindings-v0.23.0-beta.3`: chave pública de
    36 B, assinatura de 1 894 B; `pq_data` de 72 B no
    validador e 36 B no builder); a consensus-specs
    `v1.7.0-beta.6` foi etiquetada a 10 dez (Heze: EIP-8015,
    EIP-8365 e EIP-8483). A **ratificação do âmbito EL da
    Hegotá fica para a ACDE #251, a 17 dez** — a página da
    devnet lista-a como pendente da ACDC #193 (10 dez) e da
    ACDE #251 (17 dez). Isto fecha o item em aberto da ronda
    89 ("ratificação na ACDE de 10 dez"): não houve ratificação
    EL a 10 dez; a data é 17 dez. (b) **A figura dos 7 740
    bytes fica esclarecida — correcção do enquadramento das
    rondas 79/89:** a página da hegota-devnet-0 regista que a
    EIP-8141 (`spec@4ac9c0fd`) usa assinaturas de **7 740
    bytes** (`d44d2fd4`), "pendente da actualização dos
    parâmetros de 144 bits para as assinaturas de **5 646
    bytes**" do `bindings-v0.23.0-beta.3`. Ou seja, 7 740 é a
    figura da versão do rascunho da EIP-8141, e 5 646 é a
    figura da especificação nova da leanSPHINCS — os dois
    números referem-se a duas versões diferentes, não a um
    número certo e um número errado. A Crypto Briefing e a
    PANews erram ao atribuir os 7 740 bytes (e a chave pública
    de 32 bytes, que é a semente secreta) **à especificação
    nova**; a figura de 7 740 em si existe no rascunho da EIP.
    A correcção da ronda 79 mantém-se válida no seu alvo
    (a especificação nova tem 5 646 B e chave pública de 36 B),
    mas o registo de "erro invertido" fica aqui corrigido para
    "figura do rascunho atribuída à especificação nova". A
    CryptoNews (10 dez, leitura via pesquisa) confirma a
    distinção pelo outro lado: "a nova especificação Lean 4
    pede 5 646 bytes por assinatura, cerca de 27% menos do que
    os 7 740 bytes da versão a que a EIP ainda faz
    referência". (c) **O repositório leanSPHINCS mexe-se de
    novo (leitura directa, 11 dez 2026, 02:37 UTC):** commit
    actual 28e21de4740a7028094fc8ceb29faa6fbd8fcdd3 (era
    1758c48e152ca22317b8e680242301505db44a19), 112 commits (eram
    111), 52 estrelas (eram 48), 7 forks (eram 6). O gas de
    execução em EVM foi revisto de ≤ 82 988 para **≤ 82 952
    gas (chamada quente; +2 500 a frio; 812 chamadas
    Keccak-256)** — a segunda revisão em menos de 24 horas;
    os restantes parâmetros não mudam (assinatura 5 646 B;
    chaves 36 B pública / 32 B semente secreta; 143 bits
    SUF-CMA). O aviso "sob auditoria" mantém-se; nenhum
    auditor foi nomeado e a conclusão apontada a 11 dez (PQ-EL
    Breakout #1) não está confirmada. (d) **Primeira
    implementação independente da leanSPHINCS — Symbolic
    Software, `leansphincs` 0.1.0, 10 dez 2026 (leitura
    directa do blogue):** implementação pura em Rust, `no_std`,
    com dupla licença MIT/Apache-2.0, que proíbe `unsafe` em
    todo o crate e iguala as chaves e assinaturas da
    especificação Lean 4 byte a byte. Segue o
    `formal/Scheme/Spec.lean` no commit 164608f — ou seja, a
    implementação está presa a um commit anterior ao actual
    (28e21de) e pode divergir se a especificação mexer; o
    autor avisa que a especificação ainda pode mudar antes do
    congelamento. Medições próprias: assinatura em ~5,8 ms num
    só núcleo em Rust puro; verificação com exactamente 829
    permutações Keccak-f[1600], independente da mensagem;
    5 646 bytes contra 7 856 da SLH-DSA-128s (−28%). O artigo
    explica ainda porque é que hashes de 18 bytes (144 bits)
    dão 143 bits de segurança apesar do limite de aniversário
    de 72 bits: a leanSPHINCS nunca depende da resistência
    simples a colisões — cada hash é temperado por `P` e preso
    a um endereço único, e a falsificação exige igualar um
    alvo específico, por isso os limites escalam com a largura
    total de 144 bits. Isto resolve a nota "144 bits vs 143
    bits SUF-CMA" das rondas 79/89: são dois objectos
    diferentes (144 bits é a largura do hash; 143 bits é a
    segurança SUF-CMA demonstrada), e o mecanismo que os liga
    fica agora registado. (e) **Buterin propõe SHA3-384 para
    as duas camadas, 2027–2028 (X, 10 dez 2026; via
    crypto.news, BeInCrypto e ETH Updates):** "Temos de fazer
    uma grande ronda de mudanças em 2027–2028. Quero que seja
    a última ronda." A proposta é passar o hashing da camada de
    execução (hoje Keccak-256) e da camada de consenso (hoje
    SHA-256) para SHA3-384 — a mesma permutação Keccak-f[1600]
    com saída de 384 bits — subindo a resistência teórica a
    colisões clássicas de 128 para 192 bits. Os ramos de Merkle
    passariam de 32 para 48 bytes (40 bytes como mínimo
    alternativo), ou seja, +25% a +50% no material de hash dos
    caminhos de prova. Buterin quer ainda rever o hashing das
    chaves de armazenamento, a EVM e o sistema de endereços, e
    dá três motivos: verificadores que poderão ser construídos
    em hardware, um sistema de prova de conhecimento zero
    ligado a um único desenho de árvore de estado, e formatos
    estáveis de light clients para cadeias que se verificam
    entre si. É uma proposta no X, não um EIP, e não há decisão
    dos programadores nucleares. Para o BankProof, o ponto é
    directo: um mundo SHA3-384 engorda cada caminho de Merkle
    de uma prova de passivos em 50% — o tamanho da prova e o
    custo de verificação de inclusão mudam com a escolha do
    hash, e a decisão de 2027–2028 sobre o hash da árvore de
    estado é a mesma decisão que fixa o custo das nossas provas
    de inclusão. (f) **pq-orbit — seguimento (via OnChainBeat,
    CryptoTimes e Block Matrix, 10–11 dez):** continua sem EIP
    (o Forkcast não lista nenhum); o trabalho de finalização da
    especificação e de construção das devnets já começou, com
    uma implementação em Prysm em curso; a primeira devnet do
    pq-orbit é apontada para dentro de uma a duas semanas e uma
    testnet cerca de dois meses depois; a próxima chamada de
    consenso está proposta para terça-feira, 22 dez. Buterin,
    num post de seguimento, argumenta que amarrar o consenso
    pós-quântico à leanVM convidaria a atalhos, porque verificar
    a leanVM como deve ser poderia exigir uma segunda
    verificação formal completa do seu verificador noutra
    linguagem. As estimativas de 60–90% de segurança económica
    e de 8,8M ETH contra 14,3M ETH de custo de reversão da
    finalidade mantêm-se as da proposta original; nada foi
    adoptado. (g) **Tan et al. (2026), arXiv 2611.04701v1:**
    ver §13.3.7 — o primeiro estudo empírico do risco de
    miscompilação nos zkVMs (48 de 88 bugs produzem output
    errado no SP1; 46 no Jolt). Pesa na decisão em aberto
    zkVM-vs-circuito à mão do Stage 2 (§13.6). (h) **Sem
    versão nova de zkVM desde a verificação de 5 dez:** a linha
    da Wavect continua a última (SP1 v6.10.0 de 23 out, RISC
    Zero v3.1.0 de 10 nov, OpenVM v2.1.0 de 4 nov; Jolt ainda
    em alpha na main branch); o B3Pay confirma a mesma linha
    até 16 out. A EIP-8291 e a EIP-8425 não registam movimento
    novo nesta ronda. Consequência para o BankProof: a ronda
    99 é a ronda em que o campo deixa de ser só pressa e passa
    a ter números de engenharia verificáveis em três frentes ao
    mesmo tempo — a devnet conjunta com o seu âmbito fechado e
    a sua checklist por fechar, a primeira implementação
    independente da assinatura que o projecto recomenda, e um
    estudo que quantifica o risco de confiar num zkVM. E é a
    ronda que corrige um registo nosso: os 7 740 bytes não
    eram uma invenção da imprensa — eram a versão do rascunho.
    A lista de curvas sob reavaliação não muda; a BN254
    continua a ser a curva marcada como insegura.
    **Actualização da ronda 109 — a checklist anda, o
    lançamento não se confirma, e um banco central entra no
    desenho ZK.** (a) **hegota-devnet-0 (especificação relida
    directamente, 11 dez 2026, 12:37 UTC):** o alvo continua
    sexta-feira 11 dez, mas a página ainda não regista o
    lançamento. O que mudou desde as 02:37 UTC: o EELS#4161
    (EIP-7851 conforme a EIPs#12853) está **fundido** — dos
    dois itens da checklist pré-lançamento da ronda 99 resta
    um, o EELS#4167 (precificação dos bytes de frame da
    EIP-8141 ao floor), ainda aberto, tal como o sys-asm#60;
    o EELS#4084 (contratos de registo PQ da EIP-8483) também
    está fundido (`7feee2ce`); e as imagens de clientes
    publicadas passaram de uma (Lodestar) para **sete EL**
    (geth, besu, nethermind, reth, erigon, ethrex,
    nimbus-eth1) e **quatro CL** (lodestar, prysm, teku,
    ethlambda; nimbus-eth2 continua a apontar para o trunk),
    com builds agendados activados para todos os ramos. O
    test release EELS e a suite Hive continuam pendentes. Ou
    seja: a devnet está montada em imagens, mas às 12:37 UTC
    não há registo primário de que tenha arrancado — o item
    em aberto da ronda 99 fica aberto, com a checklist mais
    curta. (b) **Notas da ACDC #193 publicadas (EIPsInsight,
    11 dez 2026, 09:04, via ethereum-magicians.org — leitura
    directa):** SFI para EIP-8015, EIP-8365 e EIP-8483, com a
    EIP-8483 elevada a headliner da Hegotá; DFI para EIP-7805
    (FOCIL), EIP-8334, EIP-8383 e EIP-8411; EIP-8148 continua
    CFI pendente da decisão sobre validadores 0x01; o
    **PQ-DC fica fora do caminho próximo** e a escolha passa
    a ser PQ-Gasper (depende da leanVM) contra PQ Orbit (sem
    dependência, conjunto de atestadores menor com rotação),
    **os dois em paralelo** com devnets, especificações e
    simulações a informar a decisão; assinaturas XMSS
    reduzidas de 2,2 KiB para 1,8 KiB e, sem agregação
    leanVM, o tamanho dos blocos implica um tecto de
    ~4 mil–16 mil validadores no conjunto de atestadores;
    Emil expressou confiança de que a especificação da leanVM
    pode estar provadamente segura até 31 jan, com o prazo do
    provador incerto; a próxima ACDC fica para 22 dez, 14:00
    UTC, e o fork seguinte chama-se oficialmente Izar. As
    notas chamam ao marco de 11 dez "Hegota DevNet 3,
    targeting consensus-specs Beta 6" — nomenclatura
    diferente da página da hegota-devnet-0; fica registada a
    divergência sem a resolver. (c) **Repositório leanSPHINCS
    (leitura directa, 12:37 UTC):** commit
    e03316dff00781c6e11a9ddaba15d3f6b63a87d5 (era 28e21de),
    116 commits (eram 112), 56 estrelas (eram 52), 8 forks
    (eram 7), e um **directório `audit/` novo na raiz** — a
    auditoria ganhou casa no repositório, mas nenhum auditor
    é nomeado na página lida e o aviso "sob auditoria, não
    usar em produção" mantém-se. Parâmetros e gas inalterados
    (5 646 B; 36 B/32 B; 143 bits SUF-CMA; ≤ 82 952 gas). O
    congelamento de parâmetros apontado a 11 dez continua
    sem confirmação primária nesta ronda. (d) **Segundo
    ecossistema a construir sobre a leanSPHINCS — e a parar
    por causa da auditoria:** Ryun1/improve.blue, issue #76
    (11 dez 2026, 11:27 UTC, leitura directa) propõe
    `leansphincs-verify`, C portátil para um futuro builtin
    Plutus `verifyLeanSphincsSignature` (Cardano), com
    verificador diferencial contra leansphincs-rs e o Python
    de referência e a especificação Lean como árbitro; mas a
    decisão registada na própria issue (11 dez) é a opção A:
    **só abrir quando a especificação estiver estável, depois
    da auditoria** — construir já, manter em draft — porque
    uma mudança de parâmetros invalidaria todos os registos
    contra o commit preso (164608f). É a primeira decisão
    pública de um terceiro a tratar a auditoria como porta,
    e confirma pelo lado de fora o risco de deriva registado
    na ronda 99. A issue cita ainda ≤ 82 988 gas (a figura
    anterior à revisão da ronda 99) como escala — a figura
    velha já circula. (e) **Banca d'Italia, Estudo n.º 98:**
    ver §13.3.7. (f) **Sem movimento novo** localizado nesta
    ronda na proposta SHA3-384 (continua post no X, sem EIP),
    no pq-orbit enquanto EIP (a ACDC confirma-o em paralelo,
    sem número), nem versões novas de zkVM desde a
    verificação de 5 dez. Consequência para o BankProof: a
    ronda 109 troca a pergunta "quando lança?" por uma
    checklist mensurável — um item de spec, um test release
    e uma suite — e acrescenta a primeira arquitectura ZK
    interbancária assinada por autores de banco central,
    com o aviso embutido de que a chave do supervisor é o
    ponto fraco e de que a curva escolhida (BN254) é a que o
    campo marcou insegura dias antes. A lista de curvas sob
    reavaliação não muda; a BN254 continua a ser a curva
    marcada como insegura.
    **Actualização da ronda 119 — a checklist fecha, o
    lançamento continua sem registo, e a auditoria ganha
    âmbito escrito.** (a) **hegota-devnet-0 (especificação
    relida directamente, 11 dez 2026, 22:37 UTC):** desde as
    12:37 UTC fecharam os três itens que a ronda 109 listava
    como pendentes do lado EL — o EELS#4167 (bytes de frame ao
    floor) está **fundido**, o EELS#4175 (leanSPHINCS conforme
    o repositório e remoção do verificador P256) está
    **fundido**, e o **test release EELS foi publicado**
    (`tests-hegota-devnet@v0.1.0`, 11 dez, `58942c65`,
    substitui a v0.0.0). A EIP-8141 ficou **congelada** em
    `2a8d5a46` (PR-12912 fundido a 11 dez): leanSPHINCS presa
    ao commit e03316d do repositório (5 646 B, chave pública
    36 B, 21 200 gas), verificador `0x81a2` P256 removido,
    restando os verificadores de protocolo `0x81a1`
    (secp256k1) e `0x81a3` (leanSPHINCS). As imagens CL
    publicadas passaram a cinco (lodestar, nimbus-eth2,
    ethlambda, teku, prysm; silver pronta, wiring da imagem
    pendente) e a checklist regista **cinco CL a passar**
    (lodestar, nimbus-eth2, ethlambda, teku, silver), com os
    EL ainda a alinhar-se à v0.1.0. O que resta aberto:
    sys-asm#60 (contratos de registo da EIP-8483, bytecode já
    idêntico ao da EIP e ao do EELS#4084), a corrida Hive
    v0.1.0 (suite fundida, corrida pendente), o número final
    do opcode da EIP-7851 (`0xA7` provisório, ratificação na
    ACDE #251 a 17 dez) e tooling menor (dora#968,
    eth2-val-tools#2, checkpointz#265, generator#358). E,
    decisivo: **a página continua a dizer "launch target:
    Friday 2026-12-11" sem registar lançamento** — às 22:37
    UTC do próprio dia-alvo não há registo primário de que a
    devnet tenha arrancado. O item em aberto das rondas 99 e
    109 fica aberto pela terceira leitura, agora com a
    checklist quase toda verde: o que falta já não é código
    de especificação, é o acto de lançar e a corrida de
    testes. (b) **Âmbito da auditoria leanSPHINCS lido
    (directório `audit/`, leitura directa, 22:37 UTC):** um
    único ficheiro, `audit-scope.md`. O âmbito cobre a
    especificação (`formal/Scheme/`), o modelo de segurança
    (`formal/Model/`), os teoremas principais
    (`formal/Statements/`), as provas (`formal/Proof/`, com
    AxiomsCheck/StatementsCheck e testes de resposta
    conhecida), o verificador EVM (`evm/src/LeanSphincs.sol`
    e o gerador `evm/gen.py`) e a referência Python
    (`evm/sphincs.py`, vectores que ligam a especificação
    Lean ao verificador). Nove perguntas, entre elas: o jogo
    Lean é uma instanciação correcta de SUF-CMA?; o modelo de
    permutação aleatória é sólido e comum para esponjas?;
    que evidência justifica instanciar com Keccak-f[1600]?; a
    margem aguenta degradação da Keccak-f[1600]?; os
    enunciados provam probabilidade de falsificação
    ≤ q/2^143 dentro dos limites de assinatura (340 000 /
    32 610 000, que a aplicação tem de impor)?; há hipóteses
    não provadas ou axiomas não-padrão?; o verificador EVM é
    fiel à especificação? E uma **exclusão expressa**: como
    adversários multi-chave (multi-utilizador) e quânticos
    afectam a segurança fica para módulos separados — ou
    seja, a auditoria em curso não responde à pergunta
    quântica, que é a razão de ser do esquema; responde se a
    prova Lean diz o que afirma dizer. Nenhum auditor é
    nomeado no ficheiro lido. (c) **Repositório leanSPHINCS
    (leitura directa, 22:37 UTC):** commit
    e9adf0ecee3dc882338184d07468be80b3353466 (era e03316d),
    123 commits (eram 116), 61 estrelas (eram 56), 10 forks
    (eram 8); parâmetros e gas inalterados (5 646 B; 36 B/32 B;
    143 bits SUF-CMA; ≤ 82 952 gas); aviso "sob auditoria"
    mantém-se. Nota de deriva: a EIP-8141 congelada prende a
    leanSPHINCS ao commit e03316d, mas o repositório já vai
    em e9adf0e — a especificação normativa continua a mexer-se
    depois de presa pela EIP, exactamente o risco que a
    decisão do improve.blue #76 (ronda 109) precificou. O
    congelamento de parâmetros continua sem confirmação
    primária: o que há é um pin na EIP, não um freeze
    declarado. (d) **Sem movimento novo** localizado nesta
    ronda na proposta SHA3-384 (continua sem EIP), no pq-orbit
    enquanto EIP, nem versões novas de zkVM desde a
    verificação de 5 dez; a tabela CSP está inalterada pela
    sétima leitura seguida (§13.3.7). Consequência para o
    BankProof: a ronda 119 separa três coisas que a pressa
    mistura — especificação congelada por pin (EIP-8141),
    parâmetros congelados por declaração (não confirmado) e
    auditoria com âmbito escrito mas sem auditor nomeado e
    sem a pergunta quântica. Para a Stage 2, a lição é a do
    `audit-scope.md`: escrever as perguntas e as exclusões
    antes de escolher o sistema, incluindo a pergunta que a
    auditoria não vai responder.
    **Actualização da ronda 129 — o alvo passa sem registo, e
    os parâmetros voltam a abrir-se em menos de duas horas.**
    (a) **hegota-devnet-0 (especificação relida directamente,
    12 dez 2026, 07:37 UTC):** a página continua a dizer
    "launch target: Friday 2026-12-11" e continua **sem
    registo primário de lançamento** — agora já na manhã
    seguinte ao dia-alvo, quarta leitura seguida (rondas 99,
    109, 119 e 129) sem esse registo. A checklist está como
    a ronda 119 a deixou: EIP-8141 congelada em `2a8d5a46`
    (leanSPHINCS presa a e03316d), `tests-hegota-devnet@
    v0.1.0` publicado, cinco CL a passar (lodestar,
    nimbus-eth2, ethlambda, teku, silver) com os EL a
    alinhar-se, e abertos sys-asm#60, a corrida Hive v0.1.0,
    o opcode final da EIP-7851 (`0xA7` provisório, ACDE #251
    a 17 dez) e tooling menor (generator#358, dora#968,
    eth2-val-tools#2, checkpointz#265). O que a ronda 129
    acrescenta não é progresso da checklist: é o calendário
    a passar por ela. Um alvo que passa sem registo nem
    nova data é, para quem lê de fora, indistinguível de
    derrapagem — a lição para o BankProof mantém-se: o
    artefacto que conta é o registo datado e verificável.
    (b) **leanSPHINCS: proposta de hashes de 20 bytes (PR
    #90, kevaundray, aberto 11 dez 2026, 21:01 UTC; leitura
    directa do PR e da QuantumCrypto.dev, 11 dez).** Menos
    de duas horas depois de o PR-12912 fundir (19:07 UTC) e
    prender a EIP-8141 à versão de hashes de 18 bytes, o
    PR #90 propõe `N = 20` bytes: FORS `k=17, a=10`,
    WOTS+C `v=40, w=16, T=375`, mensagem de 40 B,
    **159 bits** de segurança SUF-CMA de utilizador único
    (eram 143), assinatura de **6 732 B** (+1 086 B, +19%;
    eram 5 646 B), chave pública de 40 B (eram 36 B),
    limites de vida útil de **89 600 / 6 930 000**
    assinaturas (eram 340 000 / 32 610 000 — quedas de
    ~74% e ~79%), verificador EVM ≤ 91 074 gas quente
    (eram ≤ 82 952) com floor de calldata de 459 672 gas.
    A revisão de TomWambsgans (11 dez) apanhou figuras de
    18 bytes obsoletas no `audit-scope.md` e em comentários
    das provas; foram corrigidas no PR, que **continua por
    fundir**: a main lida às 07:37 UTC continua nos 18
    bytes (5 646 B, 143 bits, ≤ 82 952 gas), commit
    ed97c8c, 124 commits, 61 estrelas, 12 forks, aviso
    "sob auditoria" mantém-se. Fundir o #90 dessincronizaria
    outra vez a EIP-8141, sem PR de EIP correspondente
    localizado. Ou seja: o "congelamento" da ronda 119 era
    um pin, e a margem de segurança continua a ser
    negociada em aberto — com o preço explícito em tamanho
    de assinatura e em rotação de chaves. Para a Stage 2 do
    BankProof, é o mesmo aviso da ronda 119 com números:
    não benchmarkar como estável um sistema cujos parâmetros
    ainda têm um PR aberto a mudá-los, e registar o custo
    total da margem (bytes e limites de uso), não só os bits.
    (c) **Sem movimento novo** localizado nesta ronda na
    proposta SHA3-384 (continua sem EIP), no pq-orbit
    enquanto EIP, nem versões novas de zkVM desde a
    verificação de 5 dez; a tabela CSP está inalterada pela
    oitava leitura seguida (§13.3.7) e o rastreador
    ethproofs mexeu-se por ruído de janela (§13.3.6).
    **Actualização da ronda 139 — discussão nova no PR #90,
    incentivo novo a provas verificadas por máquina, e um
    exemplo de produção não registado.** (a) **PR #90
    (releitura directa, 12 dez 2026, 17:37 UTC): continua por
    fundir** — a main lida hoje está no commit `a6d1db6`,
    127 commits (eram `ed97c8c`, 124), 61 estrelas, 12 forks,
    parâmetros inalterados nos 18 bytes (5 646 B, 143 bits,
    ≤ 82 952 gas, aviso "sob auditoria"). A discussão
    mexeu-se a 12 dez: kevaundray contrapropõe a tag de
    contexto `leanSPHINCS:160-v1` à `leanSPHINCS:5+5+18`
    sugerida por TomWambsgans a 11 dez, e asn-d6 publica os
    limites de vida útil a bits reduzidos — a 144 bits,
    842 300 (standard) / 88 970 000 (automated); a 128 bits,
    3 343 000 / 454 300 000; a 100 bits, 18 860 000 /
    3 114 000 000 — contra 89 600 / 6 930 000 a 159 bits,
    com um branch de provas Lean 4 ligado. Ou seja, o preço
    da margem continua a ser negociado em três moedas:
    bytes de assinatura, limites de uso e agora a própria
    tag de domínio. (b) **hegota-devnet-0 (especificação
    relida directamente, 17:37 UTC):** continua "launch
    target: Friday 2026-12-11", sem registo primário de
    lançamento nem nova data — quinta leitura seguida sem
    esse registo (rondas 99, 109, 119, 129, 139), checklist
    inalterada (sys-asm#60 aberto, corrida Hive v0.1.0
    pendente, opcode EIP-7851 provisório). Ausência repetida
    não é facto novo; fica registada como estado. (c)
    **GenLayer/ethpq (Mempool Brief, 11 dez 2026, leitura
    directa):** a GenLayer Foundation comprometeu
    1 000 000 GEN para investigação pós-quântica da Ethereum
    via ethpq.org — provas verificadas por máquina,
    assinaturas menores e prova/verificação mais baratas;
    pagamentos proporcionais ao crédito, tecto de 10% por
    conta, GEN ainda sem negociação (sem valor em dólares
    hoje), registo ainda por abrir. O ethpq listava a
    10 dez 1 179 resultados fundidos de 202 contribuidores
    em seis tracks e declara não ter afiliação com a
    Ethereum Foundation. Para o BankProof é o modelo de
    incentivo oposto ao da auditoria fechada: crédito
    público por artefacto verificável — com a ressalva de
    que o prémio é um token por lançar. (d) **Bitso —
    exemplo de produção não registado nas rondas anteriores
    (página de ajuda modificada a 9 dez 2026, 19:49; leitura
    directa hoje):** certificado mensal de "prova de
    solvência" zk-SNARK via Proven, publicado em contrato
    na Ethereum, cobrindo só BTC e ETH; o certificado inclui
    a árvore de Merkle dos passivos (raiz, folha e código de
    conta para o cliente conferir a inclusão) e a empresa
    afirma que o estado "Solvent" significa prova auditada
    e aceite por auditor externo — auditor não nomeado na
    página lida. Regista-se a **descrição do mecanismo**,
    não uma afirmação sobre a solvência de qualquer
    instituição: cobertura parcial de activos, cadência
    mensal e auditor por nomear são exactamente os limites
    que o §13.5 já cataloga. (e) Sem movimento novo
    localizado na proposta SHA3-384 (continua sem EIP), no
    pq-orbit enquanto EIP, nem versões novas de zkVM desde
    5 dez; tabela CSP inalterada pela nona leitura (§13.3.7).
    **Actualização da ronda 149 — uma terceira arquitectura
    de assinatura, e o calendário do consenso.** (a)
    **E-SHRINCS (Ethereum Magicians, tópico 30740, 12 dez
    2026; leitura directa do texto primário, 13 dez 03:37
    UTC):** proposta de contas pós-quânticas para a camada
    de execução que combina uma chave-raiz leanSPHINCS
    imutável e sem estado com **uma** chave efémera WOTS+C
    rotativa por cadeia (Keccak-256 em tudo), adaptando o
    SHRINCS de Nick & Kudinov do modelo UTXO do Bitcoin ao
    modelo de contas da Ethereum. Números do autor: payload
    de autenticação de **606 B** (EOA nativa, L1, `w=16`) ou
    352 B (L2, `w=256`), contra **7 812 B** da leanSPHINCS
    pura da EIP-8504 e 65 B do ECDSA; 209–391 payloads por
    blob EIP-4844 contra 16; transferência ETH a 55 624 gas
    (preços de Amesterdão assumidos) contra 516 808 no modo
    SPHINCS; estado por conta de um slot de 32 B mais um
    trinco único de 34 B. A recuperação é incondicional por
    uma transacção `MODE_SPHINCS` (queda, RBF, reorg, perda
    de aparelho), e a segurança da chave de uso único assenta
    em apagar duravelmente o segredo gasto **antes** de
    difundir — o autor enumera as cinco condições que teriam
    de coincidir para haver reutilização. Há patches de
    prova de conceito para go-ethereum (~2 200 SLOC de
    produção), Rabby Wallet e Viem; não é EIP, não foi
    adoptada, e a camada de consenso fica expressamente fora
    do âmbito. Para o BankProof, o interesse é o padrão de
    desenho, não a assinatura em si: **caminho barato com
    estado mínimo mais caminho caro sem estado como
    recuperação** — o análogo, na prova de passivos, de uma
    atestação frequente leve ancorada numa prova completa
    rara, desde que a âncora não dependa do estado que pode
    falhar. (b) **PQ-CL Breakout #9 (11 dez 2026; notas no
    Ethereum Magicians, leitura directa):** pq-devnet-2 a
    correr com 186 nós na especificação mais recente, Waggle
    com problemas em nós lentos (proposta: anunciar só a 4–6
    pares por ronda em vez de ~180); acordo para **congelar
    a semântica da API do contrato de registo até
    terça-feira**, com as duas opções (campos no contrato
    vs. EIP-8148) documentadas antes da decisão; mais
    recursos para o pq-orbit, com decisão apontada à ACDC de
    **22 dez** e devnet antes disso; planeadas a PQDevNet5
    (Gasper) e a PQDevNet6 (Orbit) para a semana seguinte,
    mantendo ~65 000 validadores de teste. Ou seja, o
    caminho de consenso pós-quântico continua a ser uma
    escolha entre dois desenhos com data de decisão, não um
    facto consumado — registar como calendário, não como
    resultado. (c) **Sem mudança:** PR #90 da leanSPHINCS
    continua por fundir (busca e resumo diário de 13 dez;
    sem leitura primária nova do PR nesta ronda);
    hegota-devnet-0 relida directamente às 03:37 UTC —
    continua "launch target: Friday 2026-12-11", sem registo
    primário de lançamento nem nova data, sexta leitura
    seguida (rondas 99, 109, 119, 129, 139, 149), checklist
    inalterada (sys-asm#60 aberto, corrida Hive v0.1.0
    pendente); rastreador ethproofs relido ao vivo — 401 400
    slots, 75,8% abaixo de 10 s, 310 580 provas, 304 393
    elegíveis (98%), os mesmos 8 provadores avaliados e 3
    elegíveis: ruído de janela, como nas rondas anteriores.
    **Actualização da ronda 159 — o que uma prova diária
    prova, e o que não prova; regras de rotação.** (a)
    **Backpack/OtterSec, dissecado por fonte independente
    nova:** Armani Ferrante afirmou no Bankless de 7 dez
    2026 que qualquer pessoa pode provar independentemente
    a solvência da Backpack a partir da sua prova ZK
    diária (construída com a OtterSec); a Alphaday
    (análise lida directamente a 13 dez 09:14 UTC, com as
    seis fontes que cita) separa os dois lados do livro.
    O lado criptográfico é o dos **passivos**: o código
    aberto PoRv2 prova que os saldos dos utilizadores
    somam um total e que nenhum saldo líquido é negativo,
    e a própria OtterSec declara o limite — não pode
    garantir que todos os utilizadores foram incluídos na
    análise ZK, sendo para isso que serve a verificação de
    inclusão de cada utilizador na árvore de Merkle. O
    lado dos **activos** não é provado pela ZK: é a soma
    que a própria empresa faz das carteiras listadas na
    sua página de reservas, conferível nos exploradores.
    Verificação primária nesta ronda: o servidor
    verificador da OtterSec marca a prova de 13 dez 2026
    00:20 UTC como válida (PoRv2 v1.4.4, verificada
    01:11 UTC), sob o título "Proof of Liabilities", com
    total de **US$ 384 228 928,87** — dos quais BP, o
    token próprio, US$ 125 018 607,58 a US$ 0,60824; a
    página de reservas do mesmo dia, segundo a Alphaday,
    declara reservas de US$ 384 845 070,78 contra saldos
    de clientes de US$ 383 933 527,29 (rácio 100,24%),
    com o BP a **32,56%** das reservas declaradas e a
    100,00% do BP devido a clientes. Os dois totais de
    passivos (prova ZK vs. página) diferem em cerca de
    US$ 295 mil sem explicação localizada nesta ronda —
    registado como discrepância por esclarecer, não como
    conclusão. A segunda camada invocada na entrevista
    (comités de validadores de execução e custódia, esta
    em MPC) é fechada — reguladores e parceiros de
    segurança, não o público — e a rede aberta de
    validadores continua listada como trabalho futuro na
    página da empresa. Para o BankProof, é a ilustração
    de produção mais nítida até agora da regra do §13.5:
    **prova de passivos ≠ prova de solvência**; quem lê o
    selo "verificado" sem separar os lados lê mais do que
    a criptografia afirma, e a composição das reservas
    (um terço em token próprio) é um facto de risco que
    nenhum rácio, sozinho, mostra. Nenhuma afirmação aqui
    sobre a solvência da instituição — apenas o que cada
    artefacto prova e o que fica por provar. (b)
    **ERC-8553, actualização de 12 dez 2026** (alextitonis,
    Ethereum Magicians, tópico 30693, post 19; leitura
    directa): após revisão contra o rascunho ERC-8373
    (resolução terminal), duas regras entram no rascunho
    (commit f0061f7) — se a resolução no ponto de âncora
    não estiver `in_force` (incluindo inverificável), o
    verificador **ignora** o anúncio e não pode conferir
    a assinatura companheira contra um vínculo anterior
    (sem recurso ao antecessor); e "não anunciado"
    descreve só a evidência — ausência ou inverificabilidade
    do anúncio não é permissão para continuar a assinar,
    a segurança do assinante assenta no seu próprio
    registo (nunca assinar duas vezes). O autor nota o
    contraste com o E-SHRINCS da ronda 149: ambos encadeiam
    chaves WOTS+C, mas a recuperação difere — raiz
    leanSPHINCS sem estado (E-SHRINCS) contra recuperação
    de conta iniciada pela carteira, diferida e cancelável
    pela cadeia antiga (ERC-8553). Para o BankProof, as
    duas regras transcrevem-se directamente para rotação
    de chaves de atestação: vínculo revogado ou
    inverificável nunca faz recuar para a chave anterior,
    e silêncio do registo nunca autoriza continuar a
    atestar. (c) **Sem mudança:** hegota-devnet-0 relida
    directamente às 09:14 UTC — continua "launch target:
    Friday 2026-12-11", sem registo primário de lançamento
    nem nova data, sétima leitura seguida (rondas 99, 109,
    119, 129, 139, 149, 159); checklist inalterada
    (sys-asm#60 aberto, corrida Hive v0.1.0 pendente).
    Rastreador ethproofs não relido nesta ronda.
    **Actualização da ronda 169 — engenharia antes de
    slogans.** (a) **Fonte independente nova:** Pigfox,
    "Proof of solvency needs better engineering, not better
    slogans" (12 dez 2026; leitura directa 13 dez 14:14
    UTC). Tese: a prova de solvência é um controlo
    estreito; falha antes da criptografia se a fronteira
    contabilística estiver errada. Exige declaração precisa
    de âmbito de activos (controlados vs. onerados,
    emprestados, em ponte, dados em garantia), âmbito de
    passivos (saldos, levantamentos pendentes, linhas
    internas, défices de margem, recebíveis de afiliadas,
    obrigações fora da cadeia ligadas a fundos de
    clientes), momento de medição (altura de bloco,
    instante, fonte de preços) e fronteira de entidade
    (entidades jurídicas e carteiras dentro da prova).
    Formato útil: balanço por categorias — activos L1
    nativos sob controlo directo, stablecoins sob controlo
    directo, custódia qualificada, garantia noutro lugar,
    recebíveis de afiliadas; passivos de clientes,
    levantamentos pendentes, défices de margem, crédito
    institucional, contas operacionais — com provas por
    categoria, para um total único não esconder classes de
    risco distintas. Folha de passivos proposta:
    `H(domain || user_id_commitment || asset_id ||
    balance_minor_units || salt)`, com separação de domínio
    entre activos/versões, unidades menores contra deriva
    de arredondamento, identificador comprometido e regras
    determinísticas publicadas para reprodução da raiz;
    rupturas típicas: excluir contas dormentes/restritas,
    construir a árvore de réplicas atrasadas face ao livro
    de levantamentos, reutilizar sais, saldos negativos
    sem tratamento claro. Verificação do utilizador com
    entradas brutas, não só um visto verde na aplicação.
    ZK melhora privacidade e compressão da verificação,
    não corrige contabilidade fraca: prova privada sobre
    passivos incompletos continua incompleta. Controlo de
    activos ≠ conhecimento de endereços: mensagens
    assinadas ligadas a instante e identificador de
    declaração, separação hot/cold/custódia de terceiros,
    sinais de janela (entradas antes e saídas depois da
    atestação, stablecoins emprestadas perto da janela,
    reutilização de endereços entre entidades). Gestão de
    chaves e levantamentos como controlos de primeira
    classe, com métricas publicáveis (% em cold storage,
    maior exposição a um assinante, tempos de
    levantamento, ajustes manuais por semana, atraso de
    reconciliação). Garantia contínua em vez de foto:
    raízes frequentes versionadas com histórico arquivado,
    séries de 90 dias de composição e cobertura por
    activo, alertas de movimentos e mudanças de endereços,
    documentação pública de passivos excluídos.
    Para o BankProof, é a lista de verificação de
    engenharia que traduz o §13.5 para requisitos
    testáveis: categorias antes de totais, fronteira
    declarada, folha com domínio e unidades menores,
    entradas brutas para o cliente, série histórica —
    sem nenhuma afirmação sobre a solvência de qualquer
    instituição nomeada. (b) **Sem mudança:**
    hegota-devnet-0 relida directamente às 14:14 UTC —
    continua "launch target: Friday 2026-12-11", sem
    registo primário de lançamento nem nova data, oitava
    leitura seguida (rondas 99, 109, 119, 129, 139, 149,
    159, 169); checklist inalterada (sys-asm#60 aberto,
    corrida Hive v0.1.0 pendente). ERC-8553/E-SHRINCS sem
    actividade nova nas buscas (última actividade 12 dez
    em ambos os tópicos).

    **Actualização da ronda 179 — a mesma prova, dois
    veredictos; e zkTLS autentica origem, não completude.**
    (a) **Avaliadores divergem sobre a prova diária**
    (fontes novas nos docs, leitura directa 13 dez 2026
    19:15 UTC). YieldScope, "Backpack Exchange Review
    2026" (dados da plataforma 13 dez 2026, auto-sync):
    nota C, 3 de 5 critérios — aprova regulação, prova de
    reservas e levantamento flexível; reprova fundo de
    seguro e histórico. Regista prova diária zk-SNARK
    desde ago/2025 (PoRv2, spot/margem/PnL, código aberto)
    e descreve-a como "independentemente verificada" pela
    OtterSec — formulação mais forte do que a fonte
    primária sustenta (ronda 159: sistema desenvolvido em
    parceria com a empresa; o verificador prova soma e
    não-negatividade dos passivos, sem garantir inclusão
    de todos; activos são soma da própria empresa).
    TraderIndicators, "Is Backpack Exchange Safe?"
    (revisto em 12 dez 2026 quanto a licenças, propriedade,
    renomeações, fechos e incidentes; última verificação
    completa de taxas e outros números em 21 ago 2026):
    nota B, 75/100 — e, no campo prova de reservas,
    "No standard proof of reserves publication". As duas
    páginas não podem estar ambas certas na mesma
    definição: ou "padrão" exige um formato que a prova
    diária não cumpre (a página não define o termo), ou o
    campo está desactualizado face à própria revisão de
    12 dez. Para o BankProof, é o problema da ronda 169
    visto do lado do leitor: sem enunciado preciso do que
    a prova afirma (lados, âmbito, cadência, verificador,
    independência), dois avaliadores razoáveis classificam
    o mesmo artefacto de formas opostas — e um selo sem
    enunciado não é verificável. (b) **O que está atrás da
    prova: backstop não divulgado** (YieldScope, ibid.,
    citando Tekedia e CoinLedger — fontes citadas não
    lidas directamente nesta ronda, valores por verificar
    na fonte primária): fundo de seguro interno de
    tamanho não divulgado e não auditado; em 10 out 2025,
    num flash crash com US$ 181,6 mi de liquidações
    segundo a fonte, depósitos novos de utilizadores
    teriam sido aplicados automaticamente a cobrir saldos
    negativos de outros (socialização de perdas), com a
    empresa a declarar-se solvente a 100,89% de reservas
    na altura. Registado como alegação de fonte secundária,
    sem afirmação sobre a solvência da instituição. A
    lição de desenho é independente do caso: uma prova de
    passivos de clientes não diz nada sobre a regra de
    alocação de perdas quando saldos ficam negativos, nem
    sobre o tamanho do colchão que absorve o défice —
    no BankProof, a regra de socialização (quem paga,
    em que ordem, com que tecto) e o fundo que a sustenta
    têm de ser parte do objecto de prova publicado, não
    uma nota de rodapé descoberta num incidente.
    (c) **ZKSL: zkTLS + zkVM para PME brasileiras**
    (Oliveira, nov/2025, Zenodo, versão 1.0; leitura
    directa das secções 1–3). Construção: extracção
    autenticada de dados off-chain via zkTLS (prova de
    que a resposta HTTPS veio do servidor certificado,
    sem cooperação do servidor), cálculo de score dentro
    de zkVM, atestação como token soulbound ERC-5192 com
    expiração; aplicação alegada a PME brasileiras com
    dados da Receita Federal/gov.br, e alegação de
    redução de colateral de 150% para 50% com incumprimento
    abaixo de 5% — números do autor, autopublicados, sem
    revisão por pares localizada e não verificados nesta
    ronda. O próprio modelo de ameaças concede os limites
    que importam aqui: autoridades de certificação são
    confiadas; um fornecedor de dados comprometido pode
    servir respostas maliciosas (não pode forjar a
    assinatura da CA, mas pode mentir no conteúdo); e
    nada na construção impede divulgação selectiva — o
    utilizador escolhe a sessão, a conta e o momento que
    prova. Ou seja: zkTLS prova **origem e integridade
    de transporte**, não completude nem verdade do dado
    de origem — o mesmo buraco de completude da prova de
    passivos (docs/07), agora na ingestão. Para o
    BankProof, zkTLS é candidato para trazer dados de
    sistemas legados para dentro do circuito sem API do
    banco, mas só com as três amarras que a ZKSL não
    fecha: compromisso prévio com o conjunto completo de
    contas/fontes, frescura e anti-repetição da sessão, e
    responsabilidade identificável de quem serve o dado.
    (d) **Sem mudança:** hegota-devnet-0 relida
    directamente às 19:15 UTC — continua "launch target:
    Friday 2026-12-11", sem registo primário de lançamento
    nem nova data, nona leitura seguida (rondas 99, 109,
    119, 129, 139, 149, 159, 169, 179); checklist
    inalterada (sys-asm#60 aberto, corrida Hive v0.1.0
    pendente).

    **Actualização da ronda 189 — a fonte primária corrige
    o rótulo; zkTLS convence só a testemunha; a regulação
    não nomeia ZK.** (a) **Tekedia lida directamente**
    (14 out 2025; item em aberto da ronda 179 fechado):
    confirma US$ 181,6 mi de liquidações (US$ 71,8 mi em
    perpétuos SOL), depósitos novos aplicados a "equidade
    não liquidada" e activos da plataforma de US$ 425 mi
    contra US$ 421 mi de utilizadores (100,89% declarados
    na altura) — mas o mecanismo descrito é a liquidação
    da **própria** equidade negativa do utilizador
    liquidado (fundo de seguro cobre primeiro; depósito
    antes da liquidação final é alocado ao défice;
    enquadramento non-recourse do CEO), não a cobertura
    dos saldos negativos de outros com depósitos de
    terceiros, como o rótulo "socialização de perdas" da
    ronda 179 sugeria. Cascata de liquidação registada:
    livro de ordens 99,82%, market makers 0,18%,
    auto-deleveraging 0% no episódio. (b) **Fonte que
    contesta o rótulo** (Phemex News, 21 out 2025,
    conteúdo de terceiros com disclaimer próprio):
    investigação da empresa concluída a afirmar que não
    houve perdas socializadas nem clawbacks, com plano de
    compensação (contas spot-futures abaixo de 5x e
    empréstimos BTC auto-liquidados compensados por
    inteiro; acima de 5x, parcial; 50% das taxas de
    liquidação devolvidas). Divergência de data por
    resolver (10 out na Tekedia/YieldScope, 11 out na
    Phemex — plausivelmente fuso, não verificado). Sem
    afirmação sobre a solvência da instituição. Lição
    reforçada: o objecto de prova tem de publicar a regra
    de alocação de perdas com vocabulário definido —
    "socialização", "equidade não liquidada" e
    "compensação" descrevem três desenhos diferentes, e
    sem definições o leitor não distingue qual vigora.
    (c) **zkTLS é verificador designado** (TLSNotary,
    17 jun 2026, leitura directa; fonte nova nos docs):
    cliente e servidor partilham a chave simétrica, logo
    uma sessão só do provador é forjável como uma captura
    de ecrã; é preciso uma testemunha **durante** a
    sessão, e a prova convence só quem participou —
    quem está fora não exclui conluio testemunha–provador.
    O artefacto portátil é uma **atestação assinada** pelo
    notário (verificador delegado, cego ao conteúdo via
    MPC); o ZK garante divulgação selectiva fiel ao
    compromisso, não que a sessão foi genuinamente
    testemunhada. Mitigações nomeadas: correr o próprio
    verificador (não portátil), um notário reputado,
    M-de-N notários independentes, notários com stake
    slashável. Para o BankProof, isto fecha a quarta
    amarra da ronda 179: usar zkTLS na ingestão sem
    nomear quem testemunha (e quantos, com que
    responsabilidade) troca o buraco de completude por um
    buraco de testemunha — a confiança não desaparece,
    muda de sítio, e tem de ser declarada no enunciado.
    (d) **Regulação de stablecoins sem ZK nomeado**
    (OCC Bulletin 2026-50, 21 out 2026, leitura directa;
    guia Orochi, dez/2026, fornecedor): regra final que
    implementa o GENIUS Act (promulgado 18 jul 2025),
    eficaz 18 jan 2027, novo 12 CFR 15 com activos de
    reserva, resgate, gestão de risco, auditorias/
    relatórios/supervisão, custódia e backstop de capital
    e operacional; BSA/AML/OFAC ficam para rulemaking
    separado. Segundo o guia, o regime exige reservas
    ≥1:1, composição mensal pública, exame por firma de
    contabilidade registada e certificação CEO/CFO —
    nenhum dos regimes (GENIUS/MiCA) nomeia tecnologia de
    prova. A tabela do guia ordena as camadas: atestação
    do contabilista (verificação legal dos livros),
    árvore de Merkle de passivos, feed de oráculo e prova
    ZK de reservas (regra sobre dados comprometidos, a
    cada actualização) — com o limite honesto de que a ZK
    não prova que um saldo bancário comprometido
    corresponde aos registos do banco. Para o BankProof:
    o desenho vendável ao supervisor é prova contínua
    **entre** atestações periódicas, com a atestação a
    ancorar a verdade dos dados de origem — não a
    substituição da auditoria pela matemática.
    (e) **Sem mudança:** hegota-devnet-0 relida
    directamente — continua "launch target: Friday
    2026-12-11", sem registo primário de lançamento nem
    nova data, décima leitura seguida (rondas 99–189);
    checklist inalterada (sys-asm#60 aberto, corrida Hive
    v0.1.0 pendente).

## 13.6 Stage 2 — zero-knowledge privacy (v0.3 target; council decision 2026-12-09)

Stage 1 (shipped in v0.2) is k-anonymity by groups of 16 with a per-snapshot
permutation (see docs/04): it bounds, but does not eliminate, the
neighbour-balance leak of an inclusion proof. Stage 2 removes the leak with
zero-knowledge proofs and is the v0.3 target. The system is NOT fixed: the
candidates are Pedersen commitments + Bulletproofs, or a STARK. The choice is
made only after a benchmark on the verifier hardware (proving time,
verification time, proof size at the 12,400-account demo scale and at
production scale); the benchmark decides, not a preference stated in advance.
A system built on BN254 pairings is excluded by the Ethereum Foundation's
06/12/2026 insecurity notice for that curve (see §13.5, point 14). Until
Stage 2 ships, every claim about the privacy of an inclusion proof must name
Stage 1 and its limit.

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
    anunciado a 23 nov 2026; recebido a 22 nov 2026, aprovado
    a 23 nov 2026; CC BY. Resumo lido directamente na página
    do ePrint a 10 dez 2026 (ronda 79, via navegador); o PDF
    continua bloqueado pelo Cloudflare Turnstile. Autores e
    afiliações confirmados: Zhou, Cai, Chen e Kan (Fudan),
    Zhang (HKUST).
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
    verificação formal (prova verificada por máquina) da expansão de bytecode do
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
53. OpenVM v2.1.0 (2026). Verificador STARK com prova verificada por máquina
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

## Bibliografia — adições, ronda de pesquisa 79 (10 dez 2026)

62. Ethereum Foundation (2026). leanSPHINCS — repositório
    `ethereum/lean-sphincs` (criado a 7 dez 2026; leitura
    directa do README a 10 dez 2026, 06:38 UTC): esquema de
    assinaturas sem estado baseado em hashes, derivado do
    SLH-DSA, WOTS+C e Keccak-256; especificação normativa em
    Lean 4 com prova de segurança; FORS k=16, a=10, hipertree
    h=18+5+5, WOTS+C v=36, w=16, T=340; 143 bits SUF-CMA no
    modelo da permutação aleatória; assinatura de 5 646 bytes;
    chave pública de 36 bytes, semente secreta de 32 bytes;
    mensagem de 36 bytes; execução em EVM ≤ 82 109 gas;
    piso de calldata de 390 040 gas (após Glamsterdam);
    limites de 340 000 / 32 610 000 assinaturas. Aviso do
    repositório: sob auditoria, pode mudar por razões de
    segurança, não usar em produção.
63. Crypto Briefing (2026). "Ethereum Foundation publishes
    leanSPHINCS post-quantum signature spec", 9 dez 2026,
    21:56 UTC — leitura directa. Regista a publicação e a
    formalização em Lean 4, mas inverte os números: escreve
    assinaturas de ~7 740 bytes, ~27% menores do que a versão
    da EIP-8141, quando 5 646 é que é ~27% menor do que
    7 740 (número primário no repositório, confirmado pela
    CryptoNews e pelo resumo da ACDT #106). Citado com a
    correcção.
64. CryptoNews (2026). "Ethereum Foundation Publishes
    Post-Quantum Signing Spec", 10 dez 2026, 05:22 UTC:
    repositório com especificação em Lean 4, código Python
    para criar assinaturas e verificação em EVM; assinatura de
    5 646 bytes, ~27% menos do que os 7 740 bytes da versão
    que a EIP ainda referencia; auditorias a começar a 10 dez
    (Trent Van Epps). Citado via resultado de pesquisa.
65. All Core Devs — Testing (ACDT) #106, 7 dez 2026
    (ethereum-magicians.org): congelamento suave das duas
    especificações até ao fim do dia; XMSS de camada única;
    144 bits de segurança; assinatura de ~5,7 KB; retirada
    da FOCIL (EthLabs, 3 dez) e da EIP 7709; EIPs essenciais
    8298, 8151 e 8163; lançamento em março com mainnet em
    abril em discussão. Citado via resultado de pesquisa.
66. Aviatrix Threat Research (2026). "Anthropic Blocks
    AI-Assisted Cryptanalysis Amid ECC Weakness Fears",
    9 dez 2026 — leitura directa: a Anthropic actualizou as
    políticas de uso para bloquear a criptanálise assistida
    por IA no Claude Opus 5.5, Fable 5.2 e Mythos 5.2,
    proibindo o desenvolvimento de novos ataques contra
    algoritmos criptográficos largamente usados e os seus
    fundamentos matemáticos; o Chrome deixa de confiar em
    chaves de AC em ECDSA P-256 a partir de março de 2027.
67. FireCompass (2026). Kulkarni, S., "Crypto Weaknesses &
    Post-Quantum Migration: Inventory First", 9 dez 2026 —
    leitura directa: as seis afirmações da declaração conjunta
    de 5 dez; aviso da NSA PP-26-4956; declaração do NIST de
    3 dez (confiança nas normas pós-quânticas; calendário de
    descontinuação revisto e mais agressivo); Chrome sem
    confiança em chaves de AC ECDSA P-256 a partir de 15 mar
    2027 (cadeias, não folhas; ~27,5% dos novos certificados
    TLS de novembro assinados por AC com chaves P-256;
    BleepingComputer encontrou chaves de AC P-256 nas cadeias
    da Google, Cloudflare, OpenAI, API da Anthropic e FBI);
    datas CNSA 2.0 (1 jan 2027 novas aquisições; 31 dez 2030
    retirada); destino ML-KEM-1024 / ML-DSA-87; CIRG de 21
    criptógrafos incluindo Dan Boneh e Matthew Green
    (resultados partilhados a 16 nov; avaliação inicial a
    30 nov); Schneier (3 dez, fonte única) sobre a P-256;
    director executivo da Cloudflare sobre o RSA (via The
    Next Web); Anthropic em abril de 2026 (bugs de
    implementação em TLS/AES-GCM/SSH) e julho de 2026
    (ataques melhorados, incluindo ao candidato HAWK).
68. EthProofs (2026). Rastreador de prova em tempo real —
    leitura ao vivo, 10 dez 2026, 06:37 UTC
    (ethproofs.org): fase 2 de 5; 8 provadores avaliados, 3
    elegíveis (os mesmos três); 401 496 blocos, 75,7% abaixo
    de 10 s (meta ≥70%); total de provas 310 226, elegíveis
    303 966 (98%); elegibilidade semanal inalterada; custos
    dos líderes inalterados (US$ 0,0023 / 0,0037 / 0,0017).
69. EthProofs (2026). Benchmarks do lado do cliente —
    releitura ao vivo, 10 dez 2026, 06:38 UTC
    (ethproofs.org/csp-benchmarks): resultados de 2 nov 2026
    inalterados; os mesmos 15 sistemas; colunas de auditoria
    e manutenção confirmadas; ProveKit com campo BN254.
70. Wavect GmbH (2026). "Zero-Knowledge Proofs in 2026:
    Production-Ready?" — verificação de versões de 5 dez 2026
    relida via pesquisa a 10 dez 2026, continua a ser a
    última: SP1 v6.10.0 (23 out 2026), RISC Zero v3.1.0
    (10 nov), OpenVM v2.1.0 (4 nov), Jolt v0.3.0-alpha
    (1 out 2025), Noir 1.0.0. Nenhuma versão nova entre 5 e
    10 dez 2026.
71. Cryptonomist (2026). "Elliptic Curve Cryptography Weakness
    Discovery by Anthropic, OpenAI", 8 dez 2026: o Chrome
    deixa de confiar em chaves de AC P-256 a 15 mar 2027; a
    EF avisou a 6 dez que a BN254 deve ser tratada como
    insegura, incluindo contra atacantes clássicos; RSA-2048
    não quebrado. Citado via resultado de pesquisa.
72. The Block (2026). "Anthropic, OpenAI discover 'serious'
    weakness in elliptic-curve cryptography: NYT", 8 dez 2026:
    a Anthropic identificou a fraqueza em outubro, a OpenAI
    reproduziu-a em novembro; gravidade por determinar; sem
    confirmação oficial das curvas. Citado via resultado de
    pesquisa. Unchained (2026), 8 dez 2026, e Decrypt (2026),
    8 dez 2026, convergem no mesmo relato do NYT.

## Bibliografia — adições, ronda de pesquisa 89 (10 dez 2026)

73. Ethlabs (2026). Francesco, Barnabé & Caspar, "The fastest
    path to pqai consensus: pq-orbit", ethereum-magicians.org,
    10 dez 2026, 13:54 UTC — leitura via pesquisa: a leanXMSS
    tem assinaturas de ~2,2 KB contra 96 bytes da BLS (~23×) e
    não agrega nativamente; 8 000–16 000 atestantes por época
    (exemplo: 7 168 maiores + 1 024 sorteados); tecto de bloco
    de 1 024 assinaturas (~2,2 MB); saldo efectivo máximo
    proposto de 2 048 para 8 192 ETH; cenário de baixa
    consolidação com ~60% da participação no núcleo e
    ~8,8 milhões de ETH para reverter a finalidade (contra
    ~14,3 milhões hoje); degrau temporário até à leanVM;
    alternativa pq-gasper atrasa ~1 trimestre.
74. OnChainBeat (2026). "Ethereum devs cut four EIPs from
    Hegotá to clear way", 10 dez 2026, 16:01 UTC — ACDC #193
    (10 dez, 14:00 UTC): EIP-7805 (FOCIL), EIP-8334, EIP-8383
    e EIP-8411 "declined" (Forkcast, 15:05 UTC); EIP-8365 e
    EIP-8483 "scheduled"; EIP-8015 continua agendada; EIP-8148
    em consideração; citação de Vitalik Buterin sobre a remoção
    dos EIPs não críticos para o consenso PQAI. Citado via
    resultado de pesquisa; convergente com CryptoTimes (10 dez
    2026) e Crypto Briefing (10 dez 2026, 15:49 UTC).
75. Fellowship of Ethereum Magicians (2026). "PQ-EL Breakout
    #1, December 8, 2026" — leitura directa: Bogota DevNet 3
    saltada; hegota-devnet-0 conjunta EL+CL para o fim da
    semana; EIP-7851 (SETSELFDELEGATE) escolhida sobre a
    EIP-8298 (SETCODEFROM); congelamento SLH-DSA a 11 dez;
    procura de auditores para a leanSPHINCS a partir de 9 dez,
    conclusão apontada a 11 dez; EIP-8288 reserva o leanSTARK.
76. Ethereum Foundation (2026). Repositório `ethereum/lean-sphincs`
    — leitura directa, 10 dez 2026, 16:39 UTC: commit actual
    1758c48e152ca22317b8e680242301505db44a19; 111 commits; 48
    estrelas; 6 forks; execução em EVM revista para ≤ 82 988
    gas (chamada quente; +2 500 a frio); restantes parâmetros
    inalterados (assinatura 5 646 B; 143 bits SUF-CMA).
77. Ethereum Research Daily (2026). "December 10, 2026:
    leanSPHINCS parameters chosen, EIP-8141 claim rework",
    blog.mushroom.cv — via pesquisa: PR #12826 fundido a 9 dez
    2026, 11:48 (EIP-8141 passa a especificar a leanSPHINCS
    pelo crate leanVM); #12867 fundido e revertido; LEANSPHINCS_
    VERIFIER com ~14 k gas por frame de prova (KBryan, medição
    própria); EIP-8291 (9 dez, Cyimon), privacy pool
    pós-quântica (Cairo/Stwo, leanPCS, ML-KEM-768 +
    ChaCha20-Poly1305, autenticação externa leanSPHINCS).
78. OneBitBay (2026). "Why Ethereum wallets can adopt
    quantum-resistant signatures before validators do", 10 dez
    2026 — leitura directa: meta da EF para o fim de 2027
    cobre ECDSA das contas, BLS dos validadores e KZG dos
    blobs; verificador leanSPHINCS em 1–2 meses; ~733 000
    validadores activos a 9 dez; pq-devnet-1 (27 nov, 10 000
    validadores/20 nós) e pq-devnet-2 (8 dez, 65 536/182 nós);
    8 510 validadores com ~270 000 ETH sem endereço de
    levantamento EL; ~0,1% da oferta de ETH em contas
    abandonadas com chaves expostas; EIP-8425 (recuperação por
    prova ZK da seed phrase); EIP-8530 (3 dez, leanXMSS).
79. Ruiter, S. A. (2026). "Proving the Assets Behind a Token:
    Daily NAV Pushes on Ethereum, and a Zero-Knowledge Reserve
    Proof over Custodian-Signed Statements", 4 nov 2026 —
    citado via a página do autor: prova de reservas em ZK
    sobre declarações assinadas pelo custodiante; circuito para
    8 declarações (EdDSA, Poseidon, Groth16); feeds Chainlink
    de NAV/reserva com actualizações de ~24 h.
80. Eati, H. P. (2026). "A Comparative Study of Proof of Reserve
    Schemes with Post-Quantum Security Analysis", dissertação
    de mestrado, Youngstown State University, 2026 (OhioLINK
    ETD) — citado pelo resumo e metadados: quinze esquemas de
    prova de reserva; três problemas abertos (exclusão, setup
    de confiança, quântico); conclusão do autor de que só o
    Plonky2/3 cumpre os requisitos pós-quânticos e de setup;
    texto completo com divulgação adiada até 1 maio 2027.
81. EthProofs (2026). Rastreador de prova em tempo real — leitura
    ao vivo, 10 dez 2026, 16:38 UTC (ethproofs.org): fase 2 de
    5; 8 provadores avaliados, 3 elegíveis (os mesmos três);
    401 488 blocos, 75,7% abaixo de 10 s (meta ≥70%); total de
    provas 310 231, elegíveis 303 987 (98%); elegibilidade
    semanal e custos dos líderes inalterados.
82. EthProofs (2026). Benchmarks do lado do cliente — releitura
    ao vivo, 10 dez 2026, 16:38 UTC (ethproofs.org/csp-
    benchmarks): resultados de 2 nov 2026 inalterados; os
    mesmos 15 sistemas; colunas de auditoria e manutenção
    confirmadas; ProveKit com campo BN254. Quarta leitura
    seguida sem mudança.
83. Thaler, J. (2026). Declarações de 1 dez 2026 sobre o Jolt
    baseado em hashes (via TokenTrace e WEEX): versão com hashes
    perto de concluída, provas esperadas de várias centenas de
    KB; versão Grid Jolt de conhecimento zero com conhecimento
    zero estatístico. Citado via resultado de pesquisa.
84. PANews (2026). "Ethereum Foundation Releases leanSPHINCS
    Post-Quantum Signature Specification", 10 dez 2026 — repete
    o erro invertido: chaves públicas de 32 bytes e assinaturas
    de ~7 740 bytes, "cerca de 27% menores" do que a versão da
    EIP-8141. Citado via resultado de pesquisa, como exemplo da
    propagação do erro corrigido na ronda 79.
85. AInvest (2026). "The Warning Named No Broken Algorithm. The
    Market Priced It Anyway.", 9 dez 2026 — verificação de
    factos: nenhuma declaração oficial nomeia algoritmos; a
    inferência de Valsorda a partir da linha de inventário da
    NSA é contestada (Nadim Kobeissi); RSA-2048 não
    comprometido (via Financial Times). Citado via resultado de
    pesquisa.
86. steamdb.com (2026). "Ethereum devs weigh 'urgent mode':
    testnet to mainnet in 21 days, not 40, if ECDSA breaks",
    10 dez 2026 — PR de Barnabas Busa (9 dez 2026), aberto, não
    fundido: modo urgente de 21 dias para ameaças publicamente
    conhecidas que só uma actualização de protocolo resolve
    (ex.: ECDSA praticamente quebrável); próxima chamada de
    consenso proposta para 22 dez. Citado via resultado de
    pesquisa.

## Bibliografia — adições, ronda de pesquisa 99 (11 dez 2026)

87. EthPandaOps (2026). "hegota-devnet-0 spec",
    notes.ethereum.org/@ethpandaops/hegota-devnet-0 — leitura
    directa, 11 dez 2026, 02:37 UTC: alvo de lançamento
    sexta-feira 11 dez 2026; âmbito Heze (EIP-8483, EIP-8015,
    EIP-8365) + Bogota (EIP-8141, EIP-7851, EIP-8151); EIP-8483
    em leanXMSS de árvore única de 144 bits
    (bindings-v0.23.0-beta.3; chave pública 36 B, assinatura
    1 894 B); consensus-specs v1.7.0-beta.6 etiquetada a
    10 dez; ratificação do âmbito EL na ACDE #251 (17 dez);
    EIP-8141 com assinaturas de 7 740 bytes no rascunho,
    pendente da actualização para 5 646 bytes; checklist
    pré-lançamento com dois itens por fechar (EELS#4161,
    EELS#4167); só a imagem Lodestar disponível.
88. Ethereum Foundation (2026). Repositório `ethereum/lean-sphincs`
    — leitura directa, 11 dez 2026, 02:37 UTC (github.com/
    ethereum/lean-sphincs): commit actual
    28e21de4740a7028094fc8ceb29faa6fbd8fcdd3 (era
    1758c48e152ca22317b8e680242301505db44a19), 112 commits
    (eram 111), 52 estrelas (eram 48), 7 forks (eram 6);
    execução em EVM ≤ 82 952 gas (era ≤ 82 988; chamada
    quente, +2 500 a frio, 812 chamadas Keccak-256); restantes
    parâmetros inalterados (assinatura 5 646 B; chaves 36 B
    pública / 32 B semente secreta; 143 bits SUF-CMA); aviso
    "sob auditoria" mantém-se.
89. Symbolic Software (2026). "Releasing leansphincs: Ethereum's
    leanSPHINCS in Rust", 10 dez 2026 (symbolic.software) —
    leitura directa: `leansphincs` 0.1.0, implementação pura em
    Rust, `no_std`, MIT/Apache-2.0, sem `unsafe`, igual à
    especificação Lean 4 byte a byte; segue o Spec.lean no
    commit 164608f; assinatura em ~5,8 ms num só núcleo;
    verificação com exactamente 829 permutações Keccak-f[1600];
    5 646 bytes contra 7 856 da SLH-DSA-128s (−28%); explicação
    de porque os hashes de 18 bytes (144 bits) dão 143 bits de
    segurança (resistência a colisão de alvo, não a colisão
    simples).
90. Buterin, V. (2026). Proposta de SHA3-384 para as duas camadas
    da Ethereum, 2027–2028 — post no X, 10 dez 2026, citado via
    crypto.news ("Vitalik Buterin proposes Ethereum's last
    major cryptographic overhaul for 2027–2028"), BeInCrypto e
    ETH Updates (leitura via pesquisa): passar execução
    (Keccak-256) e consenso (SHA-256) para SHA3-384, mesma
    permutação Keccak-f[1600], saída de 384 bits; resistência a
    colisões clássicas de 128 para 192 bits; ramos de Merkle de
    32 para 48 bytes (40 bytes como mínimo); rever ainda o
    hashing das chaves de armazenamento, a EVM e os endereços;
    proposta, sem EIP e sem decisão dos programadores.
91. OnChainBeat (2026). "Ethereum cuts four Hegotá EIPs for
    post-quantum consensus", 10 dez 2026 — leitura via pesquisa:
    pq-orbit continua sem EIP no Forkcast; especificação e
    implementação em Prysm em curso; primeira devnet do
    pq-orbit dentro de uma a duas semanas, testnet cerca de
    dois meses depois; próxima chamada de consenso proposta
    para 22 dez; Buterin: amarrar o consenso pós-quântico à
    leanVM convidaria a atalhos, porque verificar a leanVM
    poderia exigir uma segunda verificação formal completa do
    seu verificador noutra linguagem.
92. Tan, H. X. et al. (2026). "Proving the Wrong Program:
    Miscompilations as a Threat to zkVM Guarantees", arXiv
    2611.04701v1, submetido a 3 nov 2026 — citado via o resumo
    do arXiv: primeiro estudo empírico do risco de
    miscompilação para as garantias dos zkVMs; 88
    miscompilações conhecidas do rustc/LLVM; 48 de 88 produzem
    output errado no SP1 e 46 no Jolt, incluindo os mesmos
    15 bugs do rustc nos dois.
93. EthProofs (2026). Rastreador de prova em tempo real — leitura
    ao vivo, 11 dez 2026, 02:37 UTC (ethproofs.org): fase 2 de
    5; 8 provadores avaliados, 3 elegíveis (os mesmos três);
    401 392 blocos, 75,7% abaixo de 10 s (meta ≥70%); total de
    provas 310 161, elegíveis 303 871 (98%); elegibilidade
    semanal e custos dos líderes inalterados.
94. EthProofs (2026). Benchmarks do lado do cliente — releitura
    ao vivo, 11 dez 2026, 02:38 UTC (ethproofs.org/csp-
    benchmarks): resultados de 2 nov 2026 inalterados; os
    mesmos 15 sistemas; colunas de auditoria e manutenção
    confirmadas; ProveKit com campo BN254. Quinta leitura
    seguida sem mudança.
95. CryptoNews (2026). "Ethereum Foundation Publishes
    Post-Quantum Signing Spec", 10 dez 2026 — leitura via
    pesquisa: "a nova especificação Lean 4 pede 5 646 bytes por
    assinatura, cerca de 27% menos do que os 7 740 bytes da
    versão a que a EIP ainda faz referência"; confirma a
    distinção entre a especificação nova e a versão do rascunho
    da EIP-8141; auditorias a começar a 10 dez (Trent Van
    Epps).

## Bibliografia — adições, ronda de pesquisa 109 (11 dez 2026)

96. Banca d'Italia (2026). "Trasferimenti interbancari
    riservati con prove a conoscenza zero (Zero-Knowledge
    Proofs) e divulgazione selettiva", série *Mercati,
    infrastrutture, sistemi di pagamento* n.º 98, 9 dez 2026
    (bancaditalia.it — anúncio lido directamente, 11 dez
    2026, 12:37 UTC; texto em inglês). Autores (via
    Spaziocrypto): Gabriele Marcelli, Vitangelo Lasorella e
    Pietro Tiberi. Modelo de confidencialidade regulada para
    transferências interbancárias em registos permissioned:
    originador identificável, destinatário e montante
    escondidos, validade verificável do registo, divulgação
    controlada ao supervisor com vínculo criptográfico.
    Opiniões dos autores; sem sistema adoptado nem piloto.
97. Tiberi, P., Marcelli, G. & Lasorella, V. (2026). "Relaxed
    Sender Anonymity for CBDC Interbank Settlement: A
    Zero-Knowledge Approach on Permissioned EVM", arXiv
    2608.28529 (submetido a 28 ago 2026; v2 a 4 set 2026) —
    resumo lido directamente: Hyperledger Besu/QBFT, Groth16
    sobre BN254, Poseidon em árvore de Merkle incremental,
    ECIES multi-destinatário, NoteRegistry append-only;
    cinco nós; liquidação 8–16 s, verificação ~1 ms
    (~220 mil gas), prova 4–12 s em ARM; confidencialidade
    do destinatário só ao nível do protocolo (eventos
    indexados pelo dono no protótipo).
98. Spaziocrypto (2026). "Banca d'Italia Zero-Knowledge
    Proof: Private Interbank Payments", 10 dez 2026
    (en.spaziocrypto.com) — leitura directa: 37 pp., autores
    e directorias, avanço sobre o Estudo n.º 93 (set 2026),
    limites (Groth16 com setup de confiança; chave do
    supervisor decifra o registo inteiro; recomendações de
    limiar/rotação/revogação fora do âmbito).
99. EthPandaOps (2026). "hegota-devnet-0 spec" — releitura
    directa, 11 dez 2026, 12:37 UTC
    (notes.ethereum.org/@ethpandaops/hegota-devnet-0): alvo
    11 dez sem lançamento registado; EELS#4161 e EELS#4084
    fundidos; abertos sys-asm#60 e EELS#4167; test release
    EELS e Hive pendentes; imagens publicadas de sete
    clientes EL e quatro CL.
100. EIPsInsight (2026). Notas da All Core Devs — Consensus
    #193 (10 dez 2026), publicadas a 11 dez 2026, 09:04
    (ethereum-magicians.org) — leitura directa: SFI
    EIP-8015/8365/8483 (8483 headliner), DFI
    EIP-7805/8334/8383/8411, PQ-DC fora do caminho próximo,
    PQ-Gasper vs PQ Orbit em paralelo, XMSS 2,2 → 1,8 KiB,
    tecto de ~4 mil–16 mil atestadores sem agregação,
    leanVM provadamente segura até 31 jan (confiança de
    Emil), próxima ACDC a 22 dez, fork seguinte Izar.
101. Ethereum Foundation (2026). Repositório
    `ethereum/lean-sphincs` — leitura directa, 11 dez 2026,
    12:37 UTC: commit e03316dff00781c6e11a9ddaba15d3f6b63a87d5,
    116 commits, 56 estrelas, 8 forks, directório `audit/`
    novo na raiz; parâmetros e gas (≤ 82 952) inalterados;
    aviso "sob auditoria" mantém-se.
102. Ryun1 (2026). "Challenge proposal: leansphincs-verify —
    portable C for a Plutus leanSPHINCS verify builtin",
    Ryun1/improve.blue issue #76, 11 dez 2026, 11:27 UTC —
    leitura directa: desafio C/Plutus (Cardano) com
    verificador diferencial; decisão A registada a 11 dez —
    só abrir depois da auditoria, com a especificação
    estável; cita ≤ 82 988 gas (figura anterior à revisão).
103. EthProofs (2026). Rastreador de prova em tempo real e
    benchmarks do lado do cliente — leituras ao vivo, 11 dez
    2026, 12:37 UTC (ethproofs.org; ethproofs.org/csp-
    benchmarks): 401 464 blocos, 75,7% abaixo de 10 s (meta
    ≥70%), 310 295 provas, 303 976 elegíveis (98%); tabela
    CSP de 2 nov 2026 inalterada, sexta leitura seguida.

## Bibliografia — adições, ronda de pesquisa 119 (11 dez 2026)

104. EthPandaOps (2026). "hegota-devnet-0 spec" — releitura
    directa, 11 dez 2026, 22:37 UTC
    (notes.ethereum.org/@ethpandaops/hegota-devnet-0): alvo
    11 dez sem lançamento registado; EIP-8141 congelada em
    `2a8d5a46` (PR-12912 fundido a 11 dez, leanSPHINCS presa
    a e03316d, 5 646 B/36 B/21 200 gas, verificador P256
    `0x81a2` removido); EELS#4167 e EELS#4175 fundidos;
    `tests-hegota-devnet@v0.1.0` publicado a 11 dez
    (`58942c65`); cinco CL a passar (lodestar, nimbus-eth2,
    ethlambda, teku, silver), EL a alinhar-se à v0.1.0;
    abertos sys-asm#60, corrida Hive v0.1.0, opcode EIP-7851
    provisório (ACDE #251, 17 dez).
105. Ethereum Foundation (2026). Repositório
    `ethereum/lean-sphincs` e `audit/audit-scope.md` —
    leitura directa, 11 dez 2026, 22:37 UTC: commit
    e9adf0ecee3dc882338184d07468be80b3353466, 123 commits,
    61 estrelas, 10 forks; parâmetros e gas (≤ 82 952)
    inalterados; âmbito da auditoria num único ficheiro —
    especificação, modelo, teoremas, provas, verificador
    EVM e referência Python; nove perguntas (SUF-CMA, modelo
    de permutação aleatória, instanciação Keccak-f[1600],
    margem, q/2^143, axiomas, fidelidade do verificador);
    exclusão expressa de adversários multi-chave e
    quânticos (módulos separados); nenhum auditor nomeado.
106. EthProofs (2026). Rastreador de prova em tempo real e
    benchmarks do lado do cliente — leituras ao vivo, 11 dez
    2026, 22:37 UTC (ethproofs.org; ethproofs.org/csp-
    benchmarks): 401 424 blocos, 75,7% abaixo de 10 s (meta
    ≥70%), 310 299 provas, 303 970 elegíveis (98%); tabela
    CSP inalterada, sétima leitura seguida.

## Bibliografia — adições, ronda de pesquisa 129 (12 dez 2026)

107. EthPandaOps (2026). "hegota-devnet-0 spec" — releitura
    directa, 12 dez 2026, 07:37 UTC
    (notes.ethereum.org/@ethpandaops/hegota-devnet-0): alvo
    sexta-feira 11 dez 2026 já passado e ainda sem registo
    primário de lançamento; checklist como na ronda 119 —
    EIP-8141 congelada em `2a8d5a46` (leanSPHINCS presa a
    e03316d, 5 646 B/36 B/21 200 gas), `tests-hegota-devnet@
    v0.1.0` publicado, cinco CL a passar, EL a alinhar-se;
    abertos sys-asm#60, corrida Hive v0.1.0, opcode EIP-7851
    provisório (ACDE #251, 17 dez) e tooling menor.
108. kevaundray (2026). "Move leanSPHINCS to 20-byte hashes
    with FORS 17×10", ethereum/lean-sphincs PR #90, aberto
    11 dez 2026, 21:01 UTC — leitura directa: `N=20` bytes,
    FORS `k=17, a=10`, WOTS+C `v=40, w=16, T=375`, mensagem
    40 B, 159-bit SUF-CMA (utilizador único), assinatura
    6 732 B, chave pública 40 B, limites 89 600 /
    6 930 000, EVM ≤ 91 074 gas quente, floor de calldata
    459 672 gas; revisão de TomWambsgans (11 dez) com
    figuras obsoletas de 18 bytes no `audit-scope.md` e em
    comentários, corrigidas no PR; PR por fundir.
109. QuantumCrypto.dev (2026). "Ethereum syncs its
    post-quantum signature spec, then a wider hash proposal
    diverges two hours later", 11 dez 2026 — leitura directa:
    PR-12912 fundido às 19:07 UTC (18 bytes, 5 646 B,
    21 200 gas de verificador de protocolo); PR #90 aberto
    às 21:01 UTC; fundi-lo dessincronizaria a EIP-8141, sem
    PR de EIP correspondente a 11 dez; custos da margem
    (+19% de assinatura, limites −74%/−79%).
110. Ethereum Foundation (2026). Repositório
    `ethereum/lean-sphincs` — leitura directa, 12 dez 2026,
    07:37 UTC: commit ed97c8c44878621a2963a12f8cd9d51c61546e8e,
    124 commits, 61 estrelas, 12 forks; main continua nos
    18 bytes (5 646 B, 36 B/32 B, 143 bits, limites
    340 000 / 32 610 000, ≤ 82 952 gas); aviso "sob
    auditoria" mantém-se — o PR #90 não está fundido.
111. EthProofs (2026). Rastreador de prova em tempo real e
    benchmarks do lado do cliente — leituras ao vivo, 12 dez
    2026, 07:37 UTC (ethproofs.org; ethproofs.org/csp-
    benchmarks): 401 432 blocos, 75,8% abaixo de 10 s (meta
    ≥70%), 310 356 provas, 304 086 elegíveis (98%); tabela
    CSP inalterada, oitava leitura seguida.

## Bibliografia — adições, ronda de pesquisa 139 (12 dez 2026)

112. kevaundray, TomWambsgans & asn-d6 (2026). Discussão no
    ethereum/lean-sphincs PR #90, 11–12 dez 2026 — leitura
    directa, 12 dez 2026, 17:37 UTC: PR por fundir;
    contraproposta de tag `leanSPHINCS:160-v1` (kevaundray,
    12 dez); limites de vida útil a 159/144/128/100 bits
    (asn-d6, 12 dez: standard 89 600 / 842 300 / 3 343 000 /
    18 860 000; automated 6 930 000 / 88 970 000 /
    454 300 000 / 3 114 000 000).
113. Ethereum Foundation (2026). Repositório
    `ethereum/lean-sphincs` — leitura directa, 12 dez 2026,
    17:37 UTC: commit a6d1db60a25539857124079b45ddc0c08d9fca65,
    127 commits, 61 estrelas, 12 forks; main continua nos
    18 bytes (5 646 B, 36 B/32 B, 143 bits, limites
    340 000 / 32 610 000, ≤ 82 952 gas); aviso "sob
    auditoria" mantém-se.
114. Whitfield, T. (2026). "GenLayer Pledges 1M GEN to
    Ethereum Quantum Research", Mempool Brief, 11 dez 2026
    (mempoolbrief.com) — leitura directa: compromisso de
    1 000 000 GEN via ethpq.org (provas verificadas por
    máquina, assinaturas menores, prova/verificação mais
    baratas), tecto de 10% por conta, GEN sem negociação,
    registo por abrir; ethpq com 1 179 resultados fundidos
    de 202 contribuidores a 10 dez 2026, sem afiliação com
    a Ethereum Foundation.
115. Bitso (2026). "How to read Bitso's proof of solvency
    certificate", centro de ajuda, modificado a 9 dez 2026,
    19:49 (support.bitso.com) — leitura directa, 12 dez
    2026: certificado zk mensal via Proven publicado na
    Ethereum, só BTC/ETH, árvore de Merkle de passivos
    descarregável para conferência de inclusão; auditor
    externo afirmado mas não nomeado na página. Citado como
    descrição do mecanismo, não como prova de solvência.
116. EthPandaOps (2026). "hegota-devnet-0 spec" — releitura
    directa, 12 dez 2026, 17:37 UTC
    (notes.ethereum.org/@ethpandaops/hegota-devnet-0): alvo
    11 dez 2026 ainda sem registo primário de lançamento
    (quinta leitura seguida); checklist inalterada.
117. EthProofs (2026). Rastreador de prova em tempo real e
    benchmarks do lado do cliente — leituras ao vivo, 12 dez
    2026, 17:37 UTC (ethproofs.org; ethproofs.org/csp-
    benchmarks): 401 448 blocos, 75,8% abaixo de 10 s (meta
    ≥70%), 310 610 provas, 304 388 elegíveis (98%); tabela
    CSP inalterada, nona leitura seguida.

## Bibliografia — adições, ronda de pesquisa 149 (13 dez 2026)

118. Poon, J. (2026). "E-SHRINCS: Ephemeral-Key
    Post-Quantum Accounts for Ethereum", Ethereum
    Magicians, tópico 30740, 12 dez 2026
    (ethereum-magicians.org) — leitura directa do texto
    primário, 13 dez 2026, 03:37 UTC: chave-raiz
    leanSPHINCS sem estado + chave efémera WOTS+C
    rotativa por cadeia; payload 606 B (L1) / 352 B (L2)
    contra 7 812 B da leanSPHINCS pura (EIP-8504) e 65 B
    do ECDSA; 209–391 payloads por blob contra 16;
    recuperação incondicional por `MODE_SPHINCS`; patches
    de prova de conceito (go-ethereum ~2 200 SLOC, Rabby,
    Viem). Proposta, não EIP nem adopção; autoria e data
    conforme o resumo diário Ethereum Research Daily de
    13 dez 2026.
119. Ethereum Magicians (2026). "PQ-CL Breakout #9,
    December 11, 2026", notas da chamada
    (ethereum-magicians.org/t/pq-cl-breakout-9-december-
    11-2026/30694) — leitura directa, 13 dez 2026:
    pq-devnet-2 com 186 nós; Waggle lento em nós fracos
    (anunciar a 4–6 pares); congelamento da API do
    contrato de registo até terça-feira; pq-orbit com
    mais recursos e decisão apontada à ACDC de 22 dez;
    PQDevNet5 (Gasper) e PQDevNet6 (Orbit) planeadas.
120. EthPandaOps (2026). "hegota-devnet-0 spec" —
    releitura directa, 13 dez 2026, 03:37 UTC
    (notes.ethereum.org/@ethpandaops/hegota-devnet-0):
    alvo 11 dez 2026 ainda sem registo primário de
    lançamento (sexta leitura seguida); checklist
    inalterada. EthProofs (2026), rastreador ao vivo,
    mesma hora (ethproofs.org): 401 400 slots, 75,8%
    abaixo de 10 s, 310 580 provas, 304 393 elegíveis
    (98%); 8 provadores avaliados, 3 elegíveis.

## Bibliografia — adições, ronda de pesquisa 159 (13 dez 2026)

121. Alphaday (2026). "Armani Ferrante: anyone can check
    Backpack's solvency from its daily proof"
    (alphaday.com/research/podcasts/what-backpacks-proof-
    of-reserves-claims-actually-verify) — leitura directa,
    13 dez 2026, 09:14 UTC: disseca a entrevista ao
    Bankless de 7 dez 2026; a ZK prova soma e
    não-negatividade dos passivos sem garantir inclusão
    de todos; activos são soma da própria empresa das
    carteiras listadas; BP a 32,56% das reservas
    declaradas; validadores fechados, rede aberta como
    trabalho futuro. OtterSec (2025), "PoRv2: a fast,
    transparent ZK-based proof of reserves" (osec.io,
    27 ago 2025) — leitura directa da mesma data: os dois
    enunciados provados e o limite de inclusão declarado.
    Servidor verificador OtterSec (2026), prova
    1797121200000 (backpack-por.osec.io) — leitura
    directa: válida, 13 dez 2026 00:20 UTC, PoRv2 v1.4.4,
    total de passivos US$ 384 228 928,87.
122. alextitonis (2026). "ERC-8553: Chained Winternitz
    One-Time Keys", post 19, Ethereum Magicians tópico
    30693, 12 dez 2026 — leitura directa, 13 dez 2026:
    regras sem-recurso-ao-antecessor e
    não-anunciado-não-é-permissão (commit f0061f7);
    contraste de recuperação com o E-SHRINCS.
123. EthPandaOps (2026). "hegota-devnet-0 spec" —
    releitura directa, 13 dez 2026, 09:14 UTC
    (notes.ethereum.org/@ethpandaops/hegota-devnet-0):
    alvo 11 dez 2026 ainda sem registo primário de
    lançamento (sétima leitura seguida); checklist
    inalterada.

## Bibliografia — adições, ronda de pesquisa 169 (13 dez 2026)

124. Pigfox (2026). "Proof of solvency needs better
    engineering, not better slogans", 12 dez 2026
    (pigfox.com) — leitura directa, 13 dez 2026, 14:14
    UTC: prova de solvência como controlo estreito;
    modelo contabilístico e fronteira de entidade antes
    da criptografia; balanço por categorias com provas
    por categoria; folha `H(domain || user_id_commitment
    || asset_id || balance_minor_units || salt)`;
    controlo de activos distinto de conhecimento de
    endereços; gestão de chaves/levantamentos e métricas;
    garantia contínua com séries históricas. ZK não
    corrige contabilidade fraca.
125. EthPandaOps (2026). "hegota-devnet-0 spec" —
    releitura directa, 13 dez 2026, 14:14 UTC
    (notes.ethereum.org/@ethpandaops/hegota-devnet-0):
    alvo 11 dez 2026 ainda sem registo primário de
    lançamento (oitava leitura seguida); checklist
    inalterada.

## Bibliografia — adições, ronda de pesquisa 179 (13 dez 2026)

126. YieldScope (2026). "Backpack Exchange Review 2026:
    Is It Legit? Rates & Safety Grade C"
    (yieldscope.io/en/platform/backpack) — leitura
    directa, 13 dez 2026, 19:15 UTC: nota C (3 de 5);
    prova diária zk-SNARK desde ago/2025 aprovada como
    critério, descrita como independentemente verificada
    (formulação mais forte que a fonte primária da ronda
    159); fundo de seguro interno de tamanho não
    divulgado e não auditado; socialização de perdas em
    10 out 2025 e US$ 181,6 mi de liquidações segundo a
    fonte, citando Tekedia/CoinLedger (não lidos
    directamente; valores por verificar na fonte primária).
127. TraderIndicators (2026). "Is Backpack Exchange Safe?
    Licence, Reserves and Fees (2027)"
    (traderindicators.net/crypto/exchanges/backpack-exchange)
    — leitura directa, 13 dez 2026, 19:15 UTC; revisto em
    12 dez 2026 (licenças, propriedade, renomeações,
    fechos, incidentes), última verificação completa em
    21 ago 2026: nota B, 75/100, e campo de prova de
    reservas "No standard proof of reserves publication"
    — divergência com a fonte 126 não resolvida; "padrão"
    não definido na página.
128. Oliveira, F. N. (2025). "Zero-Knowledge Solvency
    Layer: A Cryptographic Framework for Privacy-Preserving
    Financial Attestation in Decentralized Lending
    Markets", versão 1.0, nov/2025, Zenodo (registo
    17750484) — leitura directa das secções 1–3, 13 dez
    2026: zkTLS + zkVM + token soulbound ERC-5192 para
    crédito a PME brasileiras; redução de colateral
    150% → 50% alegada pelo autor, autopublicado, sem
    revisão por pares localizada, números não verificados;
    pressupostos declarados (CA confiadas, fornecedor
    pode servir conteúdo malicioso) e divulgação selectiva
    não impedida. EthPandaOps (2026), "hegota-devnet-0
    spec" — releitura directa, 13 dez 2026, 19:15 UTC:
    alvo 11 dez 2026 ainda sem registo primário de
    lançamento (nona leitura seguida); checklist inalterada.

## Bibliografia — adições, ronda de pesquisa 189 (13 dez 2026)

129. Tekedia (2025). "A Look Into Recent Incident on
    Backpack Exchange: Automatic Liquidation and Deposit
    Settlement", 14 out 2025 (tekedia.com) — leitura
    directa, 13 dez 2026: US$ 181,6 mi de liquidações
    (US$ 71,8 mi em perpétuos SOL); depósitos aplicados à
    própria equidade não liquidada, fundo de seguro
    primeiro, enquadramento non-recourse; cascata
    99,82%/0,18%/0%; US$ 425 mi contra US$ 421 mi
    (100,89% declarados). Fecha o item em aberto da
    ronda 179 e corrige o rótulo "socialização".
130. Phemex News (2025). "Backpack Announces Compensation
    After Flash Crash Review", 21 out 2025 (phemex.com;
    conteúdo de terceiros, disclaimer próprio) — leitura
    directa, 13 dez 2026: investigação da empresa nega
    perdas socializadas/clawbacks; compensação integral
    abaixo de 5x e empréstimos BTC auto-liquidados,
    parcial acima de 5x, 50% das taxas devolvidas.
    Data do episódio como 11 out (contra 10 out nas
    fontes 126/129; divergência por resolver).
131. TLSNotary (2026). "Zero-knowledge ≠ trustless: what
    'publicly verifiable' means for zkTLS", 17 jun 2026
    (tlsnotary.org) — leitura directa, 13 dez 2026:
    zkTLS como protocolo de verificador designado; a
    prova convence só a testemunha na sessão; portabilidade
    via atestação assinada de notário delegado (cego via
    MPC); ZK garante divulgação fiel, não a genuinidade
    da sessão; mitigações M-de-N e stake slashável.
132. Office of the Comptroller of the Currency (2026).
    "GENIUS Act Regulations: Final Rule", OCC Bulletin
    2026-50, 21 out 2026 (occ.gov) — leitura directa,
    13 dez 2026: regra final eficaz 18 jan 2027, novo
    12 CFR 15 (reservas, resgate, risco, auditorias/
    relatórios, custódia, backstop de capital); GENIUS
    Act promulgado 18 jul 2025. Orochi (2026), "How to
    Prove Stablecoin Reserves Without Revealing
    Balances" (orochi.network, guia de fornecedor) —
    leitura directa: quatro camadas comparadas, limite
    honesto da prova ZK sobre dados comprometidos,
    nenhum regime nomeia tecnologia ZK. EthPandaOps
    (2026), "hegota-devnet-0 spec" — releitura directa,
    13 dez 2026: alvo 11 dez 2026 ainda sem registo
    primário de lançamento (décima leitura seguida);
    checklist inalterada.

## Actualização — ronda de pesquisa 199 (14 dez 2026)

Vigésima volta, #10 (zero-knowledge proofs for
liabilities), actualizando a ronda 189. Leituras directas
tentadas nesta ronda falharam por timeout da ferramenta
(sem status HTTP da fonte); o que segue vem de excertos
de busca verificados em 14/12/2026 e não é apresentado
como leitura integral.

1. **DIA ZK em early access** (DIA, diadata.org/zktls-oracle,
   página de fornecedor, excerto de busca 14/12/2026):
   camada zkTLS sobre a stack de oráculos da DIA para
   provar reservas/saldos/NAV onchain ligados à fonte sem
   expor o livro, com divulgação selectiva (provar
   reservas > oferta sem revelar valores). A página afirma
   que a MiCA já exige prova contínua de reservas na UE e
   que o GENIUS Act entra em vigor em jan/2027 — afirmações
   do fornecedor, por verificar em fonte primária; a
   segunda é imprecisa face à ronda 189 (regra final OCC
   eficaz 18/01/2027). Leitura do projecto: é mais um
   fornecedor a vender exactamente a arquitectura
   zkTLS+divulgação selectiva que o §13 desenha, mas
   "early access" sem especificação pública auditável não
   fecha nenhum pressuposto do BankProof — a testemunha/
   notário continua a ser o ponto de confiança (ronda 189,
   TLSNotary).
2. **Relógio pós-quântico mexeu**: pq-devnet-3 confirmado
   live em 13/12/2026 (Ethereum Research Daily, arquivo de
   dezembro, excerto) e hegota-devnet-0 planeado para
   lançar segunda-feira 14/12/2026 (Ethlabs, "Ethlabs Week
   25", 13/12/2026, excerto; Cointelegraph, excerto,
   confirma "launch on Monday"). Na ronda 189 o alvo
   11/12 seguia sem registo primário de lançamento na
   décima leitura — o alvo deslizou, não foi cumprido na
   data; lançamento efectivo por confirmar em fonte
   primária. Para o BankProof: qualquer compromisso
   Merkle/ZK ancorado hoje deve declarar o seu horizonte
   criptográfico (BLS/ECDSA vs. hash-based), porque a
   migração PQ da camada de ancoragem está datada em
   trimestres, não em anos.
3. **Guia de implementação Antier (2026)** (antier.com,
   excerto): caso Zondacrypto — hot wallet BTC caiu 99,7%
   (55,7 → 0,086 BTC) em mai/2026 enquanto a atestação
   periódica de reservas permanecia tecnicamente válida;
   Backpack citado com divulgação diária e checks internos
   de solvência a cada dez minutos. Valores do guia, não
   verificados em fonte primária nesta ronda. Reforça a
   tese central do doc 13/04: snapshot periódico e
   solvência contínua são alegações diferentes, e o
   intervalo entre provas é onde a perda vive.

## Bibliografia — adições, ronda de pesquisa 199 (14 dez 2026)

133. DIA (2026). "DIA ZK: Verifiable Offchain Data, Proven
    Onchain" (diadata.org/zktls-oracle) — excerto de busca,
    14 dez 2026 (leitura directa falhou por timeout da
    ferramenta): zkTLS + divulgação selectiva para
    reservas/NAV, early access; alegações regulatórias do
    fornecedor por verificar.
134. Ethlabs (2026). "Ethereum can go pqai in Q1 2027.
    Ethlabs Week 25", 13 dez 2026 (ethlabs.org) — excerto
    de busca, 14 dez 2026: hegota-devnet-0 planeado para
    segunda-feira 14/12/2026; Hegotá alvo mar/abr 2027.
    Ethereum Research Daily (2026), arquivo de dezembro
    (ethereum-research-bot.pages.dev) — excerto: entrada de
    13/12/2026 regista pq-devnet-3 confirmado live.
135. Antier (2026). "Proof-Of-Reserves Implementation For
    Crypto Exchanges: 2026 Guide" (antier.com) — excerto
    de busca, 14 dez 2026: caso Zondacrypto (hot wallet
    −99,7% com atestação válida) e Backpack (divulgação
    diária, checks de 10 em 10 minutos); valores por
    verificar em fonte primária.

## Actualização — ronda de pesquisa 209 (14 dez 2026)

Vigésima primeira volta, #10 (zero-knowledge proofs for
liabilities), actualizando a ronda 199 e fechando a
vigésima primeira passagem. Leituras directas nesta ronda:
página primária do roadmap PQ (pq.ethereum.org/plan),
especificação hegota-devnet-0 (EthPandaOps) e análise
independente da Primus (w3match, verificada a 04/11/2026,
actualizada 03/12/2026), todas a 14/12/2026.

1. **Correcção à ronda 199: pq-devnet-3 não consta como
   live na fonte primária** (Ethereum Foundation Protocol,
   "Ethereum post-quantum roadmap to H1 2027",
   pq.ethereum.org/plan, leitura directa 14/12/2026): a
   tabela de devnets lista pq-devnet-1 live desde
   27/11/2026, pq-devnet-2 live desde 08/12/2026,
   pq-devnet-3 "Upcoming / Not yet" (árvore XMSS de camada
   única, vida útil de 2^32 assinaturas) e hegota-devnet-0
   também "Upcoming / Not yet" na manhã de segunda-feira
   14/12/2026 — o dia em que a ronda 199 registava o
   lançamento planeado. Isto contesta o excerto da ronda
   199 que dava pq-devnet-3 como "confirmado live em
   13/12/2026": excerto secundário não prevalece sobre a
   tabela primária; o estado correcto nos docs passa a ser
   "por lançar, segundo a fonte primária lida a
   14/12/2026", e o lançamento efectivo de ambos continua
   por confirmar. A mesma página data o relógio: Glamsterdam
   (sem trabalho PQ) apontado para mainnet a 26/01/2027,
   Hegotá no 1.º trimestre de 2027, Izar no 1.º semestre de
   2027, âmbito final do Hegotá a decidir a 17/12/2026, e a
   escolha PQ Gasper vs. PQ Orbit dependente de o leanVM
   estar pronto a tempo. Para o BankProof: a lição da
   ronda 199 mantém-se (declarar o horizonte criptográfico
   de qualquer compromisso ancorado), mas o calendário deve
   ser citado da tabela primária, não de excertos — e um
   devnet "planeado para segunda-feira" ainda não é um
   facto de lançamento na segunda-feira de manhã.
2. **Primus entra nos docs: zkTLS + TEE + zkVM com PoR ao
   vivo, e os limites declarados** (w3match, "Is Primus
   worth watching? Potential, risks and five things to
   track", publicado 10/11/2026, actualizado 03/12/2026,
   leitura directa 14/12/2026; autor declara participação
   em campanha Kaito da Primus — conflito declarado, ler
   criticamente): Proof of Reserves ao vivo, com o
   dashboard Unitas a mostrar cerca de US$ 55,4 milhões de
   reservas e rácio de cobertura de 1,05 a 03/11/2026;
   camada zkTLS ao vivo na BNB Chain desde 23/06/2026;
   Confidential Finance desde 25/08/2026. Limites registados
   pela própria análise: o número de manchete de US$ 72
   milhões excede o que o dashboard ao vivo mostrava; os
   benchmarks de velocidade contra TLSNotary/Reclaim são da
   própria Primus; o atestador continua a ser um ponto de
   confiança e a rede de atestadores é permissionada; os
   TEE dependem de fornecedores de hardware; e o PoR
   depende de dados fornecidos pelo projecto — a Primus
   declara não auditar nem certificar esses dados.
   Leitura do projecto: é o mesmo padrão da ronda 189
   (TLSNotary) e da ronda 199 (DIA) com uma terceira
   arquitectura comercial — zkTLS autentica a origem, TEE
   processa, zkVM prova o cálculo — e o mesmo resíduo de
   confiança em dois sítios: quem atesta a sessão e quem
   fornece os dados de entrada. Nenhuma das três camadas
   prova completude do passivo; provam proveniência e
   cálculo sobre o que foi entregue. Para um banco, isso
   significa que zkTLS/TEE/zkVM pode transportar a prova,
   mas a completude continua a exigir o compromisso
   Merkle-sum sobre o livro inteiro e uma obrigação de
   cadência — a arquitectura não substitui nenhum dos dois.
3. **Sem mudança registada (não é facto novo):**
   especificação hegota-devnet-0 relida directamente a
   14/12/2026 — alvo continua "Friday 2026-12-11", sem
   registo primário de lançamento, sys-asm#60 ainda aberto,
   suite Hive pendente de corrida v0.1.0. Regista-se só
   para fechar a verificação do dia do lançamento planeado.

## Bibliografia — adições, ronda de pesquisa 209 (14 dez 2026)

136. Ethereum Foundation Protocol (2026). "Ethereum
     post-quantum roadmap to H1 2027" (pq.ethereum.org/plan;
     fontes declaradas: strawmap.org rev. 27/11/2026 e
     PQAI #2, 08/12/2026) — leitura directa, 14 dez 2026:
     pq-devnet-1 live 27/11/2026, pq-devnet-2 live
     08/12/2026, pq-devnet-3 e hegota-devnet-0 "Upcoming /
     Not yet"; Glamsterdam mainnet apontado a 26/01/2027
     sem trabalho PQ; Hegotá 1.º trim. 2027; Izar 1.º sem.
     2027; âmbito final do Hegotá a 17/12/2026. Contesta o
     excerto da ronda 199 sobre pq-devnet-3 live.
137. w3match (2026). "Is Primus worth watching? Potential,
     risks and five things to track", publicado 10/11/2026,
     actualizado 03/12/2026, verificado 04/11/2026
     (w3match.com) — leitura directa, 14 dez 2026; conflito
     declarado (campanha Kaito): PoR ao vivo (Unitas
     ~US$ 55,4 mi, rácio 1,05 a 03/11/2026), zkTLS na BNB
     Chain desde 23/06/2026, atestador permissionado como
     ponto de confiança, Primus não audita/certifica os
     dados fornecidos pelo projecto, manchete de US$ 72 mi
     acima do dashboard. EthPandaOps (2026),
     "hegota-devnet-0 spec" — releitura directa, 14 dez
     2026: alvo 11/12/2026 sem registo de lançamento;
     sys-asm#60 aberto.

## Actualização — ronda de pesquisa 219 (14 dez 2026)

Vigésima segunda volta, #10 (zero-knowledge proofs for
liabilities), actualizando a ronda 209 e fechando a
vigésima segunda passagem. Leituras directas nesta ronda:
ETH Updates e CoinNess sobre o lançamento do
hegota-devnet-0, e a página primária do DIA ZK
(diadata.org/zktls-oracle — leitura directa que na ronda
199 falhara por timeout), todas a 14/12/2026.

1. **hegota-devnet-0 lançado a 14/12/2026 — fecha o item
   aberto da ronda 209** (ETH Updates, 14 dez 2026,
   leitura directa; CoinNess, 14 dez 2026, leitura
   directa — duas fontes secundárias independentes
   convergentes, ambas citando o anúncio do
   desenvolvedor core Terence no X): o devnet está live,
   a produzir blocos e a finalizar; lançamento registado
   pelo explorador Dora às 19:20 de Pequim de
   14/12/2026 (08:20 America/Sao_Paulo — depois da ronda
   209, que às ~07:14 ainda o dava como "Upcoming / Not
   yet" na tabela primária). É a primeira rede de
   desenvolvimento Hegotá a testar características
   pós-quânticas nas duas camadas (execução e consenso):
   transacções com leanSPHINCS, migração de contas
   externas (EOA) para fora do ECDSA, e registo de
   chaves pós-quânticas por validadores e construtores
   de blocos. Mainnet Hegotá continua alvo do 1.º
   trimestre de 2027, sem calendário detalhado fechado
   (CoinNess) — lançamento de devnet não é activação em
   mainnet. A tabela primária pq.ethereum.org/plan não
   foi relida nesta ronda; o estado de pq-devnet-3
   continua por confirmar na fonte primária. Para o
   BankProof: o relógio pós-quântico avançou um passo
   verificável (assinatura hash-based em transacções de
   devnet conjunto EL+CL), o que reforça declarar o
   horizonte criptográfico de qualquer compromisso
   ancorado — sem transformar alvo de 2027 em facto.
2. **DIA ZK lido directamente: a fronteira de confiança
   está declarada pelo próprio fornecedor** (DIA,
   "DIA ZK: Verifiable Offchain Data, Proven Onchain",
   diadata.org/zktls-oracle, leitura directa
   14/12/2026 — fecha, quanto ao conteúdo da página, o
   item aberto das rondas 199/209, que só tinham excerto
   de busca): arquitectura em camadas — APIs HTTPS
   autenticadas de custodiantes/administradores, camada
   zkTLS (provas geradas durante a sessão TLS, ligando
   cada resposta à fonte), contratos "pod" para
   verificação independente, agregador onchain e feed
   de entrega; garantias declaradas: autenticidade da
   fonte, integridade do dado, ligação à sessão
   (anti-replay/substituição) e divulgação selectiva
   (provar reservas > oferta sem revelar o valor).
   Estado: early access; entrega declarada em 65+
   chains sobre a camada oracle da própria DIA. O ponto
   decisivo, nas palavras da página: uma prova liga um
   valor à sua fonte, não torna a fonte honesta — se a
   fonte reportar um valor que não detém, a prova
   transporta fielmente um número errado; para reservas
   totalmente offchain, a confiança na fonte permanece.
   É a mesma fronteira registada para Primus (ronda 209)
   e TLSNotary (ronda 189), agora declarada pelo
   fornecedor: zkTLS prova proveniência e integridade,
   não completude do passivo nem verdade do valor na
   origem. As alegações regulatórias da página (MiCA já
   exigiria prova contínua de reservas na UE; GENIUS
   Act em vigor em jan/2027) continuam alegações do
   fornecedor, por verificar em fonte primária — não
   são adoptadas como facto.

## Bibliografia — adições, ronda de pesquisa 219 (14 dez 2026)

138. ETH Updates (2026). "Ethereum's Hegotá devnet
     launches quantum-resistance tests across both
     protocol layers", 14 dez 2026 (ethupdates.com) —
     leitura directa, 14 dez 2026: Terence anunciou no X
     hegota-devnet-0 live; leanSPHINCS, migração EOA
     para fora do ECDSA, registo de chaves PQ; Dora
     registou lançamento às 19:20 de Pequim de
     14/12/2026, blocos a produzir e finalizar; mainnet
     Hegotá esperada no 1.º trim. 2027. CoinNess (2026),
     "Ethereum starts devnet for 'quantum-resistant'
     Hegota upgrade", 14 dez 2026 (coinness.com) —
     leitura directa, 14 dez 2026: confirma live,
     finalização normal, calendário mainnet por fechar.
139. DIA (2026). "DIA ZK: Verifiable Offchain Data,
     Proven Onchain" (diadata.org/zktls-oracle) —
     leitura directa, 14 dez 2026 (na ronda 199 só havia
     excerto; leitura falhara por timeout): zkTLS +
     divulgação selectiva, pods/agregador/feed, early
     access, 65+ chains declaradas; fronteira declarada
     pelo fornecedor — prova liga valor à fonte, não
     torna a fonte honesta; alegações MiCA/GENIUS por
     verificar em fonte primária.

## Actualização — ronda de pesquisa 229 (14 dez 2026)

1. **Tabela primária pq.ethereum.org/plan relida
   directamente 14/12/2026 — fecha o item aberto das
   rondas 209/219 sobre pq-devnet-3**: pq-devnet-2
   aposentado 8/12/2026 (65.536 validadores, gossipsub
   como base de relay de provas de agregação);
   pq-devnet-3 lançado 10/12/2026, já aposentado,
   testou Woof na mesma configuração; pq-devnet-4
   **live desde 12/12/2026**, acrescenta announce/pull
   ao Woof, mesmos 65.536 validadores. pq-devnet-5 e
   pq-devnet-6 "Upcoming / Not yet" (meta: semana de
   14/12, nomes não finais). **Discrepância registada**:
   a mesma tabela primária ainda lista hegota-devnet-0
   como "Upcoming / Unconfirmed", embora fontes
   secundárias independentes (ronda 219; intokened e
   launchkudos, 14/12/2026, com contagem própria de
   blocos e génese 11:20 UTC) o dêem live — a tabela
   primária está atrasada face à devnet, não o
   contrário; não adoptar "Upcoming" como estado real.
   Âmbito final da Hegotá continua marcado para
   17/12/2026; mainnet Q1 2027 é meta, sem data
   confirmada. Para o BankProof: a cadência PQ
   (devnet nova a cada ~2 dias) confirma que âncoras
   de prova de passivo devem ser agnósticas quanto ao
   esquema de assinatura e versionadas, não acopladas
   a ECDSA/BLS.
2. **Nova fonte independente (Güvenç, 29 nov 2026),
   lida directamente, ausente dos docs**: "What a ZK
   Proof Actually Buys a Bank" (virjilakrum.com) —
   formula a garantia ZK como "verificação executada
   de um lado de uma fronteira de confiança e acreditada
   do outro, sem os inputs atravessarem", e lista o que
   não cobre: verdade dos inputs, obrigação de guarda
   de registos (witness retido e produzível sob devido
   processo) e correcção do circuito. Secção de
   solvência reproduz exactamente o desenho do
   BankProof (compromissos por saldo, Merkle sum tree,
   b_i ≥ 0, L = Σb_i, A ≥ L; linhagem Provisions;
   white paper Deutsche Bank/Nethermind 2025 citado) e
   os mesmos limites já registados: L é a soma dos
   saldos **na árvore**; completude só se clientes
   verificarem inclusão; passivos fora do sistema são
   invisíveis; é um instantâneo. Acrescenta dois pontos
   úteis: (i) soundness é sobre a relação R — regra
   errada codificada é certificada fielmente; zero
   knowledge é sobre a prova π, não sobre o statement
   x, timing ou identidade do prover (a maioria das
   falhas de privacidade vem de x e metadados);
   (ii) bug de soundness é silencioso (provas forjadas
   verificam como honestas; exemplo Solana ZK ElGamal
   2025 citado pelo autor, não verificado aqui em fonte
   primária) — circuito/verificador são código crítico
   novo, exigem auditoria independente e kill switch.
   Teste de adopção em 4 condições (fronteira que os
   dados não podem cruzar; regra nítida e estável;
   inputs já autenticados por parte confiável;
   verificação barata/repetida/automática) — se o
   verificador é um supervisor único com direito legal
   aos dados, enviar os dados. Corrobora, por via
   independente, a fronteira já registada para
   Primus/TLSNotary/DIA: ZK prova proveniência,
   integridade e relação, não completude nem verdade
   na origem.

## Bibliografia — adições, ronda de pesquisa 229 (14 dez 2026)

140. Ethereum Foundation (2026). "Ethereum post-quantum
     roadmap to H1 2027" (pq.ethereum.org/plan) —
     leitura directa, 14 dez 2026: tabela de devnets
     pq-devnet-2 aposentado 8/12, pq-devnet-3
     10/12 aposentado, pq-devnet-4 live 12/12/2026
     (65.536 validadores, Woof announce/pull),
     pq-devnet-5/6 upcoming, hegota-devnet-0 ainda
     "Upcoming / Unconfirmed" na tabela (atrasada face
     às fontes secundárias da ronda 219); âmbito final
     Hegotá 17/12/2026.
141. Güvenç, Baturalp (2026). "What a ZK Proof Actually
     Buys a Bank", 29 nov 2026
     (virjilakrum.com/writing/what-a-zk-proof-buys-a-bank)
     — leitura directa, 14 dez 2026: garantia ZK como
     verificação através de fronteira de confiança;
     não cobre verdade dos inputs, guarda de registos
     nem correcção do circuito; solvência via Merkle
     sum tree com b_i ≥ 0 e limites de completude/
     instantâneo; soundness sobre R, ZK sobre π;
     bug de soundness silencioso; teste de adopção em
     4 condições.

## Actualização — ronda de pesquisa 239 (14 dez 2026)

1. **Migração pós-quântica ao nível do contrato, já na
   mainnet (fonte primária do fabricante, publicada
   11/12/2026; ausente dos docs até aqui):** a
   10/12/2026 foi executada uma transferência de 1 USDC
   na mainnet Ethereum a partir de um cofre (vault) em
   contrato inteligente que só liberta fundos com duas
   assinaturas — ECDSA clássica (chip seguro da
   carteira de hardware) e leanSPHINCS pós-quântica
   (gerada no telemóvel a partir de material secreto do
   cartão, apagada após assinar). Assinatura PQ de
   5.646 bytes (~87× os 65 bytes ECDSA), ~12× o gas de
   uma transferência simples, custo ~US$ 0,07 aos preços
   do dia, sem qualquer alteração ao protocolo. A
   alegação de "primeira transação resistente a
   quânticos no Ethereum" é do fabricante (comunicado
   de 11/12, repercutido por imprensa do sector com o
   bloco 26.602.404 citado); não verificada aqui de
   forma independente. Relevância para o BankProof:
   prova de conceito medida de que a protecção
   pós-quântica de âncoras/assinaturas pode ser
   acrescentada hoje ao nível da aplicação (dupla
   assinatura em contrato), sem esperar pelo Hegotá —
   mas só protege activos sob esse contrato, não
   endereços em geral, e desloca a assinatura PQ para
   o ambiente do telemóvel (risco residual assumido
   pelo desenho, coberto segundo o fabricante pela
   assinatura clássica no chip).
2. **Confirmação independente nomeada da
   hegota-devnet-0 com números novos (14/12/2026):**
   desenvolvedor core (Terence Tsao) confirmou o
   lançamento a 14/12; captura do explorador de blocos
   partilhada por ele mostrava 4.200 validadores
   activos e 134.400 ETH em stake no ambiente de
   teste, com produção de blocos e finalização de
   épocas em curso. Corrobora, por fonte independente
   adicional, o estado "live" já registado nas rondas
   219/229 (génesis 11:20 UTC) e contrasta com a
   tabela primária pq.ethereum.org/plan, que na
   leitura da ronda 229 ainda listava a devnet como
   "Upcoming / Unconfirmed". Sem data de activação na
   mainnet; âmbito final continua marcado para
   17/12/2026.

## Bibliografia — adições, ronda de pesquisa 239 (14 dez 2026)

142. Tangem (2026). "Quantum-Resistant Transactions in
     Tangem Wallet", blog oficial, publicado 11 dez
     2026 (tangem.com/en/blog/post/
     quantum-resistant-transactions/) — leitura
     directa, 14 dez 2026: transferência de 1 USDC na
     mainnet a 10 dez 2026, cofre com dupla assinatura
     ECDSA + leanSPHINCS (5.646 bytes), ~12× gas,
     ~US$ 0,07, sem alteração ao protocolo; chave PQ
     reconstruída no telemóvel a partir do cartão e
     apagada após assinar; alegação de primazia é do
     fabricante.
143. Coinaconda (2026). "Ethereum's Hegotá devnet tests
     post-quantum transactions and validator key
     registration", 14 dez 2026 (coinaconda.com/
     2026/12/14/ethereums-hegota-devnet-tests-post-
     quantum-transactions-and-validator-key-
     registration/) — leitura directa, 14 dez 2026:
     confirmação do lançamento da hegota-devnet-0 por
     Terence Tsao, 4.200 validadores activos, 134.400
     ETH de teste em stake, blocos a finalizar; sem
     data de mainnet.

## Actualização — ronda de pesquisa 249 (15 dez 2026)

1. **Tabela primária pq.ethereum.org/plan relida
   directamente 15/12/2026 — fecha o atraso registado
   nas rondas 229/239**: hegota-devnet-0 passa de
   "Upcoming / Unconfirmed" para **Live, lançado
   14/12/2026** (leanSPHINCS sem agregação em Frame
   transactions EIP-8141, migração de contas
   EIP-7851/EIP-8151, registo de chaves EIP-8483;
   ambos os contratos de registo deployados na génese
   com os parâmetros anteriores). Novidades da mesma
   tabela: pq-devnet-1 aposentado (lançado 27/11/2026,
   leanXMSS em vez de BLS com agregação leanVM nos
   oito clientes de consenso; ethPandaOps arquivou-o
   a 14/12) e pq-devnet-4 agora também aposentado
   (arquivado a 14/12); pq-devnet-5 (PQ Gasper sobre
   Heze, leanXMSS de camada única) e pq-devnet-6
   (nome proposto para devnet PQ Orbit; a 14/12 a
   ethPandaOps ofereceu lançar orb-devnet da génese
   nessa semana, outros preferiram testes locais;
   teste de transição Hegotá→Izar visado para início
   de janeiro) continuam "Upcoming", lançamento não
   confirmado a 14/12. Daisugi live desde o relançamento
   de 18/11/2026, com demo de 28/10 de uma prova
   cobrindo 20 assinaturas (EIP-8288). Âmbito final da
   Hegotá continua marcado para 17/12/2026.
2. **Parâmetros ainda a mexer depois da génese**
   (Crypto Bulletin, 15/12/2026, lido directamente;
   fontes citadas pela peça não relidas aqui):
   época 46 finalizada pelas 16:30 UTC de 14/12,
   4.208 validadores a 99,81% de participação em sete
   clientes de consenso e sete de execução; cerca de
   uma hora após a génese foi merged uma actualização
   lean-sphincs que sobe a assinatura de 5.646 para
   6.772 bytes, deixando a devnet uma revisão atrás
   do código; o tracker da Hegotá lista a EIP-7851
   como recusada para inclusão na mainnet, com a
   ACDE #251 marcada para 17/12. Para o BankProof:
   qualquer âncora que fixe tamanho de assinatura ou
   versão de esquema sem campo de revisão fica
   obsoleta em horas — versionar esquema+parâmetros
   no próprio objecto de prova, como já registado.
3. **Custo de verificação quantificado, agregação
   ainda não** (Mempool Brief, Daniel Okafor,
   recebido 15/12/2026, lido directamente; número
   atribuído à Decrypt, primário não lido):
   verificar uma assinatura hash-based afinada para
   o Ethereum custaria ~150.000 gas contra ~3.000
   hoje (~50× só nessa operação, não 50× por
   transacção); leanPCS (agregar muitas assinaturas
   numa prova) é apresentado como resposta, sem
   poupança quantificada nem benchmarks de devnet
   publicados; o congelamento de parâmetros
   leanSPHINCS/leanXMSS, devido "nos próximos dias",
   continuava por confirmar e condiciona a integração
   em carteiras/apps. Relevância: orçamentar a
   verificação de âncoras PQ como linha de custo
   própria e não assumir agregação até haver medição.

## Bibliografia — adições, ronda de pesquisa 249 (15 dez 2026)

144. Ethereum Foundation (2026). "Ethereum
     post-quantum roadmap to H1 2027"
     (pq.ethereum.org/plan) — leitura directa,
     15 dez 2026: hegota-devnet-0 Live desde
     14/12/2026; pq-devnet-1 e pq-devnet-4
     aposentados/arquivados a 14/12; pq-devnet-5/6
     upcoming, lançamento não confirmado a 14/12;
     Daisugi live (relançamento 18/11/2026);
     âmbito final Hegotá 17/12/2026.
145. Crypto Bulletin Team (2026). "Ethereum's
     Quantum-Proof Devnet Is Live — No, Mainnet
     Isn't Safe Yet", 15 dez 2026
     (cryptobulletin.info) — leitura directa,
     15 dez 2026: época 46 finalizada 16:30 UTC
     14/12, 4.208 validadores a 99,81%, sete+sete
     clientes; actualização lean-sphincs merged
     ~1 h após a génese sobe a assinatura para
     6.772 bytes; EIP-7851 recusada para mainnet
     no tracker, ACDE #251 a 17/12.
146. Okafor, Daniel (2026). "150,000 Gas: Ethereum's
     Hegotá Devnet Goes Live for Post-Quantum
     Tests", Mempool Brief, recebido 15 dez 2026
     (mempoolbrief.com) — leitura directa,
     15 dez 2026: verificação hash-based ~150.000
     gas vs ~3.000 hoje (número atribuído à
     Decrypt, primário não lido); leanPCS sem
     poupança quantificada; congelamento de
     parâmetros leanSPHINCS/leanXMSS por confirmar.

## Actualização — ronda de pesquisa 259 (15 dez 2026)

1. **Relatório Valmors Group, 15/12/2026 (via ME
   News/BlockBeats, flash KuCoin publicado
   2026-12-15T09:21:42Z, lido directamente; relatório
   primário não lido)**: PoR não equivale a solvência;
   o valor analítico depende de completude da
   divulgação, fiabilidade do método de verificação e
   exactidão da informação de passivos. Validade
   matemática da evidência criptográfica não garante
   integridade/exactidão da informação financeira
   subjacente. PoR deve ser complementado por prova
   de passivos considerando estrutura da dívida,
   colateralização de activos, prazos de vencimento
   dos passivos e disponibilidade de reservas
   líquidas; relatório PoR não é auditoria completa
   de demonstrações financeiras; concentração em
   activos ilíquidos ou token próprio agrava
   vulnerabilidade em volatilidade/levantamentos.
   Expectativa do autor: padronização de metodologia
   PoR, divulgação de passivos e verificação
   independente em 2027, com integração
   provas-criptográficas/contabilidade tradicional.
   Para o BankProof: corrobora por fonte nova e
   datada a tese central (passivos + liquidez +
   vencimentos, não só reservas) e acrescenta campos
   candidatos ao objecto de prova:
   `debt_structure`, `asset_collateralisation`,
   `liability_maturity_profile`,
   `liquid_reserve_availability`,
   `illiquid_or_own_token_concentration`.
2. **hegota-devnet-0, números actualizados
   (CryptoNews, Mira Burton, 14/12/2026 15:33 UTC,
   actualizado 15/12 04:31 UTC, lido directamente)**:
   época 159 finalizada e 4.211 validadores activos
   no explorador público pelas ~04:30 UTC de 15/12
   (contra época 46 / 4.208 validadores às 16:30 UTC
   de 14/12 na ronda 249 — rede continua a produzir
   e finalizar). Detalhe novo dos parâmetros: a
   actualização leanSPHINCS de 14/12 (hashes de
   20 bytes, nível de segurança de 160 bits) sobe
   também a chave pública de 36 para 40 bytes, a par
   da assinatura 5.646 → 6.772 bytes já registada; a
   devnet continua nos parâmetros antigos. Esclarece
   ainda: registo de chaves leanXMSS (EIP-8483) é só
   registo antecipado — votos dos validadores nesta
   devnet continuam em BLS, consenso ainda não é
   pós-quântico. Meta de lançamento da especificação
   era 11/12/2026 (chegou a 14/12, sem razão indicada
   nas fontes); Glamsterdam devido na Hoodi a
   15/12/2026, mainnet visada 26/01/2027; ACDE #251
   a 17/12/2026. Relevância: versionar também
   tamanho de chave pública e estado do esquema de
   voto (`consensus_signature_scheme: BLS` vs
   registado), não assumir PQ de consenso a partir
   de registo de chaves.

## Bibliografia — adições, ronda de pesquisa 259 (15 dez 2026)

147. Valmors Group (2026). Relatório de análise sobre
     proof-of-reserves, 15 dez 2026, via ME
     News/BlockBeats, flash KuCoin publicado
     2026-12-15T09:21:42Z
     (kucoin.com/news/flash/valmors-group-proof-of-
     reserves-not-equivalent-to-solvency-financial-
     transparency-standards-need-unification) —
     leitura directa, 15 dez 2026; relatório primário
     não lido: PoR ≠ solvência; validade matemática
     não garante exactidão dos dados; PoL com
     estrutura da dívida, colateralização,
     vencimentos e reservas líquidas; concentração
     ilíquida/token próprio; padronização esperada
     em 2027.
148. Burton, Mira (2026). "Ethereum Hegotá devnet
     tests quantum-resistant keys", CryptoNews,
     14 dez 2026 15:33 UTC, actualizado 15 dez 2026
     04:31 UTC
     (cryptonews.mobile/news/ethereum-hegota-devnet-
     quantum-resistant-keys) — leitura directa,
     15 dez 2026: época 159 finalizada, 4.211
     validadores activos ~04:30 UTC 15/12; chave
     pública leanSPHINCS 36 → 40 bytes na
     actualização de 14/12; votos ainda em BLS
     (registo EIP-8483 é preparatório); meta era
     11/12; Glamsterdam na Hoodi 15/12/2026.

## Actualização — ronda de pesquisa 295 (16 dez 2026)

1. **Formance (2026), "Proof of reserves: methods, limits,
   and attestation", 9/12/2026 (formance.com, lido
   directamente; fonte nova nos documentos)**: a prova ZK
   de passivos prova cada folha não-negativa e a soma das
   folhas igual ao total comprometido, sem revelar saldo
   nem identidade — e cobre só o lado dos passivos. Todos
   os métodos partilham quatro pontos cegos: actividade
   entre snapshots, moedas emprestadas contadas como
   reservas, controlo de chave ≠ propriedade, e fiat em
   bancos fora de qualquer prova de carteira. O conteúdo
   novo é de desenho, e é anterior à criptografia: a prova
   começa no livro-razão central. (a) Um único corte,
   lido por consulta point-in-time sobre registo imutável
   encadeado por hash, para passivos e reservas lerem o
   mesmo instante mesmo que as consultas corram horas
   depois; correcções retrodatadas distinguem data de
   efeito de data de registo. (b) Levantamentos em trânsito
   vão para uma conta de passivo pendente: a obrigação
   fica nos livros até as moedas saírem da carteira
   (exemplo trabalhado: 18.400 BTC de passivos, 12,5 BTC
   pendentes; sem a conta pendente o rácio é sobrestimado).
   (c) Uma folha por cliente com identificador único, para
   o mesmo saldo não ser mostrado a dois clientes e contado
   duas vezes; as folhas são afirmadas somando o total do
   livro antes de qualquer hash. (d) Reconciliação por
   custodiante e por banco, e unidades penhoradas/
   oneradas excluídas do total de reservas reportado.
   (e) Cadência de atestação definida pelo volume de
   levantamentos: o que sai entre atestações é o valor que
   uma prova velha descreve mal. Para o BankProof, campos
   candidatos do objecto de prova: `cutoff_basis`
   (efeito vs registo), `pending_withdrawals_included`,
   `leaf_uniqueness_asserted`, `encumbered_units_excluded`,
   `attestation_cadence_basis`. A lição geral: o circuito
   ZK prova a soma; quem decide se a soma é a obrigação
   certa é a disciplina de corte do livro — exactamente o
   limite "prova os números reportados, não a honestidade
   da entrada" já registado, agora com a lista operacional
   do que essa entrada tem de fazer.
2. **kelvinwang.info, "Crypto Exchange Proof of Reserves
   Compared (2026)", dados recolhidos 15/12/2026 20:01 UTC
   (lido directamente)**: das 12 exchanges acompanhadas, só
   duas usam prova ZK de passivos — Binance (Merkle +
   zk-SNARK, snapshot 1/12/2026) e OKX (Merkle + zk-STARK,
   snapshot datado 31/10/2026 na página recolhida); as
   outras dez são só-Merkle, só-rácios, só-saldos-de-
   carteira ou sem dados actuais. Os rácios são
   recalculados dos valores brutos oficiais; rácios
   oficiais em percentagem inteira não distinguem
   exactamente coberto de ligeiramente curto. Tensão de
   datas a registar: a data de snapshot recolhida da OKX
   (31/10) convive com a cobertura do "49.º relatório" de
   novembro registada em rondas anteriores — mês do
   relatório e data do snapshot são campos diferentes, e o
   objecto de prova deve carregar os dois
   (`report_period` ≠ `snapshot_cutoff`). O censo também
   fixa a base de comparação: em dez/2026, ZK de passivos
   continua excepção de duas venues, não prática de
   mercado — qualquer alegação de "padrão da indústria"
   deve ser lida contra este denominador.
3. **Phemex, passos pós-quânticos aos sete anos (The
   Crypto News Feed, 15/12/2026 10:45 UTC, via BeInCrypto,
   lido directamente)**: reforma do TLS 1.2 nos gateways
   de API (anunciada 7/12), testes de compatibilidade PQC
   híbrida, Cryptographic Bill of Materials, redução de
   exposição de hot wallet e rotação de endereços; a
   verificação de reservas continua só árvore de Merkle,
   declaradamente nem auditoria completa nem garantia de
   solvência. Sequência a registar: a migração PQ da camada
   de comunicações chega antes de qualquer prova ZK de
   passivos na mesma venue — inventário criptográfico
   (CBOM) como pré-requisito prático de qualquer das duas
   migrações, campo candidato `crypto_inventory_ref`.

## Bibliografia — adições, ronda de pesquisa 295 (16 dez 2026)

149. Formance (2026). "Proof of reserves: methods, limits,
     and attestation", 9 dez 2026
     (formance.com/blog/industry-analysis/proof-of-reserves-for-digital-assets)
     — leitura directa, 16 dez 2026: prova ZK de passivos
     cobre só passivos; quatro pontos cegos partilhados;
     desenho ledger-first (corte point-in-time, conta de
     pendentes, folha única por cliente, exclusão de
     unidades oneradas, cadência por volume de
     levantamentos).
150. kelvinwang.info (2026). "Crypto Exchange Proof of
     Reserves Compared (2026)"
     (kelvinwang.info/en/exchanges/proof-of-reserves/),
     dados recolhidos 15 dez 2026 20:01 UTC — leitura
     directa, 16 dez 2026: 2 de 12 venues com prova ZK de
     passivos (Binance zk-SNARK snapshot 1/12; OKX
     zk-STARK snapshot 31/10); rácios recalculados;
     percentagem inteira não distingue coberto de curto.
151. The Crypto News Feed (2026). "Phemex Outlines
     Post-Quantum Security Steps as It Reaches Seven
     Years", 15 dez 2026 10:45 UTC
     (thecryptonewsfeed.com), via BeInCrypto — leitura
     directa, 16 dez 2026: TLS 1.2 reformado, PQC híbrida
     em teste, CBOM, rotação de endereços; reservas só
     Merkle, sem alegação de solvência.

## Actualização — ronda de pesquisa 305 (16 dez 2026)

1. **Vault Capital (2026), "Is OKX Safe? Authorization,
   Reserves and Track Record", fontes verificadas a
   8/12/2026 (vaultcapital.com.br, lido directamente;
   fonte nova nos documentos)**: fecha a tensão de datas
   registada na ronda 295 — o 49.º relatório da OKX tem
   corte a 1/11/2026 00:00 UTC+8, ou seja 31/10/2026
   16:00 UTC, e foi anunciado na página a 8/12/2026.
   Três datas distintas para o mesmo objecto (corte,
   mês do relatório, anúncio), e o fuso do corte só
   aparece na página de detalhe: campo candidato
   `snapshot_cutoff` com fuso explícito, nunca inferido
   do mês do relatório. A mesma fonte data o fim do
   verificador nomeado: a Hacken aparece como auditora
   no 27.º relatório (30/1/2025); a página actual e o
   comunicado do 49.º não nomeiam auditor nem verificador
   externo — a prova ZK continua, a assinatura de
   terceiro saiu, e nada na página assinala a mudança.
   Campo candidato: `named_verifier` com histórico, para
   a saída de um verificador ser um facto registado e
   não uma ausência silenciosa. Por fim, a fonte separa
   a entidade que contrata com o cliente brasileiro da
   entidade global cuja prova é publicada, e regista que
   a autorização local estava "em exame" a 8/12/2026, sem
   autorização concedida: a prova de passivos cobre a
   entidade que a publica, não necessariamente a que
   deve ao cliente que a lê. Campos candidatos:
   `proof_entity` ≠ `contracting_entity`, e o estado de
   autorização da entidade contratante como contexto da
   prova, não como parte dela.
2. **Kriptotech News (2026), "Exchange proof of reserves:
   what the check covers and misses", publicado
   8/12/2026, actualizado 13/12/2026 (kriptotech.news,
   lido directamente; fonte nova nos documentos)**:
   comparação datada das três venues com a data que
   cada página carrega — Kraken 30/9/2026 (contabilista,
   Merkle), OKX novembro de 2026, 49.º relatório
   (zk-STARK), Binance reportado a 7/12/2026
   (zk-SNARK) — e nenhuma das três páginas nomeia firma
   de auditoria. Dois desajustes internos registados pela
   fonte: a página da OKX diz US$ 33,87 mil milhões em
   21 activos num sítio e "22 moedas" noutro; o FAQ da
   Kraken lista seis activos em âmbito enquanto a tabela
   mostra também ADA e USDG. E uma divergência entre
   fontes a registar sem resolver: esta fonte dá o BTC
   da Binance a 100,15% (via relato ChainCatcher de
   7/12/2026 de uma publicação da Binance), enquanto o
   censo da ronda 295 e outras leituras do mesmo corte
   de 1/12 dão 100,11%, com BNB, ETH, USDT e USDC
   idênticos nas duas leituras — divergência isolada num
   único rácio, compatível com erro de transcrição numa
   das cadeias, não verificada na fonte primária nesta
   ronda. Para o BankProof: âmbito declarado e âmbito
   tabelado são campos diferentes (`declared_scope` ≠
   `tabulated_scope`) e a sua divergência é detectável
   mecanicamente; e um rácio republicado sem os valores
   brutos não pode ser conferido — só a forma com
   numerador e denominador permite apanhar o erro de
   0,04 pontos.
3. **BlokWiki (2026), guia de verificação de prova de
   reservas, 14/12/2026, actualizado 16/12/2026
   (blokwiki.com, lido directamente)**: afirma um
   snapshot "novo" publicado a 14/12/2026 cobrindo 198
   tokens, mas os rácios que mostra (BTC 100,11%, ETH
   100,58%, USDT 102,80%, BNB 100,23%) são os do corte
   de 1/12/2026 registado na ronda 295, e outras
   leituras desse corte contam 199 moedas. Instância
   nova da confusão que a ronda 295 nomeou: data de
   leitura/publicação da página tratada como data do
   corte, e contagem de âmbito divergente entre
   republicações (198 vs 199) sem que nenhuma carregue
   a lista. A fonte acrescenta ainda o âmbito de
   entidade como ponto cego nomeado ("uma prova pode
   cobrir só uma entidade ou região; a sua conta pode
   estar noutra"), corroborando por fonte independente
   a distinção `proof_entity`/`contracting_entity` do
   item 1. Regra operacional: republicação sem
   `snapshot_cutoff`, sem lista de âmbito e sem valores
   brutos é alegação sobre uma prova, não a prova.

## Bibliografia — adições, ronda de pesquisa 305 (16 dez 2026)

152. Vault Capital (2026). "Is OKX Safe? Authorization,
     Reserves and Track Record", fontes verificadas a
     8 dez 2026 (vaultcapital.com.br/en/blog/is-okx-safe-
     authorization-reserves-and-track-record) — leitura
     directa, 16 dez 2026: corte do 49.º relatório OKX
     a 1/11/2026 00:00 UTC+8 (31/10 16:00 UTC), anúncio
     8/12/2026; Hacken nomeada no 27.º relatório
     (30/1/2025), nenhum verificador nomeado no 49.º;
     entidade contratante brasileira distinta da
     entidade global da prova, autorização local "em
     exame" a 8/12/2026.
153. Kriptotech News (2026). "Exchange proof of reserves:
     what the check covers and misses", 8 dez 2026,
     actualizado 13 dez 2026 (kriptotech.news/articles/
     exchange-proof-of-reserves-how-it-works-and-what-it-
     cannot-prove) — leitura directa, 16 dez 2026:
     nenhuma das três páginas nomeia firma; OKX 21
     activos vs "22 moedas" na mesma página; FAQ Kraken
     seis activos vs tabela com ADA/USDG; BTC Binance
     100,15% via ChainCatcher 7/12 contra 100,11% do
     corte de 1/12 noutras leituras, divergência não
     resolvida na fonte primária.
154. BlokWiki (2026). "Check Your Exchange's Proof of
     Reserves in 30 Min", 14 dez 2026, actualizado
     16 dez 2026 (blokwiki.com/en/news/309.html) —
     leitura directa, 16 dez 2026: snapshot dito novo a
     14/12 com rácios do corte de 1/12 e 198 tokens
     contra 199 noutras leituras; âmbito de entidade
     como ponto cego nomeado.

## Actualização — ronda de pesquisa 315 (16 dez 2026)

FATO NOVO: SIM — fontes novas lidas diretamente nesta
ronda, com valores e limites datados:

1. **Alphaday (2026), análise do Bankless de 7/12/2026
   (alphaday.com/research/podcasts/what-backpacks-proof-of-reserves-claims-actually-verify,
   lido diretamente)**: o CEO da Backpack afirmou que
   qualquer pessoa pode provar independentemente a
   solvência da exchange a partir da prova ZK diária.
   A análise separa as metades: o código aberto OtterSec
   PoRv2 prova que os saldos de utilizadores somam um
   total e nenhum saldo líquido é negativo, com limite
   explícito de que não garante que todos os utilizadores
   foram incluídos (a verificação de inclusão de cada um
   fecha esse buraco); os activos são conferidos nas
   carteiras on-chain listadas. Prova de 13/12/2026
   00:20 UTC marcada válida pelo verificador OtterSec
   com total de passivos US$ 384.228.928,87; página de
   reservas do mesmo dia: US$ 384.845.070,78 contra
   US$ 383.933.527,29 de saldos de clientes (100,24%),
   com o token próprio BP a 32,56% das reservas e a
   100,00% do BP devido a clientes. Registo atribuído,
   sem juízo sobre solvência de instituição alguma.
   Para o BankProof: a alegação pública "qualquer um
   prova a solvência" cobre, na evidência lida, prova de
   passivos ZK + lista de carteiras conferível + inclusão
   individual — três objectos distintos, e o token próprio
   dentro das reservas exige campo próprio
   (`own_token_share`), não diluído no rácio agregado.
2. **ZeroJ (2026), "Proof of reserves"
   (zeroj.dev/use-cases/proof-of-reserves/, lido
   directamente)**: demonstração Groth16 (prova de
   192 bytes) com folhas Poseidon salgadas por snapshot
   (salt fresco de 252 bits por conta, slots de padding
   com saldo 0), range-check de 64 bits, raiz e total
   públicos, e atestação como token cunhado e bloqueado
   em Cardano — só cunha com `isSolvent = 1`. Limites
   declarados pela própria fonte: reservas são declaradas
   pelo custodiante, não conferidas contra holdings
   on-chain; o período não é input público da prova, logo
   uma árvore antiga pode ser re-atestada ou um período
   futuro pré-cunhado; um token por período é palavra do
   custodiante e o cliente deve recusar período cunhado
   duas vezes (risco de dividir passivos por várias
   árvores contra as mesmas reservas). Para o BankProof:
   `period` tem de ser input público ligado à prova e
   `attestation_uniqueness` tem de ser verificável pelo
   cliente, não prometido pelo provador.
3. **Eati, Hari Priya (2026), "A Comparative Study of
   Proof of Reserve Schemes with Post-Quantum Security
   Analysis", tese de mestrado, Youngstown State
   University, 103 pp. (OhioLINK ETD, resumo lido
   directamente; texto completo retido até 01/05/2027)**:
   15 exchanges analisadas; três problemas abertos —
   exclusão (exclusion attack), trusted setup e computação
   quântica — nenhum sistema actual resolve os três em
   simultâneo; na comparação zk-SNARK/zk-STARK/Bulletproofs/
   Plonky2/3, a tese conclui que só Plonky2/3 satisfaz
   pós-quântico + sem trusted setup, com compromisso de
   contagem de utilizadores para completude dos passivos,
   benchmark Rust para 1.000-10.000 utilizadores. Conclusão
   da tese registada como conclusão da tese, sem os dados
   completos para conferir (embargo). Para o BankProof:
   completude por contagem comprometida é campo distinto
   de soma comprometida (`user_count_commitment`).

## Bibliografia — adições, ronda de pesquisa 315 (16 dez 2026)

155. Alphaday (2026). "Armani Ferrante: anyone can check
     Backpack's solvency from its daily proof"
     (alphaday.com/research/podcasts/what-backpacks-proof-of-reserves-claims-actually-verify)
     — leitura directa, 16 dez 2026: Bankless 7/12/2026;
     PoRv2 prova soma e não-negatividade, sem garantia de
     inclusão total; prova de 13/12/2026 00:20 UTC válida,
     passivos US$ 384.228.928,87; reservas 100,24% no mesmo
     dia, token próprio 32,56% das reservas.
156. ZeroJ (2026). "Proof of reserves"
     (zeroj.dev/use-cases/proof-of-reserves/) — leitura
     directa, 16 dez 2026: Groth16 192 bytes, folhas
     Poseidon salgadas, atestação-token Cardano; limites
     declarados: reservas declaradas, período fora dos
     inputs públicos, unicidade por período não imposta
     pelo script.
157. Eati, Hari Priya (2026). "A Comparative Study of Proof
     of Reserve Schemes with Post-Quantum Security
     Analysis", Master's thesis, Youngstown State
     University (OhioLINK ETD, acc_num=ysu1776976174768034)
     — resumo lido directamente, 16 dez 2026; texto completo
     retido até 01/05/2027.

## Atualização — rodada 325 (18 dez 2026)

Nenhum evento datado novo de 17–18/12/2026 sobre provas ZK de
passivos foi localizado nas buscas desta rodada; o fato novo é
uma fonte independente ainda não registrada aqui, lida
diretamente no resumo do arquivo primário:

1. **Li, Zonglun & Liu, Xue (2026), "SPAN: Privacy-Preserving
   Proofs of Sustained Aggregate Holdings in UTXO Privacy
   Pools", IACR Cryptology ePrint Archive, atualizado em
   21/11/2026 (resumo lido diretamente no espelho do ePrint;
   número do relatório não exibido na listagem lida, logo não
   citado)**: define uma prova de intervalo de detenção com
   privacidade (PP-IPoH) para pools UTXO de valor arbitrário.
   Duas computações incrementalmente verificáveis (IVCs)
   autenticam registros selecionados e estabelecem a
   completude dos gastos, certificando um limite inferior de
   saldo após cada transação finalizada; um argumento sucinto
   ZK independente prova que esse limite cumpre um limiar
   durante todo um intervalo e admite consultas posteriores
   sobre o mesmo histórico certificado. Os autores afirmam
   provar completude, solidez de conhecimento e privacidade
   sob as condições declaradas de componentes e de ledger.
   Experimentos relatados no resumo: tempo de prova linear,
   cerca de 2,9 segundos por transação adicional, e memória
   máxima essencialmente constante perto de 3,8 GB.

Para o BankProof, a distinção que importa é snapshot versus
intervalo. As rodadas anteriores registraram que sistemas por
snapshot não impedem empréstimo de reservas de curto prazo
("window dressing") e que período fora dos inputs públicos
permite re-atestar árvore antiga (rodada 315). O SPAN mostra,
do lado dos ativos/detenção e em UTXO, a forma do conserto:
limite inferior certificado após cada evento finalizado, com
completude dos gastos provada — não basta provar o saldo nos
extremos do intervalo se as saídas dentro dele puderem ser
omitidas. Transposto com honestidade: um banco não é um pool
UTXO público, o ledger dele não é finalizado por terceiros, e
2,9 s por transação não escala para o fluxo de um banco de
varejo; o que transfere é o requisito, não a construção.
Campos que uma prova de intervalo do BankProof teria de
declarar: `interval_start`/`interval_end` como inputs públicos,
a regra de finalidade dos eventos dentro do intervalo, como a
completude das saídas é estabelecida (não apenas a soma das
folhas nos extremos), e o limiar provado como limite inferior,
nunca como saldo exato disfarçado. Sem completude de saídas,
"provou o intervalo inteiro" é uma frase maior que a prova.

## Bibliografia — adições, rodada de pesquisa 325 (18 dez 2026)

158. Li, Zonglun & Liu, Xue (2026). "SPAN: Privacy-Preserving
     Proofs of Sustained Aggregate Holdings in UTXO Privacy
     Pools", IACR Cryptology ePrint Archive, atualizado em
     21/11/2026 (eprint.iacr.asia, categoria Applications;
     resumo também em news.snark.express/paper/984) — resumo
     lido diretamente, 18 dez 2026: PP-IPoH, duas IVCs,
     completude de gastos, limite inferior após cada transação
     finalizada, ~2,9 s/transação adicional, ~3,8 GB de memória
     máxima. Número do relatório não exibido nas páginas lidas.

## Atualização — rodada 335 (1 jan 2027)

Nenhum evento datado novo de 31/12/2026–01/01/2027 sobre
provas ZK de passivos foi localizado nas buscas desta
rodada; o fato novo é do critério (c): duas fontes primárias
independentes ainda não registradas aqui, lidas diretamente
no IACR Cryptology ePrint Archive, ambas sobre o primitivo
que sustenta a prova de não-negatividade de cada folha da
árvore de passivos — a prova de intervalo (range proof):

1. **Chen, Ning; Fu, Shihui & Zhou, Zongqian (2026),
   "FlexRP: Fast Transparent Range Proofs for Arbitrary
   Ranges", IACR Cryptology ePrint Archive, relatório
   2026/3424 (resumo lido diretamente em eprint.iacr.org;
   a página do resumo não exibe a data de recebimento, logo
   ela não é afirmada aqui; a listagem é da sequência de
   dezembro de 2026 do arquivo)**: o resumo motiva provas
   de intervalo explicitamente por "proofs of solvency",
   entre transações confidenciais e credenciais anônimas.
   A família FlexRP tem setup transparente e suporta
   intervalos públicos arbitrários numa única prova, em
   vez de apenas intervalos padrão [0, 2^N) — usando a
   codificação de intervalos arbitrários do Bulletproofs++
   (EUROCRYPT 2024). FlexRP-I é desenhado para verificação
   eficiente; FlexRP-II troca para prova mais rápida.
   Implementação sobre secp256k1, avaliada em intervalos
   de 8 a 128 bits: contra o Bulletproofs++, FlexRP-I
   verifica 2,1–4,7× mais rápido e FlexRP-II prova
   4,0–5,7× mais rápido, conforme o resumo. Nota de
   proveniência registrada sem resolver: o cabeçalho da
   página do resumo lista só Fu e Zhou como autores,
   enquanto o BibTeX da mesma página lista os três nomes
   acima; o SNARK Express lista o trabalho como FC 2027.

2. **Fu, Shihui (2026), "Transparent Constant-Size Range
   Proofs in Hidden-Order Groups", IACR Cryptology ePrint
   Archive, relatório 2026/3412 (resumo lido diretamente
   em eprint.iacr.org)**: afirma a primeira prova de
   intervalo transparente com tamanho de prova constante
   e complexidade de verificação constante ao mesmo
   tempo, com solidez de conhecimento padrão (não
   relaxada) — todas as construções transparentes
   eficientes anteriores cresciam ao menos
   logaritmicamente na largura do intervalo. Para um
   intervalo bilateral geral, a prova tem apenas 11
   elementos de grupo e 28 inteiros de λ bits — cerca de
   2,5 KB instanciada sobre curvas hiperelípticas,
   conforme o resumo. A construção repousa em grupos de
   ordem oculta, sem CRS com trapdoor.

Para o BankProof, três leituras de desenho. (i) **O teto
provado faz parte da afirmação**: saldos reais têm bandas
e limites que não são potências de dois; uma prova que só
aceita [0, 2^N) prova um teto maior que o declarado, e a
diferença é folga escondida dentro da folha — intervalo
arbitrário numa única prova fecha essa folga sem custo de
provas adicionais. (ii) **Custo do verificador em escala
bancária**: com uma prova de intervalo por folha, o fator
logarítmico por folha é o que o depositante paga ao
conferir a própria inclusão; tamanho e verificação
constantes removem esse fator — mas a construção do
2026/3412 confia em hipóteses de grupos de ordem oculta,
diferentes das hipóteses de curva do restante da pilha, e
o inventário de hipóteses da prova tem de declarar em
qual grupo cada componente confia, em vez de herdar a
confiança do vizinho. (iii) **Números não transplantam**:
os 2,1–4,7× do FlexRP-I são contra Bulletproofs++ sobre
secp256k1, não contra o caminho Merkle simples deste
repositório; velocidade medida numa construção não é
evidência sobre outra, e o §13 continua sem adotar prova
de intervalo em produção — o que muda é o custo conhecido
da linha "prova de não-negatividade por folha" no modelo
de custo, que deixou de ser logarítmico por necessidade.

Também verificado e **não** citado como fato: resumos
secundários de baixa qualidade sobre "auditorias ZK de
solvência" circulando em dezembro de 2026 (valores e
adoções institucionais sem fonte primária legível) foram
lidos e descartados; e o Estudo n.º 98 da Banca d'Italia
(9 dez 2026) reapareceu nas buscas, mas já está registrado
nesta bibliografia (itens 96–98) — não é fato novo.

## Bibliografia — adições, rodada de pesquisa 335 (1 jan 2027)

159. Chen, Ning; Fu, Shihui & Zhou, Zongqian (2026).
     "FlexRP: Fast Transparent Range Proofs for Arbitrary
     Ranges", IACR Cryptology ePrint Archive, Paper
     2026/3424 (eprint.iacr.org/2026/3424) — resumo lido
     diretamente, 01 jan 2027: setup transparente,
     intervalos arbitrários numa única prova, FlexRP-I
     com verificação 2,1–4,7× mais rápida que
     Bulletproofs++ e FlexRP-II com prova 4,0–5,7× mais
     rápida, secp256k1, 8–128 bits; motivação explícita
     inclui provas de solvência. Data de recebimento não
     exibida na página lida; cabeçalho da página lista
     só Fu & Zhou, BibTeX lista os três autores.
160. Fu, Shihui (2026). "Transparent Constant-Size Range
     Proofs in Hidden-Order Groups", IACR Cryptology
     ePrint Archive, Paper 2026/3412
     (eprint.iacr.org/2026/3412) — resumo lido
     diretamente, 01 jan 2027: primeira prova de
     intervalo transparente com tamanho e verificação
     constantes e solidez de conhecimento padrão;
     intervalo bilateral = 11 elementos de grupo + 28
     inteiros de λ bits (~2,5 KB sobre curvas
     hiperelípticas).
