#!/usr/bin/env python3
"""Le MOTEUR RATISS — les objets de la langue, avec ses symboles.

Ce fichier n'encode RIEN en logique binaire. Il implémente les objets de la vision
de Jonathan Evina, tels qu'il les a décrits :

    T            le triangle : trois pôles, chacun portant une valeur
    transfert    une valeur circule d'un pôle à l'autre ; LA SOMME NE CHANGE PAS
    demi-rotation  un mouvement partiel ; deux demi-rotations se composent
    hyper-triangle  une structure attachée à un pôle, dans une couche
    couche / inversion  on empile des niveaux, on en retire un
    centre 𝟙     le reste, qui ne se distribue pas

Les questions laissées OUVERTES par Jonathan sont marquées [OUVERT] et ne sont
PAS tranchées ici : le moteur propose les candidats, il ne choisit pas.
"""


class Pole:
    """Un pôle : une étiquette et une valeur."""

    def __init__(self, nom, valeur=0.0):
        self.nom = nom
        self.valeur = valeur

    def __repr__(self):
        return f'{self.nom}={self.valeur:g}'


class T:
    """Le triangle : trois pôles reliés."""

    def __init__(self, a, b, c):
        self.poles = [a, b, c]

    @property
    def somme(self):
        return sum(p.valeur for p in self.poles)

    def valeurs(self):
        return tuple(p.valeur for p in self.poles)

    def transfert(self, i, j, quantite, interdire_negatif=True):
        """Une valeur circule du pôle i vers le pôle j.

        La somme est conservée : on déplace une quantité, on n'en crée pas.
        [OUVERT] Jonathan : « s'il est interdit d'avoir une valeur négative, il
        faut dire quand un transfert est autorisé ». D'où le drapeau.
        """
        if quantite < 0:
            raise ValueError('la quantité doit être positive ; pour aller dans '
                             'l\'autre sens, échange i et j')
        if interdire_negatif and self.poles[i].valeur - quantite < 0:
            raise ValueError(f'transfert refusé : {self.poles[i].nom} deviendrait négatif')
        avant = self.somme
        self.poles[i].valeur -= quantite
        self.poles[j].valeur += quantite
        assert self.somme == avant, 'la somme doit être conservée'
        return self

    def demi_rotation(self, mode='moitie'):
        """Un mouvement partiel. [OUVERT] Jonathan n'a pas fixé la définition.

        Trois candidats, tous compatibles avec l'exemple 2,2,2 -> 1,1,1 :
          'moitie'  : chaque valeur est divisée par 2
          'medial'  : chaque pôle reçoit la moyenne des DEUX AUTRES
          'partage' : chaque pôle donne la moitié de sa valeur au suivant
        """
        v = self.valeurs()
        if mode == 'moitie':
            w = [x / 2 for x in v]
        elif mode == 'medial':
            w = [(v[1] + v[2]) / 2, (v[0] + v[2]) / 2, (v[0] + v[1]) / 2]
        elif mode == 'partage':
            w = [v[0] / 2 + v[2] / 2, v[1] / 2 + v[0] / 2, v[2] / 2 + v[1] / 2]
        else:
            raise ValueError(f'mode inconnu : {mode}')
        return T(*[Pole(p.nom, x) for p, x in zip(self.poles, w)])

    def reste(self, modulo=1):
        """Le reste que le centre 𝟙 peut recevoir."""
        return self.somme % modulo

    def __repr__(self):
        return f'T({", ".join(map(str, self.poles))})  somme={self.somme:g}'


class HyperTriangle:
    """Une structure attachée à un pôle, à un niveau donné.

    [DONNÉE] Dans l'exemple de Jonathan, chaque pôle porte SIX hyper-triangles.
    « Six » est une donnée de son exemple, pas une règle générale démontrée.
    """

    def __init__(self, pole, niveau, valeurs):
        self.pole = pole
        self.niveau = niveau
        self.valeurs = tuple(valeurs)

    def __repr__(self):
        return f'H({self.pole.nom}, niveau {self.niveau})={self.valeurs}'


