#!/usr/bin/env python3
"""Cycle 15 : cinq définitions candidates de « couche », calculées sur la même famille."""
import sys
from itertools import combinations
from math import gcd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'RATISS-LABO-07'))
from persistance_drapeau import rank_f2  # noqa: E402

count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def fam(N):
    return [(a, b, N - a - b) for a in range(N + 1) for b in range(N - a + 1)]


def beta0_edges(n, edges):
    return n - rank_f2([{u, v} for u, v in edges])


def profil_A(N):
    """Couche = seuil. Graphe sur les valeurs ; arête si deux valeurs cohabitent dans un triplet."""
    out = []
    for k in range(N + 1):
        vals = [v for v in range(N + 1) if v <= k]
        edges = set()
        for t in fam(N):
            if max(t) <= k:
                for u, v in combinations(sorted(set(t)), 2):
                    edges.add((u, v))
        out.append(beta0_edges(len(vals), sorted(edges)))
    return out


def profil_B(N):
    """Couche = demi-rotation. Profil = chiffres binaires (centres successifs)."""
    t, digits = (N, 0, 0), []
    while any(t):
        digits.append(sum(x % 2 for x in t))
        t = tuple(x // 2 for x in t)
    return digits


def profil_C(N):
    """Couche = famille de triplets de maximum <= k ; graphe d'intersection (>=2 valeurs)."""
    out = []
    for k in range(N + 1):
        tri = [t for t in fam(N) if max(t) <= k]
        idx = {t: i for i, t in enumerate(tri)}
        edges = set()
        for t1, t2 in combinations(tri, 2):
            common = len(set(t1) & set(t2))
            if common >= 2:
                edges.add((idx[t1], idx[t2]))
        b0 = beta0_edges(len(tri), sorted(edges)) if tri else 0
        b1 = len(edges) - len(tri) + b0 if tri else 0
        out.append((b0, b1))
    return out


def transfer_graph(N):
    states = fam(N)
    idx = {s: i for i, s in enumerate(states)}
    adj = {i: [] for i in range(len(states))}
    for s in states:
        for i in range(3):
            for j in range(3):
                if i != j and s[i] >= 1:
                    t = list(s)
                    t[i] -= 1
                    t[j] += 1
                    a, b = idx[s], idx[tuple(t)]
                    if b not in adj[a]:
                        adj[a].append(b)
    return states, adj


def profil_D(N):
    """Couche = distance dans le graphe des transferts, depuis (N,0,0)."""
    states, adj = transfer_graph(N)
    start = states.index((N, 0, 0))
    dist = {start: 0}
    front = [start]
    tailles = []
    while front:
        tailles.append(len(front))
        nxt = []
        for u in front:
            for v in adj[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    nxt.append(v)
        front = nxt
    return tailles


def profil_E(N):
    return 1 + sum(1 for s in fam(N) if gcd(*s) > 1)


def main():
    lignes = []
    for N in range(3, 13):
        A, B, C, D, E = profil_A(N), profil_B(N), profil_C(N), profil_D(N), profil_E(N)
        check(all(A[k] <= A[k - 1] + 1 for k in range(1, len(A))), f'A N={N}: β0 borné')
        check(sum(2 ** (k - 1) * c for k, c in enumerate(B, 1)) == N, f'B N={N}: chiffres')
        nouveaux = [sum(1 for t in fam(N) if max(t) == k) for k in range(N + 1)]
        check(all(C[k][0] <= C[k - 1][0] + nouveaux[k] for k in range(1, len(C))),
              f'C N={N}: β0 borné')
        check(sum(D) == len(fam(N)), f'D N={N}: couches couvrent les états')
        check(E == 1 + sum(1 for s in fam(N) if gcd(*s) > 1), f'E N={N}: formule')
        lignes.append((N, A, B, C, D, E))

    print('N | A (seuil) | B (médian) | C (intersection) | D (orbite) | E (composante)')
    for N, A, B, C, D, E in lignes:
        print(f'{N:2d} | {A} | {B} | {[b0 for b0, _ in C]} | {D} | {E}')

    print('\nNombre de valeurs différentes par profil (un profil constant ne dit rien) :')
    for N, A, B, C, D, E in lignes:
        print(f'{N:2d} | A:{len(set(A))} B:{len(set(B))} C:{len({b0 for b0, _ in C})} '
              f'D:{len(set(D))} E:1')

    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 50:
        failures.append(f'nombre de contrôles {count} au lieu de 50')
    for f in failures[:10]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
