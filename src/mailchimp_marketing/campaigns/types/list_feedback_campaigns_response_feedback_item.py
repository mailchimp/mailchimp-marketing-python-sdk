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
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .list_feedback_campaigns_response_feedback_item_links_item import (
    ListFeedbackCampaignsResponseFeedbackItemLinksItem,
)
from .list_feedback_campaigns_response_feedback_item_source import ListFeedbackCampaignsResponseFeedbackItemSource


class ListFeedbackCampaignsResponseFeedbackItem(UniversalBaseModel):
    """
    A specific feedback message from a specific campaign.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[ListFeedbackCampaignsResponseFeedbackItemLinksItem]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    block_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The block id for the editable block that the feedback addresses.
    """

    campaign_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique id for the campaign.
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the feedback item was created in ISO 8601 format.
    """

    created_by: typing.Optional[str] = pydantic.Field(default=None)
    """
    The login name of the user who created the feedback.
    """

    feedback_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The individual id for the feedback item.
    """

    is_complete: typing.Optional[bool] = pydantic.Field(default=None)
    """
    The status of feedback.
    """

    message: str = pydantic.Field()
    """
    The content of the feedback.
    """

    parent_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    If a reply, the id of the parent feedback item.
    """

    source: typing.Optional[ListFeedbackCampaignsResponseFeedbackItemSource] = pydantic.Field(default=None)
    """
    The source of the feedback.
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the feedback was last updated in ISO 8601 format.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
