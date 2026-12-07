# BankProof — Prova de Valor Bancário

**Prova formal e em tempo real da solvência de um banco.**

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
> continuamente e em público, que seus números fecham?**

O projeto é aberto e público. Ele quer construir um software que:

1. **Formalize** os invariantes contábeis de um banco como o Lean
   formaliza a matemática — como afirmações verificáveis por máquina,
   não como prosa.
2. **Verifique** continuamente os requisitos de capital, liquidez e
   alavancagem de Basileia III / IV, a partir dos mesmos dados, em público.
3. **Publique** valores agregados, com preservação de privacidade, em
   tempo real — para acionistas, depositantes e órgãos de fiscalização —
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

## Licença — a mais aberta possível

Licença MIT — veja [LICENSE](LICENSE). Use, copie, modifique, venda,
construa um negócio em cima. A única condição é manter o aviso da
licença. A documentação é liberada em CC0 (domínio público), para que
a especificação em si nunca possa ser trancada.
