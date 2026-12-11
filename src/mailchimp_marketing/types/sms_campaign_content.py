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
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sms_campaign_content_links_item import SmsCampaignContentLinksItem
from .sms_campaign_content_media_item import SmsCampaignContentMediaItem
from .sms_campaign_content_properties import SmsCampaignContentProperties
from .sms_campaign_content_source import SmsCampaignContentSource


class SmsCampaignContent(UniversalBaseModel):
    """
    The content of an SMS campaign.
    """

    message_body: typing.Optional[str] = pydantic.Field(default=None)
    """
    The SMS message body.
    """

    estimated_segments: typing.Optional[int] = pydantic.Field(default=None)
    """
    The estimated number of message segments this content will use.
    """

    merge_fields: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The merge fields used in the message body.
    """

    media: typing.Optional[typing.List[SmsCampaignContentMediaItem]] = pydantic.Field(default=None)
    """
    Attached images or files.
    """

    source: typing.Optional[SmsCampaignContentSource] = pydantic.Field(default=None)
    """
    The source that created or imported this content.
    """

    properties: typing.Optional[SmsCampaignContentProperties] = pydantic.Field(default=None)
    """
    Additional content properties.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[SmsCampaignContentLinksItem]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
