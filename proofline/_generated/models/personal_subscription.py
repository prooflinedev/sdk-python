from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.notification_subject_kind_type_0 import NotificationSubjectKindType0

T = TypeVar("T", bound="PersonalSubscription")


@_attrs_define
class PersonalSubscription:
    """How closely the caller follows one repository or environment.

    Attributes:
        kinds (list[str]): The kinds a `CUSTOM` subscription keeps for a person who does not take
             part in the notice, by name. Empty at every other level.
        level (Literal['ALL_ACTIVITY'] | Literal['CUSTOM'] | Literal['IGNORE'] | Literal['PARTICIPATING']): How closely
            the person follows the subject.
        revision (str): The opaque revision of this subscription. Send it quoted as `If-Match`
             to edit the subject.
        subject (str): The subscription's name in this collection: `repository:{id}` or
             `environment:{id}`.
        subject_id (UUID): The repository's or the environment's id.
        subject_kind (Literal['ENVIRONMENT'] | NotificationSubjectKindType0): What a subscription's subject is.
    """

    kinds: list[str]
    level: (
        Literal["ALL_ACTIVITY"] | Literal["CUSTOM"] | Literal["IGNORE"] | Literal["PARTICIPATING"]
    )
    revision: str
    subject: str
    subject_id: UUID
    subject_kind: Literal["ENVIRONMENT"] | NotificationSubjectKindType0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kinds = self.kinds

        level: (
            Literal["ALL_ACTIVITY"]
            | Literal["CUSTOM"]
            | Literal["IGNORE"]
            | Literal["PARTICIPATING"]
        )
        level = self.level

        revision = self.revision

        subject = self.subject

        subject_id = str(self.subject_id)

        subject_kind: Literal["ENVIRONMENT"] | str
        if isinstance(self.subject_kind, NotificationSubjectKindType0):
            subject_kind = self.subject_kind.value
        else:
            subject_kind = self.subject_kind

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kinds": kinds,
                "level": level,
                "revision": revision,
                "subject": subject,
                "subject_id": subject_id,
                "subject_kind": subject_kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kinds = cast(list[str], d.pop("kinds"))

        def _parse_level(
            data: object,
        ) -> (
            Literal["ALL_ACTIVITY"]
            | Literal["CUSTOM"]
            | Literal["IGNORE"]
            | Literal["PARTICIPATING"]
        ):
            try:
                if not (type(data) is str and data == "PARTICIPATING"):
                    raise TypeError()
                componentsschemas_notification_watch_level_type_0 = cast(
                    Literal["PARTICIPATING"], data
                )
                if componentsschemas_notification_watch_level_type_0 != "PARTICIPATING":
                    raise ValueError(
                        f"/components/schemas/NotificationWatchLevel_type_0 must match const 'PARTICIPATING', got '{componentsschemas_notification_watch_level_type_0}'"
                    )
                return componentsschemas_notification_watch_level_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "ALL_ACTIVITY"):
                    raise TypeError()
                componentsschemas_notification_watch_level_type_1 = cast(
                    Literal["ALL_ACTIVITY"], data
                )
                if componentsschemas_notification_watch_level_type_1 != "ALL_ACTIVITY":
                    raise ValueError(
                        f"/components/schemas/NotificationWatchLevel_type_1 must match const 'ALL_ACTIVITY', got '{componentsschemas_notification_watch_level_type_1}'"
                    )
                return componentsschemas_notification_watch_level_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CUSTOM"):
                    raise TypeError()
                componentsschemas_notification_watch_level_type_2 = cast(Literal["CUSTOM"], data)
                if componentsschemas_notification_watch_level_type_2 != "CUSTOM":
                    raise ValueError(
                        f"/components/schemas/NotificationWatchLevel_type_2 must match const 'CUSTOM', got '{componentsschemas_notification_watch_level_type_2}'"
                    )
                return componentsschemas_notification_watch_level_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "IGNORE"):
                raise TypeError()
            componentsschemas_notification_watch_level_type_3 = cast(Literal["IGNORE"], data)
            if componentsschemas_notification_watch_level_type_3 != "IGNORE":
                raise ValueError(
                    f"/components/schemas/NotificationWatchLevel_type_3 must match const 'IGNORE', got '{componentsschemas_notification_watch_level_type_3}'"
                )
            return componentsschemas_notification_watch_level_type_3

        level = _parse_level(d.pop("level"))

        revision = d.pop("revision")

        subject = d.pop("subject")

        subject_id = UUID(d.pop("subject_id"))

        def _parse_subject_kind(
            data: object,
        ) -> Literal["ENVIRONMENT"] | NotificationSubjectKindType0:
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_notification_subject_kind_type_0 = NotificationSubjectKindType0(
                    data
                )

                return componentsschemas_notification_subject_kind_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "ENVIRONMENT"):
                raise TypeError()
            componentsschemas_notification_subject_kind_type_1 = cast(Literal["ENVIRONMENT"], data)
            if componentsschemas_notification_subject_kind_type_1 != "ENVIRONMENT":
                raise ValueError(
                    f"/components/schemas/NotificationSubjectKind_type_1 must match const 'ENVIRONMENT', got '{componentsschemas_notification_subject_kind_type_1}'"
                )
            return componentsschemas_notification_subject_kind_type_1

        subject_kind = _parse_subject_kind(d.pop("subject_kind"))

        personal_subscription = cls(
            kinds=kinds,
            level=level,
            revision=revision,
            subject=subject,
            subject_id=subject_id,
            subject_kind=subject_kind,
        )

        personal_subscription.additional_properties = d
        return personal_subscription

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
