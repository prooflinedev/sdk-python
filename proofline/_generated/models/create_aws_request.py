from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.optional_read_type_0 import OptionalReadType0
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateAwsRequest")


@_attrs_define
class CreateAwsRequest:
    """What a new connection's role leaves out. Without a body, a new connection
    reads everything the manifest grants, and a resumed one keeps its choice.

       Attributes:
           omitted_reads (list[Literal['DYNAMODB_TABLES'] | Literal['ECS_TASK_DEFINITIONS'] | Literal['SSM_PARAMETERS'] |
               OptionalReadType0] | None | Unset): Optional reads the role leaves out, such as `ECS_TASK_DEFINITIONS`.
                Omit this field to keep a resumed handshake’s existing choices.
                Use set_aws_reads to change them.
           aws_account_id (None | str | Unset): Required for setup tokens. The twelve digits include leading zeros.
           installer (Literal['CLOUDFORMATION'] | Literal['OTHER_TOOLING'] | None | Unset): The installer chosen for a new
               named account.
           regions (list[str] | None | Unset): Required with aws_account_id. The first region opens the stack form.
    """

    omitted_reads: (
        list[
            Literal["DYNAMODB_TABLES"]
            | Literal["ECS_TASK_DEFINITIONS"]
            | Literal["SSM_PARAMETERS"]
            | OptionalReadType0
        ]
        | None
        | Unset
    ) = UNSET
    aws_account_id: None | str | Unset = UNSET
    installer: Literal["CLOUDFORMATION"] | Literal["OTHER_TOOLING"] | None | Unset = UNSET
    regions: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        omitted_reads: (
            list[
                Literal["DYNAMODB_TABLES"]
                | Literal["ECS_TASK_DEFINITIONS"]
                | Literal["SSM_PARAMETERS"]
                | str
            ]
            | None
            | Unset
        )
        if isinstance(self.omitted_reads, Unset):
            omitted_reads = UNSET
        elif isinstance(self.omitted_reads, list):
            omitted_reads = []
            for omitted_reads_type_0_item_data in self.omitted_reads:
                omitted_reads_type_0_item: (
                    Literal["DYNAMODB_TABLES"]
                    | Literal["ECS_TASK_DEFINITIONS"]
                    | Literal["SSM_PARAMETERS"]
                    | str
                )
                if isinstance(omitted_reads_type_0_item_data, OptionalReadType0):
                    omitted_reads_type_0_item = omitted_reads_type_0_item_data.value
                else:
                    omitted_reads_type_0_item = omitted_reads_type_0_item_data
                omitted_reads.append(omitted_reads_type_0_item)

        else:
            omitted_reads = self.omitted_reads

        aws_account_id: None | str | Unset
        if isinstance(self.aws_account_id, Unset):
            aws_account_id = UNSET
        else:
            aws_account_id = self.aws_account_id

        installer: Literal["CLOUDFORMATION"] | Literal["OTHER_TOOLING"] | None | Unset
        if isinstance(self.installer, Unset):
            installer = UNSET
        else:
            installer = self.installer

        regions: list[str] | None | Unset
        if isinstance(self.regions, Unset):
            regions = UNSET
        elif isinstance(self.regions, list):
            regions = self.regions

        else:
            regions = self.regions

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if omitted_reads is not UNSET:
            field_dict["omitted_reads"] = omitted_reads
        if aws_account_id is not UNSET:
            field_dict["aws_account_id"] = aws_account_id
        if installer is not UNSET:
            field_dict["installer"] = installer
        if regions is not UNSET:
            field_dict["regions"] = regions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_omitted_reads(
            data: object,
        ) -> (
            list[
                Literal["DYNAMODB_TABLES"]
                | Literal["ECS_TASK_DEFINITIONS"]
                | Literal["SSM_PARAMETERS"]
                | OptionalReadType0
            ]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                omitted_reads_type_0 = []
                _omitted_reads_type_0 = data
                for omitted_reads_type_0_item_data in _omitted_reads_type_0:

                    def _parse_omitted_reads_type_0_item(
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
                            componentsschemas_optional_read_type_2 = cast(
                                Literal["DYNAMODB_TABLES"], data
                            )
                            if componentsschemas_optional_read_type_2 != "DYNAMODB_TABLES":
                                raise ValueError(
                                    f"/components/schemas/OptionalRead_type_2 must match const 'DYNAMODB_TABLES', got '{componentsschemas_optional_read_type_2}'"
                                )
                            return componentsschemas_optional_read_type_2
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        if not (type(data) is str and data == "SSM_PARAMETERS"):
                            raise TypeError()
                        componentsschemas_optional_read_type_3 = cast(
                            Literal["SSM_PARAMETERS"], data
                        )
                        if componentsschemas_optional_read_type_3 != "SSM_PARAMETERS":
                            raise ValueError(
                                f"/components/schemas/OptionalRead_type_3 must match const 'SSM_PARAMETERS', got '{componentsschemas_optional_read_type_3}'"
                            )
                        return componentsschemas_optional_read_type_3

                    omitted_reads_type_0_item = _parse_omitted_reads_type_0_item(
                        omitted_reads_type_0_item_data
                    )

                    omitted_reads_type_0.append(omitted_reads_type_0_item)

                return omitted_reads_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[
                    Literal["DYNAMODB_TABLES"]
                    | Literal["ECS_TASK_DEFINITIONS"]
                    | Literal["SSM_PARAMETERS"]
                    | OptionalReadType0
                ]
                | None
                | Unset,
                data,
            )

        omitted_reads = _parse_omitted_reads(d.pop("omitted_reads", UNSET))

        def _parse_aws_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        aws_account_id = _parse_aws_account_id(d.pop("aws_account_id", UNSET))

        def _parse_installer(
            data: object,
        ) -> Literal["CLOUDFORMATION"] | Literal["OTHER_TOOLING"] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "CLOUDFORMATION"):
                    raise TypeError()
                componentsschemas_installer_type_0 = cast(Literal["CLOUDFORMATION"], data)
                if componentsschemas_installer_type_0 != "CLOUDFORMATION":
                    raise ValueError(
                        f"/components/schemas/Installer_type_0 must match const 'CLOUDFORMATION', got '{componentsschemas_installer_type_0}'"
                    )
                return componentsschemas_installer_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "OTHER_TOOLING"):
                    raise TypeError()
                componentsschemas_installer_type_1 = cast(Literal["OTHER_TOOLING"], data)
                if componentsschemas_installer_type_1 != "OTHER_TOOLING":
                    raise ValueError(
                        f"/components/schemas/Installer_type_1 must match const 'OTHER_TOOLING', got '{componentsschemas_installer_type_1}'"
                    )
                return componentsschemas_installer_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Literal["CLOUDFORMATION"] | Literal["OTHER_TOOLING"] | None | Unset, data)

        installer = _parse_installer(d.pop("installer", UNSET))

        def _parse_regions(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                regions_type_0 = cast(list[str], data)

                return regions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        regions = _parse_regions(d.pop("regions", UNSET))

        create_aws_request = cls(
            omitted_reads=omitted_reads,
            aws_account_id=aws_account_id,
            installer=installer,
            regions=regions,
        )

        return create_aws_request
