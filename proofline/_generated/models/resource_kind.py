from enum import StrEnum


class ResourceKind(StrEnum):
    AWS = "aws"
    CLOUDFLARE = "cloudflare"
    ENVIRONMENT = "environment"
    GCP = "gcp"
    REPOSITORY = "repository"
    VERCEL = "vercel"

    def __str__(self) -> str:
        return str(self.value)
