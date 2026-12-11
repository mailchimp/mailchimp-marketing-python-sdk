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
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.segment_type import SegmentType
from .update_campaigns_request_recipients_segment_opts_match import UpdateCampaignsRequestRecipientsSegmentOptsMatch
from .update_campaigns_request_recipients_segment_opts_saved_segment_id import (
    UpdateCampaignsRequestRecipientsSegmentOptsSavedSegmentId,
)


class UpdateCampaignsRequestRecipientsSegmentOpts(UniversalBaseModel):
    """
    An object representing all segmentation options. This object should contain a `saved_segment_id` to use an existing segment, or you can create a new segment by including both `match` and `conditions` options.
    """

    conditions: typing.Optional[SegmentType] = None
    match: typing.Optional[UpdateCampaignsRequestRecipientsSegmentOptsMatch] = pydantic.Field(default=None)
    """
    Segment match type.
    """

    prebuilt_segment_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The prebuilt segment id, if a prebuilt segment has been designated for this campaign.
    """

    saved_segment_id: typing.Optional[UpdateCampaignsRequestRecipientsSegmentOptsSavedSegmentId] = pydantic.Field(
        default=None
    )
    """
    The id for an existing saved segment.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
