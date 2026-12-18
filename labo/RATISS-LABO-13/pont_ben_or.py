#!/usr/bin/env python3
"""Cycle 13 : le pont invariant -> borne inférieure, premier étage (Ben-Or).

W(S) = nombre de composantes connexes ; profondeur d'un arbre de décision linéaire >= log2 W.
W est calculé exactement (suite de Sturm sur Q, ou dénombrement de témoins exacts).
"""
import re
import sys
from fractions import Fraction
from itertools import combinations_with_replacement, permutations
from math import factorial
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'RATISS-LABO-03'))
from equations import run as run_equations, solve  # noqa: E402

F = Fraction
count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


# ---------- arithmétique polynomiale exacte sur Q (indice = degré) ----------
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
    if len(b) == 1 and b[0] == 0:
        raise ZeroDivisionError('division par zéro')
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


def from_roots(roots):
    p = [F(1)]
    for r in roots:
        p = mul(p, [-F(r), F(1)])
    return p


def variations(signs):
    s = [1 if x > 0 else -1 for x in signs if x != 0]
    return sum(1 for i in range(len(s) - 1) if s[i] != s[i + 1])


def racines_distinctes(p):
    """Nombre de racines réelles distinctes, par la suite de Sturm, exactement."""
    p = trim(p)
    if len(p) == 1:
        return 0
    seq = [p, deriv(p)]
    while True:
        _, r = divmod_poly(seq[-2], seq[-1])
        r = trim([-c for c in r])
        if len(r) == 1 and r[0] == 0:
            break
        seq.append(r)
    plus = [q[-1] for q in seq]
    minus = [q[-1] * (-1) ** (len(q) - 1) for q in seq]
    return variations(minus) - variations(plus)


def ceil_log2(w):
    """plus petit k tel que 2^k >= w (w >= 1)."""
    k = 0
    while (1 << k) < w:
        k += 1
    return k


def main():
    # ---------- Lot A ----------
    for roots in combinations_with_replacement(range(-3, 4), 4):
        p = from_roots(roots)
        check(racines_distinctes(p) == len(set(roots)), f'A1: racines {roots}')

    for a in [x for x in range(-4, 5) if x != 0]:
        for b in range(-4, 5):
            for c in range(-4, 5):
                n_sturm = racines_distinctes([c, b, a])
                n_moteur = solve(a, b, c)[0]
                check(n_sturm == n_moteur, f'A2: {a}x²+{b}x+{c} sturm={n_sturm} moteur={n_moteur}')

    for k in range(1, 6):
        p = [F(1)]
        for _ in range(k):
            p = mul(p, [F(1), F(0), F(1)])
        check(racines_distinctes(p) == 0, f'A3: (x²+1)^{k}')

    for k in range(1, 7):
        check(racines_distinctes(from_roots([1] * k)) == 1, f'A4: (x-1)^{k}')

    vingt = [(a, b, c) for a in (1, -1, 2) for b in (0, 1, -2) for c in (0, -1, 3)][:20]
    for a, b, c in vingt:
        texte = '\n'.join(run_equations(f'equation P {a} {b} {c}\nresoudre P'))
        m = re.search(r'(\d+) solution', texte)
        check(m is not None and int(m.group(1)) == racines_distinctes([c, b, a]),
              f'A5: {a},{b},{c} texte={texte!r}')

    # ---------- Lot B ----------
    for n in range(1, 11):
        temoins = [tuple(F(1) if (m >> i) & 1 else F(-1) for i in range(n)) for m in range(1 << n)]
        w = 2 ** n
        check(all(all(x != 0 for x in t) for t in temoins), f'B1 n={n}: condition')
        check(len(set(temoins)) == w, f'B1 n={n}: témoins distincts')
        check(ceil_log2(w) == n, f'B1 n={n}: borne {ceil_log2(w)}')

    for n in range(1, 8):
        temoins = [tuple(F(v) for v in perm) for perm in permutations(range(1, n + 1))]
        w = factorial(n)
        check(all(len(set(t)) == n for t in temoins), f'B2 n={n}: coordonnées distinctes')
        check(len(set(temoins)) == w, f'B2 n={n}: témoins distincts')
        check(ceil_log2(w) == ((w - 1).bit_length() if w > 1 else 0),
              f'B2 n={n}: borne {ceil_log2(w)}')

    for n in range(1, 6):
        perms = [tuple(F(v) for v in perm) for perm in permutations(range(1, n + 1))]
        signes = [tuple(F(1) if (m >> i) & 1 else F(-1) for i in range(n)) for m in range(1 << n)]
        temoins = [tuple(a * b for a, b in zip(x, s)) for x in perms for s in signes]
        w = factorial(n) * 2 ** n
        check(all(len(set(t)) == n and all(v != 0 for v in t) for t in temoins),
              f'B3 n={n}: témoins valides')
        check(len(set(temoins)) == w, f'B3 n={n}: nombre de composantes')

    for n in range(1, 11):
        w = factorial(n) * 2 ** n
        check(ceil_log2(w) == n + ceil_log2(factorial(n)), f'B4 n={n}: additivité')

    # ---------- Lot C ----------
    for n in range(2, 17):
        borne = ceil_log2(factorial(n))
        insertion = n * (n - 1) // 2
        fusion = n * ceil_log2(n) - n + 1 if n > 1 else 0
        check(borne <= insertion, f'C n={n}: insertion {insertion} >= {borne}')
        check(borne <= fusion, f'C n={n}: fusion {fusion} >= {borne}')

    print(f'Lot A : {len(list(combinations_with_replacement(range(-3,4),4)))} multensembles, '
          f'648 trinômes (moteur 03), 5 + 6 puissances, 20 textes')
    print('Lot B : motifs de signes n<=10, ordres n<=7, combiné n<=5, additivité n<=10')
    print('Lot C : borne contre insertion et fusion pour n = 2..16')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 990:
        failures.append(f'nombre de contrôles {count} au lieu de 990')
    for f in failures[:20]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
