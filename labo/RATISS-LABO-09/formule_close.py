#!/usr/bin/env python3
"""Cycle 09c : H_m est complet et beta1(G^x_n) = somme des (phi(m)-1)(phi(m)-2)/2."""
import sys
from math import gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'RATISS-LABO-07'))
from persistance_drapeau import rank_f2  # noqa: E402
from unites import graph_mult  # noqa: E402
from decomposition import H  # noqa: E402


def phi(m):
    return sum(1 for u in range(1, m + 1) if gcd(u, m) == 1)


count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def main():
    for m in range(1, 201):
        verts, edges = H(m)
        k = phi(m)
        attendu = (k - 1) * (k - 2) // 2
        beta1 = len(edges) - rank_f2([{x, y} for x, y in edges])
        check(len(verts) == k and len(edges) == k * (k - 1) // 2 and beta1 == attendu,
              f'A{m}: |V|={len(verts)} |E|={len(edges)} β1={beta1}')

    for n in range(2, 201):
        edges = graph_mult(n)
        gauche = len(edges) - rank_f2([{u, v} for u, v in edges])
        droite = sum((phi(m) - 1) * (phi(m) - 2) // 2 for m in range(1, n + 1) if n % m == 0)
        check(gauche == droite, f'B{n}: β1={gauche} vs formule={droite}')

    print('Lot A : 200 valeurs de m ; H_m = K_φ(m) vérifié')
    print('Lot B : 199 valeurs de n ; formule close vérifiée')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 399:
        failures.append(f'nombre de contrôles {count} au lieu de 399')
    for f in failures[:20]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
