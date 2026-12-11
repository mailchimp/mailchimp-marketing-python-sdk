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
    from .list_abuse_reports_reports_response import ListAbuseReportsReportsResponse
    from .list_abuse_reports_reports_response_links_item import ListAbuseReportsReportsResponseLinksItem
    from .list_abuse_reports_reports_response_links_item_method import ListAbuseReportsReportsResponseLinksItemMethod
    from .list_advice_reports_response import ListAdviceReportsResponse
    from .list_advice_reports_response_advice_item import ListAdviceReportsResponseAdviceItem
    from .list_advice_reports_response_advice_item_links_item import ListAdviceReportsResponseAdviceItemLinksItem
    from .list_advice_reports_response_advice_item_links_item_method import (
        ListAdviceReportsResponseAdviceItemLinksItemMethod,
    )
    from .list_advice_reports_response_advice_item_type import ListAdviceReportsResponseAdviceItemType
    from .list_advice_reports_response_links_item import ListAdviceReportsResponseLinksItem
    from .list_advice_reports_response_links_item_method import ListAdviceReportsResponseLinksItemMethod
    from .list_click_detail_members_reports_response import ListClickDetailMembersReportsResponse
    from .list_click_detail_members_reports_response_links_item import ListClickDetailMembersReportsResponseLinksItem
    from .list_click_detail_members_reports_response_links_item_method import (
        ListClickDetailMembersReportsResponseLinksItemMethod,
    )
    from .list_click_details_reports_request_sort_dir import ListClickDetailsReportsRequestSortDir
    from .list_click_details_reports_request_sort_field import ListClickDetailsReportsRequestSortField
    from .list_click_details_reports_response import ListClickDetailsReportsResponse
    from .list_click_details_reports_response_links_item import ListClickDetailsReportsResponseLinksItem
    from .list_click_details_reports_response_links_item_method import ListClickDetailsReportsResponseLinksItemMethod
    from .list_domain_performance_reports_response import ListDomainPerformanceReportsResponse
    from .list_domain_performance_reports_response_domains_item import ListDomainPerformanceReportsResponseDomainsItem
    from .list_domain_performance_reports_response_links_item import ListDomainPerformanceReportsResponseLinksItem
    from .list_domain_performance_reports_response_links_item_method import (
        ListDomainPerformanceReportsResponseLinksItemMethod,
    )
    from .list_ecommerce_product_activity_reports_request_sort_field import (
        ListEcommerceProductActivityReportsRequestSortField,
    )
    from .list_ecommerce_product_activity_reports_response import ListEcommerceProductActivityReportsResponse
    from .list_ecommerce_product_activity_reports_response_links_item import (
        ListEcommerceProductActivityReportsResponseLinksItem,
    )
    from .list_ecommerce_product_activity_reports_response_links_item_method import (
        ListEcommerceProductActivityReportsResponseLinksItemMethod,
    )
    from .list_ecommerce_product_activity_reports_response_products_item import (
        ListEcommerceProductActivityReportsResponseProductsItem,
    )
    from .list_eepurl_reports_response import ListEepurlReportsResponse
    from .list_eepurl_reports_response_clicks import ListEepurlReportsResponseClicks
    from .list_eepurl_reports_response_clicks_locations_item import ListEepurlReportsResponseClicksLocationsItem
    from .list_eepurl_reports_response_links_item import ListEepurlReportsResponseLinksItem
    from .list_eepurl_reports_response_links_item_method import ListEepurlReportsResponseLinksItemMethod
    from .list_eepurl_reports_response_referrers_item import ListEepurlReportsResponseReferrersItem
    from .list_eepurl_reports_response_twitter import ListEepurlReportsResponseTwitter
    from .list_eepurl_reports_response_twitter_statuses_item import ListEepurlReportsResponseTwitterStatusesItem
    from .list_email_activity_reports_response import ListEmailActivityReportsResponse
    from .list_email_activity_reports_response_links_item import ListEmailActivityReportsResponseLinksItem
    from .list_email_activity_reports_response_links_item_method import ListEmailActivityReportsResponseLinksItemMethod
    from .list_locations_reports_response import ListLocationsReportsResponse
    from .list_locations_reports_response_links_item import ListLocationsReportsResponseLinksItem
    from .list_locations_reports_response_links_item_method import ListLocationsReportsResponseLinksItemMethod
    from .list_locations_reports_response_locations_item import ListLocationsReportsResponseLocationsItem
    from .list_open_details_reports_request_sort_dir import ListOpenDetailsReportsRequestSortDir
    from .list_open_details_reports_request_sort_field import ListOpenDetailsReportsRequestSortField
    from .list_open_details_reports_response import ListOpenDetailsReportsResponse
    from .list_open_details_reports_response_links_item import ListOpenDetailsReportsResponseLinksItem
    from .list_open_details_reports_response_links_item_method import ListOpenDetailsReportsResponseLinksItemMethod
    from .list_reports_request_type import ListReportsRequestType
    from .list_reports_response import ListReportsResponse
    from .list_reports_response_links_item import ListReportsResponseLinksItem
    from .list_reports_response_links_item_method import ListReportsResponseLinksItemMethod
    from .list_sent_to_reports_response import ListSentToReportsResponse
    from .list_sent_to_reports_response_links_item import ListSentToReportsResponseLinksItem
    from .list_sent_to_reports_response_links_item_method import ListSentToReportsResponseLinksItemMethod
    from .list_sub_reports_reports_response import ListSubReportsReportsResponse
    from .list_sub_reports_reports_response_links_item import ListSubReportsReportsResponseLinksItem
    from .list_sub_reports_reports_response_links_item_method import ListSubReportsReportsResponseLinksItemMethod
    from .list_unsubscribed_reports_response import ListUnsubscribedReportsResponse
    from .list_unsubscribed_reports_response_links_item import ListUnsubscribedReportsResponseLinksItem
    from .list_unsubscribed_reports_response_links_item_method import ListUnsubscribedReportsResponseLinksItemMethod
