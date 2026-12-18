# Protocole v3 — cycle 34 : une tendance, pas une monotonie ; et un exposant au bord du balayage

`RESULTATS-ECHEC-02.txt` : **14/15**, 1 échec au lot `C`.

## Faute 1 — j'ai encore exigé la monotonie pas à pas

```text
5,256 → 4,869 → 4,729 → 4,799 → 4,658 → 4,693 → 4,717
```

La suite **n'est pas monotone** : `4,729 → 4,799` remonte. Avec `100` couches par point, l'erreur
sur `δ_bord` est d'environ `±0,05`, et les remontées valent `0,04`. **C'est du bruit**, pas un
retournement. La bonne phrase est une **tendance** : le rivage recule **globalement**, de plus de
`0,2` entre `n = 8` et `n = 20`.

C'est exactement l'erreur déjà corrigée au cycle 24 (`ρ` n'est pas monotone, il a une tendance).
Elle est revenue. Notée.

## Faute 2 — l'exposant était au bord du balayage

Mon balayage allait de `θ = 0,2` à `θ = 2,0`, et l'optimum est tombé **sur `2,0`**, la borne. Un
optimum sur la borne ne veut pas dire « l'exposant vaut 2 » : il veut dire **« l'exposant est au
moins 2, et mes données ne le fixent pas »**. Balayage étendu à `θ = 5`.

## La correction

- lot `C` : **tendance** (`δ_bord(8) − δ_bord(20) > 0,2`) et pente ajustée positive ;
- balayage de `θ` étendu à `[0,2 ; 5,0]`, et l'on **signale** si l'optimum reste sur une borne.
