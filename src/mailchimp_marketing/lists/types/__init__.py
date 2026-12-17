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
    from .batch_add_or_remove_members_lists_response import BatchAddOrRemoveMembersListsResponse
    from .batch_add_or_remove_members_lists_response_errors_item import BatchAddOrRemoveMembersListsResponseErrorsItem
    from .batch_add_or_remove_members_lists_response_links_item import BatchAddOrRemoveMembersListsResponseLinksItem
    from .batch_add_or_remove_members_lists_response_links_item_method import (
        BatchAddOrRemoveMembersListsResponseLinksItemMethod,
    )
    from .batch_subscribe_or_unsubscribe_lists_request_members_item import (
        BatchSubscribeOrUnsubscribeListsRequestMembersItem,
    )
    from .batch_subscribe_or_unsubscribe_lists_request_members_item_status import (
        BatchSubscribeOrUnsubscribeListsRequestMembersItemStatus,
    )
    from .batch_subscribe_or_unsubscribe_lists_request_members_item_status_if_new import (
        BatchSubscribeOrUnsubscribeListsRequestMembersItemStatusIfNew,
    )
    from .batch_subscribe_or_unsubscribe_lists_request_members_item_timestamp_opt import (
        BatchSubscribeOrUnsubscribeListsRequestMembersItemTimestampOpt,
    )
    from .batch_subscribe_or_unsubscribe_lists_request_members_item_timestamp_opt_one import (
        BatchSubscribeOrUnsubscribeListsRequestMembersItemTimestampOptOne,
    )
    from .batch_subscribe_or_unsubscribe_lists_request_members_item_timestamp_signup import (
        BatchSubscribeOrUnsubscribeListsRequestMembersItemTimestampSignup,
    )
    from .batch_subscribe_or_unsubscribe_lists_request_members_item_timestamp_signup_one import (
        BatchSubscribeOrUnsubscribeListsRequestMembersItemTimestampSignupOne,
    )
    from .batch_subscribe_or_unsubscribe_lists_response import BatchSubscribeOrUnsubscribeListsResponse
    from .batch_subscribe_or_unsubscribe_lists_response_errors_item import (
        BatchSubscribeOrUnsubscribeListsResponseErrorsItem,
    )
    from .batch_subscribe_or_unsubscribe_lists_response_errors_item_error_code import (
        BatchSubscribeOrUnsubscribeListsResponseErrorsItemErrorCode,
    )
    from .batch_subscribe_or_unsubscribe_lists_response_links_item import (
        BatchSubscribeOrUnsubscribeListsResponseLinksItem,
    )
    from .batch_subscribe_or_unsubscribe_lists_response_links_item_method import (
        BatchSubscribeOrUnsubscribeListsResponseLinksItemMethod,
    )
    from .create_interest_category_lists_request_type import CreateInterestCategoryListsRequestType
    from .create_lists_request_campaign_defaults import CreateListsRequestCampaignDefaults
    from .create_lists_request_contact import CreateListsRequestContact
    from .create_member_lists_request_location import CreateMemberListsRequestLocation
    from .create_member_lists_request_location_latitude import CreateMemberListsRequestLocationLatitude
    from .create_member_lists_request_location_longitude import CreateMemberListsRequestLocationLongitude
    from .create_member_lists_request_marketing_permissions_item import CreateMemberListsRequestMarketingPermissionsItem
    from .create_member_lists_request_merge_fields_value import CreateMemberListsRequestMergeFieldsValue
    from .create_member_lists_request_merge_fields_value_addr1 import CreateMemberListsRequestMergeFieldsValueAddr1
    from .create_member_lists_request_status import CreateMemberListsRequestStatus
    from .create_member_lists_request_timestamp_opt import CreateMemberListsRequestTimestampOpt
    from .create_member_lists_request_timestamp_opt_one import CreateMemberListsRequestTimestampOptOne
    from .create_member_lists_request_timestamp_signup import CreateMemberListsRequestTimestampSignup
    from .create_member_lists_request_timestamp_signup_one import CreateMemberListsRequestTimestampSignupOne
    from .create_member_tag_lists_request_tags_item import CreateMemberTagListsRequestTagsItem
    from .create_member_tag_lists_request_tags_item_status import CreateMemberTagListsRequestTagsItemStatus
    from .create_merge_field_lists_request_options import CreateMergeFieldListsRequestOptions
    from .create_merge_field_lists_request_type import CreateMergeFieldListsRequestType
    from .create_segment_lists_request_options import CreateSegmentListsRequestOptions
    from .create_segment_lists_request_options_match import CreateSegmentListsRequestOptionsMatch
    from .create_signup_form_lists_request_contents_item import CreateSignupFormListsRequestContentsItem
    from .create_signup_form_lists_request_contents_item_section import CreateSignupFormListsRequestContentsItemSection
    from .create_signup_form_lists_request_header import CreateSignupFormListsRequestHeader
    from .create_signup_form_lists_request_header_image_align import CreateSignupFormListsRequestHeaderImageAlign
    from .create_signup_form_lists_request_header_image_border_style import (
        CreateSignupFormListsRequestHeaderImageBorderStyle,
    )
    from .create_signup_form_lists_request_header_image_target import CreateSignupFormListsRequestHeaderImageTarget
    from .create_signup_form_lists_request_styles_item import CreateSignupFormListsRequestStylesItem
    from .create_signup_form_lists_request_styles_item_options_item import (
        CreateSignupFormListsRequestStylesItemOptionsItem,
    )
    from .create_signup_form_lists_request_styles_item_selector import CreateSignupFormListsRequestStylesItemSelector
    from .create_webhook_lists_response import CreateWebhookListsResponse
    from .list_abuse_reports_lists_response import ListAbuseReportsListsResponse
    from .list_abuse_reports_lists_response_links_item import ListAbuseReportsListsResponseLinksItem
    from .list_abuse_reports_lists_response_links_item_method import ListAbuseReportsListsResponseLinksItemMethod
    from .list_activity_lists_response import ListActivityListsResponse
    from .list_activity_lists_response_activity_item import ListActivityListsResponseActivityItem
    from .list_activity_lists_response_activity_item_links_item import ListActivityListsResponseActivityItemLinksItem
    from .list_activity_lists_response_activity_item_links_item_method import (
        ListActivityListsResponseActivityItemLinksItemMethod,
    )
    from .list_activity_lists_response_links_item import ListActivityListsResponseLinksItem
    from .list_activity_lists_response_links_item_method import ListActivityListsResponseLinksItemMethod
    from .list_clients_lists_response import ListClientsListsResponse
    from .list_clients_lists_response_clients_item import ListClientsListsResponseClientsItem
    from .list_clients_lists_response_links_item import ListClientsListsResponseLinksItem
    from .list_clients_lists_response_links_item_method import ListClientsListsResponseLinksItemMethod
    from .list_growth_history_lists_request_sort_dir import ListGrowthHistoryListsRequestSortDir
    from .list_growth_history_lists_request_sort_field import ListGrowthHistoryListsRequestSortField
    from .list_growth_history_lists_response import ListGrowthHistoryListsResponse
    from .list_growth_history_lists_response_links_item import ListGrowthHistoryListsResponseLinksItem
    from .list_growth_history_lists_response_links_item_method import ListGrowthHistoryListsResponseLinksItemMethod
    from .list_interest_categories_lists_request_sort_dir import ListInterestCategoriesListsRequestSortDir
    from .list_interest_categories_lists_request_sort_field import ListInterestCategoriesListsRequestSortField
    from .list_interest_categories_lists_response import ListInterestCategoriesListsResponse
    from .list_interest_categories_lists_response_links_item import ListInterestCategoriesListsResponseLinksItem
    from .list_interest_categories_lists_response_links_item_method import (
        ListInterestCategoriesListsResponseLinksItemMethod,
    )
    from .list_interest_category_interests_lists_response import ListInterestCategoryInterestsListsResponse
    from .list_interest_category_interests_lists_response_links_item import (
        ListInterestCategoryInterestsListsResponseLinksItem,
    )
    from .list_interest_category_interests_lists_response_links_item_method import (
        ListInterestCategoryInterestsListsResponseLinksItemMethod,
    )
    from .list_lists_request_sort_dir import ListListsRequestSortDir
    from .list_lists_request_sort_field import ListListsRequestSortField
    from .list_lists_response import ListListsResponse
    from .list_lists_response_constraints import ListListsResponseConstraints
    from .list_lists_response_links_item import ListListsResponseLinksItem
    from .list_lists_response_links_item_method import ListListsResponseLinksItemMethod
    from .list_locations_lists_response import ListLocationsListsResponse
    from .list_locations_lists_response_links_item import ListLocationsListsResponseLinksItem
    from .list_locations_lists_response_links_item_method import ListLocationsListsResponseLinksItemMethod
    from .list_locations_lists_response_locations_item import ListLocationsListsResponseLocationsItem
    from .list_member_activity_feed_lists_request_activity_filters_item import (
        ListMemberActivityFeedListsRequestActivityFiltersItem,
    )
    from .list_member_activity_feed_lists_response import ListMemberActivityFeedListsResponse
    from .list_member_activity_feed_lists_response_links_item import ListMemberActivityFeedListsResponseLinksItem
    from .list_member_activity_feed_lists_response_links_item_method import (
        ListMemberActivityFeedListsResponseLinksItemMethod,
    )
    from .list_member_activity_lists_request_action_item import ListMemberActivityListsRequestActionItem
    from .list_member_activity_lists_response import ListMemberActivityListsResponse
    from .list_member_activity_lists_response_activity_item import ListMemberActivityListsResponseActivityItem
    from .list_member_activity_lists_response_links_item import ListMemberActivityListsResponseLinksItem
    from .list_member_activity_lists_response_links_item_method import ListMemberActivityListsResponseLinksItemMethod
    from .list_member_events_lists_response import ListMemberEventsListsResponse
    from .list_member_events_lists_response_events_item import ListMemberEventsListsResponseEventsItem
    from .list_member_events_lists_response_links_item import ListMemberEventsListsResponseLinksItem
    from .list_member_events_lists_response_links_item_method import ListMemberEventsListsResponseLinksItemMethod
    from .list_member_goals_lists_response import ListMemberGoalsListsResponse
    from .list_member_goals_lists_response_goals_item import ListMemberGoalsListsResponseGoalsItem
    from .list_member_goals_lists_response_links_item import ListMemberGoalsListsResponseLinksItem
    from .list_member_goals_lists_response_links_item_method import ListMemberGoalsListsResponseLinksItemMethod
    from .list_member_notes_lists_request_sort_dir import ListMemberNotesListsRequestSortDir
    from .list_member_notes_lists_request_sort_field import ListMemberNotesListsRequestSortField
    from .list_member_notes_lists_response import ListMemberNotesListsResponse
    from .list_member_notes_lists_response_links_item import ListMemberNotesListsResponseLinksItem
    from .list_member_notes_lists_response_links_item_method import ListMemberNotesListsResponseLinksItemMethod
    from .list_member_tags_lists_response import ListMemberTagsListsResponse
    from .list_member_tags_lists_response_links_item import ListMemberTagsListsResponseLinksItem
    from .list_member_tags_lists_response_links_item_method import ListMemberTagsListsResponseLinksItemMethod
    from .list_member_tags_lists_response_tags_item import ListMemberTagsListsResponseTagsItem
    from .list_members_lists_request_interest_match import ListMembersListsRequestInterestMatch
    from .list_members_lists_request_sort_dir import ListMembersListsRequestSortDir
    from .list_members_lists_request_sort_field import ListMembersListsRequestSortField
    from .list_members_lists_request_status import ListMembersListsRequestStatus
    from .list_members_lists_response import ListMembersListsResponse
    from .list_members_lists_response_links_item import ListMembersListsResponseLinksItem
    from .list_members_lists_response_links_item_method import ListMembersListsResponseLinksItemMethod
    from .list_merge_fields_lists_response import ListMergeFieldsListsResponse
    from .list_merge_fields_lists_response_links_item import ListMergeFieldsListsResponseLinksItem
    from .list_merge_fields_lists_response_links_item_method import ListMergeFieldsListsResponseLinksItemMethod
    from .list_segment_members_lists_response import ListSegmentMembersListsResponse
    from .list_segment_members_lists_response_links_item import ListSegmentMembersListsResponseLinksItem
    from .list_segment_members_lists_response_links_item_method import ListSegmentMembersListsResponseLinksItemMethod
    from .list_segments_lists_request_exclude_type import ListSegmentsListsRequestExcludeType
    from .list_segments_lists_response import ListSegmentsListsResponse
    from .list_segments_lists_response_links_item import ListSegmentsListsResponseLinksItem
    from .list_segments_lists_response_links_item_method import ListSegmentsListsResponseLinksItemMethod
    from .list_signup_forms_lists_response import ListSignupFormsListsResponse
    from .list_signup_forms_lists_response_links_item import ListSignupFormsListsResponseLinksItem
    from .list_signup_forms_lists_response_links_item_method import ListSignupFormsListsResponseLinksItemMethod
    from .list_tag_search_lists_response import ListTagSearchListsResponse
    from .list_tag_search_lists_response_tags_item import ListTagSearchListsResponseTagsItem
    from .list_webhooks_lists_response import ListWebhooksListsResponse
    from .list_webhooks_lists_response_links_item import ListWebhooksListsResponseLinksItem
    from .list_webhooks_lists_response_links_item_method import ListWebhooksListsResponseLinksItemMethod
    from .update_interest_category_lists_request_type import UpdateInterestCategoryListsRequestType
    from .update_lists_request_campaign_defaults import UpdateListsRequestCampaignDefaults
    from .update_lists_request_contact import UpdateListsRequestContact
    from .update_member_lists_request_location import UpdateMemberListsRequestLocation
    from .update_member_lists_request_location_latitude import UpdateMemberListsRequestLocationLatitude
    from .update_member_lists_request_location_longitude import UpdateMemberListsRequestLocationLongitude
    from .update_member_lists_request_marketing_permissions_item import UpdateMemberListsRequestMarketingPermissionsItem
    from .update_member_lists_request_merge_fields_value import UpdateMemberListsRequestMergeFieldsValue
    from .update_member_lists_request_merge_fields_value_addr1 import UpdateMemberListsRequestMergeFieldsValueAddr1
    from .update_member_lists_request_status import UpdateMemberListsRequestStatus
    from .update_member_lists_request_timestamp_opt import UpdateMemberListsRequestTimestampOpt
    from .update_member_lists_request_timestamp_opt_one import UpdateMemberListsRequestTimestampOptOne
    from .update_member_lists_request_timestamp_signup import UpdateMemberListsRequestTimestampSignup
    from .update_member_lists_request_timestamp_signup_one import UpdateMemberListsRequestTimestampSignupOne
    from .update_merge_field_lists_request_options import UpdateMergeFieldListsRequestOptions
    from .update_segment_lists_request_options import UpdateSegmentListsRequestOptions
    from .update_segment_lists_request_options_match import UpdateSegmentListsRequestOptionsMatch
    from .upsert_member_lists_request_location import UpsertMemberListsRequestLocation
    from .upsert_member_lists_request_location_latitude import UpsertMemberListsRequestLocationLatitude
    from .upsert_member_lists_request_location_longitude import UpsertMemberListsRequestLocationLongitude
    from .upsert_member_lists_request_marketing_permissions_item import UpsertMemberListsRequestMarketingPermissionsItem
    from .upsert_member_lists_request_merge_fields_value import UpsertMemberListsRequestMergeFieldsValue
    from .upsert_member_lists_request_merge_fields_value_addr1 import UpsertMemberListsRequestMergeFieldsValueAddr1
    from .upsert_member_lists_request_status import UpsertMemberListsRequestStatus
    from .upsert_member_lists_request_status_if_new import UpsertMemberListsRequestStatusIfNew
    from .upsert_member_lists_request_timestamp_opt import UpsertMemberListsRequestTimestampOpt
    from .upsert_member_lists_request_timestamp_opt_one import UpsertMemberListsRequestTimestampOptOne
    from .upsert_member_lists_request_timestamp_signup import UpsertMemberListsRequestTimestampSignup
    from .upsert_member_lists_request_timestamp_signup_one import UpsertMemberListsRequestTimestampSignupOne
