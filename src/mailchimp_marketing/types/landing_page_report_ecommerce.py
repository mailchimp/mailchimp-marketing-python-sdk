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


class LandingPageReportEcommerce(UniversalBaseModel):
    average_order_revenue: typing.Optional[float] = pydantic.Field(default=None)
    """
    The average order revenue of this landing page.
    """

    currency_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user's currency code.
    """

    total_orders: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of orders associated with this landing page.
    """

    total_revenue: typing.Optional[float] = pydantic.Field(default=None)
    """
    The total revenue of this landing page.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
