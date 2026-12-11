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
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.e_commerce_order_line_item import ECommerceOrderLineItem
from .list_store_order_lines_ecommerce_response_links_item import ListStoreOrderLinesEcommerceResponseLinksItem


class ListStoreOrderLinesEcommerceResponse(UniversalBaseModel):
    """
    A collection of an order's line items.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[ListStoreOrderLinesEcommerceResponseLinksItem]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    lines: typing.Optional[typing.List[ECommerceOrderLineItem]] = pydantic.Field(default=None)
    """
    An array of objects, each representing an order's line item.
    """

    order_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The order id.
    """

    store_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The store id.
    """

    total_items: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of items matching the query regardless of pagination.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
