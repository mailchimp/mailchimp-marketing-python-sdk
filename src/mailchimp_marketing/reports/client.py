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

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.pagination import AsyncPager, SyncPager
from ..core.request_options import RequestOptions
from ..types.abuse_complaint import AbuseComplaint
from ..types.campaign_report import CampaignReport
from ..types.click_detail_member import ClickDetailMember
from ..types.click_detail_report import ClickDetailReport
from ..types.email_activity import EmailActivity
from ..types.open_activity import OpenActivity
from ..types.sent_to import SentTo
from ..types.unsubscribes import Unsubscribes
from .raw_client import AsyncRawReportsClient, RawReportsClient
from .types.list_abuse_reports_reports_response import ListAbuseReportsReportsResponse
from .types.list_advice_reports_response import ListAdviceReportsResponse
from .types.list_click_detail_members_reports_response import ListClickDetailMembersReportsResponse
from .types.list_click_details_reports_request_sort_dir import ListClickDetailsReportsRequestSortDir
from .types.list_click_details_reports_request_sort_field import ListClickDetailsReportsRequestSortField
from .types.list_click_details_reports_response import ListClickDetailsReportsResponse
from .types.list_domain_performance_reports_response import ListDomainPerformanceReportsResponse
from .types.list_ecommerce_product_activity_reports_request_sort_field import (
    ListEcommerceProductActivityReportsRequestSortField,
)
from .types.list_ecommerce_product_activity_reports_response import ListEcommerceProductActivityReportsResponse
from .types.list_ecommerce_product_activity_reports_response_products_item import (
    ListEcommerceProductActivityReportsResponseProductsItem,
)
from .types.list_eepurl_reports_response import ListEepurlReportsResponse
from .types.list_email_activity_reports_response import ListEmailActivityReportsResponse
from .types.list_locations_reports_response import ListLocationsReportsResponse
from .types.list_locations_reports_response_locations_item import ListLocationsReportsResponseLocationsItem
from .types.list_open_details_reports_request_sort_dir import ListOpenDetailsReportsRequestSortDir
from .types.list_open_details_reports_request_sort_field import ListOpenDetailsReportsRequestSortField
from .types.list_open_details_reports_response import ListOpenDetailsReportsResponse
from .types.list_reports_request_type import ListReportsRequestType
from .types.list_reports_response import ListReportsResponse
from .types.list_sent_to_reports_response import ListSentToReportsResponse
from .types.list_sub_reports_reports_response import ListSubReportsReportsResponse
from .types.list_unsubscribed_reports_response import ListUnsubscribedReportsResponse


class ReportsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawReportsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawReportsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawReportsClient
        """
        return self._raw_client

    def list(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        type: typing.Optional[ListReportsRequestType] = None,
        before_send_time: typing.Optional[dt.datetime] = None,
        since_send_time: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[CampaignReport, ListReportsResponse]:
        """
        Get campaign reports.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        type : typing.Optional[ListReportsRequestType]
            The campaign type.

        before_send_time : typing.Optional[dt.datetime]
            Restrict the response to campaigns sent before the set time. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        since_send_time : typing.Optional[dt.datetime]
            Restrict the response to campaigns sent after the set time. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[CampaignReport, ListReportsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.reports.list()
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list(
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            type=type,
            before_send_time=before_send_time,
            since_send_time=since_send_time,
            request_options=request_options,
        )

    def get(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CampaignReport:
        """
        Get report details for a specific sent campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignReport


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.reports.get(
            campaign_id="campaign_id",
        )
        """
        _response = self._raw_client.get(
            campaign_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def list_abuse_reports(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListAbuseReportsReportsResponse:
        """
        Get a list of abuse complaints for a specific campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAbuseReportsReportsResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.reports.list_abuse_reports(
            campaign_id="campaign_id",
        )
        """
        _response = self._raw_client.list_abuse_reports(
            campaign_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def get_abuse_report(
        self,
        campaign_id: str,
        report_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AbuseComplaint:
        """
        Get information about a specific abuse report for a campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        report_id : str
            The id for the abuse report.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AbuseComplaint


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.reports.get_abuse_report(
            campaign_id="campaign_id",
            report_id="report_id",
        )
        """
        _response = self._raw_client.get_abuse_report(
            campaign_id, report_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def list_advice(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListAdviceReportsResponse:
        """
        Get feedback based on a campaign's statistics. Advice feedback is based on campaign stats like opens, clicks, unsubscribes, bounces, and more.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAdviceReportsResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.reports.list_advice(
            campaign_id="campaign_id",
        )
        """
        _response = self._raw_client.list_advice(
            campaign_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def list_click_details(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        sort_field: typing.Optional[ListClickDetailsReportsRequestSortField] = None,
        sort_dir: typing.Optional[ListClickDetailsReportsRequestSortDir] = None,
        filter_bots: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[ClickDetailReport, ListClickDetailsReportsResponse]:
        """
        Get information about clicks on specific links in your Mailchimp campaigns.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        sort_field : typing.Optional[ListClickDetailsReportsRequestSortField]
            Returns click reports sorted by the specified field.

        sort_dir : typing.Optional[ListClickDetailsReportsRequestSortDir]
            Determines the order direction for sorted results.

        filter_bots : typing.Optional[bool]
            When true, exclude automated bot clicks so the returned click counts reflect human clicks only, matching the in-app Recipient Activity view. Filtering changes a link's counts, but never removes a link from the response. Defaults to false (all clicks).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[ClickDetailReport, ListClickDetailsReportsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.reports.list_click_details(
            campaign_id="campaign_id",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_click_details(
            campaign_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            sort_field=sort_field,
            sort_dir=sort_dir,
            filter_bots=filter_bots,
            request_options=request_options,
        )

    def get_click_detail(
        self,
        campaign_id: str,
        link_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter_bots: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ClickDetailReport:
        """
        Get click details for a specific link in a campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        link_id : str
            The id for the link.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        filter_bots : typing.Optional[bool]
            When true, exclude automated bot clicks so the returned click counts reflect human clicks only, matching the in-app Recipient Activity view. Filtering changes a link's counts, but never removes a link from the response. Defaults to false (all clicks).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClickDetailReport


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.reports.get_click_detail(
            campaign_id="campaign_id",
            link_id="link_id",
        )
        """
        _response = self._raw_client.get_click_detail(
            campaign_id,
            link_id,
            fields=fields,
            exclude_fields=exclude_fields,
            filter_bots=filter_bots,
            request_options=request_options,
        )
        return _response.data

    def list_click_detail_members(
        self,
        campaign_id: str,
        link_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[ClickDetailMember, ListClickDetailMembersReportsResponse]:
        """
        Get information about list members who clicked on a specific link in a campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        link_id : str
            The id for the link.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[ClickDetailMember, ListClickDetailMembersReportsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.reports.list_click_detail_members(
            campaign_id="campaign_id",
            link_id="link_id",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_click_detail_members(
            campaign_id,
            link_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )

    def get_click_detail_member(
        self,
        campaign_id: str,
        link_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ClickDetailMember:
        """
        Get information about a specific subscriber who clicked a link in a specific campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        link_id : str
            The id for the link.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClickDetailMember


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.reports.get_click_detail_member(
            campaign_id="campaign_id",
            link_id="link_id",
            subscriber_hash="subscriber_hash",
        )
        """
        _response = self._raw_client.get_click_detail_member(
            campaign_id,
            link_id,
            subscriber_hash,
            fields=fields,
            exclude_fields=exclude_fields,
            request_options=request_options,
        )
        return _response.data

    def list_domain_performance(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListDomainPerformanceReportsResponse:
        """
        Get statistics for the top-performing email domains in a campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListDomainPerformanceReportsResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.reports.list_domain_performance(
            campaign_id="campaign_id",
        )
        """
        _response = self._raw_client.list_domain_performance(
            campaign_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def list_ecommerce_product_activity(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        sort_field: typing.Optional[ListEcommerceProductActivityReportsRequestSortField] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[
        ListEcommerceProductActivityReportsResponseProductsItem, ListEcommerceProductActivityReportsResponse
    ]:
        """
        Get breakdown of product activity for a campaign

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        sort_field : typing.Optional[ListEcommerceProductActivityReportsRequestSortField]
            Returns files sorted by the specified field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[ListEcommerceProductActivityReportsResponseProductsItem, ListEcommerceProductActivityReportsResponse]
            Ecommerce Product Activity Instance

        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.reports.list_ecommerce_product_activity(
            campaign_id="campaign_id",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_ecommerce_product_activity(
            campaign_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            sort_field=sort_field,
            request_options=request_options,
        )

    def list_eepurl(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListEepurlReportsResponse:
        """
        Get a summary of social activity for the campaign, tracked by EepURL.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListEepurlReportsResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.reports.list_eepurl(
            campaign_id="campaign_id",
        )
        """
        _response = self._raw_client.list_eepurl(
            campaign_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def list_email_activity(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        since: typing.Optional[str] = None,
        filter_bots: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[EmailActivity, ListEmailActivityReportsResponse]:
        """
        Get a list of member's subscriber activity in a specific campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        since : typing.Optional[str]
            Restrict results to email activity events that occur after a specific time. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        filter_bots : typing.Optional[bool]
            When true, exclude automated bot and Apple Mail Privacy Protection (MPP) proxy activity so the returned activity reflects human-only opens and clicks, matching the in-app Recipient Activity view. Filtering removes events from a member's activity, but never removes the member from the response. Defaults to false (all activity).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[EmailActivity, ListEmailActivityReportsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.reports.list_email_activity(
            campaign_id="campaign_id",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_email_activity(
            campaign_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            since=since,
            filter_bots=filter_bots,
            request_options=request_options,
        )

    def get_email_activity(
        self,
        campaign_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        since: typing.Optional[str] = None,
        filter_bots: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmailActivity:
        """
        Get a specific list member's activity in a campaign including opens, clicks, and bounces.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        since : typing.Optional[str]
            Restrict results to email activity events that occur after a specific time. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        filter_bots : typing.Optional[bool]
            When true, exclude automated bot and Apple Mail Privacy Protection (MPP) proxy activity so the returned activity reflects human-only opens and clicks, matching the in-app Recipient Activity view. Filtering removes events from a member's activity, but never removes the member from the response. Defaults to false (all activity).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmailActivity


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.reports.get_email_activity(
            campaign_id="campaign_id",
            subscriber_hash="subscriber_hash",
        )
        """
        _response = self._raw_client.get_email_activity(
            campaign_id,
            subscriber_hash,
            fields=fields,
            exclude_fields=exclude_fields,
            since=since,
            filter_bots=filter_bots,
            request_options=request_options,
        )
        return _response.data

    def list_locations(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[ListLocationsReportsResponseLocationsItem, ListLocationsReportsResponse]:
        """
        Get top open locations for a specific campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[ListLocationsReportsResponseLocationsItem, ListLocationsReportsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.reports.list_locations(
            campaign_id="campaign_id",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_locations(
            campaign_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )

    def list_open_details(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        since: typing.Optional[str] = None,
        sort_field: typing.Optional[ListOpenDetailsReportsRequestSortField] = None,
        sort_dir: typing.Optional[ListOpenDetailsReportsRequestSortDir] = None,
        filter_bots: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[OpenActivity, ListOpenDetailsReportsResponse]:
        """
        Get detailed information about any campaign emails that were opened by a list member.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        since : typing.Optional[str]
            Restrict results to campaign open events that occur after a specific time. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        sort_field : typing.Optional[ListOpenDetailsReportsRequestSortField]
            Returns open reports sorted by the specified field.

        sort_dir : typing.Optional[ListOpenDetailsReportsRequestSortDir]
            Determines the order direction for sorted results.

        filter_bots : typing.Optional[bool]
            When true, exclude automated (proxy/bot) opens so the returned open counts reflect human opens only, matching the in-app Recipient Activity view. A member whose opens are all automated is excluded from the human-only view. Defaults to false (all opens).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[OpenActivity, ListOpenDetailsReportsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.reports.list_open_details(
            campaign_id="campaign_id",
            since="2016-04-12 12:00:00",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_open_details(
            campaign_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            since=since,
            sort_field=sort_field,
            sort_dir=sort_dir,
            filter_bots=filter_bots,
            request_options=request_options,
        )

    def get_open_detail(
        self,
        campaign_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter_bots: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OpenActivity:
        """
        Get information about a specific subscriber who opened a campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        filter_bots : typing.Optional[bool]
            When true, exclude automated (proxy/bot) opens so the returned open counts reflect human opens only, matching the in-app Recipient Activity view. A member whose opens are all automated is excluded from the human-only view. Defaults to false (all opens).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OpenActivity


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.reports.get_open_detail(
            campaign_id="campaign_id",
            subscriber_hash="subscriber_hash",
        )
        """
        _response = self._raw_client.get_open_detail(
            campaign_id,
            subscriber_hash,
            fields=fields,
            exclude_fields=exclude_fields,
            filter_bots=filter_bots,
            request_options=request_options,
        )
        return _response.data

    def list_sent_to(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[SentTo, ListSentToReportsResponse]:
        """
        Get information about campaign recipients.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[SentTo, ListSentToReportsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.reports.list_sent_to(
            campaign_id="campaign_id",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_sent_to(
            campaign_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )

    def get_sent_to(
        self,
        campaign_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SentTo:
        """
        Get information about a specific campaign recipient.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SentTo


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.reports.get_sent_to(
            campaign_id="campaign_id",
            subscriber_hash="subscriber_hash",
        )
        """
        _response = self._raw_client.get_sent_to(
            campaign_id, subscriber_hash, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def list_sub_reports(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListSubReportsReportsResponse:
        """
        Get a list of reports with child campaigns for a specific parent campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListSubReportsReportsResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.reports.list_sub_reports(
            campaign_id="campaign_id",
        )
        """
        _response = self._raw_client.list_sub_reports(
            campaign_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def list_unsubscribed(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[Unsubscribes, ListUnsubscribedReportsResponse]:
        """
        Get information about members who have unsubscribed from a specific campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[Unsubscribes, ListUnsubscribedReportsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.reports.list_unsubscribed(
            campaign_id="campaign_id",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_unsubscribed(
            campaign_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )

    def get_unsubscribed(
        self,
        campaign_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Unsubscribes:
        """
        Get information about a specific list member who unsubscribed from a campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Unsubscribes


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.reports.get_unsubscribed(
            campaign_id="campaign_id",
            subscriber_hash="subscriber_hash",
        )
        """
        _response = self._raw_client.get_unsubscribed(
            campaign_id, subscriber_hash, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data


class AsyncReportsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawReportsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawReportsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawReportsClient
        """
        return self._raw_client

    async def list(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        type: typing.Optional[ListReportsRequestType] = None,
        before_send_time: typing.Optional[dt.datetime] = None,
        since_send_time: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[CampaignReport, ListReportsResponse]:
        """
        Get campaign reports.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        type : typing.Optional[ListReportsRequestType]
            The campaign type.

        before_send_time : typing.Optional[dt.datetime]
            Restrict the response to campaigns sent before the set time. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        since_send_time : typing.Optional[dt.datetime]
            Restrict the response to campaigns sent after the set time. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[CampaignReport, ListReportsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.reports.list()
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list(
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            type=type,
            before_send_time=before_send_time,
            since_send_time=since_send_time,
            request_options=request_options,
        )

    async def get(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CampaignReport:
        """
        Get report details for a specific sent campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignReport


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.reports.get(
                campaign_id="campaign_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get(
            campaign_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def list_abuse_reports(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListAbuseReportsReportsResponse:
        """
        Get a list of abuse complaints for a specific campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAbuseReportsReportsResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.reports.list_abuse_reports(
                campaign_id="campaign_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_abuse_reports(
            campaign_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def get_abuse_report(
        self,
        campaign_id: str,
        report_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AbuseComplaint:
        """
        Get information about a specific abuse report for a campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        report_id : str
            The id for the abuse report.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AbuseComplaint


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.reports.get_abuse_report(
                campaign_id="campaign_id",
                report_id="report_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_abuse_report(
            campaign_id, report_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def list_advice(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListAdviceReportsResponse:
        """
        Get feedback based on a campaign's statistics. Advice feedback is based on campaign stats like opens, clicks, unsubscribes, bounces, and more.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAdviceReportsResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.reports.list_advice(
                campaign_id="campaign_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_advice(
            campaign_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def list_click_details(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        sort_field: typing.Optional[ListClickDetailsReportsRequestSortField] = None,
        sort_dir: typing.Optional[ListClickDetailsReportsRequestSortDir] = None,
        filter_bots: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[ClickDetailReport, ListClickDetailsReportsResponse]:
        """
        Get information about clicks on specific links in your Mailchimp campaigns.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        sort_field : typing.Optional[ListClickDetailsReportsRequestSortField]
            Returns click reports sorted by the specified field.

        sort_dir : typing.Optional[ListClickDetailsReportsRequestSortDir]
            Determines the order direction for sorted results.

        filter_bots : typing.Optional[bool]
            When true, exclude automated bot clicks so the returned click counts reflect human clicks only, matching the in-app Recipient Activity view. Filtering changes a link's counts, but never removes a link from the response. Defaults to false (all clicks).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[ClickDetailReport, ListClickDetailsReportsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.reports.list_click_details(
                campaign_id="campaign_id",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_click_details(
            campaign_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            sort_field=sort_field,
            sort_dir=sort_dir,
            filter_bots=filter_bots,
            request_options=request_options,
        )

    async def get_click_detail(
        self,
        campaign_id: str,
        link_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter_bots: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ClickDetailReport:
        """
        Get click details for a specific link in a campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        link_id : str
            The id for the link.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        filter_bots : typing.Optional[bool]
            When true, exclude automated bot clicks so the returned click counts reflect human clicks only, matching the in-app Recipient Activity view. Filtering changes a link's counts, but never removes a link from the response. Defaults to false (all clicks).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClickDetailReport


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.reports.get_click_detail(
                campaign_id="campaign_id",
                link_id="link_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_click_detail(
            campaign_id,
            link_id,
            fields=fields,
            exclude_fields=exclude_fields,
            filter_bots=filter_bots,
            request_options=request_options,
        )
        return _response.data

    async def list_click_detail_members(
        self,
        campaign_id: str,
        link_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[ClickDetailMember, ListClickDetailMembersReportsResponse]:
        """
        Get information about list members who clicked on a specific link in a campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        link_id : str
            The id for the link.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[ClickDetailMember, ListClickDetailMembersReportsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.reports.list_click_detail_members(
                campaign_id="campaign_id",
                link_id="link_id",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_click_detail_members(
            campaign_id,
            link_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )

    async def get_click_detail_member(
        self,
        campaign_id: str,
        link_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ClickDetailMember:
        """
        Get information about a specific subscriber who clicked a link in a specific campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        link_id : str
            The id for the link.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClickDetailMember


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.reports.get_click_detail_member(
                campaign_id="campaign_id",
                link_id="link_id",
                subscriber_hash="subscriber_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_click_detail_member(
            campaign_id,
            link_id,
            subscriber_hash,
            fields=fields,
            exclude_fields=exclude_fields,
            request_options=request_options,
        )
        return _response.data

    async def list_domain_performance(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListDomainPerformanceReportsResponse:
        """
        Get statistics for the top-performing email domains in a campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListDomainPerformanceReportsResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.reports.list_domain_performance(
                campaign_id="campaign_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_domain_performance(
            campaign_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def list_ecommerce_product_activity(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        sort_field: typing.Optional[ListEcommerceProductActivityReportsRequestSortField] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[
        ListEcommerceProductActivityReportsResponseProductsItem, ListEcommerceProductActivityReportsResponse
    ]:
        """
        Get breakdown of product activity for a campaign

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        sort_field : typing.Optional[ListEcommerceProductActivityReportsRequestSortField]
            Returns files sorted by the specified field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[ListEcommerceProductActivityReportsResponseProductsItem, ListEcommerceProductActivityReportsResponse]
            Ecommerce Product Activity Instance

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.reports.list_ecommerce_product_activity(
                campaign_id="campaign_id",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_ecommerce_product_activity(
            campaign_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            sort_field=sort_field,
            request_options=request_options,
        )

    async def list_eepurl(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListEepurlReportsResponse:
        """
        Get a summary of social activity for the campaign, tracked by EepURL.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListEepurlReportsResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.reports.list_eepurl(
                campaign_id="campaign_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_eepurl(
            campaign_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def list_email_activity(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        since: typing.Optional[str] = None,
        filter_bots: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[EmailActivity, ListEmailActivityReportsResponse]:
        """
        Get a list of member's subscriber activity in a specific campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        since : typing.Optional[str]
            Restrict results to email activity events that occur after a specific time. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        filter_bots : typing.Optional[bool]
            When true, exclude automated bot and Apple Mail Privacy Protection (MPP) proxy activity so the returned activity reflects human-only opens and clicks, matching the in-app Recipient Activity view. Filtering removes events from a member's activity, but never removes the member from the response. Defaults to false (all activity).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[EmailActivity, ListEmailActivityReportsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.reports.list_email_activity(
                campaign_id="campaign_id",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_email_activity(
            campaign_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            since=since,
            filter_bots=filter_bots,
            request_options=request_options,
        )

    async def get_email_activity(
        self,
        campaign_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        since: typing.Optional[str] = None,
        filter_bots: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmailActivity:
        """
        Get a specific list member's activity in a campaign including opens, clicks, and bounces.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        since : typing.Optional[str]
            Restrict results to email activity events that occur after a specific time. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        filter_bots : typing.Optional[bool]
            When true, exclude automated bot and Apple Mail Privacy Protection (MPP) proxy activity so the returned activity reflects human-only opens and clicks, matching the in-app Recipient Activity view. Filtering removes events from a member's activity, but never removes the member from the response. Defaults to false (all activity).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmailActivity


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.reports.get_email_activity(
                campaign_id="campaign_id",
                subscriber_hash="subscriber_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_email_activity(
            campaign_id,
            subscriber_hash,
            fields=fields,
            exclude_fields=exclude_fields,
            since=since,
            filter_bots=filter_bots,
            request_options=request_options,
        )
        return _response.data

    async def list_locations(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[ListLocationsReportsResponseLocationsItem, ListLocationsReportsResponse]:
        """
        Get top open locations for a specific campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[ListLocationsReportsResponseLocationsItem, ListLocationsReportsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.reports.list_locations(
                campaign_id="campaign_id",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_locations(
            campaign_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )

    async def list_open_details(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        since: typing.Optional[str] = None,
        sort_field: typing.Optional[ListOpenDetailsReportsRequestSortField] = None,
        sort_dir: typing.Optional[ListOpenDetailsReportsRequestSortDir] = None,
        filter_bots: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[OpenActivity, ListOpenDetailsReportsResponse]:
        """
        Get detailed information about any campaign emails that were opened by a list member.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        since : typing.Optional[str]
            Restrict results to campaign open events that occur after a specific time. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        sort_field : typing.Optional[ListOpenDetailsReportsRequestSortField]
            Returns open reports sorted by the specified field.

        sort_dir : typing.Optional[ListOpenDetailsReportsRequestSortDir]
            Determines the order direction for sorted results.

        filter_bots : typing.Optional[bool]
            When true, exclude automated (proxy/bot) opens so the returned open counts reflect human opens only, matching the in-app Recipient Activity view. A member whose opens are all automated is excluded from the human-only view. Defaults to false (all opens).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[OpenActivity, ListOpenDetailsReportsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.reports.list_open_details(
                campaign_id="campaign_id",
                since="2016-04-12 12:00:00",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_open_details(
            campaign_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            since=since,
            sort_field=sort_field,
            sort_dir=sort_dir,
            filter_bots=filter_bots,
            request_options=request_options,
        )

    async def get_open_detail(
        self,
        campaign_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter_bots: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OpenActivity:
        """
        Get information about a specific subscriber who opened a campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        filter_bots : typing.Optional[bool]
            When true, exclude automated (proxy/bot) opens so the returned open counts reflect human opens only, matching the in-app Recipient Activity view. A member whose opens are all automated is excluded from the human-only view. Defaults to false (all opens).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OpenActivity


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.reports.get_open_detail(
                campaign_id="campaign_id",
                subscriber_hash="subscriber_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_open_detail(
            campaign_id,
            subscriber_hash,
            fields=fields,
            exclude_fields=exclude_fields,
            filter_bots=filter_bots,
            request_options=request_options,
        )
        return _response.data

    async def list_sent_to(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[SentTo, ListSentToReportsResponse]:
        """
        Get information about campaign recipients.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[SentTo, ListSentToReportsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.reports.list_sent_to(
                campaign_id="campaign_id",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_sent_to(
            campaign_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )

    async def get_sent_to(
        self,
        campaign_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SentTo:
        """
        Get information about a specific campaign recipient.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SentTo


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.reports.get_sent_to(
                campaign_id="campaign_id",
                subscriber_hash="subscriber_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_sent_to(
            campaign_id, subscriber_hash, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def list_sub_reports(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListSubReportsReportsResponse:
        """
        Get a list of reports with child campaigns for a specific parent campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListSubReportsReportsResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.reports.list_sub_reports(
                campaign_id="campaign_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_sub_reports(
            campaign_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def list_unsubscribed(
        self,
        campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[Unsubscribes, ListUnsubscribedReportsResponse]:
        """
        Get information about members who have unsubscribed from a specific campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[Unsubscribes, ListUnsubscribedReportsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.reports.list_unsubscribed(
                campaign_id="campaign_id",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_unsubscribed(
            campaign_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )

    async def get_unsubscribed(
        self,
        campaign_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Unsubscribes:
        """
        Get information about a specific list member who unsubscribed from a campaign.

        Parameters
        ----------
        campaign_id : str
            The unique id for the campaign.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Unsubscribes


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.reports.get_unsubscribed(
                campaign_id="campaign_id",
                subscriber_hash="subscriber_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_unsubscribed(
            campaign_id, subscriber_hash, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data
