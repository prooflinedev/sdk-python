from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.connection_status import ConnectionStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.alarm_intake_view import AlarmIntakeView
    from ..models.aws_organizations_reader_view import AwsOrganizationsReaderView
    from ..models.metric_read_denial import MetricReadDenial
    from ..models.optional_read_view import OptionalReadView
    from ..models.stack_handshake import StackHandshake
    from ..models.stack_set_update import StackSetUpdate
    from ..models.terraform_update import TerraformUpdate


T = TypeVar("T", bound="AwsConnectionView")


@_attrs_define
class AwsConnectionView:
    """One connection plus everything needed to launch, resume, or repair its
    stack.

    The handshake travels with every read rather than only with the response
    that created the connection. Returning it once meant a customer who
    navigated away mid-onboarding came back to a pending connection with no
    route to the template — the stack details existed only in a response they
    no longer had.

       Attributes:
           alarm_intakes (list[AlarmIntakeView]): Operator-provisioned `CloudWatch` alarm intake bindings for this
                connection. The installation files offer alarm forwarding only for a
                binding in the installation region, prefilled with these values.
           cloudformation (StackHandshake): Everything the customer needs to launch the stack.

                In descending order of convenience: a console link that pre-fills every
                field, a single shell command, or the raw template to inspect and upload
                by hand.
           created_at (datetime.datetime): When the handshake began. A pending connection waits on a person, and
                its age tells them whether it is the setup they started or one to remove.
           external_id (str): External ID used in the role's trust policy to prevent confused-deputy access.
           id (UUID):
           metric_read_denials (list[MetricReadDenial]): Each region the organization's environments link this connection
               in
                where its recorded probe denied the `CloudWatch` metric read. The
                server refuses a `CloudWatch` signal there, so the signal form marks
                the account before it is chosen.
           omitted_reads (list[OptionalReadView]): The optional reads this connection's role leaves out, with what each
                costs. Every rendering of the role omits them.
           permission_manifest_version (str):
           status (ConnectionStatus):
           verification_generation (int): Which confirmation the current verification watch belongs to. Serialized
                so the UI can tell a stale poll from a fresh one.
           versioning_buckets (list[str]): The S3 buckets this connection opted in to having their versioning
                setting read, sorted. Its role template grants
                `s3:GetBucketVersioning` on these alone; empty reads none.
           aws_account_id (None | str | Unset):
           connection_set (None | StackSetUpdate | TerraformUpdate | Unset): How the onboarding connection set that minted
               this connection installs
                its role, with the update for that `StackSet` or Terraform file. Absent
                for a connection no set minted, whose role `cloudformation` installs.
           installer (Literal['CLOUDFORMATION'] | Literal['OTHER_TOOLING'] | None | Unset): How the account creates its
               role. Null until the installer is chosen.
           last_verified_at (datetime.datetime | None | Unset):
           name (None | str | Unset): Optional display label. When absent, the console shows the account ID.
           organizations_reader (AwsOrganizationsReaderView | None | Unset): The Organizations reader the administrator
               configured. If absent,
                service control policy evidence still needs setup.
           revision (None | str | Unset): Opaque validator for a display-name edit.
           role_arn (None | str | Unset):
           setup_revision (None | str | Unset): Quote this revision in If-Match for setup edits and discard.
           status_detail (None | str | Unset):
           verification_last_checked_at (datetime.datetime | None | Unset): When verification last called `sts:AssumeRole`
               for this connection.
                The slow watch runs for up to fourteen days, so "not assumable yet"
                is only useful beside the age of the answer.
           verification_parked_at (datetime.datetime | None | Unset): When the slow watch stopped checking a pending
               connection. Null while it runs.
           verification_watch (Literal['FAST'] | Literal['SLOW'] | None | Unset): Which watch the current generation
               started, or `None` before any
                confirmation. The screen states how long Proofline will keep checking
                from this, never from `installer`: an own-tooling connection whose
                administrator said the apply ran is being watched fast.
           public_access_buckets (list[str] | Unset): The S3 buckets this connection opted in to having their public access
                block read, sorted. Its role template grants
                `s3:GetBucketPublicAccessBlock` on these alone; empty reads none.
           role_name (None | str | Unset): Name of the IAM role for this connection.
    """

    alarm_intakes: list[AlarmIntakeView]
    cloudformation: StackHandshake
    created_at: datetime.datetime
    external_id: str
    id: UUID
    metric_read_denials: list[MetricReadDenial]
    omitted_reads: list[OptionalReadView]
    permission_manifest_version: str
    status: ConnectionStatus
    verification_generation: int
    versioning_buckets: list[str]
    aws_account_id: None | str | Unset = UNSET
    connection_set: None | StackSetUpdate | TerraformUpdate | Unset = UNSET
    installer: Literal["CLOUDFORMATION"] | Literal["OTHER_TOOLING"] | None | Unset = UNSET
    last_verified_at: datetime.datetime | None | Unset = UNSET
    name: None | str | Unset = UNSET
    organizations_reader: AwsOrganizationsReaderView | None | Unset = UNSET
    revision: None | str | Unset = UNSET
    role_arn: None | str | Unset = UNSET
    setup_revision: None | str | Unset = UNSET
    status_detail: None | str | Unset = UNSET
    verification_last_checked_at: datetime.datetime | None | Unset = UNSET
    verification_parked_at: datetime.datetime | None | Unset = UNSET
    verification_watch: Literal["FAST"] | Literal["SLOW"] | None | Unset = UNSET
    public_access_buckets: list[str] | Unset = UNSET
    role_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.aws_organizations_reader_view import AwsOrganizationsReaderView  # noqa: PLC0415
        from ..models.stack_set_update import StackSetUpdate  # noqa: PLC0415
        from ..models.terraform_update import TerraformUpdate  # noqa: PLC0415

        alarm_intakes = []
        for alarm_intakes_item_data in self.alarm_intakes:
            alarm_intakes_item = alarm_intakes_item_data.to_dict()
            alarm_intakes.append(alarm_intakes_item)

        cloudformation = self.cloudformation.to_dict()

        created_at = self.created_at.isoformat()

        external_id = self.external_id

        id = str(self.id)

        metric_read_denials = []
        for metric_read_denials_item_data in self.metric_read_denials:
            metric_read_denials_item = metric_read_denials_item_data.to_dict()
            metric_read_denials.append(metric_read_denials_item)

        omitted_reads = []
        for omitted_reads_item_data in self.omitted_reads:
            omitted_reads_item = omitted_reads_item_data.to_dict()
            omitted_reads.append(omitted_reads_item)

        permission_manifest_version = self.permission_manifest_version

        status = self.status.value

        verification_generation = self.verification_generation

        versioning_buckets = self.versioning_buckets

        aws_account_id: None | str | Unset
        if isinstance(self.aws_account_id, Unset):
            aws_account_id = UNSET
        else:
            aws_account_id = self.aws_account_id

        connection_set: dict[str, Any] | None | Unset
        if isinstance(self.connection_set, Unset):
            connection_set = UNSET
        elif isinstance(self.connection_set, StackSetUpdate):
            connection_set = self.connection_set.to_dict()
        elif isinstance(self.connection_set, TerraformUpdate):
            connection_set = self.connection_set.to_dict()
        else:
            connection_set = self.connection_set

        installer: Literal["CLOUDFORMATION"] | Literal["OTHER_TOOLING"] | None | Unset
        if isinstance(self.installer, Unset):
            installer = UNSET
        else:
            installer = self.installer

        last_verified_at: None | str | Unset
        if isinstance(self.last_verified_at, Unset):
            last_verified_at = UNSET
        elif isinstance(self.last_verified_at, datetime.datetime):
            last_verified_at = self.last_verified_at.isoformat()
        else:
            last_verified_at = self.last_verified_at

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        organizations_reader: dict[str, Any] | None | Unset
        if isinstance(self.organizations_reader, Unset):
            organizations_reader = UNSET
        elif isinstance(self.organizations_reader, AwsOrganizationsReaderView):
            organizations_reader = self.organizations_reader.to_dict()
        else:
            organizations_reader = self.organizations_reader

        revision: None | str | Unset
        if isinstance(self.revision, Unset):
            revision = UNSET
        else:
            revision = self.revision

        role_arn: None | str | Unset
        if isinstance(self.role_arn, Unset):
            role_arn = UNSET
        else:
            role_arn = self.role_arn

        setup_revision: None | str | Unset
        if isinstance(self.setup_revision, Unset):
            setup_revision = UNSET
        else:
            setup_revision = self.setup_revision

        status_detail: None | str | Unset
        if isinstance(self.status_detail, Unset):
            status_detail = UNSET
        else:
            status_detail = self.status_detail

        verification_last_checked_at: None | str | Unset
        if isinstance(self.verification_last_checked_at, Unset):
            verification_last_checked_at = UNSET
        elif isinstance(self.verification_last_checked_at, datetime.datetime):
            verification_last_checked_at = self.verification_last_checked_at.isoformat()
        else:
            verification_last_checked_at = self.verification_last_checked_at

        verification_parked_at: None | str | Unset
        if isinstance(self.verification_parked_at, Unset):
            verification_parked_at = UNSET
        elif isinstance(self.verification_parked_at, datetime.datetime):
            verification_parked_at = self.verification_parked_at.isoformat()
        else:
            verification_parked_at = self.verification_parked_at

        verification_watch: Literal["FAST"] | Literal["SLOW"] | None | Unset
        if isinstance(self.verification_watch, Unset):
            verification_watch = UNSET
        else:
            verification_watch = self.verification_watch

        public_access_buckets: list[str] | Unset = UNSET
        if not isinstance(self.public_access_buckets, Unset):
            public_access_buckets = self.public_access_buckets

        role_name: None | str | Unset
        if isinstance(self.role_name, Unset):
            role_name = UNSET
        else:
            role_name = self.role_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "alarm_intakes": alarm_intakes,
                "cloudformation": cloudformation,
                "created_at": created_at,
                "external_id": external_id,
                "id": id,
                "metric_read_denials": metric_read_denials,
                "omitted_reads": omitted_reads,
                "permission_manifest_version": permission_manifest_version,
                "status": status,
                "verification_generation": verification_generation,
                "versioning_buckets": versioning_buckets,
            }
        )
        if aws_account_id is not UNSET:
            field_dict["aws_account_id"] = aws_account_id
        if connection_set is not UNSET:
            field_dict["connection_set"] = connection_set
        if installer is not UNSET:
            field_dict["installer"] = installer
        if last_verified_at is not UNSET:
            field_dict["last_verified_at"] = last_verified_at
        if name is not UNSET:
            field_dict["name"] = name
        if organizations_reader is not UNSET:
            field_dict["organizations_reader"] = organizations_reader
        if revision is not UNSET:
            field_dict["revision"] = revision
        if role_arn is not UNSET:
            field_dict["role_arn"] = role_arn
        if setup_revision is not UNSET:
            field_dict["setup_revision"] = setup_revision
        if status_detail is not UNSET:
            field_dict["status_detail"] = status_detail
        if verification_last_checked_at is not UNSET:
            field_dict["verification_last_checked_at"] = verification_last_checked_at
        if verification_parked_at is not UNSET:
            field_dict["verification_parked_at"] = verification_parked_at
        if verification_watch is not UNSET:
            field_dict["verification_watch"] = verification_watch
        if public_access_buckets is not UNSET:
            field_dict["public_access_buckets"] = public_access_buckets
        if role_name is not UNSET:
            field_dict["role_name"] = role_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.alarm_intake_view import AlarmIntakeView  # noqa: PLC0415
        from ..models.aws_organizations_reader_view import AwsOrganizationsReaderView  # noqa: PLC0415
        from ..models.metric_read_denial import MetricReadDenial  # noqa: PLC0415
        from ..models.optional_read_view import OptionalReadView  # noqa: PLC0415
        from ..models.stack_handshake import StackHandshake  # noqa: PLC0415
        from ..models.stack_set_update import StackSetUpdate  # noqa: PLC0415
        from ..models.terraform_update import TerraformUpdate  # noqa: PLC0415

        d = dict(src_dict)
        alarm_intakes = []
        _alarm_intakes = d.pop("alarm_intakes")
        for alarm_intakes_item_data in _alarm_intakes:
            alarm_intakes_item = AlarmIntakeView.from_dict(alarm_intakes_item_data)

            alarm_intakes.append(alarm_intakes_item)

        cloudformation = StackHandshake.from_dict(d.pop("cloudformation"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        external_id = d.pop("external_id")

        id = UUID(d.pop("id"))

        metric_read_denials = []
        _metric_read_denials = d.pop("metric_read_denials")
        for metric_read_denials_item_data in _metric_read_denials:
            metric_read_denials_item = MetricReadDenial.from_dict(metric_read_denials_item_data)

            metric_read_denials.append(metric_read_denials_item)

        omitted_reads = []
        _omitted_reads = d.pop("omitted_reads")
        for omitted_reads_item_data in _omitted_reads:
            omitted_reads_item = OptionalReadView.from_dict(omitted_reads_item_data)

            omitted_reads.append(omitted_reads_item)

        permission_manifest_version = d.pop("permission_manifest_version")

        status = ConnectionStatus(d.pop("status"))

        verification_generation = d.pop("verification_generation")

        versioning_buckets = cast(list[str], d.pop("versioning_buckets"))

        def _parse_aws_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        aws_account_id = _parse_aws_account_id(d.pop("aws_account_id", UNSET))

        def _parse_connection_set(data: object) -> None | StackSetUpdate | TerraformUpdate | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_set_installation_type_0 = StackSetUpdate.from_dict(data)

                return componentsschemas_set_installation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_set_installation_type_1 = TerraformUpdate.from_dict(data)

                return componentsschemas_set_installation_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | StackSetUpdate | TerraformUpdate | Unset, data)

        connection_set = _parse_connection_set(d.pop("connection_set", UNSET))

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

        def _parse_last_verified_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_verified_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_verified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_verified_at = _parse_last_verified_at(d.pop("last_verified_at", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_organizations_reader(data: object) -> AwsOrganizationsReaderView | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                organizations_reader_type_0 = AwsOrganizationsReaderView.from_dict(data)

                return organizations_reader_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AwsOrganizationsReaderView | None | Unset, data)

        organizations_reader = _parse_organizations_reader(d.pop("organizations_reader", UNSET))

        def _parse_revision(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        revision = _parse_revision(d.pop("revision", UNSET))

        def _parse_role_arn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        role_arn = _parse_role_arn(d.pop("role_arn", UNSET))

        def _parse_setup_revision(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        setup_revision = _parse_setup_revision(d.pop("setup_revision", UNSET))

        def _parse_status_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_detail = _parse_status_detail(d.pop("status_detail", UNSET))

        def _parse_verification_last_checked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verification_last_checked_at_type_0 = datetime.datetime.fromisoformat(data)

                return verification_last_checked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        verification_last_checked_at = _parse_verification_last_checked_at(
            d.pop("verification_last_checked_at", UNSET)
        )

        def _parse_verification_parked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verification_parked_at_type_0 = datetime.datetime.fromisoformat(data)

                return verification_parked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        verification_parked_at = _parse_verification_parked_at(
            d.pop("verification_parked_at", UNSET)
        )

        def _parse_verification_watch(
            data: object,
        ) -> Literal["FAST"] | Literal["SLOW"] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "FAST"):
                    raise TypeError()
                componentsschemas_watch_type_0 = cast(Literal["FAST"], data)
                if componentsschemas_watch_type_0 != "FAST":
                    raise ValueError(
                        f"/components/schemas/Watch_type_0 must match const 'FAST', got '{componentsschemas_watch_type_0}'"
                    )
                return componentsschemas_watch_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "SLOW"):
                    raise TypeError()
                componentsschemas_watch_type_1 = cast(Literal["SLOW"], data)
                if componentsschemas_watch_type_1 != "SLOW":
                    raise ValueError(
                        f"/components/schemas/Watch_type_1 must match const 'SLOW', got '{componentsschemas_watch_type_1}'"
                    )
                return componentsschemas_watch_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Literal["FAST"] | Literal["SLOW"] | None | Unset, data)

        verification_watch = _parse_verification_watch(d.pop("verification_watch", UNSET))

        public_access_buckets = cast(list[str], d.pop("public_access_buckets", UNSET))

        def _parse_role_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        role_name = _parse_role_name(d.pop("role_name", UNSET))

        aws_connection_view = cls(
            alarm_intakes=alarm_intakes,
            cloudformation=cloudformation,
            created_at=created_at,
            external_id=external_id,
            id=id,
            metric_read_denials=metric_read_denials,
            omitted_reads=omitted_reads,
            permission_manifest_version=permission_manifest_version,
            status=status,
            verification_generation=verification_generation,
            versioning_buckets=versioning_buckets,
            aws_account_id=aws_account_id,
            connection_set=connection_set,
            installer=installer,
            last_verified_at=last_verified_at,
            name=name,
            organizations_reader=organizations_reader,
            revision=revision,
            role_arn=role_arn,
            setup_revision=setup_revision,
            status_detail=status_detail,
            verification_last_checked_at=verification_last_checked_at,
            verification_parked_at=verification_parked_at,
            verification_watch=verification_watch,
            public_access_buckets=public_access_buckets,
            role_name=role_name,
        )

        aws_connection_view.additional_properties = d
        return aws_connection_view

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
