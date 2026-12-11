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
from .sms_campaign_campaign_segments_exclusions_item import SmsCampaignCampaignSegmentsExclusionsItem
from .sms_campaign_campaign_segments_inclusions_item import SmsCampaignCampaignSegmentsInclusionsItem


class SmsCampaignCampaignSegments(UniversalBaseModel):
    """
    The campaign's targeting with each segment's type. `regular` covers tags and saved segments; `advanced` covers advanced segments. Segment IDs alone cannot distinguish the two. Returned when you get or update a single campaign. Omitted from list and create responses, for campaigns that send to the whole audience, and for older campaigns saved before segment types were recorded. Read-only: `PATCH` takes `segments` and `excluded_segments`, keeps the type of IDs already on the campaign, and adds new IDs (and IDs on older campaigns) as `regular`.
    """

    inclusions: typing.Optional[typing.List[SmsCampaignCampaignSegmentsInclusionsItem]] = pydantic.Field(default=None)
    """
    The segments this campaign sends to.
    """

    exclusions: typing.Optional[typing.List[SmsCampaignCampaignSegmentsExclusionsItem]] = pydantic.Field(default=None)
    """
    The segments excluded from this campaign.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
