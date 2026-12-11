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
from .update_store_ecommerce_request_address_latitude import UpdateStoreEcommerceRequestAddressLatitude
from .update_store_ecommerce_request_address_longitude import UpdateStoreEcommerceRequestAddressLongitude


class UpdateStoreEcommerceRequestAddress(UniversalBaseModel):
    """
    The store address.
    """

    address1: typing.Optional[str] = pydantic.Field(default=None)
    """
    The store's mailing address.
    """

    address2: typing.Optional[str] = pydantic.Field(default=None)
    """
    An additional field for the store's mailing address.
    """

    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    The city the store is located in.
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    The store's country.
    """

    country_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The two-letter code for to the store's country.
    """

    latitude: typing.Optional[UpdateStoreEcommerceRequestAddressLatitude] = pydantic.Field(default=None)
    """
    The latitude of the store location.
    """

    longitude: typing.Optional[UpdateStoreEcommerceRequestAddressLongitude] = pydantic.Field(default=None)
    """
    The longitude of the store location.
    """

    postal_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The store's postal or zip code.
    """

    province: typing.Optional[str] = pydantic.Field(default=None)
    """
    The store's state name or normalized province.
    """

    province_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The two-letter code for the store's province or state.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
