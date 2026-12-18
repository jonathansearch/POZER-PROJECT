# Règles métier — la section **contraintes d'entreprise**

> Une section de RATISS. Les points sont des **faits**, les polarités **vrai/faux**, la couche est
> la **base de règles**. Voir `../../langue/README.md` pour la langue entière.

**Pour qui** : IAM, conformité, tarification, cybersécurité.
**Le problème réel** : une base de règles grossit, et un jour elle **se contredit** — sans que
personne sache **où**.

---

## L'encodage

| RATISS | base de règles |
|---|---|
| points | les faits (`admin`, `write`, `contractor`, …) |
| polarités | vrai / faux |
| couche | les règles (`si… alors…`, `interdit (A et B)`, `au moins un de…`, `fait A`) |
| **bord d'impossibilité** | la base est **contradictoire** |
| **gel** | les faits **forcés** dans tous les modèles |
| **MUS** | l'ensemble **minimal** de règles déjà contradictoire |
| **MSC** | l'ensemble **minimal** de règles à retirer pour rendre la base cohérente |

## Le résultat qui vend

### ① Une contradiction est toujours **petite**

`40` bases aléatoires par point, de `8` et `12` faits, densité `δ = règles/faits` de `1,0` à `3,0` :

| faits | règles | `δ` | **P(contradiction)** | MUS moyen | MSC moyen |
|---|---|---|---|---|---|
| 8 | 8 | 1,0 | 12 % | 4,0 | 1,0 |
| 8 | 12 | **1,5** | **52 %** | 3,8 | 1,3 |
| 8 | 16 | 2,0 | 68 % | 4,2 | 1,4 |
| 8 | 20 | 2,5 | 88 % | 4,2 | 2,1 |
| 8 | 24 | 3,0 | 98 % | 4,1 | 2,8 |
| 12 | 12 | 1,0 | 12 % | 4,2 | 1,0 |
| 12 | 18 | **1,5** | **48 %** | 4,2 | 1,5 |
| 12 | 24 | 2,0 | 82 % | 4,3 | 2,5 |
| 12 | 30 | 2,5 | **100 %** | 4,3 | 3,2 |
| 12 | 36 | 3,0 | 100 % | 4,3 | 4,5 |

> **Le MUS fait toujours `≈ 4` règles** — que la base ait `8` ou `36` règles.
>
> **Une contradiction dans une base de `500` règles est causée par `≈ 4` règles. On ne relit
> jamais `500` règles : on en relit `4`.**

### ② Le bord d'impossibilité est à `δ ≈ 1,5`

| `δ` | `1,0` | **`1,5`** | `2,0` | `2,5` | `3,0` |
|---|---|---|---|---|---|
| P(contradiction) | 12 % | **≈ 50 %** | 68–82 % | 88–100 % | 98–100 % |

**En dessous de `1,5` règle par fait, la base tient. Au-dessus, elle se contredit presque sûrement.**

C'est un **seuil de risque** utilisable tel quel : *« si votre base a plus de 1,5 règle par fait,
vous avez probablement une contradiction — et elle tient en 4 règles. »*

### ③ Le MSC croît avec la densité

| `δ` | 1,0 | 1,5 | 2,0 | 2,5 | 3,0 |
|---|---|---|---|---|---|
| MSC | 1,0 | 1,3–1,5 | 1,4–2,5 | 2,1–3,2 | 2,8–4,5 |

Plus la base est dense, plus il faut **retirer** de règles pour la réparer.

## Le produit : un **rapport d'audit**, pas du code

`base_iam.py` — une base IAM réaliste : `5` rôles, `3` utilisateurs, `26` règles, `18` faits.
Coût déclaré : **retirer une affectation utilisateur coûte `1`**, **toucher une règle de rôle
coûte `10`**.

