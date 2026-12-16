# BankProof

**Consistência diária, pública e mecanicamente verificável dos números reportados de um banco, com compromisso criptográfico para os passivos.**

> O BankProof prova apenas que os números que um banco escolheu reportar satisfazem as regras que ele escolheu declarar, num instante declarado: dos dez invariantes, só o Invariante 8 — o compromisso de soma de Merkle — vincula um relator adverso, e só sobre a lista de passivos que ele entregou; os Invariantes 1–7 reverificam a aritmética do próprio relator; o lado dos ativos é atestação por signatários nomeados, não é prova; e um banco que minta na entrada, omita contas que ninguém verifica, ou reescreva um histórico que ninguém arquivou ainda pode publicar um PASS.

Bancos afirmam solvência num PDF, meses depois, a portas fechadas.
O BankProof transforma essa afirmação numa prova que qualquer pessoa
pode rodar de novo — em público, diariamente, a partir dos mesmos
números reportados.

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

O BankProof é um projeto aberto e público para construir um software que:

1. **Formalize** os invariantes contábeis de um banco como afirmações
   verificáveis por máquina, não como prosa.
2. **Verifique** diariamente os requisitos de capital, liquidez e
   alavancagem de Basileia III / IV, a partir dos mesmos dados, em público.
3. **Publique** valores agregados, com preservação de privacidade,
   diariamente — para acionistas, depositantes e supervisores — sem
   publicar os dados de nenhum depositante individual.
4. **Permita que você rode a prova de novo** — auditores, contadores,
   matemáticos, reguladores, jornalistas, depositantes.

Este repositório é o ponto de partida: a visão, o modelo formal, o
mapa de Basileia, o modelo de ameaças e um protótipo funcional.
Não é um banco, não é um regulador, não é uma garantia e não é uma
promessa de que algum banco seja solvente. É uma ferramenta para
tornar essa afirmação verificável.

Idiomas: [English](README.md) · [Português (Brasil)](README.pt-BR.md) ·
[Español](README.es.md) · [Français](README.fr.md)

A documentação técnica completa está em inglês nos arquivos de
`docs/` — o inglês é o texto canônico e prevalece em caso de conflito.
Traduções são bem-vindas (veja [CONTRIBUTING.md](CONTRIBUTING.md) e
[docs/23-multilingual-docs.md](docs/23-multilingual-docs.md)).

## A ideia central, num parágrafo

O balanço de um banco deve satisfazer sempre
`Ativos = Passivos + Patrimônio`. Capital não é uma impressão — é uma
razão: o capital principal (CET1) sobre os ativos ponderados pelo
risco, com pisos definidos por Basileia. Liquidez também não é uma
impressão: a razão de cobertura de liquidez (LCR) e a razão de
financiamento estável líquido (NSFR) são aritmética. Se essas
afirmações forem escritas como invariantes formais, alimentadas com
dados atestados e com marca de tempo, e publicadas com compromissos
criptográficos (árvores de soma de Merkle para os passivos,
atestações assinadas para os ativos), a solvência deixa de ser uma
afirmação e vira uma prova que qualquer pessoa pode verificar — e a
falha em provar fica visível imediatamente, não no próximo relatório
trimestral.

## Quem lê a prova — um objeto, quatro públicos

O mesmo objeto de prova diário serve a quatro públicos, cada um lendo
dele o que a sua decisão precisa, e nenhum recebendo dados
individuais de contas nem uma posição em tempo real — a afirmação é
uma prova diária verificada, não um fluxo ao vivo:

| Público | Recebe | Não recebe |
|---|---|---|
| Mercado (depositantes, acionistas, jornalistas, público) | Objeto de prova completo + veredito por invariante, diariamente | Saldos individuais; um juízo sobre se o banco *vai* quebrar |
| Banco central (autoridade monetária + supervisor) | O mesmo objeto público + uma série agregada verificável da base de depósitos sobre a qual incide o compulsório; um alarme público quando um banco deixa de provar | Dados confidenciais de supervisão; qualquer poder de fixar a alíquota do compulsório a partir da prova (a prova verifica a *base*, não a *alíquota*) |
| Fundo garantidor de depósitos | Totais verificáveis de depósitos cobertos por instituição + alerta (AUSENTE/FALHA) + provas de inclusão por credor na resolução | Identidades e saldos de depositantes em massa; prova da solvência do próprio fundo; uma lista pronta de credores (isso é do liquidante) |
| Seguradoras / resseguradoras de bancos | Objeto de prova + série histórica verificável por banco e por sistema, para subscrição de risco | Detalhe da carteira de crédito; uma previsão de quebra; uma classificação — o BankProof é um insumo de subscrição, não um substituto dela |