class Couche:
    """Un empilement de niveaux, avec inversion."""

    def __init__(self, hyper_triangles):
        self.hyper = list(hyper_triangles)

    def niveaux(self):
        return sorted({h.niveau for h in self.hyper})

    def inversion(self):
        """Retirer un niveau et revenir au précédent.

        [OUVERT] Jonathan : « si l'on efface des informations en créant une couche,
        on ne peut pas toujours retrouver exactement la structure précédente ».
        L'inversion rend donc AUSSI ce qui a été perdu.
        """
        if not self.niveaux():
            return self, []
        dernier = self.niveaux()[-1]
        perdus = [h for h in self.hyper if h.niveau == dernier]
        restants = [h for h in self.hyper if h.niveau != dernier]
        return Couche(restants), perdus

    def __repr__(self):
        return f'Couche({len(self.hyper)} hyper-triangles, niveaux {self.niveaux()})'


class Centre:
    """Le centre 𝟙 — le point de coordination, qui reçoit le reste.

    [OUVERT] Jonathan : le symbole 𝟙 est le NOM du centre ; ce n'est pas le nombre 1.
    Il reste à expliquer pourquoi le reste y est associé, et comment il intervient
    dans le calcul.
    """

    def __init__(self):
        self.reste = 0
        self.recu = []

    def recoit(self, valeur, provenance=''):
        self.reste += valeur
        self.recu.append((valeur, provenance))
        return self

    def __repr__(self):
        return f'𝟙(reste={self.reste:g}, reçu {len(self.recu)} fois)'


def demo():
    print('=== LE MOTEUR RATISS ===\n')

    print('1. Le transfert (exemple de Jonathan : 5 et 1, on transfère 2)')
    t = T(Pole('A', 5), Pole('B', 1), Pole('C', 0))
    print('   avant :', t)
    t.transfert(0, 1, 2)
    print('   après :', t, ' -> 3 et 3, la somme est conservée\n')

    print('2. La demi-rotation — et l\'exemple de Jonathan TRANCHE')
    base = T(Pole('A', 2), Pole('B', 2), Pole('C', 2))
    print(f'   départ : {base.valeurs()}  (son exemple : doit donner 1, 1, 1)')
    for mode in ('moitie', 'medial', 'partage'):
        r = base.demi_rotation(mode)
        verdict = 'DONNE 1,1,1' if r.valeurs() == (1.0, 1.0, 1.0) else 'ne donne pas 1,1,1'
        print(f'   {mode:8s} : {base.valeurs()} -> {str(r.valeurs()):<22} {verdict}')
    print('   => SEUL "moitie" reproduit son exemple. Le medial et le partage sont')
    print('      éliminés par sa propre donnée. Ce n\'est plus [OUVERT] : c\'est tranché.\n')

    print('3. Mais alors, une TENSION apparaît avec l\'idée de composition')
    d1 = base.demi_rotation('moitie')
    d2 = d1.demi_rotation('moitie')
    d3 = d2.demi_rotation('moitie')
    print(f'   {base.valeurs()} -> {d1.valeurs()} -> {d2.valeurs()} -> {d3.valeurs()}')
    print('   Deux demi-rotations donnent des QUARTS : on ne revient JAMAIS aux entiers.')
    print('   Or Jonathan dit que deux demi-rotations composent une NOUVELLE STRUCTURE.')
    print('   => soit la demi-rotation n\'est pas la moitié, soit la composition n\'est')
    print('      pas deux moitiés à la suite. LA TENSION EST ICI, et elle est précise.\n')

    print('4. Les hyper-triangles et les couches')
    hyper = []
    for pole in ('A', 'B', 'C', 'D'):
        for niveau in (1, 2):
            hyper.extend(HyperTriangle(Pole(pole), niveau, (niveau, niveau + 1, niveau + 2))
                         for _ in range(6))
    c = Couche(hyper)
    print('   ', c)
    c2, perdus = c.inversion()
    print('    après inversion :', c2, f'| {len(perdus)} hyper-triangles perdus\n')

    print('5. Le centre 𝟙')
    ctr = Centre()
    ctr.recoit(1, 'reste du contour 76')
    print('   ', ctr, '\n')

    print('6. La somme est CONSERVÉE par le transfert')
    t2 = T(Pole('A', 19), Pole('B', 19), Pole('C', 19))
    print('   ', t2)
    t2.transfert(0, 1, 5)
    print('   ', t2, ' -> aucun transfert ne peut changer 57')


if __name__ == '__main__':
    demo()
