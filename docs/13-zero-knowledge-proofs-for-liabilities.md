# 13 — Provas de conhecimento zero para passivos: o estado da arte

*Documento criado na rodada de pesquisa 11 (7 dez 2026), último tópico
da fila original (#10). Complementa `docs/04` (a árvore de soma de
Merkle) e `docs/09 §9.5` (a prática de prova de reservas). Tudo aqui
é sobre **como provar** — os sistemas de prova, as afirmações exatas
que eles sustentam e os seus custos. Nenhum dado real de banco,
nenhuma afirmação sobre a solvência de um banco nomeado.*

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
- **Buterin (2022).** "Having a safe CEX: proof of solvency and
  beyond", 19 nov 2022 (já citado em `docs/09 §9.5`). Buterin
  propõe duas construções: a árvore de soma de Merkle e um
  protocolo baseado em KZG com um IOP personalizado para a prova
  da soma (o "KZG-Sum IOP"). A segunda existe precisamente
  porque a primeira vaza informação: num caminho de inclusão, o
  utilizador vê as somas dos sub-árvores irmãs.
- **Chu, La Duca & Gomes (2022).** "SNARKed Merkle Sum Tree: A
  Practical Proof-of-Solvency Protocol based on Vitalik's
  Proposal", *Ethereum Research* (ethresear.ch), dezembro de
  2022. Implementação prática da proposta de Buterin: a árvore de
  soma de Merkle colocada dentro de um circuito zk-SNARK, de modo
  que a inclusão, a não-negatividade e a correcção da soma passam
  a ser verificadas pelo circuito, não pelo construtor da árvore.
  É a ponte directa entre a prática de 2022 (`docs/09 §9.5.2–
  §9.5.3`) e a teoria dos sistemas de prova (§13.3).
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

- **SP1 (Succinct, 2024).** zkVM de uso geral, 100% open-source,
  programas em Rust compilados para RISC-V (rv32im), assente no
  Plonky3 com o corpo BabyBear e o hash Poseidon2, com
  pré-compilações criptográficas e um pipeline de enrolamento
  recursivo STARK-para-SNARK para verificação em cadeia. Usado
  pela AggLayer da Polygon e pela ponte Blobstream da Celestia,
  entre outros.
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
  StarkWare na mesma comparação (benchmark do fornecedor, não
  verificado de forma independente neste round).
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
  segundo trabalho de sistematização do mesmo ano, "SoK:
  Hash-Based Polynomial Commitments and Low-Degree Tests: From
  FRI to Basefold, STIR, and WHIR", chega à mesma conclusão pelo
  outro lado: o eixo demonstrável-vs.-conjecturado, e não a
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
perde em tamanho. Segundo, a coluna "pós-quântico" não é um detalhe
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
    Proposal". *Ethereum Research* (ethresear.ch), dez 2022.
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
17. Succinct Labs (2024). SP1 — zkVM de uso geral, open-source,
    RISC-V sobre Plonky3 (documentação do projecto).
18. Skatharoudis, C. (2026). "The Small-Field Turn in Succinct
    Proofs: A Systematization of Finite-Field Choice in Modern
    SNARKs and STARKs". IACR ePrint 2026/1371.
19. "SoK: Hash-Based Polynomial Commitments and Low-Degree Tests:
    From FRI to Basefold, STIR, and WHIR" (2026) — sistematização
    citada via Skatharoudis (2026) e via SNARK Express; autores e
    número ePrint não confirmados neste round (ver log da ronda 11).
