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
from .segment_definition_contacts_email_marketing_item import SegmentDefinitionContactsEmailMarketingItem
from .segment_definition_contacts_email_transactional_item import SegmentDefinitionContactsEmailTransactionalItem


class SegmentDefinitionContactsEmail(UniversalBaseModel):
    marketing: typing.Optional[typing.List[SegmentDefinitionContactsEmailMarketingItem]] = pydantic.Field(default=None)
    """
    The marketing subscription statuses that the segment includes on this channel. Each entry selects one or more statuses. The segment includes the contacts of all entries.
    """

    transactional: typing.Optional[typing.List[SegmentDefinitionContactsEmailTransactionalItem]] = pydantic.Field(
        default=None
    )
    """
    The transactional email statuses that the segment includes. This is an array, the same as `marketing`. Only one entry has an effect.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
