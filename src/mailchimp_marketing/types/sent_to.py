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
from .sent_to_absplit_group import SentToAbsplitGroup
from .sent_to_links_item import SentToLinksItem
from .sent_to_merge_fields_value import SentToMergeFieldsValue
from .sent_to_status import SentToStatus


class SentTo(UniversalBaseModel):
    """
    A subscriber's status for a specific campaign.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[SentToLinksItem]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    absplit_group: typing.Optional[SentToAbsplitGroup] = pydantic.Field(default=None)
    """
    For A/B Split Campaigns, the group the member was apart of.
    """

    campaign_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The campaign id.
    """

    email_address: typing.Optional[str] = pydantic.Field(default=None)
    """
    Email address for a subscriber.
    """

    email_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The MD5 hash of the lowercase version of the list member's email address.
    """

    gmt_offset: typing.Optional[int] = pydantic.Field(default=None)
    """
    For campaigns sent with timewarp, the time zone group the member is apart of.
    """

    last_open: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time of the last open for this member in ISO 8601 format.
    """

    list_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique list id.
    """

    list_is_active: typing.Optional[bool] = pydantic.Field(default=None)
    """
    The status of the list used, namely if it's deleted or disabled.
    """

    merge_fields: typing.Optional[typing.Dict[str, SentToMergeFieldsValue]] = pydantic.Field(default=None)
    """
    A dictionary of merge fields where the keys are the merge tags. See the [Merge Fields documentation](https://mailchimp.com/developer/marketing/docs/merge-fields/#structure) for more about the structure.
    """

    open_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of times a campaign was opened by this member.
    """

    status: typing.Optional[SentToStatus] = pydantic.Field(default=None)
    """
    The status of the email delivered to this subscriber. `hard` and `soft` refer to different [bounce types](https://mailchimp.com/help/soft-vs-hard-bounces/).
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
