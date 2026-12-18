#!/usr/bin/env python3
"""Cycle 07b : le code-barres dépend-il du départage des simplexes de même valeur ?"""
import random
import sys
from itertools import combinations

from persistance_drapeau import all_cliques, bar_key, birth, positive, zero_length


def persistence(n, wV, wE, tag=None):
    items = [(birth(s, wV, wE), len(s) - 1, s) for s in all_cliques(n, list(wE))]
    key = (lambda x: (x[0], x[1], tag[x[2]])) if tag else (lambda x: (x[0], x[1], x[2]))
    items.sort(key=key)
    idx = {s: i for i, (_, _, s) in enumerate(items)}
    reduced, low = {}, {}
    for j, (_, d, s) in enumerate(items):
        col = {idx[f] for f in combinations(s, d)} if d > 0 else set()
        while col:
            p = max(col)
            if p in low:
                col ^= reduced[low[p]]
            else:
                low[p] = j
                reduced[j] = frozenset(col)
                break
    bars = {k: [] for k in range(4)}
    paired = set()
    for j, col in reduced.items():
        p = max(col)
        paired.add(p)
        bars[items[p][1]].append((items[p][0], items[j][0]))
    for i, (b, d, _) in enumerate(items):
        if i not in reduced and i not in paired:
            bars[d].append((b, None))
    return {k: tuple(sorted(v, key=bar_key)) for k, v in bars.items()}


def signature(bars):
    return ((positive(bars[0]), positive(bars[1])),
            len(zero_length(bars[0])) + len(zero_length(bars[1])))


def main():
    pairs = list(combinations(range(5), 2))
    ok = 0
    divergences = []
    for trial in range(300):
        rnd = random.Random(trial)
        edges = [pairs[i] for i in range(10) if rnd.getrandbits(1)]
        wV = [rnd.randrange(3) for _ in range(5)]
        wE = {tuple(sorted(e)): rnd.randrange(3) for e in edges}
        ref = signature(persistence(5, wV, wE))
        stable = True
        for seed in range(5):
            simplexes = all_cliques(5, list(wE))
            rnd2 = random.Random(1000 * trial + seed)
            tag = {s: rnd2.random() for s in simplexes}
            if signature(persistence(5, wV, wE, tag)) != ref:
                stable = False
        if stable:
            ok += 1
        else:
            divergences.append(trial)
    print(f'cas stables : {ok}/300 ; divergences : {divergences[:10]}')
    print(f'\nBILAN : {ok}/300 contrôles réussis ; {len(divergences)} échec(s).')
    if divergences:
        sys.exit(1)


if __name__ == '__main__':
    main()
