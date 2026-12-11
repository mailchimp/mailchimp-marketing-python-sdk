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
from .landing_page_report_ecommerce import LandingPageReportEcommerce
from .landing_page_report_links_item import LandingPageReportLinksItem
from .landing_page_report_signup_tags_item import LandingPageReportSignupTagsItem
from .landing_page_report_timeseries import LandingPageReportTimeseries


class LandingPageReport(UniversalBaseModel):
    """
    A summary of an individual landing page's settings and content.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[LandingPageReportLinksItem]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    clicks: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of clicks to this landing pages.
    """

    conversion_rate: typing.Optional[float] = pydantic.Field(default=None)
    """
    The percentage of people who visited your landing page and were added to your list.
    """

    ecommerce: typing.Optional[LandingPageReportEcommerce] = None
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A string that uniquely identifies this landing page.
    """

    list_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The list id connected to this landing page.
    """

    list_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    List Name
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of this landing page the user will see.
    """

    published_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time this landing page was published.
    """

    signup_tags: typing.Optional[typing.List[LandingPageReportSignupTagsItem]] = pydantic.Field(default=None)
    """
    A list of tags associated to the landing page.
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    The status of the landing page.
    """

    subscribes: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of subscribes to this landing pages.
    """

    timeseries: typing.Optional[LandingPageReportTimeseries] = None
    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the landing page the user's customers will see.
    """

    unique_visits: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of unique visits to this landing pages.
    """

    unpublished_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time this landing page was unpublished.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The landing page url.
    """

    visits: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of visits to this landing pages.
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
