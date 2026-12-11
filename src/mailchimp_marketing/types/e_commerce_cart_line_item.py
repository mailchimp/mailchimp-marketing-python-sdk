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
from .e_commerce_cart_line_item_links_item import ECommerceCartLineItemLinksItem


class ECommerceCartLineItem(UniversalBaseModel):
    """
    Information about a specific cart line item.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[ECommerceCartLineItemLinksItem]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique identifier for the cart line item.
    """

    price: typing.Optional[float] = pydantic.Field(default=None)
    """
    The price of a cart line item.
    """

    product_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique identifier for the product associated with the cart line item.
    """

    product_title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the product for the cart line item.
    """

    product_variant_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique identifier for the product variant associated with the cart line item.
    """

    product_variant_title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the product variant for the cart line item.
    """

    quantity: typing.Optional[int] = pydantic.Field(default=None)
    """
    The quantity of a cart line item.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
