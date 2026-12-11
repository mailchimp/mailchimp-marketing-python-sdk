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
from .segment_type_item_date_field import SegmentTypeItemDateField
from .segment_type_item_date_op import SegmentTypeItemDateOp


class SegmentTypeItemDate(UniversalBaseModel):
    """
    Segment by a specific date field.
    """

    extra: typing.Optional[str] = pydantic.Field(default=None)
    """
    When segmenting on 'date' or 'campaign', the date for the segment formatted as YYYY-MM-DD or the web id for the campaign.
    """

    field: SegmentTypeItemDateField = pydantic.Field()
    """
    The type of date field to segment on: The opt-in time for a signup, the date the subscriber was last updated, or the date of their last ecomm purchase.
    """

    op: SegmentTypeItemDateOp = pydantic.Field()
    """
    When the event took place:  Before, after, is a specific date, is not a specific date, is blank, or is not blank.
    """

    value: str = pydantic.Field()
    """
    What type of data to segment on: a specific date, a specific campaign, or the last campaign sent.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