_dynamic_imports: typing.Dict[str, str] = {
    "BatchAddOrRemoveMembersListsResponse": ".batch_add_or_remove_members_lists_response",
    "BatchAddOrRemoveMembersListsResponseErrorsItem": ".batch_add_or_remove_members_lists_response_errors_item",
    "BatchAddOrRemoveMembersListsResponseLinksItem": ".batch_add_or_remove_members_lists_response_links_item",
    "BatchAddOrRemoveMembersListsResponseLinksItemMethod": ".batch_add_or_remove_members_lists_response_links_item_method",
    "BatchSubscribeOrUnsubscribeListsRequestMembersItem": ".batch_subscribe_or_unsubscribe_lists_request_members_item",
    "BatchSubscribeOrUnsubscribeListsRequestMembersItemStatus": ".batch_subscribe_or_unsubscribe_lists_request_members_item_status",
    "BatchSubscribeOrUnsubscribeListsRequestMembersItemStatusIfNew": ".batch_subscribe_or_unsubscribe_lists_request_members_item_status_if_new",
    "BatchSubscribeOrUnsubscribeListsRequestMembersItemTimestampOpt": ".batch_subscribe_or_unsubscribe_lists_request_members_item_timestamp_opt",
    "BatchSubscribeOrUnsubscribeListsRequestMembersItemTimestampOptOne": ".batch_subscribe_or_unsubscribe_lists_request_members_item_timestamp_opt_one",
    "BatchSubscribeOrUnsubscribeListsRequestMembersItemTimestampSignup": ".batch_subscribe_or_unsubscribe_lists_request_members_item_timestamp_signup",
    "BatchSubscribeOrUnsubscribeListsRequestMembersItemTimestampSignupOne": ".batch_subscribe_or_unsubscribe_lists_request_members_item_timestamp_signup_one",
    "BatchSubscribeOrUnsubscribeListsResponse": ".batch_subscribe_or_unsubscribe_lists_response",
    "BatchSubscribeOrUnsubscribeListsResponseErrorsItem": ".batch_subscribe_or_unsubscribe_lists_response_errors_item",
    "BatchSubscribeOrUnsubscribeListsResponseErrorsItemErrorCode": ".batch_subscribe_or_unsubscribe_lists_response_errors_item_error_code",
    "BatchSubscribeOrUnsubscribeListsResponseLinksItem": ".batch_subscribe_or_unsubscribe_lists_response_links_item",
    "BatchSubscribeOrUnsubscribeListsResponseLinksItemMethod": ".batch_subscribe_or_unsubscribe_lists_response_links_item_method",
    "CreateInterestCategoryListsRequestType": ".create_interest_category_lists_request_type",
    "CreateListsRequestCampaignDefaults": ".create_lists_request_campaign_defaults",
    "CreateListsRequestContact": ".create_lists_request_contact",
    "CreateMemberListsRequestLocation": ".create_member_lists_request_location",
    "CreateMemberListsRequestLocationLatitude": ".create_member_lists_request_location_latitude",
    "CreateMemberListsRequestLocationLongitude": ".create_member_lists_request_location_longitude",
    "CreateMemberListsRequestMarketingPermissionsItem": ".create_member_lists_request_marketing_permissions_item",
    "CreateMemberListsRequestMergeFieldsValue": ".create_member_lists_request_merge_fields_value",
    "CreateMemberListsRequestMergeFieldsValueAddr1": ".create_member_lists_request_merge_fields_value_addr1",
    "CreateMemberListsRequestStatus": ".create_member_lists_request_status",
    "CreateMemberListsRequestTimestampOpt": ".create_member_lists_request_timestamp_opt",
    "CreateMemberListsRequestTimestampOptOne": ".create_member_lists_request_timestamp_opt_one",
    "CreateMemberListsRequestTimestampSignup": ".create_member_lists_request_timestamp_signup",
    "CreateMemberListsRequestTimestampSignupOne": ".create_member_lists_request_timestamp_signup_one",
    "CreateMemberTagListsRequestTagsItem": ".create_member_tag_lists_request_tags_item",
    "CreateMemberTagListsRequestTagsItemStatus": ".create_member_tag_lists_request_tags_item_status",
    "CreateMergeFieldListsRequestOptions": ".create_merge_field_lists_request_options",
    "CreateMergeFieldListsRequestType": ".create_merge_field_lists_request_type",
    "CreateSegmentListsRequestOptions": ".create_segment_lists_request_options",
    "CreateSegmentListsRequestOptionsMatch": ".create_segment_lists_request_options_match",
    "CreateSignupFormListsRequestContentsItem": ".create_signup_form_lists_request_contents_item",
    "CreateSignupFormListsRequestContentsItemSection": ".create_signup_form_lists_request_contents_item_section",
    "CreateSignupFormListsRequestHeader": ".create_signup_form_lists_request_header",
    "CreateSignupFormListsRequestHeaderImageAlign": ".create_signup_form_lists_request_header_image_align",
    "CreateSignupFormListsRequestHeaderImageBorderStyle": ".create_signup_form_lists_request_header_image_border_style",
    "CreateSignupFormListsRequestHeaderImageTarget": ".create_signup_form_lists_request_header_image_target",
    "CreateSignupFormListsRequestStylesItem": ".create_signup_form_lists_request_styles_item",
    "CreateSignupFormListsRequestStylesItemOptionsItem": ".create_signup_form_lists_request_styles_item_options_item",
    "CreateSignupFormListsRequestStylesItemSelector": ".create_signup_form_lists_request_styles_item_selector",
    "CreateWebhookListsResponse": ".create_webhook_lists_response",
    "ListAbuseReportsListsResponse": ".list_abuse_reports_lists_response",
    "ListAbuseReportsListsResponseLinksItem": ".list_abuse_reports_lists_response_links_item",
    "ListAbuseReportsListsResponseLinksItemMethod": ".list_abuse_reports_lists_response_links_item_method",
    "ListActivityListsResponse": ".list_activity_lists_response",
    "ListActivityListsResponseActivityItem": ".list_activity_lists_response_activity_item",
    "ListActivityListsResponseActivityItemLinksItem": ".list_activity_lists_response_activity_item_links_item",
    "ListActivityListsResponseActivityItemLinksItemMethod": ".list_activity_lists_response_activity_item_links_item_method",
    "ListActivityListsResponseLinksItem": ".list_activity_lists_response_links_item",
    "ListActivityListsResponseLinksItemMethod": ".list_activity_lists_response_links_item_method",
    "ListClientsListsResponse": ".list_clients_lists_response",
    "ListClientsListsResponseClientsItem": ".list_clients_lists_response_clients_item",
    "ListClientsListsResponseLinksItem": ".list_clients_lists_response_links_item",
    "ListClientsListsResponseLinksItemMethod": ".list_clients_lists_response_links_item_method",
    "ListGrowthHistoryListsRequestSortDir": ".list_growth_history_lists_request_sort_dir",
    "ListGrowthHistoryListsRequestSortField": ".list_growth_history_lists_request_sort_field",
    "ListGrowthHistoryListsResponse": ".list_growth_history_lists_response",
    "ListGrowthHistoryListsResponseLinksItem": ".list_growth_history_lists_response_links_item",
    "ListGrowthHistoryListsResponseLinksItemMethod": ".list_growth_history_lists_response_links_item_method",
    "ListInterestCategoriesListsRequestSortDir": ".list_interest_categories_lists_request_sort_dir",
    "ListInterestCategoriesListsRequestSortField": ".list_interest_categories_lists_request_sort_field",
    "ListInterestCategoriesListsResponse": ".list_interest_categories_lists_response",
    "ListInterestCategoriesListsResponseLinksItem": ".list_interest_categories_lists_response_links_item",
    "ListInterestCategoriesListsResponseLinksItemMethod": ".list_interest_categories_lists_response_links_item_method",
    "ListInterestCategoryInterestsListsResponse": ".list_interest_category_interests_lists_response",
    "ListInterestCategoryInterestsListsResponseLinksItem": ".list_interest_category_interests_lists_response_links_item",
    "ListInterestCategoryInterestsListsResponseLinksItemMethod": ".list_interest_category_interests_lists_response_links_item_method",
    "ListListsRequestSortDir": ".list_lists_request_sort_dir",
    "ListListsRequestSortField": ".list_lists_request_sort_field",
    "ListListsResponse": ".list_lists_response",
    "ListListsResponseConstraints": ".list_lists_response_constraints",
    "ListListsResponseLinksItem": ".list_lists_response_links_item",
    "ListListsResponseLinksItemMethod": ".list_lists_response_links_item_method",
    "ListLocationsListsResponse": ".list_locations_lists_response",
    "ListLocationsListsResponseLinksItem": ".list_locations_lists_response_links_item",
    "ListLocationsListsResponseLinksItemMethod": ".list_locations_lists_response_links_item_method",
    "ListLocationsListsResponseLocationsItem": ".list_locations_lists_response_locations_item",
    "ListMemberActivityFeedListsRequestActivityFiltersItem": ".list_member_activity_feed_lists_request_activity_filters_item",
    "ListMemberActivityFeedListsResponse": ".list_member_activity_feed_lists_response",
    "ListMemberActivityFeedListsResponseLinksItem": ".list_member_activity_feed_lists_response_links_item",
    "ListMemberActivityFeedListsResponseLinksItemMethod": ".list_member_activity_feed_lists_response_links_item_method",
    "ListMemberActivityListsRequestActionItem": ".list_member_activity_lists_request_action_item",
    "ListMemberActivityListsResponse": ".list_member_activity_lists_response",
    "ListMemberActivityListsResponseActivityItem": ".list_member_activity_lists_response_activity_item",
    "ListMemberActivityListsResponseLinksItem": ".list_member_activity_lists_response_links_item",
    "ListMemberActivityListsResponseLinksItemMethod": ".list_member_activity_lists_response_links_item_method",
    "ListMemberEventsListsResponse": ".list_member_events_lists_response",
    "ListMemberEventsListsResponseEventsItem": ".list_member_events_lists_response_events_item",
    "ListMemberEventsListsResponseLinksItem": ".list_member_events_lists_response_links_item",
    "ListMemberEventsListsResponseLinksItemMethod": ".list_member_events_lists_response_links_item_method",
    "ListMemberGoalsListsResponse": ".list_member_goals_lists_response",
    "ListMemberGoalsListsResponseGoalsItem": ".list_member_goals_lists_response_goals_item",
    "ListMemberGoalsListsResponseLinksItem": ".list_member_goals_lists_response_links_item",
    "ListMemberGoalsListsResponseLinksItemMethod": ".list_member_goals_lists_response_links_item_method",
    "ListMemberNotesListsRequestSortDir": ".list_member_notes_lists_request_sort_dir",
    "ListMemberNotesListsRequestSortField": ".list_member_notes_lists_request_sort_field",
    "ListMemberNotesListsResponse": ".list_member_notes_lists_response",
    "ListMemberNotesListsResponseLinksItem": ".list_member_notes_lists_response_links_item",
    "ListMemberNotesListsResponseLinksItemMethod": ".list_member_notes_lists_response_links_item_method",
    "ListMemberTagsListsResponse": ".list_member_tags_lists_response",
    "ListMemberTagsListsResponseLinksItem": ".list_member_tags_lists_response_links_item",
    "ListMemberTagsListsResponseLinksItemMethod": ".list_member_tags_lists_response_links_item_method",
    "ListMemberTagsListsResponseTagsItem": ".list_member_tags_lists_response_tags_item",
    "ListMembersListsRequestInterestMatch": ".list_members_lists_request_interest_match",
    "ListMembersListsRequestSortDir": ".list_members_lists_request_sort_dir",
    "ListMembersListsRequestSortField": ".list_members_lists_request_sort_field",
    "ListMembersListsRequestStatus": ".list_members_lists_request_status",
    "ListMembersListsResponse": ".list_members_lists_response",
    "ListMembersListsResponseLinksItem": ".list_members_lists_response_links_item",
    "ListMembersListsResponseLinksItemMethod": ".list_members_lists_response_links_item_method",
    "ListMergeFieldsListsResponse": ".list_merge_fields_lists_response",
    "ListMergeFieldsListsResponseLinksItem": ".list_merge_fields_lists_response_links_item",
    "ListMergeFieldsListsResponseLinksItemMethod": ".list_merge_fields_lists_response_links_item_method",
    "ListSegmentMembersListsResponse": ".list_segment_members_lists_response",
    "ListSegmentMembersListsResponseLinksItem": ".list_segment_members_lists_response_links_item",
    "ListSegmentMembersListsResponseLinksItemMethod": ".list_segment_members_lists_response_links_item_method",
    "ListSegmentsListsRequestExcludeType": ".list_segments_lists_request_exclude_type",
    "ListSegmentsListsResponse": ".list_segments_lists_response",
    "ListSegmentsListsResponseLinksItem": ".list_segments_lists_response_links_item",
    "ListSegmentsListsResponseLinksItemMethod": ".list_segments_lists_response_links_item_method",
    "ListSignupFormsListsResponse": ".list_signup_forms_lists_response",
    "ListSignupFormsListsResponseLinksItem": ".list_signup_forms_lists_response_links_item",
    "ListSignupFormsListsResponseLinksItemMethod": ".list_signup_forms_lists_response_links_item_method",
    "ListTagSearchListsResponse": ".list_tag_search_lists_response",
    "ListTagSearchListsResponseTagsItem": ".list_tag_search_lists_response_tags_item",
    "ListWebhooksListsResponse": ".list_webhooks_lists_response",
    "ListWebhooksListsResponseLinksItem": ".list_webhooks_lists_response_links_item",
    "ListWebhooksListsResponseLinksItemMethod": ".list_webhooks_lists_response_links_item_method",
    "UpdateInterestCategoryListsRequestType": ".update_interest_category_lists_request_type",
    "UpdateListsRequestCampaignDefaults": ".update_lists_request_campaign_defaults",
    "UpdateListsRequestContact": ".update_lists_request_contact",
    "UpdateMemberListsRequestLocation": ".update_member_lists_request_location",
    "UpdateMemberListsRequestLocationLatitude": ".update_member_lists_request_location_latitude",
    "UpdateMemberListsRequestLocationLongitude": ".update_member_lists_request_location_longitude",
    "UpdateMemberListsRequestMarketingPermissionsItem": ".update_member_lists_request_marketing_permissions_item",
    "UpdateMemberListsRequestMergeFieldsValue": ".update_member_lists_request_merge_fields_value",
    "UpdateMemberListsRequestMergeFieldsValueAddr1": ".update_member_lists_request_merge_fields_value_addr1",
    "UpdateMemberListsRequestStatus": ".update_member_lists_request_status",
    "UpdateMemberListsRequestTimestampOpt": ".update_member_lists_request_timestamp_opt",
    "UpdateMemberListsRequestTimestampOptOne": ".update_member_lists_request_timestamp_opt_one",
    "UpdateMemberListsRequestTimestampSignup": ".update_member_lists_request_timestamp_signup",
    "UpdateMemberListsRequestTimestampSignupOne": ".update_member_lists_request_timestamp_signup_one",
    "UpdateMergeFieldListsRequestOptions": ".update_merge_field_lists_request_options",
    "UpdateSegmentListsRequestOptions": ".update_segment_lists_request_options",
    "UpdateSegmentListsRequestOptionsMatch": ".update_segment_lists_request_options_match",
    "UpsertMemberListsRequestLocation": ".upsert_member_lists_request_location",
    "UpsertMemberListsRequestLocationLatitude": ".upsert_member_lists_request_location_latitude",
    "UpsertMemberListsRequestLocationLongitude": ".upsert_member_lists_request_location_longitude",
    "UpsertMemberListsRequestMarketingPermissionsItem": ".upsert_member_lists_request_marketing_permissions_item",
    "UpsertMemberListsRequestMergeFieldsValue": ".upsert_member_lists_request_merge_fields_value",
    "UpsertMemberListsRequestMergeFieldsValueAddr1": ".upsert_member_lists_request_merge_fields_value_addr1",
    "UpsertMemberListsRequestStatus": ".upsert_member_lists_request_status",
    "UpsertMemberListsRequestStatusIfNew": ".upsert_member_lists_request_status_if_new",
    "UpsertMemberListsRequestTimestampOpt": ".upsert_member_lists_request_timestamp_opt",
    "UpsertMemberListsRequestTimestampOptOne": ".upsert_member_lists_request_timestamp_opt_one",
    "UpsertMemberListsRequestTimestampSignup": ".upsert_member_lists_request_timestamp_signup",
    "UpsertMemberListsRequestTimestampSignupOne": ".upsert_member_lists_request_timestamp_signup_one",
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
    "BatchAddOrRemoveMembersListsResponse",
    "BatchAddOrRemoveMembersListsResponseErrorsItem",
    "BatchAddOrRemoveMembersListsResponseLinksItem",
    "BatchAddOrRemoveMembersListsResponseLinksItemMethod",
    "BatchSubscribeOrUnsubscribeListsRequestMembersItem",
    "BatchSubscribeOrUnsubscribeListsRequestMembersItemStatus",
    "BatchSubscribeOrUnsubscribeListsRequestMembersItemStatusIfNew",
    "BatchSubscribeOrUnsubscribeListsRequestMembersItemTimestampOpt",
    "BatchSubscribeOrUnsubscribeListsRequestMembersItemTimestampOptOne",
    "BatchSubscribeOrUnsubscribeListsRequestMembersItemTimestampSignup",
    "BatchSubscribeOrUnsubscribeListsRequestMembersItemTimestampSignupOne",
    "BatchSubscribeOrUnsubscribeListsResponse",
    "BatchSubscribeOrUnsubscribeListsResponseErrorsItem",
    "BatchSubscribeOrUnsubscribeListsResponseErrorsItemErrorCode",
    "BatchSubscribeOrUnsubscribeListsResponseLinksItem",
    "BatchSubscribeOrUnsubscribeListsResponseLinksItemMethod",
    "CreateInterestCategoryListsRequestType",
    "CreateListsRequestCampaignDefaults",
    "CreateListsRequestContact",
    "CreateMemberListsRequestLocation",
    "CreateMemberListsRequestLocationLatitude",
    "CreateMemberListsRequestLocationLongitude",
    "CreateMemberListsRequestMarketingPermissionsItem",
    "CreateMemberListsRequestMergeFieldsValue",
    "CreateMemberListsRequestMergeFieldsValueAddr1",
    "CreateMemberListsRequestStatus",
    "CreateMemberListsRequestTimestampOpt",
    "CreateMemberListsRequestTimestampOptOne",
    "CreateMemberListsRequestTimestampSignup",
    "CreateMemberListsRequestTimestampSignupOne",
    "CreateMemberTagListsRequestTagsItem",
    "CreateMemberTagListsRequestTagsItemStatus",
    "CreateMergeFieldListsRequestOptions",
    "CreateMergeFieldListsRequestType",
    "CreateSegmentListsRequestOptions",
    "CreateSegmentListsRequestOptionsMatch",
    "CreateSignupFormListsRequestContentsItem",
    "CreateSignupFormListsRequestContentsItemSection",
    "CreateSignupFormListsRequestHeader",
    "CreateSignupFormListsRequestHeaderImageAlign",
    "CreateSignupFormListsRequestHeaderImageBorderStyle",
    "CreateSignupFormListsRequestHeaderImageTarget",
    "CreateSignupFormListsRequestStylesItem",
    "CreateSignupFormListsRequestStylesItemOptionsItem",
    "CreateSignupFormListsRequestStylesItemSelector",
    "CreateWebhookListsResponse",
    "ListAbuseReportsListsResponse",
    "ListAbuseReportsListsResponseLinksItem",
    "ListAbuseReportsListsResponseLinksItemMethod",
    "ListActivityListsResponse",
    "ListActivityListsResponseActivityItem",
    "ListActivityListsResponseActivityItemLinksItem",
    "ListActivityListsResponseActivityItemLinksItemMethod",
    "ListActivityListsResponseLinksItem",
    "ListActivityListsResponseLinksItemMethod",
    "ListClientsListsResponse",
    "ListClientsListsResponseClientsItem",
    "ListClientsListsResponseLinksItem",
    "ListClientsListsResponseLinksItemMethod",
    "ListGrowthHistoryListsRequestSortDir",
    "ListGrowthHistoryListsRequestSortField",
    "ListGrowthHistoryListsResponse",
    "ListGrowthHistoryListsResponseLinksItem",
    "ListGrowthHistoryListsResponseLinksItemMethod",
    "ListInterestCategoriesListsRequestSortDir",
    "ListInterestCategoriesListsRequestSortField",
    "ListInterestCategoriesListsResponse",
    "ListInterestCategoriesListsResponseLinksItem",
    "ListInterestCategoriesListsResponseLinksItemMethod",
    "ListInterestCategoryInterestsListsResponse",
    "ListInterestCategoryInterestsListsResponseLinksItem",
    "ListInterestCategoryInterestsListsResponseLinksItemMethod",
    "ListListsRequestSortDir",
    "ListListsRequestSortField",
    "ListListsResponse",
    "ListListsResponseConstraints",
    "ListListsResponseLinksItem",
    "ListListsResponseLinksItemMethod",
    "ListLocationsListsResponse",
    "ListLocationsListsResponseLinksItem",
    "ListLocationsListsResponseLinksItemMethod",
    "ListLocationsListsResponseLocationsItem",
    "ListMemberActivityFeedListsRequestActivityFiltersItem",
    "ListMemberActivityFeedListsResponse",
    "ListMemberActivityFeedListsResponseLinksItem",
    "ListMemberActivityFeedListsResponseLinksItemMethod",
    "ListMemberActivityListsRequestActionItem",
    "ListMemberActivityListsResponse",
    "ListMemberActivityListsResponseActivityItem",
    "ListMemberActivityListsResponseLinksItem",
    "ListMemberActivityListsResponseLinksItemMethod",
    "ListMemberEventsListsResponse",
    "ListMemberEventsListsResponseEventsItem",
    "ListMemberEventsListsResponseLinksItem",
    "ListMemberEventsListsResponseLinksItemMethod",
    "ListMemberGoalsListsResponse",
    "ListMemberGoalsListsResponseGoalsItem",
    "ListMemberGoalsListsResponseLinksItem",
    "ListMemberGoalsListsResponseLinksItemMethod",
    "ListMemberNotesListsRequestSortDir",
    "ListMemberNotesListsRequestSortField",
    "ListMemberNotesListsResponse",
    "ListMemberNotesListsResponseLinksItem",
    "ListMemberNotesListsResponseLinksItemMethod",
    "ListMemberTagsListsResponse",
    "ListMemberTagsListsResponseLinksItem",
    "ListMemberTagsListsResponseLinksItemMethod",
    "ListMemberTagsListsResponseTagsItem",
    "ListMembersListsRequestInterestMatch",
    "ListMembersListsRequestSortDir",
    "ListMembersListsRequestSortField",
    "ListMembersListsRequestStatus",
    "ListMembersListsResponse",
    "ListMembersListsResponseLinksItem",
    "ListMembersListsResponseLinksItemMethod",
    "ListMergeFieldsListsResponse",
    "ListMergeFieldsListsResponseLinksItem",
    "ListMergeFieldsListsResponseLinksItemMethod",
    "ListSegmentMembersListsResponse",
    "ListSegmentMembersListsResponseLinksItem",
    "ListSegmentMembersListsResponseLinksItemMethod",
    "ListSegmentsListsRequestExcludeType",
    "ListSegmentsListsResponse",
    "ListSegmentsListsResponseLinksItem",
    "ListSegmentsListsResponseLinksItemMethod",
    "ListSignupFormsListsResponse",
    "ListSignupFormsListsResponseLinksItem",
    "ListSignupFormsListsResponseLinksItemMethod",
    "ListTagSearchListsResponse",
    "ListTagSearchListsResponseTagsItem",
    "ListWebhooksListsResponse",
    "ListWebhooksListsResponseLinksItem",
    "ListWebhooksListsResponseLinksItemMethod",
    "UpdateInterestCategoryListsRequestType",
    "UpdateListsRequestCampaignDefaults",
    "UpdateListsRequestContact",
    "UpdateMemberListsRequestLocation",
    "UpdateMemberListsRequestLocationLatitude",
    "UpdateMemberListsRequestLocationLongitude",
    "UpdateMemberListsRequestMarketingPermissionsItem",
    "UpdateMemberListsRequestMergeFieldsValue",
    "UpdateMemberListsRequestMergeFieldsValueAddr1",
    "UpdateMemberListsRequestStatus",
    "UpdateMemberListsRequestTimestampOpt",
    "UpdateMemberListsRequestTimestampOptOne",
    "UpdateMemberListsRequestTimestampSignup",
    "UpdateMemberListsRequestTimestampSignupOne",
    "UpdateMergeFieldListsRequestOptions",
    "UpdateSegmentListsRequestOptions",
    "UpdateSegmentListsRequestOptionsMatch",
    "UpsertMemberListsRequestLocation",
    "UpsertMemberListsRequestLocationLatitude",
    "UpsertMemberListsRequestLocationLongitude",
    "UpsertMemberListsRequestMarketingPermissionsItem",
    "UpsertMemberListsRequestMergeFieldsValue",
    "UpsertMemberListsRequestMergeFieldsValueAddr1",
    "UpsertMemberListsRequestStatus",
    "UpsertMemberListsRequestStatusIfNew",
    "UpsertMemberListsRequestTimestampOpt",
    "UpsertMemberListsRequestTimestampOptOne",
    "UpsertMemberListsRequestTimestampSignup",
    "UpsertMemberListsRequestTimestampSignupOne",
]
