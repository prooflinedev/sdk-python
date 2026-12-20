from enum import StrEnum


class EvidenceKind(StrEnum):
    GCP_ARTIFACT_REGISTRY = "GCP_ARTIFACT_REGISTRY"
    GCP_CLOUD_BUILD = "GCP_CLOUD_BUILD"
    GCP_CLOUD_RUN = "GCP_CLOUD_RUN"
    GCP_CLOUD_SQL = "GCP_CLOUD_SQL"
    GCP_COMPUTE_ENGINE = "GCP_COMPUTE_ENGINE"
    GCP_GKE = "GCP_GKE"
    GCP_PUBSUB = "GCP_PUBSUB"
    GCP_TERRAFORM_STATE_GCS = "GCP_TERRAFORM_STATE_GCS"

    def __str__(self) -> str:
        return str(self.value)
