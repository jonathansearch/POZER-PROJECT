#!/usr/bin/env python3
"""Soumission au QPU — devis d'abord, tir ensuite.

    python3 soumettre.py              -> affiche le devis, ne soumet RIEN
    python3 soumettre.py --confirmer  -> soumet (exige un jeton)

Le jeton se lit dans IQM_TOKEN ou /workspace/project/iqm-token.txt.
Il n'est jamais affiche.
"""
import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aller_retour import (circuit_aller, circuit_aller_retour,  # noqa: E402
                          etat_final)

URL = 'https://resonance.iqm.tech'
QPU = 'garnet'
JETON_FICHIER = '/workspace/project/iqm-token.txt'
TIRS = 1024

PAIRES = [(0, 0), (0, 1), (1, 0), (1, 1)]


def jeton():
    t = os.environ.get('IQM_TOKEN', '').strip()
    if t:
        return t
    if os.path.isfile(JETON_FICHIER):
        return open(JETON_FICHIER).read().strip()
    return ''


def plan():
    """Les circuits a tirer, avec leur attendu exact."""
    lot = []
    for a, b in PAIRES:
        ca = circuit_aller(a, b, mesurer=True)
        cr = circuit_aller_retour(a, b, mesurer=True)
        lot.append((f'aller_a{a}b{b}', ca, etat_final(circuit_aller(a, b))))
        lot.append((f'retour_a{a}b{b}', cr, etat_final(circuit_aller_retour(a, b))))
    return lot


def devis():
    lot = plan()
    total_portes = sum(sum(1 for _ in c.data) for _, c, _ in lot)
    print()
    print('DEVIS — TIR SUR QPU')
    print('=' * 72)
    print(f'  machine          : IQM Garnet ({QPU})')
    print(f'  circuits         : {len(lot)}')
    print(f'  tirs par circuit : {TIRS}')
    print(f'  tirs au total    : {len(lot) * TIRS}')
    print(f'  qubits par circuit : 4')
    print(f'  portes au total  : {total_portes}')
    print()
    print(f"  {'circuit':>16s} {'portes':>7s} {'profondeur':>11s} {'attendu':>9s}")
    print('  ' + '-' * 68)
    for nom, qc, att in lot:
        print(f'  {nom:>16s} {sum(1 for _ in qc.data):7d} {qc.depth():11d} {att:>9s}')
    print('  ' + '-' * 68)
    print()
    print('  PRIX : non suppose. Le tarif du premier tir (2 Spark pour 1 024')
    print('  mesures) ne s applique pas forcement ici. A confirmer par la')
    print('  plateforme avant tout envoi.')
    print()
    print('  Plan (public / prive) : a confirmer aussi.')
    print()


def tirer():
    t = jeton()
    if not t:
        print('AUCUN JETON — voir /workspace/project/iqm-token.txt')
        return 2
    from iqm.qiskit_iqm import IQMProvider
    from qiskit import transpile

    provider = IQMProvider(URL, quantum_computer=QPU, token=t)
    backend = provider.get_backend()
    print(f'connecte : {backend.name}')

    lot = plan()
    rapport = {'machine': QPU, 'tirs': TIRS, 'circuits': []}

    # 1. controle de convention, avant toute interpretation
    from qiskit import ClassicalRegister, QuantumCircuit, QuantumRegister
    qr, cr = QuantumRegister(4, 'q'), ClassicalRegister(4, 'c')
    cal = QuantumCircuit(qr, cr)
    cal.x(3)
    cal.measure(qr, cr)
    job = backend.run(transpile(cal, backend=backend, optimization_level=1), shots=TIRS)
    c = job.result().get_counts()
    print(f'CONTROLE DE CONVENTION (attendu 1000) : {c}')
    rapport['controle_convention'] = c
    convention_ok = max(c, key=c.get) == '1000'
    print(f'  -> convention standard : {"OUI" if convention_ok else "NON — retourner les chaines"}')
    rapport['convention_ok'] = convention_ok

    # 2. les circuits
    for nom, qc, att in lot:
        t0 = time.time()
        job = backend.run(transpile(qc, backend=backend, optimization_level=1), shots=TIRS)
        try:
            jid = str(job.job_id())
        except Exception:
            jid = '?'
        print(f'  envoye {nom:>16s} job={jid}')
        res = job.result()
        counts = res.get_counts()
        duree = time.time() - t0
        brut = max(counts, key=counts.get)
        print(f'    attendu {att}  brut {brut}  {counts}  ({duree:.1f}s)')
        rapport['circuits'].append({'nom': nom, 'job_id': jid, 'attendu': att,
                                    'comptages': counts, 'brut': brut})

    dossier = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resultats')
    os.makedirs(dossier, exist_ok=True)
    chemin = os.path.join(dossier, f'qpu-{int(time.time())}.json')
    with open(chemin, 'w') as f:
        json.dump(rapport, f, indent=2)
    print(f'rapport : {chemin}')
    return 0


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--confirmer', action='store_true',
                    help='soumet reellement les circuits au QPU')
    args = ap.parse_args()
    devis()
    if not args.confirmer:
        print('  (rien envoye — ajouter --confirmer pour tirer)')
        print()
        sys.exit(0)
    sys.exit(tirer())
