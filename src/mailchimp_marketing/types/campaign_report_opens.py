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


class CampaignReportOpens(UniversalBaseModel):
    """
    An object describing the open activity for the campaign.
    """

    last_open: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time of the last recorded open in ISO 8601 format.
    """

    open_rate: typing.Optional[float] = pydantic.Field(default=None)
    """
    The number of unique opens for a campaign divided by the total number of successful deliveries.
    """

    opens_total: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of opens for a campaign.
    """

    proxy_excluded_open_rate: typing.Optional[float] = pydantic.Field(default=None)
    """
    The average unique open rate for a campaign, excluding opens from email clients that use proxies.
    """

    proxy_excluded_opens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of opens for a campaign, excluding opens from email clients that use proxies.
    """

    proxy_excluded_unique_opens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of unique opens for a campaign, excluding opens from email clients that use proxies.
    """

    unique_opens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of unique opens for a campaign.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
