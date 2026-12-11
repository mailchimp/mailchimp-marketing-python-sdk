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
    from .types import (
        ListAbuseReportsReportsResponse,
        ListAbuseReportsReportsResponseLinksItem,
        ListAbuseReportsReportsResponseLinksItemMethod,
        ListAdviceReportsResponse,
        ListAdviceReportsResponseAdviceItem,
        ListAdviceReportsResponseAdviceItemLinksItem,
        ListAdviceReportsResponseAdviceItemLinksItemMethod,
        ListAdviceReportsResponseAdviceItemType,
        ListAdviceReportsResponseLinksItem,
        ListAdviceReportsResponseLinksItemMethod,
        ListClickDetailMembersReportsResponse,
        ListClickDetailMembersReportsResponseLinksItem,
        ListClickDetailMembersReportsResponseLinksItemMethod,
        ListClickDetailsReportsRequestSortDir,
        ListClickDetailsReportsRequestSortField,
        ListClickDetailsReportsResponse,
        ListClickDetailsReportsResponseLinksItem,
        ListClickDetailsReportsResponseLinksItemMethod,
        ListDomainPerformanceReportsResponse,
        ListDomainPerformanceReportsResponseDomainsItem,
        ListDomainPerformanceReportsResponseLinksItem,
        ListDomainPerformanceReportsResponseLinksItemMethod,
        ListEcommerceProductActivityReportsRequestSortField,
        ListEcommerceProductActivityReportsResponse,
        ListEcommerceProductActivityReportsResponseLinksItem,
        ListEcommerceProductActivityReportsResponseLinksItemMethod,
        ListEcommerceProductActivityReportsResponseProductsItem,
        ListEepurlReportsResponse,
        ListEepurlReportsResponseClicks,
        ListEepurlReportsResponseClicksLocationsItem,
        ListEepurlReportsResponseLinksItem,
        ListEepurlReportsResponseLinksItemMethod,
        ListEepurlReportsResponseReferrersItem,
        ListEepurlReportsResponseTwitter,
        ListEepurlReportsResponseTwitterStatusesItem,
        ListEmailActivityReportsResponse,
        ListEmailActivityReportsResponseLinksItem,
        ListEmailActivityReportsResponseLinksItemMethod,
        ListLocationsReportsResponse,
        ListLocationsReportsResponseLinksItem,
        ListLocationsReportsResponseLinksItemMethod,
        ListLocationsReportsResponseLocationsItem,
        ListOpenDetailsReportsRequestSortDir,
        ListOpenDetailsReportsRequestSortField,
        ListOpenDetailsReportsResponse,
        ListOpenDetailsReportsResponseLinksItem,
        ListOpenDetailsReportsResponseLinksItemMethod,
        ListReportsRequestType,
        ListReportsResponse,
        ListReportsResponseLinksItem,
        ListReportsResponseLinksItemMethod,
        ListSentToReportsResponse,
        ListSentToReportsResponseLinksItem,
        ListSentToReportsResponseLinksItemMethod,
        ListSubReportsReportsResponse,
        ListSubReportsReportsResponseLinksItem,
        ListSubReportsReportsResponseLinksItemMethod,
        ListUnsubscribedReportsResponse,
        ListUnsubscribedReportsResponseLinksItem,
        ListUnsubscribedReportsResponseLinksItemMethod,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "ListAbuseReportsReportsResponse": ".types",
    "ListAbuseReportsReportsResponseLinksItem": ".types",
    "ListAbuseReportsReportsResponseLinksItemMethod": ".types",
    "ListAdviceReportsResponse": ".types",
    "ListAdviceReportsResponseAdviceItem": ".types",
    "ListAdviceReportsResponseAdviceItemLinksItem": ".types",
    "ListAdviceReportsResponseAdviceItemLinksItemMethod": ".types",
    "ListAdviceReportsResponseAdviceItemType": ".types",
    "ListAdviceReportsResponseLinksItem": ".types",
    "ListAdviceReportsResponseLinksItemMethod": ".types",
    "ListClickDetailMembersReportsResponse": ".types",
    "ListClickDetailMembersReportsResponseLinksItem": ".types",
    "ListClickDetailMembersReportsResponseLinksItemMethod": ".types",
    "ListClickDetailsReportsRequestSortDir": ".types",
    "ListClickDetailsReportsRequestSortField": ".types",
    "ListClickDetailsReportsResponse": ".types",
    "ListClickDetailsReportsResponseLinksItem": ".types",
    "ListClickDetailsReportsResponseLinksItemMethod": ".types",
    "ListDomainPerformanceReportsResponse": ".types",
    "ListDomainPerformanceReportsResponseDomainsItem": ".types",
    "ListDomainPerformanceReportsResponseLinksItem": ".types",
    "ListDomainPerformanceReportsResponseLinksItemMethod": ".types",
    "ListEcommerceProductActivityReportsRequestSortField": ".types",
    "ListEcommerceProductActivityReportsResponse": ".types",
    "ListEcommerceProductActivityReportsResponseLinksItem": ".types",
    "ListEcommerceProductActivityReportsResponseLinksItemMethod": ".types",
    "ListEcommerceProductActivityReportsResponseProductsItem": ".types",
    "ListEepurlReportsResponse": ".types",
    "ListEepurlReportsResponseClicks": ".types",
    "ListEepurlReportsResponseClicksLocationsItem": ".types",
    "ListEepurlReportsResponseLinksItem": ".types",
    "ListEepurlReportsResponseLinksItemMethod": ".types",
    "ListEepurlReportsResponseReferrersItem": ".types",
    "ListEepurlReportsResponseTwitter": ".types",
    "ListEepurlReportsResponseTwitterStatusesItem": ".types",
    "ListEmailActivityReportsResponse": ".types",
    "ListEmailActivityReportsResponseLinksItem": ".types",
    "ListEmailActivityReportsResponseLinksItemMethod": ".types",
    "ListLocationsReportsResponse": ".types",
    "ListLocationsReportsResponseLinksItem": ".types",
    "ListLocationsReportsResponseLinksItemMethod": ".types",
    "ListLocationsReportsResponseLocationsItem": ".types",
    "ListOpenDetailsReportsRequestSortDir": ".types",
    "ListOpenDetailsReportsRequestSortField": ".types",
    "ListOpenDetailsReportsResponse": ".types",
    "ListOpenDetailsReportsResponseLinksItem": ".types",
    "ListOpenDetailsReportsResponseLinksItemMethod": ".types",
    "ListReportsRequestType": ".types",
    "ListReportsResponse": ".types",
    "ListReportsResponseLinksItem": ".types",
    "ListReportsResponseLinksItemMethod": ".types",
    "ListSentToReportsResponse": ".types",
    "ListSentToReportsResponseLinksItem": ".types",
    "ListSentToReportsResponseLinksItemMethod": ".types",
    "ListSubReportsReportsResponse": ".types",
    "ListSubReportsReportsResponseLinksItem": ".types",
    "ListSubReportsReportsResponseLinksItemMethod": ".types",
    "ListUnsubscribedReportsResponse": ".types",
    "ListUnsubscribedReportsResponseLinksItem": ".types",
    "ListUnsubscribedReportsResponseLinksItemMethod": ".types",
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
    "ListAbuseReportsReportsResponse",
    "ListAbuseReportsReportsResponseLinksItem",
    "ListAbuseReportsReportsResponseLinksItemMethod",
    "ListAdviceReportsResponse",
    "ListAdviceReportsResponseAdviceItem",
    "ListAdviceReportsResponseAdviceItemLinksItem",
    "ListAdviceReportsResponseAdviceItemLinksItemMethod",
    "ListAdviceReportsResponseAdviceItemType",
    "ListAdviceReportsResponseLinksItem",
    "ListAdviceReportsResponseLinksItemMethod",
    "ListClickDetailMembersReportsResponse",
    "ListClickDetailMembersReportsResponseLinksItem",
    "ListClickDetailMembersReportsResponseLinksItemMethod",
    "ListClickDetailsReportsRequestSortDir",
    "ListClickDetailsReportsRequestSortField",
    "ListClickDetailsReportsResponse",
    "ListClickDetailsReportsResponseLinksItem",
    "ListClickDetailsReportsResponseLinksItemMethod",
    "ListDomainPerformanceReportsResponse",
    "ListDomainPerformanceReportsResponseDomainsItem",
    "ListDomainPerformanceReportsResponseLinksItem",
    "ListDomainPerformanceReportsResponseLinksItemMethod",
    "ListEcommerceProductActivityReportsRequestSortField",
    "ListEcommerceProductActivityReportsResponse",
    "ListEcommerceProductActivityReportsResponseLinksItem",
    "ListEcommerceProductActivityReportsResponseLinksItemMethod",
    "ListEcommerceProductActivityReportsResponseProductsItem",
    "ListEepurlReportsResponse",
    "ListEepurlReportsResponseClicks",
    "ListEepurlReportsResponseClicksLocationsItem",
    "ListEepurlReportsResponseLinksItem",
    "ListEepurlReportsResponseLinksItemMethod",
    "ListEepurlReportsResponseReferrersItem",
    "ListEepurlReportsResponseTwitter",
    "ListEepurlReportsResponseTwitterStatusesItem",
    "ListEmailActivityReportsResponse",
    "ListEmailActivityReportsResponseLinksItem",
    "ListEmailActivityReportsResponseLinksItemMethod",
    "ListLocationsReportsResponse",
    "ListLocationsReportsResponseLinksItem",
    "ListLocationsReportsResponseLinksItemMethod",
    "ListLocationsReportsResponseLocationsItem",
    "ListOpenDetailsReportsRequestSortDir",
    "ListOpenDetailsReportsRequestSortField",
    "ListOpenDetailsReportsResponse",
    "ListOpenDetailsReportsResponseLinksItem",
    "ListOpenDetailsReportsResponseLinksItemMethod",
    "ListReportsRequestType",
    "ListReportsResponse",
    "ListReportsResponseLinksItem",
    "ListReportsResponseLinksItemMethod",
    "ListSentToReportsResponse",
    "ListSentToReportsResponseLinksItem",
    "ListSentToReportsResponseLinksItemMethod",
    "ListSubReportsReportsResponse",
    "ListSubReportsReportsResponseLinksItem",
    "ListSubReportsReportsResponseLinksItemMethod",
    "ListUnsubscribedReportsResponse",
    "ListUnsubscribedReportsResponseLinksItem",
    "ListUnsubscribedReportsResponseLinksItemMethod",
]
