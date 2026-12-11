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
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .create_action_verify_verified_domains_response_status import CreateActionVerifyVerifiedDomainsResponseStatus


class CreateActionVerifyVerifiedDomainsResponse(UniversalBaseModel):
    """
    The verified domains currently on the account.
    """

    authenticated: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether domain authentication is enabled for this domain.
    """

    domain: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of this domain.
    """

    is_free_email_provider: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Returns whether the domain used is a public / free email provider. See [Limitations of Free Email Addresses](https://mailchimp.com/help/limitations-of-free-email-addresses/) for more details.
    """

    status: typing.Optional[CreateActionVerifyVerifiedDomainsResponseStatus] = pydantic.Field(default=None)
    """
    The Domain's current status.
    """

    verification_email: typing.Optional[str] = pydantic.Field(default=None)
    """
    The e-mail address receiving the two-factor challenge for this domain.
    """

    verification_sent: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date/time that the two-factor challenge was sent to the verification email.
    """

    verified: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the domain has been verified for sending.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
