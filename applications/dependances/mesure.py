#!/usr/bin/env python3
"""Campagne : les conflits de dependances sont-ils un phenomene de DENSITE ou de STRUCTURE ?

PREDICTION ECRITE AVANT MESURE (protocole RATISS) :
  Si R paquets epinglent chacun une version tiree uniformement parmi V versions
  d'une dependance partagee, alors deux paquets demandes se contredisent des que
  leurs epingles different, donc :

        P(conflit) = 1 - (1/V)^(R-1)

On mesure, puis on compare a la formule.
"""
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from dependances import diagnostique


def univers_partage(rnd, nb_versions, nb_paquets):
    """Un `core` a V versions ; chaque paquet epingle UNE version de `core`."""
    u = {'core': {f'{j}.0': [] for j in range(nb_versions)}}
    for i in range(nb_paquets):
        v = f'{rnd.randrange(nb_versions)}.0'
        u[f'p{i}'] = {'1.0': [('core', {v})]}
    return u, [f'p{i}' for i in range(nb_paquets)]


def main():
    rnd = random.Random(20261216)
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    print('PREDICTION : P(conflit) = 1 - (1/V)^(R-1)\n')
    print('V | R | mesure | formule | ecart')
    print('--+---+--------+---------+------')
    for V in (2, 3, 4):
        for R in (2, 3, 4, 5):
            conflits = 0
            tot = 0
            for _ in range(N):
                u, noms = univers_partage(rnd, V, max(8, R))
                demandes = rnd.sample(noms, R)
                ok, f, m, c = diagnostique(u, demandes)
                tot += 1
                if not ok:
                    conflits += 1
            mesure = conflits / tot
            formule = 1 - (1 / V) ** (R - 1)
            print(f'{V} | {R} | {100*mesure:5.1f}% | {100*formule:6.1f}% | '
                  f'{100*abs(mesure-formule):5.1f}%')
    print('\n=> si les ecarts sont petits, la formule est verifiee.')


if __name__ == '__main__':
    main()
