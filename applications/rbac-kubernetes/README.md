# RBAC Kubernetes — la section **contrôle d'accès**

> Une section de RATISS. Les points sont des **permissions** `(groupe, ressource, verbe)`, les
> polarités *accordée / non accordée*, la couche est faite des **rôles et des liaisons**.
> Voir `../../langue/README.md` pour la langue entière.

**Pour qui** : équipes plateforme, sécurité, SRE.
**Le problème réel** : *« qui peut lire mes secrets, et quel est le plus petit changement pour
l'empêcher ? »*

---

## Le fait qui change la question

> **Le RBAC Kubernetes est MONOTONE : il n'y a pas de `deny`.**

Donc il **ne peut pas être contradictoire**. La question de la section « règles métier » — *« la
base est-elle cohérente ? »* — **ne s'applique pas ici**.

Ce n'est pas un échec de la langue : c'est le **principe sectionnel** qui joue. Dans cette section,
les trois outils deviennent :

| outil de la langue | ici |
|---|---|
| **gel** | les permissions **forcées** par les liaisons |
| **bord d'impossibilité** | **inexistant** (pas de `deny`) |
| **ensemble minimal** | la **révocation minimale** : quelle liaison retirer |

> **La même langue, et elle dit elle-même que le bord n'existe pas dans cette section.**

## Le résultat : trois vrais manifestes, zéro faux positif

| fichier | source | dangereuses |
|---|---|---|
| `dashboard-recommended.yaml` | kubernetes/dashboard v2.7.0 | **0** |
| `base-rbac.yaml` | kubernetes-sigs/metrics-server | **0** |
| `standard-cluster-role.yaml` | kubernetes/kube-state-metrics | **0** |
| `exemple-fautif.yaml` | **fixture de test** (pas un fichier réel) | **3** |

**Les trois manifestes réels sont correctement restreints** — l'analyseur ne produit **aucun faux
positif**. C'est la qualité la plus importante d'un scanner : **il ne crie pas au loup.**

Et sur la fixture, il trouve les trois sur-permissions, avec **les deux options de révocation** :

```text
  - ServiceAccount:prod/robot
      *:* [*]   <-- verbe *
      via la liaison trop-permissif -> trop-permissif
      retirer la liaison : affecte 1 sujet
      retirer la regle du role : affecte 1 sujet(s)

  - ServiceAccount:prod/robot
      core:secrets [get/list/watch]   <-- lecture de secrets
      via la liaison lecteur-secrets -> lecteur-secrets
      retirer la liaison : affecte 1 sujet
      retirer la regle du role : affecte 2 sujet(s)
```

**Le choix est explicite** : retirer la liaison ne touche **qu'un** sujet ; retirer la règle du rôle
touche **tous** ceux qui le portent. **L'outil ne décide pas à ta place : il chiffre les deux.**

## Ce que l'analyseur regarde

| motif | pourquoi c'est dangereux |
|---|---|
| `verbs: ["*"]` | tout faire |
| `resources: ["*"]` | sur tout |
| `apiGroups: ["*"]` | partout |
| `verbs: [escalate, bind, impersonate]` | **prendre le contrôle** d'un autre compte |
| `resources: [secrets]` + `get/list/watch` | **lire tous les mots de passe du cluster** |

## Ce que la section apporte à la langue

| constat | conséquence |
|---|---|
| le RBAC est **monotone** | **pas de bord d'impossibilité** : la langue le dit, elle ne force pas |
| la révocation est un **choix à deux branches** | liaison (1 sujet) vs règle (tous) |
| **zéro faux positif sur trois vrais fichiers** | la mesure est **fiable**, pas bruyante |

> **Une langue qui sait dire « ici il n'y a pas de bord » vaut mieux qu'une langue qui en invente un.**

## Fichiers

| fichier | rôle |
|---|---|
| `rbac.py` | lecture YAML, rôles, liaisons, permissions, détection, révocation |
| `dashboard-recommended.yaml` | **vrai** manifeste (kubernetes/dashboard) |
| `base-rbac.yaml` | **vrai** manifeste (metrics-server) |
| `standard-cluster-role.yaml` | **vrai** manifeste (kube-state-metrics) |
| `exemple-fautif.yaml` | **fixture** écrite pour tester la détection |
| `resultats/ANALYSE.txt` | la sortie complète sur les quatre |

## Limites

- **pas d'agrégation de rôles** (`aggregationRule`) : les rôles agrégés ne sont pas encore résolus ;
- **pas de `resourceNames` croisés** avec les noms réellement déployés ;
- **pas de `RoleBinding` en namespace** vs `ClusterRoleBinding` : la portée n'est pas encore modélisée ;
- la liste des motifs « dangereux » est **une opinion**, pas une vérité — elle doit être réglée par
  l'équipe sécurité.

## Ce qui reste à faire

| étape | état |
|---|---|
| résoudre `aggregationRule` | ⏳ |
| modéliser la portée (namespace vs cluster) | ⏳ |
| passer sur un **cluster réel** (`kubectl get clusterrole -o yaml`) | ⏳ |
| sortie SARIF pour l'intégration CI | ⏳ |
