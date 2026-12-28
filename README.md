# Cloud & DevOps Lab | Redha Ferdi

<!-- pinkred:identity:start -->
**pinkred Cloud & DevOps Lab — Redha Ferdi**

*Architecture cloud hybride · Infrastructure as Code & DevSecOps*
<!-- pinkred:identity:end -->

Azure • AWS • Google Cloud • Docker • Kubernetes • Terraform • CI/CD

Laboratoire de démonstration consacré à la conteneurisation, l'Infrastructure as Code, la sécurité opérationnelle et les pratiques BUILD & RUN. Il illustre une démarche technique en complément de mon expérience professionnelle d'infrastructure et de mes formations cloud.

## Architecture de référence

```mermaid
flowchart LR
  G[Git] --> CI[Tests et validation IaC]
  CI --> IMG[Image OCI]
  IMG --> K8S[Déploiement Kubernetes]
  K8S --> SVC[Service ClusterIP]
  SVC --> H[API de santé]
  TF[Terraform] --> AZ[Azure VNet]
  TF --> AWS[AWS VPC]
  TF --> GCP[GCP VPC]
```

Le déploiement Kubernetes est local ; les trois exemples de réseau cloud sont indépendants et ne sont pas interconnectés. Aucun compte, abonnement, réseau d'entreprise ou détail confidentiel n'est utilisé.

## Contenu

| Ressource | Objectif |
|---|---|
| [API Python](app/) | Endpoints de santé, disponibilité et version |
| [Dockerfile](Dockerfile) / [Compose](compose.yaml) | Conteneur non root, système de fichiers en lecture seule |
| [Kubernetes](kubernetes/) | Déploiement, sondes, ressources et service interne |
| [Terraform local](terraform/local/) | Exemple IaC sans fournisseur cloud ni coût |
| [Azure](terraform/azure/) | Resource Group, réseau virtuel et sous-réseau |
| [AWS](terraform/aws/) | VPC et sous-réseau sans adresse publique automatique |
| [GCP](terraform/gcp/) | VPC personnalisé et sous-réseau régional |
| [Guide d'exploitation](docs/operations.md) | Déploiement local, sécurité, contrôle des coûts |
| [Comparaison cloud](docs/multicloud.md) | Services, gouvernance et choix d'architecture |

## Démarrer sans installation de dépendances

```bash
python app/server.py
# Dans un autre terminal : curl http://127.0.0.1:8080/healthz
python -m unittest discover -s tests -v
```

## Docker

```bash
docker compose up --build -d
curl http://127.0.0.1:8080/readyz
docker compose down
```

## Terraform : validation uniquement

```bash
cd terraform/local
terraform init -backend=false
terraform validate
terraform plan -out=local.tfplan
```

Les trois exemples cloud sont à examiner et valider séparément. Ne pas lancer `apply` sur un abonnement réel sans validation, budget, périmètre et autorisations. L'initialisation des fournisseurs externes télécharge leurs plugins ; elle nécessite Internet, mais ne provisionne aucune ressource.

## Statut de validation

Les tests Python et les vérifications statiques des manifestes sont exécutés localement. Docker, Kubernetes et Terraform n'étant pas présents dans l'environnement de création, aucun build de conteneur ni déploiement cloud/Kubernetes n'a été exécuté ici. Les workflows GitHub Actions proposent des vérifications supplémentaires ; ils n'appliquent aucun plan Terraform.

Ce dépôt est un laboratoire pédagogique original, pas une preuve de mise en production cloud ni une architecture certifiée. Les choix de versions et de taille sont des hypothèses de démonstration.

<!-- pinkred:signature:start -->
Projet personnel de démonstration technique, développé dans le cadre de ma veille technologique et de ma démarche d'amélioration continue. Les scénarios sont documentés et validés dans un environnement de laboratoire contrôlé.

La validation porte exclusivement sur les scénarios explicitement testés ; les limites, prérequis et éléments non testés restent indiqués dans la documentation.

**Redha Ferdi — Infrastructure & Operations / IT Architecture / Cybersecurity**

**Redha Ferdi | pinkred**
<!-- pinkred:signature:end -->
