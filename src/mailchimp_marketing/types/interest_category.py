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
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .interest_category_links_item import InterestCategoryLinksItem
from .interest_category_type import InterestCategoryType


class InterestCategory(UniversalBaseModel):
    """
    Interest categories organize interests, which are used to group subscribers based on their preferences. These correspond to Group Titles the application.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[InterestCategoryLinksItem]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    display_order: typing.Optional[int] = pydantic.Field(default=None)
    """
    The order that the categories are displayed in the list. Lower numbers display first.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The id for the interest category.
    """

    list_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique list id for the category.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text description of this category. This field appears on signup forms and is often phrased as a question.
    """

    type: typing.Optional[InterestCategoryType] = pydantic.Field(default=None)
    """
    Determines how this category’s interests appear on signup forms.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
