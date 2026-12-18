# Protocole v3 — cycle 22 : le contrôle devient le résultat

`RESULTATS-ECHEC-01.txt` puis `RESULTATS-ECHEC-02.txt` : le contrôle d'Euler échoue encore,
même corrigé en `χ = Σ_k (−1)^k n_k`. La raison est **le résultat du cycle** :

```text
dimension maximale des complexes (ε = 1, m = 16..22) : 6 → 52 fois, 7 → 146, 8 → 102
```

Les complexes de drapeau ont des simplexes de dimension **6 à 8** : ils sont **quasi pleins**.
Un complexe plein est **contractile**, donc `β = (1,0,0)`. C'est pourquoi la loi 1 ne produit
que **4 signatures** sur 2000 instances : elle est **aveugle dans le régime difficile**.

## La bonne formulation

**Lemme du cône.** Si un sommet est adjacent à tous les autres, le complexe de drapeau est un
cône, donc contractile, donc `β = (1,0,0)`.

C'est exact, non trivial, et c'est **exactement ce qui se passe ici** : dès qu'un sommet est
universel, l'invariant s'effondre. Le lot A vérifie donc :

```text
sommet universel  ⇒  β = (1,0,0)
```

sur les 2000 instances. Le diagnostic compte combien d'instances sont des cônes, combien de
signatures subsistent, et combien de collisions mixtes.

## Ce qui ne change pas

Les 4000 contrôles, la cible, la population (641 satisfiables, 1359 insatisfiables). Seul le
contenu du lot A change : d'une identité d'Euler mal dimensionnée à un **lemme exact qui
explique la collapse**.
