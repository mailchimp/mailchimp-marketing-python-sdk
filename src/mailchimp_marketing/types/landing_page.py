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
from .landing_page_links_item import LandingPageLinksItem
from .landing_page_status import LandingPageStatus
from .landing_page_tracking import LandingPageTracking


class LandingPage(UniversalBaseModel):
    """
    A summary of an individual landing page's settings and content.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[LandingPageLinksItem]],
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
    The time this landing page was created.
    """

    created_by_source: typing.Optional[str] = pydantic.Field(default=None)
    """
    Created by mobile or web
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The description of this landing page.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A string that uniquely identifies this landing page.
    """

    list_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The list's ID associated with this landing page.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of this landing page.
    """

    published_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time this landing page was published.
    """

    status: typing.Optional[LandingPageStatus] = pydantic.Field(default=None)
    """
    The status of this landing page.
    """

    store_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the store associated with this landing page.
    """

    template_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The template_id of this landing page.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of this landing page seen in the browser's title bar.
    """

    tracking: typing.Optional[LandingPageTracking] = pydantic.Field(default=None)
    """
    The tracking settings applied to this landing page.
    """

    unpublished_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time this landing page was unpublished.
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time this landing page was updated at.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The url of the published landing page.
    """

    web_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ID used in the Mailchimp web application.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
