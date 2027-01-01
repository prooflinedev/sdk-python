from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.verify_report import VerifyReport


T = TypeVar("T", bound="ApprovedVerificationType1")


@_attrs_define
class ApprovedVerificationType1:
    """The result after the approval, which starts the check. `state` is PENDING
    until a check made after the approval records a result, and later checks
    can change it. `capabilities` and `population` are always empty because
    the connection records the state and not each check.

       Attributes:
           provider (Literal['GCP']):
           report (VerifyReport): The full report of one verify pass.
    """

    provider: Literal["GCP"]
    report: VerifyReport

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        report = self.report.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "provider": provider,
                "report": report,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.verify_report import VerifyReport  # noqa: PLC0415

        d = dict(src_dict)
        provider = cast(Literal["GCP"], d.pop("provider"))
        if provider != "GCP":
            raise ValueError(f"provider must match const 'GCP', got '{provider}'")

        report = VerifyReport.from_dict(d.pop("report"))

        approved_verification_type_1 = cls(
            provider=provider,
            report=report,
        )

        return approved_verification_type_1
