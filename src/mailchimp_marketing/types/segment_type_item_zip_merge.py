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
from .segment_type_item_zip_merge_op import SegmentTypeItemZipMergeOp


class SegmentTypeItemZipMerge(UniversalBaseModel):
    """
    Segment by an address-type merge field within a given distance.
    """

    extra: str = pydantic.Field()
    """
    The city or the zip being used to segment against.
    """

    field: str = pydantic.Field()
    """
    An address or zip-type merge field to segment.
    """

    op: SegmentTypeItemZipMergeOp = pydantic.Field()
    """
    Whether the member's address merge field is within a given distance from a city or zip.
    """

    value: str = pydantic.Field()
    """
    The distance from the city/zip.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
