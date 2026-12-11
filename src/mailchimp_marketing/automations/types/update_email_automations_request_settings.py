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


class UpdateEmailAutomationsRequestSettings(UniversalBaseModel):
    """
    Settings for the campaign including the email subject, from name, and from email address.
    """

    from_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The 'from' name for the Automation (not an email address).
    """

    preview_text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The preview text for the campaign.
    """

    reply_to: typing.Optional[str] = pydantic.Field(default=None)
    """
    The reply-to email address for the Automation.
    """

    subject_line: typing.Optional[str] = pydantic.Field(default=None)
    """
    The subject line for the campaign.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the Automation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
