from enum import StrEnum


class GateRequirementIngress(StrEnum):
    INGRESS_TRAFFIC_ALL = "INGRESS_TRAFFIC_ALL"
    INGRESS_TRAFFIC_INTERNAL_LOAD_BALANCER = "INGRESS_TRAFFIC_INTERNAL_LOAD_BALANCER"
    INGRESS_TRAFFIC_INTERNAL_ONLY = "INGRESS_TRAFFIC_INTERNAL_ONLY"

    def __str__(self) -> str:
        return str(self.value)
