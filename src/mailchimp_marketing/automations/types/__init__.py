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

# isort: skip_file

import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_automations_request_recipients import CreateAutomationsRequestRecipients
    from .create_automations_request_settings import CreateAutomationsRequestSettings
    from .create_automations_request_trigger_settings import CreateAutomationsRequestTriggerSettings
    from .create_automations_request_trigger_settings_workflow_type import (
        CreateAutomationsRequestTriggerSettingsWorkflowType,
    )
    from .list_automations_request_status import ListAutomationsRequestStatus
    from .list_automations_response import ListAutomationsResponse
    from .list_automations_response_links_item import ListAutomationsResponseLinksItem
    from .list_automations_response_links_item_method import ListAutomationsResponseLinksItemMethod
    from .list_email_queue_automations_response import ListEmailQueueAutomationsResponse
    from .list_email_queue_automations_response_links_item_item import ListEmailQueueAutomationsResponseLinksItemItem
    from .list_email_queue_automations_response_links_item_item_method import (
        ListEmailQueueAutomationsResponseLinksItemItemMethod,
    )
    from .list_email_queue_automations_response_queue_item import ListEmailQueueAutomationsResponseQueueItem
    from .list_email_queue_automations_response_queue_item_links_item_item import (
        ListEmailQueueAutomationsResponseQueueItemLinksItemItem,
    )
    from .list_email_queue_automations_response_queue_item_links_item_item_method import (
        ListEmailQueueAutomationsResponseQueueItemLinksItemItemMethod,
    )
    from .list_emails_automations_response import ListEmailsAutomationsResponse
    from .list_emails_automations_response_links_item_item import ListEmailsAutomationsResponseLinksItemItem
    from .list_emails_automations_response_links_item_item_method import (
        ListEmailsAutomationsResponseLinksItemItemMethod,
    )
    from .list_removed_subscribers_automations_response import ListRemovedSubscribersAutomationsResponse
    from .list_removed_subscribers_automations_response_links_item_item import (
        ListRemovedSubscribersAutomationsResponseLinksItemItem,
    )
    from .list_removed_subscribers_automations_response_links_item_item_method import (
        ListRemovedSubscribersAutomationsResponseLinksItemItemMethod,
    )
    from .update_email_automations_request_delay import UpdateEmailAutomationsRequestDelay
    from .update_email_automations_request_delay_action import UpdateEmailAutomationsRequestDelayAction
    from .update_email_automations_request_delay_direction import UpdateEmailAutomationsRequestDelayDirection
    from .update_email_automations_request_delay_type import UpdateEmailAutomationsRequestDelayType
    from .update_email_automations_request_settings import UpdateEmailAutomationsRequestSettings
_dynamic_imports: typing.Dict[str, str] = {
    "CreateAutomationsRequestRecipients": ".create_automations_request_recipients",
    "CreateAutomationsRequestSettings": ".create_automations_request_settings",
    "CreateAutomationsRequestTriggerSettings": ".create_automations_request_trigger_settings",
    "CreateAutomationsRequestTriggerSettingsWorkflowType": ".create_automations_request_trigger_settings_workflow_type",
    "ListAutomationsRequestStatus": ".list_automations_request_status",
    "ListAutomationsResponse": ".list_automations_response",
    "ListAutomationsResponseLinksItem": ".list_automations_response_links_item",
    "ListAutomationsResponseLinksItemMethod": ".list_automations_response_links_item_method",
    "ListEmailQueueAutomationsResponse": ".list_email_queue_automations_response",
    "ListEmailQueueAutomationsResponseLinksItemItem": ".list_email_queue_automations_response_links_item_item",
    "ListEmailQueueAutomationsResponseLinksItemItemMethod": ".list_email_queue_automations_response_links_item_item_method",
    "ListEmailQueueAutomationsResponseQueueItem": ".list_email_queue_automations_response_queue_item",
    "ListEmailQueueAutomationsResponseQueueItemLinksItemItem": ".list_email_queue_automations_response_queue_item_links_item_item",
    "ListEmailQueueAutomationsResponseQueueItemLinksItemItemMethod": ".list_email_queue_automations_response_queue_item_links_item_item_method",
    "ListEmailsAutomationsResponse": ".list_emails_automations_response",
    "ListEmailsAutomationsResponseLinksItemItem": ".list_emails_automations_response_links_item_item",
    "ListEmailsAutomationsResponseLinksItemItemMethod": ".list_emails_automations_response_links_item_item_method",
    "ListRemovedSubscribersAutomationsResponse": ".list_removed_subscribers_automations_response",
    "ListRemovedSubscribersAutomationsResponseLinksItemItem": ".list_removed_subscribers_automations_response_links_item_item",
    "ListRemovedSubscribersAutomationsResponseLinksItemItemMethod": ".list_removed_subscribers_automations_response_links_item_item_method",
    "UpdateEmailAutomationsRequestDelay": ".update_email_automations_request_delay",
    "UpdateEmailAutomationsRequestDelayAction": ".update_email_automations_request_delay_action",
    "UpdateEmailAutomationsRequestDelayDirection": ".update_email_automations_request_delay_direction",
    "UpdateEmailAutomationsRequestDelayType": ".update_email_automations_request_delay_type",
    "UpdateEmailAutomationsRequestSettings": ".update_email_automations_request_settings",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "CreateAutomationsRequestRecipients",
    "CreateAutomationsRequestSettings",
    "CreateAutomationsRequestTriggerSettings",
    "CreateAutomationsRequestTriggerSettingsWorkflowType",
    "ListAutomationsRequestStatus",
    "ListAutomationsResponse",
    "ListAutomationsResponseLinksItem",
    "ListAutomationsResponseLinksItemMethod",
    "ListEmailQueueAutomationsResponse",
    "ListEmailQueueAutomationsResponseLinksItemItem",
    "ListEmailQueueAutomationsResponseLinksItemItemMethod",
    "ListEmailQueueAutomationsResponseQueueItem",
    "ListEmailQueueAutomationsResponseQueueItemLinksItemItem",
    "ListEmailQueueAutomationsResponseQueueItemLinksItemItemMethod",
    "ListEmailsAutomationsResponse",
    "ListEmailsAutomationsResponseLinksItemItem",
    "ListEmailsAutomationsResponseLinksItemItemMethod",
    "ListRemovedSubscribersAutomationsResponse",
    "ListRemovedSubscribersAutomationsResponseLinksItemItem",
    "ListRemovedSubscribersAutomationsResponseLinksItemItemMethod",
    "UpdateEmailAutomationsRequestDelay",
    "UpdateEmailAutomationsRequestDelayAction",
    "UpdateEmailAutomationsRequestDelayDirection",
    "UpdateEmailAutomationsRequestDelayType",
    "UpdateEmailAutomationsRequestSettings",
]
