from enum import StrEnum


class ReviewedChangeKind(StrEnum):
    MERGE_REQUEST = "MERGE_REQUEST"
    PULL_REQUEST = "PULL_REQUEST"

    def __str__(self) -> str:
        return str(self.value)
