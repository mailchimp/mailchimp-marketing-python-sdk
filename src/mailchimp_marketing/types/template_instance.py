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
from .template_instance_content_type import TemplateInstanceContentType
from .template_instance_links_item import TemplateInstanceLinksItem


class TemplateInstance(UniversalBaseModel):
    """
    Information about a specific template.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[TemplateInstanceLinksItem]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    active: typing.Optional[bool] = pydantic.Field(default=None)
    """
    User templates are not 'deleted,' but rather marked as 'inactive.' Returns whether the template is still active.
    """

    category: typing.Optional[str] = pydantic.Field(default=None)
    """
    If available, the category the template is listed in.
    """

    content_type: typing.Optional[TemplateInstanceContentType] = pydantic.Field(default=None)
    """
    How the template's content is put together.
    """

    created_by: typing.Optional[str] = pydantic.Field(default=None)
    """
    The login name for template's creator.
    """

    date_created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the template was created in ISO 8601 format.
    """

    date_edited: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the template was edited in ISO 8601 format.
    """

    drag_and_drop: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the template uses the drag and drop editor.
    """

    edited_by: typing.Optional[str] = pydantic.Field(default=None)
    """
    The login name who last edited the template.
    """

    folder_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The id of the folder the template is currently in.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The individual id for the template.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the template.
    """

    responsive: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the template contains media queries to make it responsive.
    """

    share_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL used for [template sharing](https://mailchimp.com/help/share-a-template/).
    """

    thumbnail: typing.Optional[str] = pydantic.Field(default=None)
    """
    If available, the URL for a thumbnail of the template.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of template (user, base, or gallery).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
