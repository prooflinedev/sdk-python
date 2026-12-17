from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ignored_file_setting import IgnoredFileSetting
    from ..models.model_availability import ModelAvailability
    from ..models.model_key_status import ModelKeyStatus


T = TypeVar("T", bound="Configuration")


@_attrs_define
class Configuration:
    """One configuration read.

    Attributes:
        effective (Any): The effective value of each setting.
        overrides (Any): The target layer's saved overrides by setting key.
        revision (str): The opaque revision of this read. Send it quoted as `If-Match` on a
             write; a read without `explain` also returns it as the `ETag`.
        explain (Any | Unset): With `explain=true`: each setting's effective value and its source. A
             source names a layer, revision and author, or a file, commit and line.
             `lock_owner` is present when a layer locks the key, and `file_owner`
             when the repository's pinned file owns it; each has the shape of a
             source, and may differ from the source the value comes from.
             `member_sources` maps JSON Pointers relative to the setting, in
             lexicographic order, to the source of each member whose source differs
             from its nearest enclosing value; a member it omits has the nearest
             reported source, starting with the setting's `source`.
             A setting whose members are recorded one by one lists every recorded
             member, even when its source equals the setting's: each
             `document_pins` and `scheduled_reviews` entry, and each declared
             `outside_environment_paths` prefix.
             An inherited task model names the immediate fallback task in `inherited_from`.
             For `inline_comment_ceiling` and `follow_up_inline_comment_limit`,
             `inherited_from` is `strictness` when the effective level supplies the
             limit. An explicit number or a ceiling locked to an earlier level omits it.
             Recorded document provenance includes `author_display_name` (falling
             back to the author's login) and the RFC 3339 `written_at` timestamp.
             `redacted` is present and `true` when the setting is protected and its
             whole value is masked as `[redacted]`; such an entry has no
             `member_sources`. Other entries omit `redacted`.
        model_key_status (ModelKeyStatus | None | Unset): With an explained organization read and model settings access,
            key presence
             for the effective proof provider.
        ignored (list[IgnoredFileSetting] | None | Unset): With `explain=true`, settings ignored in the pinned
            repository file.
             Empty for an organization or a commit with no file.
        model_availability (ModelAvailability | None | Unset): With an explained repository read by a browser session
            that may manage
             models: what a repository model override may name now.
    """

    effective: Any
    overrides: Any
    revision: str
    explain: Any | Unset = UNSET
    model_key_status: ModelKeyStatus | None | Unset = UNSET
    ignored: list[IgnoredFileSetting] | None | Unset = UNSET
    model_availability: ModelAvailability | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.model_availability import ModelAvailability  # noqa: PLC0415
        from ..models.model_key_status import ModelKeyStatus  # noqa: PLC0415

        effective = self.effective

        overrides = self.overrides

        revision = self.revision

        explain = self.explain

        model_key_status: dict[str, Any] | None | Unset
        if isinstance(self.model_key_status, Unset):
            model_key_status = UNSET
        elif isinstance(self.model_key_status, ModelKeyStatus):
            model_key_status = self.model_key_status.to_dict()
        else:
            model_key_status = self.model_key_status

        ignored: list[dict[str, Any]] | None | Unset
        if isinstance(self.ignored, Unset):
            ignored = UNSET
        elif isinstance(self.ignored, list):
            ignored = []
            for ignored_type_0_item_data in self.ignored:
                ignored_type_0_item = ignored_type_0_item_data.to_dict()
                ignored.append(ignored_type_0_item)

        else:
            ignored = self.ignored

        model_availability: dict[str, Any] | None | Unset
        if isinstance(self.model_availability, Unset):
            model_availability = UNSET
        elif isinstance(self.model_availability, ModelAvailability):
            model_availability = self.model_availability.to_dict()
        else:
            model_availability = self.model_availability

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "effective": effective,
                "overrides": overrides,
                "revision": revision,
            }
        )
        if explain is not UNSET:
            field_dict["explain"] = explain
        if model_key_status is not UNSET:
            field_dict["model_key_status"] = model_key_status
        if ignored is not UNSET:
            field_dict["ignored"] = ignored
        if model_availability is not UNSET:
            field_dict["model_availability"] = model_availability

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ignored_file_setting import IgnoredFileSetting  # noqa: PLC0415
        from ..models.model_availability import ModelAvailability  # noqa: PLC0415
        from ..models.model_key_status import ModelKeyStatus  # noqa: PLC0415

        d = dict(src_dict)
        effective = d.pop("effective")

        overrides = d.pop("overrides")

        revision = d.pop("revision")

        explain = d.pop("explain", UNSET)

        def _parse_model_key_status(data: object) -> ModelKeyStatus | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                model_key_status_type_0 = ModelKeyStatus.from_dict(data)

                return model_key_status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ModelKeyStatus | None | Unset, data)

        model_key_status = _parse_model_key_status(d.pop("model_key_status", UNSET))

        def _parse_ignored(data: object) -> list[IgnoredFileSetting] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                ignored_type_0 = []
                _ignored_type_0 = data
                for ignored_type_0_item_data in _ignored_type_0:
                    ignored_type_0_item = IgnoredFileSetting.from_dict(ignored_type_0_item_data)

                    ignored_type_0.append(ignored_type_0_item)

                return ignored_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[IgnoredFileSetting] | None | Unset, data)

        ignored = _parse_ignored(d.pop("ignored", UNSET))

        def _parse_model_availability(data: object) -> ModelAvailability | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                model_availability_type_0 = ModelAvailability.from_dict(data)

                return model_availability_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ModelAvailability | None | Unset, data)

        model_availability = _parse_model_availability(d.pop("model_availability", UNSET))

        configuration = cls(
            effective=effective,
            overrides=overrides,
            revision=revision,
            explain=explain,
            model_key_status=model_key_status,
            ignored=ignored,
            model_availability=model_availability,
        )

        configuration.additional_properties = d
        return configuration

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
