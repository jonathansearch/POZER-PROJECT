# Les jeux — **une section de RATISS**, pas la langue

> Rappel : RATISS est une langue **sectionnelle** (voir `../langue/README.md`).
> Ce dossier est **une** section : celle où les points sont des **candidats d'une grille**.
> La langue est plus large — la section binaire, les quantités, la géométrie, la topologie et le
> coût sont ailleurs, et ils sont tout aussi réels.

## La convention

```text
jeux/
└── <nom-du-jeu>/
    ├── README.md          ce que le jeu est, ce que la langue y apporte, les résultats
    ├── <jeu>.py           le moteur (encodage en couche, solveur, mesures)
    ├── mesure.py          la campagne : la mesure suit-elle la difficulté ?
    ├── resultats/         les sorties brutes, rejouables
    └── (autres .py)       outils spécifiques au jeu
```

**Trois règles :**

1. **Aucune dépendance entre jeux.** Chaque dossier est autonome : `python3 <jeu>.py` doit
   fonctionner seul.
2. **Chaque jeu publie sa mesure.** Pas « ça marche » : un nombre, avec sa campagne.
3. **Les échecs restent.** Si un jeu ne se laisse pas décrire par la langue, on le dit.

## L'index

### Fait

| jeu | niche | ce que la langue apporte | état |
|---|---|---|---|
| **sudoku** | grilles logiques | le **gel** mesure la difficulté (`ρ = −0,999`) ; le nombre d'indices ne prédit rien | ✅ prototype |
| **mastermind** | déduction | le **diamètre** mesure la difficulté (`ρ = +0,820`) ; le gel est **tardif** | ✅ prototype |
| **kakuro** | quantités (sommes) | **unicité ⟺ gel total** ; la disposition commande tout ; **pas de zone de viscosité** | ✅ prototype |
| **logigramme** | binaire par implication | le **gel** discrimine (`ρ = −0,997`) ; le nombre d'indices échoue ; **90 % saturés** | ✅ prototype |

### Prévu

| jeu | niche | ce que la langue devrait apporter |
|---|---|---|
| nonogrammes | grilles logiques | idem, avec des contraintes de ligne |
| **règles métier** | contraintes d'entreprise | contradictions, champs forcés, ensemble minimal à retirer |
| **dépendances** | contraintes logicielles | sous-ensemble conflictuel minimal |
| tests combinatoires | contraintes industrielles | couverture `t-wise` minimale |

## Le critère d'entrée d'un jeu

Un jeu entre dans ce dépôt s'il répond **oui** à ces trois questions :

1. Peut-on l'écrire comme une **couche** (points, contraintes) ?
2. A-t-il un **gel** non trivial (des faits forcés) ?
3. Sa difficulté se **mesure**-t-elle sans le résoudre ?

Si la réponse 3 est non, le jeu reste dehors : il n'apporte rien à la langue.
