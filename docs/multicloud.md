# Comparaison des concepts cloud

| Besoin | Azure | AWS | Google Cloud |
|---|---|---|---|
| Périmètre administratif | Subscription / Resource Group | Account | Project |
| Réseau | Virtual Network | Virtual Private Cloud | Virtual Private Cloud |
| Identité | Entra ID et Azure RBAC | IAM | Cloud IAM |
| Conteneurs managés | AKS | EKS | GKE |
| Stockage objet | Blob Storage | S3 | Cloud Storage |
| Supervision et journaux | Azure Monitor | CloudWatch | Cloud Monitoring / Logging |
| Gouvernance | Azure Policy | Organizations et SCP | Organization Policy |

Les concepts sont comparables mais leurs périmètres et modèles de sécurité ne sont pas identiques. Une plateforme multi-cloud nécessite une analyse du routage, IAM, résidence des données, coûts, exploitation et dépendances. Les dénominations ne constituent pas une affirmation de maîtrise ou de certification sur tous les services.

## Documentation officielle
- [AzureRM provider](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs)
- [AWS provider](https://registry.terraform.io/providers/hashicorp/aws/latest/docs)
- [Google provider](https://registry.terraform.io/providers/hashicorp/google/latest/docs)
- [Kubernetes security context](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/)
- [Terraform documentation](https://developer.hashicorp.com/terraform/docs)
