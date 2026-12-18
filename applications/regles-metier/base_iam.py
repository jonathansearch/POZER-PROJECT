#!/usr/bin/env python3
"""Une base IAM realiste : roles, heritage, permissions, restrictions, utilisateurs.

Cout des corrections : retirer une AFFECTATION utilisateur coute 1 ;
toucher une REGLE de role coute 10. L'audit doit preferer le moins cher.
"""
from regles import si, exclut, fait, rapport_audit

ROLES = {
    'lecteur': ['lire'],
    'editeur': ['lire', 'ecrire'],
    'admin': ['lire', 'ecrire', 'supprimer'],
    'prestataire': ['lire'],
    'auditeur': ['lire', 'exporter'],
}

INTERDITS = {
    'prestataire': ['ecrire', 'supprimer'],
    'auditeur': ['ecrire'],
}

UTILISATEURS = {
    'Alice': ['admin', 'prestataire'],
    'Bob': ['editeur', 'auditeur'],
    'Chloe': ['lecteur'],
}


def construit():
    regles = []
    k = 1
    for role, perms in ROLES.items():
        for p in perms:
            regles.append(si([role], p, k, f'{role} -> {p}', poids=10))
            k += 1
    for role, perms in INTERDITS.items():
        for p in perms:
            regles.append(si([role], f'non_{p}', k, f'{role} -> interdit {p}', poids=10))
            k += 1
    for p in {p for perms in ROLES.values() for p in perms}:
        regles.append(exclut(p, f'non_{p}', k, f'{p} et non_{p} incompatibles', poids=10))
        k += 1
    for user, roles in UTILISATEURS.items():
        for role in roles:
            regles.append(fait(f'{user}_{role}', k, texte=f'{user} a le role {role}', poids=1))
            regles.append(si([f'{user}_{role}'], role, k + 1000,
                             f'{user}_{role} -> {role}', poids=10))
            k += 1
    return regles


def main():
    regles = construit()
    print(rapport_audit(regles))


if __name__ == '__main__':
    main()
