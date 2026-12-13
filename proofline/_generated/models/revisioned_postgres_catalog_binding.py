from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.postgres_catalog_binding_upload_type_0 import PostgresCatalogBindingUploadType0
    from ..models.postgres_catalog_binding_upload_type_1 import PostgresCatalogBindingUploadType1
    from ..models.postgres_catalog_binding_upload_type_2 import PostgresCatalogBindingUploadType2
    from ..models.postgres_catalog_connection_demand import PostgresCatalogConnectionDemand


T = TypeVar("T", bound="RevisionedPostgresCatalogBinding")


@_attrs_define
class RevisionedPostgresCatalogBinding:
    """
    Attributes:
        branch (str):
        created_at (datetime.datetime):
        id (UUID): What the workflow passes to `proofline postgres-catalog upload --binding`.
        repository_id (UUID):
        repository_name (str):
        revision (str): Opaque revision of this binding's saved settings.
        transactional (bool):
        workflow_path (str):
        connection_demand (None | PostgresCatalogConnectionDemand | Unset):
        default_schema (None | str | Unset):
        migrations_path (None | str | Unset): The directory, ending in `/`, whose migrations are checked against this
             database; `null` checks every migration of the repository.
        newest_upload (None | PostgresCatalogBindingUploadType0 | PostgresCatalogBindingUploadType1 |
            PostgresCatalogBindingUploadType2 | Unset):
    """

    branch: str
    created_at: datetime.datetime
    id: UUID
    repository_id: UUID
    repository_name: str
    revision: str
    transactional: bool
    workflow_path: str
    connection_demand: None | PostgresCatalogConnectionDemand | Unset = UNSET
    default_schema: None | str | Unset = UNSET
    migrations_path: None | str | Unset = UNSET
    newest_upload: (
        None
        | PostgresCatalogBindingUploadType0
        | PostgresCatalogBindingUploadType1
        | PostgresCatalogBindingUploadType2
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.postgres_catalog_binding_upload_type_0 import (
            PostgresCatalogBindingUploadType0,  # noqa: PLC0415
        )
        from ..models.postgres_catalog_binding_upload_type_1 import (
            PostgresCatalogBindingUploadType1,  # noqa: PLC0415
        )
        from ..models.postgres_catalog_binding_upload_type_2 import (
            PostgresCatalogBindingUploadType2,  # noqa: PLC0415
        )
        from ..models.postgres_catalog_connection_demand import PostgresCatalogConnectionDemand  # noqa: PLC0415

        branch = self.branch

        created_at = self.created_at.isoformat()

        id = str(self.id)

        repository_id = str(self.repository_id)

        repository_name = self.repository_name

        revision = self.revision

        transactional = self.transactional

        workflow_path = self.workflow_path

        connection_demand: dict[str, Any] | None | Unset
        if isinstance(self.connection_demand, Unset):
            connection_demand = UNSET
        elif isinstance(self.connection_demand, PostgresCatalogConnectionDemand):
            connection_demand = self.connection_demand.to_dict()
        else:
            connection_demand = self.connection_demand

        default_schema: None | str | Unset
        if isinstance(self.default_schema, Unset):
            default_schema = UNSET
        else:
            default_schema = self.default_schema

        migrations_path: None | str | Unset
        if isinstance(self.migrations_path, Unset):
            migrations_path = UNSET
        else:
            migrations_path = self.migrations_path

        newest_upload: dict[str, Any] | None | Unset
        if isinstance(self.newest_upload, Unset):
            newest_upload = UNSET
        elif isinstance(self.newest_upload, PostgresCatalogBindingUploadType0):
            newest_upload = self.newest_upload.to_dict()
        elif isinstance(self.newest_upload, PostgresCatalogBindingUploadType1):
            newest_upload = self.newest_upload.to_dict()
        elif isinstance(self.newest_upload, PostgresCatalogBindingUploadType2):
            newest_upload = self.newest_upload.to_dict()
        else:
            newest_upload = self.newest_upload

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "branch": branch,
                "created_at": created_at,
                "id": id,
                "repository_id": repository_id,
                "repository_name": repository_name,
                "revision": revision,
                "transactional": transactional,
                "workflow_path": workflow_path,
            }
        )
        if connection_demand is not UNSET:
            field_dict["connection_demand"] = connection_demand
        if default_schema is not UNSET:
            field_dict["default_schema"] = default_schema
        if migrations_path is not UNSET:
            field_dict["migrations_path"] = migrations_path
        if newest_upload is not UNSET:
            field_dict["newest_upload"] = newest_upload

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.postgres_catalog_binding_upload_type_0 import (
            PostgresCatalogBindingUploadType0,  # noqa: PLC0415
        )
        from ..models.postgres_catalog_binding_upload_type_1 import (
            PostgresCatalogBindingUploadType1,  # noqa: PLC0415
        )
        from ..models.postgres_catalog_binding_upload_type_2 import (
            PostgresCatalogBindingUploadType2,  # noqa: PLC0415
        )
        from ..models.postgres_catalog_connection_demand import PostgresCatalogConnectionDemand  # noqa: PLC0415

        d = dict(src_dict)
        branch = d.pop("branch")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        id = UUID(d.pop("id"))

        repository_id = UUID(d.pop("repository_id"))

        repository_name = d.pop("repository_name")

        revision = d.pop("revision")

        transactional = d.pop("transactional")

        workflow_path = d.pop("workflow_path")

        def _parse_connection_demand(
            data: object,
        ) -> None | PostgresCatalogConnectionDemand | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                connection_demand_type_0 = PostgresCatalogConnectionDemand.from_dict(data)

                return connection_demand_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PostgresCatalogConnectionDemand | Unset, data)

        connection_demand = _parse_connection_demand(d.pop("connection_demand", UNSET))

        def _parse_default_schema(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_schema = _parse_default_schema(d.pop("default_schema", UNSET))

        def _parse_migrations_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        migrations_path = _parse_migrations_path(d.pop("migrations_path", UNSET))

        def _parse_newest_upload(
            data: object,
        ) -> (
            None
            | PostgresCatalogBindingUploadType0
            | PostgresCatalogBindingUploadType1
            | PostgresCatalogBindingUploadType2
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_postgres_catalog_binding_upload_type_0 = (
                    PostgresCatalogBindingUploadType0.from_dict(data)
                )

                return componentsschemas_postgres_catalog_binding_upload_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_postgres_catalog_binding_upload_type_1 = (
                    PostgresCatalogBindingUploadType1.from_dict(data)
                )

                return componentsschemas_postgres_catalog_binding_upload_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_postgres_catalog_binding_upload_type_2 = (
                    PostgresCatalogBindingUploadType2.from_dict(data)
                )

                return componentsschemas_postgres_catalog_binding_upload_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PostgresCatalogBindingUploadType0
                | PostgresCatalogBindingUploadType1
                | PostgresCatalogBindingUploadType2
                | Unset,
                data,
            )

        newest_upload = _parse_newest_upload(d.pop("newest_upload", UNSET))

        revisioned_postgres_catalog_binding = cls(
            branch=branch,
            created_at=created_at,
            id=id,
            repository_id=repository_id,
            repository_name=repository_name,
            revision=revision,
            transactional=transactional,
            workflow_path=workflow_path,
            connection_demand=connection_demand,
            default_schema=default_schema,
            migrations_path=migrations_path,
            newest_upload=newest_upload,
        )

        revisioned_postgres_catalog_binding.additional_properties = d
        return revisioned_postgres_catalog_binding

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
