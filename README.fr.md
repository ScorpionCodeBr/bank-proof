# BankProof

**Cohérence quotidienne, publique et mécaniquement vérifiable des chiffres déclarés d'une banque, avec engagement cryptographique pour les passifs.**

> BankProof prouve seulement que les chiffres qu'une banque a choisi de déclarer satisfont les règles qu'elle a choisi d'énoncer, à un instant déclaré : sur les dix invariants, seul l'Invariant 8 — l'engagement de somme de Merkle — lie un déclarant adverse, et seulement sur la liste de passifs qu'il a fournie ; les Invariants 1–7 revérifient l'arithmétique du déclarant lui-même ; le côté des actifs est une attestation par des signataires nommés, ce n'est pas une preuve ; et une banque qui ment à l'entrée, omet des comptes que personne ne vérifie, ou réécrit un historique que personne n'a archivé peut encore publier un PASS.

Les banques affirment leur solvabilité dans un PDF, des mois plus
tard, à huis clos. BankProof transforme cette affirmation en une
preuve que chacun peut réexécuter — en public, chaque jour, à partir
des mêmes chiffres déclarés.

> La réserve fractionnaire est licite dans tous les pays du monde.
> Les banques ont pourtant fait faillite — et commis des fraudes
> comptables — tout au long de l'histoire économique. Le problème
> n'est pas la réserve fractionnaire elle-même. Le problème est que
> la solvabilité est affirmée dans un PDF, des mois plus tard, et
> vérifiée par quelques personnes à huis clos.
>
> Bitcoin a résolu une version plus étroite de ce problème en public :
> il est pseudonyme, mais chacun peut vérifier le total émis,
> l'émission maximale et chaque mouvement. BankProof pose la même
> question pour les banques : **une banque peut-elle prouver, chaque
> jour et en public, que ses chiffres tombent juste ?**

BankProof est un projet ouvert et public visant à construire un
logiciel qui :

1. **Formalise** les invariants comptables d'une banque comme des
   énoncés vérifiables par machine, non comme de la prose.
2. **Vérifie** chaque jour les exigences de capital, de liquidité et
   de levier de Bâle III / IV, à partir des mêmes données, en public.
3. **Publie** des valeurs agrégées, préservant la vie privée, chaque
   jour — pour les actionnaires, les déposants et les superviseurs —
   sans publier les données d'aucun déposant individuel.
4. **Vous permet de réexécuter la preuve** — auditeurs, comptables,
   mathématiciens, régulateurs, journalistes, déposants.

Ce dépôt est le point de départ : la vision, le modèle formel, la
correspondance avec Bâle, le modèle de menaces et un prototype
fonctionnel. Ce n'est pas une banque, ce n'est pas un régulateur, ce
n'est pas une garantie et ce n'est pas une promesse qu'une banque
quelconque est solvable. C'est un outil pour rendre cette affirmation
vérifiable.

Langues : [English](README.md) · [Português (Brasil)](README.pt-BR.md) ·
[Español](README.es.md) · [Français](README.fr.md)

La documentation technique complète est en anglais dans les fichiers
de `docs/` — l'anglais est le texte canonique et prévaut en cas de
conflit. Les traductions sont bienvenues (voir
[CONTRIBUTING.md](CONTRIBUTING.md) et
[docs/23-multilingual-docs.md](docs/23-multilingual-docs.md)).

## L'idée centrale, en un paragraphe

Le bilan d'une banque doit toujours satisfaire
`Actifs = Passifs + Fonds propres`. Le capital n'est pas une
impression — c'est un ratio : les fonds propres de base (CET1)
rapportés aux actifs pondérés par le risque, avec des planchers
fixés par Bâle. La liquidité n'est pas non plus une impression : le
ratio de couverture de liquidité (LCR) et le ratio de financement
stable net (NSFR) sont de l'arithmétique. Si ces énoncés sont écrits
comme des invariants formels, alimentés par des données attestées et
horodatées, et publiés avec des engagements cryptographiques (arbres
de somme de Merkle pour les passifs, attestations signées pour les
actifs), la solvabilité cesse d'être une affirmation et devient une
preuve que chacun peut vérifier — et l'absence de preuve devient
visible immédiatement, non dans le prochain rapport trimestriel.

## Qui lit la preuve — un objet, quatre publics

Le même objet de preuve quotidien sert quatre publics, chacun y
lisant ce que sa décision exige, et aucun ne recevant de données de
comptes individuels ni de position en temps réel — l'affirmation est
une preuve quotidienne vérifiée, non un flux en direct :

| Public | Reçoit | Ne reçoit pas |
|---|---|---|
| Marché (déposants, actionnaires, journalistes, public) | Objet de preuve complet + verdict par invariant, chaque jour | Soldes individuels ; un jugement sur le fait que la banque *va* faire faillite |
| Banque centrale (autorité monétaire + superviseur) | Le même objet public + une série agrégée vérifiable de la base de dépôts sur laquelle les réserves obligatoires sont prélevées ; une alarme publique quand une banque cesse de prouver | Données confidentielles de supervision ; aucun pouvoir de fixer le taux des réserves obligatoires à partir de la preuve (la preuve vérifie la *base*, non le *taux*) |
| Fonds de garantie des dépôts | Totaux vérifiables des dépôts couverts par institution + alerte (ABSENT/ÉCHEC) + preuves d'inclusion par créancier en résolution | Identités et soldes des déposants en masse ; preuve de la solvabilité du fonds lui-même ; une liste prête de créanciers (c'est celle du liquidateur) |
| Assureurs / réassureurs de banques | Objet de preuve + série historique vérifiable par banque et par système, pour la souscription | Détail du portefeuille de crédit ; une prévision de faillite ; une notation — BankProof est un intrant de souscription, non un substitut à celle-ci |

