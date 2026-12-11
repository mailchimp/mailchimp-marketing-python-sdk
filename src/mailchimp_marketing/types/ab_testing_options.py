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
from .ab_testing_options_pick_winner import AbTestingOptionsPickWinner
from .ab_testing_options_split_test import AbTestingOptionsSplitTest
from .ab_testing_options_wait_units import AbTestingOptionsWaitUnits


class AbTestingOptions(UniversalBaseModel):
    """
    [A/B Testing](https://mailchimp.com/help/about-ab-tests/) options for a campaign.
    """

    from_name_a: typing.Optional[str] = pydantic.Field(default=None)
    """
    For campaigns split on 'From Name', the name for Group A.
    """

    from_name_b: typing.Optional[str] = pydantic.Field(default=None)
    """
    For campaigns split on 'From Name', the name for Group B.
    """

    pick_winner: typing.Optional[AbTestingOptionsPickWinner] = pydantic.Field(default=None)
    """
    How we should evaluate a winner. Based on 'opens', 'clicks', or 'manual'.
    """

    reply_email_a: typing.Optional[str] = pydantic.Field(default=None)
    """
    For campaigns split on 'From Name', the reply-to address for Group A.
    """

    reply_email_b: typing.Optional[str] = pydantic.Field(default=None)
    """
    For campaigns split on 'From Name', the reply-to address for Group B.
    """

    send_time_a: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The send time for Group A.
    """

    send_time_b: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The send time for Group B.
    """

    send_time_winner: typing.Optional[str] = pydantic.Field(default=None)
    """
    The send time for the winning version.
    """

    split_size: typing.Optional[int] = pydantic.Field(default=None)
    """
    The size of the split groups. Campaigns split based on 'schedule' are forced to have a 50/50 split. Valid split integers are between 1-50.
    """

    split_test: typing.Optional[AbTestingOptionsSplitTest] = pydantic.Field(default=None)
    """
    The type of AB split to run.
    """

    subject_a: typing.Optional[str] = pydantic.Field(default=None)
    """
    For campaigns split on 'Subject Line', the subject line for Group A.
    """

    subject_b: typing.Optional[str] = pydantic.Field(default=None)
    """
    For campaigns split on 'Subject Line', the subject line for Group B.
    """

    wait_time: typing.Optional[int] = pydantic.Field(default=None)
    """
    The amount of time to wait before picking a winner. This cannot be changed after a campaign is sent.
    """

    wait_units: typing.Optional[AbTestingOptionsWaitUnits] = pydantic.Field(default=None)
    """
    How unit of time for measuring the winner ('hours' or 'days'). This cannot be changed after a campaign is sent.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
