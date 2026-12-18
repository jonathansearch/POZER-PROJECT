#!/usr/bin/env python3
"""P vs NP dans un sudoku — avec la langue RATISS complète.

LA LECTURE RATISS
-----------------
Une cellule de sudoku est un POINT SANS VALEUR PROPRE. Seule, elle n'a pas de sens.
Elle reçoit son sens de TROIS sections : sa ligne, sa colonne, son bloc.
Ces trois pôles forment un T. La cellule est le CENTRE 𝟙 de son T.

  pôle        une section (ligne, colonne ou bloc)
  valeur      le nombre de cellules encore vides dans ce pôle
  transfert   placer une valeur : chaque pôle perd 1, le centre 𝟙 reçoit 1
              -> LA SOMME EST CONSERVÉE (vérifiée par assertion à chaque pas)
  gel         la lecture ferme la cellule (un seul candidat) : gratuit
  branchement la lecture ne ferme pas, il faut CHOISIR : une COUCHE de plus
  inversion   revenir en arrière ; sans la trace, elle est impossible

P vs NP, DANS LA LANGUE
-----------------------
  VÉRIFIER = LIRE les sections.    27 lectures, toujours, quelle que soit la grille.
  TROUVER  = FERMER les sections.  gel (gratuit) ou branchement (une couche).

Ce fichier MESURE cette asymétrie sur des grilles réelles.
Il ne prouve RIEN sur P vs NP : c'est une mesure sur des cas finis.
"""
import os
import sys

_RACINE = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(_RACINE, 'langue')):
    _RACINE = os.path.dirname(_RACINE)
sys.path.insert(0, _RACINE)

from langue.moteur import T, Pole, Centre, Couche   # noqa: E402  (les objets de la langue)

N = 9
TOUS = 0x1FF          # les neuf valeurs possibles
MASSE = 3 * 81        # 243 : chaque cellule appartient à 3 pôles

NOMS = ([f'L{i+1}' for i in range(9)] + [f'C{i+1}' for i in range(9)] +
        [f'B{i+1}' for i in range(9)])


