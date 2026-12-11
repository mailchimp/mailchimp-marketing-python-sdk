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
from .facebook_ad_recipients_segments_excluded_item import FacebookAdRecipientsSegmentsExcludedItem
from .facebook_ad_recipients_segments_targets_item import FacebookAdRecipientsSegmentsTargetsItem


class FacebookAdRecipientsSegments(UniversalBaseModel):
    """
    The segments the campaign is sent to or excludes.
    """

    excluded: typing.Optional[typing.List[FacebookAdRecipientsSegmentsExcludedItem]] = pydantic.Field(default=None)
    """
    Segments whose contacts are excluded from the campaign's recipients.
    """

    targets: typing.Optional[typing.List[FacebookAdRecipientsSegmentsTargetsItem]] = pydantic.Field(default=None)
    """
    Segments the campaign is sent to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
