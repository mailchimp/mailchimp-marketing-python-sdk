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


class UpdateListsRequestContact(UniversalBaseModel):
    """
    [Contact information displayed in campaign footers](https://mailchimp.com/help/about-campaign-footers/) to comply with international spam laws.
    """

    address1: typing.Optional[str] = pydantic.Field(default=None)
    """
    The street address for the list contact.
    """

    address2: typing.Optional[str] = pydantic.Field(default=None)
    """
    The street address for the list contact.
    """

    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    The city for the list contact.
    """

    company: typing.Optional[str] = pydantic.Field(default=None)
    """
    The company name for the list.
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    A two-character ISO3166 country code. Defaults to US if invalid.
    """

    phone: typing.Optional[str] = pydantic.Field(default=None)
    """
    The phone number for the list contact.
    """

    state: typing.Optional[str] = pydantic.Field(default=None)
    """
    The state for the list contact.
    """

    zip: typing.Optional[str] = pydantic.Field(default=None)
    """
    The postal or zip code for the list contact.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
