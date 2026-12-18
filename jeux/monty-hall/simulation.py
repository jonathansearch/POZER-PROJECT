#!/usr/bin/env python3
"""Monty Hall : les deux règles, cote a cote.

    python3 simulation.py 100000

Trois portes. Une voiture, deux chevres. Le joueur choisit A.
L'animateur ouvre une porte, puis propose de changer.

Regle 1 : l'animateur SAIT ou est la voiture.
Regle 2 : l'animateur ouvre AU HASARD (il peut reveler la voiture).

La seule difference entre les deux : ce que l'animateur sait.
"""
import random
import sys

PORTES = [0, 1, 2]


def presentateur_sait(graine):
    """L'animateur connait la bonne porte : il ouvre toujours une chevre.

    Rend True si CHANGER fait gagner.
    """
    rnd = random.Random(graine)
    voiture = rnd.choice(PORTES)
    choix = rnd.choice(PORTES)

    # il ne peut ouvrir ni la porte du joueur, ni celle de la voiture
    chevres = [p for p in PORTES if p != choix and p != voiture]
    ouverte = rnd.choice(chevres)

    # il ne reste qu'une seule porte ou changer
    autre = [p for p in PORTES if p != choix and p != ouverte][0]
    return autre == voiture


def presentateur_au_hasard(graine):
    """L'animateur ne sait rien : il ouvre une porte au hasard.

    Rend True si CHANGER fait gagner, None si la partie est annulee
    (il a revele la voiture : il n'y a plus de jeu).
    """
    rnd = random.Random(graine)
    voiture = rnd.choice(PORTES)
    choix = rnd.choice(PORTES)

    fermees = [p for p in PORTES if p != choix]
    ouverte = rnd.choice(fermees)

    if ouverte == voiture:
        return None  # partie annulee

    autre = [p for p in PORTES if p != choix and p != ouverte][0]
    return autre == voiture


def simuler(n):
    """Joue n parties selon chaque regle et affiche le bilan."""
    gagne_sait = sum(presentateur_sait(k) for k in range(n))
    resultats = [presentateur_au_hasard(k) for k in range(n)]
    retenues = [r for r in resultats if r is not None]
    gagne_hasard = sum(retenues)

    print()
    print("MONTY HALL - %d parties" % n)
    print("=" * 52)
    print()
    print("REGLE 1 : l'animateur SAIT ou est la voiture")
    print("  parties jouees   : %d" % n)
    garder = n - gagne_sait
    print("  garder sa porte  : %5.1f %%  (%d fois)" % (100 * garder / n, garder))
    print("  changer de porte : %5.1f %%  (%d fois)" % (100 * gagne_sait / n, gagne_sait))
    print()
    print("REGLE 2 : l'animateur OUVRE AU HASARD")
    print("  parties tentees  : %d" % n)
    gardees = len(retenues)
    print("  parties retenues : %d" % gardees)
    print("  (les autres : il a revele la voiture)")
    print("  garder sa porte  : %5.1f %%" % (100 * (gardees - gagne_hasard) / gardees))
    print("  changer de porte : %5.1f %%" % (100 * gagne_hasard / gardees))
    print()
    print("-" * 52)
    print("  changer gagne : %5.1f %%  quand il SAIT" % (100 * gagne_sait / n))
    print("  changer gagne : %5.1f %%  quand il OUVRE AU HASARD"
          % (100 * gagne_hasard / gardees))
    print("-" * 52)
    print()


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
    simuler(n)
