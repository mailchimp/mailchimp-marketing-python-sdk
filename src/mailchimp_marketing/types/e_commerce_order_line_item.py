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
from .e_commerce_order_line_item_links_item import ECommerceOrderLineItemLinksItem
from .e_commerce_order_line_item_price import ECommerceOrderLineItemPrice


class ECommerceOrderLineItem(UniversalBaseModel):
    """
    Information about a specific order line.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[ECommerceOrderLineItemLinksItem]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    discount: typing.Optional[float] = pydantic.Field(default=None)
    """
    The total discount amount applied to a line item.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique identifier for an order line item.
    """

    image_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The image URL for a product.
    """

    price: typing.Optional[ECommerceOrderLineItemPrice] = None
    product_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique identifier for the product associated with an order line item.
    """

    product_title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the product for an order line item.
    """

    product_variant_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique identifier for the product variant associated with an order line item.
    """

    product_variant_title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the product variant for an order line item.
    """

    quantity: typing.Optional[int] = pydantic.Field(default=None)
    """
    The order line item quantity.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
