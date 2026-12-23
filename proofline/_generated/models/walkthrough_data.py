from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.walkthrough_name import WalkthroughName
    from ..models.walkthrough_summary import WalkthroughSummary


T = TypeVar("T", bound="WalkthroughData")


@_attrs_define
class WalkthroughData:
    """A stored walkthrough. An authorized review with none still has its
    review identity and console link.

       Attributes:
           provider (str): The repository's recorded provider, `github` or `gitlab`, which names
                the change a pull request or a merge request.
           provider_host (str): The repository's recorded host, such as `github.com`, a GitHub
                Enterprise Server host or a GitLab host.
           repository_id (UUID):
           review_id (UUID):
           change_title (None | Unset | WalkthroughName): The pull request's or merge request's title. Absent when none is
                stored or it is withheld.
           head_commit_sha (None | str | Unset):
           repository_name (None | Unset | WalkthroughName): The repository's full name. Absent when withheld.
           walkthrough (None | Unset | WalkthroughSummary):
           walkthrough_url (None | str | Unset):
    """

    provider: str
    provider_host: str
    repository_id: UUID
    review_id: UUID
    change_title: None | Unset | WalkthroughName = UNSET
    head_commit_sha: None | str | Unset = UNSET
    repository_name: None | Unset | WalkthroughName = UNSET
    walkthrough: None | Unset | WalkthroughSummary = UNSET
    walkthrough_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.walkthrough_name import WalkthroughName  # noqa: PLC0415
        from ..models.walkthrough_summary import WalkthroughSummary  # noqa: PLC0415

        provider = self.provider

        provider_host = self.provider_host

        repository_id = str(self.repository_id)

        review_id = str(self.review_id)

        change_title: dict[str, Any] | None | Unset
        if isinstance(self.change_title, Unset):
            change_title = UNSET
        elif isinstance(self.change_title, WalkthroughName):
            change_title = self.change_title.to_dict()
        else:
            change_title = self.change_title

        head_commit_sha: None | str | Unset
        if isinstance(self.head_commit_sha, Unset):
            head_commit_sha = UNSET
        else:
            head_commit_sha = self.head_commit_sha

        repository_name: dict[str, Any] | None | Unset
        if isinstance(self.repository_name, Unset):
            repository_name = UNSET
        elif isinstance(self.repository_name, WalkthroughName):
            repository_name = self.repository_name.to_dict()
        else:
            repository_name = self.repository_name

        walkthrough: dict[str, Any] | None | Unset
        if isinstance(self.walkthrough, Unset):
            walkthrough = UNSET
        elif isinstance(self.walkthrough, WalkthroughSummary):
            walkthrough = self.walkthrough.to_dict()
        else:
            walkthrough = self.walkthrough

        walkthrough_url: None | str | Unset
        if isinstance(self.walkthrough_url, Unset):
            walkthrough_url = UNSET
        else:
            walkthrough_url = self.walkthrough_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "provider_host": provider_host,
                "repository_id": repository_id,
                "review_id": review_id,
            }
        )
        if change_title is not UNSET:
            field_dict["change_title"] = change_title
        if head_commit_sha is not UNSET:
            field_dict["head_commit_sha"] = head_commit_sha
        if repository_name is not UNSET:
            field_dict["repository_name"] = repository_name
        if walkthrough is not UNSET:
            field_dict["walkthrough"] = walkthrough
        if walkthrough_url is not UNSET:
            field_dict["walkthrough_url"] = walkthrough_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.walkthrough_name import WalkthroughName  # noqa: PLC0415
        from ..models.walkthrough_summary import WalkthroughSummary  # noqa: PLC0415

        d = dict(src_dict)
        provider = d.pop("provider")

        provider_host = d.pop("provider_host")

        repository_id = UUID(d.pop("repository_id"))

        review_id = UUID(d.pop("review_id"))

        def _parse_change_title(data: object) -> None | Unset | WalkthroughName:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                change_title_type_0 = WalkthroughName.from_dict(data)

                return change_title_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WalkthroughName, data)

        change_title = _parse_change_title(d.pop("change_title", UNSET))

        def _parse_head_commit_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        head_commit_sha = _parse_head_commit_sha(d.pop("head_commit_sha", UNSET))

        def _parse_repository_name(data: object) -> None | Unset | WalkthroughName:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                repository_name_type_0 = WalkthroughName.from_dict(data)

                return repository_name_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WalkthroughName, data)

        repository_name = _parse_repository_name(d.pop("repository_name", UNSET))

        def _parse_walkthrough(data: object) -> None | Unset | WalkthroughSummary:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                walkthrough_type_0 = WalkthroughSummary.from_dict(data)

                return walkthrough_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WalkthroughSummary, data)

        walkthrough = _parse_walkthrough(d.pop("walkthrough", UNSET))

        def _parse_walkthrough_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        walkthrough_url = _parse_walkthrough_url(d.pop("walkthrough_url", UNSET))

        walkthrough_data = cls(
            provider=provider,
            provider_host=provider_host,
            repository_id=repository_id,
            review_id=review_id,
            change_title=change_title,
            head_commit_sha=head_commit_sha,
            repository_name=repository_name,
            walkthrough=walkthrough,
            walkthrough_url=walkthrough_url,
        )

        walkthrough_data.additional_properties = d
        return walkthrough_data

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
