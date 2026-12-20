from enum import StrEnum


class ApiScopeType0(StrEnum):
    ANALYTICSREAD = "analytics:read"
    FINDINGSREAD = "findings:read"
    GUIDANCEREAD = "guidance:read"
    REVIEWSREAD = "reviews:read"
    REVIEWSREQUEST = "reviews:request"
    REVIEWSRERUN = "reviews:rerun"

    def __str__(self) -> str:
        return str(self.value)
