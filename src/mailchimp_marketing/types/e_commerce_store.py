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
from .e_commerce_store_address import ECommerceStoreAddress
from .e_commerce_store_automations import ECommerceStoreAutomations
from .e_commerce_store_connected_site import ECommerceStoreConnectedSite
from .e_commerce_store_links_item import ECommerceStoreLinksItem


class ECommerceStore(UniversalBaseModel):
    """
    An individual store in an account.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[ECommerceStoreLinksItem]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    address: typing.Optional[ECommerceStoreAddress] = pydantic.Field(default=None)
    """
    The store address.
    """

    automations: typing.Optional[ECommerceStoreAutomations] = pydantic.Field(default=None)
    """
    Details for the automations attached to this store.
    """

    connected_site: typing.Optional[ECommerceStoreConnectedSite] = pydantic.Field(default=None)
    """
    The Connected Site associated with the store.
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the store was created in ISO 8601 format.
    """

    currency_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The three-letter ISO 4217 code for the currency that the store accepts.
    """

    domain: typing.Optional[str] = pydantic.Field(default=None)
    """
    The store domain.  The store domain must be unique within a user account.
    """

    email_address: typing.Optional[str] = pydantic.Field(default=None)
    """
    The email address for the store.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier for the store.
    """

    is_syncing: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to disable automations because the store is currently [syncing](https://mailchimp.com/developer/marketing/docs/e-commerce/#pausing-store-automations).
    """

    list_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier for the list that's associated with the store. The `list_id` for a specific store can't change.
    """

    list_is_active: typing.Optional[bool] = pydantic.Field(default=None)
    """
    The status of the list connected to the store, namely if it's deleted or disabled.
    """

    money_format: typing.Optional[str] = pydantic.Field(default=None)
    """
    The currency format for the store. For example: `$`, `£`, etc.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the store.
    """

    phone: typing.Optional[str] = pydantic.Field(default=None)
    """
    The store phone number.
    """

    platform: typing.Optional[str] = pydantic.Field(default=None)
    """
    The e-commerce platform of the store.
    """

    primary_locale: typing.Optional[str] = pydantic.Field(default=None)
    """
    The primary locale for the store. For example: `en`, `de`, etc.
    """

    timezone: typing.Optional[str] = pydantic.Field(default=None)
    """
    The timezone for the store.
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the store was last updated in ISO 8601 format.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
