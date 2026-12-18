#!/usr/bin/env python3
"""Cycle 19 : le nombre de sous-fonctions — la mesure qui ne dépend pas de la dimension."""
import sys
from itertools import product
from math import ceil, log2

count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def fonctions(n):
    for m in range(1 << (1 << n)):
        yield tuple((m >> i) & 1 for i in range(1 << n))


def sous_faces(n):
    return list(product([None, 0, 1], repeat=n))


def sub_naive(f, n):
    vus = set()
    for choix in sous_faces(n):
        libres = [i for i, c in enumerate(choix) if c is None]
        rest = []
        for val in product([0, 1], repeat=len(libres)):
            idx, j = 0, 0
            for i in range(n):
                if choix[i] is None:
                    bit = val[j]
                    j += 1
                else:
                    bit = choix[i]
                idx |= bit << i
            rest.append(f[idx])
        vus.add(tuple(rest))
    return len(vus)


MEMO_SUB = {}


def sub_rec(f, n):
    cle = (f, n)
    if cle in MEMO_SUB:
        return MEMO_SUB[cle]
    if n == 0:
        res = {f}
    else:
        demi = 1 << (n - 1)
        res = {f} | sub_rec(f[:demi], n - 1) | sub_rec(f[demi:], n - 1)
    MEMO_SUB[cle] = res
    return res


def permuter(f, n, i):
    """Réindexe pour amener la coordonnée i en dernière position."""
    out = []
    for idx in range(1 << n):
        bits = [(idx >> j) & 1 for j in range(n)]
        bits.append(bits.pop(i))
        new = sum(b << j for j, b in enumerate(bits))
        out.append((new, f[idx]))
    res = [0] * (1 << n)
    for new, v in out:
        res[new] = v
    return tuple(res)


MEMO_DEPTH = {}


def profondeur(f, n):
    cle = (f, n)
    if cle in MEMO_DEPTH:
        return MEMO_DEPTH[cle]
    if len(set(f)) == 1:
        res = 0
    else:
        demi = 1 << (n - 1)
        res = min(1 + max(profondeur(permuter(f, n, i)[:demi], n - 1),
                          profondeur(permuter(f, n, i)[demi:], n - 1))
                  for i in range(n))
    MEMO_DEPTH[cle] = res
    return res


def main():
    stats = {}
    for n in range(1, 4):
        repartition = {}
        for f in fonctions(n):
            a = sub_naive(f, n)
            b = len(sub_rec(f, n))
            check(a == b, f'A n={n} f={f}: {a} vs {b}')
            check(a <= 3 ** n, f'A n={n} f={f}: #sub > 3^n')
            d = profondeur(f, n)
            check(d >= ceil(log2(a)) if a > 1 else True,
                  f'B n={n} f={f}: profondeur {d} < log2 {a}')
            repartition[a] = repartition.get(a, 0) + 1
        stats[n] = repartition

    for n in range(1, 4):
        const0 = tuple([0] * (1 << n))
        const1 = tuple([1] * (1 << n))
        check(len(sub_rec(const0, n)) == 1 and len(sub_rec(const1, n)) == 1,
              f'C n={n}: constantes')

    n = 3
    total = 1 << (1 << n)
    avec_deux = sum(1 for f in fonctions(n) if len(sub_rec(f, n)) >= 2)
    check(avec_deux == total - 2, f'C n=3: {avec_deux} fonctions avec #sub ≥ 2')

    print('Distribution de #sub pour n = 1, 2, 3 :')
    for n in (1, 2, 3):
        rep = stats[n]
        moyenne = sum(k * v for k, v in rep.items()) / sum(rep.values())
        print(f' n={n} : {dict(sorted(rep.items()))}  moyenne={moyenne:.2f}  '
              f'max={max(rep)}  (3^n={3**n})')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 555:
        failures.append(f'nombre de contrôles {count} au lieu de 555')
    for f in failures[:10]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
