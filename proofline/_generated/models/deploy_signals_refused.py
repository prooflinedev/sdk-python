from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.deploy_signal_field_type_0 import DeploySignalFieldType0
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeploySignalsRefused")


@_attrs_define
class DeploySignalsRefused:
    """A replacement that saved nothing, as the 400 it is answered with.

    It is an RFC 9457 problem: `type`, `title`, `status` and `detail` are what a
    client that knows only problems shows. `signal`, `field` and `message`
    are the extension members a form uses to show the refusal beside the
    field it concerns.

       Attributes:
           detail (str): One sentence naming the refused signal and why.
           message (str): The refusal without the signal's name, to show beside the field.
           status (int): Always 400.
           title (str): Always `invalid request`.
           type_ (str): Always `urn:proofline:api:v2:invalid_request`.
           field (DeploySignalFieldType0 | Literal['AWS_CONNECTION'] | None | Unset): The field the refusal concerns.
               Absent when it concerns no single
                field, such as a set with too many signals.
           signal (int | None | Unset): The refused signal's position in the request's `signals`. Absent when
                the set itself is refused, such as one with too many signals.
    """

    detail: str
    message: str
    status: int
    title: str
    type_: str
    field: DeploySignalFieldType0 | Literal["AWS_CONNECTION"] | None | Unset = UNSET
    signal: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        detail = self.detail

        message = self.message

        status = self.status

        title = self.title

        type_ = self.type_

        field: Literal["AWS_CONNECTION"] | None | str | Unset
        if isinstance(self.field, Unset):
            field = UNSET
        elif isinstance(self.field, DeploySignalFieldType0):
            field = self.field.value
        else:
            field = self.field

        signal: int | None | Unset
        if isinstance(self.signal, Unset):
            signal = UNSET
        else:
            signal = self.signal

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "detail": detail,
                "message": message,
                "status": status,
                "title": title,
                "type": type_,
            }
        )
        if field is not UNSET:
            field_dict["field"] = field
        if signal is not UNSET:
            field_dict["signal"] = signal

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        detail = d.pop("detail")

        message = d.pop("message")

        status = d.pop("status")

        title = d.pop("title")

        type_ = d.pop("type")

        def _parse_field(
            data: object,
        ) -> DeploySignalFieldType0 | Literal["AWS_CONNECTION"] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_deploy_signal_field_type_0 = DeploySignalFieldType0(data)

                return componentsschemas_deploy_signal_field_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "AWS_CONNECTION"):
                    raise TypeError()
                componentsschemas_deploy_signal_field_type_1 = cast(Literal["AWS_CONNECTION"], data)
                if componentsschemas_deploy_signal_field_type_1 != "AWS_CONNECTION":
                    raise ValueError(
                        f"/components/schemas/DeploySignalField_type_1 must match const 'AWS_CONNECTION', got '{componentsschemas_deploy_signal_field_type_1}'"
                    )
                return componentsschemas_deploy_signal_field_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeploySignalFieldType0 | Literal["AWS_CONNECTION"] | None | Unset, data)

        field = _parse_field(d.pop("field", UNSET))

        def _parse_signal(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        signal = _parse_signal(d.pop("signal", UNSET))

        deploy_signals_refused = cls(
            detail=detail,
            message=message,
            status=status,
            title=title,
            type_=type_,
            field=field,
            signal=signal,
        )

        deploy_signals_refused.additional_properties = d
        return deploy_signals_refused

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
