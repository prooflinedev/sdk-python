from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rule_input import RuleInput
    from ..models.rule_scope_type_0 import RuleScopeType0
    from ..models.rule_scope_type_1 import RuleScopeType1
    from ..models.rule_scope_type_2 import RuleScopeType2
    from ..models.rule_scope_type_3 import RuleScopeType3


T = TypeVar("T", bound="CreateReviewRule")


@_attrs_define
class CreateReviewRule:
    """
    Attributes:
        content (RuleInput):
        key (str):
        scope (RuleScopeType0 | RuleScopeType1 | RuleScopeType2 | RuleScopeType3):
        locked (bool | Unset):  Default: False.
    """

    content: RuleInput
    key: str
    scope: RuleScopeType0 | RuleScopeType1 | RuleScopeType2 | RuleScopeType3
    locked: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        from ..models.rule_scope_type_0 import RuleScopeType0  # noqa: PLC0415
        from ..models.rule_scope_type_1 import RuleScopeType1  # noqa: PLC0415
        from ..models.rule_scope_type_2 import RuleScopeType2  # noqa: PLC0415

        content = self.content.to_dict()

        key = self.key

        scope: dict[str, Any]
        if isinstance(self.scope, RuleScopeType0):
            scope = self.scope.to_dict()
        elif isinstance(self.scope, RuleScopeType1):
            scope = self.scope.to_dict()
        elif isinstance(self.scope, RuleScopeType2):
            scope = self.scope.to_dict()
        else:
            scope = self.scope.to_dict()

        locked = self.locked

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "content": content,
                "key": key,
                "scope": scope,
            }
        )
        if locked is not UNSET:
            field_dict["locked"] = locked

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rule_input import RuleInput  # noqa: PLC0415
        from ..models.rule_scope_type_0 import RuleScopeType0  # noqa: PLC0415
        from ..models.rule_scope_type_1 import RuleScopeType1  # noqa: PLC0415
        from ..models.rule_scope_type_2 import RuleScopeType2  # noqa: PLC0415
        from ..models.rule_scope_type_3 import RuleScopeType3  # noqa: PLC0415

        d = dict(src_dict)
        content = RuleInput.from_dict(d.pop("content"))

        key = d.pop("key")

        def _parse_scope(
            data: object,
        ) -> RuleScopeType0 | RuleScopeType1 | RuleScopeType2 | RuleScopeType3:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_rule_scope_type_0 = RuleScopeType0.from_dict(data)

                return componentsschemas_rule_scope_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_rule_scope_type_1 = RuleScopeType1.from_dict(data)

                return componentsschemas_rule_scope_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_rule_scope_type_2 = RuleScopeType2.from_dict(data)

                return componentsschemas_rule_scope_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_rule_scope_type_3 = RuleScopeType3.from_dict(data)

            return componentsschemas_rule_scope_type_3

        scope = _parse_scope(d.pop("scope"))

        locked = d.pop("locked", UNSET)

        create_review_rule = cls(
            content=content,
            key=key,
            scope=scope,
            locked=locked,
        )

        return create_review_rule
