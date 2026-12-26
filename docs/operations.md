# Guide de déploiement et exploitation

## Kubernetes local

Prévoir un cluster de test dédié (par exemple kind), Docker et kubectl. Vérifier le contexte avant toute commande. Le manifeste utilise une image locale, ne contacte pas de registre et n'expose aucun service externe.

```bash
docker build -t cloud-devops-lab:local .
# Avec un cluster kind de laboratoire nommé devops-lab :
kind load docker-image cloud-devops-lab:local --name devops-lab
kubectl config current-context
kubectl --context kind-devops-lab apply -f kubernetes/namespace.yaml
kubectl --context kind-devops-lab apply -f kubernetes/deployment.yaml -f kubernetes/service.yaml
kubectl --context kind-devops-lab -n cloud-devops-lab rollout status deployment/demo-app
kubectl --context kind-devops-lab -n cloud-devops-lab port-forward svc/demo-app 8080:8080
```

Depuis un autre terminal, consulter localhost:8080/readyz. Pour nettoyer **uniquement ce laboratoire dédié** après contrôle du contexte et du périmètre :

```bash
kubectl --context kind-devops-lab delete namespace cloud-devops-lab
```

Ne pas exécuter ces commandes sur un cluster d'entreprise sans procédure de changement et autorisation. Deux réplicas sur un cluster local ne constituent pas une preuve de haute disponibilité multisite.

## Principes de sécurité
- Le service tourne sans privilège root, sans capacités Linux ajoutées et sans jeton Kubernetes.
- Les sondes vérifient l'état de la petite API ; elles ne vérifient aucun service métier externe.
- Répliquer les contrôles selon la criticité : NetworkPolicy adaptée au CNI, RBAC, TLS, audit, scanning d'image et SBOM, signature, registry privé.
- L'image de base versionnée par tag doit être épinglée à un digest et revue régulièrement avant une utilisation en production.
- Aucun secret dans le dépôt ; utiliser une identité dédiée et des identifiants courts selon le fournisseur.

## Terraform et coût
- `terraform init -backend=false`, puis `terraform validate` dans chaque dossier séparément.
- Pour un plan cloud, sélectionner explicitement le compte/projet de laboratoire et l'identité autorisée ; vérifier les politiques et le coût avec les outils du fournisseur. Les réseaux seuls n'incluent ni VM, ni Kubernetes managé, ni passerelle NAT, ni load balancer.
- Aucun fournisseur n'est interconnecté avec un autre dans ce dépôt. Les configurations illustrent la topologie réseau, pas un environnement totalement isolé ou durci.
- Ne pas partager les états Terraform ni fichiers de plan. En production, choisir un backend distant sécurisé avec verrouillage et contrôle d'accès ; ne pas versionner de credentials.
- Après revue, conserver les fichiers de verrouillage de fournisseurs approuvés dans le dépôt réel. Les exemples n'ont pas de lockfile généré localement.
