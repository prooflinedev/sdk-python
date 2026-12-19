from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.configuration_schema_defs import ConfigurationSchemaDefs
    from ..models.configuration_schema_documents import ConfigurationSchemaDocuments
    from ..models.configuration_schema_settings_item import ConfigurationSchemaSettingsItem
    from ..models.offered_model_catalog import OfferedModelCatalog


T = TypeVar("T", bound="ConfigurationSchema")


@_attrs_define
class ConfigurationSchema:
    """The registry every layer and client shares. It is the same for every organization.

    Attributes:
        defs (ConfigurationSchemaDefs): The definitions a setting's `schema` refers to.
        documents (ConfigurationSchemaDocuments): The JSON Schema of the `enterprise`, `organization` and `repository`
            documents.
        precedence (list[str]): The layers that can supply a value, outermost first. A later layer replaces
             an earlier one unless an enterprise or organization lock holds the key.
             Branch and label lists are the exception for automatic reviews: admission
             applies the stored branch and label restrictions before the pinned file's,
             so a pull request the stored filter refuses gets no automatic review even
             when the effective value shows the file's list.
        registry_revision (str): Changes when a declaration, schema or built-in default changes.
        settings (list[ConfigurationSchemaSettingsItem]): Each setting in registry order: `key`, `family`,
            `description`, the stored
             layers in `scopes`, the layers an apply writes in `writable_scopes`,
             `repository_inherits_null`, `default`, the value's JSON Schema in `schema`,
             `protected`, `approval_category` and `file_ownable`. A file-ownable setting
             also has `file_schema` for its value in `.proofline.yaml`. The file may also
             carry `version` and `checks`, which are outside this registry; the
             repository config v3 schema (`repository-config-v3.json`) defines the whole
             file. Any other key is rejected.
        models (OfferedModelCatalog | Unset): The models offered for each key provider: the newest priced model of each
             family that any key can use. Mythos is priced but not offered, because
             Anthropic serves it only to verified organizations. Older models stay
             priced for reviews pinned to them, and a stored model that is no longer
             offered stays configured. A custom provider offers only the model its
             connection names.
    """

    defs: ConfigurationSchemaDefs
    documents: ConfigurationSchemaDocuments
    precedence: list[str]
    registry_revision: str
    settings: list[ConfigurationSchemaSettingsItem]
    models: OfferedModelCatalog | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        defs = self.defs.to_dict()

        documents = self.documents.to_dict()

        precedence = self.precedence

        registry_revision = self.registry_revision

        settings = []
        for settings_item_data in self.settings:
            settings_item = settings_item_data.to_dict()
            settings.append(settings_item)

        models: dict[str, Any] | Unset = UNSET
        if not isinstance(self.models, Unset):
            models = self.models.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "$defs": defs,
                "documents": documents,
                "precedence": precedence,
                "registry_revision": registry_revision,
                "settings": settings,
            }
        )
        if models is not UNSET:
            field_dict["models"] = models

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.configuration_schema_defs import ConfigurationSchemaDefs  # noqa: PLC0415
        from ..models.configuration_schema_documents import ConfigurationSchemaDocuments  # noqa: PLC0415
        from ..models.configuration_schema_settings_item import ConfigurationSchemaSettingsItem  # noqa: PLC0415
        from ..models.offered_model_catalog import OfferedModelCatalog  # noqa: PLC0415

        d = dict(src_dict)
        defs = ConfigurationSchemaDefs.from_dict(d.pop("$defs"))

        documents = ConfigurationSchemaDocuments.from_dict(d.pop("documents"))

        precedence = cast(list[str], d.pop("precedence"))

        registry_revision = d.pop("registry_revision")

        settings = []
        _settings = d.pop("settings")
        for settings_item_data in _settings:
            settings_item = ConfigurationSchemaSettingsItem.from_dict(settings_item_data)

            settings.append(settings_item)

        _models = d.pop("models", UNSET)
        models: OfferedModelCatalog | Unset
        if isinstance(_models, Unset):
            models = UNSET
        else:
            models = OfferedModelCatalog.from_dict(_models)

        configuration_schema = cls(
            defs=defs,
            documents=documents,
            precedence=precedence,
            registry_revision=registry_revision,
            settings=settings,
            models=models,
        )

        configuration_schema.additional_properties = d
        return configuration_schema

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
