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


class ListMemberActivityListsResponseActivityItem(UniversalBaseModel):
    """
    Member activity events.
    """

    action: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of action recorded for the subscriber.
    """

    campaign_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The web-based ID for the campaign.
    """

    parent_campaign: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the parent campaign.
    """

    timestamp: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time recorded for the action.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    If set, the campaign's title.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of campaign that was sent.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    For clicks, the URL the subscriber clicked on.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
