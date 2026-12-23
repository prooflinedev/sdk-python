from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.review_shipped_rollback_deploy import ReviewShippedRollbackDeploy


T = TypeVar("T", bound="ReviewShippedRollback")


@_attrs_define
class ReviewShippedRollback:
    """What a rollback deploy rolled back, and what it restored.

    Attributes:
        rolls_back (list[ReviewShippedRollbackDeploy]): Each deploy of the same task that landed a commit merged into
            the
             deployed commit's branch after it, after `restores` and before this
             deploy, newest first.
        restores (None | ReviewShippedRollbackDeploy | Unset): The latest earlier deploy of the deployed commit by the
            same task,
             before the deploys this one rolls back, within 30 days. Absent when
             the ledger holds none.
    """

    rolls_back: list[ReviewShippedRollbackDeploy]
    restores: None | ReviewShippedRollbackDeploy | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.review_shipped_rollback_deploy import ReviewShippedRollbackDeploy  # noqa: PLC0415

        rolls_back = []
        for rolls_back_item_data in self.rolls_back:
            rolls_back_item = rolls_back_item_data.to_dict()
            rolls_back.append(rolls_back_item)

        restores: dict[str, Any] | None | Unset
        if isinstance(self.restores, Unset):
            restores = UNSET
        elif isinstance(self.restores, ReviewShippedRollbackDeploy):
            restores = self.restores.to_dict()
        else:
            restores = self.restores

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rolls_back": rolls_back,
            }
        )
        if restores is not UNSET:
            field_dict["restores"] = restores

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.review_shipped_rollback_deploy import ReviewShippedRollbackDeploy  # noqa: PLC0415

        d = dict(src_dict)
        rolls_back = []
        _rolls_back = d.pop("rolls_back")
        for rolls_back_item_data in _rolls_back:
            rolls_back_item = ReviewShippedRollbackDeploy.from_dict(rolls_back_item_data)

            rolls_back.append(rolls_back_item)

        def _parse_restores(data: object) -> None | ReviewShippedRollbackDeploy | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                restores_type_0 = ReviewShippedRollbackDeploy.from_dict(data)

                return restores_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReviewShippedRollbackDeploy | Unset, data)

        restores = _parse_restores(d.pop("restores", UNSET))

        review_shipped_rollback = cls(
            rolls_back=rolls_back,
            restores=restores,
        )

        review_shipped_rollback.additional_properties = d
        return review_shipped_rollback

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
