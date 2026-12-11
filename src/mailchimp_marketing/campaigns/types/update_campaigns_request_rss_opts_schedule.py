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
from .update_campaigns_request_rss_opts_schedule_daily_send import UpdateCampaignsRequestRssOptsScheduleDailySend
from .update_campaigns_request_rss_opts_schedule_weekly_send_day import (
    UpdateCampaignsRequestRssOptsScheduleWeeklySendDay,
)


class UpdateCampaignsRequestRssOptsSchedule(UniversalBaseModel):
    """
    The schedule for sending the RSS Campaign.
    """

    daily_send: typing.Optional[UpdateCampaignsRequestRssOptsScheduleDailySend] = pydantic.Field(default=None)
    """
    The days of the week to send a daily RSS Campaign.
    """

    hour: typing.Optional[int] = pydantic.Field(default=None)
    """
    The hour to send the campaign in local time. Acceptable hours are 0-23. For example, '4' would be 4am in [your account's default time zone](https://mailchimp.com/help/set-account-details/).
    """

    monthly_send_date: typing.Optional[float] = pydantic.Field(default=None)
    """
    The day of the month to send a monthly RSS Campaign. Acceptable days are 0-31, where '0' is always the last day of a month. Months with fewer than the selected number of days will not have an RSS campaign sent out that day. For example, RSS Campaigns set to send on the 30th will not go out in February.
    """

    weekly_send_day: typing.Optional[UpdateCampaignsRequestRssOptsScheduleWeeklySendDay] = pydantic.Field(default=None)
    """
    The day of the week to send a weekly RSS Campaign.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
