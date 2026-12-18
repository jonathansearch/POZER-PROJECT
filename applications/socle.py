#!/usr/bin/env python3
"""Socle logique commun aux applications RATISS.

Un objet `Regle` porte un identifiant, un texte et des `clauses` (CNF).
Un litteral est un couple (nom_de_fait, valeur_bool).
"""


def _simplifie(clauses, lit):
    """Applique le litteral `lit`. Rend None si contradiction."""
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
    """DPLL avec propagation unitaire."""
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
    """Faits forces dans tous les modeles : {fait: True/False}."""
    forces = {}
    for v in variables(clauses):
        peut_vrai = sat(clauses + [{(v, True)}])
        peut_faux = sat(clauses + [{(v, False)}])
        if peut_vrai and not peut_faux:
            forces[v] = True
        elif peut_faux and not peut_vrai:
            forces[v] = False
    return forces


def _clauses(objets):
    return [c for o in objets for c in o.clauses]


def mus(objets):
    """Ensemble minimal d'objets deja contradictoire (suppression gloutonne)."""
    if sat(_clauses(objets)):
        return None
    courant = list(objets)
    i = 0
    while i < len(courant):
        essai = courant[:i] + courant[i + 1:]
        if not sat(_clauses(essai)):
            courant = essai
        else:
            i += 1
    return courant


def mss(objets):
    """Plus grand ensemble satisfiable (glouton)."""
    gardees = []
    for o in objets:
        essai = gardees + [o]
        if sat(_clauses(essai)):
            gardees = essai
    return gardees


def msc(objets):
    """Ensemble minimal d'objets a retirer pour rendre coherent."""
    gardees = mss(objets)
    return [o for o in objets if o not in gardees]


def mus_avec(objets, fixes):
    """MUS d'un sous-ensemble d'objets, les `fixes` etant TOUJOURS presents."""
    def ok(objs):
        return sat(list(fixes) + _clauses(objs))

    if ok(objets):
        return None
    courant = list(objets)
    i = 0
    while i < len(courant):
        essai = courant[:i] + courant[i + 1:]
        if not ok(essai):
            courant = essai
        else:
            i += 1
    return courant


def msc_avec(objets, fixes):
    """Ensemble minimal d'objets a retirer, les `fixes` restant presents."""
    def ok(objs):
        return sat(list(fixes) + _clauses(objs))

    gardees = []
    for o in objets:
        if ok(gardees + [o]):
            gardees = gardees + [o]
    return [o for o in objets if o not in gardees]


class Regle:
    def __init__(self, ident, texte, clauses, poids=1):
        self.ident = ident
        self.texte = texte
        self.clauses = clauses
        self.poids = poids

    def __repr__(self):
        return f'R{self.ident}: {self.texte} (poids {self.poids})'
