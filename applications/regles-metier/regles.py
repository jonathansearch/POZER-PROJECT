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


def si(premisse, conclusion, ident, texte=None, poids=1):
    cl = [(p, False) for p in premisse] + [(conclusion, True)]
    return Regle(ident, texte or f'si {premisse} alors {conclusion}', [set(cl)], poids)


def exclut(a, b, ident, texte=None, poids=1):
    return Regle(ident, texte or f'interdit ({a} et {b})', [{(a, False), (b, False)}], poids)


def au_moins_un(vs, ident, texte=None, poids=1):
    return Regle(ident, texte or f'au moins un de {vs}', [{(v, True) for v in vs}], poids)


def fait(v, ident, valeur=True, texte=None, poids=1):
    return Regle(ident, texte or f'fait {"" if valeur else "non "}{v}', [{(v, valeur)}], poids)


def tous_les_mus(regles, taille_max=8, limite=50):
    """Enumere TOUS les ensembles minimaux contradictoires (bases petites)."""
    from itertools import combinations
    trouves = []
    for k in range(1, min(taille_max, len(regles)) + 1):
        for comb in combinations(regles, k):
            if any(set(m) <= set(comb) for m in trouves):
                continue
            if not sat([c for r in comb for c in r.clauses]):
                trouves.append(list(comb))
                if len(trouves) >= limite:
                    return trouves
    return trouves


def msc_pondere(regles, mus_liste):
    """Le retrait de POIDS MINIMAL qui casse toutes les contradictions (frappe exacte)."""
    from itertools import combinations
    if not mus_liste:
        return []
    ids = list(regles)
    for k in range(1, len(ids) + 1):
        meilleur = None
        for comb in combinations(ids, k):
            ens = set(comb)
            if all(any(r in ens for r in m) for m in mus_liste):
                poids = sum(r.poids for r in comb)
                if meilleur is None or poids < meilleur[0]:
                    meilleur = (poids, list(comb))
        if meilleur:
            return meilleur[1]
    return []


def rapport_audit(regles):
    """Rapport lisible par un auditeur, pas par un programmeur."""
    clauses = [c for r in regles for c in r.clauses]
    lignes = []
    lignes.append('RAPPORT DE COHERENCE DE LA BASE DE REGLES')
    lignes.append('=' * 42)
    lignes.append(f'{len(regles)} regles, {len(variables(clauses))} faits.')
    if sat(clauses):
        forces = gel(clauses)
        lignes.append('')
        lignes.append('VERDICT : la base est COHERENTE.')
        if forces:
            lignes.append('')
            lignes.append(f'Faits forces ({len(forces)}) :')
            for v, val in sorted(forces.items()):
                lignes.append(f'  - {v} = {"vrai" if val else "faux"}')
        return '\n'.join(lignes)
    lignes.append('')
    lignes.append('VERDICT : la base est CONTRADICTOIRE.')
    mus_liste = tous_les_mus(regles)
    lignes.append('')
    lignes.append(f'Contradictions minimales trouvees : {len(mus_liste)}')
    for i, m in enumerate(mus_liste, 1):
        lignes.append(f'  [{i}] ({len(m)} regles)')
        for r in m:
            lignes.append(f'      {r}')
    correction = msc_pondere(regles, mus_liste)
    total = sum(r.poids for r in correction)
    lignes.append('')
    lignes.append(f'CORRECTION DE POIDS MINIMAL (cout total {total}) :')
    for r in correction:
        lignes.append(f'  - retirer {r}')
    return '\n'.join(lignes)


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
