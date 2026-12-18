#!/usr/bin/env python3
"""Cycle 11 : parseur commun typé, aiguillage vers les moteurs des cycles 07, 08, 09.

Aucun moteur existant n'est modifié : ils sont importés tels quels.
"""
import re
import sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
for lab in ('RATISS-LABO-07', 'RATISS-LABO-08', 'RATISS-LABO-09'):
    sys.path.insert(0, str(ROOT / lab))

from persistance_drapeau import (all_cliques, boundary_ranks, dim_count,  # noqa: E402
                                 persistence, positive, rank_f2)
from polygones import aire as aire_direct, betti_2d, ccw, filled, skeleton, winding  # noqa: E402
from unites import components, graph_mult  # noqa: E402

F = Fraction
TYPES = {'graphe': 'Graphe', 'filtre': 'Filtration', 'polygone': 'Polygone',
         'unites': 'GrapheUnites'}
ARITY = {'betti': 2, 'drapeau_betti': 2, 'barres': 2, 'aire': 1, 'indice': 2,
         'squelette_betti': 2, 'rempli_betti': 2, 'beta0': 1, 'beta1': 1}
CALL = re.compile(r'([A-Za-z_]\w*)\s*\((.*)\)\Z', re.S)
DECL = re.compile(r'([A-Za-z_]\w*)\s+([A-Za-z_]\w*)\s*=\s*(.+)\Z', re.S)


class RError(Exception):
    def __init__(self, code, msg=''):
        super().__init__(f'{code}: {msg}')
        self.code = code
        self.msg = msg


def split_args(s):
    if not s.strip():
        return []
    out, depth, cur = [], 0, ''
    for ch in s:
        if ch == '(':
            depth += 1
            cur += ch
        elif ch == ')':
            depth -= 1
            cur += ch
        elif ch == ',' and depth == 0:
            out.append(cur.strip())
            cur = ''
        else:
            cur += ch
    if cur.strip():
        out.append(cur.strip())
    return out


def parse_call(s):
    m = CALL.match(s.strip())
    if not m:
        raise RError('E04', f'appel attendu : {s!r}')
    return m.group(1), split_args(m.group(2))


def parse_int(s):
    if not re.fullmatch(r'-?\d+', s.strip()):
        raise RError('E05', f'entier attendu : {s!r}')
    return int(s)


def parse_rat(s):
    m = re.fullmatch(r'(-?\d+)(?:/(-?\d+))?', s.strip())
    if not m:
        raise RError('E05', f'rationnel attendu : {s!r}')
    p, q = int(m.group(1)), int(m.group(2)) if m.group(2) else 1
    if q == 0:
        raise RError('E05', f'dénominateur nul : {s!r}')
    return F(p, q)


def parse_point(s):
    m = re.fullmatch(r'\(\s*([^,()]+?)\s*,\s*([^,()]+?)\s*\)', s.strip())
    if not m:
        raise RError('E05', f'point attendu : {s!r}')
    return (parse_rat(m.group(1)), parse_rat(m.group(2)))


def parse_edge(s):
    m = re.fullmatch(r'(\d+)\s*-\s*(\d+)', s.strip())
    if not m:
        raise RError('E05', f'arête attendue : {s!r}')
    a, b = int(m.group(1)), int(m.group(2))
    if a == b:
        raise RError('E05', f'arête dégénérée : {s!r}')
    return (min(a, b), max(a, b))


def format_rat(q):
    return str(q.numerator) if q.denominator == 1 else f'{q.numerator}/{q.denominator}'


def format_bars(bars):
    return '[' + ', '.join(f'({b},{"inf" if d is None else d})' for b, d in bars) + ']'


