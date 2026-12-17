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
from .segment_definition_contacts_whatsapp_marketing_item_consent import (
    SegmentDefinitionContactsWhatsappMarketingItemConsent,
)
from .segment_definition_contacts_whatsapp_marketing_item_reason import (
    SegmentDefinitionContactsWhatsappMarketingItemReason,
)


class SegmentDefinitionContactsWhatsappMarketingItem(UniversalBaseModel):
    consent: typing.Optional[SegmentDefinitionContactsWhatsappMarketingItemConsent] = pydantic.Field(default=None)
    """
    Selects a subset of the contacts that cannot receive marketing. `confirmed`, or no value, selects all of these contacts. `denied` selects only the contacts that unsubscribed. `unknown` selects only the contacts that never subscribed. On email, these are the contacts that can receive only transactional email. If `sendable` is true, the only permitted value is `confirmed`. Do not use `consent` with `reason`. If a request breaks one of these rules, the API returns a 400 error. On email, `denied` also selects the contacts that an account admin unsubscribed.
    """

    reason: typing.Optional[SegmentDefinitionContactsWhatsappMarketingItemReason] = pydantic.Field(default=None)
    """
    Selects the contacts that Mailchimp removed because of delivery problems (cleaned contacts). Use it only on email, and only when `sendable` is false. Do not use it with `consent`. If a request breaks one of these rules, the API returns a 400 error.
    """

    sendable: bool = pydantic.Field()
    """
    Shows if the contacts can receive marketing on this channel now. Use it with `consent` and `reason` to select subscription statuses.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
