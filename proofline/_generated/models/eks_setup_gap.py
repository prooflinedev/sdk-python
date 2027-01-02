from enum import StrEnum


class EksSetupGap(StrEnum):
    ACCESS_ENTRIES_UNSUPPORTED = "access_entries_unsupported"
    ACCESS_ENTRY_MISSING = "access_entry_missing"
    CLUSTER_NOT_FOUND = "cluster_not_found"
    DESCRIBE_DENIED = "describe_denied"
    ENDPOINT_PRIVATE = "endpoint_private"
    ENDPOINT_RESTRICTED = "endpoint_restricted"
    IDENTITY_DENIED = "identity_denied"
    PERMISSION_DENIED = "permission_denied"

    def __str__(self) -> str:
        return str(self.value)
