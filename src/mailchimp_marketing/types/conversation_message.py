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
from .conversation_message_links_item import ConversationMessageLinksItem


class ConversationMessage(UniversalBaseModel):
    """
    An individual message in a conversation. Conversation tracking is a feature available to paid accounts that lets you view replies to your campaigns in your Mailchimp account.
    """

    links: typing_extensions.Annotated[
        typing.Optional[typing.List[ConversationMessageLinksItem]],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links", description="A list of link types and descriptions for the API schema documents."
        ),
    ] = None
    """
    A list of link types and descriptions for the API schema documents.
    """

    conversation_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A string that identifies this message's conversation
    """

    from_email: typing.Optional[str] = pydantic.Field(default=None)
    """
    A label representing the email of the sender of this message
    """

    from_label: typing.Optional[str] = pydantic.Field(default=None)
    """
    A label representing the sender of this message
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A string that uniquely identifies this message
    """

    list_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The list's web ID
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    The plain-text content of the message
    """

    read: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether this message has been marked as read
    """

    subject: typing.Optional[str] = pydantic.Field(default=None)
    """
    The subject of this message
    """

    timestamp: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the message was either sent or received in ISO 8601 format.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
