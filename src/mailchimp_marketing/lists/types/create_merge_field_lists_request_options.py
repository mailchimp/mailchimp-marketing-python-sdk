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


class CreateMergeFieldListsRequestOptions(UniversalBaseModel):
    """
    Extra options for some merge field types.
    """

    choices: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    In a radio or dropdown non-group field, the available options for contacts to pick from.
    """

    date_format: typing.Optional[str] = pydantic.Field(default=None)
    """
    In a date or birthday field, the format of the date.
    """

    default_country: typing.Optional[int] = pydantic.Field(default=None)
    """
    In an address field, the default country code if none supplied.
    """

    phone_format: typing.Optional[str] = pydantic.Field(default=None)
    """
    In a phone field, the phone number type: US or International.
    """

    size: typing.Optional[int] = pydantic.Field(default=None)
    """
    In a text field, the default length of the text field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