class Interp:
    def __init__(self):
        self.env = {}

    # ---- valeurs ----
    def value(self, token):
        token = token.strip()
        if '(' in token:
            return self.construct(token)
        if token in self.env:
            return self.env[token]
        raise RError('E01', f'nom inconnu : {token}')

    def degree(self, token):
        k = parse_int(token)
        if k < 0:
            raise RError('E08', f'degré négatif : {k}')
        return k

    def typed(self, token, kind):
        t, v = self.value(token)
        if t != kind:
            raise RError('E02', f'{kind} attendu, {t} obtenu')
        return v

    def literal_list(self, s, expected):
        name, args = parse_call(s)
        if name != expected:
            raise RError('E05', f'{expected}(...) attendu, {name} obtenu')
        return [parse_int(a) for a in args]

    # ---- constructeurs ----
    def construct(self, expr):
        name, args = parse_call(expr)
        if name == 'aretes':
            args = list(args)
            declare = None
            if args and re.fullmatch(r'\d+', args[0].strip()):
                declare = int(args.pop(0))
            if not args:
                raise RError('E05', 'aretes() sans arête : utiliser vide(n)')
            edges = tuple(dict.fromkeys(parse_edge(a) for a in args))
            n = max(declare if declare is not None else 0, max(max(e) for e in edges) + 1)
            return 'Graphe', (n, edges)
        if name == 'vide':
            if len(args) != 1:
                raise RError('E03', 'vide attend un entier')
            n = parse_int(args[0])
            if n < 0:
                raise RError('E08', 'n ≥ 0')
            return 'Graphe', (n, ())
        if name == 'points':
            pts = [parse_point(a) for a in args]
            if len(pts) < 3:
                raise RError('E05', 'au moins trois points')
            return 'Polygone', tuple(ccw(pts))
        if name == 'zn':
            if len(args) != 1:
                raise RError('E03', 'zn attend un entier')
            n = parse_int(args[0])
            if n < 1:
                raise RError('E08', 'n ≥ 1')
            return 'GrapheUnites', n
        if name == 'poids':
            if len(args) != 3:
                raise RError('E03', 'poids attend 3 arguments')
            n, edges = self.typed(args[0], 'Graphe')
            wv = self.literal_list(args[1], 'sommets')
            we = self.literal_list(args[2], 'aretes')
            if len(wv) != n:
                raise RError('E03', f'{n} poids de sommets attendus, {len(wv)} reçus')
            if len(we) != len(edges):
                raise RError('E03', f'{len(edges)} poids d’arêtes attendus, {len(we)} reçus')
            return 'Filtration', (n, tuple(wv), dict(zip(edges, we)))
        raise RError('E04', f'constructeur inconnu : {name}')

    # ---- requêtes ----
    def query(self, expr):
        name, args = parse_call(expr)
        if name not in ARITY:
            raise RError('E04', f'requête inconnue : {name}')
        if len(args) != ARITY[name]:
            raise RError('E03', f'{name} attend {ARITY[name]} argument(s)')
        if name in ('betti', 'drapeau_betti'):
            n, edges = self.typed(args[0], 'Graphe')
            k = self.degree(args[1])
            if name == 'betti':
                r1 = rank_f2([{u, v} for u, v in edges])
                return str(n - r1 if k == 0 else len(edges) - r1 if k == 1 else 0)
            simp = [s for s in all_cliques(n, list(edges)) if s]
            ranks = boundary_ranks(simp)
            return str(dim_count(simp, k) - ranks.get(k, 0) - ranks.get(k + 1, 0))
        if name == 'barres':
            n, wv, we = self.typed(args[0], 'Filtration')
            return format_bars(positive(persistence(n, list(wv), we)[self.degree(args[1])]))
        if name == 'aire':
            return format_rat(aire_direct(self.typed(args[0], 'Polygone')))
        if name == 'indice':
            return str(winding(self.typed(args[0], 'Polygone'), parse_point(args[1])))
        if name in ('squelette_betti', 'rempli_betti'):
            poly = self.typed(args[0], 'Polygone')
            k = self.degree(args[1])
            b0, b1 = betti_2d(*(skeleton(poly) if name == 'squelette_betti' else filled(poly)))
            return str(b0 if k == 0 else b1 if k == 1 else 0)
        n = self.typed(args[0], 'GrapheUnites')
        edges = graph_mult(n)
        if name == 'beta0':
            return str(len(components(n, edges)))
        return str(len(edges) - rank_f2([{u, v} for u, v in edges]))

    # ---- programme ----
    def decl(self, line):
        m = DECL.match(line)
        if not m:
            raise RError('E04', f'déclaration illisible : {line!r}')
        kw, name, expr = m.groups()
        if kw not in TYPES:
            raise RError('E04', f'type inconnu : {kw}')
        if name in self.env:
            raise RError('E07', f'{name} déjà défini')
        t, v = self.construct(expr)
        if t != TYPES[kw]:
            raise RError('E06', f'{TYPES[kw]} attendu, {t} obtenu')
        self.env[name] = (t, v)

    def run(self, text):
        out = []
        for raw in text.splitlines():
            line = raw.split('#')[0].strip()
            if not line:
                continue
            if line.startswith('demande'):
                out.append(self.query(line[len('demande'):].strip()))
            else:
                self.decl(line)
        return out


