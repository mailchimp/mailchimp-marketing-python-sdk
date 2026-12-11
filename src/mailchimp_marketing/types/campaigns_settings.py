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


class CampaignsSettings(UniversalBaseModel):
    """
    The settings for your campaign, including subject, from name, reply-to address, and more.
    """

    authenticate: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether Mailchimp [authenticated](https://mailchimp.com/help/about-email-authentication/) the campaign. Defaults to `true`.
    """

    auto_fb_post: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    An array of [Facebook](https://mailchimp.com/help/connect-or-disconnect-the-facebook-integration/) page ids to auto-post to.
    """

    auto_footer: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Automatically append Mailchimp's [default footer](https://mailchimp.com/help/about-campaign-footers/) to the campaign.
    """

    auto_tweet: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Automatically tweet a link to the [campaign archive](https://mailchimp.com/help/about-email-campaign-archives-and-pages/) page when the campaign is sent.
    """

    drag_and_drop: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the campaign uses the drag-and-drop editor.
    """

    fb_comments: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Allows Facebook comments on the campaign (also force-enables the Campaign Archive toolbar). Defaults to `true`.
    """

    folder_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    If the campaign is listed in a folder, the id for that folder.
    """

    from_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The 'from' name on the campaign (not an email address).
    """

    inline_css: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Automatically inline the CSS included with the campaign content.
    """

    preview_text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The preview text for the campaign.
    """

    reply_to: typing.Optional[str] = pydantic.Field(default=None)
    """
    The reply-to email address for the campaign.
    """

    subject_line: typing.Optional[str] = pydantic.Field(default=None)
    """
    The subject line for the campaign.
    """

    template_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The id for the template used in this campaign.
    """

    timewarp: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Send this campaign using [Timewarp](https://mailchimp.com/help/use-timewarp/).
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the campaign.
    """

    to_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The campaign's custom 'To' name. Typically the first name [audience field](https://mailchimp.com/help/getting-started-with-merge-tags/).
    """

    use_conversation: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Use Mailchimp Conversation feature to manage out-of-office replies.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
