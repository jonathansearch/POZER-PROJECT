#!/usr/bin/env python3
"""Circuit -> Garnet -> QASM 3 verifie.

Trois contraintes de la plateforme, decouvertes a l'essai :
  1. le QASM doit etre du QASM 3 (pas du 2) ;
  2. les qubits doivent apparaitre dans l'ordre 0, 1, 2... ;
  3. la machine ne transpose pas : le circuit doit respecter le couplage.

D'ou : transpiler sur Garnet, puis renumeroter les qubits physiques en 0..k-1
dans l'ordre d'apparition. Les bits classiques, eux, ne bougent pas.
"""
import json

from qiskit import QuantumCircuit, QuantumRegister, qasm3, transpile


def relabelliser(qc):
    """Renomme les qubits utilises en 0..k-1, dans l'ordre d'apparition."""
    ordre = []
    for instr in qc.data:
        for q in instr.qubits:
            i = qc.find_bit(q).index
            if i not in ordre:
                ordre.append(i)
    table = {vieux: neuf for neuf, vieux in enumerate(ordre)}
    neuf = QuantumCircuit(QuantumRegister(len(ordre), 'q'), *qc.cregs)
    for instr in qc.data:
        qs = [neuf.qubits[table[qc.find_bit(q).index]] for q in instr.qubits]
        cs = [neuf.clbits[qc.find_bit(c).index] for c in instr.clbits]
        neuf.append(instr.operation, qs, cs)
    return neuf


def preparer(qc, backend, essais=(0, 1, 2, 3, 4)):
    """Transpile jusqu'a obtenir un circuit sans SWAP et de profondeur minimale."""
    meilleur = None
    for graine in essais:
        t = transpile(qc, backend=backend, optimization_level=1,
                      seed_transpiler=graine)
        if 'swap' in t.count_ops():
            continue
        if meilleur is None or t.depth() < meilleur.depth():
            meilleur = t
    if meilleur is None:
        meilleur = transpile(qc, backend=backend, optimization_level=1,
                             seed_transpiler=0)
    return relabelliser(meilleur)


def verifier(qc, attendu, tirs=1024):
    """Simule le circuit transpile : la chaine attendue doit sortir a 100 %."""
    from qiskit_aer import AerSimulator
    res = AerSimulator().run(qc, shots=tirs).result().get_counts()
    return res, (max(res, key=res.get) == attendu and len(res) == 1)
