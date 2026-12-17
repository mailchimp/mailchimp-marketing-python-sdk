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

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .facebook_ad_recipients_segment_opts import FacebookAdRecipientsSegmentOpts
from .facebook_ad_recipients_segments import FacebookAdRecipientsSegments


class FacebookAdRecipients(UniversalBaseModel):
    """
    High level audience information for who the outreach targets.
    """

    list_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique list id.
    """

    list_is_active: typing.Optional[bool] = pydantic.Field(default=None)
    """
    The status of the list used, namely if it's deleted or disabled.
    """

    list_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the list.
    """

    recipient_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Count of the recipients on the associated list. Formatted as an integer.
    """

    segment_opts: typing.Optional[FacebookAdRecipientsSegmentOpts] = pydantic.Field(default=None)
    """
    An object representing all segmentation options. This object should contain a `saved_segment_id` to use an existing segment, or you can create a new segment by including both `match` and `conditions` options.
    """

    segments: typing.Optional[FacebookAdRecipientsSegments] = pydantic.Field(default=None)
    """
    The segments the campaign is sent to or excludes.
    """

    segment_text: typing.Optional[str] = pydantic.Field(default=None)
    """
    A description of the [segment](https://mailchimp.com/help/save-and-manage-segments/) used for the campaign. Formatted as a string marked up with HTML.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
