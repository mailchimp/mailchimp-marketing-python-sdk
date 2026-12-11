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
from .campaigns_report_summary_ecommerce import CampaignsReportSummaryEcommerce


class CampaignsReportSummary(UniversalBaseModel):
    """
    For sent campaigns, a summary of opens, clicks, and e-commerce data.
    """

    click_rate: typing.Optional[float] = pydantic.Field(default=None)
    """
    The number of unique clicks divided by the total number of successful deliveries.
    """

    clicks: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of clicks for an campaign.
    """

    ecommerce: typing.Optional[CampaignsReportSummaryEcommerce] = pydantic.Field(default=None)
    """
    E-Commerce stats for a campaign.
    """

    open_rate: typing.Optional[float] = pydantic.Field(default=None)
    """
    The number of unique opens divided by the total number of successful deliveries.
    """

    opens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of opens for a campaign.
    """

    subscriber_clicks: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of unique clicks.
    """

    unique_opens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of unique opens.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
