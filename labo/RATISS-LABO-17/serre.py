#!/usr/bin/env python3
"""Cycle 17 : le pont est-il serré ? La grille comme témoin d'optimalité."""
import sys
from itertools import product
from math import comb, factorial

count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def cellules(k, n):
    return sum(comb(k, i) for i in range(0, min(n, k) + 1))


def k_min(n, m):
    k = 0
    while cellules(k, n) < m:
        k += 1
    return k


def boites(n, t):
    """Boîtes ouvertes découpées par les hyperplans x_j = c + 1/2 ; renvoie leur liste."""
    bornes = [[(None if c == 0 else c - 1 + 1 / 2, None if c == t - 1 else c + 1 / 2)
               for c in range(t)] for _ in range(n)]
    return list(product(*bornes))


def contient(boite, point):
    for (lo, hi), x in zip(boite, point):
        if lo is not None and not (lo < x):
            return False
        if hi is not None and not (x < hi):
            return False
    return True


def main():
    # ---------- A : n = 1 ----------
    for m in range(2, 31):
        S = [float(i) for i in range(m)]
        km = k_min(1, m)
        check(km == m - 1, f'A m={m}: k_min={km} au lieu de {m-1}')
        seuils = [i + 0.5 for i in range(m - 1)]
        feuilles = [(None if i == 0 else seuils[i - 1], None if i == m - 1 else seuils[i])
                    for i in range(m)]
        ok = all(sum(1 for lo, hi in feuilles
                     if (lo is None or lo < x) and (hi is None or x < hi)) == 1 for x in S)
        check(ok and len(feuilles) == m, f'A m={m}: arbre de profondeur {m-1}')

    # ---------- B : n = 2 ----------
    for t in range(2, 21):
        m = t * t
        km = k_min(2, m)
        construction = 2 * (t - 1)
        check(km <= construction, f'B t={t}: borne {km} > construction {construction}')
        check(construction <= 2 * km, f'B t={t}: non serrée ({construction} > 2×{km})')
        points = [(float(a), float(b)) for a in range(t) for b in range(t)]
        bs = boites(2, t)
        ok = all(sum(1 for b in bs if contient(b, p)) <= 1 for p in points) and len(bs) == m
        check(ok, f'B t={t}: boîtes isolent les points')

    # ---------- C : n = 3 ----------
    for t in range(2, 11):
        m = t ** 3
        km = k_min(3, m)
        construction = 3 * (t - 1)
        check(km <= construction, f'C t={t}: borne {km} > construction {construction}')
        check(construction <= 2 * km, f'C t={t}: non serrée')
        points = [(float(a), float(b), float(c))
                  for a in range(t) for b in range(t) for c in range(t)]
        bs = boites(3, t)
        ok = all(sum(1 for b in bs if contient(b, p)) <= 1 for p in points) and len(bs) == m
        check(ok, f'C t={t}: boîtes isolent les points')

    # ---------- D : facteur général ----------
    for n in range(1, 7):
        for t in range(2, 9):
            m = t ** n
            km = k_min(n, m)
            check(n * (t - 1) <= 2 * km, f'D n={n} t={t}: construction trop grande')
            check((2 * km) ** n >= factorial(n) * m, f'D n={n} t={t}: asymptotique')

    print('A : m points sur une droite, m=2..30 — serré exactement')
    print('B : grille t×t, t=2..20 — serré à un facteur 2')
    print('C : grille t³, t=2..10 — serré à un facteur 2')
    print('D : n=1..6, t=2..8 — facteur général')
    print('\n t | m=t² | k_min | construction 2(t−1) | rapport')
    for t in (2, 3, 4, 5, 10, 15, 20):
        km = k_min(2, t * t)
        print(f' {t} | {t*t} | {km} | {2*(t-1)} | {2*(t-1)/km:.2f}')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 226:
        failures.append(f'nombre de contrôles {count} au lieu de 226')
    for f in failures[:10]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
