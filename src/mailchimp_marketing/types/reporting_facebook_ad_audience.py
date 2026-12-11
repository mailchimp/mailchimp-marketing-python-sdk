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
from .reporting_facebook_ad_audience_email_source import ReportingFacebookAdAudienceEmailSource
from .reporting_facebook_ad_audience_source_type import ReportingFacebookAdAudienceSourceType
from .reporting_facebook_ad_audience_targeting_specs import ReportingFacebookAdAudienceTargetingSpecs
from .reporting_facebook_ad_audience_type import ReportingFacebookAdAudienceType


class ReportingFacebookAdAudience(UniversalBaseModel):
    """
    Audience settings
    """

    email_source: typing.Optional[ReportingFacebookAdAudienceEmailSource] = None
    include_source_in_target: typing.Optional[bool] = pydantic.Field(default=None)
    """
    To include list contacts as part of audience
    """

    lookalike_country_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    To find similar audience in given country
    """

    source_type: typing.Optional[ReportingFacebookAdAudienceSourceType] = pydantic.Field(default=None)
    """
    List or Facebook based audience
    """

    targeting_specs: typing.Optional[ReportingFacebookAdAudienceTargetingSpecs] = None
    type: typing.Optional[ReportingFacebookAdAudienceType] = pydantic.Field(default=None)
    """
    Type of the audience
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
