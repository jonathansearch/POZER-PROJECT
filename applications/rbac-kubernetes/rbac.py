#!/usr/bin/env python3
"""ratiss-applications : RBAC Kubernetes comme une couche.

Section de RATISS : les CONTRAINTES D'ACCES.
  - points    : les permissions (groupe, ressource, verbe)
  - polarites : accordee / non accordee
  - couche    : les roles et les liaisons
  - gel       : les permissions FORCEES par les liaisons
  - danger    : les permissions qui donnent le controle
  - revocation: le changement MINIMAL pour retirer une permission dangereuse

IMPORTANT : le RBAC Kubernetes est MONOTONE (il n'y a pas de "deny").
Il ne peut donc PAS etre contradictoire. La question n'est pas
« est-ce coherent ? » mais « qui peut faire quoi, et comment le retirer ? »
"""
import sys
import yaml

VERBES_DANGEREUX = {'*', 'escalate', 'bind', 'impersonate'}
RESSOURCES_SENSIBLES = {'secrets'}


def charge(chemin):
    with open(chemin, encoding='utf-8') as f:
        return [d for d in yaml.safe_load_all(f) if d]


def roles(docs):
    """name -> liste de regles (verbes, ressources, groupes, noms)."""
    out = {}
    for d in docs:
        if d.get('kind') not in ('ClusterRole', 'Role'):
            continue
        regles = []
        for r in d.get('rules') or []:
            regles.append({
                'verbes': r.get('verbs') or [],
                'ressources': r.get('resources') or [],
                'groupes': r.get('apiGroups') or [],
                'noms': r.get('resourceNames') or [],
            })
        out[d['metadata']['name']] = regles
    return out


def liaisons(docs):
    """liste de (sujet, role, genre, namespace)."""
    out = []
    for d in docs:
        if d.get('kind') not in ('ClusterRoleBinding', 'RoleBinding'):
            continue
        role = (d.get('roleRef') or {}).get('name')
        for s in d.get('subjects') or []:
            sujet = f"{s.get('kind')}:{s.get('namespace','')}/{s.get('name')}"
            out.append({
                'sujet': sujet,
                'role': role,
                'genre': d['kind'],
                'nom': d['metadata']['name'],
            })
    return out


def permissions(roles_, liaisons_):
    """sujet -> liste de (role, regle) accordee."""
    out = {}
    for l in liaisons_:
        for r in roles_.get(l['role'], []):
            out.setdefault(l['sujet'], []).append((l, r))
    return out


def dangereuse(regle):
    """Rend la raison si la regle est dangereuse, sinon None."""
    for v in regle['verbes']:
        if v in VERBES_DANGEREUX:
            return f'verbe {v}'
    for r in regle['ressources']:
        if r == '*':
            return 'ressource *'
    for g in regle['groupes']:
        if g == '*':
            return 'groupe *'
    for r in regle['ressources']:
        if r in RESSOURCES_SENSIBLES:
            for v in regle['verbes']:
                if v in ('get', 'list', 'watch'):
                    return f'lecture de {r}'
    return None


def resume(regle):
    noms = f" (noms: {', '.join(regle['noms'])})" if regle['noms'] else ''
    return (f"{'/'.join(regle['groupes']) or 'core'}:"
            f"{'/'.join(regle['ressources'])} "
            f"[{'/'.join(regle['verbes'])}]{noms}")


def analyse(chemin):
    docs = charge(chemin)
    r = roles(docs)
    l = liaisons(docs)
    p = permissions(r, l)
    return r, l, p


def rapport(chemin):
    r, l, p = analyse(chemin)
    lignes = [f'ANALYSE RBAC : {chemin}', '=' * 50,
              f'{len(r)} role(s), {len(l)} liaison(s), {len(p)} sujet(s)']
    if not p:
        lignes.append('\nAucune liaison : rien a analyser.')
        return '\n'.join(lignes)
    lignes.append('')
    lignes.append('SUJETS ET PERMISSIONS :')
    for sujet in sorted(p):
        lignes.append(f'  {sujet}')
        for liaison, regle in p[sujet]:
            lignes.append(f'      via {liaison["role"]} : {resume(regle)}')
    dangers = []
    for sujet in sorted(p):
        for liaison, regle in p[sujet]:
            raison = dangereuse(regle)
            if raison:
                dangers.append((sujet, liaison, regle, raison))
    lignes.append('')
    if not dangers:
        lignes.append('PERMISSIONS DANGEREUSES : aucune.')
        lignes.append('')
        lignes.append('Verdict : ce manifeste est correctement restreint.')
        return '\n'.join(lignes)
    lignes.append(f'PERMISSIONS DANGEREUSES : {len(dangers)}')
    for sujet, liaison, regle, raison in dangers:
        autres = [s for s in p if s != sujet and any(rl is regle for _, rl in p[s])]
        lignes.append(f'  - {sujet}')
        lignes.append(f'      {resume(regle)}   <-- {raison}')
        lignes.append(f'      via la liaison {liaison["nom"]} -> {liaison["role"]}')
        lignes.append(f'      retirer la liaison : affecte 1 sujet')
        lignes.append(f'      retirer la regle du role : affecte {1 + len(autres)} sujet(s)')
    return '\n'.join(lignes)


def main():
    fichiers = sys.argv[1:] or ['dashboard-recommended.yaml', 'base-rbac.yaml',
                                'standard-cluster-role.yaml', 'exemple-fautif.yaml']
    for f in fichiers:
        try:
            print(rapport(f))
        except FileNotFoundError:
            print(f'ANALYSE RBAC : {f}\n' + '=' * 50 + '\n  fichier absent')
        print('\n')


if __name__ == '__main__':
    main()
