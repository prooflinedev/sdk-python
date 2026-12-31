from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cloud_connection_provider import CloudConnectionProvider
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.setup_diagnosis import SetupDiagnosis


T = TypeVar("T", bound="LinkedCloudConnection")


@_attrs_define
class LinkedCloudConnection:
    """
    Attributes:
        account_id (str): AWS account ID, GCP project ID, or Azure subscription UUID.
        id (UUID):
        provider (CloudConnectionProvider):
        status (str):
        display_name (None | str | Unset):
        diagnosis (None | SetupDiagnosis | Unset): Structured reason, sentence, fix, actor and retry timing when this
             connection is failing, refused, pending or degraded.
    """

    account_id: str
    id: UUID
    provider: CloudConnectionProvider
    status: str
    display_name: None | str | Unset = UNSET
    diagnosis: None | SetupDiagnosis | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.setup_diagnosis import SetupDiagnosis  # noqa: PLC0415

        account_id = self.account_id

        id = str(self.id)

        provider = self.provider.value

        status = self.status

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        diagnosis: dict[str, Any] | None | Unset
        if isinstance(self.diagnosis, Unset):
            diagnosis = UNSET
        elif isinstance(self.diagnosis, SetupDiagnosis):
            diagnosis = self.diagnosis.to_dict()
        else:
            diagnosis = self.diagnosis

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_id": account_id,
                "id": id,
                "provider": provider,
                "status": status,
            }
        )
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if diagnosis is not UNSET:
            field_dict["diagnosis"] = diagnosis

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.setup_diagnosis import SetupDiagnosis  # noqa: PLC0415

        d = dict(src_dict)
        account_id = d.pop("account_id")

        id = UUID(d.pop("id"))

        provider = CloudConnectionProvider(d.pop("provider"))

        status = d.pop("status")

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("display_name", UNSET))

        def _parse_diagnosis(data: object) -> None | SetupDiagnosis | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                diagnosis_type_0 = SetupDiagnosis.from_dict(data)

                return diagnosis_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SetupDiagnosis | Unset, data)

        diagnosis = _parse_diagnosis(d.pop("diagnosis", UNSET))

        linked_cloud_connection = cls(
            account_id=account_id,
            id=id,
            provider=provider,
            status=status,
            display_name=display_name,
            diagnosis=diagnosis,
        )

        linked_cloud_connection.additional_properties = d
        return linked_cloud_connection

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
