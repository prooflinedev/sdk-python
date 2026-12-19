from enum import StrEnum


class LoadBalancerType(StrEnum):
    APPLICATION = "application"
    NETWORK = "network"

    def __str__(self) -> str:
        return str(self.value)
