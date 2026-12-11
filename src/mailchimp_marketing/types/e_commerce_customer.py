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
from .e_commerce_customer_address import ECommerceCustomerAddress
from .e_commerce_customer_links_item import ECommerceCustomerLinksItem
from .e_commerce_customer_total_spent import ECommerceCustomerTotalSpent


class ECommerceCustomer(UniversalBaseModel):
    """
    Information about a specific customer.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[ECommerceCustomerLinksItem]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    address: typing.Optional[ECommerceCustomerAddress] = pydantic.Field(default=None)
    """
    The customer's address.
    """

    company: typing.Optional[str] = pydantic.Field(default=None)
    """
    The customer's company.
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the customer was created in ISO 8601 format.
    """

    email_address: typing.Optional[str] = pydantic.Field(default=None)
    """
    The customer's email address.
    """

    first_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The customer's first name.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique identifier for the customer.
    """

    last_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The customer's last name.
    """

    opt_in_status: typing.Optional[bool] = pydantic.Field(default=None)
    """
    The customer's opt-in status. This value will never overwrite the opt-in status of a pre-existing Mailchimp list member, but will apply to list members that are added through the e-commerce API endpoints. Customers who don't opt in to your Mailchimp list [will be added as `Transactional` members](https://mailchimp.com/developer/marketing/docs/e-commerce/#customers).
    """

    orders_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    The customer's total order count.
    """

    sms_phone_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    A US phone number for SMS contact.
    """

    total_spent: typing.Optional[ECommerceCustomerTotalSpent] = None
    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the customer was last updated in ISO 8601 format.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
