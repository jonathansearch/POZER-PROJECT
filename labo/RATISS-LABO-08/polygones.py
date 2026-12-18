#!/usr/bin/env python3
"""Cycle 08 : polygones rationnels exacts, aire signée, remplissage, indice de point.

Réutilise rank_f2 du moteur du cycle 07 sans le modifier.
"""
import sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'RATISS-LABO-07'))
from persistance_drapeau import rank_f2  # noqa: E402

F = Fraction
count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def aire(poly):
    n = len(poly)
    return sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1]
               for i in range(n)) / 2


def ccw(poly):
    return list(poly) if aire(poly) > 0 else list(reversed(poly))


def hull(points):
    pts = sorted(set(points))
    if len(pts) < 3:
        return pts
    lower = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def fan(poly):
    return [(poly[0], poly[i], poly[i + 1]) for i in range(1, len(poly) - 1)]


def winding(poly, x):
    wn, n = 0, len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        if a[1] <= x[1]:
            if b[1] > x[1] and cross(a, b, x) > 0:
                wn += 1
        elif b[1] <= x[1] and cross(a, b, x) < 0:
            wn -= 1
    return wn


def parity_inside(poly, x):
    inside, n = False, len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        if (a[1] > x[1]) != (b[1] > x[1]):
            lhs = (x[0] - a[0]) * (b[1] - a[1])
            rhs = (x[1] - a[1]) * (b[0] - a[0])
            if (lhs < rhs) == (b[1] > a[1]):
                inside = not inside
    return inside


def on_boundary(poly, x):
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        if cross(a, b, x) == 0 and \
                min(a[0], b[0]) <= x[0] <= max(a[0], b[0]) and \
                min(a[1], b[1]) <= x[1] <= max(a[1], b[1]):
            return True
    return False


def betti_2d(vertices, edges, faces):
    vi = {v: i for i, v in enumerate(vertices)}
    ei = {tuple(sorted(e)): i for i, e in enumerate(edges)}
    r1 = rank_f2([{vi[u], vi[v]} for u, v in edges])
    r2 = rank_f2([{ei[tuple(sorted((f[0], f[1])))], ei[tuple(sorted((f[1], f[2])))],
                   ei[tuple(sorted((f[0], f[2])))]} for f in faces])
    return len(vertices) - r1, len(edges) - r1 - r2


def skeleton(poly):
    n = len(poly)
    return poly, [(poly[i], poly[(i + 1) % n]) for i in range(n)], []


def filled(poly):
    n = len(poly)
    edges = [(poly[i], poly[(i + 1) % n]) for i in range(n)]
    edges += [(poly[0], poly[i]) for i in range(2, n - 1)]
    return poly, edges, fan(poly)


def audit(poly, grid):
    """Renvoie la liste des (booléen, étiquette) pour un polygone convexe orienté CCW."""
    out = []
    rev = list(reversed(poly))
    out.append((aire(poly) > 0 and aire(rev) == -aire(poly), 'orientation/signe'))
    out.append((aire(poly) == sum(aire(t) for t in fan(poly)), 'additivité aire'))
    v, e, f = skeleton(poly)
    b0, b1 = betti_2d(v, e, f)
    out.append((b0 == 1 and b1 == 1, f'squelette β=({b0},{b1})'))
    v, e, f = filled(poly)
    b0, b1 = betti_2d(v, e, f)
    chi = len(v) - len(e) + len(f)
    out.append((b1 == 0 and chi == 1, f'rempli β1={b1} χ={chi}'))
    tris = fan(poly)
    safe = [x for x in grid if not any(on_boundary(t, x) for t in tris)]
    out.append((all(winding(poly, x) == sum(winding(t, x) for t in tris) for x in safe),
                'additivité indice'))
    for x in grid:
        if on_boundary(poly, x):
            out.append((True, 'bord'))
        else:
            out.append((winding(poly, x) == (1 if parity_inside(poly, x) else 0),
                        f'indice {x}'))
    return out


def run_audit(poly, grid, tag, stats):
    for ok, label in audit(poly, grid):
        if label == 'bord':
            stats['bord'] += 1
        check(ok, f'{tag}: {label}')


def main():
    stats = {'bord': 0}
    grid4 = [(F(x), F(y)) for x in range(4) for y in range(4)]
    grid3 = [(F(x), F(y)) for x in range(3) for y in range(3)]

    triples = list(combinations(grid4, 3))
    triangles = [t for t in triples if aire(t) != 0]
    print(f'Lot A : {len(triples)} triples, {len(triples)-len(triangles)} alignés, '
          f'{len(triangles)} triangles')
    for t in triangles:
        run_audit(ccw(t), grid4, f'A{t}', stats)

    quads = list(combinations(grid3, 4))
    polys = [hull(q) for q in quads]
    print(f'Lot D : {len(quads)} quadruplets, enveloppes à 3 sommets = '
          f'{sum(1 for p in polys if len(p) == 3)}, à 4 sommets = '
          f'{sum(1 for p in polys if len(p) == 4)}')
    for i, p in enumerate(polys):
        run_audit(p, grid3, f'D{i}', stats)

    R = [[F(3, 5), F(-4, 5)], [F(4, 5), F(3, 5)]]
    tr = (F(1, 2), F(7, 3))
    lam = F(3, 2)
    apply = lambda M, x: (M[0][0] * x[0] + M[0][1] * x[1], M[1][0] * x[0] + M[1][1] * x[1])
    for t in triangles[:40]:
        p = ccw(t)
        pr = [apply(R, x) for x in p]
        pt = [(x[0] + tr[0], x[1] + tr[1]) for x in p]
        pl = [(lam * x[0], lam * x[1]) for x in p]
        check(aire(pr) == aire(p), 'rotation: aire')
        check(aire(pt) == aire(p), 'translation: aire')
        check(aire(pl) == lam ** 2 * aire(p), 'homothétie: aire λ²')
        safeR = [x for x in grid4 if not on_boundary(p, x) and not on_boundary(pr, apply(R, x))]
        safeT = [x for x in grid4 if not on_boundary(p, x)
                 and not on_boundary(pt, (x[0] + tr[0], x[1] + tr[1]))]
        check(all(winding(pr, apply(R, x)) == winding(p, x) for x in safeR), 'rotation: indice')
        check(all(winding(pt, (x[0] + tr[0], x[1] + tr[1])) == winding(p, x) for x in safeT),
              'translation: indice')
        ok = True
        for q in (pr, pt, pl):
            v, e, f = skeleton(q)
            ok = ok and betti_2d(v, e, f) == (1, 1)
        check(ok, 'transformations: β du squelette')

    for t in triangles:
        p = ccw(t)
        ok = True
        for tri in fan(p):
            c = ((tri[0][0] + tri[1][0] + tri[2][0]) / 3, (tri[0][1] + tri[1][1] + tri[2][1]) / 3)
            ok = ok and winding(p, c) == 1
        check(ok, 'Lot C triangle: centroïdes')
    for p in polys:
        ok = True
        for tri in fan(p):
            c = ((tri[0][0] + tri[1][0] + tri[2][0]) / 3, (tri[0][1] + tri[1][1] + tri[2][1]) / 3)
            ok = ok and winding(p, c) == 1
        check(ok, 'Lot C polygone: centroïdes')

    print(f'\nPoints de grille sur un bord : {stats["bord"]} (exclus de la comparaison)')
    print(f'BILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 13482:
        failures.append(f'nombre de contrôles {count} au lieu de 13 482')
    for f in failures[:20]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
