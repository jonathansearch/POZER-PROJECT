# Protocole — cycle 31 : les invariants non locaux, ceux qui mesurent un écart

## Pourquoi cette batterie

Le cycle 30 a vidé le terrain des invariants **locaux** (occurrences, bords, littéraux purs). Mais
tous regardaient **un point à la fois**. Ce cycle change d'échelle : des invariants qui regardent
la **couche entière**, et qui mesurent un **écart** — comme le pont de Ben-Or mesure un écart
entre composantes et dimension.

## Les six invariants (tous non locaux sauf le dernier, qui sert de témoin)

| # | invariant | ce qu'il mesure |
|---|---|---|
| 1 | `λ₂ / n` du graphe des points | la **connectivité algébrique** (proxy d'expansion) |
| 2 | nombre de **grappes** de solutions / nombre de solutions | la **fragmentation** de l'espace des solutions |
| 3 | taille de la **plus grande grappe** / nombre de solutions | la **concentration** |
| 4 | écart-type des distances entre solutions / `n` | l'**étalement** (paramètre `q` du verre) |
| 5 | écart entre la plus grande et la plus petite distance / `n` | le **vide** dans la distribution des recouvrements |
| 6 | backbone exact | témoin (connu `[FRAGILE]`) |

Le graphe des solutions relie deux solutions à distance de Hamming `1` : ses **grappes** sont les
bassins, et leur nombre est l'ordre du **défaut de symétrie de réplique** (RSB) des verres de spin.

## Les deux thermomètres

`T1` départ au hasard ; `T2` perturbation → retour.

## Le dispositif

`n = 10..14`, `δ ∈ {3,5 ; 4,0 ; 4,5}`, `6` couches par point, **toutes les solutions énumérées**
(`2ⁿ ≤ 16 384`). Corrélations de rang par cellule `(n, δ)`.

## Lots

- **A** (450) : les cinq invariants non locaux sont invariants sous permutation des points.
- **B** (90) : `0 ≤ λ₂ ≤ n` (bornes spectrales du laplacien).
- **C** (90) : `1 ≤` nombre de grappes `≤` nombre de solutions.

## Cible, commande

- Total : `630`. Cible **630/630**.
- Commande : `python RATISS-LABO-31/non_local.py`, CPU, < 280 s.

## Ce que le cycle tranche

Si un invariant non local survit aux deux thermomètres, alors **la prédiction existe, mais elle
est globale** — et c'est exactement ce que la théorie des verres prédit : la difficulté est une
propriété de la **structure de l'espace des solutions**, pas des points.
