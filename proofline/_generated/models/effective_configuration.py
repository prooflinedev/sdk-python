from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.effective_configuration_settings import EffectiveConfigurationSettings
    from ..models.ignored_file_setting import IgnoredFileSetting


T = TypeVar("T", bound="EffectiveConfiguration")


@_attrs_define
class EffectiveConfiguration:
    """One target's effective settings with the layer that supplied each.

    Attributes:
        registry_revision (str): The registry revision of the schema these settings follow.
        revision (str): The opaque revision of this read, as the configuration read returns it.
             Send it quoted as `If-Match` on a write to the same target.
        settings (EffectiveConfigurationSettings): By setting key: `value` and its `source`. A source has `layer`:
            `defaults`,
             `enterprise`, `organization`, `repository` or `file`. A stored layer adds
             `resource_id`, `revision` and `author`; a file adds `path`, `commit_sha`
             and the one-based `line`. `locked_by` is the layer whose lock holds the key
             and `file_owner` the pinned file line that declares it; a write to either
             is refused. `member_sources`, `inherited_from` and `redacted` are as the
             explained configuration read defines them.
        repository_id (None | Unset | UUID): The repository this view resolves, absent for the organization's view.
        ignored (list[IgnoredFileSetting] | Unset): Settings ignored in the pinned repository file. Empty for an
             organization or a commit with no file. Older servers omit this field.
    """

    registry_revision: str
    revision: str
    settings: EffectiveConfigurationSettings
    repository_id: None | Unset | UUID = UNSET
    ignored: list[IgnoredFileSetting] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        registry_revision = self.registry_revision

        revision = self.revision

        settings = self.settings.to_dict()

        repository_id: None | str | Unset
        if isinstance(self.repository_id, Unset):
            repository_id = UNSET
        elif isinstance(self.repository_id, UUID):
            repository_id = str(self.repository_id)
        else:
            repository_id = self.repository_id

        ignored: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.ignored, Unset):
            ignored = []
            for ignored_item_data in self.ignored:
                ignored_item = ignored_item_data.to_dict()
                ignored.append(ignored_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "registry_revision": registry_revision,
                "revision": revision,
                "settings": settings,
            }
        )
        if repository_id is not UNSET:
            field_dict["repository_id"] = repository_id
        if ignored is not UNSET:
            field_dict["ignored"] = ignored

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.effective_configuration_settings import EffectiveConfigurationSettings  # noqa: PLC0415
        from ..models.ignored_file_setting import IgnoredFileSetting  # noqa: PLC0415

        d = dict(src_dict)
        registry_revision = d.pop("registry_revision")

        revision = d.pop("revision")

        settings = EffectiveConfigurationSettings.from_dict(d.pop("settings"))

        def _parse_repository_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                repository_id_type_0 = UUID(data)

                return repository_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        repository_id = _parse_repository_id(d.pop("repository_id", UNSET))

        _ignored = d.pop("ignored", UNSET)
        ignored: list[IgnoredFileSetting] | Unset = UNSET
        if _ignored is not UNSET:
            ignored = []
            for ignored_item_data in _ignored:
                ignored_item = IgnoredFileSetting.from_dict(ignored_item_data)

                ignored.append(ignored_item)

        effective_configuration = cls(
            registry_revision=registry_revision,
            revision=revision,
            settings=settings,
            repository_id=repository_id,
            ignored=ignored,
        )

        effective_configuration.additional_properties = d
        return effective_configuration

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
