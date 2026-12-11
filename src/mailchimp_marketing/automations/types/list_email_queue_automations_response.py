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
from .list_email_queue_automations_response_links_item_item import ListEmailQueueAutomationsResponseLinksItemItem
from .list_email_queue_automations_response_queue_item import ListEmailQueueAutomationsResponseQueueItem


class ListEmailQueueAutomationsResponse(UniversalBaseModel):
    """
    An automation workflow
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[typing.List[ListEmailQueueAutomationsResponseLinksItemItem]]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    email_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A string that uniquely identifies an email in an Automation workflow.
    """

    queue: typing.Optional[typing.List[ListEmailQueueAutomationsResponseQueueItem]] = pydantic.Field(default=None)
    """
    An array of objects, each representing a subscriber queue for an email in an Automation workflow.
    """

    total_items: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of items matching the query regardless of pagination.
    """

    workflow_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A string that uniquely identifies an Automation workflow.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
