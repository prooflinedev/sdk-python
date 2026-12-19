from enum import StrEnum


class GitlabConnection(StrEnum):
    CONNECTED = "CONNECTED"
    DISCONNECTED = "DISCONNECTED"
    NO_PROJECTS = "NO_PROJECTS"

    def __str__(self) -> str:
        return str(self.value)
