from enum import StrEnum


class LoadBalancerScheme(StrEnum):
    INTERNAL = "internal"
    INTERNET_FACING = "internet-facing"

    def __str__(self) -> str:
        return str(self.value)
