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
from .segment_definition_contacts_whatsapp_marketing_item import SegmentDefinitionContactsWhatsappMarketingItem
from .segment_definition_contacts_whatsapp_transactional_item import SegmentDefinitionContactsWhatsappTransactionalItem


class SegmentDefinitionContactsWhatsapp(UniversalBaseModel):
    marketing: typing.Optional[typing.List[SegmentDefinitionContactsWhatsappMarketingItem]] = pydantic.Field(
        default=None
    )
    """
    The marketing subscription statuses that the segment includes on this channel. Each entry selects one or more statuses. The segment includes the contacts of all entries.
    """

    transactional: typing.Optional[typing.List[SegmentDefinitionContactsWhatsappTransactionalItem]] = pydantic.Field(
        default=None
    )
    """
    Reserved. Do not use this property. If a request includes it, the API returns a 400 error.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
