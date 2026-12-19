from enum import StrEnum


class GateRequirementKeyBinding(StrEnum):
    ENVIRONMENT = "environment"
    PLAIN = "plain"
    SECRETS_MANAGER = "secrets-manager"
    SECRET_MANAGER = "secret-manager"
    SSM_PARAMETER = "ssm-parameter"

    def __str__(self) -> str:
        return str(self.value)
