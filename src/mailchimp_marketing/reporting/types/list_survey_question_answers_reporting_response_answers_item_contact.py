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
from .list_survey_question_answers_reporting_response_answers_item_contact_status import (
    ListSurveyQuestionAnswersReportingResponseAnswersItemContactStatus,
)


class ListSurveyQuestionAnswersReportingResponseAnswersItemContact(UniversalBaseModel):
    """
    Information about the contact.
    """

    avatar_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL for the contact's avatar or profile image.
    """

    consents_to_one_to_one_messaging: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether a contact consents to 1:1 messaging.
    """

    contact_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of this contact.
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    The contact's email address.
    """

    email_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The MD5 hash of the lowercase version of the list member's email address.
    """

    full_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The contact's full name.
    """

    phone: typing.Optional[str] = pydantic.Field(default=None)
    """
    The contact's sms phone number.
    """

    status: typing.Optional[ListSurveyQuestionAnswersReportingResponseAnswersItemContactStatus] = pydantic.Field(
        default=None
    )
    """
    The contact's current status.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
