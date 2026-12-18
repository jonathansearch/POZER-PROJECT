#!/usr/bin/env python3
"""ratiss-puzzles : logigramme (puzzle d'Einstein) comme une couche.

Section de RATISS : le BINAIRE, mais avec des contraintes d'IMPLICATION
(« a cote de », « a gauche de ») et non d'exclusion comme au sudoku.

  - points    : les attributs (categorie, valeur)
  - polarites : les maisons possibles pour cet attribut
  - couche    : les indices
  - gel       : les attributs dont la maison est la meme dans TOUTES les solutions
"""
import random
import sys
from itertools import permutations

CATEGORIES = ['couleur', 'nationalite', 'boisson', 'animal']
VALEURS = {
    'couleur': ['rouge', 'vert', 'bleu', 'jaune'],
    'nationalite': ['anglais', 'espagnol', 'norvegien', 'japonais'],
    'boisson': ['the', 'cafe', 'lait', 'eau'],
    'animal': ['chien', 'chat', 'oiseau', 'poisson'],
}
N = 4


def toutes_variables():
    return [(c, v) for c in CATEGORIES for v in VALEURS[c]]


def domaines():
    return {var: set(range(N)) for var in toutes_variables()}


def propage(dom, indices):
    """Propagation jusqu'au point fixe. Rend (dom, contradiction)."""
    change = True
    while change:
        change = False
        # 1. tout-different dans chaque categorie
        for c in CATEGORIES:
            for v1 in VALEURS[c]:
                d1 = dom[(c, v1)]
                if len(d1) == 1:
                    h = next(iter(d1))
                    for v2 in VALEURS[c]:
                        if v2 == v1:
                            continue
                        if h in dom[(c, v2)]:
                            dom[(c, v2)] = dom[(c, v2)] - {h}
                            change = True
                            if not dom[(c, v2)]:
                                return dom, True
        # 2. les indices
        for ind in indices:
            t = ind[0]
            if t == 'fixe':
                _, var, h = ind
                if dom[var] != {h}:
                    dom[var] = {h}
                    change = True
            elif t == 'meme':
                _, a, b = ind
                inter = dom[a] & dom[b]
                if inter != dom[a] or inter != dom[b]:
                    dom[a], dom[b] = set(inter), set(inter)
                    change = True
                    if not inter:
                        return dom, True
            elif t == 'voisin':
                _, a, b = ind
                da = {h for h in dom[a] if any(abs(h - h2) == 1 for h2 in dom[b])}
                db = {h for h in dom[b] if any(abs(h - h2) == 1 for h2 in dom[a])}
                if da != dom[a] or db != dom[b]:
                    dom[a], dom[b] = da, db
                    change = True
                    if not da or not db:
                        return dom, True
            elif t == 'gauche':
                _, a, b = ind
                da = {h for h in dom[a] if any(h < h2 for h2 in dom[b])}
                db = {h for h in dom[b] if any(h2 < h for h2 in dom[a])}
                if da != dom[a] or db != dom[b]:
                    dom[a], dom[b] = da, db
                    change = True
                    if not da or not db:
                        return dom, True
    return dom, False


def resout(indices, limite=2):
    """Compte les solutions jusqu'a `limite`. Rend (nb, branchements, dom final)."""
    branchements = [0]
    vars_ = toutes_variables()

    def rec(dom):
        dom, contra = propage(dom, indices)
        if contra:
            return 0, dom
        libres = [v for v in vars_ if len(dom[v]) > 1]
        if not libres:
            return 1, dom
        branchements[0] += 1
        var = min(libres, key=lambda v: len(dom[v]))
        total = 0
        for h in sorted(dom[var]):
            d2 = {k: set(s) for k, s in dom.items()}
            d2[var] = {h}
            n, d3 = rec(d2)
            total += n
            if total >= limite:
                return total, d3
        return total, dom

    compte, dom_final = rec(domaines())
    return compte, branchements[0], dom_final


def gel(dom):
    vars_ = toutes_variables()
    return sum(1 for v in vars_ if len(dom[v]) == 1) / len(vars_)


def solution_aleatoire(rnd):
    sol = {}
    for c in CATEGORIES:
        perm = list(range(N))
        rnd.shuffle(perm)
        for v, h in zip(VALEURS[c], perm):
            sol[(c, v)] = h
    return sol


def indices_vrais(sol, rnd, combien=40):
    """Tire des indices VRAIS dans la solution."""
    vars_ = toutes_variables()
    out = []
    for _ in range(combien):
        t = rnd.choice(['fixe', 'meme', 'voisin', 'gauche'])
        a = rnd.choice(vars_)
        b = rnd.choice(vars_)
        if a == b:
            continue
        if t == 'fixe':
            out.append(('fixe', a, sol[a]))
        elif t == 'meme' and sol[a] == sol[b] and a[0] != b[0]:
            out.append(('meme', a, b))
        elif t == 'voisin' and abs(sol[a] - sol[b]) == 1:
            out.append(('voisin', a, b))
        elif t == 'gauche' and sol[a] < sol[b]:
            out.append(('gauche', a, b))
    return out


def genere(rnd, max_indices=40):
    """Ajoute des indices vrais jusqu'a l'unicite, puis retire les redondants."""
    sol = solution_aleatoire(rnd)
    pool = indices_vrais(sol, rnd, 80)
    rnd.shuffle(pool)
    gardes = []
    for ind in pool:
        if len(gardes) >= max_indices:
            break
        essai = gardes + [ind]
        n, _, _ = resout(essai, limite=2)
        if n >= 1:
            gardes = essai
            if n == 1:
                break
    n, _, _ = resout(gardes, limite=2)
    if n != 1:
        return None
    # minimalite : retirer les redondants
    i = 0
    while i < len(gardes):
        essai = gardes[:i] + gardes[i + 1:]
        n2, _, _ = resout(essai, limite=2)
        if n2 == 1:
            gardes = essai
        else:
            i += 1
    return gardes, sol


def affiche_indice(ind):
    if ind[0] == 'fixe':
        return f'{ind[1][0]} {ind[1][1]} = maison {ind[2]+1}'
    return f'{ind[1][0]} {ind[1][1]} {ind[0]} {ind[2][0]} {ind[2][1]}'


def main():
    rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 20261216)
    print('=== ratiss-puzzles : logigramme ===\n')
    r = genere(rnd)
    if r is None:
        print('echec de generation')
        return
    indices, sol = r
    n, br, dom = resout(indices, limite=2)
    print(f'{N} maisons, {len(CATEGORIES)} categories, {len(toutes_variables())} attributs')
    print(f'indices : {len(indices)} | solutions : {n} | gel : {gel(dom):.3f} | branchements : {br}\n')
    for ind in indices:
        print('  -', affiche_indice(ind))
    print('\nsolution :')
    for h in range(N):
        ligne = [f'{c}={v}' for c in CATEGORIES for v in VALEURS[c] if sol[(c, v)] == h]
        print(f'  maison {h+1} : ' + ', '.join(ligne))


if __name__ == '__main__':
    main()