def execute(text):
    return Interp().run(text)


def execute_or_code(text):
    try:
        return execute(text)
    except RError as err:
        return err.code


count = 0
failures = []


def check(ok, label):
    global count
    count += 1
    if not ok:
        failures.append(label)


PROGRAMMES = [
    ('graphe G = aretes(0-1,1-2,2-0)\ndemande betti(G,1)', '1'),
    ('graphe G = aretes(0-1,1-2,2-0)\ndemande betti(G,0)', '1'),
    ('graphe G = aretes(0-1,1-2,2-0)\ndemande drapeau_betti(G,1)', '0'),
    ('graphe G = aretes(0-1,1-2,2-0)\ndemande drapeau_betti(G,0)', '1'),
    ('graphe G = aretes(0-1,1-2,2-3,3-0)\ndemande betti(G,1)', '1'),
    ('graphe G = aretes(0-1,1-2,2-3,3-0,0-2)\ndemande drapeau_betti(G,1)', '0'),
    ('graphe G = aretes(0-1,1-2,2-3,3-0)\n'
     'filtre F = poids(G, sommets(0,0,0,0), aretes(0,0,0,0))\ndemande barres(F,1)', '[(0,inf)]'),
    ('graphe G = aretes(0-1,1-2,2-3,3-0,0-2)\n'
     'filtre F = poids(G, sommets(0,0,0,0), aretes(0,0,0,0,1))\ndemande barres(F,1)', '[(0,1)]'),
    ('graphe G = aretes(0-1)\n'
     'filtre F = poids(G, sommets(0,2), aretes(0))\ndemande barres(F,0)', '[(0,inf)]'),
    ('polygone P = points((0,0),(4,0),(0,3))\ndemande aire(P)', '6'),
    ('polygone P = points((0,0),(4,0),(0,3))\ndemande indice(P,(1,1))', '1'),
    ('polygone P = points((0,0),(4,0),(0,3))\ndemande indice(P,(4,4))', '0'),
    ('polygone P = points((0,0),(4,0),(0,3))\ndemande squelette_betti(P,1)', '1'),
    ('polygone P = points((0,0),(4,0),(0,3))\ndemande rempli_betti(P,1)', '0'),
    ('polygone P = points((0,0),(1,0),(1,1),(0,1))\ndemande aire(P)', '1'),
    ('polygone P = points((0,0),(1,0),(1,1),(0,1))\ndemande indice(P,(1/2,1/2))', '1'),
    ('polygone P = points((0,0),(1,0),(1,1),(0,1))\ndemande rempli_betti(P,1)', '0'),
    ('unites U = zn(15)\ndemande beta0(U)', '4'),
    ('unites U = zn(15)\ndemande beta1(U)', '24'),
    ('unites U = zn(199)\ndemande beta1(U)', '19306'),
    ('unites U = zn(2)\ndemande beta0(U)', '2'),
    ('graphe G = aretes(0-1,1-2,2-0)\ndemande drapeau_betti(G,2)', '0'),
]

