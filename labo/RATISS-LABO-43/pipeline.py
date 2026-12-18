#!/usr/bin/env python3
"""Circuit -> Garnet -> QASM 3 verifie.

Contraintes de la plateforme, decouvertes a l'essai :
  1. QASM 3 (pas QASM 2) ;
  2. les indices virtuels SONT les qubits physiques : ne PAS renumeroter ;
  3. la machine ne transpose pas : transpiler sur Garnet avant l'export.

L'export d'un circuit transpile produit la syntaxe physique `$N`, acceptee
par la plateforme.
"""
from qiskit import qasm3, transpile


def preparer(qc, backend, essais=(0, 1, 2, 3, 4)):
    """Transpile sur Garnet, sans renumeroter (le couplage doit rester vrai)."""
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
    return meilleur


def en_qasm(qc):
    return qasm3.dumps(qc)


def verifier(qc, attendu, tirs=1024):
    """Simule le circuit transpile : la chaine attendue doit sortir seule."""
    from qiskit_aer import AerSimulator
    res = AerSimulator().run(qc, shots=tirs).result().get_counts()
    return res, (max(res, key=res.get) == attendu and len(res) == 1)
