#!/usr/bin/env python3
"""Demande un devis (sans rien soumettre).

    python3 devis.py <fichier.qasm> <tirs> [nom]
"""
import json
import sys

from openquantum_sdk.auth import ClientCredentials, ClientCredentialsAuth
from openquantum_sdk.clients import ManagementClient, SchedulerClient
from openquantum_sdk.models import JobPreparationCreate

ORG = '00970ba8-5e13-445b-b500-2c2e17e506db'
CLE = '/workspace/project/sdk-key-s_9f8c151262584bef98837f4c4b927a20.json'
MACHINE = 'iqm:garnet'

SECRETS = ('url', 'token', 'secret', 'signed', 'authorization', 'key-pair', 'signature')


def vers_dict(o):
    """Objet SDK -> dict, quel que soit le style (pydantic, dataclass, autre)."""
    import dataclasses
    if hasattr(o, 'model_dump'):
        return o.model_dump()
    if dataclasses.is_dataclass(o):
        return dataclasses.asdict(o)
    if hasattr(o, '__dict__'):
        return {k: v for k, v in vars(o).items() if not k.startswith('_')}
    return o


def redige(o):
    """Remplace tout ce qui est URL signee ou secret par un marqueur."""
    if isinstance(o, dict):
        return {k: ('<masque>' if any(s in k.lower() for s in SECRETS)
                    else redige(v)) for k, v in o.items()}
    if isinstance(o, list):
        return [redige(x) for x in o]
    if isinstance(o, str) and ('Signature=' in o or 'Key-Pair-Id=' in o):
        return '<url signee masquee>'
    return o


def affiche(o, prof=0):
    """Affiche le devis sans jamais montrer d'URL signee ni de secret."""
    if isinstance(o, dict):
        for k, v in o.items():
            if any(s in k.lower() for s in SECRETS):
                print('  ' * prof + f'{k}: <masque>')
            else:
                print('  ' * prof + f'{k}:')
                affiche(v, prof + 1)
    elif isinstance(o, list):
        for x in o:
            affiche(x, prof)
            print('  ' * prof + '-')
    else:
        print('  ' * prof + str(o))


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    fichier, tirs = sys.argv[1], int(sys.argv[2])
    nom = sys.argv[3] if len(sys.argv) > 3 else 'RATISS devis'

    d = json.load(open(CLE))
    auth = ClientCredentialsAuth(creds=ClientCredentials(
        client_id=d['client_id'], client_secret=d['client_secret']))
    m = ManagementClient(auth=auth)
    s = SchedulerClient(auth=auth, management_client=m)

    print(f'fichier : {fichier}')
    print(f'machine : {MACHINE}')
    print(f'tirs    : {tirs}')
    print()

    upload_id = s.upload_job_input(file_path=fichier)
    print(f'upload  : {upload_id}')

    prep = s.prepare_job(JobPreparationCreate(
        organization_id=ORG,
        backend_class_id=MACHINE,
        name=nom,
        upload_endpoint_id=upload_id,
        job_subcategory_id='math:oth',
        shots=tirs,
        configuration_data={},
        input_format='qasm',
    ))
    print(f'preparation id : {prep.id}')
    print('attente du devis...')

    res = s.wait_for_preparation(prep.id, timeout=300, interval=2.0, verbose=True)
    print()
    print('=== DEVIS ===')
    propre = redige(vers_dict(res))
    affiche(propre)
    with open('resultats/devis-dernier.json', 'w') as f:
        json.dump({'preparation_id': prep.id, 'resultat': propre},
                  f, indent=2, default=str, ensure_ascii=False)
    print()
    print('sauve : resultats/devis-dernier.json')
    return 0


if __name__ == '__main__':
    sys.exit(main())
