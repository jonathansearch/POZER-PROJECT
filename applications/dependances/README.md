# Dépendances — la section **contraintes logicielles**

> Une section de RATISS. Les points sont des couples **(paquet, version)**, les polarités
> *installé / non installé*. Voir `../../langue/README.md` pour la langue entière.

**Pour qui** : npm, pip, apt, cargo.
**Le problème réel** : *« pourquoi ces deux paquets ne s'installent-ils pas ensemble ? »*

---

## L'encodage

| RATISS | dépendances |
|---|---|
| points | les couples `(paquet, version)` |
| polarités | installé / non installé |
| couche | l'univers (une version par paquet) + les dépendances |
| **bord d'impossibilité** | la requête n'est pas installable |
| **gel** | les versions **forcées** |
| **MUS** | le sous-ensemble **minimal** de paquets demandés qui se contredit |

## Le résultat principal : une **formule exacte**

> **Prédiction écrite avant la mesure :** si `R` paquets épinglent chacun une version tirée
> uniformément parmi `V` versions d'une dépendance partagée, alors
>
> **`P(conflit) = 1 − (1/V)^(R−1)`**

`200` tirages par point :

| `V` | `R` | **mesuré** | **formule** | écart |
|---|---|---|---|---|
| 2 | 2 | 48,5 % | 50,0 % | 1,5 % |
| 2 | 3 | 77,0 % | 75,0 % | 2,0 % |
| 2 | 4 | 87,0 % | 87,5 % | 0,5 % |
| 3 | 2 | 69,0 % | 66,7 % | 2,3 % |
| 3 | 3 | 88,0 % | 88,9 % | 0,9 % |
| 3 | 4 | 96,0 % | 96,3 % | **0,3 %** |
| 4 | 2 | 68,5 % | 75,0 % | 6,5 % |
| 4 | 4 | 98,5 % | 98,4 % | **0,1 %** |

**La formule tient.** Douze points, écarts `0,1 %` à `6,5 %`, la plupart sous `2 %`.

### Ce que la formule dit, en une ligne

> **Deux paquets qui épinglent la même dépendance à deux versions se contredisent une fois sur
> deux.** À trois versions : une fois sur trois. **`R` paquets : `1 − (1/V)^(R−1)`.**

**Un conflit n'est pas un accident : c'est une probabilité calculable.** Et elle monte très vite.

## Deux résultats négatifs, et ils comptent

**① Les conflits ne sont PAS un phénomène de densité.**

| univers aléatoire | P(conflit) |
|---|---|
| 8 paquets, 2 versions, 2 deps | **0 %** |
| 12 paquets, 3 versions, 2 deps | **0 %** |

Des univers aléatoires ne produisent **presque jamais** de conflit. **Le conflit vient de
l'épinglage d'une dépendance partagée, pas du nombre de paquets.**

> **C'est l'inverse des règles métier**, où le conflit est un phénomène de **densité** (`δ ≈ 1,5`).
> Même machinerie, **deux géométries de la panne.**

**② Les paquets cassés polluent le diagnostic.**

Premier essai : `MUS = 1` partout. Cause : des paquets **ininstallables seuls** (dépendance
circulaire impossible). Ce ne sont pas des conflits, ce sont des **paquets cassés**. Il faut les
écarter avant de chercher un conflit entre paquets sains.

> **La faute de la population dégénérée, troisième occurrence du dépôt.**

## Le cas concret, pas à pas

```text
app 1.0     ->  lib in [1.0, 2.0]
lib 1.0     ->  —
lib 2.0     ->  core in [2.0]
outil 1.0   ->  lib in [1.0]
moderne 1.0 ->  lib in [2.0]
```

```text
--- requete : outil + moderne ---
installable : NON
MUS (2) : installer outil, installer moderne
MSC (1) : installer moderne
```

**Le diagnostic est complet** : *`outil` veut `lib 1.0`, `moderne` veut `lib 2.0`, `lib` ne peut pas
être les deux ; retirez `moderne`.*

## Ce que la section apporte à la langue

| constat | conséquence |
|---|---|
| une **formule exacte** pour `P(conflit)` | la panne est **prévisible**, pas seulement détectable |
| la panne vient de la **structure** (épinglage), pas de la densité | **deux sections, deux géométries** |
| le MUS fait **`2`** dans le cas net | le conflit est **local**, comme dans les règles |

> **Même machinerie (MUS, gel, bord), deux géométries : densité pour les règles, structure pour
> les dépendances.** C'est exactement ce que dit le principe sectionnel.

## Fichiers

| fichier | rôle |
|---|---|
| `dependances.py` | encodage CNF des dépendances, `diagnostique`, univers de démonstration |
| `mesure.py` | campagne : la formule prédite puis vérifiée |
| `resultats/DEMO.txt` | les trois requêtes, dont le conflit |
| `resultats/MESURE.txt` | la campagne (12 points × 200 tirages) |

## Limites

- l'univers de test est **synthétique** ; un vrai `package.json` a des contraintes de plage
  (`^1.2`, `~2.0`), pas des épingles exactes ;
- pas de **priorité** entre paquets (« je préfère garder `outil` ») ;
- pas de gestion des **dépendances optionnelles** ni des `peerDependencies`.

## Ce qui reste à faire

| étape | état |
|---|---|
| contraintes de **plage** (`^`, `~`, `>=`) | ⏳ |
| lire un vrai `package.json` / `requirements.txt` | ⏳ |
| sortie lisible : *« retirez X ou Y »* | ⏳ |
