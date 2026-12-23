from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReviewShippedRollbackDeploy")


@_attrs_define
class ReviewShippedRollbackDeploy:
    """One deploy a rollback names.

    Attributes:
        deployed_commit (str): The commit that deploy ran.
        landed_at (datetime.datetime): When its last deployment first succeeded, or its AWS run ended.
        console_url (None | str | Unset): The deploy's console page. Absent when the environment holds no page
             of that deploy.
    """

    deployed_commit: str
    landed_at: datetime.datetime
    console_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deployed_commit = self.deployed_commit

        landed_at = self.landed_at.isoformat()

        console_url: None | str | Unset
        if isinstance(self.console_url, Unset):
            console_url = UNSET
        else:
            console_url = self.console_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deployed_commit": deployed_commit,
                "landed_at": landed_at,
            }
        )
        if console_url is not UNSET:
            field_dict["console_url"] = console_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        deployed_commit = d.pop("deployed_commit")

        landed_at = datetime.datetime.fromisoformat(d.pop("landed_at"))

        def _parse_console_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        console_url = _parse_console_url(d.pop("console_url", UNSET))

        review_shipped_rollback_deploy = cls(
            deployed_commit=deployed_commit,
            landed_at=landed_at,
            console_url=console_url,
        )

        review_shipped_rollback_deploy.additional_properties = d
        return review_shipped_rollback_deploy

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
