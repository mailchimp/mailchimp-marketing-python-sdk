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
from .e_commerce_promo_code_links_item import ECommercePromoCodeLinksItem


class ECommercePromoCode(UniversalBaseModel):
    """
    Information about an Ecommerce Store's specific Promo Code
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[ECommercePromoCodeLinksItem]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The discount code. Restricted to UTF-8 characters with max length 50.
    """

    created_at_foreign: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the promotion was created in ISO 8601 format.
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the promo code is currently enabled.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique identifier for the promo Code.
    """

    redemption_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The url that should be used in the promotion campaign restricted to UTF-8 characters with max length 2000.
    """

    updated_at_foreign: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the promotion was updated in ISO 8601 format.
    """

    usage_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of times promo code has been used.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