ERREURS = [
    ('graphe G = aretes(0-1)\ndemande aire(G)', 'E02'),
    ('graphe G = aretes(0-1)\ndemande betti(G)', 'E03'),
    ('graphe G = aretes(0-1)\ndemande flou(G,1)', 'E04'),
    ('graphe G = aretes(0-1)\ndemande betti(X,1)', 'E01'),
    ('polygone P = points((0,0),(1,1))', 'E05'),
    ('graphe G = points((0,0),(1,0),(0,1))', 'E06'),
    ('graphe G = aretes(0-1)\ngraphe G = aretes(0-1)', 'E07'),
    ('graphe G = aretes(0-1)\ndemande betti(G,-1)', 'E08'),
]


def main():
    for i, (prog, attendu) in enumerate(PROGRAMMES, 1):
        got = execute_or_code(prog)
        check(got == [attendu], f'P{i}: {got} au lieu de [{attendu}]')
    for i, (prog, code) in enumerate(ERREURS, 1):
        got = execute_or_code(prog)
        check(got == code, f'E{i}: {got} au lieu de {code}')

    pairs = list(combinations(range(4), 2))
    for mask in range(64):
        edges = [pairs[i] for i in range(6) if mask >> i & 1]
        src = ('vide(4)' if not edges
               else 'aretes(4,' + ','.join(f'{u}-{v}' for u, v in edges) + ')')
        base = f'graphe G = {src}\n'
        n, m = 4, len(edges)
        c = len({frozenset([v]) for v in range(4)}) if not edges else None
        adj = [[] for _ in range(4)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        seen, comp = [False] * 4, 0
        for s in range(4):
            if not seen[s]:
                comp += 1
                stack = [s]
                seen[s] = True
                while stack:
                    for y in adj[stack.pop()]:
                        if not seen[y]:
                            seen[y] = True
                            stack.append(y)
        r1 = rank_f2([{u, v} for u, v in edges])
        simp = [s for s in all_cliques(4, edges) if s]
        ranks = boundary_ranks(simp)
        check(execute(base + 'demande betti(G,0)') == [str(comp)], f'NR4 {mask}: β0')
        check(execute(base + 'demande betti(G,1)') == [str(m - 4 + comp)], f'NR4 {mask}: β1')
        check(execute(base + 'demande drapeau_betti(G,1)')
              == [str(m - 4 + comp - ranks.get(2, 0))], f'NR4 {mask}: drapeau β1')

    grid4 = [(F(x), F(y)) for x in range(4) for y in range(4)]
    tris = [t for t in combinations(grid4, 3) if aire_direct(t) != 0]
    for i, t in enumerate(tris):
        p = ccw(t)
        src = 'polygone P = points(' + ','.join(f'({x},{y})' for x, y in p) + ')\n'
        check(execute(src + 'demande aire(P)') == [format_rat(aire_direct(p))], f'NRP {i}: aire')
        check(execute(src + 'demande indice(P,(0,0))') == [str(winding(p, (F(0), F(0))))],
              f'NRP {i}: aiguillage indice')
        check(execute(src + 'demande rempli_betti(P,1)')
              == [str(betti_2d(*filled(p))[1])], f'NRP {i}: rempli')

    for n in range(2, 51):
        edges = graph_mult(n)
        check(execute(f'unites U = zn({n})\ndemande beta0(U)') == [str(len(components(n, edges)))],
              f'NRU {n}: β0')
        check(execute(f'unites U = zn({n})\ndemande beta1(U)')
              == [str(len(edges) - rank_f2([{u, v} for u, v in edges]))], f'NRU {n}: β1')

    print(f'Programmes fixés : {len(PROGRAMMES)} ; erreurs attendues : {len(ERREURS)}')
    print(f'Non-régression : 64 graphes, {len(tris)} triangles, 49 valeurs de n')
    print(f'\nBILAN : {count - len(failures)}/{count} contrôles réussis ; {len(failures)} échec(s).')
    if count != 1868:
        failures.append(f'nombre de contrôles {count} au lieu de 1 868')
    for f in failures[:20]:
        print('ÉCHEC:', f)
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
