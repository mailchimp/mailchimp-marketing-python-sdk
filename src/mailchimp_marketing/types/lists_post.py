# Copyright © 2026 Intuit Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
# SPDX-License-Identifier: Apache-2.0

# This file was auto-generated from our API Definition.

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lists_post_last_note import ListsPostLastNote
from .lists_post_links_item import ListsPostLinksItem
from .lists_post_location import ListsPostLocation
from .lists_post_stats import ListsPostStats
from .lists_post_status import ListsPostStatus
from .lists_post_tags_item import ListsPostTagsItem


class ListsPost(UniversalBaseModel):
    """
    Individuals who are currently or have been previously subscribed to this list, including members who have bounced or unsubscribed.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[ListsPostLinksItem]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    contact_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique ID for the contact record.
    """

    date_added: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the contact was added to the audience, in ISO 8601 format. This value does not change when the opt-in or signup timestamp is updated.
    """

    email_address: typing.Optional[str] = pydantic.Field(default=None)
    """
    Email address for a subscriber.
    """

    email_client: typing.Optional[str] = pydantic.Field(default=None)
    """
    The list member's email client.
    """

    email_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type of email this member asked to get ('html' or 'text').
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The MD5 hash of the lowercase version of the list member's email address.
    """

    interests: typing.Optional[typing.Dict[str, bool]] = pydantic.Field(default=None)
    """
    The key of this object's properties is the ID of the interest in question.
    """

    ip_opt: typing.Optional[str] = pydantic.Field(default=None)
    """
    The IP address the subscriber used to confirm their opt-in status.
    """

    ip_signup: typing.Optional[str] = pydantic.Field(default=None)
    """
    IP address the subscriber signed up from.
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    If set/detected, the [subscriber's language](https://mailchimp.com/help/view-and-edit-contact-languages/).
    """

    last_changed: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the member's info was last changed in ISO 8601 format.
    """

    last_note: typing.Optional[ListsPostLastNote] = pydantic.Field(default=None)
    """
    The most recent Note added about this member.
    """

    list_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The list id.
    """

    location: typing.Optional[ListsPostLocation] = pydantic.Field(default=None)
    """
    Subscriber location information.
    """

    member_rating: typing.Optional[int] = pydantic.Field(default=None)
    """
    Star rating for this member, between 1 and 5.
    """

    merge_fields: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    An individual merge var and value for a member.
    """

    stats: typing.Optional[ListsPostStats] = pydantic.Field(default=None)
    """
    Open and click rates for this subscriber.
    """

    status: typing.Optional[ListsPostStatus] = pydantic.Field(default=None)
    """
    Subscriber's current status.
    """

    tags: typing.Optional[typing.List[ListsPostTagsItem]] = pydantic.Field(default=None)
    """
    The tags applied to this member.
    """

    tags_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of tags applied to this member.
    """

    timestamp_opt: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the subscriber confirmed their opt-in status in ISO 8601 format.
    """

    timestamp_signup: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the subscriber signed up for the list in ISO 8601 format.
    """

    unique_email_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    An identifier for the address across all of Mailchimp.
    """

    vip: typing.Optional[bool] = pydantic.Field(default=None)
    """
    [VIP status](https://mailchimp.com/help/designate-and-send-to-vip-contacts/) for subscriber.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
