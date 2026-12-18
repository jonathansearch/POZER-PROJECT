#!/usr/bin/env python3
"""Rotations algorithmiques et multiplication — la philosophie du retournement.

ON PART DE RIEN DE COMPLIQUE
----------------------------
Deux nombres. On les multiplie. On regarde ce que la multiplication FAIT,
puis on la refait avec les objets de la langue : rotation, axes, centre 𝟙.

LA ROTATION
-----------
Multiplier 47 par 83, c'est remplir une table :

        8   3
    4  32  12
    7  56  21

Puis on la fait TOURNER de 45 degres : les anti-diagonales deviennent les AXES.

    axe 0 : 21
    axe 1 : 56 + 12 = 68
    axe 2 : 32

Les axes portent exactement le produit : sum(axe_k * 10^k) = 47 * 83.
LA VALEUR EST CONSERVEE. C'est le transfert de la langue.

LE CENTRE 𝟙
-----------
Chaque axe peut depasser 9. Ce qui depasse ne peut pas rester dans l'axe :
c'est la RETENUE, et elle part sur l'axe suivant.

    axe 0 : 21        -> chiffre 1, retenue 2   -> 𝟙
    axe 1 : 68 + 2    -> chiffre 0, retenue 7   -> 𝟙
    axe 2 : 32 + 7    -> chiffre 9, retenue 3   -> 𝟙
    axe 3 : 0 + 3     -> chiffre 3

    resultat : 3 9 0 1   = 3901

>>> Le centre 𝟙, c'est LA RETENUE. C'est le reste de la division par 10.
>>> Il ne se distribue pas dans l'axe : il change d'axe. C'est exactement
>>> « le reste, qui ne se distribue pas » de la vision de Jonathan.

LE RETOURNEMENT
---------------
La rotation va dans un sens en temps polynomial. Dans l'autre sens, elle est
bloquee — et on va voir OU exactement : au centre 𝟙.
"""
import os
import random
import sys
import time

_RACINE = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(_RACINE, 'langue')):
    _RACINE = os.path.dirname(_RACINE)
sys.path.insert(0, _RACINE)

from langue.moteur import Centre   # noqa: E402


def chiffres(n):
    """Les chiffres, poids faible en premier."""
    return [int(c) for c in reversed(str(n))]


def en_nombre(cs):
    v = 0
    for c in reversed(cs):
        v = v * 10 + c
    return v


def scolaire(a, b):
    """La multiplication de l'ecole. Rend (chiffres, multiplications, additions)."""
    n, m = len(a), len(b)
    res = [0] * (n + m)
    mul = add = 0
    for i in range(n):
        retenue = 0
        for j in range(m):
            mul += 1
            s = res[i + j] + a[i] * b[j] + retenue
            res[i + j] = s % 10
            retenue = s // 10
            add += 1
        res[i + m] += retenue
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res, mul, add


def rotation(a, b):
    """La multiplication par ROTATION. Rend (chiffres, axes, table, centre, mul, add)."""
    n, m = len(a), len(b)

    # 1. la table des produits : les hyper-triangles
    table = [[a[i] * b[j] for j in range(m)] for i in range(n)]
    mul = n * m

    # 2. LA ROTATION : les anti-diagonales deviennent les axes
    axes = [0] * (n + m)
    for i in range(n):
        for j in range(m):
            axes[i + j] += table[i][j]
    add = n * m - (n + m - 1)          # chaque axe somme ses elements

    # la valeur est conservee : les axes portent le produit
    valeur_axes = sum(axes[k] * 10 ** k for k in range(n + m))
    assert valeur_axes == en_nombre(a) * en_nombre(b), 'la rotation doit conserver la valeur'

    # 3. le centre 𝟙 : la retenue, le reste de la division par 10
    centre = Centre()
    out = []
    retenue = 0
    for k in range(n + m):
        s = axes[k] + retenue
        out.append(s % 10)
        retenue = s // 10
        if retenue:
            centre.recoit(retenue, f'axe {k}')
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out, axes, table, centre, mul, add


def karatsuba(x, y):
    """Karatsuba, pour comparer. Rend (valeur, multiplications)."""
    if x < 10 or y < 10:
        return x * y, 1
    n = max(len(str(x)), len(str(y)))
    h = n // 2
    p = 10 ** h
    x1, x0 = divmod(x, p)
    y1, y0 = divmod(y, p)
    z2, m2 = karatsuba(x1, y1)
    z0, m0 = karatsuba(x0, y0)
    z1, m1 = karatsuba(x1 + x0, y1 + y0)
    return z2 * p * p + (z1 - z2 - z0) * p + z0, m2 + m0 + m1


def tirage(taille, rnd):
    if taille == 1:
        return rnd.randint(1, 9)
    return rnd.randint(10 ** (taille - 1), 10 ** taille - 1)


