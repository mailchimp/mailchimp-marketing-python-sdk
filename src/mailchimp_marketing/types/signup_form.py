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
from .signup_form_contents_item import SignupFormContentsItem
from .signup_form_header import SignupFormHeader
from .signup_form_links_item import SignupFormLinksItem
from .signup_form_styles_item import SignupFormStylesItem


class SignupForm(UniversalBaseModel):
    """
    List signup form.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[SignupFormLinksItem]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    contents: typing.Optional[typing.List[SignupFormContentsItem]] = pydantic.Field(default=None)
    """
    The signup form body content.
    """

    header: typing.Optional[SignupFormHeader] = pydantic.Field(default=None)
    """
    Options for customizing your signup form header.
    """

    list_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The signup form's list id.
    """

    signup_form_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Signup form URL.
    """

    styles: typing.Optional[typing.List[SignupFormStylesItem]] = pydantic.Field(default=None)
    """
    An array of objects, each representing an element style for the signup form.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
