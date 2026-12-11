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
from .campaign_tracking_options_capsule import CampaignTrackingOptionsCapsule
from .campaign_tracking_options_salesforce import CampaignTrackingOptionsSalesforce


class CampaignTrackingOptions(UniversalBaseModel):
    """
    The tracking options for a campaign.
    """

    capsule: typing.Optional[CampaignTrackingOptionsCapsule] = pydantic.Field(default=None)
    """
    Deprecated
    """

    clicktale: typing.Optional[str] = pydantic.Field(default=None)
    """
    The custom slug for [ClickTale](https://mailchimp.com/help/additional-tracking-options-for-campaigns/) tracking (max of 50 bytes).
    """

    ecomm360: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to enable e-commerce tracking.
    """

    goal_tracking: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Deprecated
    """

    google_analytics: typing.Optional[str] = pydantic.Field(default=None)
    """
    The custom slug for [Google Analytics](https://mailchimp.com/help/integrate-google-analytics-with-mailchimp/) tracking (max of 50 bytes).
    """

    html_clicks: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to [track clicks](https://mailchimp.com/help/enable-and-view-click-tracking/) in the HTML version of the campaign. Defaults to `true`. Cannot be set to false for variate campaigns.
    """

    opens: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to [track opens](https://mailchimp.com/help/about-open-tracking/). Defaults to `true`. Cannot be set to false for variate campaigns.
    """

    salesforce: typing.Optional[CampaignTrackingOptionsSalesforce] = pydantic.Field(default=None)
    """
    Deprecated
    """

    text_clicks: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to [track clicks](https://mailchimp.com/help/enable-and-view-click-tracking/) in the plain-text version of the campaign. Defaults to `true`. Cannot be set to false for variate campaigns.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
