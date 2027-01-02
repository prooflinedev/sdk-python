from enum import StrEnum


class PlanInstaller(StrEnum):
    CLOUDFORMATION = "cloudformation"
    SCRIPT = "script"
    TERRAFORM = "terraform"

    def __str__(self) -> str:
        return str(self.value)
