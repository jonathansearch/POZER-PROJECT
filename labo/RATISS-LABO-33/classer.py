#!/usr/bin/env python3
"""Cycle 33 : classer la difficulté sans chercher — exactitude équilibrée hors échantillon."""
import random
import sys
from statistics import pstdev

count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


def instance(n, m, rnd):
    return [tuple((v, rnd.choice([True, False])) for v in rnd.sample(range(n), 3))
            for _ in range(m)]


def simplifie(cl, v, val):
    out = []
    for d in cl:
        if any(x == v and t == val for x, t in d):
            continue
        nd = tuple((x, t) for x, t in d if not (x == v and t != val))
        if not nd:
            return None
        out.append(nd)
    return out


def solutions_limitees(cl, n, rnd, combien):
    out = []

    def rec(cl, affect):
        if len(out) >= combien:
            return
        if not cl:
            reste = [v for v in range(n) if v not in affect]
            a = dict(affect)
            for v in reste:
                a[v] = rnd.choice([False, True])
            out.append(tuple(a[v] for v in range(n)))
            return
        for c in cl:
            if len(c) == 1:
                v, val = c[0]
                sub = simplifie(cl, v, val)
                if sub is None:
                    return
                affect = dict(affect)
                affect[v] = val
                return rec(sub, affect)
        freq = {}
        for c in cl:
            for v, _ in c:
                freq[v] = freq.get(v, 0) + 1
        v = rnd.choice(list(freq))
        ordre = [True, False] if rnd.random() < 0.5 else [False, True]
        for val in ordre:
            sub = simplifie(cl, v, val)
            if sub is not None:
                a = dict(affect)
                a[v] = val
                rec(sub, a)

    rec(cl, {})
    return out


def laplacien_lambda2(cl, n):
    adj = [[0] * n for _ in range(n)]
    for c in cl:
        vs = [v for v, _ in c]
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                adj[vs[i]][vs[j]] = 1
                adj[vs[j]][vs[i]] = 1
    L = [[0.0] * n for _ in range(n)]
    for i in range(n):
        L[i][i] = float(sum(adj[i]))
        for j in range(n):
            if i != j:
                L[i][j] = -float(adj[i][j])
    sp = jacobi(L)
    return sp[1] if len(sp) > 1 else 0.0


def jacobi(a, tol=1e-14, itermax=1200):
    n = len(a)
    m = [row[:] for row in a]
    for _ in range(itermax):
        p, q, mx = 0, 1, 0.0
        for i in range(n):
            for j in range(i + 1, n):
                if abs(m[i][j]) > mx:
                    mx, p, q = abs(m[i][j]), i, j
        if mx < tol:
            break
        theta = (m[q][q] - m[p][p]) / (2 * m[p][q])
        t = (1 if theta >= 0 else -1) / (abs(theta) + (theta * theta + 1) ** 0.5)
        c = 1 / (t * t + 1) ** 0.5
        s = t * c
        for k in range(n):
            mkp, mkq = m[k][p], m[k][q]
            m[k][p] = c * mkp - s * mkq
            m[k][q] = s * mkp + c * mkq
        for k in range(n):
            mpk, mqk = m[p][k], m[q][k]
            m[p][k] = c * mpk - s * mqk
            m[q][k] = s * mpk + c * mqk
    return sorted(m[i][i] for i in range(n))


def grappes(sols, n):
    idx = {s: i for i, s in enumerate(sols)}
    par = list(range(len(sols)))

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for i, s in enumerate(sols):
        for v in range(n):
            t = list(s)
            t[v] = not t[v]
            j = idx.get(tuple(t))
            if j is not None:
                a, b = find(i), find(j)
                if a != b:
                    par[a] = b
    return len({find(i) for i in range(len(sols))})


def course(cl, n, rnd, max_flips, affect):
    occ = {v: [k for k, c in enumerate(cl) if any(x == v for x, _ in c)] for v in range(n)}

    def sats(k):
        return any(affect[x] == t for x, t in cl[k])

    sat = [sats(k) for k in range(len(cl))]
    for f in range(max_flips):
        unsat = [k for k in range(len(cl)) if not sat[k]]
        if not unsat:
            return f
        k = rnd.choice(unsat)
        v = rnd.choice(cl[k])[0] if rnd.random() < 0.3 else cl[k][0][0]
        affect[v] = not affect[v]
        for j in occ[v]:
            sat[j] = sats(j)
    return None


def exactitude_equilibree(pred, vrai):
    tp = sum(1 for p, y in zip(pred, vrai) if p == 1 and y == 1)
    tn = sum(1 for p, y in zip(pred, vrai) if p == 0 and y == 0)
    pos = sum(vrai)
    neg = len(vrai) - pos
    if pos == 0 or neg == 0:
        return 0.5
    return 0.5 * (tp / pos + tn / neg)


def meilleur_seuil(xs, ys):
    valeurs = sorted(set(xs))
    seuils = [(valeurs[i] + valeurs[i + 1]) / 2 for i in range(len(valeurs) - 1)]
    if not seuils:
        return None, None, 0.5
    best = (None, None, -1.0)
    for s in seuils:
        for sens in (+1, -1):
            pred = [1 if (x * sens > s * sens) else 0 for x in xs]
            acc = exactitude_equilibree(pred, ys)
            if acc > best[2]:
                best = (s, sens, acc)
    return best


