from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="RecordSetupPlanPullRequest")


@_attrs_define
class RecordSetupPlanPullRequest:
    """
    Attributes:
        url (str): The full HTTPS address of the pull request, or of the merge request on GitLab.
    """

    url: str

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "url": url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url")

        record_setup_plan_pull_request = cls(
            url=url,
        )

        return record_setup_plan_pull_request
