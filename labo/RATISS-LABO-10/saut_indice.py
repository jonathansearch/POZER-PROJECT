#!/usr/bin/env python3
"""Cycle 10 : saut de l'indice à travers une arête, avec certificats exacts.

Réutilise le moteur du cycle 08 (aire, éventail, enveloppe, indice, bord) sans le modifier.
"""
import sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'RATISS-LABO-08'))
from polygones import aire, ccw, cross, fan, hull, on_boundary, parity_inside, winding  # noqa: E402

F = Fraction
count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def winding_vertical(poly, x):
    """Rayon vertical : rotation exacte de -90°, (x,y) -> (y,-x), puis même algorithme."""
    return winding([(p[1], -p[0]) for p in poly], (x[1], -x[0]))


def centroid(poly):
    n = len(poly)
    return (sum(p[0] for p in poly) / n, sum(p[1] for p in poly) / n)


def jump_points(poly, i):
    """(x_in, x_out) certifiés pour l'arête i d'un polygone convexe orienté positivement."""
    a, b = poly[i], poly[(i + 1) % len(poly)]
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    n_out = (b[1] - a[1], a[0] - b[0])
    eps = F(1, 4)
    x_out = (m[0] + eps * n_out[0], m[1] + eps * n_out[1])
    c = centroid(poly)
    x_in = (m[0] + (c[0] - m[0]) / 4, m[1] + (c[1] - m[1]) / 4)
    return a, b, x_in, x_out


def audit_convexe(poly, tag):
    for i in range(len(poly)):
        a, b, x_in, x_out = jump_points(poly, i)
        check(cross(a, b, x_out) < 0 and cross(a, b, x_in) > 0
              and not on_boundary(poly, x_in) and not on_boundary(poly, x_out),
              f'{tag}: certificats arête {i}')
        check(winding(poly, x_in) == 1 and winding(poly, x_out) == 0,
              f'{tag}: saut arête {i}')


def audit_trois(poly, grid, tag):
    pts = [x for x in grid if not on_boundary(poly, x)]
    ok = all(winding(poly, x) == winding_vertical(poly, x) == (1 if parity_inside(poly, x) else 0)
             for x in pts)
    check(ok, f'{tag}: trois algorithmes')


def entaille(tri):
    """Triangle orienté positivement -> quadrilatère simple avec un seul sommet rentrant."""
    h0, h1, h2 = ccw(tri)
    p = centroid((h0, h1, h2))
    return [h0, h1, p, h2]


def reflex_count(poly):
    n = len(poly)
    return sum(1 for i in range(n)
               if cross(poly[i - 1], poly[i], poly[(i + 1) % n]) < 0)


def main():
    grid4 = [(F(x), F(y)) for x in range(4) for y in range(4)]
    grid3 = [(F(x), F(y)) for x in range(3) for y in range(3)]

    triangles = [ccw(t) for t in combinations(grid4, 3) if aire(t) != 0]
    polys = [hull(q) for q in combinations(grid3, 4)]
    print(f'Lot A : {len(triangles)} triangles + {len(polys)} enveloppes = '
          f'{len(triangles)+len(polys)} polygones convexes')

    for i, p in enumerate(triangles):
        audit_convexe(p, f'A{i}')
    for i, p in enumerate(polys):
        audit_convexe(p, f'D{i}')

    notched = [entaille(t) for t in triangles]
    print(f'Lot B : {len(notched)} quadrilatères entaillés construits')
    for i, p in enumerate(notched):
        check(aire(p) > 0, f'B{i}: orientation')
        check(reflex_count(p) == 1, f'B{i}: un seul sommet rentrant')
        check(all(winding(p, centroid(t)) == 1 for t in fan(p)), f'B{i}: centroïdes')
        far = (min(x[0] for x in p) - 3, min(x[1] for x in p) - 3)
        check(winding(p, far) == 0, f'B{i}: point extérieur')
        check(all(winding(p, x) == (1 if parity_inside(p, x) else 0)
                  for x in grid4 if not on_boundary(p, x)), f'B{i}: parité')

    for i, p in enumerate(triangles):
        audit_trois(p, grid4, f'A{i}')
    for i, p in enumerate(polys):
        audit_trois(p, grid3, f'D{i}')
    for i, p in enumerate(notched):
        audit_trois(p, grid4, f'B{i}')

    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 7730:
        failures.append(f'nombre de contrôles {count} au lieu de 7 730')
    for f in failures[:20]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
