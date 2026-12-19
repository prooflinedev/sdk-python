from enum import StrEnum


class DeploySignalStatistic(StrEnum):
    ALIGN_COUNT = "ALIGN_COUNT"
    ALIGN_MAX = "ALIGN_MAX"
    ALIGN_MEAN = "ALIGN_MEAN"
    ALIGN_MIN = "ALIGN_MIN"
    ALIGN_PERCENTILE_95 = "ALIGN_PERCENTILE_95"
    ALIGN_SUM = "ALIGN_SUM"

    def __str__(self) -> str:
        return str(self.value)
