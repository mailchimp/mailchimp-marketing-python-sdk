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
from .segment_type_item_ecomm_category_field import SegmentTypeItemEcommCategoryField
from .segment_type_item_ecomm_category_op import SegmentTypeItemEcommCategoryOp


class SegmentTypeItemEcommCategory(UniversalBaseModel):
    """
    Segment by purchases in specific items or categories.
    """

    field: typing.Optional[SegmentTypeItemEcommCategoryField] = pydantic.Field(default=None)
    """
    Segment by purchases in specific items or categories.
    """

    op: typing.Optional[SegmentTypeItemEcommCategoryOp] = pydantic.Field(default=None)
    """
    A member who has purchased from a category/specific item that is/is not a specific name, where the category/item name contains/doesn't contain a specific phrase or string, or a category/item name that starts/ends with a string.
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ecommerce category/item information.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
