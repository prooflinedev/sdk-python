from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.aws_organizations_reader_probe_state import AwsOrganizationsReaderProbeState
from ..types import UNSET, Unset

T = TypeVar("T", bound="AwsOrganizationsReaderView")


@_attrs_define
class AwsOrganizationsReaderView:
    """
    Attributes:
        aws_organization_id (str):
        management_account_id (str):
        probe_state (AwsOrganizationsReaderProbeState):
        reader_account_id (str):
        checked_at (datetime.datetime | None | Unset):
    """

    aws_organization_id: str
    management_account_id: str
    probe_state: AwsOrganizationsReaderProbeState
    reader_account_id: str
    checked_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        aws_organization_id = self.aws_organization_id

        management_account_id = self.management_account_id

        probe_state = self.probe_state.value

        reader_account_id = self.reader_account_id

        checked_at: None | str | Unset
        if isinstance(self.checked_at, Unset):
            checked_at = UNSET
        elif isinstance(self.checked_at, datetime.datetime):
            checked_at = self.checked_at.isoformat()
        else:
            checked_at = self.checked_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "aws_organization_id": aws_organization_id,
                "management_account_id": management_account_id,
                "probe_state": probe_state,
                "reader_account_id": reader_account_id,
            }
        )
        if checked_at is not UNSET:
            field_dict["checked_at"] = checked_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        aws_organization_id = d.pop("aws_organization_id")

        management_account_id = d.pop("management_account_id")

        probe_state = AwsOrganizationsReaderProbeState(d.pop("probe_state"))

        reader_account_id = d.pop("reader_account_id")

        def _parse_checked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checked_at_type_0 = datetime.datetime.fromisoformat(data)

                return checked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        checked_at = _parse_checked_at(d.pop("checked_at", UNSET))

        aws_organizations_reader_view = cls(
            aws_organization_id=aws_organization_id,
            management_account_id=management_account_id,
            probe_state=probe_state,
            reader_account_id=reader_account_id,
            checked_at=checked_at,
        )

        aws_organizations_reader_view.additional_properties = d
        return aws_organizations_reader_view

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
