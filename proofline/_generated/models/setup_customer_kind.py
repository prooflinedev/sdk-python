from enum import StrEnum


class SetupCustomerKind(StrEnum):
    AWS_INVENTORY_DECLINED = "aws_inventory_declined"
    CLOUD_LATER = "cloud_later"
    DEPLOYMENTS_ONLY = "deployments_only"
    MIXED_HOSTING = "mixed_hosting"
    SUPPORTED_CLOUD = "supported_cloud"
    UNSUPPORTED_HOST_OR_NONE = "unsupported_host_or_none"
    UNSUPPORTED_SOURCE_HOST = "unsupported_source_host"

    def __str__(self) -> str:
        return str(self.value)
