from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.azure_verify_report import AzureVerifyReport


T = TypeVar("T", bound="ApprovedVerificationType2")


@_attrs_define
class ApprovedVerificationType2:
    """The result after the approval, which starts the check. `state` is PENDING
    until a check made after the approval records a result, and later checks
    can change it.

       Attributes:
           provider (Literal['AZURE']):
           report (AzureVerifyReport):
    """

    provider: Literal["AZURE"]
    report: AzureVerifyReport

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
        from ..models.azure_verify_report import AzureVerifyReport  # noqa: PLC0415

        d = dict(src_dict)
        provider = cast(Literal["AZURE"], d.pop("provider"))
        if provider != "AZURE":
            raise ValueError(f"provider must match const 'AZURE', got '{provider}'")

        report = AzureVerifyReport.from_dict(d.pop("report"))

        approved_verification_type_2 = cls(
            provider=provider,
            report=report,
        )

        return approved_verification_type_2
