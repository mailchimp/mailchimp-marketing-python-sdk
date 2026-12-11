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
from .audiences_contact_email_channel_effective_subscription_status import (
    AudiencesContactEmailChannelEffectiveSubscriptionStatus,
)
from .audiences_contact_email_channel_marketing_consent import AudiencesContactEmailChannelMarketingConsent
from .audiences_contact_email_channel_source import AudiencesContactEmailChannelSource


class AudiencesContactEmailChannel(UniversalBaseModel):
    effective_subscription_status: typing.Optional[AudiencesContactEmailChannelEffectiveSubscriptionStatus] = (
        pydantic.Field(default=None)
    )
    """
    A computation performed by the Mailchimp platform, triggered whenever any of its inputs change. Some inputs are controlled by API users, while others are tracked internally by the platform. Computation is based on: audience opt-in configuration (single vs. double opt-in), marketing consent status, and deliverability status (an internal state for a contact, maintained by Mailchimp for a specific marketing channel instance). This new API field is distinct from how contacts are displayed in the UI. See the [Audiences (BETA) documentation](https://mailchimp.com/developer/marketing/docs/audiences-introduction) to learn about supported values.
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Email address
    """

    hashed_email: typing.Optional[str] = pydantic.Field(default=None)
    """
    MD5 hash of the email address
    """

    marketing_consent: typing.Optional[AudiencesContactEmailChannelMarketingConsent] = pydantic.Field(default=None)
    """
    A contact's current consent status for email marketing communications. See the [Audiences (BETA) documentation](https://mailchimp.com/developer/marketing/docs/audiences-introduction) to learn about supported values.
    """

    source: typing.Optional[AudiencesContactEmailChannelSource] = pydantic.Field(default=None)
    """
    The source from which the parent's entity was created.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
