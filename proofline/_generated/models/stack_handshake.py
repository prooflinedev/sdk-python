from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.stack_parameters import StackParameters


T = TypeVar("T", bound="StackHandshake")


@_attrs_define
class StackHandshake:
    """Everything the customer needs to launch the stack.

    In descending order of convenience: a console link that pre-fills every
    field, a single shell command, or the raw template to inspect and upload
    by hand.

       Attributes:
           cli_command (str): Works with no template hosting at all, because it sends the body
                rather than a URL.
           parameters (StackParameters): The template parameters Proofline issues for one connection, named exactly as
                the template declares them so a value the customer reads across is
                unambiguous. `ProoflineExpectedAccountId` is present whenever the connection
                already names its target AWS account, activating the template's
                `TargetAccount` rule so CloudFormation refuses another account before
                creating the role.
           stack_name (str):
           template_url (str): Where this deployment serves the reviewed template. Always present —
                it is what `cli_command` fetches and what a reviewer reads.
           console_url (None | str | Unset): One-click launch, pre-filled. `None` when this deployment has no
                object-store copy of the template configured: the CloudFormation
                console fetches `templateURL` itself and accepts only an Amazon S3
                URL, so a link built from `template_url` would open a form the
                customer cannot submit. Absent is honest; broken is not.
    """

    cli_command: str
    parameters: StackParameters
    stack_name: str
    template_url: str
    console_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cli_command = self.cli_command

        parameters = self.parameters.to_dict()

        stack_name = self.stack_name

        template_url = self.template_url

        console_url: None | str | Unset
        if isinstance(self.console_url, Unset):
            console_url = UNSET
        else:
            console_url = self.console_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cli_command": cli_command,
                "parameters": parameters,
                "stack_name": stack_name,
                "template_url": template_url,
            }
        )
        if console_url is not UNSET:
            field_dict["console_url"] = console_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.stack_parameters import StackParameters  # noqa: PLC0415

        d = dict(src_dict)
        cli_command = d.pop("cli_command")

        parameters = StackParameters.from_dict(d.pop("parameters"))

        stack_name = d.pop("stack_name")

        template_url = d.pop("template_url")

        def _parse_console_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        console_url = _parse_console_url(d.pop("console_url", UNSET))

        stack_handshake = cls(
            cli_command=cli_command,
            parameters=parameters,
            stack_name=stack_name,
            template_url=template_url,
            console_url=console_url,
        )

        stack_handshake.additional_properties = d
        return stack_handshake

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
