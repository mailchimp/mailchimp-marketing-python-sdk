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
from .update_store_order_ecommerce_request_billing_address_latitude import (
    UpdateStoreOrderEcommerceRequestBillingAddressLatitude,
)
from .update_store_order_ecommerce_request_billing_address_longitude import (
    UpdateStoreOrderEcommerceRequestBillingAddressLongitude,
)


class UpdateStoreOrderEcommerceRequestBillingAddress(UniversalBaseModel):
    """
    The billing address for the order.
    """

    address1: typing.Optional[str] = pydantic.Field(default=None)
    """
    The billing address for the order.
    """

    address2: typing.Optional[str] = pydantic.Field(default=None)
    """
    An additional field for the billing address.
    """

    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    The city in the billing address.
    """

    company: typing.Optional[str] = pydantic.Field(default=None)
    """
    The company associated with the billing address.
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    The country in the billing address.
    """

    country_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The two-letter code for the country in the billing address.
    """

    latitude: typing.Optional[UpdateStoreOrderEcommerceRequestBillingAddressLatitude] = pydantic.Field(default=None)
    """
    The latitude for the billing address location.
    """

    longitude: typing.Optional[UpdateStoreOrderEcommerceRequestBillingAddressLongitude] = pydantic.Field(default=None)
    """
    The longitude for the billing address location.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name associated with an order's billing address.
    """

    phone: typing.Optional[str] = pydantic.Field(default=None)
    """
    The phone number for the billing address.
    """

    postal_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The postal or zip code in the billing address.
    """

    province: typing.Optional[str] = pydantic.Field(default=None)
    """
    The state or normalized province in the billing address.
    """

    province_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The two-letter code for the province or state in the billing address.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
