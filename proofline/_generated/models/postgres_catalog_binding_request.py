from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.postgres_catalog_connection_demand import PostgresCatalogConnectionDemand


T = TypeVar("T", bound="PostgresCatalogBindingRequest")


@_attrs_define
class PostgresCatalogBindingRequest:
    """
    Attributes:
        branch (str): The only branch the job may upload from, such as `main`. On GitLab
             the branch must be protected.
        repository_id (UUID): The repository whose CI job uploads the catalog.
        transactional (bool): Whether the migration runner wraps each migration in a transaction.
        workflow_path (str): The CI configuration file that defines the uploading job: a GitHub
             Actions workflow such as `.github/workflows/catalog.yml`, or a GitLab
             project's CI configuration such as `.gitlab-ci.yml`.
        connection_demand (None | PostgresCatalogConnectionDemand | Unset):
        default_schema (None | str | Unset): The only user schema the migration runner searches, when known.
        migrations_path (None | str | Unset): The repository directory that holds this database's migrations, such
             as `db/orders/migrations`. A changed migration outside it is not checked
             against this database; leave it out when the repository has one database.
    """

    branch: str
    repository_id: UUID
    transactional: bool
    workflow_path: str
    connection_demand: None | PostgresCatalogConnectionDemand | Unset = UNSET
    default_schema: None | str | Unset = UNSET
    migrations_path: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.postgres_catalog_connection_demand import PostgresCatalogConnectionDemand  # noqa: PLC0415

        branch = self.branch

        repository_id = str(self.repository_id)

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

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "branch": branch,
                "repository_id": repository_id,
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.postgres_catalog_connection_demand import PostgresCatalogConnectionDemand  # noqa: PLC0415

        d = dict(src_dict)
        branch = d.pop("branch")

        repository_id = UUID(d.pop("repository_id"))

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

        postgres_catalog_binding_request = cls(
            branch=branch,
            repository_id=repository_id,
            transactional=transactional,
            workflow_path=workflow_path,
            connection_demand=connection_demand,
            default_schema=default_schema,
            migrations_path=migrations_path,
        )

        return postgres_catalog_binding_request
