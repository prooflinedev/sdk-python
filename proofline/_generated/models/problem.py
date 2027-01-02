from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.setup_diagnosis import SetupDiagnosis


T = TypeVar("T", bound="Problem")


@_attrs_define
class Problem:
    """RFC 9457 problem-details body. `type` is omitted and therefore
    `about:blank`: the `title`/`detail` pair carries the meaning. An API v2
    route adds its documented `type` to a 401, 403 or 404.

       Attributes:
           status (int): The HTTP status code of the response that carries this body.
           title (str): A short, stable summary of the problem class, such as `not found` or `conflict`.
           detail (None | str | Unset): A caller-safe explanation of this occurrence, absent when the cause is an internal
                error that is logged rather than returned.
           code (str | Unset): The refusal's cause, when the server establishes one a client can act on, such as
               `private_beta_required` for a feature in private beta the organization is not admitted to. Absent when the cause
               has no code.
           type_ (str | Unset): The problem type a client branches on. Under `/v2` and `/api/v2`, a 401 is
               `urn:proofline:api:v2:authentication_required`, a 403 is `urn:proofline:api:v2:not_authorized` and a 404 is
               `urn:proofline:api:v2:not_found`; `code`, when present, names the cause within that type. Absent, and therefore
               `about:blank`, on other refusals, where `title` and `detail` carry the meaning.
           diagnosis (SetupDiagnosis | Unset): The shared reason, fix, actor and retry timing for a cloud setup or sync
                failure across setup statuses, sync statuses, HTTP API errors and MCP errors.
    """

    status: int
    title: str
    detail: None | str | Unset = UNSET
    code: str | Unset = UNSET
    type_: str | Unset = UNSET
    diagnosis: SetupDiagnosis | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status

        title = self.title

        detail: None | str | Unset
        if isinstance(self.detail, Unset):
            detail = UNSET
        else:
            detail = self.detail

        code = self.code

        type_ = self.type_

        diagnosis: dict[str, Any] | Unset = UNSET
        if not isinstance(self.diagnosis, Unset):
            diagnosis = self.diagnosis.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "title": title,
            }
        )
        if detail is not UNSET:
            field_dict["detail"] = detail
        if code is not UNSET:
            field_dict["code"] = code
        if type_ is not UNSET:
            field_dict["type"] = type_
        if diagnosis is not UNSET:
            field_dict["diagnosis"] = diagnosis

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.setup_diagnosis import SetupDiagnosis  # noqa: PLC0415

        d = dict(src_dict)
        status = d.pop("status")

        title = d.pop("title")

        def _parse_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        detail = _parse_detail(d.pop("detail", UNSET))

        code = d.pop("code", UNSET)

        type_ = d.pop("type", UNSET)

        _diagnosis = d.pop("diagnosis", UNSET)
        diagnosis: SetupDiagnosis | Unset
        if isinstance(_diagnosis, Unset):
            diagnosis = UNSET
        else:
            diagnosis = SetupDiagnosis.from_dict(_diagnosis)

        problem = cls(
            status=status,
            title=title,
            detail=detail,
            code=code,
            type_=type_,
            diagnosis=diagnosis,
        )

        problem.additional_properties = d
        return problem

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
