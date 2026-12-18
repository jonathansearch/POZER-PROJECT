#!/usr/bin/env python3
"""Campagne : ou est le BORD D'IMPOSSIBILITE d'une base de regles ?
   On fait varier la densite (regles par fait) et on mesure P(contradiction)."""
import random
import sys
from regles import si, exclut, au_moins_un, fait, sat, mus, msc, Regle


def base_aleatoire(rnd, nb_faits, nb_regles):
    faits = [f'f{i}' for i in range(nb_faits)]
    regles = []
    for k in range(nb_regles):
        t = rnd.choice(['implique', 'implique', 'exclut', 'exclut', 'fait', 'au_moins_un'])
        if t == 'implique':
            a = rnd.choice(faits)
            b = rnd.choice(faits)
            if a == b:
                continue
            regles.append(si([a], b, k))
        elif t == 'exclut':
            a, b = rnd.sample(faits, 2)
            regles.append(exclut(a, b, k))
        elif t == 'fait':
            a = rnd.choice(faits)
            regles.append(fait(a, k))
        else:
            vs = rnd.sample(faits, min(2, len(faits)))
            regles.append(au_moins_un(vs, k))
    return regles


def main():
    rnd = random.Random(20261216)
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    print('faits | regles | densite | P(contradiction) | MUS moyen | MSC moyen')
    print('------+--------+---------+------------------+-----------+----------')
    for nb_faits in (8, 12):
        for dens in (1.0, 1.5, 2.0, 2.5, 3.0):
            nb_regles = int(round(dens * nb_faits))
            contras = 0
            mus_sz = []
            msc_sz = []
            tot = 0
            for _ in range(N):
                regles = base_aleatoire(rnd, nb_faits, nb_regles)
                if not regles:
                    continue
                tot += 1
                clauses = [c for r in regles for c in r.clauses]
                if not sat(clauses):
                    contras += 1
                    m = mus(regles)
                    if m:
                        mus_sz.append(len(m))
                    c = msc(regles)
                    msc_sz.append(len(c))
            if tot:
                print(f'{nb_faits:5d} | {nb_regles:6d} | {dens:7.1f} | '
                      f'{100*contras/tot:15.0f}% | '
                      f'{sum(mus_sz)/len(mus_sz) if mus_sz else 0:9.1f} | '
                      f'{sum(msc_sz)/len(msc_sz) if msc_sz else 0:8.1f}')


if __name__ == '__main__':
    main()
