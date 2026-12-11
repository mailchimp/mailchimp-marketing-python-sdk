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
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .campaigns_resend_shortcut_usage_shortcut_campaigns_item_shortcut_type import (
    CampaignsResendShortcutUsageShortcutCampaignsItemShortcutType,
)
from .campaigns_resend_shortcut_usage_shortcut_campaigns_item_status import (
    CampaignsResendShortcutUsageShortcutCampaignsItemStatus,
)


class CampaignsResendShortcutUsageShortcutCampaignsItem(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique ID for the resent campaign.
    """

    send_time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time a resent campaign was sent.
    """

    shortcut_type: typing.Optional[CampaignsResendShortcutUsageShortcutCampaignsItemShortcutType] = pydantic.Field(
        default=None
    )
    """
    Which campaign resend shortcut was used.
    """

    status: typing.Optional[CampaignsResendShortcutUsageShortcutCampaignsItemStatus] = pydantic.Field(default=None)
    """
    The current status of the campaign.
    """

    web_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ID for the resent campaign used in the Mailchimp web application. View this campaign in your Mailchimp account at `https://{dc}.admin.mailchimp.com/campaigns/show/?id={web_id}`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