Seguradoras e resseguradoras são adotantes prospectivos, não
requisitos validados: nenhuma seguradora foi consultada na
preparação deste desenho. Veja
[docs/15-adoption-path.md](docs/15-adoption-path.md).

## O que o BankProof é — e o que não é

| É | Não é |
|---|---|
| Uma especificação pública + implementação de referência | Um banco, uma CBDC ou uma moeda nova |
| Um sistema de prova para números *reportados* | Uma garantia de que os números reportados são verdadeiros |
| Agregação com preservação de privacidade (nenhum depositante individual publicado) | Um vazamento de dados de clientes |
| Compatível com a reserva fracionária | Uma proposta de abolir a reserva fracionária |
| Uma ferramenta para auditores, supervisores e o público | Um substituto para auditores ou supervisores |

O limite honesto importa: o software pode provar que ativos,
passivos e ponderações de risco *reportados* satisfazem as regras.
Ele não pode provar que um banco não mentiu na porta de entrada dos
dados. É por isso que o desenho combina verificação formal com
atestação independente, amostragem, reconciliação contra sistemas de
pagamento e responsabilidade legal por atestação falsa. Veja
[docs/07-threat-model-and-limits.md](docs/07-threat-model-and-limits.md).

## Estado atual

- **v0.2** — verificador Python endurecido dos invariantes 1–10
  (aritmética exata com `Decimal`, vetores dourados, testes de
  propriedade) e uma segunda implementação em JavaScript sem
  dependências (`impl-js/`), que reverifica os mesmos objetos de
  prova com os mesmos hashes e vereditos. Portes Go e C do núcleo de codificação
  canônica conferem com Python e JavaScript.
- **v0.3** — piloto **emulado**: publicação diária assinada e
  encadeada sobre contas sintéticas, reconciliação contra liquidação
  emulada e participação emulada nos agregados monetários, auditor
  emulado e fluxo emulado de prova de inclusão do depositante
  (docs/19). Instituição real, dados reais e depositantes reais são
  limites de implantação, não travas do desenho.
- **v1.0 (fechado em 2026-12-15; ver CHANGELOG.md)** — formato do objeto de prova v1 congelado
  (`spec/FORMAT-V1.md`); relatório ao supervisor em forma emulada
  (docs/20); painel de comparação entre bancos em forma emulada,
  sem ranking (docs/21); proxy diário verificável de M1 em forma
  emulada, com cobertura explícita (docs/22); documentação
  multilíngue (este arquivo e os irmãos ES/FR, docs/23); pacote de
  engajamento formal preparado e não enviado (docs/24); CLI de
  verificação para estranhos e kit de conformidade (docs/25). A aceitação
  por instituições reais e por um supervisor real é limite de
  implantação, não algo que este repositório possa provar.

Nada aqui é software de produção e nada aqui deve ser usado para
julgar um banco real. Todos os exemplos são sintéticos; nenhum dado
real de banco ou de cliente está incluído. O roteiro completo está
em [ROADMAP.md](ROADMAP.md).

## Como rodar e verificar

Menos de 5 minutos, sem contas, sem dados reais de banco — tudo é
sintético. Você precisa de Python 3.10+.

```bash
git clone https://github.com/ScorpionCodeBr/bank-proof.git
cd bank-proof
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[test]"
python -m bankproof.demo
python -m bankproof verify spec/proof-object.example.json
python -m pytest tests/ -q
```

O demo é o primeiro resultado (segundos). O comando `verify` no
exemplo incluído deve imprimir **INCOMPLETE** e sair com código 1 —
isso não é falha de instalação: o exemplo não tem assinatura do
banco, recibo de arquivista nem âncora, e a raiz não pode ser
recomputada sem a lista de folhas, então um verificador honesto não
pode chamá-lo de PASS. A suíte completa leva alguns minutos.

Suíte de testes: 264 testes passando (`python -m pytest tests/ -q`).
O demo sintético calcula razões de capital, alavancagem, LCR e NSFR,
monta a árvore de soma de Merkle sobre os passivos e emite uma prova
de inclusão para uma conta pseudonimizada — provando o total sem
revelar as outras.

## Licença — a mais aberta possível

Licença MIT para o código — veja [LICENSE](LICENSE). Use, copie,
modifique, venda, construa um negócio em cima. A única condição é
manter o aviso da licença. A documentação neste repositório é
liberada em CC0 (domínio público), salvo indicação contrária num
arquivo, para que a especificação em si nunca possa ser trancada.
