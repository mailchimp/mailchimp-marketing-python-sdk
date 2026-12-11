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
from .e_commerce_product_variant_links_item import ECommerceProductVariantLinksItem


class ECommerceProductVariant(UniversalBaseModel):
    """
    Information about a specific product variant.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[ECommerceProductVariantLinksItem]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    backorders: typing.Optional[str] = pydantic.Field(default=None)
    """
    The backorders of a product variant.
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the product was created in ISO 8601 format.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique identifier for the product variant.
    """

    image_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The image URL for a product variant.
    """

    inventory_quantity: typing.Optional[int] = pydantic.Field(default=None)
    """
    The inventory quantity of a product variant.
    """

    price: typing.Optional[float] = pydantic.Field(default=None)
    """
    The price of a product variant.
    """

    sku: typing.Optional[str] = pydantic.Field(default=None)
    """
    The stock keeping unit (SKU) of a product variant.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of a product variant.
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the product was last updated in ISO 8601 format.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL for a product variant.
    """

    visibility: typing.Optional[str] = pydantic.Field(default=None)
    """
    The visibility of a product variant.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
