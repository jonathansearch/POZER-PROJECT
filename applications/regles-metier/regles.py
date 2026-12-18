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


def _simplifie(clauses, lit):
    """Applique le litteral `lit`=(nom, valeur). Rend None si contradiction."""
    out = []
    for c in clauses:
        if lit in c:
            continue
        oppose = (lit[0], not lit[1])
        if oppose in c:
            nc = c - {oppose}
            if not nc:
                return None
            out.append(nc)
        else:
            out.append(c)
    return out


def sat(clauses):
    """DPLL : la base est-elle satisfiable ?"""
    clauses = [set(c) for c in clauses]

    def rec(cl):
        while True:
            unite = None
            for c in cl:
                if len(c) == 1:
                    unite = next(iter(c))
                    break
            if unite is None:
                break
            cl = _simplifie(cl, unite)
            if cl is None:
                return False
        if not cl:
            return True
        c = min(cl, key=len)
        nom = next(iter(c))[0]
        for val in (True, False):
            cl2 = _simplifie(cl, (nom, val))
            if cl2 is not None and rec(cl2):
                return True
        return False

    return rec(clauses)


def variables(clauses):
    return sorted({l[0] for c in clauses for l in c})


def gel(clauses):
    """Les faits forces : vraie dans tous les modeles, ou faux dans tous."""
    vs = variables(clauses)
    forces = {}
    for v in vs:
        peut_vrai = sat(clauses + [{(v, True)}])
        peut_faux = sat(clauses + [{(v, False)}])
        if peut_vrai and not peut_faux:
            forces[v] = True
        elif peut_faux and not peut_vrai:
            forces[v] = False
    return forces


def mus(regles):
    """Ensemble MINIMAL de regles deja contradictoire (algorithme par suppression)."""
    clauses = [c for r in regles for c in r.clauses]
    if sat(clauses):
        return None
    courant = list(regles)
    i = 0
    while i < len(courant):
        essai = courant[:i] + courant[i + 1:]
        if not sat([c for r in essai for c in r.clauses]):
            courant = essai
        else:
            i += 1
    return courant


def mss(regles):
    """Plus grand ensemble satisfiable (glouton) : son complement est une correction."""
    gardees = []
    for r in regles:
        essai = gardees + [r]
        if sat([c for x in essai for c in x.clauses]):
            gardees = essai
    return gardees


def msc(regles):
    """Ensemble MINIMAL de regles a retirer pour rendre la base coherente."""
    gardees = mss(regles)
    return [r for r in regles if r not in gardees]


class Regle:
    def __init__(self, ident, texte, clauses):
        self.ident = ident
        self.texte = texte
        self.clauses = clauses

    def __repr__(self):
        return f'R{self.ident}: {self.texte}'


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
