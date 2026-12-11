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

AutomationWorkflowEmailDelayAction = typing.Union[
    typing.Literal[
        "previous_campaign_sent",
        "previous_campaign_opened",
        "previous_campaign_not_opened",
        "previous_campaign_clicked_any",
        "previous_campaign_not_clicked_any",
        "previous_campaign_specific_clicked",
        "ecomm_bought_any",
        "ecomm_bought_product",
        "ecomm_bought_category",
        "ecomm_not_bought_any",
        "ecomm_abandoned_cart",
        "campaign_sent",
        "opened_email",
        "not_opened_email",
        "clicked_email",
        "not_clicked_email",
        "campaign_specific_clicked",
        "manual",
        "signup",
        "merge_changed",
        "group_add",
        "group_remove",
        "mandrill_sent",
        "mandrill_opened",
        "mandrill_clicked",
        "mandrill_any",
        "api",
        "goal",
        "annual",
        "birthday",
        "date",
        "date_added",
        "tag_add",
    ],
    typing.Any,
]
