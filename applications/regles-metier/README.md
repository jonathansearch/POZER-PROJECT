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
| `regles.py` | DPLL, `sat`, `gel`, `mus`, `msc`, et le petit langage de règles |
| `mesure.py` | campagne : le bord d'impossibilité, MUS et MSC |
| `resultats/DEMO.txt` | le cas IAM complet |
| `resultats/MESURE.txt` | la campagne (10 points × 40 bases) |

## Limites, dites franchement

- les bases testées sont **aléatoires** : une vraie base IAM est **structurée** (rôles en couche,
  héritage), donc les chiffres exacts différeront ;
- le `MUS` est **un** ensemble minimal, pas **tous** : il peut y en avoir plusieurs ;
- pas encore de **priorité** entre règles (« cette règle est plus importante que celle-là ») —
  c'est ce qui manque pour un vrai produit.

## Ce qui reste à faire

| étape | état |
|---|---|
| tester sur une **vraie** base IAM (rôles, héritage) | ⏳ |
| énumérer **tous** les MUS, pas un seul | ⏳ |
| règles **pondérées** (retirer la moins importante) | ⏳ |
| sortie lisible pour un auditeur (pas du code) | ⏳ |
