#!/usr/bin/env python3
"""Cycle 35 : le bord de satisfiabilité jusqu'à n = 40, avec un DPLL à plafond."""
import random
import sys

count = 0
failures = []
indecis = [0, 0]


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


def decide(cl, n, plafond=20000):
    """True / False / None (indécis sous le plafond)."""
    noeuds = [0]

    def rec(cl):
        noeuds[0] += 1
        if noeuds[0] > plafond:
            raise RuntimeError('plafond')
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

    try:
        return rec(cl)
    except RuntimeError:
        return None


def taux(n, delta, rnd, echantillons=40):
    m = int(round(delta * n))
    sats = dec = 0
    for _ in range(echantillons):
        cl = instance(n, m, rnd)
        r = decide(cl, n)
        if r is None:
            indecis[0] += 1
        else:
            dec += 1
            sats += r
    indecis[1] += echantillons
    return (sats / dec) if dec else 0.5


def main():
    rnd = random.Random(20261216)
    tailles = [12, 16, 20, 24, 28, 32, 40]
    bords = {}
    for n in tailles:
        tauxs = [taux(n, d, rnd, 40) for d in (3.8, 4.1, 4.4, 4.7, 5.0, 5.2)]
        check(all(tauxs[i] >= tauxs[i + 1] - 2 / 40 for i in range(len(tauxs) - 1)),
              f'A n={n}: taux non monotone {[round(t,2) for t in tauxs]}')
        bas, haut = 3.8, 5.2
        for _ in range(5):
            milieu = (bas + haut) / 2
            if taux(n, milieu, rnd, 40) >= 0.5:
                bas = milieu
            else:
                haut = milieu
        bords[n] = (bas + haut) / 2
        print(f'n={n:2d} : δ_bord ≈ {bords[n]:.3f}')

    for n in tailles:
        part = indecis[0] / max(1, indecis[1])
        check(part < 0.10, f'B: indécis {part:.1%}')
    print(f'\npart de couches non décidées : {indecis[0] / max(1, indecis[1]):.1%}')

    recul = bords[tailles[0]] - bords[tailles[-1]]
    check(recul > 0.2, f'C: recul {recul:.3f}')
    print(f'recul du bord entre n={tailles[0]} et n={tailles[-1]} : {recul:.3f}')

    meilleur = None
    for tc in range(10, 301):
        theta = tc / 100
        xs = [n ** (-theta) for n in tailles]
        ys = [bords[n] for n in tailles]
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        den = sum((x - mx) ** 2 for x in xs)
        b = num / den
        a = my - b * mx
        err = sum((y - (a + b * x)) ** 2 for x, y in zip(xs, ys))
        if meilleur is None or err < meilleur[0]:
            meilleur = (err, theta, a, b)
    err, theta, a, b = meilleur
    print(f'\najustement : δ_bord(n) = {a:.3f} + {b:.3f} · n^(−{theta:.2f})   (erreur {err:.5f})')
    if theta >= 2.99 or theta <= 0.11:
        print("ATTENTION : optimum sur une BORNE — exposant non identifié.")
    else:
        print(f'exposant identifié : θ ≈ {theta:.2f}')

    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 15:
        failures.append(f'nombre de contrôles {count} au lieu de 15')
    for f in failures[:8]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