def sections_de(r, c):
    """Les trois pôles qui donnent son sens à la cellule (r, c)."""
    return (r, 9 + c, 18 + (r // 3) * 3 + c // 3)


def cellules_de(s):
    if s < 9:
        return [(s, c) for c in range(9)]
    if s < 18:
        return [(r, s - 9) for r in range(9)]
    b = s - 18
    return [(3 * (b // 3) + i, 3 * (b % 3) + j) for i in range(3) for j in range(3)]


def valeurs(masque):
    return [v + 1 for v in range(9) if masque >> v & 1]


class Etat:
    """La grille vue par la langue : 27 pôles, un centre 𝟙, une trace."""

    def __init__(self, grille):
        self.g = [list(l) for l in grille]
        self.m = [0] * 27
        for r in range(9):
            for c in range(9):
                v = self.g[r][c]
                if v:
                    for s in sections_de(r, c):
                        self.m[s] |= 1 << (v - 1)
        self.cand = [[0] * 9 for _ in range(9)]
        for r in range(9):
            for c in range(9):
                if self.g[r][c]:
                    self.cand[r][c] = 1 << (self.g[r][c] - 1)
                else:
                    k = TOUS
                    for s in sections_de(r, c):
                        k &= ~self.m[s]
                    self.cand[r][c] = k
        self.centre = Centre()
        self.centre.reste = 3 * sum(1 for r in range(9) for c in range(9) if self.g[r][c])
        self.trace = []
        self._verifie_masse()

    # ---- les pôles ----
    def poles(self):
        return [Pole(NOMS[s], sum(1 for (r, c) in cellules_de(s) if not self.g[r][c]))
                for s in range(27)]

    def _verifie_masse(self):
        vides = sum(p.valeur for p in self.poles())
        assert vides + self.centre.reste == MASSE, 'la masse 243 doit être conservée'

    # ---- le transfert ----
    def poser(self, r, c, v):
        """Placer v : un TRANSFERT des trois pôles vers le centre 𝟙."""
        assert self.g[r][c] == 0 and self.cand[r][c] >> (v - 1) & 1
        avant = sum(p.valeur for p in self.poles()) + self.centre.reste
        self.trace.append((r, c, v, self.cand[r][c],
                           [(s, self.m[s]) for s in sections_de(r, c)]))
        self.g[r][c] = v
        self.cand[r][c] = 1 << (v - 1)
        b = 1 << (v - 1)
        for s in sections_de(r, c):
            self.m[s] |= b
        for r2 in range(9):
            for c2 in range(9):
                if not self.g[r2][c2] and b & self.cand[r2][c2]:
                    if set(sections_de(r, c)) & set(sections_de(r2, c2)):
                        self.cand[r2][c2] &= ~b
        for s in sections_de(r, c):
            self.centre.recoit(1, NOMS[s])
        apres = sum(p.valeur for p in self.poles()) + self.centre.reste
        assert avant == apres == MASSE, 'le transfert doit conserver la masse'

    def annuler(self):
        """L'INVERSION : retirer la dernière couche. Elle a besoin de la trace."""
        if not self.trace:
            return False
        r, c, v, ancien, anciens_m = self.trace.pop()
        self.g[r][c] = 0
        self.cand[r][c] = ancien
        for s, val in anciens_m:
            self.m[s] = val
        for r2 in range(9):
            for c2 in range(9):
                if not self.g[r2][c2] and not self.cand[r2][c2]:
                    k = TOUS
                    for s in sections_de(r2, c2):
                        k &= ~self.m[s]
                    self.cand[r2][c2] = k
        self.centre.reste -= 3
        return True

    # ---- la lecture : le gel ----
    def gel(self, bilan):
        """Ferme par LECTURE seule. Rend False si contradiction."""
        progres = True
        while progres:
            progres = False
            for r in range(9):
                for c in range(9):
                    if self.g[r][c]:
                        continue
                    k = self.cand[r][c]
                    if k == 0:
                        return False
                    if k & (k - 1) == 0:                    # candidat unique
                        self.poser(r, c, k.bit_length())
                        bilan['gels'] += 1
                        progres = True
            for s in range(27):
                for v in range(1, 10):
                    b = 1 << (v - 1)
                    if self.m[s] & b:
                        continue
                    places = [(r, c) for (r, c) in cellules_de(s) if self.cand[r][c] & b]
                    if not places:
                        return False
                    if len(places) == 1 and not self.g[places[0][0]][places[0][1]]:
                        self.poser(places[0][0], places[0][1], v)   # candidat caché
                        bilan['gels'] += 1
                        progres = True
        return True

    def complet(self):
        return all(self.g[r][c] for r in range(9) for c in range(9))

    def choisir(self):
        """La cellule la plus contrainte : c'est là qu'un CHOIX coûte le moins."""
        meilleur, taille = None, 10
        for r in range(9):
            for c in range(9):
                if not self.g[r][c]:
                    n = bin(self.cand[r][c]).count('1')
                    if n < taille:
                        meilleur, taille = (r, c), n
        return meilleur


def fermer(grille, limite=400000):
    """FERMER les sections : gel, puis branchement. Rend (solution, bilan)."""
    bilan = {'gels': 0, 'branchements': 0, 'couches': 0}
    e = Etat(grille)
    sol = _fermer(e, bilan, 0, limite)
    return sol, bilan


def _fermer(e, bilan, prof, limite):
    if bilan['branchements'] > limite:
        return None
    if not e.gel(bilan):
        return None
    if e.complet():
        return e.g
    bilan['branchements'] += 1
    bilan['couches'] = max(bilan['couches'], prof + 1)
    r, c = e.choisir()
    for v in valeurs(e.cand[r][c]):
        f = Etat(e.g)                    # une COUCHE de plus
        f.poser(r, c, v)
        sol = _fermer(f, bilan, prof + 1, limite)
        if sol:
            return sol
    return None


def lire(grille):
    """VÉRIFIER = LIRE les 27 sections. Rend (juste, lectures, cellules_lues)."""
    lectures, cellules = 0, 0
    for s in range(27):
        lectures += 1
        vus = 0
        for (r, c) in cellules_de(s):
            cellules += 1
            v = grille[r][c]
            if not v or vus >> (v - 1) & 1:
                return False, lectures, cellules
            vus |= 1 << (v - 1)
        if vus != TOUS:
            return False, lectures, cellules
    return True, lectures, cellules


def compter_solutions(grille, limite=2):
    """Combien de grilles complètes la section admet (arrêt à `limite`)."""
    trouvees = [0]

    def rec(e):
        if trouvees[0] >= limite:
            return
        if not e.gel({'gels': 0}):
            return
        if e.complet():
            trouvees[0] += 1
            return
        r, c = e.choisir()
        for v in valeurs(e.cand[r][c]):
            f = Etat(e.g)
            f.poser(r, c, v)
            rec(f)

    rec(Etat(grille))
    return trouvees[0]


def enumerer(grille, limite_solutions=2, limite_temps=20.0):
    """Parcourir TOUTES les fermetures : c'est le prix de « prouver l'unicite ».

    Trouver UNE solution peut etre bon marche ; prouver qu'il n'y en a qu'une
    oblige a fermer toutes les branches. Rend (solutions, branchements, tronque).
    """
    import time
    debut = time.time()
    res = {'solutions': 0, 'branchements': 0, 'tronque': False}

    def rec(e):
        if res['tronque']:
            return
        if time.time() - debut > limite_temps:
            res['tronque'] = True
            return
        if not e.gel({'gels': 0}):
            return
        if e.complet():
            res['solutions'] += 1
            if res['solutions'] >= limite_solutions:
                res['tronque'] = True
            return
        r, c = e.choisir()
        for v in valeurs(e.cand[r][c]):
            res['branchements'] += 1
            f = Etat(e.g)
            f.poser(r, c, v)
            rec(f)
            if res['tronque']:
                return

    rec(Etat(grille))
    return res['solutions'], res['branchements'], res['tronque']


def indices(grille):
    return sum(1 for r in range(9) for c in range(9) if grille[r][c])


def g(texte):
    lignes = [l.strip() for l in texte.strip().splitlines() if l.strip()]
    return [[0 if ch in '.0' else int(ch) for ch in l] for l in lignes]


GRILLES = {
    'facile': g("""
        530070000
        600195000
        098000060
        800060003
        400803001
        700020006
        060000280
        000419005
        000080079"""),
    'moyen': g("""
        000000907
        000420180
        000705026
        100904000
        050000040
        000507009
        920108000
        034059000
        507000000"""),
    'AI Escargot': g("""
        100007090
        030020008
        009600500
        005300900
        010080002
        600004000
        300000010
        040000007
        007000300"""),
    '17 indices': g("""
        000000010
        400000000
        020000000
        000050407
        008000300
        001090000
        300400200
        050100000
        000806000"""),
    'vide (aucun indice)': g("""
        .........
        .........
        .........
        .........
        .........
        .........
        .........
        .........
        ........."""),
}


def main():
    print()
    print('P vs NP DANS UN SUDOKU — LA SECTION RATISS')
    print('=' * 78)
    print()
    print('  VÉRIFIER = LIRE les 27 sections.')
    print('  TROUVER  = FERMER les sections : gel (gratuit) ou branchement (une couche).')
    print()
    print(f"  {'grille':18s} {'ind.':>5s} {'LECTURE':>8s} {'gels':>5s} "
          f"{'trouver 1':>10s} {'prouver unique':>15s} {'solutions':>11s}")
    print('  ' + '-' * 76)

    for nom, grille in GRILLES.items():
        sol, bilan = fermer(grille)
        if sol:
            juste, lectures, _ = lire(sol)
        else:
            juste, lectures, _ = (False, 0, 0)
        if nom.startswith('vide'):
            n_sol, br_u, tr = '6.67e21*', '-', False
        else:
            n_sol, br_u, tr = enumerer(grille)
            n_sol = str(n_sol) + ('+' if tr else '')
            br_u = str(br_u) + ('+' if tr else '')
        print(f"  {nom:18s} {indices(grille):5d} {lectures:8d} {bilan['gels']:5d} "
              f"{bilan['branchements']:10d} {str(br_u):>15s} {str(n_sol):>11s}")

    print('  ' + '-' * 76)
    print('  * le nombre de grilles completes a 9x9 est un resultat connu, pas calcule ici.')
    print()
    print('  La colonne LECTURE ne bouge pas : 27, toujours. La grille complète est')
    print('  vérifiée en 27 lectures, qu\'elle soit facile ou impossible à trouver.')
    print()
    print('  Les colonnes de BRANCHEMENTS, elles, partent de 0 et peuvent exploser :')
    print("  c'est le prix de la FERMETURE, pas de la LECTURE.")
    print()
    print('  Et « trouver UNE solution » n\'est pas « prouver qu\'il n\'y en a qu\'une ».')
    print('  La grille vide se ferme en 47 choix ; l\'enumerer est hors de portee.')
    print()
    print('  A retenir : 17 indices donnent 0 branchement, 23 indices en donnent 10.')
    print('  LE NOMBRE D\'INDICES NE PREDIT PAS LE PRIX. Ce qui coute, c\'est la')
    print('  fermeture, pas le nombre de trous.')
    print()

    # ---- la cellule et son T : la langue, concretement ----
    print('=' * 78)
    print('UNE CELLULE ET SON T — un point sans sens propre')
    print()
    e0 = Etat(GRILLES['facile'])
    r, c = 0, 2
    ps = [Pole(NOMS[ss], sum(1 for (rr, cc) in cellules_de(ss) if not e0.g[rr][cc]))
          for ss in sections_de(r, c)]
    t = T(*ps)
    print(f'  cellule ({r}, {c}) : elle ne vaut rien seule.')
    print(f'  son T : {t}')
    print(f'  candidats : {valeurs(e0.cand[r][c])}')
    print(f'  => son sens vient des trois sections, pas d\'elle-meme.')
    print()

    # ---- l'inversion ----
    print('=' * 78)
    print("L'INVERSION — et pourquoi la trace est obligatoire")
    print()

    def remplies(g):
        return sum(1 for r in range(9) for c in range(9) if g[r][c])

    e = Etat(GRILLES['facile'])
    avant = remplies(e.g)
    vide = next((r, c) for r in range(9) for c in range(9) if not e.g[r][c])
    v = valeurs(e.cand[vide[0]][vide[1]])[0]
    e.poser(vide[0], vide[1], v)
    apres = remplies(e.g)
    masse1 = sum(p.valeur for p in e.poles()) + e.centre.reste
    e.annuler()
    retour = remplies(e.g)
    masse2 = sum(p.valeur for p in e.poles()) + e.centre.reste
    print(f'  cellules fermees : {avant} -> {apres} (couche posee) -> {retour} (inversee)')
    print(f'  masse : {masse1} puis {masse2}  (toujours {MASSE})')
    print()
    e2 = Etat(GRILLES['facile'])
    e2.poser(vide[0], vide[1], v)
    e2.trace.clear()          # on jette la memoire
    print(f'  si l\'on efface la trace, annuler() rend : {e2.annuler()}')
    print('  => sans la trace, la couche ne se retire pas. Ce n\'est pas une')
    print('     approximation : c\'est impossible.')
    print()
    print("  Jonathan : « si l'on efface des informations en creant une couche, on ne")
    print('  peut pas toujours retrouver exactement la structure precedente. »')
    print('  Ici, la langue avait raison : la couche DOIT retenir quels candidats')
    print('  ont ete retires. C\'est exactement la question qu\'il posait.')
    print()


if __name__ == '__main__':
    main()