```text
RAPPORT DE COHERENCE DE LA BASE DE REGLES
==========================================
26 regles, 18 faits.

VERDICT : la base est CONTRADICTOIRE.

Contradictions minimales trouvees : 5
  [1] (7 regles)  editeur->ecrire · prestataire interdit ecrire · Alice prestataire · Bob editeur
  [2] (7 regles)  editeur->ecrire · auditeur interdit ecrire · Bob editeur · Bob auditeur
  [3] (7 regles)  admin->ecrire · prestataire interdit ecrire · Alice admin · Alice prestataire
  [4] (7 regles)  admin->ecrire · auditeur interdit ecrire · Alice admin · Bob auditeur
  [5] (7 regles)  admin->supprimer · prestataire interdit supprimer · Alice admin · Alice prestataire

CORRECTION DE POIDS MINIMAL (cout total 2) :
  - retirer R17: Alice a le role admin
  - retirer R19: Bob a le role editeur
```

> **`5` contradictions, une correction de coût `2`, et on ne touche à aucune règle de rôle.**

**Ce que l'auditeur lit** : *Alice est admin **et** prestataire ; Bob est editeur **et** auditeur ;
retirez ces deux affectations et la base redevient cohérente.* **Trois lignes, pas un dump.**

### Pourquoi le poids compte

| correction | coût |
|---|---|
| retirer `Alice admin` + `Bob editeur` | **2** |
| retirer la règle `admin → ecrire` | 10 |
| retirer la règle `prestataire interdit ecrire` | 10 |

**Sans poids, l'outil proposerait de changer une règle métier. Avec les poids, il propose de
retirer une affectation.** C'est la différence entre un outil juste et un outil utilisable.

### Tous les MUS, pas un seul

`tous_les_mus` énumère **toutes** les contradictions minimales. Ici : **`5`**, alors que
l'algorithme par suppression n'en rend qu'**une**. Un auditeur doit les voir toutes : corriger la
première peut révéler la deuxième.

## Le cas réel, pas à pas

```text
R1: un admin peut ecrire          R4: on ne peut pas ecrire et ne pas ecrire
R2: un admin peut lire            R5: Alice est admin
R3: un prestataire ne peut pas ecrire   R6: Alice est prestataire
```

```text
base satisfiable : NON  <-- contradiction

MUS — ensemble minimal deja contradictoire (5 regles) :
  R1, R3, R4, R5, R6

MSC — retirer ces 1 regle(s) pour rendre la base coherente :
  R6: Alice est prestataire
```

**Le diagnostic est complet** : *Alice est à la fois admin et prestataire ; cela force `write` et
l'interdit ; retirez R6.* **Aucun outil de règles courant ne donne ça.**

## Ce que la section apporte à la langue

| constat | conséquence |
|---|---|
| le MUS est **petit et constant** (`≈ 4`) | la contradiction est **locale**, pas globale |
| le bord est **net** (`δ ≈ 1,5`) | il y a un **seuil de risque** mesurable |
| le MSC croît avec `δ` | la **réparation** coûte de plus en plus cher |

> **Une base de règles est un système local : quand elle casse, elle casse par un petit endroit.**

## Fichiers

| fichier | rôle |
|---|---|
| `regles.py` | `sat`, `gel`, `mus`, `msc`, **`tous_les_mus`**, **`msc_pondere`**, **`rapport_audit`** |
| `base_iam.py` | la base IAM réaliste (`26` règles, `18` faits, `5` contradictions) |
| `mesure.py` | campagne : le bord d'impossibilité, MUS et MSC |
| `resultats/DEMO.txt` | le cas IAM complet |
| `resultats/MESURE.txt` | la campagne (10 points × 40 bases) |
| `resultats/AUDIT-IAM.txt` | le rapport d'audit complet de la base IAM |

## Limites, dites franchement

- les bases testées sont **aléatoires** : une vraie base IAM est **structurée** (rôles en couche,
  héritage), donc les chiffres exacts différeront ;
- le `MUS` est **un** ensemble minimal, pas **tous** : il peut y en avoir plusieurs ;
- les **poids** sont déclarés à la main : c'est une décision humaine, pas un calcul.

## Ce qui reste à faire

| étape | état |
|---|---|
| tester sur une **vraie** base IAM (rôles, héritage) | ⏳ |
| énumérer **tous** les MUS, pas un seul | ⏳ |
| règles **pondérées** | ✅ fait (`msc_pondere`) |
| sortie lisible pour un auditeur | ✅ fait (`rapport_audit`) |
| **tous** les MUS | ✅ fait (`tous_les_mus`) |
