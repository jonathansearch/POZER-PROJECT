# Monty Hall — la masse et sa direction

> Une section de RATISS. Les points sont les **trois portes**, chaque pôle porte une **masse**, et
> la masse totale vaut **1** — elle se conserve, comme dans un **transfert**.
> Voir `../../langue/README.md` pour la langue entière.

---

## Le problème

Trois portes : une voiture, deux chèvres. Vous choisissez `A`. L'animateur ouvre `C` : une chèvre.
**Faut-il garder `A` ou changer pour `B` ?**

## La réponse de la langue, en une ligne

> **La masse de la porte ouverte ne disparaît pas. Elle se conserve. La seule question est : où
> va-t-elle ?**

Et la réponse dépend d'**une seule chose** : est-ce que l'animateur **savait** où est la voiture ?

| | mouvement | après | garder | changer |
|---|---|---|---|---|
| **l'animateur SAIT** | **TRANSFERT** : sa masse part **entière** vers l'autre porte fermée | `(1/3, 2/3, 0)` | `1/3` | **`2/3`** |
| **il ne sait PAS** | **DEMI-ROTATION** : sa masse se **partage** en deux moitiés | `(1/2, 1/2, 0)` | `1/2` | `1/2` |

**La somme vaut `1` dans les deux cas.** Le calcul est le même. **Seule la direction du mouvement
change.**

```text
départ : (0.333, 0.333, 0.333)   somme = 1.000
TRANSFERT      : (0.333, 0.667, 0.000)   somme = 1.000   -> changer gagne 0.667
DEMI-ROTATION  : (0.500, 0.500, 0.000)   somme = 1.000   -> changer gagne 0.500
```

## La simulation (10 000 parties)

| animateur | parties retenues | garder | changer |
|---|---|---|---|
| **qui SAIT** | 10 000 | 33,8 % | **66,2 %** |
| **qui NE SAIT PAS** | 6 726 | 50,3 % | 49,7 % |

*Dans le second cas, `1/3` des parties sont annulées : l'animateur a révélé la voiture.*

**Le modèle et la simulation donnent la même chose.** Ce n'est pas une coïncidence : c'est la même
contrainte, écrite deux fois.

## Ce que la langue apporte ici, et qu'aucune explication classique ne donne

Les explications habituelles disent : *« votre porte garde `1/3`, l'autre récupère les `2/3` »*.
C'est vrai, mais **on ne voit pas pourquoi**.

Avec les objets de la langue, on voit **le mécanisme** :

1. il y a une **masse** de `1` répartie sur trois pôles ;
2. elle **se conserve** — c'est l'invariant du **transfert** ;
3. quand un pôle est révélé, **sa masse doit aller quelque part** ;
4. **si l'animateur sait**, elle va **toute** vers l'autre porte fermée → **transfert** → `2/3` ;
5. **s'il ne sait pas**, elle se **partage** → **demi-rotation** → `1/2`.

> **`1/2` ou `2/3` n'est pas un débat d'intuition. C'est une question de direction.**

## L'avertissement, et il est dans le brief

Les probabilités supposent que l'animateur :

1. **connaît** la bonne porte ;
2. ouvre **toujours** une porte avec une chèvre ;
3. propose **toujours** de changer.

**La simulation illustre. Elle ne démontre pas.** La démonstration tient dans la phrase du § 2 :
la masse se conserve, et sa direction dépend de ce que l'animateur savait.

> **Un des trois points casse, et le résultat change.** C'est exactement ce que montre la
> comparaison transfert / demi-rotation.

## La visualisation 3D — pour la vidéo

`visualisation-3d.html` — **un seul fichier, aucune dépendance, aucune connexion** : tu l'ouvres,
tu enregistres.

**Ce qu'on voit :**

| élément | ce qu'il montre |
|---|---|
| la **barre en haut** | les trois masses en pourcentage, avec `somme = 100.0 %` **qui ne bouge jamais** |
| les **orbes violets** | la masse de chaque porte — leur taille est la probabilité |
| la **balle bleue** | la masse **en transit** entre la porte ouverte et la porte qui la reçoit |
| la **chèvre** | la porte révélée |
| le **verdict** | `garder` / `changer`, recalculé par la simulation si tu cliques |

**Projection 3D réelle** : caméra en perspective, sol en grille, portes avec épaisseur, porte qui
s'ouvre en pivotant. Tout est calculé à la main dans le canvas — **rien à installer**.

### Les paramètres d'URL (pour le tournage)

| URL | effet |
|---|---|
| `visualisation-3d.html` | le mode **TRANSFERT**, lecture complète |
| `visualisation-3d.html?mode=demi` | démarre en **DEMI-ROTATION** |
| `visualisation-3d.html?t=7000` | saute **au verdict** |
| `visualisation-3d.html?t=4400&pause=1` | **fige** l'image au moment où la balle est en vol |

**Conseil** : `F11` pour le plein écran, puis enregistre. La fenêtre peut être en `9:16` (le cadrage
s'adapte) ou en `16:9`.

## Fichiers

| fichier | rôle |
|---|---|
| `monty.py` | le modèle (transfert et demi-rotation) + la simulation appariée |
| `visualisation-3d.html` | **la simulation visuelle 3D**, un seul fichier, hors ligne |
| `resultats/SIMULATION.txt` | la sortie complète, prête à l'écran |
| `SCRIPT-VIDEO.md` | le script de la vidéo : accroche, plans, texte, chiffres |

## Ce qui reste à faire

| étape | état |
|---|---|
| variante à `4` portes (l'animateur en ouvre `2`) | ⏳ prédiction : `1/4` contre `3/4` |
| variante où l'animateur **peut** ouvrir la voiture | ⏳ |
| version interactive (le spectateur choisit) | ⏳ |
