from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.deploy_signal_input import DeploySignalInput


T = TypeVar("T", bound="DeploySignalsRequest")


@_attrs_define
class DeploySignalsRequest:
    """
    Attributes:
        signals (list[DeploySignalInput]): The complete set the environment watches after each deploy. A signal
             left out stops being read by later verifications.
        expected_signal_ids (list[UUID] | None | Unset): The ids of the active signals the caller read before it
            assembled
             `signals`. When the environment's active signals have other ids, the
             replacement saves nothing and is a 409. Omitted, the replacement
             applies to whatever set is current.
    """

    signals: list[DeploySignalInput]
    expected_signal_ids: list[UUID] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        signals = []
        for signals_item_data in self.signals:
            signals_item = signals_item_data.to_dict()
            signals.append(signals_item)

        expected_signal_ids: list[str] | None | Unset
        if isinstance(self.expected_signal_ids, Unset):
            expected_signal_ids = UNSET
        elif isinstance(self.expected_signal_ids, list):
            expected_signal_ids = []
            for expected_signal_ids_type_0_item_data in self.expected_signal_ids:
                expected_signal_ids_type_0_item = str(expected_signal_ids_type_0_item_data)
                expected_signal_ids.append(expected_signal_ids_type_0_item)

        else:
            expected_signal_ids = self.expected_signal_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "signals": signals,
            }
        )
        if expected_signal_ids is not UNSET:
            field_dict["expected_signal_ids"] = expected_signal_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.deploy_signal_input import DeploySignalInput  # noqa: PLC0415

        d = dict(src_dict)
        signals = []
        _signals = d.pop("signals")
        for signals_item_data in _signals:
            signals_item = DeploySignalInput.from_dict(signals_item_data)

            signals.append(signals_item)

        def _parse_expected_signal_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                expected_signal_ids_type_0 = []
                _expected_signal_ids_type_0 = data
                for expected_signal_ids_type_0_item_data in _expected_signal_ids_type_0:
                    expected_signal_ids_type_0_item = UUID(expected_signal_ids_type_0_item_data)

                    expected_signal_ids_type_0.append(expected_signal_ids_type_0_item)

                return expected_signal_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        expected_signal_ids = _parse_expected_signal_ids(d.pop("expected_signal_ids", UNSET))

        deploy_signals_request = cls(
            signals=signals,
            expected_signal_ids=expected_signal_ids,
        )

        return deploy_signals_request
