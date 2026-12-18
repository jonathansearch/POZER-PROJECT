# Les applications — les sections **non-jeu**

> Une section de RATISS, comme les jeux — mais appliquée au **travail**, pas au divertissement.
> Voir `../langue/README.md` pour la langue entière.

## La convention

Identique aux jeux : **un dossier par application, code autonome, résultat mesuré, échecs
conservés.**

```text
applications/
└── <nom>/
    ├── README.md      ce que c'est, ce que la langue apporte, les chiffres
    ├── <nom>.py       le moteur
    ├── mesure.py      la campagne
    └── resultats/     les sorties brutes
```

## L'index

### Fait

| application | section | ce que la langue apporte | état |
|---|---|---|---|
| **règles métier** | contraintes d'entreprise | **MUS ≈ 4 règles** (la contradiction est locale) · bord à `δ ≈ 1,5` · MSC | ✅ prototype |
| **dépendances** | contraintes logicielles | **formule exacte** `P = 1 − (1/V)^(R−1)` · MUS = 2 · la panne vient de la **structure** | ✅ prototype |
| **RBAC Kubernetes** | contrôle d'accès | **pas de bord** (monotone) · **révocation minimale** · **0 faux positif** sur 3 vrais manifestes | ✅ prototype |
| **tests `t-wise`** | contraintes industrielles | `20` tests au lieu de `59 049` (**2 952×**) · glouton à `≈ 1,9×` du plancher · **`t=3` = couvrir les triangles** | ✅ prototype |

### Prévu

| application | section | ce que la langue devrait apporter |
|---|---|---|

## Pourquoi ces applications et pas d'autres

Le critère est le même que pour les jeux : la langue doit apporter **une mesure**, pas juste un
solveur. Ici, elle apporte trois choses qu'aucun solveur ne vend :

1. **le bord d'impossibilité** — quand le système casse ;
2. **le gel** — ce qui est forcé quoi qu'il arrive ;
3. **l'ensemble minimal** — ce qu'il faut retirer, en petit nombre.
