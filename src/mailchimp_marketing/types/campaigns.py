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
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ab_testing_options import AbTestingOptions
from .campaign_tracking_options import CampaignTrackingOptions
from .campaigns_content_type import CampaignsContentType
from .campaigns_delivery_status import CampaignsDeliveryStatus
from .campaigns_links_item import CampaignsLinksItem
from .campaigns_recipients import CampaignsRecipients
from .campaigns_report_summary import CampaignsReportSummary
from .campaigns_resend_shortcut_eligibility import CampaignsResendShortcutEligibility
from .campaigns_resend_shortcut_usage import CampaignsResendShortcutUsage
from .campaigns_rss_opts import CampaignsRssOpts
from .campaigns_settings import CampaignsSettings
from .campaigns_social_card import CampaignsSocialCard
from .campaigns_status import CampaignsStatus
from .campaigns_type import CampaignsType
from .campaigns_variate_settings import CampaignsVariateSettings


class Campaigns(UniversalBaseModel):
    """
    A summary of an individual campaign's settings and content.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[CampaignsLinksItem]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    ab_split_opts: typing.Optional[AbTestingOptions] = None
    archive_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The link to the campaign's archive version in ISO 8601 format.
    """

    content_type: typing.Optional[CampaignsContentType] = pydantic.Field(default=None)
    """
    How the campaign's content is put together.
    """

    create_time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the campaign was created in ISO 8601 format.
    """

    delivery_status: typing.Optional[CampaignsDeliveryStatus] = pydantic.Field(default=None)
    """
    Updates on campaigns in the process of sending.
    """

    emails_sent: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of emails sent for this campaign.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A string that uniquely identifies this campaign.
    """

    long_archive_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The original link to the campaign's archive version.
    """

    needs_block_refresh: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Determines if the campaign needs its blocks refreshed by opening the web-based campaign editor. Deprecated and will always return false.
    """

    parent_campaign_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    If this campaign is the child of another campaign, this identifies the parent campaign. For Example, for RSS or Automation children.
    """

    recipients: typing.Optional[CampaignsRecipients] = pydantic.Field(default=None)
    """
    List settings for the campaign.
    """

    report_summary: typing.Optional[CampaignsReportSummary] = pydantic.Field(default=None)
    """
    For sent campaigns, a summary of opens, clicks, and e-commerce data.
    """

    resend_shortcut_eligibility: typing.Optional[CampaignsResendShortcutEligibility] = pydantic.Field(default=None)
    """
    Determines if the campaign qualifies for the Campaign Resend Shortcuts. Only included when query parameter `include_resend_shortcuts` is `true`.
    """

    resend_shortcut_usage: typing.Optional[CampaignsResendShortcutUsage] = pydantic.Field(default=None)
    """
    Information about campaigns related through shortcuts.
    """

    resendable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Determines if the campaign qualifies to be resent to non-openers.
    """

    rss_opts: typing.Optional[CampaignsRssOpts] = pydantic.Field(default=None)
    """
    [RSS](https://mailchimp.com/help/share-your-blog-posts-with-mailchimp/) options for a campaign.
    """

    send_time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time a campaign was sent.
    """

    settings: typing.Optional[CampaignsSettings] = pydantic.Field(default=None)
    """
    The settings for your campaign, including subject, from name, reply-to address, and more.
    """

    social_card: typing.Optional[CampaignsSocialCard] = pydantic.Field(default=None)
    """
    The preview for the campaign, rendered by social networks like Facebook and Twitter. [Learn more](https://mailchimp.com/help/enable-and-customize-social-cards/).
    """

    status: typing.Optional[CampaignsStatus] = pydantic.Field(default=None)
    """
    The current status of the campaign.
    """

    tracking: typing.Optional[CampaignTrackingOptions] = None
    type: typing.Optional[CampaignsType] = pydantic.Field(default=None)
    """
    There are four types of [campaigns](https://mailchimp.com/help/getting-started-with-campaigns/) you can create in Mailchimp. A/B Split campaigns have been deprecated and variate campaigns should be used instead.
    """

    variate_settings: typing.Optional[CampaignsVariateSettings] = pydantic.Field(default=None)
    """
    The settings specific to A/B test campaigns.
    """

    web_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ID used in the Mailchimp web application. View this campaign in your Mailchimp account at `https://{dc}.admin.mailchimp.com/campaigns/show/?id={web_id}`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