Les assureurs et réassureurs sont des adoptants prospectifs, non des
exigences validées : aucun assureur n'a été consulté lors de la
préparation de cette conception. Voir
[docs/15-adoption-path.md](docs/15-adoption-path.md).

## Ce que BankProof est — et n'est pas

| C'est | Ce n'est pas |
|---|---|
| Une spécification publique + une implémentation de référence | Une banque, une CBDC ou une nouvelle monnaie |
| Un système de preuve pour des chiffres *déclarés* | Une garantie que les chiffres déclarés sont vrais |
| Une agrégation préservant la vie privée (aucun déposant individuel publié) | Une fuite de données clients |
| Compatible avec la réserve fractionnaire | Une proposition d'abolir la réserve fractionnaire |
| Un outil pour les auditeurs, les superviseurs et le public | Un substitut aux auditeurs ou aux superviseurs |

La limite honnête compte : le logiciel peut prouver que les actifs,
passifs et pondérations de risque *déclarés* satisfont les règles.
Il ne peut pas prouver qu'une banque n'a pas menti à la porte
d'entrée des données. C'est pourquoi la conception associe la
vérification formelle à l'attestation indépendante, à
l'échantillonnage, à la réconciliation avec les systèmes de paiement
et à la responsabilité juridique en cas d'attestation fausse. Voir
[docs/07-threat-model-and-limits.md](docs/07-threat-model-and-limits.md).

## État actuel

- **v0.2** — vérificateur Python durci des invariants 1–10
  (arithmétique exacte avec `Decimal`, vecteurs dorés, tests de
  propriété) et une seconde implémentation en JavaScript sans
  dépendances (`impl-js/`), qui revérifie les mêmes objets de preuve
  avec les mêmes hachages et verdicts. Les portages Go et C du noyau d'encodage
  canonique concordent avec Python et JavaScript.
- **v0.3** — pilote **émulé** : publication quotidienne signée et
  chaînée sur des comptes synthétiques, réconciliation contre un
  règlement émulé et une part émulée des agrégats monétaires,
  auditeur émulé et flux émulé de preuve d'inclusion du déposant
  (docs/19). Une institution réelle, des données réelles et des
  déposants réels sont des limites de déploiement, non des blocages
  de la conception.
- **v1.0 (clos le 2026-12-15 ; voir CHANGELOG.md)** — format de l'objet de preuve v1 gelé
  (`spec/FORMAT-V1.md`) ; rapport au superviseur sous forme émulée
  (docs/20) ; tableau de comparaison entre banques sous forme
  émulée, sans classement (docs/21) ; proxy quotidien vérifiable de
  M1 sous forme émulée, avec couverture explicite (docs/22) ;
  documentation multilingue (ce fichier et ses frères PT-BR/ES,
  docs/23) ; dossier d'engagement formel préparé et non envoyé
  (docs/24) ; CLI de vérification pour les tiers et kit de
  conformité (docs/25). L'acceptation par des institutions réelles et par un
  superviseur réel est une limite de déploiement, non quelque chose
  que ce dépôt puisse prouver.

Rien ici n'est un logiciel de production et rien ici ne doit servir à
juger une banque réelle. Tous les exemples sont synthétiques ; aucune
donnée réelle de banque ou de client n'est incluse. La feuille de
route complète est dans [ROADMAP.md](ROADMAP.md).

## Comment exécuter et vérifier

Moins de 5 minutes, sans comptes, sans données réelles de banque —
tout est synthétique. Il vous faut Python 3.10+.

```bash
git clone https://github.com/ScorpionCodeBr/bank-proof.git
cd bank-proof
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[test]"
python -m bankproof.demo
python -m bankproof verify spec/proof-object.example.json
python -m pytest tests/ -q
```

La démo est le premier résultat (quelques secondes). La commande
`verify` sur l'exemple fourni doit afficher **INCOMPLETE** et sortir
avec le code 1 : ce n'est pas un échec d'installation ; l'exemple ne
porte ni signature de banque, ni reçu d'archiviste, ni ancre, et sa
racine ne peut pas être recalculée sans la liste des feuilles, donc
un vérificateur honnête ne peut pas l'appeler PASS. La suite
complète prend quelques minutes.

Suite de tests : 264 tests réussis (`python -m pytest tests/ -q`).
La démo synthétique calcule les ratios de capital, de levier, le LCR
et le NSFR, construit l'arbre de somme de Merkle sur les passifs et
émet une preuve d'inclusion pour un compte pseudonymisé — prouvant le
total sans révéler les autres.

## Licence — la plus ouverte possible

Licence MIT pour le code — voir [LICENSE](LICENSE). Utilisez-le,
copiez-le, modifiez-le, vendez-le, construisez une entreprise
dessus. La seule condition est de conserver l'avis de licence. La
documentation de ce dépôt est libérée sous CC0 (domaine public),
sauf indication contraire dans un fichier, afin que la spécification
elle-même ne puisse jamais être enfermée.
