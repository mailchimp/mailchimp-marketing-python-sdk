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
from .automation_workflow_email_trigger_settings_runtime import AutomationWorkflowEmailTriggerSettingsRuntime
from .automation_workflow_email_trigger_settings_workflow_type import AutomationWorkflowEmailTriggerSettingsWorkflowType


class AutomationWorkflowEmailTriggerSettings(UniversalBaseModel):
    """
    Available triggers for Automation workflows.
    """

    runtime: typing.Optional[AutomationWorkflowEmailTriggerSettingsRuntime] = pydantic.Field(default=None)
    """
    A workflow's runtime settings for an Automation.
    """

    workflow_emails_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of emails in the Automation workflow.
    """

    workflow_title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the workflow type.
    """

    workflow_type: AutomationWorkflowEmailTriggerSettingsWorkflowType = pydantic.Field()
    """
    The type of Automation workflow.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
