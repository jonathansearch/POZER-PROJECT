#!/usr/bin/env python3
"""Cycle 34 : l'exposant du rivage — loi d'échelle du bord de satisfiabilité."""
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


def satisfiable(cl, n, limite=20000):
    cpt = [0]

    def rec(cl):
        cpt[0] += 1
        if cpt[0] > limite:
            return None
        if not cl:
            return True
        for c in cl:
            if len(c) == 1:
                v, val = c[0]
                sub = simplifie(cl, v, val)
                if sub is None:
                    return False
                return rec(sub)
        freq = {}
        for c in cl:
            for v, _ in c:
                freq[v] = freq.get(v, 0) + 1
        v = max(freq, key=freq.get)
        for val in (True, False):
            sub = simplifie(cl, v, val)
            if sub is not None and rec(sub):
                return True
        return False

    r = rec(cl)
    return False if r is None else r


def taux(n, delta, rnd, echantillons=100):
    m = int(round(delta * n))
    sats = 0
    for _ in range(echantillons):
        cl = instance(n, m, rnd)
        if satisfiable(cl, n):
            sats += 1
    return sats / echantillons


def bord(n, rnd, echantillons=100):
    bas, haut = 3.0, 6.0
    for _ in range(8):
        milieu = (bas + haut) / 2
        t = taux(n, milieu, rnd, echantillons)
        if t >= 0.5:
            bas = milieu
        else:
            haut = milieu
    return bas, haut, rnd


def main():
    rnd = random.Random(20261216)
    tailles = [8, 10, 12, 14, 16, 18, 20]
    bords = {}
    for n in tailles:
        # monotonie du taux en delta
        tauxs = [taux(n, d, rnd, 100) for d in (3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0)]
        check(all(tauxs[i] >= tauxs[i + 1] - 2 / 100 for i in range(len(tauxs) - 1)),
              f'A n={n}: taux non monotone {tauxs}')
        bas, haut, _ = bord(n, rnd, 100)
        t_bas = taux(n, bas, rnd, 400)
        t_haut = taux(n, haut, rnd, 400)
        check(t_bas >= 0.5 - 0.06 and t_haut <= 0.5 + 0.06,
              f'B n={n}: encadrement ({t_bas:.2f}, {t_haut:.2f})')
        bords[n] = (bas + haut) / 2
        print(f'n={n:2d} : δ_bord ≈ {bords[n]:.3f}   (encadrement {bas:.3f} .. {haut:.3f})')

    recul = bords[tailles[0]] - bords[tailles[-1]]
    check(recul > 0.2, f'C: le rivage ne recule pas assez ({recul:.3f})')

    meilleur = None
    for theta_cent in range(20, 501):
        theta = theta_cent / 100
        xs = [n ** (-theta) for n in tailles]
        ys = [bords[n] for n in tailles]
        mx = sum(xs) / len(xs)
        my = sum(ys) / len(ys)
        num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        den = sum((x - mx) ** 2 for x in xs)
        b = num / den
        a = my - b * mx
        err = sum((y - (a + b * x)) ** 2 for x, y in zip(xs, ys))
        if meilleur is None or err < meilleur[0]:
            meilleur = (err, theta, a, b)

    err, theta, a, b = meilleur
    print(f'\najustement δ_bord(n) = {a:.3f} + {b:.3f} · n^(−{theta:.2f})   (erreur {err:.5f})')
    print(f'position asymptotique estimée : δ∞ ≈ {a:.3f}')
    if theta >= 4.99 or theta <= 0.21:
        print('ATTENTION : l’optimum est sur une BORNE du balayage — '
              'l’exposant n’est pas identifié par ces données, seulement minoré.')
    check(b > 0, 'C2: pente ajustée positive (le rivage recule)')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 16:
        failures.append(f'nombre de contrôles {count} au lieu de 16')
    for f in failures[:8]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
