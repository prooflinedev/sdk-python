from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.configuration_change_cited_file import ConfigurationChangeCitedFile
    from ..models.propose_change_parameters import ProposeChangeParameters


T = TypeVar("T", bound="ProposeChange")


@_attrs_define
class ProposeChange:
    """
    Attributes:
        operation (str): A catalog operation name, as `list_operations` lists it.
        request_id (UUID): A new UUID for this proposal. Retrying with the same ID returns the
             same change.
        cited_files (list[ConfigurationChangeCitedFile] | Unset): The pinned repository files the agent read to infer a
            value, each at
             its full commit SHA. Leave it empty for values the person typed.
        expected_revision (None | str | Unset): The `revision` `describe_operation` returned. When present, a value
             that has moved since refuses the proposal.
        input_ (Any | Unset): The request body, as the operation's `input_schema` describes it.
             Leave it out for an operation without a body.
        parameters (ProposeChangeParameters | Unset): The parameters `list_operations` names for the operation: its path
             parameters other than `org_id`, by the names in its route, and any
             that select the value it changes. Each value is an ID or a slug.
    """

    operation: str
    request_id: UUID
    cited_files: list[ConfigurationChangeCitedFile] | Unset = UNSET
    expected_revision: None | str | Unset = UNSET
    input_: Any | Unset = UNSET
    parameters: ProposeChangeParameters | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        operation = self.operation

        request_id = str(self.request_id)

        cited_files: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cited_files, Unset):
            cited_files = []
            for cited_files_item_data in self.cited_files:
                cited_files_item = cited_files_item_data.to_dict()
                cited_files.append(cited_files_item)

        expected_revision: None | str | Unset
        if isinstance(self.expected_revision, Unset):
            expected_revision = UNSET
        else:
            expected_revision = self.expected_revision

        input_ = self.input_

        parameters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.parameters, Unset):
            parameters = self.parameters.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "operation": operation,
                "request_id": request_id,
            }
        )
        if cited_files is not UNSET:
            field_dict["cited_files"] = cited_files
        if expected_revision is not UNSET:
            field_dict["expected_revision"] = expected_revision
        if input_ is not UNSET:
            field_dict["input"] = input_
        if parameters is not UNSET:
            field_dict["parameters"] = parameters

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.configuration_change_cited_file import ConfigurationChangeCitedFile  # noqa: PLC0415
        from ..models.propose_change_parameters import ProposeChangeParameters  # noqa: PLC0415

        d = dict(src_dict)
        operation = d.pop("operation")

        request_id = UUID(d.pop("request_id"))

        _cited_files = d.pop("cited_files", UNSET)
        cited_files: list[ConfigurationChangeCitedFile] | Unset = UNSET
        if _cited_files is not UNSET:
            cited_files = []
            for cited_files_item_data in _cited_files:
                cited_files_item = ConfigurationChangeCitedFile.from_dict(cited_files_item_data)

                cited_files.append(cited_files_item)

        def _parse_expected_revision(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expected_revision = _parse_expected_revision(d.pop("expected_revision", UNSET))

        input_ = d.pop("input", UNSET)

        _parameters = d.pop("parameters", UNSET)
        parameters: ProposeChangeParameters | Unset
        if isinstance(_parameters, Unset):
            parameters = UNSET
        else:
            parameters = ProposeChangeParameters.from_dict(_parameters)

        propose_change = cls(
            operation=operation,
            request_id=request_id,
            cited_files=cited_files,
            expected_revision=expected_revision,
            input_=input_,
            parameters=parameters,
        )

        return propose_change
