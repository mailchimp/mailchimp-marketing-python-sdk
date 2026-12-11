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
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .add_webhook_events import AddWebhookEvents
from .add_webhook_sources import AddWebhookSources


class AddWebhook(UniversalBaseModel):
    """
    Configure a webhook for the given list.
    """

    events: typing.Optional[AddWebhookEvents] = pydantic.Field(default=None)
    """
    The events that can trigger the webhook and whether they are enabled.
    """

    sources: typing.Optional[AddWebhookSources] = pydantic.Field(default=None)
    """
    The possible sources of any events that can trigger the webhook and whether they are enabled.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    A valid URL for the Webhook.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
