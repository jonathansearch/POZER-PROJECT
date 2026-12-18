#!/usr/bin/env python3
"""Aller et aller-retour sur 4 qubits — le retournement, verifie avant tout tir.

Convention : q0=a, q1=b, q2=bit bas du resultat, q3=bit haut.
Les chaines sont affichees dans l'ordre Qiskit  q3 q2 q1 q0.

Aller       : conserver a et b, ecrire a+b dans (q3,q2)
Aller-retour: puis appliquer le circuit INVERSE, sans mesure intermediaire

Aucune porte n'efface. L'additionneur est un demi-additionneur reversible :
    q2 <- a XOR b        (bit bas)
    q3 <- a AND b        (retenue)
Chaque porte est sa propre inverse, donc l'inverse = les memes portes a l'envers.
"""
import sys

from qiskit import ClassicalRegister, QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Statevector

N_QUBITS = 4


def _base(a, b):
    qr = QuantumRegister(N_QUBITS, 'q')
    cr = ClassicalRegister(N_QUBITS, 'c')
    qc = QuantumCircuit(qr, cr)
    if a:
        qc.x(0)
    if b:
        qc.x(1)
    return qc, qr, cr


def _additionneur(qc):
    """q2 <- a XOR b ; q3 <- a AND b. Reversible, sans effacement."""
    qc.cx(0, 2)
    qc.cx(1, 2)
    qc.ccx(0, 1, 3)


def _additionneur_inverse(qc):
    """L'inverse exact : les memes portes, dans l'ordre renverse."""
    qc.ccx(0, 1, 3)
    qc.cx(1, 2)
    qc.cx(0, 2)


def circuit_aller(a, b, mesurer=False):
    qc, qr, cr = _base(a, b)
    _additionneur(qc)
    if mesurer:
        qc.measure(qr, cr)
    return qc


def circuit_aller_retour(a, b, mesurer=False):
    qc, qr, cr = _base(a, b)
    _additionneur(qc)
    _additionneur_inverse(qc)
    if mesurer:
        qc.measure(qr, cr)
    return qc


def etat_final(qc):
    """La chaine de bits exacte, sans mesure ni bruit."""
    sv = Statevector.from_instruction(qc)
    indices = [i for i, amp in enumerate(sv.data) if abs(amp) > 1e-9]
    assert len(indices) == 1, f'etat non deterministe : {indices}'
    i = indices[0]
    return format(i, f'0{N_QUBITS}b')


def attendu(a, b):
    """Ce que DOIT donner chaque circuit, calcule a la main."""
    s = a + b
    bits = [a, b, s & 1, (s >> 1) & 1]
    aller = ''.join(str(bits[k]) for k in (3, 2, 1, 0))
    retour = ''.join(str(bits[k]) for k in (3, 2, 1, 0)) if False else \
        f'00{b}{a}'
    return aller, retour


def main():
    print()
    print('ALLER / ALLER-RETOUR — 4 QUBITS, VERIFICATION EXACTE')
    print('=' * 70)
    print()
    print('  q0=a  q1=b  q2=resultat bas  q3=resultat haut')
    print('  chaines lues dans l\'ordre q3 q2 q1 q0')
    print()
    print(f"  {'a b':>4s} {'a+b':>4s} {'ALLER attendu':>14s} {'obtenu':>8s} "
          f"{'RETOUR attendu':>15s} {'obtenu':>8s} {'ok':>4s}")
    print('  ' + '-' * 66)

    tout_ok = True
    for a in (0, 1):
        for b in (0, 1):
            att_a, att_r = attendu(a, b)
            got_a = etat_final(circuit_aller(a, b))
            got_r = etat_final(circuit_aller_retour(a, b))
            ok = (got_a == att_a) and (got_r == att_r)
            tout_ok = tout_ok and ok
            print(f"  {a} {b} {a+b:>4d} {att_a:>14s} {got_a:>8s} "
                  f"{att_r:>15s} {got_r:>8s} {'oui' if ok else 'NON':>4s}")

    print('  ' + '-' * 66)
    print(f"  verification exacte : {'TOUT CONFORME' if tout_ok else 'ECART'}")
    print()
    print('  Lecture : sur la ligne 1 1, ALLER ecrit 2 dans (q3,q2) et laisse')
    print('  a et b intacts -> 1011. Le RETOUR remet (q3,q2) a 00 et laisse')
    print('  a et b intacts -> 0011. Rien n\'a ete perdu : c\'est le point.')
    print()

    # controle de convention
    print('=' * 70)
    print('CONTROLE DE CONVENTION — a faire passer sur le QPU en premier')
    print()
    qr = QuantumRegister(4, 'q')
    cr = ClassicalRegister(4, 'c')
    cal = QuantumCircuit(qr, cr)
    cal.x(3)
    print('  circuit : X sur q3 seulement, tout le reste a 0')
    print(f"  etat exact : {etat_final(cal)}")
    print('  si le QPU renvoie autre chose que 1000, sa convention differe')
    print('  et il faut retourner les chaines avant toute interpretation.')
    print()

    # budget de qubits pour 47 + 83
    print('=' * 70)
    print('BUDGET DE QUBITS — 47 + 83 tient-il sur Garnet (20 qubits) ?')
    print()

    def bits_pour(m):
        return max(1, m.bit_length())

    a_bits, b_bits = bits_pour(47), bits_pour(83)
    s_bits = bits_pour(47 + 83)
    total = a_bits + b_bits + s_bits
    print(f'  a = 47  -> {a_bits} bits')
    print(f'  b = 83  -> {b_bits} bits')
    print(f'  somme   -> {s_bits} bits')
    print(f'  total naif : {a_bits} + {b_bits} + {s_bits} = {total} qubits')
    print(f'  Garnet     : 20 qubits')
    print(f"  -> {'TIENT' if total <= 20 else 'NE TIENT PAS'} (marge {20 - total:+d})")
    print()
    print('  Il faut donc un schema qui reutilise des qubits, ou une autre')
    print('  facon de conserver les entrees. A construire et compiler avant')
    print('  de promettre quoi que ce soit.')
    print()
    return 0 if tout_ok else 1


if __name__ == '__main__':
    sys.exit(main())
