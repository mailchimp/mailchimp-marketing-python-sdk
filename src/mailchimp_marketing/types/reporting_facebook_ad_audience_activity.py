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
from .reporting_facebook_ad_audience_activity_clicks_item import ReportingFacebookAdAudienceActivityClicksItem
from .reporting_facebook_ad_audience_activity_impressions_item import ReportingFacebookAdAudienceActivityImpressionsItem
from .reporting_facebook_ad_audience_activity_revenue_item import ReportingFacebookAdAudienceActivityRevenueItem


class ReportingFacebookAdAudienceActivity(UniversalBaseModel):
    clicks: typing.Optional[typing.List[ReportingFacebookAdAudienceActivityClicksItem]] = None
    impressions: typing.Optional[typing.List[ReportingFacebookAdAudienceActivityImpressionsItem]] = None
    revenue: typing.Optional[typing.List[ReportingFacebookAdAudienceActivityRevenueItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
