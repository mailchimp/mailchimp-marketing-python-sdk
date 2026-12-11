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
from .patch_audience_contact_request_email_channel_marketing_consent_source import (
    PatchAudienceContactRequestEmailChannelMarketingConsentSource,
)
from .patch_audience_contact_request_email_channel_marketing_consent_status import (
    PatchAudienceContactRequestEmailChannelMarketingConsentStatus,
)


class PatchAudienceContactRequestEmailChannelMarketingConsent(UniversalBaseModel):
    """
    A contact's current consent status for email marketing communications. See the [Audiences (BETA) documentation](https://mailchimp.com/developer/marketing/docs/audiences-introduction) to learn about supported values.
    """

    source: typing.Optional[PatchAudienceContactRequestEmailChannelMarketingConsentSource] = pydantic.Field(
        default=None
    )
    """
    The source from which the parent's entity was created.
    """

    status: typing.Optional[PatchAudienceContactRequestEmailChannelMarketingConsentStatus] = None
    captured_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The ISO 8601 timestamp when the email marketing consent state was recorded; accepted and returned only when status is `confirmed` or `consented`; defaults to the current time if omitted; ignored if older than an existing stored timestamp (staleness guard).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
