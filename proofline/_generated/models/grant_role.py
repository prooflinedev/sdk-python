from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.grant_subject_type_0 import GrantSubjectType0
    from ..models.grant_subject_type_1 import GrantSubjectType1
    from ..models.grant_subject_type_2 import GrantSubjectType2


T = TypeVar("T", bound="GrantRole")


@_attrs_define
class GrantRole:
    """
    Attributes:
        expected_version (int):
        subject (GrantSubjectType0 | GrantSubjectType1 | GrantSubjectType2):
    """

    expected_version: int
    subject: GrantSubjectType0 | GrantSubjectType1 | GrantSubjectType2

    def to_dict(self) -> dict[str, Any]:
        from ..models.grant_subject_type_0 import GrantSubjectType0  # noqa: PLC0415
        from ..models.grant_subject_type_1 import GrantSubjectType1  # noqa: PLC0415

        expected_version = self.expected_version

        subject: dict[str, Any]
        if isinstance(self.subject, GrantSubjectType0):
            subject = self.subject.to_dict()
        elif isinstance(self.subject, GrantSubjectType1):
            subject = self.subject.to_dict()
        else:
            subject = self.subject.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expected_version": expected_version,
                "subject": subject,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.grant_subject_type_0 import GrantSubjectType0  # noqa: PLC0415
        from ..models.grant_subject_type_1 import GrantSubjectType1  # noqa: PLC0415
        from ..models.grant_subject_type_2 import GrantSubjectType2  # noqa: PLC0415

        d = dict(src_dict)
        expected_version = d.pop("expected_version")

        def _parse_subject(
            data: object,
        ) -> GrantSubjectType0 | GrantSubjectType1 | GrantSubjectType2:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_grant_subject_type_0 = GrantSubjectType0.from_dict(data)

                return componentsschemas_grant_subject_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_grant_subject_type_1 = GrantSubjectType1.from_dict(data)

                return componentsschemas_grant_subject_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_grant_subject_type_2 = GrantSubjectType2.from_dict(data)

            return componentsschemas_grant_subject_type_2

        subject = _parse_subject(d.pop("subject"))

        grant_role = cls(
            expected_version=expected_version,
            subject=subject,
        )

        return grant_role
