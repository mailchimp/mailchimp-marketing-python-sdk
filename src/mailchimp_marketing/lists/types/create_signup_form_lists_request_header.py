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
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .create_signup_form_lists_request_header_image_align import CreateSignupFormListsRequestHeaderImageAlign
from .create_signup_form_lists_request_header_image_border_style import (
    CreateSignupFormListsRequestHeaderImageBorderStyle,
)
from .create_signup_form_lists_request_header_image_target import CreateSignupFormListsRequestHeaderImageTarget


class CreateSignupFormListsRequestHeader(UniversalBaseModel):
    """
    Options for customizing your signup form header.
    """

    image_align: typing.Optional[CreateSignupFormListsRequestHeaderImageAlign] = pydantic.Field(default=None)
    """
    Image alignment.
    """

    image_alt: typing.Optional[str] = pydantic.Field(default=None)
    """
    Alt text for the image.
    """

    image_border_color: typing.Optional[str] = pydantic.Field(default=None)
    """
    Image border color.
    """

    image_border_style: typing.Optional[CreateSignupFormListsRequestHeaderImageBorderStyle] = pydantic.Field(
        default=None
    )
    """
    Image border style.
    """

    image_border_width: typing.Optional[str] = pydantic.Field(default=None)
    """
    Image border width.
    """

    image_height: typing.Optional[str] = pydantic.Field(default=None)
    """
    Image height, in pixels.
    """

    image_link: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL that the header image will link to.
    """

    image_target: typing.Optional[CreateSignupFormListsRequestHeaderImageTarget] = pydantic.Field(default=None)
    """
    Image link target.
    """

    image_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Header image URL.
    """

    image_width: typing.Optional[str] = pydantic.Field(default=None)
    """
    Image width, in pixels.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Header text.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
