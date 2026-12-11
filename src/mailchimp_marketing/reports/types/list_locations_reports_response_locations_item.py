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


class ListLocationsReportsResponseLocationsItem(UniversalBaseModel):
    country_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ISO 3166 2 digit country code.
    """

    opens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of unique campaign opens for a region.
    """

    proxy_excluded_opens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of unique campaign opens for a region excluding opens from email clients that use proxies.
    """

    region: typing.Optional[str] = pydantic.Field(default=None)
    """
    An internal code for the region representing the more specific location area such as city or state. When this is blank, it indicates we know the country, but not the region.
    """

    region_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the region, if we have one. For blank "region" values, this will be "Rest of Country".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
