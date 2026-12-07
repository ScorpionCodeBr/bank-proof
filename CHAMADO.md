# Chamado — o BankProof precisa de você

**Um banco deveria conseguir provar, todo dia, em público, que
seus números fecham. Hoje ele não consegue — não porque a
matemática seja difícil, mas porque ninguém construiu a prova.
Ajude a construir.**

## O problema, em 60 segundos

A reserva fracionária é lícita em todos os lugares. Os bancos
criam a maior parte do dinheiro que usamos — quando um banco faz
um empréstimo, ele cria um depósito correspondente (Banco da
Inglaterra, McLeay, Radia & Thomas, 2014). Isso é normal. O que
não é normal é a solvência ser afirmada num PDF trimestral e
verificada por amostragem, a portas fechadas — enquanto a
história mostra bancos quebrando e cometendo fraude contábil:
o Lehman Brothers tirou ~US$ 50 bilhões do balanço no fim do
trimestre com o "Repo 105" (Relatório Valukas, 2010); o Silicon
Valley Bank divulgou US$ 15,2 bilhões de perdas não realizadas
— 95% do seu patrimônio — numa nota de rodapé, e quebrou dias
depois que o mercado percebeu (Federal Reserve, 2023). O
Bitcoin, pseudoanônimo como é, prova sua oferta total em
público. Um banco deveria conseguir, no mínimo, o mesmo para
seus passivos.

**O BankProof é a ferramenta para tornar essa afirmação
verificável:** invariantes formais (no espírito do Lean),
índices de Basileia III calculados diariamente a partir dos
mesmos dados, passivos provados por árvore de Merkle, ativos
ancorados por atestados assinados — publicados em tempo real,
e qualquer pessoa pode rodar a prova de novo.

Leia as evidências primeiro:
[`docs/09-theoretical-foundations.md`](docs/09-theoretical-foundations.md).
O documento cita autores e documentos reais, e diz com
honestidade o que o sistema *não* pode provar.

## Quem precisamos — quatro profissões, uma mesa

- **Contadores e auditores** — definir o que "fechar" significa,
  com precisão. Corrigir o mapa de Basileia, as regras de
  avaliação, o desenho dos atestados. Dizer onde um banco
  ainda conseguiria esconder.
- **Matemáticos e métodos formais** — transformar os invariantes
  em provas verificadas por máquina. Completar o esboço em Lean.
- **Engenheiros de banco e supervisores** — dizer que dados
  podem de fato ser atestados, e com que frequência, sem quebrar
  o banco. O que o core banking realmente exporta?
- **Economistas e banqueiros centrais** — contestar a análise de
  criação de moeda e Pix/M1–M4. O que deveria ser um M1 em
  tempo real?
- **Segurança da informação** — atacar o próprio sistema de prova.
  Roubar a chave (em teste), quebrar a cadeia, envenenar a
  ingestão. Depois dizer como impedir.
- **Desenvolvedores** — segunda implementação (Rust/Go),
  painel, verificador que uma depositante usa em 30 segundos.
- **Tradutores e comunicadores** — a especificação precisa ser
  legível em PT-BR, ES, FR — e por uma depositante que nunca
  estudou contabilidade.

Ninguém precisa saber as quatro áreas. Traga a sua.

## O que fazer na primeira semana

1. **Leia a visão e o modelo de ameaças** (`docs/01`, `docs/07`).
   Se discordar de um limite que afirmamos, abra uma issue —
   com fonte. Discordância com evidência é a contribuição mais
   valiosa que existe.
2. **Escolha uma tarefa inicial** (issues `good-first`): corrigir
   um número de Basileia com citação do BIS; adicionar um teste;
   traduzir um documento; contestar uma hipótese.
3. **Não traga dados reais.** Somente dados sintéticos, claramente
   rotulados. Nunca cole dados reais de clientes, contas ou de
   dentro de um banco — nem "anonimizados".

## O que prometemos

- **Honestidade sobre os limites.** Não afirmaremos que o sistema
  prova o que ele não pode provar.
- **Crédito em público.** Contribuições registradas; especificação
  em CC0, código em MIT — ninguém é dono da prova.
- **Um piloto real, não um papel perpétuo.** O roadmap termina
  num banco cooperativo publicando provas diárias.

## Participe

Abra uma issue ou um pull request — uma ideia por vez, com fonte.
Perguntas são bem-vindas nas issues; os mantenedores respondem
em público, para a próxima pessoa aprender também.

*BankProof — um sistema bancário mundial mais sólido, crível e
auditável em tempo real. Começando agora, em aberto.*
