#!/usr/bin/env python3
"""Rejoue tout le depot : chaque module doit tourner sans erreur.

    python3 verifier.py            # tout
    python3 verifier.py jeux       # seulement les jeux
    python3 verifier.py applications

C'est l'equivalent de RATISS-REJOUER.sh, pour ce depot.
"""
import pathlib
import subprocess
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parent
DOSSIERS = ['langue', 'jeux', 'applications']
DELAI = 300


def cibles(filtre=None):
    out = []
    for nom in DOSSIERS:
        if filtre and filtre != nom:
            continue
        base = RACINE / nom
        if not base.is_dir():
            continue
        for d in sorted(base.iterdir()):
            if d.name.startswith(('.', '__')):
                continue
            if d.is_dir():
                for f in sorted(d.glob('*.py')):
                    out.append(f)
            elif d.suffix == '.py':
                out.append(d)
    return out


def main():
    filtre = sys.argv[1] if len(sys.argv) > 1 else None
    liste = cibles(filtre)
    if not liste:
        print('aucun module trouve')
        return 1
    print(f'=== verification de {len(liste)} modules ===\n')
    ok, echecs, total = 0, [], 0.0
    for f in liste:
        rel = f.relative_to(RACINE)
        t0 = time.time()
        try:
            r = subprocess.run([sys.executable, f.name, '30'], cwd=f.parent,
                               capture_output=True, text=True, timeout=DELAI)
            dt = time.time() - t0
            total += dt
            if r.returncode == 0:
                ok += 1
                print(f'  OK    {str(rel):48s} {dt:6.1f}s')
            else:
                echecs.append((rel, r.stderr.strip().splitlines()[-1:]))
                print(f'  ECHEC {str(rel):48s} {dt:6.1f}s')
        except subprocess.TimeoutExpired:
            echecs.append((rel, ['depassement de delai']))
            print(f'  DELAI {str(rel):48s}')
    print(f'\n{ok}/{len(liste)} modules OK en {total:.0f}s')
    for rel, err in echecs:
        print(f'  ECHEC: {rel} -> {err}')
    return 0 if not echecs else 1


if __name__ == '__main__':
    sys.exit(main())
