#!/usr/bin/env python3
"""MONTY HALL avec les objets de RATISS.

Le triangle T a trois poles : les trois portes. Chaque pole porte une MASSE,
et la masse totale vaut 1 — elle se conserve, comme dans un transfert.

La question du jeu : quand l'animateur ouvre une porte, OU VA sa masse ?
  - s'il SAIT ou est la voiture, sa masse part ENTIERE vers l'autre porte fermee
        -> c'est un TRANSFERT        -> (1/3, 2/3, 0)  -> changer gagne 2 fois sur 3
  - s'il NE SAIT PAS et tombe par hasard sur une chevre, sa masse se PARTAGE
        -> c'est une DEMI-ROTATION   -> (1/2, 1/2, 0)  -> changer gagne 1 fois sur 2

La somme vaut 1 dans les deux cas. Ce qui change, c'est la DIRECTION du mouvement.
"""
import random
import sys

PORTES = ['A', 'B', 'C']


def affiche_portes(masses, revelee=None, choix=None):
    haut = '   '
    milieu = '   '
    bas = '   '
    for p in PORTES:
        etiq = p
        if revelee == p:
            etiq = 'C '   # chevre
        elif choix == p:
            etiq = '[' + p + ']'
        haut += '┌─────┐ '
        milieu += f'│ {etiq:^3s} │ '
        bas += '└─────┘ '
    return '\n'.join([haut, milieu, bas])


def modele_transfert():
    """L'animateur SAIT : la masse de la porte ouverte part entiere vers l'autre."""
    return {
        'depart': (1/3, 1/3, 1/3),
        'apres': (1/3, 2/3, 0.0),
        'nom': 'TRANSFERT (l\'animateur sait)',
        'changer': 2/3,
        'garder': 1/3,
    }


def modele_demi_rotation():
    """L'animateur NE SAIT PAS : la masse se partage en deux moities egales."""
    return {
        'depart': (1/3, 1/3, 1/3),
        'apres': (1/2, 1/2, 0.0),
        'nom': 'DEMI-ROTATION (l\'animateur ne sait pas)',
        'changer': 1/2,
        'garder': 1/2,
    }


def simulation(n, hote_sait=True, graine=20261216):
    """n parties. On joue les DEUX strategies sur les MEMES parties (appariement)."""
    rnd = random.Random(graine)
    gain_garder = 0
    gain_changer = 0
    jouees = 0
    for _ in range(n):
        voiture = rnd.randrange(3)
        choix = rnd.randrange(3)
        fermees = [p for p in range(3) if p != choix]
        if hote_sait:
            chevres = [p for p in fermees if p != voiture]
        else:
            chevres = fermees
        ouverte = rnd.choice(chevres)
        if not hote_sait and ouverte == voiture:
            continue          # l'animateur a revele la voiture : partie annulee
        jouees += 1
        if choix == voiture:
            gain_garder += 1
        autre = [p for p in range(3) if p != choix and p != ouverte][0]
        if autre == voiture:
            gain_changer += 1
    return gain_garder / jouees, gain_changer / jouees, jouees


def montre_modele(m):
    print(f'  {m["nom"]}')
    d = m['depart']
    a = m['apres']
    print(f'    départ      : ({d[0]:.3f}, {d[1]:.3f}, {d[2]:.3f})   somme = {sum(d):.3f}')
    print(f'    après       : ({a[0]:.3f}, {a[1]:.3f}, {a[2]:.3f})   somme = {sum(a):.3f}')
    print(f'    garder gagne {m["garder"]:.3f}   |   changer gagne {m["changer"]:.3f}')
    print()


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
    print('=' * 62)
    print('  MONTY HALL — la masse de probabilité et où elle va')
    print('=' * 62)
    print()
    print('Trois portes. Une voiture, deux chèvres. Vous choisissez A.')
    print()
    print(affiche_portes(None, choix='A'))
    print()
    print('  Masse de départ : chaque porte vaut 1/3. Total = 1.')
    print()
    print('-' * 62)
    print('  L\'ANIMATEUR OUVRE C. IL Y A UNE CHÈVRE DERRIÈRE.')
    print('-' * 62)
    print()
    print(affiche_portes(None, revelee='C', choix='A'))
    print()
    print('  La masse de C ne disparaît pas : elle se conserve. Où va-t-elle ?')
    print()
    montre_modele(modele_transfert())
    montre_modele(modele_demi_rotation())
    print('  => MÊME départ, MÊME somme (1), et deux réponses différentes.')
    print('     La différence n\'est pas le calcul : c\'est la CONTRAINTE.')
    print()
    print('-' * 62)
    print(f'  SIMULATION — {n} parties')
    print('-' * 62)
    print()
    for nom, sait in [('animateur qui SAIT', True), ('animateur qui NE SAIT PAS', False)]:
        g, c, jouees = simulation(n, sait)
        print(f'  {nom} ({jouees} parties retenues)')
        print(f'     garder  : {100*g:5.1f} %')
        print(f'     changer : {100*c:5.1f} %')
        print()
    print('  Rappel : la simulation ILLUSTRE le résultat.')
    print('  Elle ne remplace pas la démonstration, qui tient dans une phrase :')
    print('  « la masse de la porte ouverte se conserve, et sa direction')
    print('    dépend de ce que l\'animateur savait ».')


if __name__ == '__main__':
    main()
