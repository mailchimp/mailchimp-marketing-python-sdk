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
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .list_account_exports_response_exports_item_links_item import ListAccountExportsResponseExportsItemLinksItem


class ListAccountExportsResponseExportsItem(UniversalBaseModel):
    """
    An account export.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[ListAccountExportsResponseExportsItemLinksItem]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    download_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    If the export is finished, the download URL for an export. URLs are only valid for 90 days after the export completes.
    """

    export_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ID for the export.
    """

    finished: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    If finished, the finish time for the export.
    """

    size_in_bytes: typing.Optional[int] = pydantic.Field(default=None)
    """
    The size of the uncompressed export in bytes.
    """

    started: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Start time for the export.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
