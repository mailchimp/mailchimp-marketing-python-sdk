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
from .campaigns_resend_shortcut_eligibility_to_new_subscribers import CampaignsResendShortcutEligibilityToNewSubscribers
from .campaigns_resend_shortcut_eligibility_to_non_clickers import CampaignsResendShortcutEligibilityToNonClickers
from .campaigns_resend_shortcut_eligibility_to_non_openers import CampaignsResendShortcutEligibilityToNonOpeners
from .campaigns_resend_shortcut_eligibility_to_non_purchasers import CampaignsResendShortcutEligibilityToNonPurchasers


class CampaignsResendShortcutEligibility(UniversalBaseModel):
    """
    Determines if the campaign qualifies for the Campaign Resend Shortcuts. Only included when query parameter `include_resend_shortcuts` is `true`.
    """

    to_new_subscribers: typing.Optional[CampaignsResendShortcutEligibilityToNewSubscribers] = pydantic.Field(
        default=None
    )
    """
    Determines if the campaign qualifies to be resent to new subscribers.
    """

    to_non_clickers: typing.Optional[CampaignsResendShortcutEligibilityToNonClickers] = pydantic.Field(default=None)
    """
    Determines if the campaign qualifies to be resent to non-clickers.
    """

    to_non_openers: typing.Optional[CampaignsResendShortcutEligibilityToNonOpeners] = pydantic.Field(default=None)
    """
    Determines if the campaign qualifies to be resent to non-openers.
    """

    to_non_purchasers: typing.Optional[CampaignsResendShortcutEligibilityToNonPurchasers] = pydantic.Field(default=None)
    """
    Determines if the campaign qualifies to be resent to non-purchasers.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
