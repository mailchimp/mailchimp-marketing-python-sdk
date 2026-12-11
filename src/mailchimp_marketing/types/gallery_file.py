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
from .gallery_file_links_item import GalleryFileLinksItem
from .gallery_file_type import GalleryFileType


class GalleryFile(UniversalBaseModel):
    """
    An individual file listed in the File Manager.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[GalleryFileLinksItem]],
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
    The date and time a file was added to the File Manager in ISO 8601 format.
    """

    created_by: typing.Optional[str] = pydantic.Field(default=None)
    """
    The username of the profile that uploaded the file.
    """

    folder_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The id of the folder.
    """

    full_size_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The url of the full-size file.
    """

    height: typing.Optional[int] = pydantic.Field(default=None)
    """
    The height of an image.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique id of the file.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the file.
    """

    size: typing.Optional[int] = pydantic.Field(default=None)
    """
    The size of the file in bytes.
    """

    thumbnail_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The url of the thumbnail preview.
    """

    type: typing.Optional[GalleryFileType] = pydantic.Field(default=None)
    """
    The type of file in the File Manager.
    """

    width: typing.Optional[int] = pydantic.Field(default=None)
    """
    The width of the image.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
