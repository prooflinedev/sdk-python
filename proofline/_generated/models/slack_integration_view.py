from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.slack_destination_refusal import SlackDestinationRefusal
    from ..models.slack_installation import SlackInstallation
    from ..models.slack_refused_environment_channel import SlackRefusedEnvironmentChannel
    from ..models.slack_refused_existing_problems_channel import SlackRefusedExistingProblemsChannel
    from ..models.slack_setup_availability import SlackSetupAvailability


T = TypeVar("T", bound="SlackIntegrationView")


@_attrs_define
class SlackIntegrationView:
    """
    Attributes:
        available (bool):
        connected (bool):
        setup (SlackSetupAvailability):
        app_id (None | str | Unset):
        app_kind (None | str | Unset):
        channel_id (None | str | Unset):
        channel_name (None | str | Unset):
        delivery_refusal (None | SlackDestinationRefusal | Unset): Why Slack last refused this organization's
            destination, while it still
             does. Read from the retained record; the read makes no Slack call.
        installation_id (None | Unset | UUID): The saved managed installation. A legacy destination has no installation.
        pending_installation (None | SlackInstallation | Unset):
        refused_environment_channel (None | SlackRefusedEnvironmentChannel | Unset): The environment investigations
            channel, when `delivery_refusal` names
             one that neither the delivery channel nor the New problems channel
             uses, with every current environment that saved it. Choosing another
             channel for each of them is the repair; deliveries to `channel_id` are
             not known to be refused.
        refused_existing_problems_channel (None | SlackRefusedExistingProblemsChannel | Unset): The New problems
            channel, when `delivery_refusal` names it and not
             the delivery channel. That channel is the one to repair; deliveries to
             `channel_id` are not known to be refused.
        workspace_id (None | str | Unset):
        workspace_name (None | str | Unset): The Slack workspace's display name captured at connect or verification.
    """

    available: bool
    connected: bool
    setup: SlackSetupAvailability
    app_id: None | str | Unset = UNSET
    app_kind: None | str | Unset = UNSET
    channel_id: None | str | Unset = UNSET
    channel_name: None | str | Unset = UNSET
    delivery_refusal: None | SlackDestinationRefusal | Unset = UNSET
    installation_id: None | Unset | UUID = UNSET
    pending_installation: None | SlackInstallation | Unset = UNSET
    refused_environment_channel: None | SlackRefusedEnvironmentChannel | Unset = UNSET
    refused_existing_problems_channel: None | SlackRefusedExistingProblemsChannel | Unset = UNSET
    workspace_id: None | str | Unset = UNSET
    workspace_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.slack_destination_refusal import SlackDestinationRefusal  # noqa: PLC0415
        from ..models.slack_installation import SlackInstallation  # noqa: PLC0415
        from ..models.slack_refused_environment_channel import SlackRefusedEnvironmentChannel  # noqa: PLC0415
        from ..models.slack_refused_existing_problems_channel import (
            SlackRefusedExistingProblemsChannel,  # noqa: PLC0415
        )

        available = self.available

        connected = self.connected

        setup = self.setup.to_dict()

        app_id: None | str | Unset
        if isinstance(self.app_id, Unset):
            app_id = UNSET
        else:
            app_id = self.app_id

        app_kind: None | str | Unset
        if isinstance(self.app_kind, Unset):
            app_kind = UNSET
        else:
            app_kind = self.app_kind

        channel_id: None | str | Unset
        if isinstance(self.channel_id, Unset):
            channel_id = UNSET
        else:
            channel_id = self.channel_id

        channel_name: None | str | Unset
        if isinstance(self.channel_name, Unset):
            channel_name = UNSET
        else:
            channel_name = self.channel_name

        delivery_refusal: dict[str, Any] | None | Unset
        if isinstance(self.delivery_refusal, Unset):
            delivery_refusal = UNSET
        elif isinstance(self.delivery_refusal, SlackDestinationRefusal):
            delivery_refusal = self.delivery_refusal.to_dict()
        else:
            delivery_refusal = self.delivery_refusal

        installation_id: None | str | Unset
        if isinstance(self.installation_id, Unset):
            installation_id = UNSET
        elif isinstance(self.installation_id, UUID):
            installation_id = str(self.installation_id)
        else:
            installation_id = self.installation_id

        pending_installation: dict[str, Any] | None | Unset
        if isinstance(self.pending_installation, Unset):
            pending_installation = UNSET
        elif isinstance(self.pending_installation, SlackInstallation):
            pending_installation = self.pending_installation.to_dict()
        else:
            pending_installation = self.pending_installation

        refused_environment_channel: dict[str, Any] | None | Unset
        if isinstance(self.refused_environment_channel, Unset):
            refused_environment_channel = UNSET
        elif isinstance(self.refused_environment_channel, SlackRefusedEnvironmentChannel):
            refused_environment_channel = self.refused_environment_channel.to_dict()
        else:
            refused_environment_channel = self.refused_environment_channel

        refused_existing_problems_channel: dict[str, Any] | None | Unset
        if isinstance(self.refused_existing_problems_channel, Unset):
            refused_existing_problems_channel = UNSET
        elif isinstance(
            self.refused_existing_problems_channel, SlackRefusedExistingProblemsChannel
        ):
            refused_existing_problems_channel = self.refused_existing_problems_channel.to_dict()
        else:
            refused_existing_problems_channel = self.refused_existing_problems_channel

        workspace_id: None | str | Unset
        if isinstance(self.workspace_id, Unset):
            workspace_id = UNSET
        else:
            workspace_id = self.workspace_id

        workspace_name: None | str | Unset
        if isinstance(self.workspace_name, Unset):
            workspace_name = UNSET
        else:
            workspace_name = self.workspace_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "available": available,
                "connected": connected,
                "setup": setup,
            }
        )
        if app_id is not UNSET:
            field_dict["app_id"] = app_id
        if app_kind is not UNSET:
            field_dict["app_kind"] = app_kind
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
        if channel_name is not UNSET:
            field_dict["channel_name"] = channel_name
        if delivery_refusal is not UNSET:
            field_dict["delivery_refusal"] = delivery_refusal
        if installation_id is not UNSET:
            field_dict["installation_id"] = installation_id
        if pending_installation is not UNSET:
            field_dict["pending_installation"] = pending_installation
        if refused_environment_channel is not UNSET:
            field_dict["refused_environment_channel"] = refused_environment_channel
        if refused_existing_problems_channel is not UNSET:
            field_dict["refused_existing_problems_channel"] = refused_existing_problems_channel
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if workspace_name is not UNSET:
            field_dict["workspace_name"] = workspace_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.slack_destination_refusal import SlackDestinationRefusal  # noqa: PLC0415
        from ..models.slack_installation import SlackInstallation  # noqa: PLC0415
        from ..models.slack_refused_environment_channel import SlackRefusedEnvironmentChannel  # noqa: PLC0415
        from ..models.slack_refused_existing_problems_channel import (
            SlackRefusedExistingProblemsChannel,  # noqa: PLC0415
        )
        from ..models.slack_setup_availability import SlackSetupAvailability  # noqa: PLC0415

        d = dict(src_dict)
        available = d.pop("available")

        connected = d.pop("connected")

        setup = SlackSetupAvailability.from_dict(d.pop("setup"))

        def _parse_app_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        app_id = _parse_app_id(d.pop("app_id", UNSET))

        def _parse_app_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        app_kind = _parse_app_kind(d.pop("app_kind", UNSET))

        def _parse_channel_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_id = _parse_channel_id(d.pop("channel_id", UNSET))

        def _parse_channel_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_name = _parse_channel_name(d.pop("channel_name", UNSET))

        def _parse_delivery_refusal(data: object) -> None | SlackDestinationRefusal | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                delivery_refusal_type_0 = SlackDestinationRefusal.from_dict(data)

                return delivery_refusal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SlackDestinationRefusal | Unset, data)

        delivery_refusal = _parse_delivery_refusal(d.pop("delivery_refusal", UNSET))

        def _parse_installation_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                installation_id_type_0 = UUID(data)

                return installation_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        installation_id = _parse_installation_id(d.pop("installation_id", UNSET))

        def _parse_pending_installation(data: object) -> None | SlackInstallation | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pending_installation_type_0 = SlackInstallation.from_dict(data)

                return pending_installation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SlackInstallation | Unset, data)

        pending_installation = _parse_pending_installation(d.pop("pending_installation", UNSET))

        def _parse_refused_environment_channel(
            data: object,
        ) -> None | SlackRefusedEnvironmentChannel | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                refused_environment_channel_type_0 = SlackRefusedEnvironmentChannel.from_dict(data)

                return refused_environment_channel_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SlackRefusedEnvironmentChannel | Unset, data)

        refused_environment_channel = _parse_refused_environment_channel(
            d.pop("refused_environment_channel", UNSET)
        )

        def _parse_refused_existing_problems_channel(
            data: object,
        ) -> None | SlackRefusedExistingProblemsChannel | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                refused_existing_problems_channel_type_0 = (
                    SlackRefusedExistingProblemsChannel.from_dict(data)
                )

                return refused_existing_problems_channel_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SlackRefusedExistingProblemsChannel | Unset, data)

        refused_existing_problems_channel = _parse_refused_existing_problems_channel(
            d.pop("refused_existing_problems_channel", UNSET)
        )

        def _parse_workspace_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        workspace_id = _parse_workspace_id(d.pop("workspace_id", UNSET))

        def _parse_workspace_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        workspace_name = _parse_workspace_name(d.pop("workspace_name", UNSET))

        slack_integration_view = cls(
            available=available,
            connected=connected,
            setup=setup,
            app_id=app_id,
            app_kind=app_kind,
            channel_id=channel_id,
            channel_name=channel_name,
            delivery_refusal=delivery_refusal,
            installation_id=installation_id,
            pending_installation=pending_installation,
            refused_environment_channel=refused_environment_channel,
            refused_existing_problems_channel=refused_existing_problems_channel,
            workspace_id=workspace_id,
            workspace_name=workspace_name,
        )

        slack_integration_view.additional_properties = d
        return slack_integration_view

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
