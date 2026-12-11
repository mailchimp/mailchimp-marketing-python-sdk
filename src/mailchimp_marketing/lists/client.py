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
from ..types.add_webhook_events import AddWebhookEvents
from ..types.add_webhook_sources import AddWebhookSources
from ..types.growth_history import GrowthHistory
from ..types.interest import Interest
from ..types.interest_category import InterestCategory
from ..types.list_ import List
from ..types.list_members import ListMembers
from ..types.list_webhooks import ListWebhooks
from ..types.lists_abuse_reports import ListsAbuseReports
from ..types.lists_segments_members import ListsSegmentsMembers
from ..types.member_notes import MemberNotes
from ..types.merge_field import MergeField
from ..types.signup_form import SignupForm
from ..types.subscriber_list import SubscriberList
from ..types.survey_section_request import SurveySectionRequest
from .raw_client import AsyncRawListsClient, RawListsClient
from .types.batch_add_or_remove_members_lists_response import BatchAddOrRemoveMembersListsResponse
from .types.batch_subscribe_or_unsubscribe_lists_request_members_item import (
    BatchSubscribeOrUnsubscribeListsRequestMembersItem,
)
from .types.batch_subscribe_or_unsubscribe_lists_response import BatchSubscribeOrUnsubscribeListsResponse
from .types.create_interest_category_lists_request_type import CreateInterestCategoryListsRequestType
from .types.create_lists_request_campaign_defaults import CreateListsRequestCampaignDefaults
from .types.create_lists_request_contact import CreateListsRequestContact
from .types.create_member_lists_request_location import CreateMemberListsRequestLocation
from .types.create_member_lists_request_marketing_permissions_item import (
    CreateMemberListsRequestMarketingPermissionsItem,
)
from .types.create_member_lists_request_merge_fields_value import CreateMemberListsRequestMergeFieldsValue
from .types.create_member_lists_request_status import CreateMemberListsRequestStatus
from .types.create_member_lists_request_timestamp_opt import CreateMemberListsRequestTimestampOpt
from .types.create_member_lists_request_timestamp_signup import CreateMemberListsRequestTimestampSignup
from .types.create_member_tag_lists_request_tags_item import CreateMemberTagListsRequestTagsItem
from .types.create_merge_field_lists_request_options import CreateMergeFieldListsRequestOptions
from .types.create_merge_field_lists_request_type import CreateMergeFieldListsRequestType
from .types.create_segment_lists_request_options import CreateSegmentListsRequestOptions
from .types.create_signup_form_lists_request_contents_item import CreateSignupFormListsRequestContentsItem
from .types.create_signup_form_lists_request_header import CreateSignupFormListsRequestHeader
from .types.create_signup_form_lists_request_styles_item import CreateSignupFormListsRequestStylesItem
from .types.create_webhook_lists_response import CreateWebhookListsResponse
from .types.list_abuse_reports_lists_response import ListAbuseReportsListsResponse
from .types.list_activity_lists_response import ListActivityListsResponse
from .types.list_activity_lists_response_activity_item import ListActivityListsResponseActivityItem
from .types.list_clients_lists_response import ListClientsListsResponse
from .types.list_growth_history_lists_request_sort_dir import ListGrowthHistoryListsRequestSortDir
from .types.list_growth_history_lists_request_sort_field import ListGrowthHistoryListsRequestSortField
from .types.list_growth_history_lists_response import ListGrowthHistoryListsResponse
from .types.list_interest_categories_lists_request_sort_dir import ListInterestCategoriesListsRequestSortDir
from .types.list_interest_categories_lists_request_sort_field import ListInterestCategoriesListsRequestSortField
from .types.list_interest_categories_lists_response import ListInterestCategoriesListsResponse
from .types.list_interest_category_interests_lists_response import ListInterestCategoryInterestsListsResponse
from .types.list_lists_request_sort_dir import ListListsRequestSortDir
from .types.list_lists_request_sort_field import ListListsRequestSortField
from .types.list_lists_response import ListListsResponse
from .types.list_locations_lists_response import ListLocationsListsResponse
from .types.list_member_activity_feed_lists_request_activity_filters_item import (
    ListMemberActivityFeedListsRequestActivityFiltersItem,
)
from .types.list_member_activity_feed_lists_response import ListMemberActivityFeedListsResponse
from .types.list_member_activity_lists_request_action_item import ListMemberActivityListsRequestActionItem
from .types.list_member_activity_lists_response import ListMemberActivityListsResponse
from .types.list_member_events_lists_response import ListMemberEventsListsResponse
from .types.list_member_events_lists_response_events_item import ListMemberEventsListsResponseEventsItem
from .types.list_member_goals_lists_response import ListMemberGoalsListsResponse
from .types.list_member_notes_lists_request_sort_dir import ListMemberNotesListsRequestSortDir
from .types.list_member_notes_lists_request_sort_field import ListMemberNotesListsRequestSortField
from .types.list_member_notes_lists_response import ListMemberNotesListsResponse
from .types.list_member_tags_lists_response import ListMemberTagsListsResponse
from .types.list_member_tags_lists_response_tags_item import ListMemberTagsListsResponseTagsItem
from .types.list_members_lists_request_interest_match import ListMembersListsRequestInterestMatch
from .types.list_members_lists_request_sort_dir import ListMembersListsRequestSortDir
from .types.list_members_lists_request_sort_field import ListMembersListsRequestSortField
from .types.list_members_lists_request_status import ListMembersListsRequestStatus
from .types.list_members_lists_response import ListMembersListsResponse
from .types.list_merge_fields_lists_response import ListMergeFieldsListsResponse
from .types.list_segment_members_lists_response import ListSegmentMembersListsResponse
from .types.list_segments_lists_request_exclude_type import ListSegmentsListsRequestExcludeType
from .types.list_segments_lists_response import ListSegmentsListsResponse
from .types.list_signup_forms_lists_response import ListSignupFormsListsResponse
from .types.list_tag_search_lists_response import ListTagSearchListsResponse
from .types.list_webhooks_lists_response import ListWebhooksListsResponse
from .types.update_interest_category_lists_request_type import UpdateInterestCategoryListsRequestType
from .types.update_lists_request_campaign_defaults import UpdateListsRequestCampaignDefaults
from .types.update_lists_request_contact import UpdateListsRequestContact
from .types.update_member_lists_request_location import UpdateMemberListsRequestLocation
from .types.update_member_lists_request_marketing_permissions_item import (
    UpdateMemberListsRequestMarketingPermissionsItem,
)
from .types.update_member_lists_request_merge_fields_value import UpdateMemberListsRequestMergeFieldsValue
from .types.update_member_lists_request_status import UpdateMemberListsRequestStatus
from .types.update_member_lists_request_timestamp_opt import UpdateMemberListsRequestTimestampOpt
from .types.update_member_lists_request_timestamp_signup import UpdateMemberListsRequestTimestampSignup
from .types.update_merge_field_lists_request_options import UpdateMergeFieldListsRequestOptions
from .types.update_segment_lists_request_options import UpdateSegmentListsRequestOptions
from .types.upsert_member_lists_request_location import UpsertMemberListsRequestLocation
from .types.upsert_member_lists_request_marketing_permissions_item import (
    UpsertMemberListsRequestMarketingPermissionsItem,
)
from .types.upsert_member_lists_request_merge_fields_value import UpsertMemberListsRequestMergeFieldsValue
from .types.upsert_member_lists_request_status import UpsertMemberListsRequestStatus
from .types.upsert_member_lists_request_status_if_new import UpsertMemberListsRequestStatusIfNew
from .types.upsert_member_lists_request_timestamp_opt import UpsertMemberListsRequestTimestampOpt
from .types.upsert_member_lists_request_timestamp_signup import UpsertMemberListsRequestTimestampSignup

# this is used as the default value for optional parameters
OMIT = typing.cast(typing.Any, ...)


class ListsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawListsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawListsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawListsClient
        """
        return self._raw_client

    def list(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        before_date_created: typing.Optional[str] = None,
        since_date_created: typing.Optional[str] = None,
        before_campaign_last_sent: typing.Optional[str] = None,
        since_campaign_last_sent: typing.Optional[str] = None,
        email: typing.Optional[str] = None,
        sort_field: typing.Optional[ListListsRequestSortField] = None,
        sort_dir: typing.Optional[ListListsRequestSortDir] = None,
        has_ecommerce_store: typing.Optional[bool] = None,
        include_total_contacts: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[SubscriberList, ListListsResponse]:
        """
        Get information about all lists in the account.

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

        before_date_created : typing.Optional[str]
            Restrict response to lists created before the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        since_date_created : typing.Optional[str]
            Restrict results to lists created after the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        before_campaign_last_sent : typing.Optional[str]
            Restrict results to lists created before the last campaign send date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        since_campaign_last_sent : typing.Optional[str]
            Restrict results to lists created after the last campaign send date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        email : typing.Optional[str]
            Restrict results to lists that include a specific subscriber's email address.

        sort_field : typing.Optional[ListListsRequestSortField]
            Returns files sorted by the specified field.

        sort_dir : typing.Optional[ListListsRequestSortDir]
            Determines the order direction for sorted results.

        has_ecommerce_store : typing.Optional[bool]
            Restrict results to lists that contain an active, connected, undeleted ecommerce store.

        include_total_contacts : typing.Optional[bool]
            Deprecated. Return the total_contacts field in the stats response, which contains an approximate count of subscribed, unsubscribed, and transactional contacts. For a complete audience contact count, use the /audiences endpoint instead.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[SubscriberList, ListListsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.lists.list()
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
            before_date_created=before_date_created,
            since_date_created=since_date_created,
            before_campaign_last_sent=before_campaign_last_sent,
            since_campaign_last_sent=since_campaign_last_sent,
            email=email,
            sort_field=sort_field,
            sort_dir=sort_dir,
            has_ecommerce_store=has_ecommerce_store,
            include_total_contacts=include_total_contacts,
            request_options=request_options,
        )

    def create(
        self,
        *,
        campaign_defaults: CreateListsRequestCampaignDefaults,
        contact: CreateListsRequestContact,
        email_type_option: bool,
        name: str,
        permission_reminder: str,
        double_optin: typing.Optional[bool] = OMIT,
        marketing_permissions: typing.Optional[bool] = OMIT,
        notify_on_subscribe: typing.Optional[str] = OMIT,
        notify_on_unsubscribe: typing.Optional[str] = OMIT,
        use_archive_bar: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubscriberList:
        """
        Create a new list in your Mailchimp account.

        Parameters
        ----------
        campaign_defaults : CreateListsRequestCampaignDefaults
            [Default values for campaigns](https://mailchimp.com/help/edit-your-emails-subject-preview-text-from-name-or-from-email-address/) created for this list.

        contact : CreateListsRequestContact
            [Contact information displayed in campaign footers](https://mailchimp.com/help/about-campaign-footers/) to comply with international spam laws.

        email_type_option : bool
            Whether the list supports [multiple formats for emails](https://mailchimp.com/help/audience-settings-and-defaults/). When set to `true`, subscribers can choose whether they want to receive HTML or plain-text emails. When set to `false`, subscribers will receive HTML emails, with a plain-text alternative backup.

        name : str
            The name of the list.

        permission_reminder : str
            The [permission reminder](https://mailchimp.com/help/edit-the-permission-reminder/) for the list.

        double_optin : typing.Optional[bool]
            Whether or not to require the subscriber to confirm subscription via email.

        marketing_permissions : typing.Optional[bool]
            Whether or not the list has marketing permissions (eg. GDPR) enabled.

        notify_on_subscribe : typing.Optional[str]
            The email address to send [subscribe notifications](https://mailchimp.com/help/change-subscribe-and-unsubscribe-notifications/) to.

        notify_on_unsubscribe : typing.Optional[str]
            The email address to send [unsubscribe notifications](https://mailchimp.com/help/change-subscribe-and-unsubscribe-notifications/) to.

        use_archive_bar : typing.Optional[bool]
            Whether campaigns for this list use the [Archive Bar](https://mailchimp.com/help/about-email-campaign-archives-and-pages/) in archives by default.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubscriberList


        Examples
        --------
        from mailchimp_marketing import MailchimpClient
        from mailchimp_marketing.lists import (
            CreateListsRequestCampaignDefaults,
            CreateListsRequestContact,
        )

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.create(
            campaign_defaults=CreateListsRequestCampaignDefaults(
                from_email="from_email",
                from_name="from_name",
                language="language",
                subject="subject",
            ),
            contact=CreateListsRequestContact(
                address1="address1",
                city="city",
                company="company",
                country="country",
            ),
            email_type_option=True,
            name="name",
            permission_reminder="permission_reminder",
        )
        """
        _response = self._raw_client.create(
            campaign_defaults=campaign_defaults,
            contact=contact,
            email_type_option=email_type_option,
            name=name,
            permission_reminder=permission_reminder,
            double_optin=double_optin,
            marketing_permissions=marketing_permissions,
            notify_on_subscribe=notify_on_subscribe,
            notify_on_unsubscribe=notify_on_unsubscribe,
            use_archive_bar=use_archive_bar,
            request_options=request_options,
        )
        return _response.data

    def get(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        include_total_contacts: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubscriberList:
        """
        Get information about a specific list in your Mailchimp account. Results include list members who have signed up but haven't confirmed their subscription yet and unsubscribed or cleaned.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        include_total_contacts : typing.Optional[bool]
            Deprecated. Return the total_contacts field in the stats response, which contains an approximate count of subscribed, unsubscribed, and transactional contacts. For a complete audience contact count, use the /audiences endpoint instead.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubscriberList


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.get(
            list_id="list_id",
        )
        """
        _response = self._raw_client.get(
            list_id,
            fields=fields,
            exclude_fields=exclude_fields,
            include_total_contacts=include_total_contacts,
            request_options=request_options,
        )
        return _response.data

    def batch_subscribe_or_unsubscribe(
        self,
        list_id: str,
        *,
        members: typing.Sequence[BatchSubscribeOrUnsubscribeListsRequestMembersItem],
        skip_merge_validation: typing.Optional[bool] = None,
        skip_duplicate_check: typing.Optional[bool] = None,
        sync_tags: typing.Optional[bool] = OMIT,
        update_existing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchSubscribeOrUnsubscribeListsResponse:
        """
        Batch subscribe or unsubscribe list members.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        members : typing.Sequence[BatchSubscribeOrUnsubscribeListsRequestMembersItem]
            An array of objects, each representing an email address and the subscription status for a specific list. Up to 500 members may be added or updated with each API call.

        skip_merge_validation : typing.Optional[bool]
            If skip_merge_validation is true, member data will be accepted without merge field values, even if the merge field is usually required. This defaults to false.

        skip_duplicate_check : typing.Optional[bool]
            If skip_duplicate_check is true, we will ignore duplicates sent in the request when using the batch sub/unsub on the lists endpoint. The status of the first appearance in the request will be saved. This defaults to false.

        sync_tags : typing.Optional[bool]
            Whether this batch operation will replace all existing tags with tags in request.

        update_existing : typing.Optional[bool]
            Whether this batch operation will change existing members' subscription status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchSubscribeOrUnsubscribeListsResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.batch_subscribe_or_unsubscribe(
            list_id="list_id",
            members=[],
        )
        """
        _response = self._raw_client.batch_subscribe_or_unsubscribe(
            list_id,
            members=members,
            skip_merge_validation=skip_merge_validation,
            skip_duplicate_check=skip_duplicate_check,
            sync_tags=sync_tags,
            update_existing=update_existing,
            request_options=request_options,
        )
        return _response.data

    def delete(self, list_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a list from your Mailchimp account. If you delete a list, you'll lose the list history—including subscriber activity, unsubscribes, complaints, and bounces. You’ll also lose subscribers’ email addresses, unless you exported and backed up your list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.delete(
            list_id="list_id",
        )
        """
        _response = self._raw_client.delete(list_id, request_options=request_options)
        return _response.data

    def update(
        self,
        list_id: str,
        *,
        campaign_defaults: typing.Optional[UpdateListsRequestCampaignDefaults] = OMIT,
        contact: typing.Optional[UpdateListsRequestContact] = OMIT,
        double_optin: typing.Optional[bool] = OMIT,
        email_type_option: typing.Optional[bool] = OMIT,
        marketing_permissions: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        notify_on_subscribe: typing.Optional[str] = OMIT,
        notify_on_unsubscribe: typing.Optional[str] = OMIT,
        permission_reminder: typing.Optional[str] = OMIT,
        use_archive_bar: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubscriberList:
        """
        Update the settings for a specific list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        campaign_defaults : typing.Optional[UpdateListsRequestCampaignDefaults]
            [Default values for campaigns](https://mailchimp.com/help/edit-your-emails-subject-preview-text-from-name-or-from-email-address/) created for this list.

        contact : typing.Optional[UpdateListsRequestContact]
            [Contact information displayed in campaign footers](https://mailchimp.com/help/about-campaign-footers/) to comply with international spam laws.

        double_optin : typing.Optional[bool]
            Whether or not to require the subscriber to confirm subscription via email.

        email_type_option : typing.Optional[bool]
            Whether the list supports [multiple formats for emails](https://mailchimp.com/help/audience-settings-and-defaults/). When set to `true`, subscribers can choose whether they want to receive HTML or plain-text emails. When set to `false`, subscribers will receive HTML emails, with a plain-text alternative backup.

        marketing_permissions : typing.Optional[bool]
            Whether or not the list has marketing permissions (eg. GDPR) enabled.

        name : typing.Optional[str]
            The name of the list.

        notify_on_subscribe : typing.Optional[str]
            The email address to send [subscribe notifications](https://mailchimp.com/help/change-subscribe-and-unsubscribe-notifications/) to.

        notify_on_unsubscribe : typing.Optional[str]
            The email address to send [unsubscribe notifications](https://mailchimp.com/help/change-subscribe-and-unsubscribe-notifications/) to.

        permission_reminder : typing.Optional[str]
            The [permission reminder](https://mailchimp.com/help/edit-the-permission-reminder/) for the list.

        use_archive_bar : typing.Optional[bool]
            Whether campaigns for this list use the [Archive Bar](https://mailchimp.com/help/about-email-campaign-archives-and-pages/) in archives by default.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubscriberList


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.update(
            list_id="list_id",
        )
        """
        _response = self._raw_client.update(
            list_id,
            campaign_defaults=campaign_defaults,
            contact=contact,
            double_optin=double_optin,
            email_type_option=email_type_option,
            marketing_permissions=marketing_permissions,
            name=name,
            notify_on_subscribe=notify_on_subscribe,
            notify_on_unsubscribe=notify_on_unsubscribe,
            permission_reminder=permission_reminder,
            use_archive_bar=use_archive_bar,
            request_options=request_options,
        )
        return _response.data

    def list_abuse_reports(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[ListsAbuseReports, ListAbuseReportsListsResponse]:
        """
        Get all abuse reports for a specific list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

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
        SyncPager[ListsAbuseReports, ListAbuseReportsListsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.lists.list_abuse_reports(
            list_id="list_id",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_abuse_reports(
            list_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )

    def get_abuse_report(
        self,
        list_id: str,
        report_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListsAbuseReports:
        """
        Get details about a specific abuse report.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        report_id : str
            The id for the abuse report.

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
        ListsAbuseReports


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.get_abuse_report(
            list_id="list_id",
            report_id="report_id",
        )
        """
        _response = self._raw_client.get_abuse_report(
            list_id,
            report_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    def list_activity(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[ListActivityListsResponseActivityItem, ListActivityListsResponse]:
        """
        Get up to the previous 180 days of daily detailed aggregated activity stats for a list, not including Automation activity.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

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
        SyncPager[ListActivityListsResponseActivityItem, ListActivityListsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.lists.list_activity(
            list_id="list_id",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_activity(
            list_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )

    def list_clients(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListClientsListsResponse:
        """
        Get a list of the top email clients based on user-agent strings.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListClientsListsResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.list_clients(
            list_id="list_id",
        )
        """
        _response = self._raw_client.list_clients(
            list_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def list_growth_history(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        sort_field: typing.Optional[ListGrowthHistoryListsRequestSortField] = None,
        sort_dir: typing.Optional[ListGrowthHistoryListsRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[GrowthHistory, ListGrowthHistoryListsResponse]:
        """
        Get a month-by-month summary of a specific list's growth activity.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        sort_field : typing.Optional[ListGrowthHistoryListsRequestSortField]
            Returns files sorted by the specified field.

        sort_dir : typing.Optional[ListGrowthHistoryListsRequestSortDir]
            Determines the order direction for sorted results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[GrowthHistory, ListGrowthHistoryListsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.lists.list_growth_history(
            list_id="list_id",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_growth_history(
            list_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            sort_field=sort_field,
            sort_dir=sort_dir,
            request_options=request_options,
        )

    def get_growth_history(
        self,
        list_id: str,
        month: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GrowthHistory:
        """
        Get a summary of a specific list's growth activity for a specific month and year.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        month : str
            A specific month of list growth history.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GrowthHistory


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.get_growth_history(
            list_id="list_id",
            month="month",
        )
        """
        _response = self._raw_client.get_growth_history(
            list_id, month, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def list_interest_categories(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        type: typing.Optional[str] = None,
        sort_field: typing.Optional[ListInterestCategoriesListsRequestSortField] = None,
        sort_dir: typing.Optional[ListInterestCategoriesListsRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[InterestCategory, ListInterestCategoriesListsResponse]:
        """
        Get information about a list's interest categories.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        type : typing.Optional[str]
            Restrict results a type of interest group

        sort_field : typing.Optional[ListInterestCategoriesListsRequestSortField]
            Returns interest categories sorted by the specified field. Defaults to display_order.

        sort_dir : typing.Optional[ListInterestCategoriesListsRequestSortDir]
            Determines the order direction for sorted results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[InterestCategory, ListInterestCategoriesListsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.lists.list_interest_categories(
            list_id="list_id",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_interest_categories(
            list_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            type=type,
            sort_field=sort_field,
            sort_dir=sort_dir,
            request_options=request_options,
        )

    def create_interest_category(
        self,
        list_id: str,
        *,
        title: str,
        type: CreateInterestCategoryListsRequestType,
        display_order: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InterestCategory:
        """
        Create a new interest category.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        title : str
            The text description of this category. This field appears on signup forms and is often phrased as a question.

        type : CreateInterestCategoryListsRequestType
            Determines how this category’s interests appear on signup forms.

        display_order : typing.Optional[int]
            The order that the categories are displayed in the list. Lower numbers display first.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InterestCategory


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.create_interest_category(
            list_id="list_id",
            title="title",
            type="checkboxes",
        )
        """
        _response = self._raw_client.create_interest_category(
            list_id, title=title, type=type, display_order=display_order, request_options=request_options
        )
        return _response.data

    def get_interest_category(
        self,
        list_id: str,
        interest_category_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InterestCategory:
        """
        Get information about a specific interest category.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        interest_category_id : str
            The unique ID for the interest category.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InterestCategory


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.get_interest_category(
            list_id="list_id",
            interest_category_id="interest_category_id",
        )
        """
        _response = self._raw_client.get_interest_category(
            list_id, interest_category_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def delete_interest_category(
        self, list_id: str, interest_category_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a specific interest category.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        interest_category_id : str
            The unique ID for the interest category.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.delete_interest_category(
            list_id="list_id",
            interest_category_id="interest_category_id",
        )
        """
        _response = self._raw_client.delete_interest_category(
            list_id, interest_category_id, request_options=request_options
        )
        return _response.data

    def update_interest_category(
        self,
        list_id: str,
        interest_category_id: str,
        *,
        display_order: typing.Optional[int] = OMIT,
        title: typing.Optional[str] = OMIT,
        type: typing.Optional[UpdateInterestCategoryListsRequestType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InterestCategory:
        """
        Update a specific interest category.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        interest_category_id : str
            The unique ID for the interest category.

        display_order : typing.Optional[int]
            The order that the categories are displayed in the list. Lower numbers display first.

        title : typing.Optional[str]
            The text description of this category. This field appears on signup forms and is often phrased as a question.

        type : typing.Optional[UpdateInterestCategoryListsRequestType]
            Determines how this category’s interests appear on signup forms.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InterestCategory


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.update_interest_category(
            list_id="list_id",
            interest_category_id="interest_category_id",
        )
        """
        _response = self._raw_client.update_interest_category(
            list_id,
            interest_category_id,
            display_order=display_order,
            title=title,
            type=type,
            request_options=request_options,
        )
        return _response.data

    def list_interest_category_interests(
        self,
        list_id: str,
        interest_category_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[Interest, ListInterestCategoryInterestsListsResponse]:
        """
        Get a list of this category's interests.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        interest_category_id : str
            The unique ID for the interest category.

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
        SyncPager[Interest, ListInterestCategoryInterestsListsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.lists.list_interest_category_interests(
            list_id="list_id",
            interest_category_id="interest_category_id",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_interest_category_interests(
            list_id,
            interest_category_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )

    def create_interest_category_interest(
        self,
        list_id: str,
        interest_category_id: str,
        *,
        name: str,
        display_order: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Interest:
        """
        Create a new interest or 'group name' for a specific category.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        interest_category_id : str
            The unique ID for the interest category.

        name : str
            The name of the interest. This can be shown publicly on a subscription form.

        display_order : typing.Optional[int]
            The display order for interests.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Interest


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.create_interest_category_interest(
            list_id="list_id",
            interest_category_id="interest_category_id",
            name="name",
        )
        """
        _response = self._raw_client.create_interest_category_interest(
            list_id, interest_category_id, name=name, display_order=display_order, request_options=request_options
        )
        return _response.data

    def get_interest_category_interest(
        self,
        list_id: str,
        interest_category_id: str,
        interest_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Interest:
        """
        Get interests or 'group names' for a specific category.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        interest_category_id : str
            The unique ID for the interest category.

        interest_id : str
            The specific interest or 'group name'.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Interest


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.get_interest_category_interest(
            list_id="list_id",
            interest_category_id="interest_category_id",
            interest_id="interest_id",
        )
        """
        _response = self._raw_client.get_interest_category_interest(
            list_id,
            interest_category_id,
            interest_id,
            fields=fields,
            exclude_fields=exclude_fields,
            request_options=request_options,
        )
        return _response.data

    def delete_interest_category_interest(
        self,
        list_id: str,
        interest_category_id: str,
        interest_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete interests or group names in a specific category.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        interest_category_id : str
            The unique ID for the interest category.

        interest_id : str
            The specific interest or 'group name'.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.delete_interest_category_interest(
            list_id="list_id",
            interest_category_id="interest_category_id",
            interest_id="interest_id",
        )
        """
        _response = self._raw_client.delete_interest_category_interest(
            list_id, interest_category_id, interest_id, request_options=request_options
        )
        return _response.data

    def update_interest_category_interest(
        self,
        list_id: str,
        interest_category_id: str,
        interest_id: str,
        *,
        display_order: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Interest:
        """
        Update interests or 'group names' for a specific category.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        interest_category_id : str
            The unique ID for the interest category.

        interest_id : str
            The specific interest or 'group name'.

        display_order : typing.Optional[int]
            The display order for interests.

        name : typing.Optional[str]
            The name of the interest. This can be shown publicly on a subscription form.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Interest


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.update_interest_category_interest(
            list_id="list_id",
            interest_category_id="interest_category_id",
            interest_id="interest_id",
        )
        """
        _response = self._raw_client.update_interest_category_interest(
            list_id,
            interest_category_id,
            interest_id,
            display_order=display_order,
            name=name,
            request_options=request_options,
        )
        return _response.data

    def list_locations(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListLocationsListsResponse:
        """
        Get the locations (countries) that the list's subscribers have been tagged to based on geocoding their IP address.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListLocationsListsResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.list_locations(
            list_id="list_id",
        )
        """
        _response = self._raw_client.list_locations(
            list_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def list_members(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        email_type: typing.Optional[str] = None,
        status: typing.Optional[ListMembersListsRequestStatus] = None,
        since_timestamp_opt: typing.Optional[str] = None,
        before_timestamp_opt: typing.Optional[str] = None,
        since_last_changed: typing.Optional[str] = None,
        before_last_changed: typing.Optional[str] = None,
        unique_email_id: typing.Optional[str] = None,
        vip_only: typing.Optional[bool] = None,
        interest_category_id: typing.Optional[str] = None,
        interest_ids: typing.Optional[str] = None,
        interest_match: typing.Optional[ListMembersListsRequestInterestMatch] = None,
        sort_field: typing.Optional[ListMembersListsRequestSortField] = None,
        sort_dir: typing.Optional[ListMembersListsRequestSortDir] = None,
        since_last_campaign: typing.Optional[bool] = None,
        unsubscribed_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[ListMembers, ListMembersListsResponse]:
        """
        Get information about members in a specific Mailchimp list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        email_type : typing.Optional[str]
            The email type.

        status : typing.Optional[ListMembersListsRequestStatus]
            The subscriber's status.

        since_timestamp_opt : typing.Optional[str]
            Restrict results to subscribers who opted-in after the set timeframe. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        before_timestamp_opt : typing.Optional[str]
            Restrict results to subscribers who opted-in before the set timeframe. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        since_last_changed : typing.Optional[str]
            Restrict results to subscribers whose information changed after the set timeframe. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        before_last_changed : typing.Optional[str]
            Restrict results to subscribers whose information changed before the set timeframe. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        unique_email_id : typing.Optional[str]
            A unique identifier for the email address across all Mailchimp lists.

        vip_only : typing.Optional[bool]
            A filter to return only the list's VIP members. Passing `true` will restrict results to VIP list members, passing `false` will return all list members.

        interest_category_id : typing.Optional[str]
            The unique id for the interest category.

        interest_ids : typing.Optional[str]
            Used to filter list members by interests. Must be accompanied by interest_category_id and interest_match. The value must be a comma separated list of interest ids present for any supplied interest categories.

        interest_match : typing.Optional[ListMembersListsRequestInterestMatch]
            Used to filter list members by interests. Must be accompanied by interest_category_id and interest_ids. "any" will match a member with any of the interest supplied, "all" will only match members with every interest supplied, and "none" will match members without any of the interest supplied.

        sort_field : typing.Optional[ListMembersListsRequestSortField]
            Returns files sorted by the specified field.

        sort_dir : typing.Optional[ListMembersListsRequestSortDir]
            Determines the order direction for sorted results.

        since_last_campaign : typing.Optional[bool]
            Filter subscribers by those subscribed/unsubscribed/pending/cleaned since last email campaign send. Member status is required to use this filter.

        unsubscribed_since : typing.Optional[str]
            Filter subscribers by those unsubscribed since a specific date. Using any status other than unsubscribed with this filter will result in an error.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[ListMembers, ListMembersListsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.lists.list_members(
            list_id="list_id",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_members(
            list_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            email_type=email_type,
            status=status,
            since_timestamp_opt=since_timestamp_opt,
            before_timestamp_opt=before_timestamp_opt,
            since_last_changed=since_last_changed,
            before_last_changed=before_last_changed,
            unique_email_id=unique_email_id,
            vip_only=vip_only,
            interest_category_id=interest_category_id,
            interest_ids=interest_ids,
            interest_match=interest_match,
            sort_field=sort_field,
            sort_dir=sort_dir,
            since_last_campaign=since_last_campaign,
            unsubscribed_since=unsubscribed_since,
            request_options=request_options,
        )

    def create_member(
        self,
        list_id: str,
        *,
        email_address: str,
        status: CreateMemberListsRequestStatus,
        skip_merge_validation: typing.Optional[bool] = None,
        email_type: typing.Optional[str] = OMIT,
        interests: typing.Optional[typing.Dict[str, bool]] = OMIT,
        ip_opt: typing.Optional[str] = OMIT,
        ip_signup: typing.Optional[str] = OMIT,
        language: typing.Optional[str] = OMIT,
        location: typing.Optional[CreateMemberListsRequestLocation] = OMIT,
        marketing_permissions: typing.Optional[
            typing.Sequence[CreateMemberListsRequestMarketingPermissionsItem]
        ] = OMIT,
        merge_fields: typing.Optional[typing.Dict[str, CreateMemberListsRequestMergeFieldsValue]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        timestamp_opt: typing.Optional[CreateMemberListsRequestTimestampOpt] = OMIT,
        timestamp_signup: typing.Optional[CreateMemberListsRequestTimestampSignup] = OMIT,
        vip: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListMembers:
        """
        Add a new member to the list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        email_address : str
            Email address for a subscriber.

        status : CreateMemberListsRequestStatus
            Subscriber's current status.

        skip_merge_validation : typing.Optional[bool]
            If skip_merge_validation is true, member data will be accepted without merge field values, even if the merge field is usually required. This defaults to false.

        email_type : typing.Optional[str]
            Type of email this member asked to get ('html' or 'text').

        interests : typing.Optional[typing.Dict[str, bool]]
            The key of this object's properties is the ID of the interest in question.

        ip_opt : typing.Optional[str]
            The IP address the subscriber used to confirm their opt-in status.

        ip_signup : typing.Optional[str]
            IP address the subscriber signed up from.

        language : typing.Optional[str]
            If set/detected, the [subscriber's language](https://mailchimp.com/help/view-and-edit-contact-languages/).

        location : typing.Optional[CreateMemberListsRequestLocation]
            Subscriber location information.

        marketing_permissions : typing.Optional[typing.Sequence[CreateMemberListsRequestMarketingPermissionsItem]]
            The marketing permissions for the subscriber.

        merge_fields : typing.Optional[typing.Dict[str, CreateMemberListsRequestMergeFieldsValue]]
            A dictionary of merge fields where the keys are the merge tags. See the [Merge Fields documentation](https://mailchimp.com/developer/marketing/docs/merge-fields/#structure) for more about the structure.

        tags : typing.Optional[typing.Sequence[str]]
            The tags that are associated with a member.

        timestamp_opt : typing.Optional[CreateMemberListsRequestTimestampOpt]

        timestamp_signup : typing.Optional[CreateMemberListsRequestTimestampSignup]

        vip : typing.Optional[bool]
            [VIP status](https://mailchimp.com/help/designate-and-send-to-vip-contacts/) for subscriber.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMembers


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.create_member(
            list_id="list_id",
            email_address="email_address",
            status="subscribed",
        )
        """
        _response = self._raw_client.create_member(
            list_id,
            email_address=email_address,
            status=status,
            skip_merge_validation=skip_merge_validation,
            email_type=email_type,
            interests=interests,
            ip_opt=ip_opt,
            ip_signup=ip_signup,
            language=language,
            location=location,
            marketing_permissions=marketing_permissions,
            merge_fields=merge_fields,
            tags=tags,
            timestamp_opt=timestamp_opt,
            timestamp_signup=timestamp_signup,
            vip=vip,
            request_options=request_options,
        )
        return _response.data

    def get_member(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListMembers:
        """
        Get information about a specific list member, including a currently subscribed, unsubscribed, or bounced member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMembers


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.get_member(
            list_id="list_id",
            subscriber_hash="subscriber_hash",
        )
        """
        _response = self._raw_client.get_member(
            list_id, subscriber_hash, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def upsert_member(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        email_address: str,
        skip_merge_validation: typing.Optional[bool] = None,
        email_type: typing.Optional[str] = OMIT,
        interests: typing.Optional[typing.Dict[str, bool]] = OMIT,
        ip_opt: typing.Optional[str] = OMIT,
        ip_signup: typing.Optional[str] = OMIT,
        language: typing.Optional[str] = OMIT,
        location: typing.Optional[UpsertMemberListsRequestLocation] = OMIT,
        marketing_permissions: typing.Optional[
            typing.Sequence[UpsertMemberListsRequestMarketingPermissionsItem]
        ] = OMIT,
        merge_fields: typing.Optional[typing.Dict[str, UpsertMemberListsRequestMergeFieldsValue]] = OMIT,
        status: typing.Optional[UpsertMemberListsRequestStatus] = OMIT,
        status_if_new: typing.Optional[UpsertMemberListsRequestStatusIfNew] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        timestamp_opt: typing.Optional[UpsertMemberListsRequestTimestampOpt] = OMIT,
        timestamp_signup: typing.Optional[UpsertMemberListsRequestTimestampSignup] = OMIT,
        vip: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListMembers:
        """
        Add or update a list member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        email_address : str
            Email address for a subscriber. This value is required only if the email address is not already present on the list.

        skip_merge_validation : typing.Optional[bool]
            If skip_merge_validation is true, member data will be accepted without merge field values, even if the merge field is usually required. This defaults to false.

        email_type : typing.Optional[str]
            Type of email this member asked to get ('html' or 'text').

        interests : typing.Optional[typing.Dict[str, bool]]
            The key of this object's properties is the ID of the interest in question.

        ip_opt : typing.Optional[str]
            The IP address the subscriber used to confirm their opt-in status.

        ip_signup : typing.Optional[str]
            IP address the subscriber signed up from.

        language : typing.Optional[str]
            If set/detected, the [subscriber's language](https://mailchimp.com/help/view-and-edit-contact-languages/).

        location : typing.Optional[UpsertMemberListsRequestLocation]
            Subscriber location information.

        marketing_permissions : typing.Optional[typing.Sequence[UpsertMemberListsRequestMarketingPermissionsItem]]
            The marketing permissions for the subscriber.

        merge_fields : typing.Optional[typing.Dict[str, UpsertMemberListsRequestMergeFieldsValue]]
            A dictionary of merge fields where the keys are the merge tags. See the [Merge Fields documentation](https://mailchimp.com/developer/marketing/docs/merge-fields/#structure) for more about the structure.

        status : typing.Optional[UpsertMemberListsRequestStatus]
            Subscriber's current status.

        status_if_new : typing.Optional[UpsertMemberListsRequestStatusIfNew]
            Subscriber's status. This value is required only if the email address is not already present on the list.

        tags : typing.Optional[typing.Sequence[str]]
            The tags that are associated with a member.

        timestamp_opt : typing.Optional[UpsertMemberListsRequestTimestampOpt]

        timestamp_signup : typing.Optional[UpsertMemberListsRequestTimestampSignup]

        vip : typing.Optional[bool]
            [VIP status](https://mailchimp.com/help/designate-and-send-to-vip-contacts/) for subscriber.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMembers


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.upsert_member(
            list_id="list_id",
            subscriber_hash="subscriber_hash",
            email_address="email_address",
        )
        """
        _response = self._raw_client.upsert_member(
            list_id,
            subscriber_hash,
            email_address=email_address,
            skip_merge_validation=skip_merge_validation,
            email_type=email_type,
            interests=interests,
            ip_opt=ip_opt,
            ip_signup=ip_signup,
            language=language,
            location=location,
            marketing_permissions=marketing_permissions,
            merge_fields=merge_fields,
            status=status,
            status_if_new=status_if_new,
            tags=tags,
            timestamp_opt=timestamp_opt,
            timestamp_signup=timestamp_signup,
            vip=vip,
            request_options=request_options,
        )
        return _response.data

    def delete_member(
        self, list_id: str, subscriber_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Archive a list member. To permanently delete, use the delete-permanent action.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.delete_member(
            list_id="list_id",
            subscriber_hash="subscriber_hash",
        )
        """
        _response = self._raw_client.delete_member(list_id, subscriber_hash, request_options=request_options)
        return _response.data

    def update_member(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        skip_merge_validation: typing.Optional[bool] = None,
        email_address: typing.Optional[str] = OMIT,
        email_type: typing.Optional[str] = OMIT,
        interests: typing.Optional[typing.Dict[str, bool]] = OMIT,
        ip_opt: typing.Optional[str] = OMIT,
        ip_signup: typing.Optional[str] = OMIT,
        language: typing.Optional[str] = OMIT,
        location: typing.Optional[UpdateMemberListsRequestLocation] = OMIT,
        marketing_permissions: typing.Optional[
            typing.Sequence[UpdateMemberListsRequestMarketingPermissionsItem]
        ] = OMIT,
        merge_fields: typing.Optional[typing.Dict[str, UpdateMemberListsRequestMergeFieldsValue]] = OMIT,
        status: typing.Optional[UpdateMemberListsRequestStatus] = OMIT,
        timestamp_opt: typing.Optional[UpdateMemberListsRequestTimestampOpt] = OMIT,
        timestamp_signup: typing.Optional[UpdateMemberListsRequestTimestampSignup] = OMIT,
        vip: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListMembers:
        """
        Update information for a specific list member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        skip_merge_validation : typing.Optional[bool]
            If skip_merge_validation is true, member data will be accepted without merge field values, even if the merge field is usually required. This defaults to false.

        email_address : typing.Optional[str]
            Email address for a subscriber.

        email_type : typing.Optional[str]
            Type of email this member asked to get ('html' or 'text').

        interests : typing.Optional[typing.Dict[str, bool]]
            The key of this object's properties is the ID of the interest in question.

        ip_opt : typing.Optional[str]
            The IP address the subscriber used to confirm their opt-in status.

        ip_signup : typing.Optional[str]
            IP address the subscriber signed up from.

        language : typing.Optional[str]
            If set/detected, the [subscriber's language](https://mailchimp.com/help/view-and-edit-contact-languages/).

        location : typing.Optional[UpdateMemberListsRequestLocation]
            Subscriber location information.

        marketing_permissions : typing.Optional[typing.Sequence[UpdateMemberListsRequestMarketingPermissionsItem]]
            The marketing permissions for the subscriber.

        merge_fields : typing.Optional[typing.Dict[str, UpdateMemberListsRequestMergeFieldsValue]]
            A dictionary of merge fields where the keys are the merge tags. See the [Merge Fields documentation](https://mailchimp.com/developer/marketing/docs/merge-fields/#structure) for more about the structure.

        status : typing.Optional[UpdateMemberListsRequestStatus]
            Subscriber's current status.

        timestamp_opt : typing.Optional[UpdateMemberListsRequestTimestampOpt]

        timestamp_signup : typing.Optional[UpdateMemberListsRequestTimestampSignup]

        vip : typing.Optional[bool]
            [VIP status](https://mailchimp.com/help/designate-and-send-to-vip-contacts/) for subscriber.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMembers


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.update_member(
            list_id="list_id",
            subscriber_hash="subscriber_hash",
        )
        """
        _response = self._raw_client.update_member(
            list_id,
            subscriber_hash,
            skip_merge_validation=skip_merge_validation,
            email_address=email_address,
            email_type=email_type,
            interests=interests,
            ip_opt=ip_opt,
            ip_signup=ip_signup,
            language=language,
            location=location,
            marketing_permissions=marketing_permissions,
            merge_fields=merge_fields,
            status=status,
            timestamp_opt=timestamp_opt,
            timestamp_signup=timestamp_signup,
            vip=vip,
            request_options=request_options,
        )
        return _response.data

    def create_member_action_delete_permanent(
        self, list_id: str, subscriber_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete all personally identifiable information related to a list member, and remove them from a list. This will make it impossible to re-import the list member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.create_member_action_delete_permanent(
            list_id="list_id",
            subscriber_hash="subscriber_hash",
        )
        """
        _response = self._raw_client.create_member_action_delete_permanent(
            list_id, subscriber_hash, request_options=request_options
        )
        return _response.data

    def list_member_activity(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        action: typing.Optional[
            typing.Union[
                ListMemberActivityListsRequestActionItem, typing.Sequence[ListMemberActivityListsRequestActionItem]
            ]
        ] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListMemberActivityListsResponse:
        """
        Get the last 50 events of a member's activity on a specific list, including opens, clicks, and unsubscribes.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        action : typing.Optional[typing.Union[ListMemberActivityListsRequestActionItem, typing.Sequence[ListMemberActivityListsRequestActionItem]]]
            A comma seperated list of actions to return.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMemberActivityListsResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.list_member_activity(
            list_id="list_id",
            subscriber_hash="subscriber_hash",
        )
        """
        _response = self._raw_client.list_member_activity(
            list_id,
            subscriber_hash,
            fields=fields,
            exclude_fields=exclude_fields,
            action=action,
            request_options=request_options,
        )
        return _response.data

    def list_member_activity_feed(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        activity_filters: typing.Optional[
            typing.Union[
                ListMemberActivityFeedListsRequestActivityFiltersItem,
                typing.Sequence[ListMemberActivityFeedListsRequestActivityFiltersItem],
            ]
        ] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[typing.Any, ListMemberActivityFeedListsResponse]:
        """
        Get a member's activity on a specific list, including opens, clicks, and unsubscribes.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        activity_filters : typing.Optional[typing.Union[ListMemberActivityFeedListsRequestActivityFiltersItem, typing.Sequence[ListMemberActivityFeedListsRequestActivityFiltersItem]]]
            A comma-separated list of activity filters that correspond to a set of activity types, e.g "?activity_filters=open,bounce,click".

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[typing.Any, ListMemberActivityFeedListsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.lists.list_member_activity_feed(
            list_id="list_id",
            subscriber_hash="subscriber_hash",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_member_activity_feed(
            list_id,
            subscriber_hash,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            activity_filters=activity_filters,
            request_options=request_options,
        )

    def list_member_events(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[ListMemberEventsListsResponseEventsItem, ListMemberEventsListsResponse]:
        """
        Get events for a contact.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[ListMemberEventsListsResponseEventsItem, ListMemberEventsListsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.lists.list_member_events(
            list_id="list_id",
            subscriber_hash="subscriber_hash",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_member_events(
            list_id,
            subscriber_hash,
            count=count,
            offset=offset,
            fields=fields,
            exclude_fields=exclude_fields,
            request_options=request_options,
        )

    def create_member_event(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        name: str,
        is_syncing: typing.Optional[bool] = OMIT,
        occurred_at: typing.Optional[dt.datetime] = OMIT,
        properties: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add an event for a list member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        name : str
            The name for this type of event ('purchased', 'visited', etc). Must be 2-30 characters in length

        is_syncing : typing.Optional[bool]
            Events created with the is_syncing value set to `true` will not trigger automations.

        occurred_at : typing.Optional[dt.datetime]
            The date and time the event occurred in ISO 8601 format.

        properties : typing.Optional[typing.Dict[str, str]]
            An optional list of properties

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.create_member_event(
            list_id="list_id",
            subscriber_hash="subscriber_hash",
            name="name",
        )
        """
        _response = self._raw_client.create_member_event(
            list_id,
            subscriber_hash,
            name=name,
            is_syncing=is_syncing,
            occurred_at=occurred_at,
            properties=properties,
            request_options=request_options,
        )
        return _response.data

    def list_member_goals(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListMemberGoalsListsResponse:
        """
        Get the last 50 Goal events for a member on a specific list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMemberGoalsListsResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.list_member_goals(
            list_id="list_id",
            subscriber_hash="subscriber_hash",
        )
        """
        _response = self._raw_client.list_member_goals(
            list_id, subscriber_hash, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def list_member_notes(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        sort_field: typing.Optional[ListMemberNotesListsRequestSortField] = None,
        sort_dir: typing.Optional[ListMemberNotesListsRequestSortDir] = None,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[MemberNotes, ListMemberNotesListsResponse]:
        """
        Get recent notes for a specific list member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        sort_field : typing.Optional[ListMemberNotesListsRequestSortField]
            Returns notes sorted by the specified field.

        sort_dir : typing.Optional[ListMemberNotesListsRequestSortDir]
            Determines the order direction for sorted results.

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
        SyncPager[MemberNotes, ListMemberNotesListsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.lists.list_member_notes(
            list_id="list_id",
            subscriber_hash="subscriber_hash",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_member_notes(
            list_id,
            subscriber_hash,
            sort_field=sort_field,
            sort_dir=sort_dir,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )

    def create_member_note(
        self, list_id: str, subscriber_hash: str, *, note: str, request_options: typing.Optional[RequestOptions] = None
    ) -> MemberNotes:
        """
        Add a new note for a specific subscriber.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        note : str
            The content of the note. Note length is limited to 1,000 characters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemberNotes


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.create_member_note(
            list_id="list_id",
            subscriber_hash="subscriber_hash",
            note="note",
        )
        """
        _response = self._raw_client.create_member_note(
            list_id, subscriber_hash, note=note, request_options=request_options
        )
        return _response.data

    def get_member_note(
        self,
        list_id: str,
        subscriber_hash: str,
        note_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemberNotes:
        """
        Get a specific note for a specific list member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        note_id : str
            The id for the note.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemberNotes


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.get_member_note(
            list_id="list_id",
            subscriber_hash="subscriber_hash",
            note_id="note_id",
        )
        """
        _response = self._raw_client.get_member_note(
            list_id,
            subscriber_hash,
            note_id,
            fields=fields,
            exclude_fields=exclude_fields,
            request_options=request_options,
        )
        return _response.data

    def delete_member_note(
        self,
        list_id: str,
        subscriber_hash: str,
        note_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a specific note for a specific list member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        note_id : str
            The id for the note.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.delete_member_note(
            list_id="list_id",
            subscriber_hash="subscriber_hash",
            note_id="note_id",
        )
        """
        _response = self._raw_client.delete_member_note(
            list_id, subscriber_hash, note_id, request_options=request_options
        )
        return _response.data

    def update_member_note(
        self,
        list_id: str,
        subscriber_hash: str,
        note_id: str,
        *,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemberNotes:
        """
        Update a specific note for a specific list member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        note_id : str
            The id for the note.

        note : typing.Optional[str]
            The content of the note. Note length is limited to 1,000 characters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemberNotes


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.update_member_note(
            list_id="list_id",
            subscriber_hash="subscriber_hash",
            note_id="note_id",
        )
        """
        _response = self._raw_client.update_member_note(
            list_id, subscriber_hash, note_id, note=note, request_options=request_options
        )
        return _response.data

    def list_member_tags(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[ListMemberTagsListsResponseTagsItem, ListMemberTagsListsResponse]:
        """
        Get the tags on a list member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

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
        SyncPager[ListMemberTagsListsResponseTagsItem, ListMemberTagsListsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.lists.list_member_tags(
            list_id="list_id",
            subscriber_hash="subscriber_hash",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_member_tags(
            list_id,
            subscriber_hash,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )

    def create_member_tag(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        tags: typing.Sequence[CreateMemberTagListsRequestTagsItem],
        is_syncing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add or remove tags from a list member. If a tag that does not exist is passed in and set as 'active', a new tag will be created.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        tags : typing.Sequence[CreateMemberTagListsRequestTagsItem]
            A list of tags assigned to the list member.

        is_syncing : typing.Optional[bool]
            When is_syncing is true, automations based on the tags in the request will not fire

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from mailchimp_marketing import MailchimpClient
        from mailchimp_marketing.lists import CreateMemberTagListsRequestTagsItem

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.create_member_tag(
            list_id="list_id",
            subscriber_hash="subscriber_hash",
            tags=[
                CreateMemberTagListsRequestTagsItem(
                    name="name",
                    status="inactive",
                )
            ],
        )
        """
        _response = self._raw_client.create_member_tag(
            list_id, subscriber_hash, tags=tags, is_syncing=is_syncing, request_options=request_options
        )
        return _response.data

    def list_merge_fields(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        type: typing.Optional[str] = None,
        required: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[MergeField, ListMergeFieldsListsResponse]:
        """
        Get a list of all merge fields for an audience.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        type : typing.Optional[str]
            The merge field type.

        required : typing.Optional[bool]
            Whether it's a required merge field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[MergeField, ListMergeFieldsListsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.lists.list_merge_fields(
            list_id="list_id",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_merge_fields(
            list_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            type=type,
            required=required,
            request_options=request_options,
        )

    def create_merge_field(
        self,
        list_id: str,
        *,
        name: str,
        type: CreateMergeFieldListsRequestType,
        default_value: typing.Optional[str] = OMIT,
        display_order: typing.Optional[int] = OMIT,
        help_text: typing.Optional[str] = OMIT,
        options: typing.Optional[CreateMergeFieldListsRequestOptions] = OMIT,
        public: typing.Optional[bool] = OMIT,
        required: typing.Optional[bool] = OMIT,
        tag: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MergeField:
        """
        Add a new merge field for a specific audience.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        name : str
            The name of the merge field (audience field).

        type : CreateMergeFieldListsRequestType
            The [type](https://mailchimp.com/developer/marketing/docs/merge-fields/#structure) for the merge field.

        default_value : typing.Optional[str]
            The default value for the merge field if `null`.

        display_order : typing.Optional[int]
            The order that the merge field displays on the list signup form.

        help_text : typing.Optional[str]
            Extra text to help the subscriber fill out the form.

        options : typing.Optional[CreateMergeFieldListsRequestOptions]
            Extra options for some merge field types.

        public : typing.Optional[bool]
            Whether the merge field is displayed on the signup form.

        required : typing.Optional[bool]
            Whether the merge field is required to import a contact.

        tag : typing.Optional[str]
            The merge tag used for Mailchimp campaigns and [adding contact information](https://mailchimp.com/developer/marketing/docs/merge-fields/#add-merge-data-to-contacts).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MergeField


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.create_merge_field(
            list_id="list_id",
            name="name",
            type="text",
        )
        """
        _response = self._raw_client.create_merge_field(
            list_id,
            name=name,
            type=type,
            default_value=default_value,
            display_order=display_order,
            help_text=help_text,
            options=options,
            public=public,
            required=required,
            tag=tag,
            request_options=request_options,
        )
        return _response.data

    def get_merge_field(
        self,
        list_id: str,
        merge_id: str,
        *,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MergeField:
        """
        Get information about a specific merge field.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        merge_id : str
            The id for the merge field.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MergeField


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.get_merge_field(
            list_id="list_id",
            merge_id="merge_id",
        )
        """
        _response = self._raw_client.get_merge_field(
            list_id, merge_id, exclude_fields=exclude_fields, fields=fields, request_options=request_options
        )
        return _response.data

    def delete_merge_field(
        self, list_id: str, merge_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a specific merge field.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        merge_id : str
            The id for the merge field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.delete_merge_field(
            list_id="list_id",
            merge_id="merge_id",
        )
        """
        _response = self._raw_client.delete_merge_field(list_id, merge_id, request_options=request_options)
        return _response.data

    def update_merge_field(
        self,
        list_id: str,
        merge_id: str,
        *,
        default_value: typing.Optional[str] = OMIT,
        display_order: typing.Optional[int] = OMIT,
        help_text: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        options: typing.Optional[UpdateMergeFieldListsRequestOptions] = OMIT,
        public: typing.Optional[bool] = OMIT,
        required: typing.Optional[bool] = OMIT,
        tag: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MergeField:
        """
        Update a specific merge field.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        merge_id : str
            The id for the merge field.

        default_value : typing.Optional[str]
            The default value for the merge field if `null`.

        display_order : typing.Optional[int]
            The order that the merge field displays on the list signup form.

        help_text : typing.Optional[str]
            Extra text to help the subscriber fill out the form.

        name : typing.Optional[str]
            The name of the merge field (audience field).

        options : typing.Optional[UpdateMergeFieldListsRequestOptions]
            Extra options for some merge field types.

        public : typing.Optional[bool]
            Whether the merge field is displayed on the signup form.

        required : typing.Optional[bool]
            Whether the merge field is required to import a contact.

        tag : typing.Optional[str]
            The merge tag used for Mailchimp campaigns and [adding contact information](https://mailchimp.com/developer/marketing/docs/merge-fields/#add-merge-data-to-contacts).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MergeField


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.update_merge_field(
            list_id="list_id",
            merge_id="merge_id",
        )
        """
        _response = self._raw_client.update_merge_field(
            list_id,
            merge_id,
            default_value=default_value,
            display_order=display_order,
            help_text=help_text,
            name=name,
            options=options,
            public=public,
            required=required,
            tag=tag,
            request_options=request_options,
        )
        return _response.data

    def list_segments(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        type: typing.Optional[str] = None,
        since_created_at: typing.Optional[str] = None,
        before_created_at: typing.Optional[str] = None,
        include_cleaned: typing.Optional[bool] = None,
        include_transactional: typing.Optional[bool] = None,
        include_unsubscribed: typing.Optional[bool] = None,
        since_updated_at: typing.Optional[str] = None,
        before_updated_at: typing.Optional[str] = None,
        exclude_type: typing.Optional[ListSegmentsListsRequestExcludeType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[List, ListSegmentsListsResponse]:
        """
        Get information about all available segments for a specific list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        type : typing.Optional[str]
            Limit results based on segment type.

        since_created_at : typing.Optional[str]
            Restrict results to segments created after the set time. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        before_created_at : typing.Optional[str]
            Restrict results to segments created before the set time. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        include_cleaned : typing.Optional[bool]
            Include cleaned members in response

        include_transactional : typing.Optional[bool]
            Include transactional members in response

        include_unsubscribed : typing.Optional[bool]
            Include unsubscribed members in response

        since_updated_at : typing.Optional[str]
            Restrict results to segments update after the set time. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        before_updated_at : typing.Optional[str]
            Restrict results to segments update before the set time. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        exclude_type : typing.Optional[ListSegmentsListsRequestExcludeType]
            Exclude results based on segment type. For example, use `exclude_type=static` to exclude tags from the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[List, ListSegmentsListsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.lists.list_segments(
            list_id="list_id",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_segments(
            list_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            type=type,
            since_created_at=since_created_at,
            before_created_at=before_created_at,
            include_cleaned=include_cleaned,
            include_transactional=include_transactional,
            include_unsubscribed=include_unsubscribed,
            since_updated_at=since_updated_at,
            before_updated_at=before_updated_at,
            exclude_type=exclude_type,
            request_options=request_options,
        )

    def create_segment(
        self,
        list_id: str,
        *,
        name: str,
        options: typing.Optional[CreateSegmentListsRequestOptions] = OMIT,
        static_segment: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> List:
        """
        Create a new segment in a specific list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        name : str
            The name of the segment.

        options : typing.Optional[CreateSegmentListsRequestOptions]
            The [conditions of the segment](https://mailchimp.com/help/save-and-manage-segments/). Static and fuzzy segments don't have conditions.

        static_segment : typing.Optional[typing.Sequence[str]]
            An array of emails to be used for a static segment. Any emails provided that are not present on the list will be ignored. Passing an empty array will create a static segment without any subscribers. This field cannot be provided with the options field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        List


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.create_segment(
            list_id="list_id",
            name="name",
        )
        """
        _response = self._raw_client.create_segment(
            list_id, name=name, options=options, static_segment=static_segment, request_options=request_options
        )
        return _response.data

    def get_segment(
        self,
        list_id: str,
        segment_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        include_cleaned: typing.Optional[bool] = None,
        include_transactional: typing.Optional[bool] = None,
        include_unsubscribed: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> List:
        """
        Get information about a specific segment.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        segment_id : str
            The unique id for the segment.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        include_cleaned : typing.Optional[bool]
            Include cleaned members in response

        include_transactional : typing.Optional[bool]
            Include transactional members in response

        include_unsubscribed : typing.Optional[bool]
            Include unsubscribed members in response

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        List


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.get_segment(
            list_id="list_id",
            segment_id="segment_id",
        )
        """
        _response = self._raw_client.get_segment(
            list_id,
            segment_id,
            fields=fields,
            exclude_fields=exclude_fields,
            include_cleaned=include_cleaned,
            include_transactional=include_transactional,
            include_unsubscribed=include_unsubscribed,
            request_options=request_options,
        )
        return _response.data

    def batch_add_or_remove_members(
        self,
        list_id: str,
        segment_id: str,
        *,
        members_to_add: typing.Optional[typing.Sequence[str]] = OMIT,
        members_to_remove: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchAddOrRemoveMembersListsResponse:
        """
        Batch add/remove list members to static segment

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        segment_id : str
            The unique id for the segment.

        members_to_add : typing.Optional[typing.Sequence[str]]
            An array of emails to be used for a static segment. Any emails provided that are not present on the list will be ignored. A maximum of 500 members can be sent.

        members_to_remove : typing.Optional[typing.Sequence[str]]
            An array of emails to be used for a static segment. Any emails provided that are not present on the list will be ignored. A maximum of 500 members can be sent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchAddOrRemoveMembersListsResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.batch_add_or_remove_members(
            list_id="list_id",
            segment_id="segment_id",
        )
        """
        _response = self._raw_client.batch_add_or_remove_members(
            list_id,
            segment_id,
            members_to_add=members_to_add,
            members_to_remove=members_to_remove,
            request_options=request_options,
        )
        return _response.data

    def delete_segment(
        self, list_id: str, segment_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a specific segment in a list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        segment_id : str
            The unique id for the segment.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.delete_segment(
            list_id="list_id",
            segment_id="segment_id",
        )
        """
        _response = self._raw_client.delete_segment(list_id, segment_id, request_options=request_options)
        return _response.data

    def update_segment(
        self,
        list_id: str,
        segment_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        options: typing.Optional[UpdateSegmentListsRequestOptions] = OMIT,
        static_segment: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> List:
        """
        Update a specific segment in a list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        segment_id : str
            The unique id for the segment.

        name : typing.Optional[str]
            The name of the segment.

        options : typing.Optional[UpdateSegmentListsRequestOptions]
            The [conditions of the segment](https://mailchimp.com/help/save-and-manage-segments/). Static and fuzzy segments don't have conditions.

        static_segment : typing.Optional[typing.Sequence[str]]
            An array of emails to be used for a static segment. Any emails provided that are not present on the list will be ignored. Passing an empty array for an existing static segment will reset that segment and remove all members. This field cannot be provided with the `options` field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        List


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.update_segment(
            list_id="list_id",
            segment_id="segment_id",
        )
        """
        _response = self._raw_client.update_segment(
            list_id,
            segment_id,
            name=name,
            options=options,
            static_segment=static_segment,
            request_options=request_options,
        )
        return _response.data

    def list_segment_members(
        self,
        list_id: str,
        segment_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        include_cleaned: typing.Optional[bool] = None,
        include_transactional: typing.Optional[bool] = None,
        include_unsubscribed: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[ListsSegmentsMembers, ListSegmentMembersListsResponse]:
        """
        Get information about members in a saved segment.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        segment_id : str
            The unique id for the segment.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        include_cleaned : typing.Optional[bool]
            Include cleaned members in response

        include_transactional : typing.Optional[bool]
            Include transactional members in response

        include_unsubscribed : typing.Optional[bool]
            Include unsubscribed members in response

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[ListsSegmentsMembers, ListSegmentMembersListsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.lists.list_segment_members(
            list_id="list_id",
            segment_id="segment_id",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_segment_members(
            list_id,
            segment_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            include_cleaned=include_cleaned,
            include_transactional=include_transactional,
            include_unsubscribed=include_unsubscribed,
            request_options=request_options,
        )

    def create_segment_member(
        self,
        list_id: str,
        segment_id: str,
        *,
        email_address: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListsSegmentsMembers:
        """
        Add a member to a static segment.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        segment_id : str
            The unique id for the segment.

        email_address : str
            Email address for a subscriber.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListsSegmentsMembers


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.create_segment_member(
            list_id="list_id",
            segment_id="segment_id",
            email_address="email_address",
        )
        """
        _response = self._raw_client.create_segment_member(
            list_id, segment_id, email_address=email_address, request_options=request_options
        )
        return _response.data

    def delete_segment_member(
        self,
        list_id: str,
        segment_id: str,
        subscriber_hash: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Remove a member from the specified static segment.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        segment_id : str
            The unique id for the segment.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.delete_segment_member(
            list_id="list_id",
            segment_id="segment_id",
            subscriber_hash="subscriber_hash",
        )
        """
        _response = self._raw_client.delete_segment_member(
            list_id, segment_id, subscriber_hash, request_options=request_options
        )
        return _response.data

    def list_signup_forms(
        self, list_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListSignupFormsListsResponse:
        """
        Get signup forms for a specific list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListSignupFormsListsResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.list_signup_forms(
            list_id="list_id",
        )
        """
        _response = self._raw_client.list_signup_forms(list_id, request_options=request_options)
        return _response.data

    def create_signup_form(
        self,
        list_id: str,
        *,
        contents: typing.Optional[typing.Sequence[CreateSignupFormListsRequestContentsItem]] = OMIT,
        header: typing.Optional[CreateSignupFormListsRequestHeader] = OMIT,
        styles: typing.Optional[typing.Sequence[CreateSignupFormListsRequestStylesItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignupForm:
        """
        Customize a list's default signup form.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        contents : typing.Optional[typing.Sequence[CreateSignupFormListsRequestContentsItem]]
            The signup form body content.

        header : typing.Optional[CreateSignupFormListsRequestHeader]
            Options for customizing your signup form header.

        styles : typing.Optional[typing.Sequence[CreateSignupFormListsRequestStylesItem]]
            An array of objects, each representing an element style for the signup form.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignupForm


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.create_signup_form(
            list_id="list_id",
        )
        """
        _response = self._raw_client.create_signup_form(
            list_id, contents=contents, header=header, styles=styles, request_options=request_options
        )
        return _response.data

    def list_surveys(self, list_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Get information about all available surveys for a specific list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.list_surveys(
            list_id="list_id",
        )
        """
        _response = self._raw_client.list_surveys(list_id, request_options=request_options)
        return _response.data

    def create_survey(
        self,
        list_id: str,
        *,
        title: typing.Optional[str] = OMIT,
        sections: typing.Optional[typing.Sequence[SurveySectionRequest]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Create a draft survey for an audience.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        title : typing.Optional[str]
            The title of the survey.

        sections : typing.Optional[typing.Sequence[SurveySectionRequest]]
            Initial survey sections.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Survey created.

        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.create_survey(
            list_id="list_id",
        )
        """
        _response = self._raw_client.create_survey(
            list_id, title=title, sections=sections, request_options=request_options
        )
        return _response.data

    def get_survey(
        self, list_id: str, survey_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get details about a specific survey.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        survey_id : str
            The ID of the survey.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.get_survey(
            list_id="list_id",
            survey_id="survey_id",
        )
        """
        _response = self._raw_client.get_survey(list_id, survey_id, request_options=request_options)
        return _response.data

    def delete_survey(
        self, list_id: str, survey_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a survey.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        survey_id : str
            The ID of the survey.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.delete_survey(
            list_id="list_id",
            survey_id="survey_id",
        )
        """
        _response = self._raw_client.delete_survey(list_id, survey_id, request_options=request_options)
        return _response.data

    def update_survey(
        self,
        list_id: str,
        survey_id: str,
        *,
        title: typing.Optional[str] = OMIT,
        is_piped_to_inbox: typing.Optional[bool] = OMIT,
        sections: typing.Optional[typing.Sequence[SurveySectionRequest]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Update a survey. When sections is provided, send the complete section list in display order. Any existing section not included is deleted.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        survey_id : str
            The ID of the survey.

        title : typing.Optional[str]
            The title of the survey.

        is_piped_to_inbox : typing.Optional[bool]
            Whether responses are sent to Mailchimp Inbox.

        sections : typing.Optional[typing.Sequence[SurveySectionRequest]]
            The complete survey section list in display order. On update, sections omitted from this array are deleted. Include section id to update an existing section; omit section id to add a new section.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Survey updated.

        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.update_survey(
            list_id="list_id",
            survey_id="survey_id",
        )
        """
        _response = self._raw_client.update_survey(
            list_id,
            survey_id,
            title=title,
            is_piped_to_inbox=is_piped_to_inbox,
            sections=sections,
            request_options=request_options,
        )
        return _response.data

    def create_list_survey_action_replicate(
        self,
        list_id_path_param: str,
        survey_id: str,
        *,
        title: typing.Optional[str] = OMIT,
        list_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Replicate a survey.

        Parameters
        ----------
        list_id_path_param : str
            The unique ID for the list.

        survey_id : str
            The ID of the survey.

        title : typing.Optional[str]
            The title for the replicated survey.

        list_id : typing.Optional[str]
            The unique ID of the audience for the replicated survey. Defaults to the source survey audience.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Survey replicated.

        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.create_list_survey_action_replicate(
            list_id_path_param="list_id",
            survey_id="survey_id",
        )
        """
        _response = self._raw_client.create_list_survey_action_replicate(
            list_id_path_param, survey_id, title=title, list_id=list_id, request_options=request_options
        )
        return _response.data

    def list_tag_search(
        self,
        list_id: str,
        *,
        name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListTagSearchListsResponse:
        """
        Search for tags on a list by name. If no name is provided, will return all tags on the list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        name : typing.Optional[str]
            The search query used to filter tags.  The search query will be compared to each tag as a prefix, so all tags that have a name starting with this field will be returned.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListTagSearchListsResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.list_tag_search(
            list_id="list_id",
        )
        """
        _response = self._raw_client.list_tag_search(list_id, name=name, request_options=request_options)
        return _response.data

    def list_webhooks(
        self, list_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListWebhooksListsResponse:
        """
        Get information about all webhooks for a specific list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListWebhooksListsResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.list_webhooks(
            list_id="list_id",
        )
        """
        _response = self._raw_client.list_webhooks(list_id, request_options=request_options)
        return _response.data

    def create_webhook(
        self,
        list_id: str,
        *,
        events: typing.Optional[AddWebhookEvents] = OMIT,
        sources: typing.Optional[AddWebhookSources] = OMIT,
        url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateWebhookListsResponse:
        """
        Create a new webhook for a specific list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        events : typing.Optional[AddWebhookEvents]
            The events that can trigger the webhook and whether they are enabled.

        sources : typing.Optional[AddWebhookSources]
            The possible sources of any events that can trigger the webhook and whether they are enabled.

        url : typing.Optional[str]
            A valid URL for the Webhook.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateWebhookListsResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.create_webhook(
            list_id="list_id",
        )
        """
        _response = self._raw_client.create_webhook(
            list_id, events=events, sources=sources, url=url, request_options=request_options
        )
        return _response.data

    def get_webhook(
        self, list_id: str, webhook_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListWebhooks:
        """
        Get information about a specific webhook.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        webhook_id : str
            The webhook's id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListWebhooks


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.get_webhook(
            list_id="list_id",
            webhook_id="webhook_id",
        )
        """
        _response = self._raw_client.get_webhook(list_id, webhook_id, request_options=request_options)
        return _response.data

    def delete_webhook(
        self, list_id: str, webhook_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a specific webhook in a list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        webhook_id : str
            The webhook's id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.delete_webhook(
            list_id="list_id",
            webhook_id="webhook_id",
        )
        """
        _response = self._raw_client.delete_webhook(list_id, webhook_id, request_options=request_options)
        return _response.data

    def update_webhook(
        self,
        list_id: str,
        webhook_id: str,
        *,
        events: typing.Optional[AddWebhookEvents] = OMIT,
        sources: typing.Optional[AddWebhookSources] = OMIT,
        url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListWebhooks:
        """
        Update the settings for an existing webhook.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        webhook_id : str
            The webhook's id.

        events : typing.Optional[AddWebhookEvents]
            The events that can trigger the webhook and whether they are enabled.

        sources : typing.Optional[AddWebhookSources]
            The possible sources of any events that can trigger the webhook and whether they are enabled.

        url : typing.Optional[str]
            A valid URL for the Webhook.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListWebhooks


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.lists.update_webhook(
            list_id="list_id",
            webhook_id="webhook_id",
        )
        """
        _response = self._raw_client.update_webhook(
            list_id, webhook_id, events=events, sources=sources, url=url, request_options=request_options
        )
        return _response.data


class AsyncListsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawListsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawListsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawListsClient
        """
        return self._raw_client

    async def list(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        before_date_created: typing.Optional[str] = None,
        since_date_created: typing.Optional[str] = None,
        before_campaign_last_sent: typing.Optional[str] = None,
        since_campaign_last_sent: typing.Optional[str] = None,
        email: typing.Optional[str] = None,
        sort_field: typing.Optional[ListListsRequestSortField] = None,
        sort_dir: typing.Optional[ListListsRequestSortDir] = None,
        has_ecommerce_store: typing.Optional[bool] = None,
        include_total_contacts: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[SubscriberList, ListListsResponse]:
        """
        Get information about all lists in the account.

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

        before_date_created : typing.Optional[str]
            Restrict response to lists created before the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        since_date_created : typing.Optional[str]
            Restrict results to lists created after the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        before_campaign_last_sent : typing.Optional[str]
            Restrict results to lists created before the last campaign send date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        since_campaign_last_sent : typing.Optional[str]
            Restrict results to lists created after the last campaign send date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        email : typing.Optional[str]
            Restrict results to lists that include a specific subscriber's email address.

        sort_field : typing.Optional[ListListsRequestSortField]
            Returns files sorted by the specified field.

        sort_dir : typing.Optional[ListListsRequestSortDir]
            Determines the order direction for sorted results.

        has_ecommerce_store : typing.Optional[bool]
            Restrict results to lists that contain an active, connected, undeleted ecommerce store.

        include_total_contacts : typing.Optional[bool]
            Deprecated. Return the total_contacts field in the stats response, which contains an approximate count of subscribed, unsubscribed, and transactional contacts. For a complete audience contact count, use the /audiences endpoint instead.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[SubscriberList, ListListsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.lists.list()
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
            before_date_created=before_date_created,
            since_date_created=since_date_created,
            before_campaign_last_sent=before_campaign_last_sent,
            since_campaign_last_sent=since_campaign_last_sent,
            email=email,
            sort_field=sort_field,
            sort_dir=sort_dir,
            has_ecommerce_store=has_ecommerce_store,
            include_total_contacts=include_total_contacts,
            request_options=request_options,
        )

    async def create(
        self,
        *,
        campaign_defaults: CreateListsRequestCampaignDefaults,
        contact: CreateListsRequestContact,
        email_type_option: bool,
        name: str,
        permission_reminder: str,
        double_optin: typing.Optional[bool] = OMIT,
        marketing_permissions: typing.Optional[bool] = OMIT,
        notify_on_subscribe: typing.Optional[str] = OMIT,
        notify_on_unsubscribe: typing.Optional[str] = OMIT,
        use_archive_bar: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubscriberList:
        """
        Create a new list in your Mailchimp account.

        Parameters
        ----------
        campaign_defaults : CreateListsRequestCampaignDefaults
            [Default values for campaigns](https://mailchimp.com/help/edit-your-emails-subject-preview-text-from-name-or-from-email-address/) created for this list.

        contact : CreateListsRequestContact
            [Contact information displayed in campaign footers](https://mailchimp.com/help/about-campaign-footers/) to comply with international spam laws.

        email_type_option : bool
            Whether the list supports [multiple formats for emails](https://mailchimp.com/help/audience-settings-and-defaults/). When set to `true`, subscribers can choose whether they want to receive HTML or plain-text emails. When set to `false`, subscribers will receive HTML emails, with a plain-text alternative backup.

        name : str
            The name of the list.

        permission_reminder : str
            The [permission reminder](https://mailchimp.com/help/edit-the-permission-reminder/) for the list.

        double_optin : typing.Optional[bool]
            Whether or not to require the subscriber to confirm subscription via email.

        marketing_permissions : typing.Optional[bool]
            Whether or not the list has marketing permissions (eg. GDPR) enabled.

        notify_on_subscribe : typing.Optional[str]
            The email address to send [subscribe notifications](https://mailchimp.com/help/change-subscribe-and-unsubscribe-notifications/) to.

        notify_on_unsubscribe : typing.Optional[str]
            The email address to send [unsubscribe notifications](https://mailchimp.com/help/change-subscribe-and-unsubscribe-notifications/) to.

        use_archive_bar : typing.Optional[bool]
            Whether campaigns for this list use the [Archive Bar](https://mailchimp.com/help/about-email-campaign-archives-and-pages/) in archives by default.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubscriberList


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient
        from mailchimp_marketing.lists import (
            CreateListsRequestCampaignDefaults,
            CreateListsRequestContact,
        )

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.create(
                campaign_defaults=CreateListsRequestCampaignDefaults(
                    from_email="from_email",
                    from_name="from_name",
                    language="language",
                    subject="subject",
                ),
                contact=CreateListsRequestContact(
                    address1="address1",
                    city="city",
                    company="company",
                    country="country",
                ),
                email_type_option=True,
                name="name",
                permission_reminder="permission_reminder",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create(
            campaign_defaults=campaign_defaults,
            contact=contact,
            email_type_option=email_type_option,
            name=name,
            permission_reminder=permission_reminder,
            double_optin=double_optin,
            marketing_permissions=marketing_permissions,
            notify_on_subscribe=notify_on_subscribe,
            notify_on_unsubscribe=notify_on_unsubscribe,
            use_archive_bar=use_archive_bar,
            request_options=request_options,
        )
        return _response.data

    async def get(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        include_total_contacts: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubscriberList:
        """
        Get information about a specific list in your Mailchimp account. Results include list members who have signed up but haven't confirmed their subscription yet and unsubscribed or cleaned.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        include_total_contacts : typing.Optional[bool]
            Deprecated. Return the total_contacts field in the stats response, which contains an approximate count of subscribed, unsubscribed, and transactional contacts. For a complete audience contact count, use the /audiences endpoint instead.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubscriberList


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.get(
                list_id="list_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get(
            list_id,
            fields=fields,
            exclude_fields=exclude_fields,
            include_total_contacts=include_total_contacts,
            request_options=request_options,
        )
        return _response.data

    async def batch_subscribe_or_unsubscribe(
        self,
        list_id: str,
        *,
        members: typing.Sequence[BatchSubscribeOrUnsubscribeListsRequestMembersItem],
        skip_merge_validation: typing.Optional[bool] = None,
        skip_duplicate_check: typing.Optional[bool] = None,
        sync_tags: typing.Optional[bool] = OMIT,
        update_existing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchSubscribeOrUnsubscribeListsResponse:
        """
        Batch subscribe or unsubscribe list members.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        members : typing.Sequence[BatchSubscribeOrUnsubscribeListsRequestMembersItem]
            An array of objects, each representing an email address and the subscription status for a specific list. Up to 500 members may be added or updated with each API call.

        skip_merge_validation : typing.Optional[bool]
            If skip_merge_validation is true, member data will be accepted without merge field values, even if the merge field is usually required. This defaults to false.

        skip_duplicate_check : typing.Optional[bool]
            If skip_duplicate_check is true, we will ignore duplicates sent in the request when using the batch sub/unsub on the lists endpoint. The status of the first appearance in the request will be saved. This defaults to false.

        sync_tags : typing.Optional[bool]
            Whether this batch operation will replace all existing tags with tags in request.

        update_existing : typing.Optional[bool]
            Whether this batch operation will change existing members' subscription status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchSubscribeOrUnsubscribeListsResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.batch_subscribe_or_unsubscribe(
                list_id="list_id",
                members=[],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.batch_subscribe_or_unsubscribe(
            list_id,
            members=members,
            skip_merge_validation=skip_merge_validation,
            skip_duplicate_check=skip_duplicate_check,
            sync_tags=sync_tags,
            update_existing=update_existing,
            request_options=request_options,
        )
        return _response.data

    async def delete(self, list_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a list from your Mailchimp account. If you delete a list, you'll lose the list history—including subscriber activity, unsubscribes, complaints, and bounces. You’ll also lose subscribers’ email addresses, unless you exported and backed up your list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.delete(
                list_id="list_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete(list_id, request_options=request_options)
        return _response.data

    async def update(
        self,
        list_id: str,
        *,
        campaign_defaults: typing.Optional[UpdateListsRequestCampaignDefaults] = OMIT,
        contact: typing.Optional[UpdateListsRequestContact] = OMIT,
        double_optin: typing.Optional[bool] = OMIT,
        email_type_option: typing.Optional[bool] = OMIT,
        marketing_permissions: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        notify_on_subscribe: typing.Optional[str] = OMIT,
        notify_on_unsubscribe: typing.Optional[str] = OMIT,
        permission_reminder: typing.Optional[str] = OMIT,
        use_archive_bar: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubscriberList:
        """
        Update the settings for a specific list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        campaign_defaults : typing.Optional[UpdateListsRequestCampaignDefaults]
            [Default values for campaigns](https://mailchimp.com/help/edit-your-emails-subject-preview-text-from-name-or-from-email-address/) created for this list.

        contact : typing.Optional[UpdateListsRequestContact]
            [Contact information displayed in campaign footers](https://mailchimp.com/help/about-campaign-footers/) to comply with international spam laws.

        double_optin : typing.Optional[bool]
            Whether or not to require the subscriber to confirm subscription via email.

        email_type_option : typing.Optional[bool]
            Whether the list supports [multiple formats for emails](https://mailchimp.com/help/audience-settings-and-defaults/). When set to `true`, subscribers can choose whether they want to receive HTML or plain-text emails. When set to `false`, subscribers will receive HTML emails, with a plain-text alternative backup.

        marketing_permissions : typing.Optional[bool]
            Whether or not the list has marketing permissions (eg. GDPR) enabled.

        name : typing.Optional[str]
            The name of the list.

        notify_on_subscribe : typing.Optional[str]
            The email address to send [subscribe notifications](https://mailchimp.com/help/change-subscribe-and-unsubscribe-notifications/) to.

        notify_on_unsubscribe : typing.Optional[str]
            The email address to send [unsubscribe notifications](https://mailchimp.com/help/change-subscribe-and-unsubscribe-notifications/) to.

        permission_reminder : typing.Optional[str]
            The [permission reminder](https://mailchimp.com/help/edit-the-permission-reminder/) for the list.

        use_archive_bar : typing.Optional[bool]
            Whether campaigns for this list use the [Archive Bar](https://mailchimp.com/help/about-email-campaign-archives-and-pages/) in archives by default.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubscriberList


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.update(
                list_id="list_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update(
            list_id,
            campaign_defaults=campaign_defaults,
            contact=contact,
            double_optin=double_optin,
            email_type_option=email_type_option,
            marketing_permissions=marketing_permissions,
            name=name,
            notify_on_subscribe=notify_on_subscribe,
            notify_on_unsubscribe=notify_on_unsubscribe,
            permission_reminder=permission_reminder,
            use_archive_bar=use_archive_bar,
            request_options=request_options,
        )
        return _response.data

    async def list_abuse_reports(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[ListsAbuseReports, ListAbuseReportsListsResponse]:
        """
        Get all abuse reports for a specific list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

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
        AsyncPager[ListsAbuseReports, ListAbuseReportsListsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.lists.list_abuse_reports(
                list_id="list_id",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_abuse_reports(
            list_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )

    async def get_abuse_report(
        self,
        list_id: str,
        report_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListsAbuseReports:
        """
        Get details about a specific abuse report.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        report_id : str
            The id for the abuse report.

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
        ListsAbuseReports


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.get_abuse_report(
                list_id="list_id",
                report_id="report_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_abuse_report(
            list_id,
            report_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    async def list_activity(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[ListActivityListsResponseActivityItem, ListActivityListsResponse]:
        """
        Get up to the previous 180 days of daily detailed aggregated activity stats for a list, not including Automation activity.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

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
        AsyncPager[ListActivityListsResponseActivityItem, ListActivityListsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.lists.list_activity(
                list_id="list_id",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_activity(
            list_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )

    async def list_clients(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListClientsListsResponse:
        """
        Get a list of the top email clients based on user-agent strings.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListClientsListsResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.list_clients(
                list_id="list_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_clients(
            list_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def list_growth_history(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        sort_field: typing.Optional[ListGrowthHistoryListsRequestSortField] = None,
        sort_dir: typing.Optional[ListGrowthHistoryListsRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[GrowthHistory, ListGrowthHistoryListsResponse]:
        """
        Get a month-by-month summary of a specific list's growth activity.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        sort_field : typing.Optional[ListGrowthHistoryListsRequestSortField]
            Returns files sorted by the specified field.

        sort_dir : typing.Optional[ListGrowthHistoryListsRequestSortDir]
            Determines the order direction for sorted results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[GrowthHistory, ListGrowthHistoryListsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.lists.list_growth_history(
                list_id="list_id",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_growth_history(
            list_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            sort_field=sort_field,
            sort_dir=sort_dir,
            request_options=request_options,
        )

    async def get_growth_history(
        self,
        list_id: str,
        month: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GrowthHistory:
        """
        Get a summary of a specific list's growth activity for a specific month and year.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        month : str
            A specific month of list growth history.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GrowthHistory


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.get_growth_history(
                list_id="list_id",
                month="month",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_growth_history(
            list_id, month, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def list_interest_categories(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        type: typing.Optional[str] = None,
        sort_field: typing.Optional[ListInterestCategoriesListsRequestSortField] = None,
        sort_dir: typing.Optional[ListInterestCategoriesListsRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[InterestCategory, ListInterestCategoriesListsResponse]:
        """
        Get information about a list's interest categories.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        type : typing.Optional[str]
            Restrict results a type of interest group

        sort_field : typing.Optional[ListInterestCategoriesListsRequestSortField]
            Returns interest categories sorted by the specified field. Defaults to display_order.

        sort_dir : typing.Optional[ListInterestCategoriesListsRequestSortDir]
            Determines the order direction for sorted results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[InterestCategory, ListInterestCategoriesListsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.lists.list_interest_categories(
                list_id="list_id",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_interest_categories(
            list_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            type=type,
            sort_field=sort_field,
            sort_dir=sort_dir,
            request_options=request_options,
        )

    async def create_interest_category(
        self,
        list_id: str,
        *,
        title: str,
        type: CreateInterestCategoryListsRequestType,
        display_order: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InterestCategory:
        """
        Create a new interest category.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        title : str
            The text description of this category. This field appears on signup forms and is often phrased as a question.

        type : CreateInterestCategoryListsRequestType
            Determines how this category’s interests appear on signup forms.

        display_order : typing.Optional[int]
            The order that the categories are displayed in the list. Lower numbers display first.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InterestCategory


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.create_interest_category(
                list_id="list_id",
                title="title",
                type="checkboxes",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_interest_category(
            list_id, title=title, type=type, display_order=display_order, request_options=request_options
        )
        return _response.data

    async def get_interest_category(
        self,
        list_id: str,
        interest_category_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InterestCategory:
        """
        Get information about a specific interest category.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        interest_category_id : str
            The unique ID for the interest category.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InterestCategory


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.get_interest_category(
                list_id="list_id",
                interest_category_id="interest_category_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_interest_category(
            list_id, interest_category_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def delete_interest_category(
        self, list_id: str, interest_category_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a specific interest category.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        interest_category_id : str
            The unique ID for the interest category.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.delete_interest_category(
                list_id="list_id",
                interest_category_id="interest_category_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_interest_category(
            list_id, interest_category_id, request_options=request_options
        )
        return _response.data

    async def update_interest_category(
        self,
        list_id: str,
        interest_category_id: str,
        *,
        display_order: typing.Optional[int] = OMIT,
        title: typing.Optional[str] = OMIT,
        type: typing.Optional[UpdateInterestCategoryListsRequestType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InterestCategory:
        """
        Update a specific interest category.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        interest_category_id : str
            The unique ID for the interest category.

        display_order : typing.Optional[int]
            The order that the categories are displayed in the list. Lower numbers display first.

        title : typing.Optional[str]
            The text description of this category. This field appears on signup forms and is often phrased as a question.

        type : typing.Optional[UpdateInterestCategoryListsRequestType]
            Determines how this category’s interests appear on signup forms.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InterestCategory


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.update_interest_category(
                list_id="list_id",
                interest_category_id="interest_category_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_interest_category(
            list_id,
            interest_category_id,
            display_order=display_order,
            title=title,
            type=type,
            request_options=request_options,
        )
        return _response.data

    async def list_interest_category_interests(
        self,
        list_id: str,
        interest_category_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[Interest, ListInterestCategoryInterestsListsResponse]:
        """
        Get a list of this category's interests.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        interest_category_id : str
            The unique ID for the interest category.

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
        AsyncPager[Interest, ListInterestCategoryInterestsListsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.lists.list_interest_category_interests(
                list_id="list_id",
                interest_category_id="interest_category_id",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_interest_category_interests(
            list_id,
            interest_category_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )

    async def create_interest_category_interest(
        self,
        list_id: str,
        interest_category_id: str,
        *,
        name: str,
        display_order: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Interest:
        """
        Create a new interest or 'group name' for a specific category.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        interest_category_id : str
            The unique ID for the interest category.

        name : str
            The name of the interest. This can be shown publicly on a subscription form.

        display_order : typing.Optional[int]
            The display order for interests.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Interest


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.create_interest_category_interest(
                list_id="list_id",
                interest_category_id="interest_category_id",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_interest_category_interest(
            list_id, interest_category_id, name=name, display_order=display_order, request_options=request_options
        )
        return _response.data

    async def get_interest_category_interest(
        self,
        list_id: str,
        interest_category_id: str,
        interest_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Interest:
        """
        Get interests or 'group names' for a specific category.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        interest_category_id : str
            The unique ID for the interest category.

        interest_id : str
            The specific interest or 'group name'.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Interest


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.get_interest_category_interest(
                list_id="list_id",
                interest_category_id="interest_category_id",
                interest_id="interest_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_interest_category_interest(
            list_id,
            interest_category_id,
            interest_id,
            fields=fields,
            exclude_fields=exclude_fields,
            request_options=request_options,
        )
        return _response.data

    async def delete_interest_category_interest(
        self,
        list_id: str,
        interest_category_id: str,
        interest_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete interests or group names in a specific category.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        interest_category_id : str
            The unique ID for the interest category.

        interest_id : str
            The specific interest or 'group name'.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.delete_interest_category_interest(
                list_id="list_id",
                interest_category_id="interest_category_id",
                interest_id="interest_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_interest_category_interest(
            list_id, interest_category_id, interest_id, request_options=request_options
        )
        return _response.data

    async def update_interest_category_interest(
        self,
        list_id: str,
        interest_category_id: str,
        interest_id: str,
        *,
        display_order: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Interest:
        """
        Update interests or 'group names' for a specific category.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        interest_category_id : str
            The unique ID for the interest category.

        interest_id : str
            The specific interest or 'group name'.

        display_order : typing.Optional[int]
            The display order for interests.

        name : typing.Optional[str]
            The name of the interest. This can be shown publicly on a subscription form.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Interest


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.update_interest_category_interest(
                list_id="list_id",
                interest_category_id="interest_category_id",
                interest_id="interest_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_interest_category_interest(
            list_id,
            interest_category_id,
            interest_id,
            display_order=display_order,
            name=name,
            request_options=request_options,
        )
        return _response.data

    async def list_locations(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListLocationsListsResponse:
        """
        Get the locations (countries) that the list's subscribers have been tagged to based on geocoding their IP address.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListLocationsListsResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.list_locations(
                list_id="list_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_locations(
            list_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def list_members(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        email_type: typing.Optional[str] = None,
        status: typing.Optional[ListMembersListsRequestStatus] = None,
        since_timestamp_opt: typing.Optional[str] = None,
        before_timestamp_opt: typing.Optional[str] = None,
        since_last_changed: typing.Optional[str] = None,
        before_last_changed: typing.Optional[str] = None,
        unique_email_id: typing.Optional[str] = None,
        vip_only: typing.Optional[bool] = None,
        interest_category_id: typing.Optional[str] = None,
        interest_ids: typing.Optional[str] = None,
        interest_match: typing.Optional[ListMembersListsRequestInterestMatch] = None,
        sort_field: typing.Optional[ListMembersListsRequestSortField] = None,
        sort_dir: typing.Optional[ListMembersListsRequestSortDir] = None,
        since_last_campaign: typing.Optional[bool] = None,
        unsubscribed_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[ListMembers, ListMembersListsResponse]:
        """
        Get information about members in a specific Mailchimp list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        email_type : typing.Optional[str]
            The email type.

        status : typing.Optional[ListMembersListsRequestStatus]
            The subscriber's status.

        since_timestamp_opt : typing.Optional[str]
            Restrict results to subscribers who opted-in after the set timeframe. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        before_timestamp_opt : typing.Optional[str]
            Restrict results to subscribers who opted-in before the set timeframe. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        since_last_changed : typing.Optional[str]
            Restrict results to subscribers whose information changed after the set timeframe. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        before_last_changed : typing.Optional[str]
            Restrict results to subscribers whose information changed before the set timeframe. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        unique_email_id : typing.Optional[str]
            A unique identifier for the email address across all Mailchimp lists.

        vip_only : typing.Optional[bool]
            A filter to return only the list's VIP members. Passing `true` will restrict results to VIP list members, passing `false` will return all list members.

        interest_category_id : typing.Optional[str]
            The unique id for the interest category.

        interest_ids : typing.Optional[str]
            Used to filter list members by interests. Must be accompanied by interest_category_id and interest_match. The value must be a comma separated list of interest ids present for any supplied interest categories.

        interest_match : typing.Optional[ListMembersListsRequestInterestMatch]
            Used to filter list members by interests. Must be accompanied by interest_category_id and interest_ids. "any" will match a member with any of the interest supplied, "all" will only match members with every interest supplied, and "none" will match members without any of the interest supplied.

        sort_field : typing.Optional[ListMembersListsRequestSortField]
            Returns files sorted by the specified field.

        sort_dir : typing.Optional[ListMembersListsRequestSortDir]
            Determines the order direction for sorted results.

        since_last_campaign : typing.Optional[bool]
            Filter subscribers by those subscribed/unsubscribed/pending/cleaned since last email campaign send. Member status is required to use this filter.

        unsubscribed_since : typing.Optional[str]
            Filter subscribers by those unsubscribed since a specific date. Using any status other than unsubscribed with this filter will result in an error.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[ListMembers, ListMembersListsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.lists.list_members(
                list_id="list_id",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_members(
            list_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            email_type=email_type,
            status=status,
            since_timestamp_opt=since_timestamp_opt,
            before_timestamp_opt=before_timestamp_opt,
            since_last_changed=since_last_changed,
            before_last_changed=before_last_changed,
            unique_email_id=unique_email_id,
            vip_only=vip_only,
            interest_category_id=interest_category_id,
            interest_ids=interest_ids,
            interest_match=interest_match,
            sort_field=sort_field,
            sort_dir=sort_dir,
            since_last_campaign=since_last_campaign,
            unsubscribed_since=unsubscribed_since,
            request_options=request_options,
        )

    async def create_member(
        self,
        list_id: str,
        *,
        email_address: str,
        status: CreateMemberListsRequestStatus,
        skip_merge_validation: typing.Optional[bool] = None,
        email_type: typing.Optional[str] = OMIT,
        interests: typing.Optional[typing.Dict[str, bool]] = OMIT,
        ip_opt: typing.Optional[str] = OMIT,
        ip_signup: typing.Optional[str] = OMIT,
        language: typing.Optional[str] = OMIT,
        location: typing.Optional[CreateMemberListsRequestLocation] = OMIT,
        marketing_permissions: typing.Optional[
            typing.Sequence[CreateMemberListsRequestMarketingPermissionsItem]
        ] = OMIT,
        merge_fields: typing.Optional[typing.Dict[str, CreateMemberListsRequestMergeFieldsValue]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        timestamp_opt: typing.Optional[CreateMemberListsRequestTimestampOpt] = OMIT,
        timestamp_signup: typing.Optional[CreateMemberListsRequestTimestampSignup] = OMIT,
        vip: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListMembers:
        """
        Add a new member to the list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        email_address : str
            Email address for a subscriber.

        status : CreateMemberListsRequestStatus
            Subscriber's current status.

        skip_merge_validation : typing.Optional[bool]
            If skip_merge_validation is true, member data will be accepted without merge field values, even if the merge field is usually required. This defaults to false.

        email_type : typing.Optional[str]
            Type of email this member asked to get ('html' or 'text').

        interests : typing.Optional[typing.Dict[str, bool]]
            The key of this object's properties is the ID of the interest in question.

        ip_opt : typing.Optional[str]
            The IP address the subscriber used to confirm their opt-in status.

        ip_signup : typing.Optional[str]
            IP address the subscriber signed up from.

        language : typing.Optional[str]
            If set/detected, the [subscriber's language](https://mailchimp.com/help/view-and-edit-contact-languages/).

        location : typing.Optional[CreateMemberListsRequestLocation]
            Subscriber location information.

        marketing_permissions : typing.Optional[typing.Sequence[CreateMemberListsRequestMarketingPermissionsItem]]
            The marketing permissions for the subscriber.

        merge_fields : typing.Optional[typing.Dict[str, CreateMemberListsRequestMergeFieldsValue]]
            A dictionary of merge fields where the keys are the merge tags. See the [Merge Fields documentation](https://mailchimp.com/developer/marketing/docs/merge-fields/#structure) for more about the structure.

        tags : typing.Optional[typing.Sequence[str]]
            The tags that are associated with a member.

        timestamp_opt : typing.Optional[CreateMemberListsRequestTimestampOpt]

        timestamp_signup : typing.Optional[CreateMemberListsRequestTimestampSignup]

        vip : typing.Optional[bool]
            [VIP status](https://mailchimp.com/help/designate-and-send-to-vip-contacts/) for subscriber.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMembers


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.create_member(
                list_id="list_id",
                email_address="email_address",
                status="subscribed",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_member(
            list_id,
            email_address=email_address,
            status=status,
            skip_merge_validation=skip_merge_validation,
            email_type=email_type,
            interests=interests,
            ip_opt=ip_opt,
            ip_signup=ip_signup,
            language=language,
            location=location,
            marketing_permissions=marketing_permissions,
            merge_fields=merge_fields,
            tags=tags,
            timestamp_opt=timestamp_opt,
            timestamp_signup=timestamp_signup,
            vip=vip,
            request_options=request_options,
        )
        return _response.data

    async def get_member(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListMembers:
        """
        Get information about a specific list member, including a currently subscribed, unsubscribed, or bounced member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMembers


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.get_member(
                list_id="list_id",
                subscriber_hash="subscriber_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_member(
            list_id, subscriber_hash, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def upsert_member(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        email_address: str,
        skip_merge_validation: typing.Optional[bool] = None,
        email_type: typing.Optional[str] = OMIT,
        interests: typing.Optional[typing.Dict[str, bool]] = OMIT,
        ip_opt: typing.Optional[str] = OMIT,
        ip_signup: typing.Optional[str] = OMIT,
        language: typing.Optional[str] = OMIT,
        location: typing.Optional[UpsertMemberListsRequestLocation] = OMIT,
        marketing_permissions: typing.Optional[
            typing.Sequence[UpsertMemberListsRequestMarketingPermissionsItem]
        ] = OMIT,
        merge_fields: typing.Optional[typing.Dict[str, UpsertMemberListsRequestMergeFieldsValue]] = OMIT,
        status: typing.Optional[UpsertMemberListsRequestStatus] = OMIT,
        status_if_new: typing.Optional[UpsertMemberListsRequestStatusIfNew] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        timestamp_opt: typing.Optional[UpsertMemberListsRequestTimestampOpt] = OMIT,
        timestamp_signup: typing.Optional[UpsertMemberListsRequestTimestampSignup] = OMIT,
        vip: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListMembers:
        """
        Add or update a list member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        email_address : str
            Email address for a subscriber. This value is required only if the email address is not already present on the list.

        skip_merge_validation : typing.Optional[bool]
            If skip_merge_validation is true, member data will be accepted without merge field values, even if the merge field is usually required. This defaults to false.

        email_type : typing.Optional[str]
            Type of email this member asked to get ('html' or 'text').

        interests : typing.Optional[typing.Dict[str, bool]]
            The key of this object's properties is the ID of the interest in question.

        ip_opt : typing.Optional[str]
            The IP address the subscriber used to confirm their opt-in status.

        ip_signup : typing.Optional[str]
            IP address the subscriber signed up from.

        language : typing.Optional[str]
            If set/detected, the [subscriber's language](https://mailchimp.com/help/view-and-edit-contact-languages/).

        location : typing.Optional[UpsertMemberListsRequestLocation]
            Subscriber location information.

        marketing_permissions : typing.Optional[typing.Sequence[UpsertMemberListsRequestMarketingPermissionsItem]]
            The marketing permissions for the subscriber.

        merge_fields : typing.Optional[typing.Dict[str, UpsertMemberListsRequestMergeFieldsValue]]
            A dictionary of merge fields where the keys are the merge tags. See the [Merge Fields documentation](https://mailchimp.com/developer/marketing/docs/merge-fields/#structure) for more about the structure.

        status : typing.Optional[UpsertMemberListsRequestStatus]
            Subscriber's current status.

        status_if_new : typing.Optional[UpsertMemberListsRequestStatusIfNew]
            Subscriber's status. This value is required only if the email address is not already present on the list.

        tags : typing.Optional[typing.Sequence[str]]
            The tags that are associated with a member.

        timestamp_opt : typing.Optional[UpsertMemberListsRequestTimestampOpt]

        timestamp_signup : typing.Optional[UpsertMemberListsRequestTimestampSignup]

        vip : typing.Optional[bool]
            [VIP status](https://mailchimp.com/help/designate-and-send-to-vip-contacts/) for subscriber.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMembers


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.upsert_member(
                list_id="list_id",
                subscriber_hash="subscriber_hash",
                email_address="email_address",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upsert_member(
            list_id,
            subscriber_hash,
            email_address=email_address,
            skip_merge_validation=skip_merge_validation,
            email_type=email_type,
            interests=interests,
            ip_opt=ip_opt,
            ip_signup=ip_signup,
            language=language,
            location=location,
            marketing_permissions=marketing_permissions,
            merge_fields=merge_fields,
            status=status,
            status_if_new=status_if_new,
            tags=tags,
            timestamp_opt=timestamp_opt,
            timestamp_signup=timestamp_signup,
            vip=vip,
            request_options=request_options,
        )
        return _response.data

    async def delete_member(
        self, list_id: str, subscriber_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Archive a list member. To permanently delete, use the delete-permanent action.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.delete_member(
                list_id="list_id",
                subscriber_hash="subscriber_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_member(list_id, subscriber_hash, request_options=request_options)
        return _response.data

    async def update_member(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        skip_merge_validation: typing.Optional[bool] = None,
        email_address: typing.Optional[str] = OMIT,
        email_type: typing.Optional[str] = OMIT,
        interests: typing.Optional[typing.Dict[str, bool]] = OMIT,
        ip_opt: typing.Optional[str] = OMIT,
        ip_signup: typing.Optional[str] = OMIT,
        language: typing.Optional[str] = OMIT,
        location: typing.Optional[UpdateMemberListsRequestLocation] = OMIT,
        marketing_permissions: typing.Optional[
            typing.Sequence[UpdateMemberListsRequestMarketingPermissionsItem]
        ] = OMIT,
        merge_fields: typing.Optional[typing.Dict[str, UpdateMemberListsRequestMergeFieldsValue]] = OMIT,
        status: typing.Optional[UpdateMemberListsRequestStatus] = OMIT,
        timestamp_opt: typing.Optional[UpdateMemberListsRequestTimestampOpt] = OMIT,
        timestamp_signup: typing.Optional[UpdateMemberListsRequestTimestampSignup] = OMIT,
        vip: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListMembers:
        """
        Update information for a specific list member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        skip_merge_validation : typing.Optional[bool]
            If skip_merge_validation is true, member data will be accepted without merge field values, even if the merge field is usually required. This defaults to false.

        email_address : typing.Optional[str]
            Email address for a subscriber.

        email_type : typing.Optional[str]
            Type of email this member asked to get ('html' or 'text').

        interests : typing.Optional[typing.Dict[str, bool]]
            The key of this object's properties is the ID of the interest in question.

        ip_opt : typing.Optional[str]
            The IP address the subscriber used to confirm their opt-in status.

        ip_signup : typing.Optional[str]
            IP address the subscriber signed up from.

        language : typing.Optional[str]
            If set/detected, the [subscriber's language](https://mailchimp.com/help/view-and-edit-contact-languages/).

        location : typing.Optional[UpdateMemberListsRequestLocation]
            Subscriber location information.

        marketing_permissions : typing.Optional[typing.Sequence[UpdateMemberListsRequestMarketingPermissionsItem]]
            The marketing permissions for the subscriber.

        merge_fields : typing.Optional[typing.Dict[str, UpdateMemberListsRequestMergeFieldsValue]]
            A dictionary of merge fields where the keys are the merge tags. See the [Merge Fields documentation](https://mailchimp.com/developer/marketing/docs/merge-fields/#structure) for more about the structure.

        status : typing.Optional[UpdateMemberListsRequestStatus]
            Subscriber's current status.

        timestamp_opt : typing.Optional[UpdateMemberListsRequestTimestampOpt]

        timestamp_signup : typing.Optional[UpdateMemberListsRequestTimestampSignup]

        vip : typing.Optional[bool]
            [VIP status](https://mailchimp.com/help/designate-and-send-to-vip-contacts/) for subscriber.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMembers


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.update_member(
                list_id="list_id",
                subscriber_hash="subscriber_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_member(
            list_id,
            subscriber_hash,
            skip_merge_validation=skip_merge_validation,
            email_address=email_address,
            email_type=email_type,
            interests=interests,
            ip_opt=ip_opt,
            ip_signup=ip_signup,
            language=language,
            location=location,
            marketing_permissions=marketing_permissions,
            merge_fields=merge_fields,
            status=status,
            timestamp_opt=timestamp_opt,
            timestamp_signup=timestamp_signup,
            vip=vip,
            request_options=request_options,
        )
        return _response.data

    async def create_member_action_delete_permanent(
        self, list_id: str, subscriber_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete all personally identifiable information related to a list member, and remove them from a list. This will make it impossible to re-import the list member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.create_member_action_delete_permanent(
                list_id="list_id",
                subscriber_hash="subscriber_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_member_action_delete_permanent(
            list_id, subscriber_hash, request_options=request_options
        )
        return _response.data

    async def list_member_activity(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        action: typing.Optional[
            typing.Union[
                ListMemberActivityListsRequestActionItem, typing.Sequence[ListMemberActivityListsRequestActionItem]
            ]
        ] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListMemberActivityListsResponse:
        """
        Get the last 50 events of a member's activity on a specific list, including opens, clicks, and unsubscribes.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        action : typing.Optional[typing.Union[ListMemberActivityListsRequestActionItem, typing.Sequence[ListMemberActivityListsRequestActionItem]]]
            A comma seperated list of actions to return.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMemberActivityListsResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.list_member_activity(
                list_id="list_id",
                subscriber_hash="subscriber_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_member_activity(
            list_id,
            subscriber_hash,
            fields=fields,
            exclude_fields=exclude_fields,
            action=action,
            request_options=request_options,
        )
        return _response.data

    async def list_member_activity_feed(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        activity_filters: typing.Optional[
            typing.Union[
                ListMemberActivityFeedListsRequestActivityFiltersItem,
                typing.Sequence[ListMemberActivityFeedListsRequestActivityFiltersItem],
            ]
        ] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[typing.Any, ListMemberActivityFeedListsResponse]:
        """
        Get a member's activity on a specific list, including opens, clicks, and unsubscribes.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        activity_filters : typing.Optional[typing.Union[ListMemberActivityFeedListsRequestActivityFiltersItem, typing.Sequence[ListMemberActivityFeedListsRequestActivityFiltersItem]]]
            A comma-separated list of activity filters that correspond to a set of activity types, e.g "?activity_filters=open,bounce,click".

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[typing.Any, ListMemberActivityFeedListsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.lists.list_member_activity_feed(
                list_id="list_id",
                subscriber_hash="subscriber_hash",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_member_activity_feed(
            list_id,
            subscriber_hash,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            activity_filters=activity_filters,
            request_options=request_options,
        )

    async def list_member_events(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[ListMemberEventsListsResponseEventsItem, ListMemberEventsListsResponse]:
        """
        Get events for a contact.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[ListMemberEventsListsResponseEventsItem, ListMemberEventsListsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.lists.list_member_events(
                list_id="list_id",
                subscriber_hash="subscriber_hash",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_member_events(
            list_id,
            subscriber_hash,
            count=count,
            offset=offset,
            fields=fields,
            exclude_fields=exclude_fields,
            request_options=request_options,
        )

    async def create_member_event(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        name: str,
        is_syncing: typing.Optional[bool] = OMIT,
        occurred_at: typing.Optional[dt.datetime] = OMIT,
        properties: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add an event for a list member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        name : str
            The name for this type of event ('purchased', 'visited', etc). Must be 2-30 characters in length

        is_syncing : typing.Optional[bool]
            Events created with the is_syncing value set to `true` will not trigger automations.

        occurred_at : typing.Optional[dt.datetime]
            The date and time the event occurred in ISO 8601 format.

        properties : typing.Optional[typing.Dict[str, str]]
            An optional list of properties

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.create_member_event(
                list_id="list_id",
                subscriber_hash="subscriber_hash",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_member_event(
            list_id,
            subscriber_hash,
            name=name,
            is_syncing=is_syncing,
            occurred_at=occurred_at,
            properties=properties,
            request_options=request_options,
        )
        return _response.data

    async def list_member_goals(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListMemberGoalsListsResponse:
        """
        Get the last 50 Goal events for a member on a specific list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMemberGoalsListsResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.list_member_goals(
                list_id="list_id",
                subscriber_hash="subscriber_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_member_goals(
            list_id, subscriber_hash, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def list_member_notes(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        sort_field: typing.Optional[ListMemberNotesListsRequestSortField] = None,
        sort_dir: typing.Optional[ListMemberNotesListsRequestSortDir] = None,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[MemberNotes, ListMemberNotesListsResponse]:
        """
        Get recent notes for a specific list member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        sort_field : typing.Optional[ListMemberNotesListsRequestSortField]
            Returns notes sorted by the specified field.

        sort_dir : typing.Optional[ListMemberNotesListsRequestSortDir]
            Determines the order direction for sorted results.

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
        AsyncPager[MemberNotes, ListMemberNotesListsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.lists.list_member_notes(
                list_id="list_id",
                subscriber_hash="subscriber_hash",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_member_notes(
            list_id,
            subscriber_hash,
            sort_field=sort_field,
            sort_dir=sort_dir,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )

    async def create_member_note(
        self, list_id: str, subscriber_hash: str, *, note: str, request_options: typing.Optional[RequestOptions] = None
    ) -> MemberNotes:
        """
        Add a new note for a specific subscriber.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        note : str
            The content of the note. Note length is limited to 1,000 characters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemberNotes


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.create_member_note(
                list_id="list_id",
                subscriber_hash="subscriber_hash",
                note="note",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_member_note(
            list_id, subscriber_hash, note=note, request_options=request_options
        )
        return _response.data

    async def get_member_note(
        self,
        list_id: str,
        subscriber_hash: str,
        note_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemberNotes:
        """
        Get a specific note for a specific list member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        note_id : str
            The id for the note.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemberNotes


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.get_member_note(
                list_id="list_id",
                subscriber_hash="subscriber_hash",
                note_id="note_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_member_note(
            list_id,
            subscriber_hash,
            note_id,
            fields=fields,
            exclude_fields=exclude_fields,
            request_options=request_options,
        )
        return _response.data

    async def delete_member_note(
        self,
        list_id: str,
        subscriber_hash: str,
        note_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a specific note for a specific list member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        note_id : str
            The id for the note.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.delete_member_note(
                list_id="list_id",
                subscriber_hash="subscriber_hash",
                note_id="note_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_member_note(
            list_id, subscriber_hash, note_id, request_options=request_options
        )
        return _response.data

    async def update_member_note(
        self,
        list_id: str,
        subscriber_hash: str,
        note_id: str,
        *,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemberNotes:
        """
        Update a specific note for a specific list member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

        note_id : str
            The id for the note.

        note : typing.Optional[str]
            The content of the note. Note length is limited to 1,000 characters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemberNotes


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.update_member_note(
                list_id="list_id",
                subscriber_hash="subscriber_hash",
                note_id="note_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_member_note(
            list_id, subscriber_hash, note_id, note=note, request_options=request_options
        )
        return _response.data

    async def list_member_tags(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[ListMemberTagsListsResponseTagsItem, ListMemberTagsListsResponse]:
        """
        Get the tags on a list member.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address. This endpoint also accepts a list member's email address or contact_id.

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
        AsyncPager[ListMemberTagsListsResponseTagsItem, ListMemberTagsListsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.lists.list_member_tags(
                list_id="list_id",
                subscriber_hash="subscriber_hash",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_member_tags(
            list_id,
            subscriber_hash,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            request_options=request_options,
        )

    async def create_member_tag(
        self,
        list_id: str,
        subscriber_hash: str,
        *,
        tags: typing.Sequence[CreateMemberTagListsRequestTagsItem],
        is_syncing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add or remove tags from a list member. If a tag that does not exist is passed in and set as 'active', a new tag will be created.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        tags : typing.Sequence[CreateMemberTagListsRequestTagsItem]
            A list of tags assigned to the list member.

        is_syncing : typing.Optional[bool]
            When is_syncing is true, automations based on the tags in the request will not fire

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient
        from mailchimp_marketing.lists import CreateMemberTagListsRequestTagsItem

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.create_member_tag(
                list_id="list_id",
                subscriber_hash="subscriber_hash",
                tags=[
                    CreateMemberTagListsRequestTagsItem(
                        name="name",
                        status="inactive",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_member_tag(
            list_id, subscriber_hash, tags=tags, is_syncing=is_syncing, request_options=request_options
        )
        return _response.data

    async def list_merge_fields(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        type: typing.Optional[str] = None,
        required: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[MergeField, ListMergeFieldsListsResponse]:
        """
        Get a list of all merge fields for an audience.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        type : typing.Optional[str]
            The merge field type.

        required : typing.Optional[bool]
            Whether it's a required merge field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[MergeField, ListMergeFieldsListsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.lists.list_merge_fields(
                list_id="list_id",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_merge_fields(
            list_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            type=type,
            required=required,
            request_options=request_options,
        )

    async def create_merge_field(
        self,
        list_id: str,
        *,
        name: str,
        type: CreateMergeFieldListsRequestType,
        default_value: typing.Optional[str] = OMIT,
        display_order: typing.Optional[int] = OMIT,
        help_text: typing.Optional[str] = OMIT,
        options: typing.Optional[CreateMergeFieldListsRequestOptions] = OMIT,
        public: typing.Optional[bool] = OMIT,
        required: typing.Optional[bool] = OMIT,
        tag: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MergeField:
        """
        Add a new merge field for a specific audience.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        name : str
            The name of the merge field (audience field).

        type : CreateMergeFieldListsRequestType
            The [type](https://mailchimp.com/developer/marketing/docs/merge-fields/#structure) for the merge field.

        default_value : typing.Optional[str]
            The default value for the merge field if `null`.

        display_order : typing.Optional[int]
            The order that the merge field displays on the list signup form.

        help_text : typing.Optional[str]
            Extra text to help the subscriber fill out the form.

        options : typing.Optional[CreateMergeFieldListsRequestOptions]
            Extra options for some merge field types.

        public : typing.Optional[bool]
            Whether the merge field is displayed on the signup form.

        required : typing.Optional[bool]
            Whether the merge field is required to import a contact.

        tag : typing.Optional[str]
            The merge tag used for Mailchimp campaigns and [adding contact information](https://mailchimp.com/developer/marketing/docs/merge-fields/#add-merge-data-to-contacts).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MergeField


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.create_merge_field(
                list_id="list_id",
                name="name",
                type="text",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_merge_field(
            list_id,
            name=name,
            type=type,
            default_value=default_value,
            display_order=display_order,
            help_text=help_text,
            options=options,
            public=public,
            required=required,
            tag=tag,
            request_options=request_options,
        )
        return _response.data

    async def get_merge_field(
        self,
        list_id: str,
        merge_id: str,
        *,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MergeField:
        """
        Get information about a specific merge field.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        merge_id : str
            The id for the merge field.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MergeField


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.get_merge_field(
                list_id="list_id",
                merge_id="merge_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_merge_field(
            list_id, merge_id, exclude_fields=exclude_fields, fields=fields, request_options=request_options
        )
        return _response.data

    async def delete_merge_field(
        self, list_id: str, merge_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a specific merge field.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        merge_id : str
            The id for the merge field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.delete_merge_field(
                list_id="list_id",
                merge_id="merge_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_merge_field(list_id, merge_id, request_options=request_options)
        return _response.data

    async def update_merge_field(
        self,
        list_id: str,
        merge_id: str,
        *,
        default_value: typing.Optional[str] = OMIT,
        display_order: typing.Optional[int] = OMIT,
        help_text: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        options: typing.Optional[UpdateMergeFieldListsRequestOptions] = OMIT,
        public: typing.Optional[bool] = OMIT,
        required: typing.Optional[bool] = OMIT,
        tag: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MergeField:
        """
        Update a specific merge field.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        merge_id : str
            The id for the merge field.

        default_value : typing.Optional[str]
            The default value for the merge field if `null`.

        display_order : typing.Optional[int]
            The order that the merge field displays on the list signup form.

        help_text : typing.Optional[str]
            Extra text to help the subscriber fill out the form.

        name : typing.Optional[str]
            The name of the merge field (audience field).

        options : typing.Optional[UpdateMergeFieldListsRequestOptions]
            Extra options for some merge field types.

        public : typing.Optional[bool]
            Whether the merge field is displayed on the signup form.

        required : typing.Optional[bool]
            Whether the merge field is required to import a contact.

        tag : typing.Optional[str]
            The merge tag used for Mailchimp campaigns and [adding contact information](https://mailchimp.com/developer/marketing/docs/merge-fields/#add-merge-data-to-contacts).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MergeField


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.update_merge_field(
                list_id="list_id",
                merge_id="merge_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_merge_field(
            list_id,
            merge_id,
            default_value=default_value,
            display_order=display_order,
            help_text=help_text,
            name=name,
            options=options,
            public=public,
            required=required,
            tag=tag,
            request_options=request_options,
        )
        return _response.data

    async def list_segments(
        self,
        list_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        type: typing.Optional[str] = None,
        since_created_at: typing.Optional[str] = None,
        before_created_at: typing.Optional[str] = None,
        include_cleaned: typing.Optional[bool] = None,
        include_transactional: typing.Optional[bool] = None,
        include_unsubscribed: typing.Optional[bool] = None,
        since_updated_at: typing.Optional[str] = None,
        before_updated_at: typing.Optional[str] = None,
        exclude_type: typing.Optional[ListSegmentsListsRequestExcludeType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[List, ListSegmentsListsResponse]:
        """
        Get information about all available segments for a specific list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        type : typing.Optional[str]
            Limit results based on segment type.

        since_created_at : typing.Optional[str]
            Restrict results to segments created after the set time. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        before_created_at : typing.Optional[str]
            Restrict results to segments created before the set time. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        include_cleaned : typing.Optional[bool]
            Include cleaned members in response

        include_transactional : typing.Optional[bool]
            Include transactional members in response

        include_unsubscribed : typing.Optional[bool]
            Include unsubscribed members in response

        since_updated_at : typing.Optional[str]
            Restrict results to segments update after the set time. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        before_updated_at : typing.Optional[str]
            Restrict results to segments update before the set time. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        exclude_type : typing.Optional[ListSegmentsListsRequestExcludeType]
            Exclude results based on segment type. For example, use `exclude_type=static` to exclude tags from the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[List, ListSegmentsListsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.lists.list_segments(
                list_id="list_id",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_segments(
            list_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            type=type,
            since_created_at=since_created_at,
            before_created_at=before_created_at,
            include_cleaned=include_cleaned,
            include_transactional=include_transactional,
            include_unsubscribed=include_unsubscribed,
            since_updated_at=since_updated_at,
            before_updated_at=before_updated_at,
            exclude_type=exclude_type,
            request_options=request_options,
        )

    async def create_segment(
        self,
        list_id: str,
        *,
        name: str,
        options: typing.Optional[CreateSegmentListsRequestOptions] = OMIT,
        static_segment: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> List:
        """
        Create a new segment in a specific list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        name : str
            The name of the segment.

        options : typing.Optional[CreateSegmentListsRequestOptions]
            The [conditions of the segment](https://mailchimp.com/help/save-and-manage-segments/). Static and fuzzy segments don't have conditions.

        static_segment : typing.Optional[typing.Sequence[str]]
            An array of emails to be used for a static segment. Any emails provided that are not present on the list will be ignored. Passing an empty array will create a static segment without any subscribers. This field cannot be provided with the options field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        List


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.create_segment(
                list_id="list_id",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_segment(
            list_id, name=name, options=options, static_segment=static_segment, request_options=request_options
        )
        return _response.data

    async def get_segment(
        self,
        list_id: str,
        segment_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        include_cleaned: typing.Optional[bool] = None,
        include_transactional: typing.Optional[bool] = None,
        include_unsubscribed: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> List:
        """
        Get information about a specific segment.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        segment_id : str
            The unique id for the segment.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        include_cleaned : typing.Optional[bool]
            Include cleaned members in response

        include_transactional : typing.Optional[bool]
            Include transactional members in response

        include_unsubscribed : typing.Optional[bool]
            Include unsubscribed members in response

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        List


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.get_segment(
                list_id="list_id",
                segment_id="segment_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_segment(
            list_id,
            segment_id,
            fields=fields,
            exclude_fields=exclude_fields,
            include_cleaned=include_cleaned,
            include_transactional=include_transactional,
            include_unsubscribed=include_unsubscribed,
            request_options=request_options,
        )
        return _response.data

    async def batch_add_or_remove_members(
        self,
        list_id: str,
        segment_id: str,
        *,
        members_to_add: typing.Optional[typing.Sequence[str]] = OMIT,
        members_to_remove: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchAddOrRemoveMembersListsResponse:
        """
        Batch add/remove list members to static segment

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        segment_id : str
            The unique id for the segment.

        members_to_add : typing.Optional[typing.Sequence[str]]
            An array of emails to be used for a static segment. Any emails provided that are not present on the list will be ignored. A maximum of 500 members can be sent.

        members_to_remove : typing.Optional[typing.Sequence[str]]
            An array of emails to be used for a static segment. Any emails provided that are not present on the list will be ignored. A maximum of 500 members can be sent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchAddOrRemoveMembersListsResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.batch_add_or_remove_members(
                list_id="list_id",
                segment_id="segment_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.batch_add_or_remove_members(
            list_id,
            segment_id,
            members_to_add=members_to_add,
            members_to_remove=members_to_remove,
            request_options=request_options,
        )
        return _response.data

    async def delete_segment(
        self, list_id: str, segment_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a specific segment in a list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        segment_id : str
            The unique id for the segment.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.delete_segment(
                list_id="list_id",
                segment_id="segment_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_segment(list_id, segment_id, request_options=request_options)
        return _response.data

    async def update_segment(
        self,
        list_id: str,
        segment_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        options: typing.Optional[UpdateSegmentListsRequestOptions] = OMIT,
        static_segment: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> List:
        """
        Update a specific segment in a list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        segment_id : str
            The unique id for the segment.

        name : typing.Optional[str]
            The name of the segment.

        options : typing.Optional[UpdateSegmentListsRequestOptions]
            The [conditions of the segment](https://mailchimp.com/help/save-and-manage-segments/). Static and fuzzy segments don't have conditions.

        static_segment : typing.Optional[typing.Sequence[str]]
            An array of emails to be used for a static segment. Any emails provided that are not present on the list will be ignored. Passing an empty array for an existing static segment will reset that segment and remove all members. This field cannot be provided with the `options` field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        List


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.update_segment(
                list_id="list_id",
                segment_id="segment_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_segment(
            list_id,
            segment_id,
            name=name,
            options=options,
            static_segment=static_segment,
            request_options=request_options,
        )
        return _response.data

    async def list_segment_members(
        self,
        list_id: str,
        segment_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        include_cleaned: typing.Optional[bool] = None,
        include_transactional: typing.Optional[bool] = None,
        include_unsubscribed: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[ListsSegmentsMembers, ListSegmentMembersListsResponse]:
        """
        Get information about members in a saved segment.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        segment_id : str
            The unique id for the segment.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        include_cleaned : typing.Optional[bool]
            Include cleaned members in response

        include_transactional : typing.Optional[bool]
            Include transactional members in response

        include_unsubscribed : typing.Optional[bool]
            Include unsubscribed members in response

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[ListsSegmentsMembers, ListSegmentMembersListsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.lists.list_segment_members(
                list_id="list_id",
                segment_id="segment_id",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_segment_members(
            list_id,
            segment_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            include_cleaned=include_cleaned,
            include_transactional=include_transactional,
            include_unsubscribed=include_unsubscribed,
            request_options=request_options,
        )

    async def create_segment_member(
        self,
        list_id: str,
        segment_id: str,
        *,
        email_address: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListsSegmentsMembers:
        """
        Add a member to a static segment.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        segment_id : str
            The unique id for the segment.

        email_address : str
            Email address for a subscriber.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListsSegmentsMembers


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.create_segment_member(
                list_id="list_id",
                segment_id="segment_id",
                email_address="email_address",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_segment_member(
            list_id, segment_id, email_address=email_address, request_options=request_options
        )
        return _response.data

    async def delete_segment_member(
        self,
        list_id: str,
        segment_id: str,
        subscriber_hash: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Remove a member from the specified static segment.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        segment_id : str
            The unique id for the segment.

        subscriber_hash : str
            The MD5 hash of the lowercase version of the list member's email address.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.delete_segment_member(
                list_id="list_id",
                segment_id="segment_id",
                subscriber_hash="subscriber_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_segment_member(
            list_id, segment_id, subscriber_hash, request_options=request_options
        )
        return _response.data

    async def list_signup_forms(
        self, list_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListSignupFormsListsResponse:
        """
        Get signup forms for a specific list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListSignupFormsListsResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.list_signup_forms(
                list_id="list_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_signup_forms(list_id, request_options=request_options)
        return _response.data

    async def create_signup_form(
        self,
        list_id: str,
        *,
        contents: typing.Optional[typing.Sequence[CreateSignupFormListsRequestContentsItem]] = OMIT,
        header: typing.Optional[CreateSignupFormListsRequestHeader] = OMIT,
        styles: typing.Optional[typing.Sequence[CreateSignupFormListsRequestStylesItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignupForm:
        """
        Customize a list's default signup form.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        contents : typing.Optional[typing.Sequence[CreateSignupFormListsRequestContentsItem]]
            The signup form body content.

        header : typing.Optional[CreateSignupFormListsRequestHeader]
            Options for customizing your signup form header.

        styles : typing.Optional[typing.Sequence[CreateSignupFormListsRequestStylesItem]]
            An array of objects, each representing an element style for the signup form.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignupForm


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.create_signup_form(
                list_id="list_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_signup_form(
            list_id, contents=contents, header=header, styles=styles, request_options=request_options
        )
        return _response.data

    async def list_surveys(
        self, list_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get information about all available surveys for a specific list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.list_surveys(
                list_id="list_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_surveys(list_id, request_options=request_options)
        return _response.data

    async def create_survey(
        self,
        list_id: str,
        *,
        title: typing.Optional[str] = OMIT,
        sections: typing.Optional[typing.Sequence[SurveySectionRequest]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Create a draft survey for an audience.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        title : typing.Optional[str]
            The title of the survey.

        sections : typing.Optional[typing.Sequence[SurveySectionRequest]]
            Initial survey sections.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Survey created.

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.create_survey(
                list_id="list_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_survey(
            list_id, title=title, sections=sections, request_options=request_options
        )
        return _response.data

    async def get_survey(
        self, list_id: str, survey_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get details about a specific survey.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        survey_id : str
            The ID of the survey.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.get_survey(
                list_id="list_id",
                survey_id="survey_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_survey(list_id, survey_id, request_options=request_options)
        return _response.data

    async def delete_survey(
        self, list_id: str, survey_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a survey.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        survey_id : str
            The ID of the survey.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.delete_survey(
                list_id="list_id",
                survey_id="survey_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_survey(list_id, survey_id, request_options=request_options)
        return _response.data

    async def update_survey(
        self,
        list_id: str,
        survey_id: str,
        *,
        title: typing.Optional[str] = OMIT,
        is_piped_to_inbox: typing.Optional[bool] = OMIT,
        sections: typing.Optional[typing.Sequence[SurveySectionRequest]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Update a survey. When sections is provided, send the complete section list in display order. Any existing section not included is deleted.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        survey_id : str
            The ID of the survey.

        title : typing.Optional[str]
            The title of the survey.

        is_piped_to_inbox : typing.Optional[bool]
            Whether responses are sent to Mailchimp Inbox.

        sections : typing.Optional[typing.Sequence[SurveySectionRequest]]
            The complete survey section list in display order. On update, sections omitted from this array are deleted. Include section id to update an existing section; omit section id to add a new section.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Survey updated.

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.update_survey(
                list_id="list_id",
                survey_id="survey_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_survey(
            list_id,
            survey_id,
            title=title,
            is_piped_to_inbox=is_piped_to_inbox,
            sections=sections,
            request_options=request_options,
        )
        return _response.data

    async def create_list_survey_action_replicate(
        self,
        list_id_path_param: str,
        survey_id: str,
        *,
        title: typing.Optional[str] = OMIT,
        list_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Replicate a survey.

        Parameters
        ----------
        list_id_path_param : str
            The unique ID for the list.

        survey_id : str
            The ID of the survey.

        title : typing.Optional[str]
            The title for the replicated survey.

        list_id : typing.Optional[str]
            The unique ID of the audience for the replicated survey. Defaults to the source survey audience.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Survey replicated.

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.create_list_survey_action_replicate(
                list_id_path_param="list_id",
                survey_id="survey_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_list_survey_action_replicate(
            list_id_path_param, survey_id, title=title, list_id=list_id, request_options=request_options
        )
        return _response.data

    async def list_tag_search(
        self,
        list_id: str,
        *,
        name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListTagSearchListsResponse:
        """
        Search for tags on a list by name. If no name is provided, will return all tags on the list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        name : typing.Optional[str]
            The search query used to filter tags.  The search query will be compared to each tag as a prefix, so all tags that have a name starting with this field will be returned.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListTagSearchListsResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.list_tag_search(
                list_id="list_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tag_search(list_id, name=name, request_options=request_options)
        return _response.data

    async def list_webhooks(
        self, list_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListWebhooksListsResponse:
        """
        Get information about all webhooks for a specific list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListWebhooksListsResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.list_webhooks(
                list_id="list_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_webhooks(list_id, request_options=request_options)
        return _response.data

    async def create_webhook(
        self,
        list_id: str,
        *,
        events: typing.Optional[AddWebhookEvents] = OMIT,
        sources: typing.Optional[AddWebhookSources] = OMIT,
        url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateWebhookListsResponse:
        """
        Create a new webhook for a specific list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        events : typing.Optional[AddWebhookEvents]
            The events that can trigger the webhook and whether they are enabled.

        sources : typing.Optional[AddWebhookSources]
            The possible sources of any events that can trigger the webhook and whether they are enabled.

        url : typing.Optional[str]
            A valid URL for the Webhook.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateWebhookListsResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.create_webhook(
                list_id="list_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_webhook(
            list_id, events=events, sources=sources, url=url, request_options=request_options
        )
        return _response.data

    async def get_webhook(
        self, list_id: str, webhook_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListWebhooks:
        """
        Get information about a specific webhook.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        webhook_id : str
            The webhook's id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListWebhooks


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.get_webhook(
                list_id="list_id",
                webhook_id="webhook_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_webhook(list_id, webhook_id, request_options=request_options)
        return _response.data

    async def delete_webhook(
        self, list_id: str, webhook_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a specific webhook in a list.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        webhook_id : str
            The webhook's id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.delete_webhook(
                list_id="list_id",
                webhook_id="webhook_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_webhook(list_id, webhook_id, request_options=request_options)
        return _response.data

    async def update_webhook(
        self,
        list_id: str,
        webhook_id: str,
        *,
        events: typing.Optional[AddWebhookEvents] = OMIT,
        sources: typing.Optional[AddWebhookSources] = OMIT,
        url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListWebhooks:
        """
        Update the settings for an existing webhook.

        Parameters
        ----------
        list_id : str
            The unique ID for the list.

        webhook_id : str
            The webhook's id.

        events : typing.Optional[AddWebhookEvents]
            The events that can trigger the webhook and whether they are enabled.

        sources : typing.Optional[AddWebhookSources]
            The possible sources of any events that can trigger the webhook and whether they are enabled.

        url : typing.Optional[str]
            A valid URL for the Webhook.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListWebhooks


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lists.update_webhook(
                list_id="list_id",
                webhook_id="webhook_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_webhook(
            list_id, webhook_id, events=events, sources=sources, url=url, request_options=request_options
        )
        return _response.data
