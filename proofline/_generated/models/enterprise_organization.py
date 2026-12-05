from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.organization_source import OrganizationSource


T = TypeVar("T", bound="EnterpriseOrganization")


@_attrs_define
class EnterpriseOrganization:
    """One organization of an enterprise in API v2, with provider-neutral
    identity. An invitation names only the organization: the enterprise reads
    nothing of it before its owner accepts.

       Attributes:
           invited_at (datetime.datetime):
           link_id (UUID):
           organization_id (UUID):
           status (Literal['invited'] | Literal['linked']): Where an organization stands with its enterprise in API v2.
           accepted_at (datetime.datetime | None | Unset): When the owner accepted the link. Absent for an invitation.
           display_name (None | str | Unset): Absent for an invitation, or when the organization sets none.
           namespace (None | str | Unset): The namespace on the source host, including any parent groups. Absent
                for an invitation.
           source (None | OrganizationSource | Unset): The organization's source provider and host. Absent for an
               invitation.
           accepted_settings_revision (int | None | Unset): The enterprise settings revision whose locks the owner accepted
               with
                the link; 0 when the enterprise had saved none. Absent for an
                invitation and for a link accepted before Proofline recorded lock
                consent.
    """

    invited_at: datetime.datetime
    link_id: UUID
    organization_id: UUID
    status: Literal["invited"] | Literal["linked"]
    accepted_at: datetime.datetime | None | Unset = UNSET
    display_name: None | str | Unset = UNSET
    namespace: None | str | Unset = UNSET
    source: None | OrganizationSource | Unset = UNSET
    accepted_settings_revision: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.organization_source import OrganizationSource  # noqa: PLC0415

        invited_at = self.invited_at.isoformat()

        link_id = str(self.link_id)

        organization_id = str(self.organization_id)

        status: Literal["invited"] | Literal["linked"]
        status = self.status

        accepted_at: None | str | Unset
        if isinstance(self.accepted_at, Unset):
            accepted_at = UNSET
        elif isinstance(self.accepted_at, datetime.datetime):
            accepted_at = self.accepted_at.isoformat()
        else:
            accepted_at = self.accepted_at

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        namespace: None | str | Unset
        if isinstance(self.namespace, Unset):
            namespace = UNSET
        else:
            namespace = self.namespace

        source: dict[str, Any] | None | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        elif isinstance(self.source, OrganizationSource):
            source = self.source.to_dict()
        else:
            source = self.source

        accepted_settings_revision: int | None | Unset
        if isinstance(self.accepted_settings_revision, Unset):
            accepted_settings_revision = UNSET
        else:
            accepted_settings_revision = self.accepted_settings_revision

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "invited_at": invited_at,
                "link_id": link_id,
                "organization_id": organization_id,
                "status": status,
            }
        )
        if accepted_at is not UNSET:
            field_dict["accepted_at"] = accepted_at
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if namespace is not UNSET:
            field_dict["namespace"] = namespace
        if source is not UNSET:
            field_dict["source"] = source
        if accepted_settings_revision is not UNSET:
            field_dict["accepted_settings_revision"] = accepted_settings_revision

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.organization_source import OrganizationSource  # noqa: PLC0415

        d = dict(src_dict)
        invited_at = datetime.datetime.fromisoformat(d.pop("invited_at"))

        link_id = UUID(d.pop("link_id"))

        organization_id = UUID(d.pop("organization_id"))

        def _parse_status(data: object) -> Literal["invited"] | Literal["linked"]:
            try:
                if not (type(data) is str and data == "linked"):
                    raise TypeError()
                componentsschemas_enterprise_organization_status_type_0 = cast(
                    Literal["linked"], data
                )
                if componentsschemas_enterprise_organization_status_type_0 != "linked":
                    raise ValueError(
                        f"/components/schemas/EnterpriseOrganizationStatus_type_0 must match const 'linked', got '{componentsschemas_enterprise_organization_status_type_0}'"
                    )
                return componentsschemas_enterprise_organization_status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "invited"):
                raise TypeError()
            componentsschemas_enterprise_organization_status_type_1 = cast(Literal["invited"], data)
            if componentsschemas_enterprise_organization_status_type_1 != "invited":
                raise ValueError(
                    f"/components/schemas/EnterpriseOrganizationStatus_type_1 must match const 'invited', got '{componentsschemas_enterprise_organization_status_type_1}'"
                )
            return componentsschemas_enterprise_organization_status_type_1

        status = _parse_status(d.pop("status"))

        def _parse_accepted_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                accepted_at_type_0 = datetime.datetime.fromisoformat(data)

                return accepted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        accepted_at = _parse_accepted_at(d.pop("accepted_at", UNSET))

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("display_name", UNSET))

        def _parse_namespace(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        namespace = _parse_namespace(d.pop("namespace", UNSET))

        def _parse_source(data: object) -> None | OrganizationSource | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                source_type_0 = OrganizationSource.from_dict(data)

                return source_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OrganizationSource | Unset, data)

        source = _parse_source(d.pop("source", UNSET))

        def _parse_accepted_settings_revision(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        accepted_settings_revision = _parse_accepted_settings_revision(
            d.pop("accepted_settings_revision", UNSET)
        )

        enterprise_organization = cls(
            invited_at=invited_at,
            link_id=link_id,
            organization_id=organization_id,
            status=status,
            accepted_at=accepted_at,
            display_name=display_name,
            namespace=namespace,
            source=source,
            accepted_settings_revision=accepted_settings_revision,
        )

        enterprise_organization.additional_properties = d
        return enterprise_organization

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
