from enum import StrEnum


class GateRequirementPlatformTier(StrEnum):
    PLATFORM_ADMIN = "platform_admin"
    SUPERADMIN = "superadmin"

    def __str__(self) -> str:
        return str(self.value)
