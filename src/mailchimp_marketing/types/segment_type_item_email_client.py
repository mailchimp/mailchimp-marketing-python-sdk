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
from .segment_type_item_email_client_field import SegmentTypeItemEmailClientField
from .segment_type_item_email_client_op import SegmentTypeItemEmailClientOp


class SegmentTypeItemEmailClient(UniversalBaseModel):
    """
    Segment by use of a particular email client.
    """

    field: SegmentTypeItemEmailClientField = pydantic.Field()
    """
    Segment by use of a particular email client.
    """

    op: SegmentTypeItemEmailClientOp = pydantic.Field()
    """
    The operation to determine whether we select clients that match the value, or clients that do not match the value.
    """

    value: str = pydantic.Field()
    """
    The name of the email client.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
