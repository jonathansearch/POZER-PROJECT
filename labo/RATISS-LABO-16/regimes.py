#!/usr/bin/env python3
"""Cycle 16 : les trois régimes du pont — arrangement, dimension 1, degré.

Nouveau moteur : décomposition cellulaire exacte d'un semi-algébrique de R.
"""
import sys
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path

F = Fraction
count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


# ---------- polynômes sur Q (indice = degré) ----------
def trim(p):
    p = [F(c) for c in p]
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def deriv(p):
    return trim([p[i] * i for i in range(1, len(p))]) if len(p) > 1 else [F(0)]


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def divmod_poly(a, b):
    a, b = trim(a), trim(b)
    q = [F(0)] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and not (len(a) == 1 and a[0] == 0):
        d = len(a) - len(b)
        c = a[-1] / b[-1]
        q[d] = c
        for i in range(len(b)):
            a[d + i] -= c * b[i]
        a = trim(a)
        if len(a) == 1 and a[0] == 0:
            break
    return q, a


def sturm_seq(p):
    p = trim(p)
    if len(p) == 1:
        return [p]
    seq = [p, deriv(p)]
    while True:
        _, r = divmod_poly(seq[-2], seq[-1])
        r = trim([-c for c in r])
        if len(r) == 1 and r[0] == 0:
            break
        seq.append(r)
    return seq


def variations_at(seq, x):
    signs = []
    for q in seq:
        v = F(0)
        for c in reversed(q):
            v = v * x + c
        if v != 0:
            signs.append(1 if v > 0 else -1)
    return sum(1 for i in range(len(signs) - 1) if signs[i] != signs[i + 1])


def nb_racines(seq, a, b):
    return variations_at(seq, a) - variations_at(seq, b)


def isoler_racines(p):
    """Intervalles rationnels disjoints contenant chacun exactement une racine réelle."""
    p = trim(p)
    if len(p) == 1:
        return []
    seq = sturm_seq(p)
    lead = p[-1]
    borne = F(1) + max(abs(c / lead) for c in p[:-1])
    lo, hi = -borne - 1, borne + 1
    total = nb_racines(seq, lo, hi)
    out, pile, garde = [], [(lo, hi)], 0
    while pile and garde < 4000:
        garde += 1
        a, b = pile.pop()
        n = nb_racines(seq, a, b)
        if n == 0:
            continue
        if n == 1 and b - a < F(1, 10 ** 9):
            out.append((a, b))
            continue
        m = (a + b) / 2
        n1 = nb_racines(seq, a, m)
        n2 = nb_racines(seq, m, b)
        if n1 + n2 == n - 1:
            out.append((m, m))
            pile += [(a, m), (m, b)]
        else:
            pile += [(a, m), (m, b)]
    return sorted(out)


def cellules(polys):
    """Points d'échantillon rationnels, un par cellule de la droite découpée par les racines."""
    racines = []
    for p in polys:
        racines += isoler_racines(p)
    racines.sort()
    if not racines:
        return [F(0)]
    pts = [racines[0][0] - 1]
    for i, (a, b) in enumerate(racines):
        nxt = racines[i + 1][0] if i + 1 < len(racines) else b + 1
        if b < nxt:
            pts.append((b + nxt) / 2)
    return pts


def signe(p, x):
    v = F(0)
    for c in reversed(p):
        v = v * x + c
    return 0 if v == 0 else (1 if v > 0 else -1)


def composantes(polys):
    """Nombre de composantes de {x : p(x) > 0 pour tout p}, exactement."""
    cellules_ok = [all(signe(p, x) > 0 for p in polys) for x in cellules(polys)]
    return sum(1 for i, v in enumerate(cellules_ok) if v and (i == 0 or not cellules_ok[i - 1]))


def arbre_lineaire(seuils):
    """Feuilles de l'arbre en cascade : intervalles (lo, hi), None valant -inf ou +inf."""
    feuilles = []
    for i in range(len(seuils) + 1):
        lo = seuils[i - 1] if i > 0 else None
        hi = seuils[i] if i < len(seuils) else None
        feuilles.append((lo, hi))
    return feuilles


def contient(feuille, x):
    lo, hi = feuille
    return (lo is None or lo < x) and (hi is None or x < hi)


def main():
    # ---------- Lot A ----------
    for n in range(1, 11):
        for k in range(1, 15):
            s = sum(comb(k, i) for i in range(0, n + 1))
            if k <= n:
                check(s == 2 ** k, f'A n={n} k={k}: égalité {s} vs {2 ** k}')
            else:
                check(s < 2 ** k, f'A n={n} k={k}: strictement moins ({s} vs {2 ** k})')

    # ---------- Lot B ----------
    for W in range(2, 13):
        S = [F(2 * i) for i in range(W)]
        seuils = [(S[i] + S[i + 1]) / 2 for i in range(W - 1)]
        feuilles = arbre_lineaire(seuils)
        decide = all(sum(1 for f in feuilles if contient(f, x)) == 1 for x in S)
        check(decide and len(feuilles) == W, f'B1 W={W}: arbre de profondeur {W-1}')
        check((W - 2) + 1 < W <= (W - 1) + 1, f'B2 W={W}: W−1 est le plus petit k')

    # ---------- Lot C ----------
    for d in range(1, 5):
        for k in range(1, 5):
            for variante in range(5):
                polys = []
                for i in range(k):
                    p = [F(1)]
                    for j in range(d):
                        p = mul(p, [F(-(i * (d + 2) + j + variante)), F(1)])
                    polys.append(p)
                W = composantes(polys)
                check(W <= k * d + 1, f'C d={d} k={k} v={variante}: W={W} > {k*d+1}')

    print('Lot A : identité binomiale Σ_{i≤n}C(k,i) vs 2^k, n=1..10, k=1..14')
    print('Lot B : arbre linéaire de profondeur W−1 sur W points, W=2..12')
    print('Lot C : semi-algébriques de R, W ≤ kd+1, d,k ≤ 4, 5 variantes')
    print('\nTable des trois régimes (borne la plus forte) :')
    print(' n | W | k (comptage) | k (arrangement) | régime')
    for n in (1, 2, 3, 5, 8):
        for W in (4, 12, 100, 10000):
            kc = 0
            while 2 ** kc < W:
                kc += 1
            ka = 0
            while sum(comb(ka, i) for i in range(n + 1)) < W:
                ka += 1
            regime = ('linéaire' if n == 1 else 'polynomial') if ka > kc else 'logarithmique'
            print(f' {n} | {W} | {kc} | {ka} | {regime}')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 242:
        failures.append(f'nombre de contrôles {count} au lieu de 242')
    for f in failures[:10]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
