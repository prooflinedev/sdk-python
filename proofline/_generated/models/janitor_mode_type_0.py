from enum import StrEnum


class JanitorModeType0(StrEnum):
    LIVE = "live"
    OFF = "off"

    def __str__(self) -> str:
        return str(self.value)
