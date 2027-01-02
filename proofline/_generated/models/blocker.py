from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.blocker_code_type_0 import BlockerCodeType0
from ..models.blocker_owner_type_0 import BlockerOwnerType0
from ..models.lane import Lane
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.blocker_action import BlockerAction
    from ..models.setup_diagnosis import SetupDiagnosis
    from ..models.subject import Subject


T = TypeVar("T", bound="Blocker")


@_attrs_define
class Blocker:
    """One open prerequisite.

    Attributes:
        code (BlockerCodeType0 | Literal['AWS_REGION_CHECK_INCONCLUSIVE'] | Literal['CLOUD_NOT_CONNECTED'] |
            Literal['CLOUD_SCOPE_EMPTY'] | Literal['CLOUD_SOURCE_UNAVAILABLE'] | Literal['DRAFT_UNCONFIRMED'] |
            Literal['FIRST_REVIEW_RUNNING'] | Literal['GCP_ENROLLMENT_PENDING'] | Literal['GCP_POPULATION_EMPTY'] |
            Literal['GITHUB_APPROVAL_PENDING'] | Literal['GITHUB_NOT_INSTALLED'] | Literal['PULL_REQUEST_REVIEWS_OFF'] |
            Literal['REPOSITORY_ACCESS_LOST'] | Literal['REPOSITORY_ARCHIVED'] | Literal['REPOSITORY_DISABLED'] |
            Literal['REPOSITORY_SCAN_RUNNING'] | Literal['REVIEW_MODEL_SETUP_REQUIRED'] | Literal['SETUP_NOT_STARTED']):
            Every condition the projection and setup diagnoses can report.
        deferrable (bool):
        detail (str): What prevents setup from proceeding.
        lane (Lane): The lane a blocker belongs to. Lanes are independent: an environment
             waiting on its cloud account and on a GitHub binding shows both.
        owner (BlockerOwnerType0 | Literal['GOOGLE_CLOUD_ADMIN'] | Literal['PROOFLINE_OPERATOR'] | Literal['SYSTEM']):
            Who has to act. This is the answer to "who waits on whom", and it is what
             the screen says in plain language rather than leaving the reader to guess
             whether Proofline or they are stuck.
        since (datetime.datetime): Taken from the fact row that opened the blocker: a run's `created_at`,
             a connection's `updated_at`. Never the moment of the read, so the age
             a returning administrator sees is the real one.
        subject (Subject):
        action (BlockerAction | None | Unset):
        expected_within_seconds (int | None | Unset): How long this wait should take. Present for `System` blockers, and
             kept after escalation as the measure the wait overran.
        diagnosis (None | SetupDiagnosis | Unset): Structured reason, sentence, fix, actor and retry timing shared by
             setup statuses, sync statuses, API errors and MCP errors.
    """

    code: (
        BlockerCodeType0
        | Literal["AWS_REGION_CHECK_INCONCLUSIVE"]
        | Literal["CLOUD_NOT_CONNECTED"]
        | Literal["CLOUD_SCOPE_EMPTY"]
        | Literal["CLOUD_SOURCE_UNAVAILABLE"]
        | Literal["DRAFT_UNCONFIRMED"]
        | Literal["FIRST_REVIEW_RUNNING"]
        | Literal["GCP_ENROLLMENT_PENDING"]
        | Literal["GCP_POPULATION_EMPTY"]
        | Literal["GITHUB_APPROVAL_PENDING"]
        | Literal["GITHUB_NOT_INSTALLED"]
        | Literal["PULL_REQUEST_REVIEWS_OFF"]
        | Literal["REPOSITORY_ACCESS_LOST"]
        | Literal["REPOSITORY_ARCHIVED"]
        | Literal["REPOSITORY_DISABLED"]
        | Literal["REPOSITORY_SCAN_RUNNING"]
        | Literal["REVIEW_MODEL_SETUP_REQUIRED"]
        | Literal["SETUP_NOT_STARTED"]
    )
    deferrable: bool
    detail: str
    lane: Lane
    owner: (
        BlockerOwnerType0
        | Literal["GOOGLE_CLOUD_ADMIN"]
        | Literal["PROOFLINE_OPERATOR"]
        | Literal["SYSTEM"]
    )
    since: datetime.datetime
    subject: Subject
    action: BlockerAction | None | Unset = UNSET
    expected_within_seconds: int | None | Unset = UNSET
    diagnosis: None | SetupDiagnosis | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.blocker_action import BlockerAction  # noqa: PLC0415
        from ..models.setup_diagnosis import SetupDiagnosis  # noqa: PLC0415

        code: (
            Literal["AWS_REGION_CHECK_INCONCLUSIVE"]
            | Literal["CLOUD_NOT_CONNECTED"]
            | Literal["CLOUD_SCOPE_EMPTY"]
            | Literal["CLOUD_SOURCE_UNAVAILABLE"]
            | Literal["DRAFT_UNCONFIRMED"]
            | Literal["FIRST_REVIEW_RUNNING"]
            | Literal["GCP_ENROLLMENT_PENDING"]
            | Literal["GCP_POPULATION_EMPTY"]
            | Literal["GITHUB_APPROVAL_PENDING"]
            | Literal["GITHUB_NOT_INSTALLED"]
            | Literal["PULL_REQUEST_REVIEWS_OFF"]
            | Literal["REPOSITORY_ACCESS_LOST"]
            | Literal["REPOSITORY_ARCHIVED"]
            | Literal["REPOSITORY_DISABLED"]
            | Literal["REPOSITORY_SCAN_RUNNING"]
            | Literal["REVIEW_MODEL_SETUP_REQUIRED"]
            | Literal["SETUP_NOT_STARTED"]
            | str
        )
        if isinstance(self.code, BlockerCodeType0):
            code = self.code.value
        else:
            code = self.code

        deferrable = self.deferrable

        detail = self.detail

        lane = self.lane.value

        owner: (
            Literal["GOOGLE_CLOUD_ADMIN"] | Literal["PROOFLINE_OPERATOR"] | Literal["SYSTEM"] | str
        )
        if isinstance(self.owner, BlockerOwnerType0):
            owner = self.owner.value
        else:
            owner = self.owner

        since = self.since.isoformat()

        subject = self.subject.to_dict()

        action: dict[str, Any] | None | Unset
        if isinstance(self.action, Unset):
            action = UNSET
        elif isinstance(self.action, BlockerAction):
            action = self.action.to_dict()
        else:
            action = self.action

        expected_within_seconds: int | None | Unset
        if isinstance(self.expected_within_seconds, Unset):
            expected_within_seconds = UNSET
        else:
            expected_within_seconds = self.expected_within_seconds

        diagnosis: dict[str, Any] | None | Unset
        if isinstance(self.diagnosis, Unset):
            diagnosis = UNSET
        elif isinstance(self.diagnosis, SetupDiagnosis):
            diagnosis = self.diagnosis.to_dict()
        else:
            diagnosis = self.diagnosis

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "deferrable": deferrable,
                "detail": detail,
                "lane": lane,
                "owner": owner,
                "since": since,
                "subject": subject,
            }
        )
        if action is not UNSET:
            field_dict["action"] = action
        if expected_within_seconds is not UNSET:
            field_dict["expected_within_seconds"] = expected_within_seconds
        if diagnosis is not UNSET:
            field_dict["diagnosis"] = diagnosis

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.blocker_action import BlockerAction  # noqa: PLC0415
        from ..models.setup_diagnosis import SetupDiagnosis  # noqa: PLC0415
        from ..models.subject import Subject  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_code(
            data: object,
        ) -> (
            BlockerCodeType0
            | Literal["AWS_REGION_CHECK_INCONCLUSIVE"]
            | Literal["CLOUD_NOT_CONNECTED"]
            | Literal["CLOUD_SCOPE_EMPTY"]
            | Literal["CLOUD_SOURCE_UNAVAILABLE"]
            | Literal["DRAFT_UNCONFIRMED"]
            | Literal["FIRST_REVIEW_RUNNING"]
            | Literal["GCP_ENROLLMENT_PENDING"]
            | Literal["GCP_POPULATION_EMPTY"]
            | Literal["GITHUB_APPROVAL_PENDING"]
            | Literal["GITHUB_NOT_INSTALLED"]
            | Literal["PULL_REQUEST_REVIEWS_OFF"]
            | Literal["REPOSITORY_ACCESS_LOST"]
            | Literal["REPOSITORY_ARCHIVED"]
            | Literal["REPOSITORY_DISABLED"]
            | Literal["REPOSITORY_SCAN_RUNNING"]
            | Literal["REVIEW_MODEL_SETUP_REQUIRED"]
            | Literal["SETUP_NOT_STARTED"]
        ):
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_blocker_code_type_0 = BlockerCodeType0(data)

                return componentsschemas_blocker_code_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "GITHUB_NOT_INSTALLED"):
                    raise TypeError()
                componentsschemas_blocker_code_type_1 = cast(Literal["GITHUB_NOT_INSTALLED"], data)
                if componentsschemas_blocker_code_type_1 != "GITHUB_NOT_INSTALLED":
                    raise ValueError(
                        f"/components/schemas/BlockerCode_type_1 must match const 'GITHUB_NOT_INSTALLED', got '{componentsschemas_blocker_code_type_1}'"
                    )
                return componentsschemas_blocker_code_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "GITHUB_APPROVAL_PENDING"):
                    raise TypeError()
                componentsschemas_blocker_code_type_2 = cast(
                    Literal["GITHUB_APPROVAL_PENDING"], data
                )
                if componentsschemas_blocker_code_type_2 != "GITHUB_APPROVAL_PENDING":
                    raise ValueError(
                        f"/components/schemas/BlockerCode_type_2 must match const 'GITHUB_APPROVAL_PENDING', got '{componentsschemas_blocker_code_type_2}'"
                    )
                return componentsschemas_blocker_code_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "REPOSITORY_ACCESS_LOST"):
                    raise TypeError()
                componentsschemas_blocker_code_type_3 = cast(
                    Literal["REPOSITORY_ACCESS_LOST"], data
                )
                if componentsschemas_blocker_code_type_3 != "REPOSITORY_ACCESS_LOST":
                    raise ValueError(
                        f"/components/schemas/BlockerCode_type_3 must match const 'REPOSITORY_ACCESS_LOST', got '{componentsschemas_blocker_code_type_3}'"
                    )
                return componentsschemas_blocker_code_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "REPOSITORY_ARCHIVED"):
                    raise TypeError()
                componentsschemas_blocker_code_type_4 = cast(Literal["REPOSITORY_ARCHIVED"], data)
                if componentsschemas_blocker_code_type_4 != "REPOSITORY_ARCHIVED":
                    raise ValueError(
                        f"/components/schemas/BlockerCode_type_4 must match const 'REPOSITORY_ARCHIVED', got '{componentsschemas_blocker_code_type_4}'"
                    )
                return componentsschemas_blocker_code_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "REPOSITORY_DISABLED"):
                    raise TypeError()
                componentsschemas_blocker_code_type_5 = cast(Literal["REPOSITORY_DISABLED"], data)
                if componentsschemas_blocker_code_type_5 != "REPOSITORY_DISABLED":
                    raise ValueError(
                        f"/components/schemas/BlockerCode_type_5 must match const 'REPOSITORY_DISABLED', got '{componentsschemas_blocker_code_type_5}'"
                    )
                return componentsschemas_blocker_code_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "DRAFT_UNCONFIRMED"):
                    raise TypeError()
                componentsschemas_blocker_code_type_6 = cast(Literal["DRAFT_UNCONFIRMED"], data)
                if componentsschemas_blocker_code_type_6 != "DRAFT_UNCONFIRMED":
                    raise ValueError(
                        f"/components/schemas/BlockerCode_type_6 must match const 'DRAFT_UNCONFIRMED', got '{componentsschemas_blocker_code_type_6}'"
                    )
                return componentsschemas_blocker_code_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "AWS_REGION_CHECK_INCONCLUSIVE"):
                    raise TypeError()
                componentsschemas_blocker_code_type_7 = cast(
                    Literal["AWS_REGION_CHECK_INCONCLUSIVE"], data
                )
                if componentsschemas_blocker_code_type_7 != "AWS_REGION_CHECK_INCONCLUSIVE":
                    raise ValueError(
                        f"/components/schemas/BlockerCode_type_7 must match const 'AWS_REGION_CHECK_INCONCLUSIVE', got '{componentsschemas_blocker_code_type_7}'"
                    )
                return componentsschemas_blocker_code_type_7
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CLOUD_SCOPE_EMPTY"):
                    raise TypeError()
                componentsschemas_blocker_code_type_8 = cast(Literal["CLOUD_SCOPE_EMPTY"], data)
                if componentsschemas_blocker_code_type_8 != "CLOUD_SCOPE_EMPTY":
                    raise ValueError(
                        f"/components/schemas/BlockerCode_type_8 must match const 'CLOUD_SCOPE_EMPTY', got '{componentsschemas_blocker_code_type_8}'"
                    )
                return componentsschemas_blocker_code_type_8
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CLOUD_SOURCE_UNAVAILABLE"):
                    raise TypeError()
                componentsschemas_blocker_code_type_9 = cast(
                    Literal["CLOUD_SOURCE_UNAVAILABLE"], data
                )
                if componentsschemas_blocker_code_type_9 != "CLOUD_SOURCE_UNAVAILABLE":
                    raise ValueError(
                        f"/components/schemas/BlockerCode_type_9 must match const 'CLOUD_SOURCE_UNAVAILABLE', got '{componentsschemas_blocker_code_type_9}'"
                    )
                return componentsschemas_blocker_code_type_9
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "GCP_ENROLLMENT_PENDING"):
                    raise TypeError()
                componentsschemas_blocker_code_type_10 = cast(
                    Literal["GCP_ENROLLMENT_PENDING"], data
                )
                if componentsschemas_blocker_code_type_10 != "GCP_ENROLLMENT_PENDING":
                    raise ValueError(
                        f"/components/schemas/BlockerCode_type_10 must match const 'GCP_ENROLLMENT_PENDING', got '{componentsschemas_blocker_code_type_10}'"
                    )
                return componentsschemas_blocker_code_type_10
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CLOUD_NOT_CONNECTED"):
                    raise TypeError()
                componentsschemas_blocker_code_type_11 = cast(Literal["CLOUD_NOT_CONNECTED"], data)
                if componentsschemas_blocker_code_type_11 != "CLOUD_NOT_CONNECTED":
                    raise ValueError(
                        f"/components/schemas/BlockerCode_type_11 must match const 'CLOUD_NOT_CONNECTED', got '{componentsschemas_blocker_code_type_11}'"
                    )
                return componentsschemas_blocker_code_type_11
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "GCP_POPULATION_EMPTY"):
                    raise TypeError()
                componentsschemas_blocker_code_type_12 = cast(Literal["GCP_POPULATION_EMPTY"], data)
                if componentsschemas_blocker_code_type_12 != "GCP_POPULATION_EMPTY":
                    raise ValueError(
                        f"/components/schemas/BlockerCode_type_12 must match const 'GCP_POPULATION_EMPTY', got '{componentsschemas_blocker_code_type_12}'"
                    )
                return componentsschemas_blocker_code_type_12
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "SETUP_NOT_STARTED"):
                    raise TypeError()
                componentsschemas_blocker_code_type_13 = cast(Literal["SETUP_NOT_STARTED"], data)
                if componentsschemas_blocker_code_type_13 != "SETUP_NOT_STARTED":
                    raise ValueError(
                        f"/components/schemas/BlockerCode_type_13 must match const 'SETUP_NOT_STARTED', got '{componentsschemas_blocker_code_type_13}'"
                    )
                return componentsschemas_blocker_code_type_13
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "PULL_REQUEST_REVIEWS_OFF"):
                    raise TypeError()
                componentsschemas_blocker_code_type_14 = cast(
                    Literal["PULL_REQUEST_REVIEWS_OFF"], data
                )
                if componentsschemas_blocker_code_type_14 != "PULL_REQUEST_REVIEWS_OFF":
                    raise ValueError(
                        f"/components/schemas/BlockerCode_type_14 must match const 'PULL_REQUEST_REVIEWS_OFF', got '{componentsschemas_blocker_code_type_14}'"
                    )
                return componentsschemas_blocker_code_type_14
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "REPOSITORY_SCAN_RUNNING"):
                    raise TypeError()
                componentsschemas_blocker_code_type_15 = cast(
                    Literal["REPOSITORY_SCAN_RUNNING"], data
                )
                if componentsschemas_blocker_code_type_15 != "REPOSITORY_SCAN_RUNNING":
                    raise ValueError(
                        f"/components/schemas/BlockerCode_type_15 must match const 'REPOSITORY_SCAN_RUNNING', got '{componentsschemas_blocker_code_type_15}'"
                    )
                return componentsschemas_blocker_code_type_15
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "FIRST_REVIEW_RUNNING"):
                    raise TypeError()
                componentsschemas_blocker_code_type_16 = cast(Literal["FIRST_REVIEW_RUNNING"], data)
                if componentsschemas_blocker_code_type_16 != "FIRST_REVIEW_RUNNING":
                    raise ValueError(
                        f"/components/schemas/BlockerCode_type_16 must match const 'FIRST_REVIEW_RUNNING', got '{componentsschemas_blocker_code_type_16}'"
                    )
                return componentsschemas_blocker_code_type_16
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "REVIEW_MODEL_SETUP_REQUIRED"):
                raise TypeError()
            componentsschemas_blocker_code_type_17 = cast(
                Literal["REVIEW_MODEL_SETUP_REQUIRED"], data
            )
            if componentsschemas_blocker_code_type_17 != "REVIEW_MODEL_SETUP_REQUIRED":
                raise ValueError(
                    f"/components/schemas/BlockerCode_type_17 must match const 'REVIEW_MODEL_SETUP_REQUIRED', got '{componentsschemas_blocker_code_type_17}'"
                )
            return componentsschemas_blocker_code_type_17

        code = _parse_code(d.pop("code"))

        deferrable = d.pop("deferrable")

        detail = d.pop("detail")

        lane = Lane(d.pop("lane"))

        def _parse_owner(
            data: object,
        ) -> (
            BlockerOwnerType0
            | Literal["GOOGLE_CLOUD_ADMIN"]
            | Literal["PROOFLINE_OPERATOR"]
            | Literal["SYSTEM"]
        ):
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_blocker_owner_type_0 = BlockerOwnerType0(data)

                return componentsschemas_blocker_owner_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "SYSTEM"):
                    raise TypeError()
                componentsschemas_blocker_owner_type_1 = cast(Literal["SYSTEM"], data)
                if componentsschemas_blocker_owner_type_1 != "SYSTEM":
                    raise ValueError(
                        f"/components/schemas/BlockerOwner_type_1 must match const 'SYSTEM', got '{componentsschemas_blocker_owner_type_1}'"
                    )
                return componentsschemas_blocker_owner_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "GOOGLE_CLOUD_ADMIN"):
                    raise TypeError()
                componentsschemas_blocker_owner_type_2 = cast(Literal["GOOGLE_CLOUD_ADMIN"], data)
                if componentsschemas_blocker_owner_type_2 != "GOOGLE_CLOUD_ADMIN":
                    raise ValueError(
                        f"/components/schemas/BlockerOwner_type_2 must match const 'GOOGLE_CLOUD_ADMIN', got '{componentsschemas_blocker_owner_type_2}'"
                    )
                return componentsschemas_blocker_owner_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "PROOFLINE_OPERATOR"):
                raise TypeError()
            componentsschemas_blocker_owner_type_3 = cast(Literal["PROOFLINE_OPERATOR"], data)
            if componentsschemas_blocker_owner_type_3 != "PROOFLINE_OPERATOR":
                raise ValueError(
                    f"/components/schemas/BlockerOwner_type_3 must match const 'PROOFLINE_OPERATOR', got '{componentsschemas_blocker_owner_type_3}'"
                )
            return componentsschemas_blocker_owner_type_3

        owner = _parse_owner(d.pop("owner"))

        since = datetime.datetime.fromisoformat(d.pop("since"))

        subject = Subject.from_dict(d.pop("subject"))

        def _parse_action(data: object) -> BlockerAction | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                action_type_0 = BlockerAction.from_dict(data)

                return action_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BlockerAction | None | Unset, data)

        action = _parse_action(d.pop("action", UNSET))

        def _parse_expected_within_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expected_within_seconds = _parse_expected_within_seconds(
            d.pop("expected_within_seconds", UNSET)
        )

        def _parse_diagnosis(data: object) -> None | SetupDiagnosis | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                diagnosis_type_0 = SetupDiagnosis.from_dict(data)

                return diagnosis_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SetupDiagnosis | Unset, data)

        diagnosis = _parse_diagnosis(d.pop("diagnosis", UNSET))

        blocker = cls(
            code=code,
            deferrable=deferrable,
            detail=detail,
            lane=lane,
            owner=owner,
            since=since,
            subject=subject,
            action=action,
            expected_within_seconds=expected_within_seconds,
            diagnosis=diagnosis,
        )

        blocker.additional_properties = d
        return blocker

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
