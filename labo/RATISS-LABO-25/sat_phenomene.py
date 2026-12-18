#!/usr/bin/env python3
"""Cycle 25 : SAT comme phénomène — la criticité comme structure cachée."""
import random
import sys
from itertools import product

count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def instance(n, m, rnd):
    cl = []
    for _ in range(m):
        vs = rnd.sample(range(n), 3)
        cl.append(tuple((v, rnd.choice([True, False])) for v in vs))
    return cl


def satisfiable(cl, n):
    for a in product([False, True], repeat=n):
        if all(any(a[v] == s for v, s in c) for c in cl):
            return True
    return False


def dpll(cl, n, compteur):
    compteur[0] += 1
    affect = {}
    while True:
        change = False
        for c in cl:
            libres, sats = [], False
            for v, s in c:
                if v in affect:
                    if affect[v] == s:
                        sats = True
                        break
                else:
                    libres.append((v, s))
            if sats:
                continue
            if not libres:
                return False
            if len(libres) == 1:
                v, s = libres[0]
                if v in affect and affect[v] != s:
                    return False
                if v not in affect:
                    affect[v] = s
                    change = True
        if not change:
            break
    reste = [v for v in range(n) if v not in affect]
    if not reste:
        return True
    v = reste[0]
    for val in (False, True):
        a2 = dict(affect)
        a2[v] = val
        if dpll([c for c in cl], n, compteur) is not None and _eval(cl, a2, n):
            return True
    return False


def _eval(cl, affect, n):
    return all(any(affect.get(v) == s for v, s in c) for c in cl)


def cout(cl, n):
    c = [0]
    res = _dpll(cl, n, c)
    return c[0], res


def _dpll(cl, n, compteur):
    compteur[0] += 1
    affect = {}
    while True:
        change = False
        for c in cl:
            libres, sats = [], False
            for v, s in c:
                if v in affect:
                    if affect[v] == s:
                        sats = True
                        break
                else:
                    libres.append((v, s))
            if sats:
                continue
            if not libres:
                return False
            if len(libres) == 1:
                v, s = libres[0]
                affect[v] = s
                change = True
        if not change:
            break
    reste = [v for v in range(n) if v not in affect]
    if not reste:
        return True
    v = reste[0]
    for val in (False, True):
        a2 = dict(affect)
        a2[v] = val
        sub = [(c, ) for c in cl]
        if _dpll_avec(cl, n, a2, compteur):
            return True
    return False


def _dpll_avec(cl, n, affect, compteur):
    affect = dict(affect)
    while True:
        change = False
        for c in cl:
            libres, sats = [], False
            for v, s in c:
                if v in affect:
                    if affect[v] == s:
                        sats = True
                        break
                else:
                    libres.append((v, s))
            if sats:
                continue
            if not libres:
                return False
            if len(libres) == 1:
                v, s = libres[0]
                affect[v] = s
                change = True
        if not change:
            break
    reste = [v for v in range(n) if v not in affect]
    if not reste:
        return True
    v = reste[0]
    for val in (False, True):
        compteur[0] += 1
        a2 = dict(affect)
        a2[v] = val
        if _dpll_avec(cl, n, a2, compteur):
            return True
    return False


def main():
    rnd = random.Random(20261216)
    densites = [2 + 0.5 * k for k in range(13)]
    courbes = {}
    for n in range(6, 16):
        taux, couts = [], []
        for d in densites:
            m = max(1, int(round(d * n)))
            sats, cs = 0, 0
            for _ in range(30):
                cl = instance(n, m, rnd)
                s = satisfiable(cl, n)
                sats += s
                c, _r = cout(cl, n)
                cs += c
            taux.append(sats / 30)
            couts.append(cs / 30)
        courbes[n] = (taux, couts)
        check(all(taux[i] >= taux[i + 1] for i in range(len(taux) - 1)), f'A n={n}: taux')
        pic = densites[couts.index(max(couts))]
        check(4.0 <= pic <= 4.7, f'B n={n}: pic à {pic}')
        check(couts[couts.index(max(couts))] > 3 * couts[0] and
              couts[couts.index(max(couts))] > 3 * couts[-1], f'C n={n}: contraste')

    print('densité |', ' | '.join(f'n={n}' for n in (8, 10, 12, 14)))
    for k, d in enumerate(densites):
        ligne = f'{d:7.1f} |'
        for n in (8, 10, 12, 14):
            taux, couts = courbes[n]
            ligne += f' {couts[k]:6.1f} ({taux[k]:.2f}) |'
        print(ligne)
    print('\nPic de coût par n :')
    for n in sorted(courbes):
        taux, couts = courbes[n]
        print(f'  n={n:2d} : pic à δ = {densites[couts.index(max(couts))]:.1f}, '
              f'coût {max(couts):.1f}, taux SAT au pic {taux[couts.index(max(couts))]:.2f}')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 40:
        failures.append(f'nombre de contrôles {count} au lieu de 40')
    for f in failures[:8]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
