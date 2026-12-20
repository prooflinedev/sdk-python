from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GcpEvidenceScopeType3")


@_attrs_define
class GcpEvidenceScopeType3:
    """Exact Pub/Sub subscriptions in the connection's own project. Nothing is
    listed: the installer grants reads on each named subscription and each
    approved topic.

       Attributes:
           kind (Literal['GCP_PUBSUB']):
           subscriptions (list[str]): Exact subscription ids, between 1 and 64, each unique.
           filter_attribute_keys (list[str] | Unset): The attribute keys a subscription filter may be read against. The
                operator declares them nonsecret by approving them; the grammar
                alone declares nothing. Required together with the values. Stored
                operator input; no current read uses it.
           filter_attribute_values (list[str] | Unset): The attribute values a subscription filter may be read against,
                under the same declaration. Both lists empty means no filter value
                is disclosed at all.
           topics (list[str] | Unset): The topics the installer may bind `pubsub.topics.get` on. This is a
                permission inventory, not a discovery grant and not a read
                prohibition: other IAM bindings can still permit reads of topics
                missing here.
    """

    kind: Literal["GCP_PUBSUB"]
    subscriptions: list[str]
    filter_attribute_keys: list[str] | Unset = UNSET
    filter_attribute_values: list[str] | Unset = UNSET
    topics: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        subscriptions = self.subscriptions

        filter_attribute_keys: list[str] | Unset = UNSET
        if not isinstance(self.filter_attribute_keys, Unset):
            filter_attribute_keys = self.filter_attribute_keys

        filter_attribute_values: list[str] | Unset = UNSET
        if not isinstance(self.filter_attribute_values, Unset):
            filter_attribute_values = self.filter_attribute_values

        topics: list[str] | Unset = UNSET
        if not isinstance(self.topics, Unset):
            topics = self.topics

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "subscriptions": subscriptions,
            }
        )
        if filter_attribute_keys is not UNSET:
            field_dict["filter_attribute_keys"] = filter_attribute_keys
        if filter_attribute_values is not UNSET:
            field_dict["filter_attribute_values"] = filter_attribute_values
        if topics is not UNSET:
            field_dict["topics"] = topics

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = cast(Literal["GCP_PUBSUB"], d.pop("kind"))
        if kind != "GCP_PUBSUB":
            raise ValueError(f"kind must match const 'GCP_PUBSUB', got '{kind}'")

        subscriptions = cast(list[str], d.pop("subscriptions"))

        filter_attribute_keys = cast(list[str], d.pop("filter_attribute_keys", UNSET))

        filter_attribute_values = cast(list[str], d.pop("filter_attribute_values", UNSET))

        topics = cast(list[str], d.pop("topics", UNSET))

        gcp_evidence_scope_type_3 = cls(
            kind=kind,
            subscriptions=subscriptions,
            filter_attribute_keys=filter_attribute_keys,
            filter_attribute_values=filter_attribute_values,
            topics=topics,
        )

        return gcp_evidence_scope_type_3
