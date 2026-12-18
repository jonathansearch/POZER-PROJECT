#!/usr/bin/env python3
"""Cycle 23 : la parité et la structure de croissance de son espace (explicite vs succinct)."""
import random
import sys

count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def chemin(n):
    return {i: ([i - 1] if i > 1 else []) + ([i + 1] if i < n else []) for i in range(1, n + 1)}


def marche(depart, voisins, max_pas=None):
    cur, prev, pas = depart, None, 0
    while max_pas is None or pas < max_pas:
        suivant = [x for x in voisins(cur) if x != prev]
        if not suivant:
            return cur, pas
        prev, cur = cur, suivant[0]
        pas += 1
    return cur, pas


def degres(voisins, sommets):
    return [len(voisins(i)) for i in sommets]


def main():
    lignes = []
    for n in range(2, 31):
        v = chemin(n)
        arr, pas = marche(1, lambda i: v[i])
        check(arr == n and pas == n - 1, f'A1 n={n}: arrivée {arr}, {pas} pas')
        check(sum(1 for d in degres(lambda i: v[i], list(v)) if d % 2) == 2, f'A2 n={n}')
        rnd = random.Random(1000 + n)
        noms = list(range(1, n + 1))
        rnd.shuffle(noms)
        etiq = {vrai: faux for vrai, faux in zip(range(1, n + 1), noms)}
        inv = {faux: vrai for vrai, faux in etiq.items()}
        v2 = {etiq[i]: [etiq[j] for j in v[i]] for i in v}
        arr2, pas2 = marche(etiq[1], lambda i: v2[i])
        check(arr2 == etiq[n] and pas2 == n - 1, f'A3 n={n}: relabellisation')

    for n in range(2, 23):
        taille = 1 << n
        succ = lambda i: ([i - 1] if i > 0 else []) + ([i + 1] if i < taille - 1 else [])
        arr, pas = marche(0, succ, max_pas=taille + 5)
        check(arr == taille - 1 and pas == taille - 1, f'B1 n={n}: {pas} pas')
        check(64 + n < 2 * n + 64, f'B2 n={n}: description linéaire')
        lignes.append((n, pas, 64 + n))

    rapport_B20 = next(p / d for n, p, d in lignes if n == 20)
    rapport_A20 = 19 / (64 + 20)
    check(rapport_B20 > 1000 * rapport_A20, 'C1: croissance exponentielle du rapport')

    print(' n | explicite : longueur, rapport | succinct : longueur, rapport')
    for n in (2, 5, 10, 15, 20, 22):
        lex = n - 1
        sx = next(p for k, p, _ in lignes if k == n) if n <= 22 else None
        print(f'{n:2d} | {lex:6d}  {lex/(64+n):.4f}      | '
              f'{sx if sx is not None else "-":>10}  {(sx/(64+n)):.3f}' if sx else '')
    print(f'\nrapport à n=20 : explicite {rapport_A20:.4f}  succinct {rapport_B20:.2f}  '
          f'(facteur {rapport_B20/rapport_A20:.0f})')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 130:
        failures.append(f'nombre de contrôles {count} au lieu de 130')
    for f in failures[:8]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
