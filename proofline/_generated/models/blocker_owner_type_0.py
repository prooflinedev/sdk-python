from enum import StrEnum


class BlockerOwnerType0(StrEnum):
    AWS_ADMIN = "AWS_ADMIN"
    CUSTOMER_ADMIN = "CUSTOMER_ADMIN"
    GITHUB_OWNER = "GITHUB_OWNER"

    def __str__(self) -> str:
        return str(self.value)
