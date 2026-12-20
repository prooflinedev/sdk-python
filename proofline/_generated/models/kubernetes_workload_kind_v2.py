from enum import StrEnum


class KubernetesWorkloadKindV2(StrEnum):
    DAEMONSET = "DaemonSet"
    DEPLOYMENT = "Deployment"
    STATEFULSET = "StatefulSet"

    def __str__(self) -> str:
        return str(self.value)
