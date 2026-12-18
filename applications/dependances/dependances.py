#!/usr/bin/env python3
"""ratiss-applications : installabilite de dependances comme une couche.

Section de RATISS : les CONTRAINTES LOGICIELLES (npm, pip, apt).
  - points     : les couples (paquet, version)
  - polarites  : installe / non installe
  - couche     : l'univers (une version par paquet) + les dependances
  - bord d'impossibilite : la requete n'est pas installable
  - gel        : les versions FORCEES
  - MUS        : le sous-ensemble MINIMAL de paquets demandes qui se contredit
"""
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from socle import sat, gel, mus_avec, msc_avec, Regle  # noqa: E402


def clauses_univers(u):
    """Contraintes fixes : au plus une version par paquet, et les dependances."""
    cl = []
    for p, vers in u.items():
        vs = sorted(vers)
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                cl.append({((p, vs[i]), False), ((p, vs[j]), False)})
        for v, deps in vers.items():
            for (q, ok) in deps:
                if q not in u:
                    cl.append({((p, v), False)})
                    continue
                lits = {((p, v), False)}
                for w in u[q]:
                    if w in ok:
                        lits.add(((q, w), True))
                cl.append(lits)
    return cl


def requete(u, noms):
    """Une regle par paquet demande : il faut au moins une version."""
    return [Regle(p, f'installer {p}', [{((p, v), True) for v in u[p]}])
            for p in noms if p in u]


def diagnostique(u, noms):
    regles = requete(u, noms)
    fixes = clauses_univers(u)
    cl = fixes + [c for r in regles for c in r.clauses]
    if sat(cl):
        f = gel(cl)
        return True, f, None, None
    return False, None, mus_avec(regles, fixes), msc_avec(regles, fixes)


def univers_demo():
    return {
        'app': {'1.0': [('lib', {'1.0', '2.0'})]},
        'lib': {'1.0': [], '2.0': [('core', {'2.0'})]},
        'core': {'1.0': [], '2.0': []},
        'outil': {'1.0': [('lib', {'1.0'})]},
        'moderne': {'1.0': [('lib', {'2.0'})]},
    }


def main():
    u = univers_demo()
    print('=== installabilite de dependances ===\n')
    print('univers :')
    for p, vers in u.items():
        for v, deps in vers.items():
            d = ', '.join(f'{q} in {sorted(ok)}' for q, ok in deps) or '—'
            print(f'  {p} {v}  ->  {d}')
    for nom, noms in [('app seul', ['app']),
                      ('app + outil', ['app', 'outil']),
                      ('outil + moderne  (conflit)', ['outil', 'moderne'])]:
        print(f'\n--- requete : {nom} ({", ".join(noms)}) ---')
        ok, f, m, c = diagnostique(u, noms)
        print(f'installable : {"OUI" if ok else "NON"}')
        if ok:
            forces = {k: v for k, v in f.items() if v}
            if forces:
                print('gel (versions forcees) :')
                for (p, v) in sorted(forces):
                    print(f'  {p} {v}')
        else:
            print(f'MUS ({len(m)}) : ' + ', '.join(r.texte for r in m))
            print(f'MSC ({len(c)}) : ' + ', '.join(r.texte for r in c))


if __name__ == '__main__':
    main()
