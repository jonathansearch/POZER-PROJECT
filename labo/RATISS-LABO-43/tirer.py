#!/usr/bin/env python3
"""Tire un circuit sur Garnet — plan Public, file standard, cout verifie.

    python3 tirer.py <fichier.qasm> "<nom>" <cout_max>

Refuse de partir si le devis depasse <cout_max> Spark.
"""
import json
import sys
import time

from openquantum_sdk.auth import ClientCredentials, ClientCredentialsAuth
from openquantum_sdk.clients import ManagementClient, SchedulerClient
from openquantum_sdk.enums import ExecutionPlanType, QueuePriorityType
from openquantum_sdk.models import JobCreate, JobPreparationCreate

ORG = '00970ba8-5e13-445b-b500-2c2e17e506db'
CLE = '/workspace/project/sdk-key-s_9f8c151262584bef98837f4c4b927a20.json'
MACHINE = 'iqm:garnet'
SECRETS = ('url', 'token', 'secret', 'signed', 'signature', 'key-pair')


def nettoie(o):
    if isinstance(o, dict):
        return {k: ('<masque>' if any(s in k.lower() for s in SECRETS)
                    else nettoie(v)) for k, v in o.items()}
    if isinstance(o, list):
        return [nettoie(x) for x in o]
    if isinstance(o, str) and ('Signature=' in o or 'Key-Pair-Id=' in o):
        return '<url signee masquee>'
    return o


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        return 2
    fichier, nom, cout_max = sys.argv[1], sys.argv[2], int(sys.argv[3])

    d = json.load(open(CLE))
    auth = ClientCredentialsAuth(creds=ClientCredentials(
        client_id=d['client_id'], client_secret=d['client_secret']))
    m = ManagementClient(auth=auth)
    s = SchedulerClient(auth=auth, management_client=m)

    avant = m.get_credit_balance(ORG).spark_credits
    print(f'solde avant : {avant} Spark')

    upload = s.upload_job_input(file_path=fichier)
    prep = s.prepare_job(JobPreparationCreate(
        organization_id=ORG, backend_class_id=MACHINE, name=nom,
        upload_endpoint_id=upload, job_subcategory_id='math:oth',
        shots=1024, configuration_data={}, input_format='qasm'))
    res = s.wait_for_preparation(prep.id, timeout=300, interval=2.0)
    sel = s.choose_plan_and_priority(res, ExecutionPlanType.PUBLIC,
                                     QueuePriorityType.STANDARD)
    print(f'plan choisi : {sel.plan_name} / {sel.priority_name} = {sel.total_cost} Spark')
    if sel.total_cost > cout_max:
        print(f'REFUS : {sel.total_cost} > maximum autorise ({cout_max})')
        return 3

    job = s.create_job(JobCreate(
        job_preparation_id=prep.id,
        execution_plan_id=sel.execution_plan_id,
        queue_priority_id=sel.queue_priority_id,
        organization_id=ORG))
    print(f'job envoye : {job.id}  statut {job.status}')
    t0 = time.time()
    job = s.wait_for_job(job.id, timeout=2400, interval=5.0, verbose=True)
    print(f'statut final : {job.status}  ({time.time()-t0:.0f}s)')

    out = s.download_job_output(job)
    print('clefs de sortie :', list(out.keys()) if isinstance(out, dict) else type(out).__name__)

    apres = m.get_credit_balance(ORG).spark_credits
    print(f'solde apres : {apres} Spark  (debit {avant-apres})')

    rapport = {'job_id': job.id, 'nom': nom, 'statut': job.status,
               'plan': sel.plan_name, 'priorite': sel.priority_name,
               'cout': sel.total_cost, 'solde_avant': avant, 'solde_apres': apres,
               'sortie': out}
    chemin = f'resultats/tir-{int(time.time())}.json'
    json.dump(nettoie(rapport), open(chemin, 'w'), indent=2, default=str)
    print(f'rapport : {chemin}')
    print()
    print(json.dumps(nettoie(out), indent=2, default=str)[:2500])
    return 0


if __name__ == '__main__':
    sys.exit(main())
