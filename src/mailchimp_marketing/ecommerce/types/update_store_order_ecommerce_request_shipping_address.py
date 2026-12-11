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
from .update_store_order_ecommerce_request_shipping_address_latitude import (
    UpdateStoreOrderEcommerceRequestShippingAddressLatitude,
)
from .update_store_order_ecommerce_request_shipping_address_longitude import (
    UpdateStoreOrderEcommerceRequestShippingAddressLongitude,
)


class UpdateStoreOrderEcommerceRequestShippingAddress(UniversalBaseModel):
    """
    The shipping address for the order.
    """

    address1: typing.Optional[str] = pydantic.Field(default=None)
    """
    The shipping address for the order.
    """

    address2: typing.Optional[str] = pydantic.Field(default=None)
    """
    An additional field for the shipping address.
    """

    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    The city in the order's shipping address.
    """

    company: typing.Optional[str] = pydantic.Field(default=None)
    """
    The company associated with an order's shipping address.
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    The country in the order's shipping address.
    """

    country_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The two-letter code for the country in the shipping address.
    """

    latitude: typing.Optional[UpdateStoreOrderEcommerceRequestShippingAddressLatitude] = pydantic.Field(default=None)
    """
    The latitude for the shipping address location.
    """

    longitude: typing.Optional[UpdateStoreOrderEcommerceRequestShippingAddressLongitude] = pydantic.Field(default=None)
    """
    The longitude for the shipping address location.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name associated with an order's shipping address.
    """

    phone: typing.Optional[str] = pydantic.Field(default=None)
    """
    The phone number for the order's shipping address
    """

    postal_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The postal or zip code in the order's shipping address.
    """

    province: typing.Optional[str] = pydantic.Field(default=None)
    """
    The state or normalized province in the order's shipping address.
    """

    province_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The two-letter code for the province or state the order's shipping address is located in.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
