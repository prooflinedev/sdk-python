from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.evidence_kind import EvidenceKind

if TYPE_CHECKING:
    from ..models.aws_scope import AwsScope


T = TypeVar("T", bound="OnboardingCloud")


@_attrs_define
class OnboardingCloud:
    """The cloud evidence one environment declares, as a set.

    A set rather than a choice: an environment can read AWS and Google Cloud
    at once, and monshi-demo reads Google Cloud and no AWS at all. A
    declaration with both lists empty is the explicit answer that this
    environment has no cloud evidence; the question being unanswered is the
    absent `cloud` field, not an empty declaration.

       Attributes:
           aws (list[AwsScope]): Zero or more AWS accounts, each with the resources this environment
                reads from it.
           google_cloud (list[EvidenceKind]): The Google Cloud evidence this environment means to read. A Google
                Cloud connection belongs to one environment and cannot exist before
                the environment does, so the draft declares the kinds and the
                saved environment enrolls them from its own Setup tab.
    """

    aws: list[AwsScope]
    google_cloud: list[EvidenceKind]

    def to_dict(self) -> dict[str, Any]:
        aws = []
        for aws_item_data in self.aws:
            aws_item = aws_item_data.to_dict()
            aws.append(aws_item)

        google_cloud = []
        for google_cloud_item_data in self.google_cloud:
            google_cloud_item = google_cloud_item_data.value
            google_cloud.append(google_cloud_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "aws": aws,
                "google_cloud": google_cloud,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.aws_scope import AwsScope  # noqa: PLC0415

        d = dict(src_dict)
        aws = []
        _aws = d.pop("aws")
        for aws_item_data in _aws:
            aws_item = AwsScope.from_dict(aws_item_data)

            aws.append(aws_item)

        google_cloud = []
        _google_cloud = d.pop("google_cloud")
        for google_cloud_item_data in _google_cloud:
            google_cloud_item = EvidenceKind(google_cloud_item_data)

            google_cloud.append(google_cloud_item)

        onboarding_cloud = cls(
            aws=aws,
            google_cloud=google_cloud,
        )

        return onboarding_cloud
