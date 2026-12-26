from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.janitor_mode_type_0 import JanitorModeType0
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.janitor_settings import JanitorSettings
    from ..models.janitor_setup_save_answers import JanitorSetupSaveAnswers


T = TypeVar("T", bound="JanitorSetupSave")


@_attrs_define
class JanitorSetupSave:
    """One save of the setup page: the answers, the settings and how far Janitor may go.

    Attributes:
        answers (JanitorSetupSaveAnswers): By recommendation id. One left out stays open.
        expected_revision (int):
        mode (JanitorModeType0 | Literal['dry_run']):
        survey_id (UUID):
        settings (JanitorSettings | None | Unset): The settings before the answers, when the person also moved a lever.
    """

    answers: JanitorSetupSaveAnswers
    expected_revision: int
    mode: JanitorModeType0 | Literal["dry_run"]
    survey_id: UUID
    settings: JanitorSettings | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.janitor_settings import JanitorSettings  # noqa: PLC0415

        answers = self.answers.to_dict()

        expected_revision = self.expected_revision

        mode: Literal["dry_run"] | str
        if isinstance(self.mode, JanitorModeType0):
            mode = self.mode.value
        else:
            mode = self.mode

        survey_id = str(self.survey_id)

        settings: dict[str, Any] | None | Unset
        if isinstance(self.settings, Unset):
            settings = UNSET
        elif isinstance(self.settings, JanitorSettings):
            settings = self.settings.to_dict()
        else:
            settings = self.settings

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "answers": answers,
                "expected_revision": expected_revision,
                "mode": mode,
                "survey_id": survey_id,
            }
        )
        if settings is not UNSET:
            field_dict["settings"] = settings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.janitor_settings import JanitorSettings  # noqa: PLC0415
        from ..models.janitor_setup_save_answers import JanitorSetupSaveAnswers  # noqa: PLC0415

        d = dict(src_dict)
        answers = JanitorSetupSaveAnswers.from_dict(d.pop("answers"))

        expected_revision = d.pop("expected_revision")

        def _parse_mode(data: object) -> JanitorModeType0 | Literal["dry_run"]:
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_janitor_mode_type_0 = JanitorModeType0(data)

                return componentsschemas_janitor_mode_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "dry_run"):
                raise TypeError()
            componentsschemas_janitor_mode_type_1 = cast(Literal["dry_run"], data)
            if componentsschemas_janitor_mode_type_1 != "dry_run":
                raise ValueError(
                    f"/components/schemas/JanitorMode_type_1 must match const 'dry_run', got '{componentsschemas_janitor_mode_type_1}'"
                )
            return componentsschemas_janitor_mode_type_1

        mode = _parse_mode(d.pop("mode"))

        survey_id = UUID(d.pop("survey_id"))

        def _parse_settings(data: object) -> JanitorSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                settings_type_0 = JanitorSettings.from_dict(data)

                return settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(JanitorSettings | None | Unset, data)

        settings = _parse_settings(d.pop("settings", UNSET))

        janitor_setup_save = cls(
            answers=answers,
            expected_revision=expected_revision,
            mode=mode,
            survey_id=survey_id,
            settings=settings,
        )

        return janitor_setup_save
