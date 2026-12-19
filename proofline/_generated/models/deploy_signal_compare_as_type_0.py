from enum import StrEnum


class DeploySignalCompareAsType0(StrEnum):
    SHARE_OF_REQUESTS = "SHARE_OF_REQUESTS"

    def __str__(self) -> str:
        return str(self.value)
