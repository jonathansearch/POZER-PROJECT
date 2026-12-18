#!/usr/bin/env python3
"""Cycle 26 : le transfert comme thermomètre — temps de relaxation d'une couche de triangles."""
import random
import sys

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


def satisfiable(cl, limite=20000):
    cpt = [0]

    def rec(cl):
        cpt[0] += 1
        if cpt[0] > limite:
            return None
        if not cl:
            return True
        for c in cl:
            if len(c) == 1:
                v, s = c[0]
                ncl = []
                for d in cl:
                    if any(x == v and t == s for x, t in d):
                        continue
                    nd = tuple((x, t) for x, t in d if not (x == v and t != s))
                    if not nd:
                        return False
                    ncl.append(nd)
                return rec(ncl)
        freq = {}
        for c in cl:
            for v, _ in c:
                freq[v] = freq.get(v, 0) + 1
        v = max(freq, key=freq.get)
        for val in (True, False):
            ncl = []
            ok = True
            for d in cl:
                if any(x == v and t == val for x, t in d):
                    continue
                nd = tuple((x, t) for x, t in d if not (x == v and t != val))
                if not nd:
                    ok = False
                    break
                ncl.append(nd)
            if ok and rec(ncl):
                return True
        return False

    return rec(cl)


def walksat(cl, n, rnd, max_flips):
    affect = [rnd.choice([False, True]) for _ in range(n)]
    occ = {v: [k for k, c in enumerate(cl) if any(x == v for x, _ in c)] for v in range(n)}

    def sats(k):
        return any(affect[x] == t for x, t in cl[k])

    sat = [sats(k) for k in range(len(cl))]
    for f in range(max_flips):
        unsat = [k for k in range(len(cl)) if not sat[k]]
        if not unsat:
            return f, True
        k = rnd.choice(unsat)
        if rnd.random() < 0.3:
            v = rnd.choice(cl[k])[0]
        else:
            best, bv = -1, cl[k][0][0]
            for v0, _ in cl[k]:
                avant = sum(1 for j in occ[v0] if sat[j])
                affect[v0] = not affect[v0]
                apres = sum(1 for j in occ[v0] if sats(j))
                affect[v0] = not affect[v0]
                gain = apres - avant
                if gain > best:
                    best, bv = gain, v0
            v = bv
        affect[v] = not affect[v]
        for j in occ[v]:
            sat[j] = sats(j)
    return max_flips, not any(not s for s in sat)


def main():
    rnd = random.Random(20261216)
    densites = [3.5 + 0.5 * k for k in range(6)]
    resultats = {}
    for n in range(10, 23):
        taux, flips, noyaux = [], [], []
        for d in densites:
            m = int(round(d * n))
            K = 25
            sats, tot, nsat, echecs, nsolved = 0, 0, 0, 0, 0
            for _ in range(K):
                cl = instance(n, m, rnd)
                if satisfiable(cl):
                    sats += 1
                    f, ok = walksat(cl, n, rnd, 10 * n)
                    nsat += 1
                    if ok:
                        tot += f
                        nsolved += 1
                    else:
                        echecs += 1
            taux.append(sats / K)
            flips.append(tot / nsolved if nsolved else 0.0)
            noyaux.append(echecs / nsat if nsat else 0.0)
        resultats[n] = (taux, flips, noyaux)
        check(all(taux[i] >= taux[i + 1] - 2 / 25 for i in range(len(taux) - 1)), f'C n={n}: taux')
        pic = densites[flips.index(max(flips))]
        demi = None
        for i in range(len(taux) - 1):
            if taux[i] >= 0.5 >= taux[i + 1]:
                demi = densites[i] + 0.5 * (taux[i] - 0.5) / max(1e-9, taux[i] - taux[i + 1])
                break
        check(demi is not None and abs(pic - demi) <= 0.5,
              f'A n={n}: pic {pic} vs demi {demi}')
        if n == 22:
            check(max(flips) > max(resultats[10][1]), 'B: le temps croît de n=10 à n=22')

    print('δ      |', ' | '.join(f'n={n}' for n in (12, 16, 20, 24)))
    for k, d in enumerate(densites):
        ligne = f'{d:4.1f}   |'
        for n in (12, 16, 20, 22):
            taux, flips, noyaux = resultats[n]
            ligne += f' {flips[k]:6.1f} ({taux[k]:.2f}) |'
        print(ligne)
    print('\nPic des transferts, et épaisseur où le taux passe par 0,5 :')
    for n in sorted(resultats):
        taux, flips, noyaux = resultats[n]
        pic = densites[flips.index(max(flips))]
        demi = None
        for i in range(len(taux) - 1):
            if taux[i] >= 0.5 >= taux[i + 1]:
                demi = densites[i] + 0.5 * (taux[i] - 0.5) / max(1e-9, taux[i] - taux[i + 1])
                break
        print(f'  n={n:2d} : pic {pic:.1f} ({max(flips):.1f} transferts)   '
              f'demi {demi if demi is None else round(demi, 2)}   '
              f'noyau au pic {noyaux[flips.index(max(flips))]:.2f}')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 27:
        failures.append(f'nombre de contrôles {count} au lieu de 27')
    for f in failures[:8]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
