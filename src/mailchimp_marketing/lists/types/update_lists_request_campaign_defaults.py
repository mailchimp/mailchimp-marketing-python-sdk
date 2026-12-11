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


class UpdateListsRequestCampaignDefaults(UniversalBaseModel):
    """
    [Default values for campaigns](https://mailchimp.com/help/edit-your-emails-subject-preview-text-from-name-or-from-email-address/) created for this list.
    """

    from_email: typing.Optional[str] = pydantic.Field(default=None)
    """
    The default from email for campaigns sent to this list.
    """

    from_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The default from name for campaigns sent to this list.
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    The default language for this lists's forms.
    """

    subject: typing.Optional[str] = pydantic.Field(default=None)
    """
    The default subject line for campaigns sent to this list.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
