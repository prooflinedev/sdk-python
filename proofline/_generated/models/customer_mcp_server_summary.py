from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.customer_mcp_tool_approval import CustomerMcpToolApproval


T = TypeVar("T", bound="CustomerMcpServerSummary")


@_attrs_define
class CustomerMcpServerSummary:
    """
    Attributes:
        endpoint_host (str):
        id (UUID):
        name (str): The console uses the registered host as the server's display name.
        status (str): The registration state, ACTIVE or DISCONNECTED.
        tools (list[CustomerMcpToolApproval]):
    """

    endpoint_host: str
    id: UUID
    name: str
    status: str
    tools: list[CustomerMcpToolApproval]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        endpoint_host = self.endpoint_host

        id = str(self.id)

        name = self.name

        status = self.status

        tools = []
        for tools_item_data in self.tools:
            tools_item = tools_item_data.to_dict()
            tools.append(tools_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "endpoint_host": endpoint_host,
                "id": id,
                "name": name,
                "status": status,
                "tools": tools,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.customer_mcp_tool_approval import CustomerMcpToolApproval  # noqa: PLC0415

        d = dict(src_dict)
        endpoint_host = d.pop("endpoint_host")

        id = UUID(d.pop("id"))

        name = d.pop("name")

        status = d.pop("status")

        tools = []
        _tools = d.pop("tools")
        for tools_item_data in _tools:
            tools_item = CustomerMcpToolApproval.from_dict(tools_item_data)

            tools.append(tools_item)

        customer_mcp_server_summary = cls(
            endpoint_host=endpoint_host,
            id=id,
            name=name,
            status=status,
            tools=tools,
        )

        customer_mcp_server_summary.additional_properties = d
        return customer_mcp_server_summary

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
