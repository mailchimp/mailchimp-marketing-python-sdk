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
from .facebook_ad_report_summary_ecommerce import FacebookAdReportSummaryEcommerce


class FacebookAdReportSummary(UniversalBaseModel):
    """
    High level reporting stats for an outreach.
    """

    click_rate: typing.Optional[float] = None
    clicks: typing.Optional[int] = None
    conversion_rate: typing.Optional[float] = None
    ecommerce: typing.Optional[FacebookAdReportSummaryEcommerce] = None
    engagements: typing.Optional[int] = None
    impressions: typing.Optional[float] = None
    open_rate: typing.Optional[float] = None
    opens: typing.Optional[int] = None
    proxy_excluded_open_rate: typing.Optional[float] = None
    proxy_excluded_opens: typing.Optional[int] = None
    proxy_excluded_unique_opens: typing.Optional[int] = None
    reach: typing.Optional[int] = None
    subscriber_clicks: typing.Optional[int] = None
    subscribes: typing.Optional[int] = None
    total_sent: typing.Optional[int] = None
    unique_opens: typing.Optional[int] = None
    unique_visits: typing.Optional[int] = None
    visits: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