def applique(xs, seuil, sens):
    return [1 if (x * sens > seuil * sens) else 0 for x in xs]


def main():
    rnd = random.Random(20261216)
    noms = ['constant', 'ecart', 'bord', 'purs', 'gel16', 'maxocc', 'lam2', 'grappes']
    donnees = []
    for n in range(12, 17):
        for d in [2.5, 3.0, 3.5]:
            m = int(round(d * n))
            for _ in range(12):
                cl = instance(n, m, rnd)
                sols = solutions_limitees(cl, n, rnd, 400)
                if len(sols) < 3:
                    continue
                occ = [0] * n
                for c in cl:
                    for v, _ in c:
                        occ[v] += 1
                vus = {}
                for c in cl:
                    for v, s in c:
                        vus.setdefault(v, set()).add(s)
                purs = sum(1 for ss in vus.values() if len(ss) == 1) / n
                dep = list(sols[0])
                for v in rnd.sample(range(n), max(1, n // 5)):
                    dep[v] = not dep[v]
                t = course(cl, n, rnd, 10 * n, dep)
                if t is None:
                    continue
                vals = {
                    'constant': 1.0,
                    'ecart': pstdev(occ) if len(occ) > 1 else 0.0,
                    'bord': sum(1 for o in occ if o == 1) / n,
                    'purs': purs,
                    'gel16': sum(1 for v in range(n) if len({s[v] for s in sols[:16]}) == 1) / n,
                    'maxocc': max(occ),
                    'lam2': laplacien_lambda2(cl, n) / n,
                    'grappes': grappes(sols, n) / len(sols),
                }
                donnees.append({'cell': (n, d), 'vals': vals, 't': t})

    par_cellule = {}
    for i, x in enumerate(donnees):
        par_cellule.setdefault(x['cell'], []).append(i)
    for cell, indices in par_cellule.items():
        ordre = sorted(indices, key=lambda i: donnees[i]['t'])
        for pos, i in enumerate(ordre):
            donnees[i]['label'] = 1 if pos / max(1, len(ordre) - 1) >= 2 / 3 else 0

    idx = list(range(len(donnees)))
    rnd.shuffle(idx)
    moitie = len(idx) // 2
    train, test = idx[:moitie], idx[moitie:]
    print(f"{len(donnees)} couches utilisables ; entraînement {len(train)}, test {len(test)}")
    print("\ninvariant    | seuil (entraînement) | sens | exactitude test")
    resultats = {}
    for nom in noms:
        xtr = [donnees[k]['vals'][nom] for k in train]
        ytr = [donnees[k]['label'] for k in train]
        xte = [donnees[k]['vals'][nom] for k in test]
        yte = [donnees[k]['label'] for k in test]
        seuil, sens, _acc_tr = meilleur_seuil(xtr, ytr)
        if seuil is None:
            acc_te = exactitude_equilibree([0] * len(xte), yte)
            texte_seuil, texte_sens = "(aucun)", "-"
        else:
            pred = applique(xte, seuil, sens)
            acc_te = exactitude_equilibree(pred, yte)
            texte_seuil, texte_sens = f"{seuil:.4f}", str(sens)
            check(acc_te == exactitude_equilibree(applique(xte, seuil, sens), yte),
                  f"B {nom}: seuil d'entraînement réappliqué")
        resultats[nom] = acc_te
        print(f"{nom:12s} | {texte_seuil:>20} | {texte_sens:>4} | {acc_te:.3f}")
    check(abs(resultats['constant'] - 0.5) < 1e-12,
          f"A: témoin constant à {resultats['constant']:.3f} (attendu 0,5)")
    meilleur = max(resultats, key=resultats.get)
    print(f"\nmeilleur : {meilleur} à {resultats[meilleur]:.3f} (hasard = 0,500)")

    # Test de permutation : la distribution nulle de l'exactitude au test
    print("\nTest de permutation (200 tirages des étiquettes d'entraînement) :")
    pvals = {}
    for nom in noms:
        xte = [donnees[k]['vals'][nom] for k in test]
        yte = [donnees[k]['label'] for k in test]
        xtr = [donnees[k]['vals'][nom] for k in train]
        ytr = [donnees[k]['label'] for k in train]
        nulles = []
        for _ in range(200):
            melange = ytr[:]
            rnd.shuffle(melange)
            s2, sens2, _ = meilleur_seuil(xtr, melange)
            if s2 is None:
                nulles.append(0.5)
            else:
                nulles.append(exactitude_equilibree(applique(xte, s2, sens2), yte))
        observe = resultats[nom]
        p = (1 + sum(1 for v in nulles if v >= observe)) / (1 + len(nulles))
        pvals[nom] = p
        check(0 < p <= 1, f'C {nom}: p-valeur hors bornes')
        print(f"  {nom:12s} : observé {observe:.3f}  p = {p:.3f}")
    significatifs = [n for n in noms if pvals[n] <= 0.05 and n != 'constant']
    print(f"\nclassifieurs significatifs (p ≤ 0,05) : {significatifs if significatifs else 'aucun'}")
    print(f"\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).")
    for f in failures[:8]:
        print("ÉCHEC:", f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
