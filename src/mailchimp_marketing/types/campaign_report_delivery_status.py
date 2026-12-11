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
from .campaign_report_delivery_status_status import CampaignReportDeliveryStatusStatus


class CampaignReportDeliveryStatus(UniversalBaseModel):
    """
    Updates on campaigns in the process of sending.
    """

    can_cancel: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether a campaign send can be canceled.
    """

    emails_canceled: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of emails canceled for this campaign.
    """

    emails_sent: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of emails confirmed sent for this campaign so far.
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether Campaign Delivery Status is enabled for this account and campaign.
    """

    status: typing.Optional[CampaignReportDeliveryStatusStatus] = pydantic.Field(default=None)
    """
    The current state of a campaign delivery.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
