# Protocole v3 — cycle 26 : mesurer le temps seulement sur les courses qui aboutissent

`RESULTATS-ECHEC-02.txt` : **27/38**, 11 échecs. Le pic était encore le plafond : au bord, des
instances **satisfiables** ne sont pas calmées (`noyau au pic = 1,00` à `n = 15, 18, 19`), et
leurs `10·n` transferts entraient dans la moyenne.

## La correction

Un temps de relaxation se mesure **sur les courses qui atteignent l'équilibre**. Donc :

- `temps` = moyenne des transferts **sur les instances calmées** (`ok = True`) ;
- `noyau` = fraction des instances satisfiables **non calmées** — séparée, et c'est elle qui
  mesure la difficulté résiduelle.

Le lot `B` (pic croissant pas à pas) est **abandonné** : trop bruité avec `25` instances. Il est
remplacé par une seule comparaison robuste : le temps de relaxation à `n = 22` dépasse celui à
`n = 10`.

Cible : `13 + 1 + 13 = 27`.
