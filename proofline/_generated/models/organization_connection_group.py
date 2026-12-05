from enum import StrEnum


class OrganizationConnectionGroup(StrEnum):
    CLOUDS = "clouds"
    CODE = "code"
    ERRORS = "errors"
    MESSAGES = "messages"
    TICKETS = "tickets"

    def __str__(self) -> str:
        return str(self.value)
