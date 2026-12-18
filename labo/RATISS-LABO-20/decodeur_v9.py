#!/usr/bin/env python3
"""Cycle 20 : la logique du décodeur topologique (V9), reconstruite et testée exactement."""
import sys
from itertools import combinations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'RATISS-LABO-07'))
from persistance_drapeau import (all_cliques, boundary_ranks, dim_count,  # noqa: E402
                                 persistence, positive)

count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def clauses():
    return [tuple((i, s) for i, s in enumerate(signes)) for signes in product([0, 1], repeat=3)]


def satisfiable(f):
    for a in product([0, 1], repeat=3):
        if all(any((a[i] == 1) == (s == 0) for i, s in cl) for cl in f):
            return True
    return False


def complexes(f):
    e1, e2 = {}, {}
    for idx, cl in enumerate(f):
        lits = [2 * i + s for i, s in cl]
        for a, b in combinations(lits, 2):
            e1.setdefault((min(a, b), max(a, b)), idx)
        vs = [i for i, _ in cl]
        for a, b in combinations(vs, 2):
            e2.setdefault((a, b), idx)
    return e1, e2


def signature(n, edges):
    simp = [s for s in all_cliques(n, list(edges)) if s]
    r = boundary_ranks(simp)
    return tuple(dim_count(simp, k) - r.get(k, 0) - r.get(k + 1, 0) for k in range(3))


def code_barres(n, edges):
    bars = persistence(n, [0] * n, edges)
    return tuple(tuple(positive(bars[k])) for k in range(3))


def actif(n, edges, t):
    return [s for s in all_cliques(n, list(edges))
            if s and max([0] + [edges[e] for e in combinations(s, 2)]) <= t]


def main():
    cls = clauses()
    vus_betti, vus_code = {}, {}
    for mask in range(256):
        f = [cls[i] for i in range(8) if (mask >> i) & 1]
        sat = satisfiable(f)
        e1, e2 = complexes(f)

        # A : invariance sous la permutation x1 -> x2 -> x3 -> x1 des variables
        g = [[(i + 1) % 3 if False else i for i in range(3)] for _ in range(1)]
        perm = {0: 1, 1: 2, 2: 0}
        f_perm = [tuple((perm[i], s) for i, s in cl) for cl in f]
        f_perm = [tuple(sorted(cl)) for cl in f_perm]
        fp1, fp2 = complexes(f_perm)
        check(signature(6, e1) == signature(6, fp1) and signature(3, e2) == signature(3, fp2),
              f'A mask={mask}: signature non invariante')

        # B : cohérence code-barres / rangs à chaque seuil
        bars = code_barres(6, e1)
        seuils = sorted({b for k in range(3) for b, _ in bars[k]}
                        | {d for k in range(3) for _, d in bars[k] if d is not None})
        ok = True
        for t in seuils:
            for k in range(3):
                nb = sum(1 for b, d in bars[k] if b <= t and (d is None or t < d))
                ok = ok and nb == signature(6, {e: w for e, w in e1.items() if w <= t})[k]
        check(ok, f'B mask={mask}: code-barres incohérent')

        # C : invariance par retournement de tous les signes
        f_flip = [tuple((i, 1 - s) for i, s in cl) for cl in f]
        check(satisfiable(f_flip) == sat, f'C mask={mask}: retournement')

        vus_betti.setdefault((signature(6, e1), signature(3, e2)), set()).add(sat)
        vus_code.setdefault(code_barres(6, e1), set()).add(sat)

    coll_betti = {k: v for k, v in vus_betti.items() if len(v) > 1}
    coll_code = {k: v for k, v in vus_code.items() if len(v) > 1}
    check(len(vus_betti) < 256, 'D1: signatures de Betti')
    check(len(vus_code) < 256, 'D2: signatures de code-barres')
    check(len(coll_betti) > 0 or len(coll_code) > 0, 'D3: collision mixte')

    print(f'256 formules ; satisfaisables = {sum(1 for m in range(256) if satisfiable([cls[i] for i in range(8) if (m >> i) & 1]))}')
    print(f'Signature de Betti : {len(vus_betti)} valeurs distinctes, {len(coll_betti)} collision(s)')
    print(f'Code-barres        : {len(vus_code)} valeurs distinctes, {len(coll_code)} collision(s)')
    for k, v in list(coll_betti.items())[:3]:
        print(f'  collision Betti {k} -> statuts {v}')
    for k, v in list(coll_code.items())[:3]:
        print(f'  collision code  {k} -> statuts {v}')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 771:
        failures.append(f'nombre de contrôles {count} au lieu de 771')
    for f in failures[:10]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
