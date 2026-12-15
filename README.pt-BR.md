# BankProof — Prova de Valor Bancário

**Prova diária, pública e mecanicamente verificável da consistência dos números reportados de um banco, com compromisso criptográfico para os passivos.**

> O BankProof prova apenas que os números que um banco escolheu reportar satisfazem as regras que ele escolheu declarar, num instante declarado: dos dez invariantes, só o Invariante 8 — o compromisso de Merkle-sum — vincula um relator adverso, e só sobre a lista de passivos que ele entregou; os Invariantes 1–7 reverificam a aritmética do próprio relator; o lado dos ativos é atestação por signatários nomeados, não prova; e um banco que minta na entrada, omita contas que ninguém verifica, ou reescreva um histórico que ninguém arquivou ainda pode publicar um PASS.

> A reserva fracionária é lícita em todos os países do mundo.
> Mesmo assim, bancos já quebraram — e cometeram fraudes contábeis —
> ao longo da história econômica. O problema não é a reserva
> fracionária em si. O problema é que a solvência é afirmada num PDF,
> meses depois, e verificada por poucas pessoas, a portas fechadas.
>
> O Bitcoin resolveu uma versão mais estreita desse problema em
> público: ele é pseudoanônimo, mas qualquer pessoa pode verificar
> o total emitido, a emissão máxima e cada movimentação. O BankProof
> faz a mesma pergunta para os bancos: **um banco pode provar,
> diariamente e em público, que seus números fecham?**

O projeto é aberto e público. Ele quer construir um software que:

1. **Formalize** os invariantes contábeis de um banco
   como afirmações verificáveis por máquina, não como prosa.
2. **Verifique** diariamente os requisitos de capital, liquidez e
   alavancagem de Basileia III / IV, a partir dos mesmos dados, em público.
3. **Publique** valores agregados, com preservação de privacidade, diariamente —
   para acionistas, depositantes e órgãos de fiscalização —
   sem publicar os dados de nenhum depositante individual.
4. **Permita que qualquer pessoa rode a prova de novo** — auditores,
   contadores, matemáticos, reguladores, jornalistas, depositantes.

Este repositório é o ponto de partida: a visão, o modelo formal, o mapa
de Basileia, o modelo de ameaças e um pequeno protótipo funcional.
Não é um banco, não é um regulador e não é uma promessa de que algum
banco seja solvente. É uma ferramenta para tornar essa afirmação verificável.

Versão em inglês: [README.md](README.md). O conteúdo técnico completo
está em inglês nos arquivos de `docs/` — traduções são bem-vindas
(veja [CONTRIBUTING.md](CONTRIBUTING.md)).

## Quem lê a prova — um objeto, quatro públicos

O mesmo objeto de prova diário serve a quatro públicos — o mercado
(depositantes, acionistas, jornalistas), o banco central (autoridade
monetária e supervisor), o fundo garantidor e as seguradoras e
resseguradoras de bancos — cada um lendo dele o que a sua decisão
precisa, e nenhum recebendo dados individuais de contas nem uma
posição em tempo real. O banco central recebe a base verificável sobre
a qual incide o compulsório, não a alíquota; o fundo garantidor recebe
o total verificável de depósitos cobertos e um alerta quando um banco
deixa de provar; as seguradoras são adotantes prospectivos, não
requisitos validados. Detalhes em [paper §8](paper/paper.md) e
[docs/15-adoption-path.md](docs/15-adoption-path.md).

## Estado do verificador (v0.2)

Protótipo sintético (nenhum dado real de banco): 70 testes passando;
raiz do demo `7c65ce54cbe494780420611cc3eb6ec94d0f57c6785abc213456699abc52d062`;
12.400 contas em 775 grupos de 16; CET1 12,40% contra mínimo efetivo de
7,00%; CET1 pré-piso 12,92%. Rode com `python -m bankproof.demo` e
`python -m pytest tests/ -q`.

## Licença — a mais aberta possível

Licença MIT — veja [LICENSE](LICENSE). Use, copie, modifique, venda,
construa um negócio em cima. A única condição é manter o aviso da
licença. A documentação é liberada em CC0 (domínio público), para que
a especificação em si nunca possa ser trancada.
