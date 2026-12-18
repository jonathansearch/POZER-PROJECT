# Protocole v2 — cycle 29 : l'échantillonneur ne trouvait rien

`RESULTATS-ECHEC-01.txt` : **155/155** mais **une seule couche** a survécu sur 27 groupes.

## La faute

J'échantillonnais les solutions par **redémarrages de recherche locale** (`WalkSAT`). Or, dès
`δ = 4,0`, la plupart des couches sont insatisfiables ou très difficiles : la recherche échoue,
et l'on ne récolte pas `8` solutions distinctes. L'échantillonneur mesurait **sa propre
faiblesse**, pas le gel.

## La correction

**Énumérateur aléatoire** : parcours complet avec propagation unitaire, ordre des variables et
des branches **tiré au hasard**, arrêté dès `64` solutions. Il trouve 64 solutions vite, et la
randomisation évite le biais de regroupement.

Ce que ça change : on mesure le gel sur des solutions **réellement trouvées**, sans que la
faiblesse de la recherche locale ne contamine la mesure.

## Ce qui ne change pas

Les lots, la cible `1135`, le domaine `n = 12..20`.
