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
from .upsert_store_product_ecommerce_request_variants_item_id import UpsertStoreProductEcommerceRequestVariantsItemId
from .upsert_store_product_ecommerce_request_variants_item_price import (
    UpsertStoreProductEcommerceRequestVariantsItemPrice,
)


class UpsertStoreProductEcommerceRequestVariantsItem(UniversalBaseModel):
    """
    Information about a specific product variant.
    """

    backorders: typing.Optional[str] = pydantic.Field(default=None)
    """
    The backorders of a product variant.
    """

    id: UpsertStoreProductEcommerceRequestVariantsItemId = pydantic.Field()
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

    price: typing.Optional[UpsertStoreProductEcommerceRequestVariantsItemPrice] = None
    sku: typing.Optional[str] = pydantic.Field(default=None)
    """
    The stock keeping unit (SKU) of a product variant.
    """

    title: str = pydantic.Field()
    """
    The title of a product variant.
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
