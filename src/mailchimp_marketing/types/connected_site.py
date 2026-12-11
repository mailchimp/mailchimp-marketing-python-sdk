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
from .connected_site_links_item import ConnectedSiteLinksItem
from .connected_site_site_script import ConnectedSiteSiteScript


class ConnectedSite(UniversalBaseModel):
    """
    Information about a specific connected site.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[ConnectedSiteLinksItem]],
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
    The date and time the connected site was created in ISO 8601 format.
    """

    domain: typing.Optional[str] = pydantic.Field(default=None)
    """
    The connected site domain.
    """

    foreign_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier for the site.
    """

    is_pixel_enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the Mailchimp tracking pixel is enabled for this connected site.
    """

    list_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier for the list associated with the connected site, if any. Required before enabling the Mailchimp tracking pixel.
    """

    platform: typing.Optional[str] = pydantic.Field(default=None)
    """
    The platform of the connected site.
    """

    site_script: typing.Optional[ConnectedSiteSiteScript] = pydantic.Field(default=None)
    """
    The script used to connect your site with Mailchimp.
    """

    store_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier for the ecommerce store that's associated with the connected site (if any). The store_id for a specific connected site can't change.
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the connected site was last updated in ISO 8601 format.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
