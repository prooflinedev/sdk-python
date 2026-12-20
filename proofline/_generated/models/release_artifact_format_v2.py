from enum import StrEnum


class ReleaseArtifactFormatV2(StrEnum):
    APPLICATION_RELEASE = "APPLICATION_RELEASE"
    RELEASE_SET = "RELEASE_SET"

    def __str__(self) -> str:
        return str(self.value)