_dynamic_imports: typing.Dict[str, str] = {
    "ListAbuseReportsReportsResponse": ".list_abuse_reports_reports_response",
    "ListAbuseReportsReportsResponseLinksItem": ".list_abuse_reports_reports_response_links_item",
    "ListAbuseReportsReportsResponseLinksItemMethod": ".list_abuse_reports_reports_response_links_item_method",
    "ListAdviceReportsResponse": ".list_advice_reports_response",
    "ListAdviceReportsResponseAdviceItem": ".list_advice_reports_response_advice_item",
    "ListAdviceReportsResponseAdviceItemLinksItem": ".list_advice_reports_response_advice_item_links_item",
    "ListAdviceReportsResponseAdviceItemLinksItemMethod": ".list_advice_reports_response_advice_item_links_item_method",
    "ListAdviceReportsResponseAdviceItemType": ".list_advice_reports_response_advice_item_type",
    "ListAdviceReportsResponseLinksItem": ".list_advice_reports_response_links_item",
    "ListAdviceReportsResponseLinksItemMethod": ".list_advice_reports_response_links_item_method",
    "ListClickDetailMembersReportsResponse": ".list_click_detail_members_reports_response",
    "ListClickDetailMembersReportsResponseLinksItem": ".list_click_detail_members_reports_response_links_item",
    "ListClickDetailMembersReportsResponseLinksItemMethod": ".list_click_detail_members_reports_response_links_item_method",
    "ListClickDetailsReportsRequestSortDir": ".list_click_details_reports_request_sort_dir",
    "ListClickDetailsReportsRequestSortField": ".list_click_details_reports_request_sort_field",
    "ListClickDetailsReportsResponse": ".list_click_details_reports_response",
    "ListClickDetailsReportsResponseLinksItem": ".list_click_details_reports_response_links_item",
    "ListClickDetailsReportsResponseLinksItemMethod": ".list_click_details_reports_response_links_item_method",
    "ListDomainPerformanceReportsResponse": ".list_domain_performance_reports_response",
    "ListDomainPerformanceReportsResponseDomainsItem": ".list_domain_performance_reports_response_domains_item",
    "ListDomainPerformanceReportsResponseLinksItem": ".list_domain_performance_reports_response_links_item",
    "ListDomainPerformanceReportsResponseLinksItemMethod": ".list_domain_performance_reports_response_links_item_method",
    "ListEcommerceProductActivityReportsRequestSortField": ".list_ecommerce_product_activity_reports_request_sort_field",
    "ListEcommerceProductActivityReportsResponse": ".list_ecommerce_product_activity_reports_response",
    "ListEcommerceProductActivityReportsResponseLinksItem": ".list_ecommerce_product_activity_reports_response_links_item",
    "ListEcommerceProductActivityReportsResponseLinksItemMethod": ".list_ecommerce_product_activity_reports_response_links_item_method",
    "ListEcommerceProductActivityReportsResponseProductsItem": ".list_ecommerce_product_activity_reports_response_products_item",
    "ListEepurlReportsResponse": ".list_eepurl_reports_response",
    "ListEepurlReportsResponseClicks": ".list_eepurl_reports_response_clicks",
    "ListEepurlReportsResponseClicksLocationsItem": ".list_eepurl_reports_response_clicks_locations_item",
    "ListEepurlReportsResponseLinksItem": ".list_eepurl_reports_response_links_item",
    "ListEepurlReportsResponseLinksItemMethod": ".list_eepurl_reports_response_links_item_method",
    "ListEepurlReportsResponseReferrersItem": ".list_eepurl_reports_response_referrers_item",
    "ListEepurlReportsResponseTwitter": ".list_eepurl_reports_response_twitter",
    "ListEepurlReportsResponseTwitterStatusesItem": ".list_eepurl_reports_response_twitter_statuses_item",
    "ListEmailActivityReportsResponse": ".list_email_activity_reports_response",
    "ListEmailActivityReportsResponseLinksItem": ".list_email_activity_reports_response_links_item",
    "ListEmailActivityReportsResponseLinksItemMethod": ".list_email_activity_reports_response_links_item_method",
    "ListLocationsReportsResponse": ".list_locations_reports_response",
    "ListLocationsReportsResponseLinksItem": ".list_locations_reports_response_links_item",
    "ListLocationsReportsResponseLinksItemMethod": ".list_locations_reports_response_links_item_method",
    "ListLocationsReportsResponseLocationsItem": ".list_locations_reports_response_locations_item",
    "ListOpenDetailsReportsRequestSortDir": ".list_open_details_reports_request_sort_dir",
    "ListOpenDetailsReportsRequestSortField": ".list_open_details_reports_request_sort_field",
    "ListOpenDetailsReportsResponse": ".list_open_details_reports_response",
    "ListOpenDetailsReportsResponseLinksItem": ".list_open_details_reports_response_links_item",
    "ListOpenDetailsReportsResponseLinksItemMethod": ".list_open_details_reports_response_links_item_method",
    "ListReportsRequestType": ".list_reports_request_type",
    "ListReportsResponse": ".list_reports_response",
    "ListReportsResponseLinksItem": ".list_reports_response_links_item",
    "ListReportsResponseLinksItemMethod": ".list_reports_response_links_item_method",
    "ListSentToReportsResponse": ".list_sent_to_reports_response",
    "ListSentToReportsResponseLinksItem": ".list_sent_to_reports_response_links_item",
    "ListSentToReportsResponseLinksItemMethod": ".list_sent_to_reports_response_links_item_method",
    "ListSubReportsReportsResponse": ".list_sub_reports_reports_response",
    "ListSubReportsReportsResponseLinksItem": ".list_sub_reports_reports_response_links_item",
    "ListSubReportsReportsResponseLinksItemMethod": ".list_sub_reports_reports_response_links_item_method",
    "ListUnsubscribedReportsResponse": ".list_unsubscribed_reports_response",
    "ListUnsubscribedReportsResponseLinksItem": ".list_unsubscribed_reports_response_links_item",
    "ListUnsubscribedReportsResponseLinksItemMethod": ".list_unsubscribed_reports_response_links_item_method",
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
