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


class AutomationWorkflowSettings(UniversalBaseModel):
    """
    The settings for the Automation workflow.
    """

    authenticate: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether Mailchimp [authenticated](https://mailchimp.com/help/about-email-authentication/) the Automation. Defaults to `true`.
    """

    auto_footer: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to automatically append Mailchimp's [default footer](https://mailchimp.com/help/about-campaign-footers/) to the Automation.
    """

    from_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The 'from' name for the Automation (not an email address).
    """

    inline_css: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to automatically inline the CSS included with the Automation content.
    """

    reply_to: typing.Optional[str] = pydantic.Field(default=None)
    """
    The reply-to email address for the Automation.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the Automation.
    """

    to_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Automation's custom 'To' name, typically the first name [audience field](https://mailchimp.com/help/getting-started-with-merge-tags/).
    """

    use_conversation: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to use Mailchimp Conversation feature to manage replies
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