def partie_1():
    print()
    print('1. TROIS MULTIPLICATIONS, LE MEME RESULTAT')
    print('=' * 76)
    print()
    print(f"  {'taille':>7s} {'scolaire':>10s} {'karatsuba':>10s} {'rotation':>10s} "
          f"{'rotation (s)':>13s} {'identiques':>11s}")
    print('  ' + '-' * 74)
    rnd = random.Random(2026)
    tailles = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512]
    ok = True
    for t in tailles:
        a, b = tirage(t, rnd), tirage(t, rnd)
        ca, cb = chiffres(a), chiffres(b)
        r_s, m_s, _ = scolaire(ca, cb)
        r_k, m_k = karatsuba(a, b)
        t0 = time.time()
        r_r, _, _, _, m_r, _ = rotation(ca, cb)
        dt = time.time() - t0
        v_s, v_k, v_r = en_nombre(r_s), r_k, en_nombre(r_r)
        meme = (v_s == a * b and v_k == a * b and v_r == a * b)
        ok = ok and meme
        print(f"  {t:7d} {m_s:10d} {m_k:10d} {m_r:10d} {dt:13.3f} "
              f"{'oui' if meme else 'NON':>11s}")
    print('  ' + '-' * 74)
    print(f"  les trois methodes donnent le meme produit : {'OUI' if ok else 'NON'}")
    print()
    print("  A lire : la rotation ne fait pas MOINS de multiplications que l'ecole.")
    print("  Elle fait les MEMES, mais rangees autrement : par axe, et non par ligne.")
    print("  Le gain n'est pas dans le compte, il est dans la STRUCTURE :")
    print("  les axes sont independants, donc calculables en parallele.")
    print()


def partie_2(a=47, b=83):
    print('2. LA ROTATION, EN DETAIL — %d x %d' % (a, b))
    print('=' * 76)
    print()
    ca, cb = chiffres(a), chiffres(b)
    out, axes, table, centre, _, _ = rotation(ca, cb)

    print('  la table des produits (les hyper-triangles), poids faible en premier :')
    print('        ' + '  '.join(f'b{j}={cb[j]}' for j in range(len(cb))))
    for i in range(len(ca)):
        print(f'    a{i}={ca[i]}  ' + '  '.join(f'{table[i][j]:3d}' for j in range(len(cb))))
    print()

    print('  LA ROTATION : les anti-diagonales deviennent les axes')
    for k in range(len(axes)):
        termes = [table[i][k - i] for i in range(len(ca)) if 0 <= k - i < len(cb)]
        print(f"    axe {k} : {' + '.join(map(str, termes)) if termes else '0'}"
              f" = {axes[k]}")
    print(f"  valeur portee par les axes : {sum(axes[k] * 10 ** k for k in range(len(axes)))}"
          f"  =  {a} x {b}  -> CONSERVEE")
    print()

    print('  LE CENTRE 𝟙 : la retenue, le reste de la division par 10')
    retenue = 0
    for k in range(len(axes)):
        s = axes[k] + retenue
        print(f"    axe {k} : {axes[k]:3d} + {retenue} = {s:3d}  -> chiffre {s % 10}, "
              f"retenue {s // 10} {'-> 𝟙' if s // 10 else ''}")
        retenue = s // 10
    print(f"  {centre}")
    print(f"  resultat : {en_nombre(out)}")
    print()
    print('  >>> Le centre 𝟙 EST la retenue. Il ne se distribue pas dans son axe :')
    print('      il change d\'axe. C\'est « le reste, qui ne se distribue pas ».')
    print('      Sa question ouverte trouve ici une reponse concrete : 𝟙 intervient')
    print('      dans le calcul, et sans lui les axes ne donnent aucun chiffre.')
    print()


def partie_3(a=47, b=83):
    print('3. LE RETOURNEMENT — et ou la barriere est exactement')
    print('=' * 76)
    print()
    ca, cb = chiffres(a), chiffres(b)
    out, axes, table, centre, _, _ = rotation(ca, cb)
    p = en_nombre(out)
    print(f'  on connait le produit : {p}')
    print(f'  on veut retrouver les axes : {axes}')
    print()
    print("  Le dernier chiffre du produit est l'axe 0 modulo 10 :")
    print(f"    axe 0 mod 10 = {p % 10}")
    print(f"    donc axe 0 peut valoir : "
          f"{', '.join(str(p % 10 + 10 * k) for k in range(5))}, ...")
    print("    -> DEJA ambigu. La retenue a mange l'information.")
    print()
    print("  Et meme si l'on connaissait les axes, il faudrait retrouver la table :")
    print(f"    axes = {axes}")
    print("    or plusieurs tables donnent ces memes axes (les produits se melangent")
    print("    dans la somme). Deux effacements successifs :")
    print()
    print('        table  --(somme par axe)-->  axes  --(retenue)-->  chiffres')
    print('          ^                            ^                      ^')
    print('          |                            |                      |')
    print('       on perd les                on perd le              ce qu on a')
    print('       produits                   debordement')
    print()
    print('  >>> LA ROTATION est polynomiale. LE RETOURNEMENT ne l\'est pas, parce que')
    print('      le centre 𝟙 efface l\'information a chaque axe. Ce n\'est pas un detail')
    print('      de calcul : c\'est la structure meme de l\'operation.')
    print()


def main():
    print()
    print('ROTATIONS ALGORITHMIQUES ET MULTIPLICATION')
    print('la philosophie du retournement, sur des cas concrets')
    partie_1()
    partie_2()
    partie_3()
    print('=' * 76)
    print('  Ce qui est CALCULE ici : la rotation exacte, sa conservation de valeur,')
    print('  le centre 𝟙 = la retenue, et l\'ambiguite du retournement.')
    print('  Ce qui n\'est PAS prouve : qu\'un retournement rapide existe ou non.')
    print('  On ne l\'a pas montre, et on ne le pretend pas.')
    print()


if __name__ == '__main__':
    main()
