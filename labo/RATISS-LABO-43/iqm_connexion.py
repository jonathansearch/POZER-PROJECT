#!/usr/bin/env python3
"""Connexion au QPU IQM Garnet — le harnais.

Le jeton se lit dans IQM_TOKEN, ou dans /workspace/project/iqm-token.txt.
Le jeton n'est JAMAIS affiche.
"""
import os
import sys

FICHIER_JETON = '/workspace/project/iqm-token.txt'
URL = 'https://resonance.iqm.tech'
QPU = 'garnet'


def jeton():
    t = os.environ.get('IQM_TOKEN', '').strip()
    if t:
        return t
    if os.path.isfile(FICHIER_JETON):
        return open(FICHIER_JETON).read().strip()
    return ''


def main():
    t = jeton()
    if not t:
        print("AUCUN JETON.")
        print()
        print("  La cle SDK (client_id / client_secret) ne suffit plus : IQM a deplace")
        print("  le point d'authentification. Il faut un jeton deja emis.")
        print()
        print("  A faire, une fois :")
        print("    1. ouvrir la console IQM Resonance dans un navigateur")
        print("    2. copier le jeton (bouton 'token' / 'API token')")
        print(f"    3. l'enregistrer dans {FICHIER_JETON}")
        print("       (une seule ligne, sans guillemets)")
        return 2

    from iqm.iqm_client import IQMClient
    c = IQMClient.from_url(URL, quantum_computer=QPU, token=t)

    print("CONNEXION OK")
    print(f"  jeton : {len(t)} caracteres (non affiche)")
    try:
        print(f"  machine : {c.quantum_computer_name()}")
    except Exception as e:
        print(f"  machine : ({type(e).__name__})")
    try:
        print(f"  puce : {c.get_chip_label()}")
    except Exception as e:
        print(f"  puce : ({type(e).__name__})")
    try:
        about = c.get_about()
        print(f"  about : {about}")
    except Exception as e:
        print(f"  about : ({type(e).__name__})")
    return 0


if __name__ == '__main__':
    sys.exit(main())
