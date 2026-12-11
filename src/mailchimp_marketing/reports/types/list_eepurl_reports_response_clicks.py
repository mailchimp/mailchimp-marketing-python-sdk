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
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .list_eepurl_reports_response_clicks_locations_item import ListEepurlReportsResponseClicksLocationsItem


class ListEepurlReportsResponseClicks(UniversalBaseModel):
    """
    A summary of the click-throughs on the campaign's URL.
    """

    clicks: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of clicks to the campaign's URL.
    """

    first_click: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The timestamp for the first click to the URL.
    """

    last_click: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The timestamp for the last click to the URL.
    """

    locations: typing.Optional[typing.List[ListEepurlReportsResponseClicksLocationsItem]] = pydantic.Field(default=None)
    """
    A summary of the top click locations.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
