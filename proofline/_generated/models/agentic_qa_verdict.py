from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AgenticQaVerdict")


@_attrs_define
class AgenticQaVerdict:
    """The rubric's verdict on an observation.

    Attributes:
        classification (Literal['DECLINED_KNOWN'] | Literal['DUPLICATE'] | Literal['FUNCTIONAL_BUG'] |
            Literal['INTERMITTENT_OBSERVATION'] | Literal['PREFERENCE'] | Literal['UNCONFIRMED'] |
            Literal['VISUAL_DEFECT']): The rubric's verdict on one observation. Only the first two are filed.
        decided_at (datetime.datetime):
        publishable (bool): Whether this verdict may be filed as a new ticket.
        reason (str): Why, by name, such as `REPRODUCED` or `NO_EXPECTED_SOURCE`.
    """

    classification: (
        Literal["DECLINED_KNOWN"]
        | Literal["DUPLICATE"]
        | Literal["FUNCTIONAL_BUG"]
        | Literal["INTERMITTENT_OBSERVATION"]
        | Literal["PREFERENCE"]
        | Literal["UNCONFIRMED"]
        | Literal["VISUAL_DEFECT"]
    )
    decided_at: datetime.datetime
    publishable: bool
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        classification: (
            Literal["DECLINED_KNOWN"]
            | Literal["DUPLICATE"]
            | Literal["FUNCTIONAL_BUG"]
            | Literal["INTERMITTENT_OBSERVATION"]
            | Literal["PREFERENCE"]
            | Literal["UNCONFIRMED"]
            | Literal["VISUAL_DEFECT"]
        )
        classification = self.classification

        decided_at = self.decided_at.isoformat()

        publishable = self.publishable

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "classification": classification,
                "decided_at": decided_at,
                "publishable": publishable,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_classification(
            data: object,
        ) -> (
            Literal["DECLINED_KNOWN"]
            | Literal["DUPLICATE"]
            | Literal["FUNCTIONAL_BUG"]
            | Literal["INTERMITTENT_OBSERVATION"]
            | Literal["PREFERENCE"]
            | Literal["UNCONFIRMED"]
            | Literal["VISUAL_DEFECT"]
        ):
            try:
                if not (type(data) is str and data == "FUNCTIONAL_BUG"):
                    raise TypeError()
                componentsschemas_agentic_qa_classification_type_0 = cast(
                    Literal["FUNCTIONAL_BUG"], data
                )
                if componentsschemas_agentic_qa_classification_type_0 != "FUNCTIONAL_BUG":
                    raise ValueError(
                        f"/components/schemas/AgenticQaClassification_type_0 must match const 'FUNCTIONAL_BUG', got '{componentsschemas_agentic_qa_classification_type_0}'"
                    )
                return componentsschemas_agentic_qa_classification_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "VISUAL_DEFECT"):
                    raise TypeError()
                componentsschemas_agentic_qa_classification_type_1 = cast(
                    Literal["VISUAL_DEFECT"], data
                )
                if componentsschemas_agentic_qa_classification_type_1 != "VISUAL_DEFECT":
                    raise ValueError(
                        f"/components/schemas/AgenticQaClassification_type_1 must match const 'VISUAL_DEFECT', got '{componentsschemas_agentic_qa_classification_type_1}'"
                    )
                return componentsschemas_agentic_qa_classification_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "DUPLICATE"):
                    raise TypeError()
                componentsschemas_agentic_qa_classification_type_2 = cast(
                    Literal["DUPLICATE"], data
                )
                if componentsschemas_agentic_qa_classification_type_2 != "DUPLICATE":
                    raise ValueError(
                        f"/components/schemas/AgenticQaClassification_type_2 must match const 'DUPLICATE', got '{componentsschemas_agentic_qa_classification_type_2}'"
                    )
                return componentsschemas_agentic_qa_classification_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "DECLINED_KNOWN"):
                    raise TypeError()
                componentsschemas_agentic_qa_classification_type_3 = cast(
                    Literal["DECLINED_KNOWN"], data
                )
                if componentsschemas_agentic_qa_classification_type_3 != "DECLINED_KNOWN":
                    raise ValueError(
                        f"/components/schemas/AgenticQaClassification_type_3 must match const 'DECLINED_KNOWN', got '{componentsschemas_agentic_qa_classification_type_3}'"
                    )
                return componentsschemas_agentic_qa_classification_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "INTERMITTENT_OBSERVATION"):
                    raise TypeError()
                componentsschemas_agentic_qa_classification_type_4 = cast(
                    Literal["INTERMITTENT_OBSERVATION"], data
                )
                if componentsschemas_agentic_qa_classification_type_4 != "INTERMITTENT_OBSERVATION":
                    raise ValueError(
                        f"/components/schemas/AgenticQaClassification_type_4 must match const 'INTERMITTENT_OBSERVATION', got '{componentsschemas_agentic_qa_classification_type_4}'"
                    )
                return componentsschemas_agentic_qa_classification_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "UNCONFIRMED"):
                    raise TypeError()
                componentsschemas_agentic_qa_classification_type_5 = cast(
                    Literal["UNCONFIRMED"], data
                )
                if componentsschemas_agentic_qa_classification_type_5 != "UNCONFIRMED":
                    raise ValueError(
                        f"/components/schemas/AgenticQaClassification_type_5 must match const 'UNCONFIRMED', got '{componentsschemas_agentic_qa_classification_type_5}'"
                    )
                return componentsschemas_agentic_qa_classification_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "PREFERENCE"):
                raise TypeError()
            componentsschemas_agentic_qa_classification_type_6 = cast(Literal["PREFERENCE"], data)
            if componentsschemas_agentic_qa_classification_type_6 != "PREFERENCE":
                raise ValueError(
                    f"/components/schemas/AgenticQaClassification_type_6 must match const 'PREFERENCE', got '{componentsschemas_agentic_qa_classification_type_6}'"
                )
            return componentsschemas_agentic_qa_classification_type_6

        classification = _parse_classification(d.pop("classification"))

        decided_at = datetime.datetime.fromisoformat(d.pop("decided_at"))

        publishable = d.pop("publishable")

        reason = d.pop("reason")

        agentic_qa_verdict = cls(
            classification=classification,
            decided_at=decided_at,
            publishable=publishable,
            reason=reason,
        )

        agentic_qa_verdict.additional_properties = d
        return agentic_qa_verdict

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
