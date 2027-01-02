from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.declined_grant import DeclinedGrant
from ..models.plan_actor import PlanActor
from ..models.plan_cloud import PlanCloud
from ..models.plan_installer import PlanInstaller
from ..types import UNSET, Unset

T = TypeVar("T", bound="SetupPlanItemType0")


@_attrs_define
class SetupPlanItemType0:
    """
    Attributes:
        account (str):
        actor (PlanActor):
        installer (PlanInstaller):
        kind (Literal['connection']):
        provider (PlanCloud):
        boundary (None | str | Unset):
        cloud_identity (None | str | Unset): Reported by the agent. Proofline has not verified this identity.
        declined_grant (DeclinedGrant | None | Unset):
        region (None | str | Unset):
    """

    account: str
    actor: PlanActor
    installer: PlanInstaller
    kind: Literal["connection"]
    provider: PlanCloud
    boundary: None | str | Unset = UNSET
    cloud_identity: None | str | Unset = UNSET
    declined_grant: DeclinedGrant | None | Unset = UNSET
    region: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        account = self.account

        actor = self.actor.value

        installer = self.installer.value

        kind = self.kind

        provider = self.provider.value

        boundary: None | str | Unset
        if isinstance(self.boundary, Unset):
            boundary = UNSET
        else:
            boundary = self.boundary

        cloud_identity: None | str | Unset
        if isinstance(self.cloud_identity, Unset):
            cloud_identity = UNSET
        else:
            cloud_identity = self.cloud_identity

        declined_grant: None | str | Unset
        if isinstance(self.declined_grant, Unset):
            declined_grant = UNSET
        elif isinstance(self.declined_grant, DeclinedGrant):
            declined_grant = self.declined_grant.value
        else:
            declined_grant = self.declined_grant

        region: None | str | Unset
        if isinstance(self.region, Unset):
            region = UNSET
        else:
            region = self.region

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "account": account,
                "actor": actor,
                "installer": installer,
                "kind": kind,
                "provider": provider,
            }
        )
        if boundary is not UNSET:
            field_dict["boundary"] = boundary
        if cloud_identity is not UNSET:
            field_dict["cloud_identity"] = cloud_identity
        if declined_grant is not UNSET:
            field_dict["declined_grant"] = declined_grant
        if region is not UNSET:
            field_dict["region"] = region

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account = d.pop("account")

        actor = PlanActor(d.pop("actor"))

        installer = PlanInstaller(d.pop("installer"))

        kind = cast(Literal["connection"], d.pop("kind"))
        if kind != "connection":
            raise ValueError(f"kind must match const 'connection', got '{kind}'")

        provider = PlanCloud(d.pop("provider"))

        def _parse_boundary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        boundary = _parse_boundary(d.pop("boundary", UNSET))

        def _parse_cloud_identity(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cloud_identity = _parse_cloud_identity(d.pop("cloud_identity", UNSET))

        def _parse_declined_grant(data: object) -> DeclinedGrant | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                declined_grant_type_0 = DeclinedGrant(data)

                return declined_grant_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeclinedGrant | None | Unset, data)

        declined_grant = _parse_declined_grant(d.pop("declined_grant", UNSET))

        def _parse_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region = _parse_region(d.pop("region", UNSET))

        setup_plan_item_type_0 = cls(
            account=account,
            actor=actor,
            installer=installer,
            kind=kind,
            provider=provider,
            boundary=boundary,
            cloud_identity=cloud_identity,
            declined_grant=declined_grant,
            region=region,
        )

        return setup_plan_item_type_0
