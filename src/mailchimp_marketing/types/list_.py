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
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .list_links_item import ListLinksItem
from .list_options import ListOptions
from .list_type import ListType


class List(UniversalBaseModel):
    """
    Information about a specific segment.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[ListLinksItem]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the segment was created in ISO 8601 format.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique id for the segment.
    """

    list_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The list id.
    """

    member_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of active subscribers currently included in the segment.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the segment.
    """

    options: typing.Optional[ListOptions] = pydantic.Field(default=None)
    """
    The conditions of the segment. Static segments (tags) and fuzzy segments don't have conditions.
    """

    type: typing.Optional[ListType] = pydantic.Field(default=None)
    """
    The type of segment. Static segments are now known as tags. Learn more about [tags](https://mailchimp.com/help/getting-started-tags?utm_source=mc-api&utm_medium=docs&utm_campaign=apidocs).
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the segment was last updated in ISO 8601 format.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
