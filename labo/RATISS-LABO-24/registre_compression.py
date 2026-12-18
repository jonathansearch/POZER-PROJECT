#!/usr/bin/env python3
"""Cycle 24 : le registre de compression de nos structures."""
import sys
from math import comb, log2

count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def bits(x):
    return max(1, (x).bit_length())


STRUCTURES = {
    'chemin': lambda n: (n * bits(n + 1), n, n - 1),
    'transferts': lambda n: (n + 1, comb(2 ** n + 2, 2), 2 ** n),
    'grille': lambda n: (bits(n + 1) + 2, 4 ** n, 3 * n),
    '3sat': lambda n: (4 * n * (3 * bits(n + 1) + 3), 2 ** n, 2 ** n),
    'hamiltonien': lambda n: (8 * n, 2 ** n, 2 ** n),
    'table': lambda n: (2 ** n, 2 ** n, 2 ** n),
}


def main():
    regime = {'chemin': +1, 'transferts': -1, 'grille': -1, '3sat': +1,
              'hamiltonien': 0, 'table': +1}
    table = {}
    for nom, f in STRUCTURES.items():
        table[nom] = []
        for n in range(2, 22):
            d, N, cout = f(n)
            rho = d / log2(N)
            table[nom].append((n, d, N, cout, rho))
            check(cout <= N, f'B {nom} n={n}: coût {cout} > espace {N}')
            if 3 <= n <= 17:
                d4, N4, _ = f(n + 4)
                rho4 = d4 / log2(N4)
                if regime[nom] > 0:
                    check(rho4 >= rho, f'A {nom} n={n}: ρ devrait croître')
                elif regime[nom] < 0:
                    check(rho4 <= rho, f'A {nom} n={n}: ρ devrait décroître')
                else:
                    check(abs(rho4 - rho) <= 1e-9, f'A {nom} n={n}: constant')
    print(' n | chemin  | transferts | grille  | 3sat   | hamiltonien | table')
    for n in (2, 4, 8, 12, 16, 20, 21):
        ligne = f'{n:2d} |'
        for nom in STRUCTURES:
            rho = next(r for k, _, _, _, r in table[nom] if k == n)
            ligne += f' {rho:8.3f} |'
        print(ligne)
    print('\nRégime à n = 21 :')
    for nom in STRUCTURES:
        rho = table[nom][-1][4]
        verdict = 'succinct' if rho < 1 else ('explicite' if rho > 4 else 'constant')
        print(f'  {nom:12s} ρ = {rho:8.3f}  → {verdict}')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 210:
        failures.append(f'nombre de contrôles {count} au lieu de 210')
    for f in failures[:8]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
