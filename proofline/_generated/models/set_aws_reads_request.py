from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.optional_read_type_0 import OptionalReadType0

T = TypeVar("T", bound="SetAwsReadsRequest")


@_attrs_define
class SetAwsReadsRequest:
    """
    Attributes:
        omitted_reads (list[Literal['DYNAMODB_TABLES'] | Literal['ECS_TASK_DEFINITIONS'] | Literal['SSM_PARAMETERS'] |
            OptionalReadType0]): Every optional read the role leaves out; an empty list reads everything
             the manifest grants.
    """

    omitted_reads: list[
        Literal["DYNAMODB_TABLES"]
        | Literal["ECS_TASK_DEFINITIONS"]
        | Literal["SSM_PARAMETERS"]
        | OptionalReadType0
    ]

    def to_dict(self) -> dict[str, Any]:
        omitted_reads = []
        for omitted_reads_item_data in self.omitted_reads:
            omitted_reads_item: (
                Literal["DYNAMODB_TABLES"]
                | Literal["ECS_TASK_DEFINITIONS"]
                | Literal["SSM_PARAMETERS"]
                | str
            )
            if isinstance(omitted_reads_item_data, OptionalReadType0):
                omitted_reads_item = omitted_reads_item_data.value
            else:
                omitted_reads_item = omitted_reads_item_data
            omitted_reads.append(omitted_reads_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "omitted_reads": omitted_reads,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        omitted_reads = []
        _omitted_reads = d.pop("omitted_reads")
        for omitted_reads_item_data in _omitted_reads:

            def _parse_omitted_reads_item(
                data: object,
            ) -> (
                Literal["DYNAMODB_TABLES"]
                | Literal["ECS_TASK_DEFINITIONS"]
                | Literal["SSM_PARAMETERS"]
                | OptionalReadType0
            ):
                try:
                    if not isinstance(data, str):
                        raise TypeError()
                    componentsschemas_optional_read_type_0 = OptionalReadType0(data)

                    return componentsschemas_optional_read_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not (type(data) is str and data == "ECS_TASK_DEFINITIONS"):
                        raise TypeError()
                    componentsschemas_optional_read_type_1 = cast(
                        Literal["ECS_TASK_DEFINITIONS"], data
                    )
                    if componentsschemas_optional_read_type_1 != "ECS_TASK_DEFINITIONS":
                        raise ValueError(
                            f"/components/schemas/OptionalRead_type_1 must match const 'ECS_TASK_DEFINITIONS', got '{componentsschemas_optional_read_type_1}'"
                        )
                    return componentsschemas_optional_read_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not (type(data) is str and data == "DYNAMODB_TABLES"):
                        raise TypeError()
                    componentsschemas_optional_read_type_2 = cast(Literal["DYNAMODB_TABLES"], data)
                    if componentsschemas_optional_read_type_2 != "DYNAMODB_TABLES":
                        raise ValueError(
                            f"/components/schemas/OptionalRead_type_2 must match const 'DYNAMODB_TABLES', got '{componentsschemas_optional_read_type_2}'"
                        )
                    return componentsschemas_optional_read_type_2
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not (type(data) is str and data == "SSM_PARAMETERS"):
                    raise TypeError()
                componentsschemas_optional_read_type_3 = cast(Literal["SSM_PARAMETERS"], data)
                if componentsschemas_optional_read_type_3 != "SSM_PARAMETERS":
                    raise ValueError(
                        f"/components/schemas/OptionalRead_type_3 must match const 'SSM_PARAMETERS', got '{componentsschemas_optional_read_type_3}'"
                    )
                return componentsschemas_optional_read_type_3

            omitted_reads_item = _parse_omitted_reads_item(omitted_reads_item_data)

            omitted_reads.append(omitted_reads_item)

        set_aws_reads_request = cls(
            omitted_reads=omitted_reads,
        )

        return set_aws_reads_request
