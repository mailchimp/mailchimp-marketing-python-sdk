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
from .campaigns_variate_settings_combinations_item import CampaignsVariateSettingsCombinationsItem
from .campaigns_variate_settings_winner_criteria import CampaignsVariateSettingsWinnerCriteria


class CampaignsVariateSettings(UniversalBaseModel):
    """
    The settings specific to A/B test campaigns.
    """

    combinations: typing.Optional[typing.List[CampaignsVariateSettingsCombinationsItem]] = pydantic.Field(default=None)
    """
    Combinations of possible variables used to build emails.
    """

    contents: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Descriptions of possible email contents. To set campaign contents, make a PUT request to /campaigns/{campaign_id}/content with the field 'variate_contents'.
    """

    from_names: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The possible from names. The number of from_names provided must match the number of reply_to_addresses. If no from_names are provided, settings.from_name will be used.
    """

    reply_to_addresses: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The possible reply-to addresses. The number of reply_to_addresses provided must match the number of from_names. If no reply_to_addresses are provided, settings.reply_to will be used.
    """

    send_times: typing.Optional[typing.List[dt.datetime]] = pydantic.Field(default=None)
    """
    The possible send times to test. The times provided should be in the format YYYY-MM-DD HH:MM:SS. If send_times are provided to test, the test_size will be set to 100% and winner_criteria will be ignored.
    """

    subject_lines: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The possible subject lines to test. If no subject lines are provided, settings.subject_line will be used.
    """

    test_size: typing.Optional[int] = pydantic.Field(default=None)
    """
    The percentage of recipients to send the test combinations to, must be a value between 10 and 100.
    """

    wait_time: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of minutes to wait before choosing the winning campaign. The value of wait_time must be greater than 0 and in whole hours, specified in minutes.
    """

    winner_criteria: typing.Optional[CampaignsVariateSettingsWinnerCriteria] = pydantic.Field(default=None)
    """
    The combination that performs the best. This may be determined automatically by click rate, open rate, or total revenue -- or you may choose manually based on the reporting data you find the most valuable. For Multivariate Campaigns testing send_time, winner_criteria is ignored. For Multivariate Campaigns with 'manual' as the winner_criteria, the winner must be chosen in the Mailchimp web application.
    """

    winning_campaign_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the campaign that was sent to the remaining recipients based on the winning combination.
    """

    winning_combination_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID for the winning combination.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
