"""Static checks, not Kubernetes API schema or deployment validation."""
from pathlib import Path
import yaml

root=Path(__file__).resolve().parents[1]
load=lambda name: yaml.safe_load((root/"kubernetes"/name).read_text())
ns,dep,svc=(load(x) for x in ("namespace.yaml","deployment.yaml","service.yaml"))
assert dep["metadata"]["namespace"]==svc["metadata"]["namespace"]==ns["metadata"]["name"]
template=dep["spec"]["template"]
assert dep["spec"]["selector"]["matchLabels"]==template["metadata"]["labels"]==svc["spec"]["selector"]
spec=template["spec"];container=spec["containers"][0]
assert spec["automountServiceAccountToken"] is False
assert spec["securityContext"]["runAsNonRoot"] is True
assert spec["securityContext"]["seccompProfile"]["type"]=="RuntimeDefault"
assert container["securityContext"]["readOnlyRootFilesystem"] is True
assert container["securityContext"]["allowPrivilegeEscalation"] is False
assert container["securityContext"]["capabilities"]["drop"]==["ALL"]
assert svc["spec"]["type"]=="ClusterIP"
assert container["readinessProbe"]["httpGet"]["path"]=="/readyz"
assert container["livenessProbe"]["httpGet"]["path"]=="/healthz"
assert container["ports"][0]["name"]==svc["spec"]["ports"][0]["targetPort"]
compose=yaml.safe_load((root/"compose.yaml").read_text())["services"]["app"]
assert compose["ports"]==["127.0.0.1:8080:8080"]
assert compose["read_only"] is True and compose["cap_drop"]==["ALL"]
print("Manifest and Compose consistency checks passed.")
