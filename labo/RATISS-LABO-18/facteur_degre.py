#!/usr/bin/env python3
"""Cycle 18 : le facteur exact n/(n!)^(1/n), et le degré qui ne change pas de régime."""
import sys
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'RATISS-LABO-16'))
from regimes import cellules as cellules_pts, composantes, isoler_racines, mul  # noqa: E402

F = Fraction
count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def cellules_arrangement(k, n):
    return sum(comb(k, i) for i in range(0, min(n, k) + 1))


def k_min(n, m):
    k = 0
    while cellules_arrangement(k, n) < m:
        k += 1
    return k


def ceil_div(a, b):
    return -((-a) // b)


def main():
    # ---------- A : le facteur n/(n!)^(1/n) ----------
    for n in range(1, 7):
        for t in range(2, 11):
            m = t ** n
            km = k_min(n, m)
            construction = n * (t - 1)
            check(construction ** n * factorial(n) <= n ** n * km ** n,
                  f'A n={n} t={t}: facteur {construction}/{km}')

    # ---------- B : le degré en dimension 1 ----------
    for d in range(1, 7):
        for W in range(2, 21):
            pts = [F(2 * i) for i in range(W)]
            milieux = [(pts[i] + pts[i + 1]) / 2 for i in range(W - 1)]
            k = ceil_div(W - 1, d)
            polys = []
            for i in range(k):
                p = [F(1)]
                for r in milieux[i * d:(i + 1) * d]:
                    p = mul(p, [-r, F(1)])
                polys.append(p)
            racines = sorted({(a, b) for p in polys for a, b in isoler_racines(p)})
            check(len(racines) == W - 1, f'B d={d} W={W}: {len(racines)} racines au lieu de {W-1}')
            cel = cellules_pts(polys)
            check(len(cel) == W and k == ceil_div(W - 1, d),
                  f'B d={d} W={W}: {len(cel)} cellules, k={k}')

    print('A : facteur de la grille ≤ n/(n!)^(1/n), n=1..6, t=2..10')
    print('B : borne k ≥ (W−1)/d atteinte, d=1..6, W=2..20')
    print('\nLe degré divise la borne mais ne change pas le régime (W = 20) :')
    print(' d | k_min = ⌈(W−1)/d⌉')
    for d in range(1, 7):
        print(f' {d} | {ceil_div(19, d)}')
    print('\nLe facteur n/(n!)^(1/n) :')
    print(' n | n/(n!)^(1/n)')
    for n in range(1, 7):
        print(f' {n} | {n / factorial(n) ** (1 / n):.3f}')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 282:
        failures.append(f'nombre de contrôles {count} au lieu de 282')
    for f in failures[:10]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
