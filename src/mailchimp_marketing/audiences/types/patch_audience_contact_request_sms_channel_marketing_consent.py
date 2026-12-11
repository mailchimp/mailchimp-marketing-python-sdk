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
from .patch_audience_contact_request_sms_channel_marketing_consent_source import (
    PatchAudienceContactRequestSmsChannelMarketingConsentSource,
)
from .patch_audience_contact_request_sms_channel_marketing_consent_status import (
    PatchAudienceContactRequestSmsChannelMarketingConsentStatus,
)


class PatchAudienceContactRequestSmsChannelMarketingConsent(UniversalBaseModel):
    """
    A contact's current consent status for SMS marketing communications. See the [Audiences (BETA) documentation](https://mailchimp.com/developer/marketing/docs/audiences-introduction) to learn about supported values.
    """

    source: typing.Optional[PatchAudienceContactRequestSmsChannelMarketingConsentSource] = pydantic.Field(default=None)
    """
    The source from which the parent's entity was created.
    """

    status: typing.Optional[PatchAudienceContactRequestSmsChannelMarketingConsentStatus] = pydantic.Field(default=None)
    """
    The contact's SMS marketing consent status. Use `confirmed` for double opt-in audiences, `consented` for single opt-in audiences. `denied` is accepted on PATCH/PUT only (not POST) and drives an API-initiated unsubscribe; it cannot be used when creating a new contact.
    """

    captured_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The timestamp when SMS marketing consent was captured (ISO 8601). Only accepted and returned when status is `confirmed`. The timestamp of the consent state change being recorded. Defaults to the current time if not provided. If the contact already has a consent timestamp on record that is equal to or newer than the supplied value, the supplied value is ignored (staleness guard); to update the consent timestamp supply a value strictly newer than the stored one.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
