#!/usr/bin/env python3
"""ratiss-applications : base de regles metier comme une couche.

Section de RATISS : les CONTRAINTES D'ENTREPRISE (IAM, conformite, tarification).
  - points     : les faits (admin, write, read, ...)
  - polarites  : vrai / faux
  - couche     : les regles
  - bord d'impossibilite : la base est contradictoire
  - gel        : les faits forces dans TOUS les modeles
  - MUS        : l'ensemble MINIMAL de regles deja contradictoire
  - MSC        : l'ensemble MINIMAL de regles a retirer pour rendre la base coherente
"""


import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from socle import sat, gel, mus, msc, variables, Regle  # noqa: E402


def si(premisse, conclusion, ident, texte=None):
    cl = [(p, False) for p in premisse] + [(conclusion, True)]
    return Regle(ident, texte or f'si {premisse} alors {conclusion}', [set(cl)])


def exclut(a, b, ident, texte=None):
    return Regle(ident, texte or f'interdit ({a} et {b})', [{(a, False), (b, False)}])


def au_moins_un(vs, ident, texte=None):
    return Regle(ident, texte or f'au moins un de {vs}', [{(v, True) for v in vs}])


def fait(v, ident, valeur=True, texte=None):
    return Regle(ident, texte or f'fait {"" if valeur else "non "}{v}', [{(v, valeur)}])


def rapport(regles):
    clauses = [c for r in regles for c in r.clauses]
    ok = sat(clauses)
    print(f'regles : {len(regles)} | faits : {len(variables(clauses))}')
    print(f'base satisfiable : {"OUI" if ok else "NON  <-- contradiction"}')
    if ok:
        forces = gel(clauses)
        if forces:
            print('gel (faits forces) :')
            for v, val in sorted(forces.items()):
                print(f'  {v} = {val}')
        else:
            print('gel : aucun fait force')
        return
    m = mus(regles)
    print(f'\nMUS — ensemble minimal deja contradictoire ({len(m)} regles) :')
    for r in m:
        print(f'  {r}')
    c = msc(regles)
    print(f'\nMSC — retirer ces {len(c)} regle(s) pour rendre la base coherente :')
    for r in c:
        print(f'  {r}')


def main():
    print('=== base de regles IAM ===\n')
    regles = [
        si(['admin'], 'write', 1, 'un admin peut ecrire'),
        si(['admin'], 'read', 2, 'un admin peut lire'),
        si(['contractor'], 'non_write', 3, 'un prestataire ne peut pas ecrire'),
        exclut('write', 'non_write', 4, 'on ne peut pas ecrire et ne pas ecrire'),
        fait('admin', 5, texte='Alice est admin'),
        fait('contractor', 6, texte='Alice est prestataire'),
    ]
    for r in regles:
        print(f'  {r}')
    print()
    rapport(regles)


if __name__ == '__main__':
    main()
