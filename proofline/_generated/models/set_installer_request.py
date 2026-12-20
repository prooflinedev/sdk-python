from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="SetInstallerRequest")


@_attrs_define
class SetInstallerRequest:
    """
    Attributes:
        installer (Literal['CLOUDFORMATION'] | Literal['OTHER_TOOLING']): How an account creates the role Proofline
            assumes.

             Intent, declared before anything is launched, not a proof: verification
             assumes the role and never inspects a stack, so both routes produce the
             same evidence. What it selects is what the setup screen shows and, with
             it, how long a correct install is allowed to take. A console launch
             finishes in under a minute; a change to the organization's own
             infrastructure code waits for review and a dispatched apply, which is
             hours, and the ten-minute watch that serves the first reads the second as
             a failure.
    """

    installer: Literal["CLOUDFORMATION"] | Literal["OTHER_TOOLING"]

    def to_dict(self) -> dict[str, Any]:
        installer: Literal["CLOUDFORMATION"] | Literal["OTHER_TOOLING"]
        installer = self.installer

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "installer": installer,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_installer(data: object) -> Literal["CLOUDFORMATION"] | Literal["OTHER_TOOLING"]:
            try:
                if not (type(data) is str and data == "CLOUDFORMATION"):
                    raise TypeError()
                componentsschemas_installer_type_0 = cast(Literal["CLOUDFORMATION"], data)
                if componentsschemas_installer_type_0 != "CLOUDFORMATION":
                    raise ValueError(
                        f"/components/schemas/Installer_type_0 must match const 'CLOUDFORMATION', got '{componentsschemas_installer_type_0}'"
                    )
                return componentsschemas_installer_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "OTHER_TOOLING"):
                raise TypeError()
            componentsschemas_installer_type_1 = cast(Literal["OTHER_TOOLING"], data)
            if componentsschemas_installer_type_1 != "OTHER_TOOLING":
                raise ValueError(
                    f"/components/schemas/Installer_type_1 must match const 'OTHER_TOOLING', got '{componentsschemas_installer_type_1}'"
                )
            return componentsschemas_installer_type_1

        installer = _parse_installer(d.pop("installer"))

        set_installer_request = cls(
            installer=installer,
        )

        return set_installer_request
