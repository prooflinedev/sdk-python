from enum import StrEnum


class TokenKindType0(StrEnum):
    CI_JOB = "CI_JOB"
    CLI_DEVICE = "CLI_DEVICE"
    MCP_OAUTH = "MCP_OAUTH"
    ORGANIZATION = "ORGANIZATION"
    PERSONAL = "PERSONAL"

    def __str__(self) -> str:
        return str(self.value)
