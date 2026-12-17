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
    from .ab_testing_options import AbTestingOptions
    from .ab_testing_options_pick_winner import AbTestingOptionsPickWinner
    from .ab_testing_options_split_test import AbTestingOptionsSplitTest
    from .ab_testing_options_wait_units import AbTestingOptionsWaitUnits
    from .abuse_complaint import AbuseComplaint
    from .abuse_complaint_links_item import AbuseComplaintLinksItem
    from .abuse_complaint_links_item_method import AbuseComplaintLinksItemMethod
    from .abuse_complaint_merge_fields_value import AbuseComplaintMergeFieldsValue
    from .abuse_complaint_merge_fields_value_addr1 import AbuseComplaintMergeFieldsValueAddr1
    from .add_webhook import AddWebhook
    from .add_webhook_events import AddWebhookEvents
    from .add_webhook_sources import AddWebhookSources
    from .audiences_contact import AudiencesContact
    from .audiences_contact_email_channel import AudiencesContactEmailChannel
    from .audiences_contact_email_channel_effective_subscription_status import (
        AudiencesContactEmailChannelEffectiveSubscriptionStatus,
    )
    from .audiences_contact_email_channel_effective_subscription_status_value import (
        AudiencesContactEmailChannelEffectiveSubscriptionStatusValue,
    )
    from .audiences_contact_email_channel_marketing_consent import AudiencesContactEmailChannelMarketingConsent
    from .audiences_contact_email_channel_marketing_consent_source import (
        AudiencesContactEmailChannelMarketingConsentSource,
    )
    from .audiences_contact_email_channel_marketing_consent_status import (
        AudiencesContactEmailChannelMarketingConsentStatus,
    )
    from .audiences_contact_email_channel_source import AudiencesContactEmailChannelSource
    from .audiences_contact_language import AudiencesContactLanguage
    from .audiences_contact_merge_fields_value import AudiencesContactMergeFieldsValue
    from .audiences_contact_merge_fields_value_addr1 import AudiencesContactMergeFieldsValueAddr1
    from .audiences_contact_sms_channel import AudiencesContactSmsChannel
    from .audiences_contact_sms_channel_effective_subscription_status import (
        AudiencesContactSmsChannelEffectiveSubscriptionStatus,
    )
    from .audiences_contact_sms_channel_effective_subscription_status_value import (
        AudiencesContactSmsChannelEffectiveSubscriptionStatusValue,
    )
    from .audiences_contact_sms_channel_marketing_consent import AudiencesContactSmsChannelMarketingConsent
    from .audiences_contact_sms_channel_marketing_consent_source import AudiencesContactSmsChannelMarketingConsentSource
    from .audiences_contact_sms_channel_marketing_consent_status import AudiencesContactSmsChannelMarketingConsentStatus
    from .audiences_contact_sms_channel_source import AudiencesContactSmsChannelSource
    from .audiences_contact_source import AudiencesContactSource
    from .audiences_contact_status import AudiencesContactStatus
    from .automation_workflow import AutomationWorkflow
    from .automation_workflow_email import AutomationWorkflowEmail
    from .automation_workflow_email_delay import AutomationWorkflowEmailDelay
    from .automation_workflow_email_delay_action import AutomationWorkflowEmailDelayAction
    from .automation_workflow_email_delay_direction import AutomationWorkflowEmailDelayDirection
    from .automation_workflow_email_delay_type import AutomationWorkflowEmailDelayType
    from .automation_workflow_email_links_item import AutomationWorkflowEmailLinksItem
    from .automation_workflow_email_links_item_method import AutomationWorkflowEmailLinksItemMethod
    from .automation_workflow_email_recipients import AutomationWorkflowEmailRecipients
    from .automation_workflow_email_recipients_segment_opts import AutomationWorkflowEmailRecipientsSegmentOpts
    from .automation_workflow_email_recipients_segment_opts_match import (
        AutomationWorkflowEmailRecipientsSegmentOptsMatch,
    )
    from .automation_workflow_email_recipients_segment_opts_saved_segment_id import (
        AutomationWorkflowEmailRecipientsSegmentOptsSavedSegmentId,
    )
    from .automation_workflow_email_report_summary import AutomationWorkflowEmailReportSummary
    from .automation_workflow_email_settings import AutomationWorkflowEmailSettings
    from .automation_workflow_email_social_card import AutomationWorkflowEmailSocialCard
    from .automation_workflow_email_status import AutomationWorkflowEmailStatus
    from .automation_workflow_email_tracking import AutomationWorkflowEmailTracking
    from .automation_workflow_email_tracking_capsule import AutomationWorkflowEmailTrackingCapsule
    from .automation_workflow_email_tracking_salesforce import AutomationWorkflowEmailTrackingSalesforce
    from .automation_workflow_email_trigger_settings import AutomationWorkflowEmailTriggerSettings
    from .automation_workflow_email_trigger_settings_runtime import AutomationWorkflowEmailTriggerSettingsRuntime
    from .automation_workflow_email_trigger_settings_runtime_days_item import (
        AutomationWorkflowEmailTriggerSettingsRuntimeDaysItem,
    )
    from .automation_workflow_email_trigger_settings_runtime_hours import (
        AutomationWorkflowEmailTriggerSettingsRuntimeHours,
    )
    from .automation_workflow_email_trigger_settings_runtime_hours_type import (
        AutomationWorkflowEmailTriggerSettingsRuntimeHoursType,
    )
    from .automation_workflow_email_trigger_settings_workflow_type import (
        AutomationWorkflowEmailTriggerSettingsWorkflowType,
    )
    from .automation_workflow_links_item import AutomationWorkflowLinksItem
    from .automation_workflow_links_item_method import AutomationWorkflowLinksItemMethod
    from .automation_workflow_recipients import AutomationWorkflowRecipients
    from .automation_workflow_report_summary import AutomationWorkflowReportSummary
    from .automation_workflow_settings import AutomationWorkflowSettings
    from .automation_workflow_status import AutomationWorkflowStatus
    from .automation_workflow_tracking import AutomationWorkflowTracking
    from .automation_workflow_tracking_capsule import AutomationWorkflowTrackingCapsule
    from .automation_workflow_tracking_salesforce import AutomationWorkflowTrackingSalesforce
    from .automation_workflow_trigger_settings import AutomationWorkflowTriggerSettings
    from .automation_workflow_trigger_settings_runtime import AutomationWorkflowTriggerSettingsRuntime
    from .automation_workflow_trigger_settings_runtime_days_item import AutomationWorkflowTriggerSettingsRuntimeDaysItem
    from .automation_workflow_trigger_settings_runtime_hours import AutomationWorkflowTriggerSettingsRuntimeHours
    from .automation_workflow_trigger_settings_runtime_hours_type import (
        AutomationWorkflowTriggerSettingsRuntimeHoursType,
    )
    from .automation_workflow_trigger_settings_workflow_type import AutomationWorkflowTriggerSettingsWorkflowType
    from .batch import Batch
    from .batch_completed_at import BatchCompletedAt
    from .batch_completed_at_one import BatchCompletedAtOne
    from .batch_links_item import BatchLinksItem
    from .batch_links_item_method import BatchLinksItemMethod
    from .batch_status import BatchStatus
    from .batch_webhook import BatchWebhook
    from .batch_webhook_links_item_item import BatchWebhookLinksItemItem
    from .batch_webhook_links_item_item_method import BatchWebhookLinksItemItemMethod
    from .campaign import Campaign
    from .campaign_content import CampaignContent
    from .campaign_content_links_item import CampaignContentLinksItem
    from .campaign_content_links_item_method import CampaignContentLinksItemMethod
    from .campaign_content_variate_contents_item import CampaignContentVariateContentsItem
    from .campaign_delivery_status import CampaignDeliveryStatus
    from .campaign_delivery_status_status import CampaignDeliveryStatusStatus
    from .campaign_feedback import CampaignFeedback
    from .campaign_feedback_links_item import CampaignFeedbackLinksItem
    from .campaign_feedback_links_item_method import CampaignFeedbackLinksItemMethod
    from .campaign_feedback_source import CampaignFeedbackSource
    from .campaign_folders import CampaignFolders
    from .campaign_folders_folders_item import CampaignFoldersFoldersItem
    from .campaign_folders_folders_item_links_item import CampaignFoldersFoldersItemLinksItem
    from .campaign_folders_folders_item_links_item_method import CampaignFoldersFoldersItemLinksItemMethod
    from .campaign_folders_links_item import CampaignFoldersLinksItem
    from .campaign_folders_links_item_method import CampaignFoldersLinksItemMethod
    from .campaign_links_item import CampaignLinksItem
    from .campaign_links_item_method import CampaignLinksItemMethod
    from .campaign_recipients import CampaignRecipients
    from .campaign_recipients_segment_opts import CampaignRecipientsSegmentOpts
    from .campaign_recipients_segment_opts_match import CampaignRecipientsSegmentOptsMatch
    from .campaign_recipients_segment_opts_saved_segment_id import CampaignRecipientsSegmentOptsSavedSegmentId
    from .campaign_recipients_segments import CampaignRecipientsSegments
    from .campaign_recipients_segments_excluded_item import CampaignRecipientsSegmentsExcludedItem
    from .campaign_recipients_segments_targets_item import CampaignRecipientsSegmentsTargetsItem
    from .campaign_report import CampaignReport
    from .campaign_report_ab_split import CampaignReportAbSplit
    from .campaign_report_ab_split_a import CampaignReportAbSplitA
    from .campaign_report_ab_split_b import CampaignReportAbSplitB
    from .campaign_report_bounces import CampaignReportBounces
    from .campaign_report_clicks import CampaignReportClicks
    from .campaign_report_delivery_status import CampaignReportDeliveryStatus
    from .campaign_report_delivery_status_status import CampaignReportDeliveryStatusStatus
    from .campaign_report_ecommerce import CampaignReportEcommerce
    from .campaign_report_facebook_likes import CampaignReportFacebookLikes
    from .campaign_report_forwards import CampaignReportForwards
    from .campaign_report_industry_stats import CampaignReportIndustryStats
    from .campaign_report_links_item import CampaignReportLinksItem
    from .campaign_report_links_item_method import CampaignReportLinksItemMethod
    from .campaign_report_list_stats import CampaignReportListStats
    from .campaign_report_opens import CampaignReportOpens
    from .campaign_report_share_report import CampaignReportShareReport
    from .campaign_report_summary import CampaignReportSummary
    from .campaign_report_summary_ecommerce import CampaignReportSummaryEcommerce
    from .campaign_report_timeseries_item import CampaignReportTimeseriesItem
    from .campaign_report_timewarp_item import CampaignReportTimewarpItem
    from .campaign_rss_opts import CampaignRssOpts
    from .campaign_rss_opts_frequency import CampaignRssOptsFrequency
    from .campaign_rss_opts_schedule import CampaignRssOptsSchedule
    from .campaign_rss_opts_schedule_daily_send import CampaignRssOptsScheduleDailySend
    from .campaign_rss_opts_schedule_weekly_send_day import CampaignRssOptsScheduleWeeklySendDay
    from .campaign_settings import CampaignSettings
    from .campaign_social_card import CampaignSocialCard
    from .campaign_status import CampaignStatus
    from .campaign_tracking_options import CampaignTrackingOptions
    from .campaign_tracking_options_capsule import CampaignTrackingOptionsCapsule
    from .campaign_tracking_options_salesforce import CampaignTrackingOptionsSalesforce
    from .campaign_type import CampaignType
    from .campaign_variate_settings import CampaignVariateSettings
    from .campaign_variate_settings_combinations_item import CampaignVariateSettingsCombinationsItem
    from .campaign_variate_settings_winner_criteria import CampaignVariateSettingsWinnerCriteria
    from .campaigns import Campaigns
    from .campaigns_content_type import CampaignsContentType
    from .campaigns_delivery_status import CampaignsDeliveryStatus
    from .campaigns_delivery_status_status import CampaignsDeliveryStatusStatus
    from .campaigns_links_item import CampaignsLinksItem
    from .campaigns_links_item_method import CampaignsLinksItemMethod
    from .campaigns_recipients import CampaignsRecipients
    from .campaigns_recipients_segment_opts import CampaignsRecipientsSegmentOpts
    from .campaigns_recipients_segment_opts_match import CampaignsRecipientsSegmentOptsMatch
    from .campaigns_recipients_segment_opts_saved_segment_id import CampaignsRecipientsSegmentOptsSavedSegmentId
    from .campaigns_recipients_segments import CampaignsRecipientsSegments
    from .campaigns_recipients_segments_excluded_item import CampaignsRecipientsSegmentsExcludedItem
    from .campaigns_recipients_segments_targets_item import CampaignsRecipientsSegmentsTargetsItem
    from .campaigns_report_summary import CampaignsReportSummary
    from .campaigns_report_summary_ecommerce import CampaignsReportSummaryEcommerce
    from .campaigns_resend_shortcut_eligibility import CampaignsResendShortcutEligibility
    from .campaigns_resend_shortcut_eligibility_to_new_subscribers import (
        CampaignsResendShortcutEligibilityToNewSubscribers,
    )
    from .campaigns_resend_shortcut_eligibility_to_non_clickers import CampaignsResendShortcutEligibilityToNonClickers
    from .campaigns_resend_shortcut_eligibility_to_non_openers import CampaignsResendShortcutEligibilityToNonOpeners
    from .campaigns_resend_shortcut_eligibility_to_non_purchasers import (
        CampaignsResendShortcutEligibilityToNonPurchasers,
    )
    from .campaigns_resend_shortcut_usage import CampaignsResendShortcutUsage
    from .campaigns_resend_shortcut_usage_original_campaign import CampaignsResendShortcutUsageOriginalCampaign
    from .campaigns_resend_shortcut_usage_original_campaign_shortcut_type import (
        CampaignsResendShortcutUsageOriginalCampaignShortcutType,
    )
    from .campaigns_resend_shortcut_usage_shortcut_campaigns_item import (
        CampaignsResendShortcutUsageShortcutCampaignsItem,
    )
    from .campaigns_resend_shortcut_usage_shortcut_campaigns_item_shortcut_type import (
        CampaignsResendShortcutUsageShortcutCampaignsItemShortcutType,
    )
    from .campaigns_resend_shortcut_usage_shortcut_campaigns_item_status import (
        CampaignsResendShortcutUsageShortcutCampaignsItemStatus,
    )
    from .campaigns_rss_opts import CampaignsRssOpts
    from .campaigns_rss_opts_frequency import CampaignsRssOptsFrequency
    from .campaigns_rss_opts_schedule import CampaignsRssOptsSchedule
    from .campaigns_rss_opts_schedule_daily_send import CampaignsRssOptsScheduleDailySend
    from .campaigns_rss_opts_schedule_weekly_send_day import CampaignsRssOptsScheduleWeeklySendDay
    from .campaigns_settings import CampaignsSettings
    from .campaigns_social_card import CampaignsSocialCard
    from .campaigns_status import CampaignsStatus
    from .campaigns_type import CampaignsType
    from .campaigns_variate_settings import CampaignsVariateSettings
    from .campaigns_variate_settings_combinations_item import CampaignsVariateSettingsCombinationsItem
    from .campaigns_variate_settings_winner_criteria import CampaignsVariateSettingsWinnerCriteria
    from .click_detail_member import ClickDetailMember
    from .click_detail_member_links_item import ClickDetailMemberLinksItem
    from .click_detail_member_links_item_method import ClickDetailMemberLinksItemMethod
    from .click_detail_member_merge_fields_value import ClickDetailMemberMergeFieldsValue
    from .click_detail_member_merge_fields_value_addr1 import ClickDetailMemberMergeFieldsValueAddr1
    from .click_detail_report import ClickDetailReport
    from .click_detail_report_ab_split import ClickDetailReportAbSplit
    from .click_detail_report_ab_split_a import ClickDetailReportAbSplitA
    from .click_detail_report_ab_split_b import ClickDetailReportAbSplitB
    from .click_detail_report_links_item import ClickDetailReportLinksItem
    from .click_detail_report_links_item_method import ClickDetailReportLinksItemMethod
    from .connected_site import ConnectedSite
    from .connected_site_links_item import ConnectedSiteLinksItem
    from .connected_site_links_item_method import ConnectedSiteLinksItemMethod
    from .connected_site_site_script import ConnectedSiteSiteScript
    from .content_too_large_error_body import ContentTooLargeErrorBody
    from .conversation import Conversation
    from .conversation_last_message import ConversationLastMessage
    from .conversation_links_item import ConversationLinksItem
    from .conversation_links_item_method import ConversationLinksItemMethod
    from .conversation_message import ConversationMessage
    from .conversation_message_links_item import ConversationMessageLinksItem
    from .conversation_message_links_item_method import ConversationMessageLinksItemMethod
    from .e_commerce_cart import ECommerceCart
    from .e_commerce_cart_line_item import ECommerceCartLineItem
    from .e_commerce_cart_line_item_links_item import ECommerceCartLineItemLinksItem
    from .e_commerce_cart_line_item_links_item_method import ECommerceCartLineItemLinksItemMethod
    from .e_commerce_cart_links_item import ECommerceCartLinksItem
    from .e_commerce_cart_links_item_method import ECommerceCartLinksItemMethod
    from .e_commerce_customer import ECommerceCustomer
    from .e_commerce_customer_address import ECommerceCustomerAddress
    from .e_commerce_customer_links_item import ECommerceCustomerLinksItem
    from .e_commerce_customer_links_item_method import ECommerceCustomerLinksItemMethod
    from .e_commerce_customer_total_spent import ECommerceCustomerTotalSpent
    from .e_commerce_order import ECommerceOrder
    from .e_commerce_order_billing_address import ECommerceOrderBillingAddress
    from .e_commerce_order_line_item import ECommerceOrderLineItem
    from .e_commerce_order_line_item_links_item import ECommerceOrderLineItemLinksItem
    from .e_commerce_order_line_item_links_item_method import ECommerceOrderLineItemLinksItemMethod
    from .e_commerce_order_line_item_price import ECommerceOrderLineItemPrice
    from .e_commerce_order_links_item import ECommerceOrderLinksItem
    from .e_commerce_order_links_item_method import ECommerceOrderLinksItemMethod
    from .e_commerce_order_order_total import ECommerceOrderOrderTotal
    from .e_commerce_order_outreach import ECommerceOrderOutreach
    from .e_commerce_order_promos_item import ECommerceOrderPromosItem
    from .e_commerce_order_promos_item_type import ECommerceOrderPromosItemType
    from .e_commerce_order_shipping_address import ECommerceOrderShippingAddress
    from .e_commerce_order_shipping_total import ECommerceOrderShippingTotal
    from .e_commerce_order_tax_total import ECommerceOrderTaxTotal
    from .e_commerce_order_tracking_code import ECommerceOrderTrackingCode
    from .e_commerce_product import ECommerceProduct
    from .e_commerce_product_images_item import ECommerceProductImagesItem
    from .e_commerce_product_images_item_links_item import ECommerceProductImagesItemLinksItem
    from .e_commerce_product_images_item_links_item_method import ECommerceProductImagesItemLinksItemMethod
    from .e_commerce_product_links_item import ECommerceProductLinksItem
    from .e_commerce_product_links_item_method import ECommerceProductLinksItemMethod
    from .e_commerce_product_variant import ECommerceProductVariant
    from .e_commerce_product_variant_links_item import ECommerceProductVariantLinksItem
    from .e_commerce_product_variant_links_item_method import ECommerceProductVariantLinksItemMethod
    from .e_commerce_promo_code import ECommercePromoCode
    from .e_commerce_promo_code_links_item import ECommercePromoCodeLinksItem
    from .e_commerce_promo_code_links_item_method import ECommercePromoCodeLinksItemMethod
    from .e_commerce_promo_rule import ECommercePromoRule
    from .e_commerce_promo_rule_links_item import ECommercePromoRuleLinksItem
    from .e_commerce_promo_rule_links_item_method import ECommercePromoRuleLinksItemMethod
    from .e_commerce_promo_rule_target import ECommercePromoRuleTarget
    from .e_commerce_promo_rule_type import ECommercePromoRuleType
    from .e_commerce_store import ECommerceStore
    from .e_commerce_store_address import ECommerceStoreAddress
    from .e_commerce_store_automations import ECommerceStoreAutomations
    from .e_commerce_store_automations_abandoned_browse import ECommerceStoreAutomationsAbandonedBrowse
    from .e_commerce_store_automations_abandoned_browse_status import ECommerceStoreAutomationsAbandonedBrowseStatus
    from .e_commerce_store_automations_abandoned_cart import ECommerceStoreAutomationsAbandonedCart
    from .e_commerce_store_automations_abandoned_cart_status import ECommerceStoreAutomationsAbandonedCartStatus
    from .e_commerce_store_connected_site import ECommerceStoreConnectedSite
    from .e_commerce_store_connected_site_site_script import ECommerceStoreConnectedSiteSiteScript
    from .e_commerce_store_links_item import ECommerceStoreLinksItem
    from .e_commerce_store_links_item_method import ECommerceStoreLinksItemMethod
    from .ecommerce_stores_carts_patch import EcommerceStoresCartsPatch
    from .ecommerce_stores_carts_patch_address import EcommerceStoresCartsPatchAddress
    from .ecommerce_stores_carts_patch_total_spent import EcommerceStoresCartsPatchTotalSpent
    from .ecommerce_stores_carts_post import EcommerceStoresCartsPost
    from .ecommerce_stores_carts_post_address import EcommerceStoresCartsPostAddress
    from .ecommerce_stores_orders_post import EcommerceStoresOrdersPost
    from .ecommerce_stores_orders_post_id import EcommerceStoresOrdersPostId
    from .ecommerce_stores_orders_post_images_item import EcommerceStoresOrdersPostImagesItem
    from .ecommerce_stores_orders_post_images_item_variant_ids_item import (
        EcommerceStoresOrdersPostImagesItemVariantIdsItem,
    )
    from .ecommerce_stores_orders_post_variants_item import EcommerceStoresOrdersPostVariantsItem
    from .ecommerce_stores_orders_post_variants_item_id import EcommerceStoresOrdersPostVariantsItemId
    from .ecommerce_stores_orders_post_variants_item_price import EcommerceStoresOrdersPostVariantsItemPrice
    from .email_activity import EmailActivity
    from .email_activity_activity_item import EmailActivityActivityItem
    from .email_activity_links_item import EmailActivityLinksItem
    from .email_activity_links_item_method import EmailActivityLinksItemMethod
    from .facebook_ad import FacebookAd
    from .facebook_ad_recipients import FacebookAdRecipients
    from .facebook_ad_recipients_segment_opts import FacebookAdRecipientsSegmentOpts
    from .facebook_ad_recipients_segment_opts_match import FacebookAdRecipientsSegmentOptsMatch
    from .facebook_ad_recipients_segment_opts_saved_segment_id import FacebookAdRecipientsSegmentOptsSavedSegmentId
    from .facebook_ad_recipients_segments import FacebookAdRecipientsSegments
    from .facebook_ad_recipients_segments_excluded_item import FacebookAdRecipientsSegmentsExcludedItem
    from .facebook_ad_recipients_segments_targets_item import FacebookAdRecipientsSegmentsTargetsItem
    from .facebook_ad_report_summary import FacebookAdReportSummary
    from .facebook_ad_report_summary_ecommerce import FacebookAdReportSummaryEcommerce
    from .facebook_ad_status import FacebookAdStatus
    from .facebook_ad_type import FacebookAdType
    from .facebook_ads import FacebookAds
    from .facebook_ads_audience import FacebookAdsAudience
    from .facebook_ads_audience_email_source import FacebookAdsAudienceEmailSource
    from .facebook_ads_audience_source_type import FacebookAdsAudienceSourceType
    from .facebook_ads_audience_targeting_specs import FacebookAdsAudienceTargetingSpecs
    from .facebook_ads_audience_targeting_specs_interests_item import FacebookAdsAudienceTargetingSpecsInterestsItem
    from .facebook_ads_audience_targeting_specs_locations import FacebookAdsAudienceTargetingSpecsLocations
    from .facebook_ads_audience_type import FacebookAdsAudienceType
    from .facebook_ads_budget import FacebookAdsBudget
    from .facebook_ads_channel import FacebookAdsChannel
    from .facebook_ads_content import FacebookAdsContent
    from .facebook_ads_content_attachments_item import FacebookAdsContentAttachmentsItem
    from .facebook_ads_feedback import FacebookAdsFeedback
    from .facebook_ads_links_item import FacebookAdsLinksItem
    from .facebook_ads_links_item_method import FacebookAdsLinksItemMethod
    from .facebook_ads_site import FacebookAdsSite
    from .gallery_file import GalleryFile
    from .gallery_file_links_item import GalleryFileLinksItem
    from .gallery_file_links_item_method import GalleryFileLinksItemMethod
    from .gallery_file_type import GalleryFileType
    from .growth_history import GrowthHistory
    from .growth_history_links_item import GrowthHistoryLinksItem
    from .growth_history_links_item_method import GrowthHistoryLinksItemMethod
    from .interest import Interest
    from .interest_category import InterestCategory
    from .interest_category_links_item import InterestCategoryLinksItem
    from .interest_category_links_item_method import InterestCategoryLinksItemMethod
    from .interest_category_type import InterestCategoryType
    from .interest_links_item import InterestLinksItem
    from .interest_links_item_method import InterestLinksItemMethod
    from .landing_page import LandingPage
    from .landing_page_links_item import LandingPageLinksItem
    from .landing_page_links_item_method import LandingPageLinksItemMethod
    from .landing_page_report import LandingPageReport
    from .landing_page_report_ecommerce import LandingPageReportEcommerce
    from .landing_page_report_links_item import LandingPageReportLinksItem
    from .landing_page_report_links_item_method import LandingPageReportLinksItemMethod
    from .landing_page_report_signup_tags_item import LandingPageReportSignupTagsItem
    from .landing_page_report_timeseries import LandingPageReportTimeseries
    from .landing_page_report_timeseries_daily_stats import LandingPageReportTimeseriesDailyStats
    from .landing_page_report_timeseries_daily_stats_clicks_item import LandingPageReportTimeseriesDailyStatsClicksItem
    from .landing_page_report_timeseries_daily_stats_unique_visits_item import (
        LandingPageReportTimeseriesDailyStatsUniqueVisitsItem,
    )
    from .landing_page_report_timeseries_daily_stats_visits_item import LandingPageReportTimeseriesDailyStatsVisitsItem
    from .landing_page_report_timeseries_weekly_stats import LandingPageReportTimeseriesWeeklyStats
    from .landing_page_report_timeseries_weekly_stats_clicks_item import (
        LandingPageReportTimeseriesWeeklyStatsClicksItem,
    )
    from .landing_page_report_timeseries_weekly_stats_unique_visits_item import (
        LandingPageReportTimeseriesWeeklyStatsUniqueVisitsItem,
    )
    from .landing_page_report_timeseries_weekly_stats_visits_item import (
        LandingPageReportTimeseriesWeeklyStatsVisitsItem,
    )
    from .landing_page_status import LandingPageStatus
    from .landing_page_tracking import LandingPageTracking
    from .list_ import List
    from .list_links_item import ListLinksItem
    from .list_links_item_method import ListLinksItemMethod
    from .list_members import ListMembers
    from .list_members_last_note import ListMembersLastNote
    from .list_members_links_item import ListMembersLinksItem
    from .list_members_links_item_method import ListMembersLinksItemMethod
    from .list_members_location import ListMembersLocation
    from .list_members_marketing_permissions_item import ListMembersMarketingPermissionsItem
    from .list_members_merge_fields_value import ListMembersMergeFieldsValue
    from .list_members_merge_fields_value_addr1 import ListMembersMergeFieldsValueAddr1
    from .list_members_sms_subscription_status import ListMembersSmsSubscriptionStatus
    from .list_members_stats import ListMembersStats
    from .list_members_stats_ecommerce_data import ListMembersStatsEcommerceData
    from .list_members_status import ListMembersStatus
    from .list_members_tags_item import ListMembersTagsItem
    from .list_options import ListOptions
    from .list_options_match import ListOptionsMatch
    from .list_type import ListType
    from .list_webhooks import ListWebhooks
    from .list_webhooks_events import ListWebhooksEvents
    from .list_webhooks_links_item import ListWebhooksLinksItem
    from .list_webhooks_links_item_method import ListWebhooksLinksItemMethod
    from .list_webhooks_sources import ListWebhooksSources
    from .lists_abuse_reports import ListsAbuseReports
    from .lists_abuse_reports_links_item import ListsAbuseReportsLinksItem
    from .lists_abuse_reports_links_item_method import ListsAbuseReportsLinksItemMethod
    from .lists_abuse_reports_merge_fields_value import ListsAbuseReportsMergeFieldsValue
    from .lists_abuse_reports_merge_fields_value_addr1 import ListsAbuseReportsMergeFieldsValueAddr1
    from .lists_post import ListsPost
    from .lists_post_last_note import ListsPostLastNote
    from .lists_post_links_item import ListsPostLinksItem
    from .lists_post_links_item_method import ListsPostLinksItemMethod
    from .lists_post_location import ListsPostLocation
    from .lists_post_stats import ListsPostStats
    from .lists_post_status import ListsPostStatus
    from .lists_post_tags_item import ListsPostTagsItem
    from .lists_segments_members import ListsSegmentsMembers
    from .lists_segments_members_last_note import ListsSegmentsMembersLastNote
    from .lists_segments_members_links_item import ListsSegmentsMembersLinksItem
    from .lists_segments_members_links_item_method import ListsSegmentsMembersLinksItemMethod
    from .lists_segments_members_location import ListsSegmentsMembersLocation
    from .lists_segments_members_merge_fields_value import ListsSegmentsMembersMergeFieldsValue
    from .lists_segments_members_merge_fields_value_addr1 import ListsSegmentsMembersMergeFieldsValueAddr1
    from .lists_segments_members_stats import ListsSegmentsMembersStats
    from .lists_segments_members_status import ListsSegmentsMembersStatus
    from .member_notes import MemberNotes
    from .member_notes_links_item import MemberNotesLinksItem
    from .member_notes_links_item_method import MemberNotesLinksItemMethod
    from .merge_field import MergeField
    from .merge_field_links_item import MergeFieldLinksItem
    from .merge_field_links_item_method import MergeFieldLinksItemMethod
    from .merge_field_options import MergeFieldOptions
    from .merge_field_type import MergeFieldType
    from .open_activity import OpenActivity
    from .open_activity_links_item import OpenActivityLinksItem
    from .open_activity_links_item_method import OpenActivityLinksItemMethod
    from .open_activity_merge_fields_value import OpenActivityMergeFieldsValue
    from .open_activity_merge_fields_value_addr1 import OpenActivityMergeFieldsValueAddr1
    from .open_activity_opens_item import OpenActivityOpensItem
    from .reporting_facebook_ad import ReportingFacebookAd
    from .reporting_facebook_ad_audience import ReportingFacebookAdAudience
    from .reporting_facebook_ad_audience_activity import ReportingFacebookAdAudienceActivity
    from .reporting_facebook_ad_audience_activity_clicks_item import ReportingFacebookAdAudienceActivityClicksItem
    from .reporting_facebook_ad_audience_activity_impressions_item import (
        ReportingFacebookAdAudienceActivityImpressionsItem,
    )
    from .reporting_facebook_ad_audience_activity_revenue_item import ReportingFacebookAdAudienceActivityRevenueItem
    from .reporting_facebook_ad_audience_email_source import ReportingFacebookAdAudienceEmailSource
    from .reporting_facebook_ad_audience_source_type import ReportingFacebookAdAudienceSourceType
    from .reporting_facebook_ad_audience_targeting_specs import ReportingFacebookAdAudienceTargetingSpecs
    from .reporting_facebook_ad_audience_targeting_specs_interests_item import (
        ReportingFacebookAdAudienceTargetingSpecsInterestsItem,
    )
    from .reporting_facebook_ad_audience_targeting_specs_locations import (
        ReportingFacebookAdAudienceTargetingSpecsLocations,
    )
    from .reporting_facebook_ad_audience_type import ReportingFacebookAdAudienceType
    from .reporting_facebook_ad_budget import ReportingFacebookAdBudget
    from .reporting_facebook_ad_channel import ReportingFacebookAdChannel
    from .reporting_facebook_ad_links_item import ReportingFacebookAdLinksItem
    from .reporting_facebook_ad_links_item_method import ReportingFacebookAdLinksItemMethod
    from .reporting_facebook_ad_report_summary import ReportingFacebookAdReportSummary
    from .reporting_facebook_ad_report_summary_average_daily_budget import (
        ReportingFacebookAdReportSummaryAverageDailyBudget,
    )
    from .reporting_facebook_ad_report_summary_average_order_amount import (
        ReportingFacebookAdReportSummaryAverageOrderAmount,
    )
    from .reporting_facebook_ad_report_summary_cost_per_click import ReportingFacebookAdReportSummaryCostPerClick
    from .reporting_facebook_ad_report_summary_ecommerce import ReportingFacebookAdReportSummaryEcommerce
    from .reporting_facebook_ad_report_summary_extended_at import ReportingFacebookAdReportSummaryExtendedAt
    from .segment_definition import SegmentDefinition
    from .segment_definition_contacts import SegmentDefinitionContacts
    from .segment_definition_contacts_email import SegmentDefinitionContactsEmail
    from .segment_definition_contacts_email_marketing_item import SegmentDefinitionContactsEmailMarketingItem
    from .segment_definition_contacts_email_marketing_item_consent import (
        SegmentDefinitionContactsEmailMarketingItemConsent,
    )
    from .segment_definition_contacts_email_marketing_item_reason import (
        SegmentDefinitionContactsEmailMarketingItemReason,
    )
    from .segment_definition_contacts_email_transactional_item import SegmentDefinitionContactsEmailTransactionalItem
    from .segment_definition_contacts_sms import SegmentDefinitionContactsSms
    from .segment_definition_contacts_sms_marketing_item import SegmentDefinitionContactsSmsMarketingItem
    from .segment_definition_contacts_sms_marketing_item_consent import SegmentDefinitionContactsSmsMarketingItemConsent
    from .segment_definition_contacts_sms_marketing_item_reason import SegmentDefinitionContactsSmsMarketingItemReason
    from .segment_definition_contacts_sms_transactional_item import SegmentDefinitionContactsSmsTransactionalItem
    from .segment_definition_contacts_whatsapp import SegmentDefinitionContactsWhatsapp
    from .segment_definition_contacts_whatsapp_marketing_item import SegmentDefinitionContactsWhatsappMarketingItem
    from .segment_definition_contacts_whatsapp_marketing_item_consent import (
        SegmentDefinitionContactsWhatsappMarketingItemConsent,
    )
    from .segment_definition_contacts_whatsapp_marketing_item_reason import (
        SegmentDefinitionContactsWhatsappMarketingItemReason,
    )
    from .segment_definition_contacts_whatsapp_transactional_item import (
        SegmentDefinitionContactsWhatsappTransactionalItem,
    )
    from .segment_definition_location import SegmentDefinitionLocation
    from .segment_definition_match import SegmentDefinitionMatch
    from .segment_definition_value_op import SegmentDefinitionValueOp
    from .segment_type import SegmentType
    from .segment_type_item import (
        SegmentTypeItem,
        SegmentTypeItem_AddressMerge,
        SegmentTypeItem_Aim,
        SegmentTypeItem_Automation,
        SegmentTypeItem_BirthdayMerge,
        SegmentTypeItem_CampaignPoll,
        SegmentTypeItem_Conversation,
        SegmentTypeItem_Date,
        SegmentTypeItem_DateMerge,
        SegmentTypeItem_EcommCategory,
        SegmentTypeItem_EcommNumber,
        SegmentTypeItem_EcommPurchased,
        SegmentTypeItem_EcommSpent,
        SegmentTypeItem_EcommStore,
        SegmentTypeItem_EmailAddress,
        SegmentTypeItem_EmailClient,
        SegmentTypeItem_FuzzySegment,
        SegmentTypeItem_GoalActivity,
        SegmentTypeItem_GoalTimestamp,
        SegmentTypeItem_Interests,
        SegmentTypeItem_IpGeoCountryState,
        SegmentTypeItem_IpGeoIn,
        SegmentTypeItem_IpGeoInZip,
        SegmentTypeItem_IpGeoUnknown,
        SegmentTypeItem_IpGeoZip,
        SegmentTypeItem_Language,
        SegmentTypeItem_MemberRating,
        SegmentTypeItem_NewSubscribers,
        SegmentTypeItem_PredictedAge,
        SegmentTypeItem_PredictedGender,
        SegmentTypeItem_SelectMerge,
        SegmentTypeItem_SignupSource,
        SegmentTypeItem_SocialAge,
        SegmentTypeItem_SocialGender,
        SegmentTypeItem_SocialInfluence,
        SegmentTypeItem_SocialNetworkFollow,
        SegmentTypeItem_SocialNetworkMember,
        SegmentTypeItem_StaticSegment,
        SegmentTypeItem_SurveyMonkey,
        SegmentTypeItem_TextMerge,
        SegmentTypeItem_Vip,
        SegmentTypeItem_ZipMerge,
    )
    from .segment_type_item_address_merge import SegmentTypeItemAddressMerge
    from .segment_type_item_address_merge_op import SegmentTypeItemAddressMergeOp
    from .segment_type_item_aim import SegmentTypeItemAim
    from .segment_type_item_aim_field import SegmentTypeItemAimField
    from .segment_type_item_aim_op import SegmentTypeItemAimOp
    from .segment_type_item_automation import SegmentTypeItemAutomation
    from .segment_type_item_automation_field import SegmentTypeItemAutomationField
    from .segment_type_item_automation_op import SegmentTypeItemAutomationOp
    from .segment_type_item_birthday_merge import SegmentTypeItemBirthdayMerge
    from .segment_type_item_birthday_merge_op import SegmentTypeItemBirthdayMergeOp
    from .segment_type_item_campaign_poll import SegmentTypeItemCampaignPoll
    from .segment_type_item_campaign_poll_field import SegmentTypeItemCampaignPollField
    from .segment_type_item_campaign_poll_op import SegmentTypeItemCampaignPollOp
    from .segment_type_item_conversation import SegmentTypeItemConversation
    from .segment_type_item_conversation_field import SegmentTypeItemConversationField
    from .segment_type_item_conversation_op import SegmentTypeItemConversationOp
    from .segment_type_item_date import SegmentTypeItemDate
    from .segment_type_item_date_field import SegmentTypeItemDateField
    from .segment_type_item_date_merge import SegmentTypeItemDateMerge
    from .segment_type_item_date_merge_op import SegmentTypeItemDateMergeOp
    from .segment_type_item_date_op import SegmentTypeItemDateOp
    from .segment_type_item_ecomm_category import SegmentTypeItemEcommCategory
    from .segment_type_item_ecomm_category_field import SegmentTypeItemEcommCategoryField
    from .segment_type_item_ecomm_category_op import SegmentTypeItemEcommCategoryOp
    from .segment_type_item_ecomm_number import SegmentTypeItemEcommNumber
    from .segment_type_item_ecomm_number_field import SegmentTypeItemEcommNumberField
    from .segment_type_item_ecomm_number_op import SegmentTypeItemEcommNumberOp
    from .segment_type_item_ecomm_number_value import SegmentTypeItemEcommNumberValue
    from .segment_type_item_ecomm_purchased import SegmentTypeItemEcommPurchased
    from .segment_type_item_ecomm_purchased_field import SegmentTypeItemEcommPurchasedField
    from .segment_type_item_ecomm_purchased_op import SegmentTypeItemEcommPurchasedOp
    from .segment_type_item_ecomm_spent import SegmentTypeItemEcommSpent
    from .segment_type_item_ecomm_spent_field import SegmentTypeItemEcommSpentField
    from .segment_type_item_ecomm_spent_op import SegmentTypeItemEcommSpentOp
    from .segment_type_item_ecomm_spent_value import SegmentTypeItemEcommSpentValue
    from .segment_type_item_ecomm_store import SegmentTypeItemEcommStore
    from .segment_type_item_ecomm_store_field import SegmentTypeItemEcommStoreField
    from .segment_type_item_ecomm_store_op import SegmentTypeItemEcommStoreOp
    from .segment_type_item_email_address import SegmentTypeItemEmailAddress
    from .segment_type_item_email_address_field import SegmentTypeItemEmailAddressField
    from .segment_type_item_email_address_op import SegmentTypeItemEmailAddressOp
    from .segment_type_item_email_client import SegmentTypeItemEmailClient
    from .segment_type_item_email_client_field import SegmentTypeItemEmailClientField
    from .segment_type_item_email_client_op import SegmentTypeItemEmailClientOp
    from .segment_type_item_fuzzy_segment import SegmentTypeItemFuzzySegment
    from .segment_type_item_fuzzy_segment_field import SegmentTypeItemFuzzySegmentField
    from .segment_type_item_fuzzy_segment_op import SegmentTypeItemFuzzySegmentOp
    from .segment_type_item_fuzzy_segment_value import SegmentTypeItemFuzzySegmentValue
    from .segment_type_item_goal_activity import SegmentTypeItemGoalActivity
    from .segment_type_item_goal_activity_field import SegmentTypeItemGoalActivityField
    from .segment_type_item_goal_activity_op import SegmentTypeItemGoalActivityOp
    from .segment_type_item_goal_timestamp import SegmentTypeItemGoalTimestamp
    from .segment_type_item_goal_timestamp_field import SegmentTypeItemGoalTimestampField
    from .segment_type_item_goal_timestamp_op import SegmentTypeItemGoalTimestampOp
    from .segment_type_item_interests import SegmentTypeItemInterests
    from .segment_type_item_interests_op import SegmentTypeItemInterestsOp
    from .segment_type_item_ip_geo_country_state import SegmentTypeItemIpGeoCountryState
    from .segment_type_item_ip_geo_country_state_field import SegmentTypeItemIpGeoCountryStateField
    from .segment_type_item_ip_geo_country_state_op import SegmentTypeItemIpGeoCountryStateOp
    from .segment_type_item_ip_geo_in import SegmentTypeItemIpGeoIn
    from .segment_type_item_ip_geo_in_field import SegmentTypeItemIpGeoInField
    from .segment_type_item_ip_geo_in_op import SegmentTypeItemIpGeoInOp
    from .segment_type_item_ip_geo_in_zip import SegmentTypeItemIpGeoInZip
    from .segment_type_item_ip_geo_in_zip_field import SegmentTypeItemIpGeoInZipField
    from .segment_type_item_ip_geo_in_zip_op import SegmentTypeItemIpGeoInZipOp
    from .segment_type_item_ip_geo_unknown import SegmentTypeItemIpGeoUnknown
    from .segment_type_item_ip_geo_unknown_field import SegmentTypeItemIpGeoUnknownField
    from .segment_type_item_ip_geo_unknown_op import SegmentTypeItemIpGeoUnknownOp
    from .segment_type_item_ip_geo_zip import SegmentTypeItemIpGeoZip
    from .segment_type_item_ip_geo_zip_field import SegmentTypeItemIpGeoZipField
    from .segment_type_item_ip_geo_zip_op import SegmentTypeItemIpGeoZipOp
    from .segment_type_item_language import SegmentTypeItemLanguage
    from .segment_type_item_language_field import SegmentTypeItemLanguageField
    from .segment_type_item_language_op import SegmentTypeItemLanguageOp
    from .segment_type_item_member_rating import SegmentTypeItemMemberRating
    from .segment_type_item_member_rating_field import SegmentTypeItemMemberRatingField
    from .segment_type_item_member_rating_op import SegmentTypeItemMemberRatingOp
    from .segment_type_item_member_rating_value import SegmentTypeItemMemberRatingValue
    from .segment_type_item_new_subscribers import SegmentTypeItemNewSubscribers
    from .segment_type_item_new_subscribers_field import SegmentTypeItemNewSubscribersField
    from .segment_type_item_new_subscribers_op import SegmentTypeItemNewSubscribersOp
    from .segment_type_item_predicted_age import SegmentTypeItemPredictedAge
    from .segment_type_item_predicted_age_field import SegmentTypeItemPredictedAgeField
    from .segment_type_item_predicted_age_op import SegmentTypeItemPredictedAgeOp
    from .segment_type_item_predicted_age_value import SegmentTypeItemPredictedAgeValue
    from .segment_type_item_predicted_gender import SegmentTypeItemPredictedGender
    from .segment_type_item_predicted_gender_field import SegmentTypeItemPredictedGenderField
    from .segment_type_item_predicted_gender_op import SegmentTypeItemPredictedGenderOp
    from .segment_type_item_predicted_gender_value import SegmentTypeItemPredictedGenderValue
    from .segment_type_item_select_merge import SegmentTypeItemSelectMerge
    from .segment_type_item_select_merge_op import SegmentTypeItemSelectMergeOp
    from .segment_type_item_signup_source import SegmentTypeItemSignupSource
    from .segment_type_item_signup_source_field import SegmentTypeItemSignupSourceField
    from .segment_type_item_signup_source_op import SegmentTypeItemSignupSourceOp
    from .segment_type_item_social_age import SegmentTypeItemSocialAge
    from .segment_type_item_social_age_field import SegmentTypeItemSocialAgeField
    from .segment_type_item_social_age_op import SegmentTypeItemSocialAgeOp
    from .segment_type_item_social_age_value import SegmentTypeItemSocialAgeValue
    from .segment_type_item_social_gender import SegmentTypeItemSocialGender
    from .segment_type_item_social_gender_field import SegmentTypeItemSocialGenderField
    from .segment_type_item_social_gender_op import SegmentTypeItemSocialGenderOp
    from .segment_type_item_social_gender_value import SegmentTypeItemSocialGenderValue
    from .segment_type_item_social_influence import SegmentTypeItemSocialInfluence
    from .segment_type_item_social_influence_field import SegmentTypeItemSocialInfluenceField
    from .segment_type_item_social_influence_op import SegmentTypeItemSocialInfluenceOp
    from .segment_type_item_social_network_follow import SegmentTypeItemSocialNetworkFollow
    from .segment_type_item_social_network_follow_field import SegmentTypeItemSocialNetworkFollowField
    from .segment_type_item_social_network_follow_op import SegmentTypeItemSocialNetworkFollowOp
    from .segment_type_item_social_network_follow_value import SegmentTypeItemSocialNetworkFollowValue
    from .segment_type_item_social_network_member import SegmentTypeItemSocialNetworkMember
    from .segment_type_item_social_network_member_field import SegmentTypeItemSocialNetworkMemberField
    from .segment_type_item_social_network_member_op import SegmentTypeItemSocialNetworkMemberOp
    from .segment_type_item_social_network_member_value import SegmentTypeItemSocialNetworkMemberValue
    from .segment_type_item_static_segment import SegmentTypeItemStaticSegment
    from .segment_type_item_static_segment_field import SegmentTypeItemStaticSegmentField
    from .segment_type_item_static_segment_op import SegmentTypeItemStaticSegmentOp
    from .segment_type_item_static_segment_value import SegmentTypeItemStaticSegmentValue
    from .segment_type_item_survey_monkey import SegmentTypeItemSurveyMonkey
    from .segment_type_item_survey_monkey_field import SegmentTypeItemSurveyMonkeyField
    from .segment_type_item_survey_monkey_op import SegmentTypeItemSurveyMonkeyOp
    from .segment_type_item_text_merge import SegmentTypeItemTextMerge
    from .segment_type_item_text_merge_op import SegmentTypeItemTextMergeOp
    from .segment_type_item_vip import SegmentTypeItemVip
    from .segment_type_item_vip_field import SegmentTypeItemVipField
    from .segment_type_item_vip_op import SegmentTypeItemVipOp
    from .segment_type_item_zip_merge import SegmentTypeItemZipMerge
    from .segment_type_item_zip_merge_op import SegmentTypeItemZipMergeOp
    from .sent_to import SentTo
    from .sent_to_absplit_group import SentToAbsplitGroup
    from .sent_to_links_item import SentToLinksItem
    from .sent_to_links_item_method import SentToLinksItemMethod
    from .sent_to_merge_fields_value import SentToMergeFieldsValue
    from .sent_to_merge_fields_value_addr1 import SentToMergeFieldsValueAddr1
    from .sent_to_status import SentToStatus
    from .signup_form import SignupForm
    from .signup_form_contents_item import SignupFormContentsItem
    from .signup_form_contents_item_section import SignupFormContentsItemSection
    from .signup_form_header import SignupFormHeader
    from .signup_form_header_image_align import SignupFormHeaderImageAlign
    from .signup_form_header_image_border_style import SignupFormHeaderImageBorderStyle
    from .signup_form_header_image_target import SignupFormHeaderImageTarget
    from .signup_form_links_item import SignupFormLinksItem
    from .signup_form_links_item_method import SignupFormLinksItemMethod
    from .signup_form_styles_item import SignupFormStylesItem
    from .signup_form_styles_item_options_item import SignupFormStylesItemOptionsItem
    from .signup_form_styles_item_selector import SignupFormStylesItemSelector
    from .sms_campaign import SmsCampaign
    from .sms_campaign_campaign_segments import SmsCampaignCampaignSegments
    from .sms_campaign_campaign_segments_exclusions_item import SmsCampaignCampaignSegmentsExclusionsItem
    from .sms_campaign_campaign_segments_inclusions_item import SmsCampaignCampaignSegmentsInclusionsItem
    from .sms_campaign_content import SmsCampaignContent
    from .sms_campaign_content_links_item import SmsCampaignContentLinksItem
    from .sms_campaign_content_links_item_method import SmsCampaignContentLinksItemMethod
    from .sms_campaign_content_media_item import SmsCampaignContentMediaItem
    from .sms_campaign_content_properties import SmsCampaignContentProperties
    from .sms_campaign_content_source import SmsCampaignContentSource
    from .sms_campaign_links_item import SmsCampaignLinksItem
    from .sms_campaign_links_item_method import SmsCampaignLinksItemMethod
    from .subscriber_in_automation_queue import SubscriberInAutomationQueue
    from .subscriber_in_automation_queue_links_item_item import SubscriberInAutomationQueueLinksItemItem
    from .subscriber_in_automation_queue_links_item_item_method import SubscriberInAutomationQueueLinksItemItemMethod
    from .subscriber_list import SubscriberList
    from .subscriber_list_campaign_defaults import SubscriberListCampaignDefaults
    from .subscriber_list_contact import SubscriberListContact
    from .subscriber_list_links_item import SubscriberListLinksItem
    from .subscriber_list_links_item_method import SubscriberListLinksItemMethod
    from .subscriber_list_stats import SubscriberListStats
    from .subscriber_list_visibility import SubscriberListVisibility
    from .subscriber_removed_from_automation_workflow import SubscriberRemovedFromAutomationWorkflow
    from .subscriber_removed_from_automation_workflow_links_item_item import (
        SubscriberRemovedFromAutomationWorkflowLinksItemItem,
    )
    from .subscriber_removed_from_automation_workflow_links_item_item_method import (
        SubscriberRemovedFromAutomationWorkflowLinksItemItemMethod,
    )
    from .survey_question_report import SurveyQuestionReport
    from .survey_question_report_contact_counts import SurveyQuestionReportContactCounts
    from .survey_question_report_merge_field import SurveyQuestionReportMergeField
    from .survey_question_report_merge_field_type import SurveyQuestionReportMergeFieldType
    from .survey_question_report_options_item import SurveyQuestionReportOptionsItem
    from .survey_question_report_type import SurveyQuestionReportType
    from .survey_section_request import SurveySectionRequest
    from .survey_section_request_question import SurveySectionRequestQuestion
    from .survey_section_request_question_options_item import SurveySectionRequestQuestionOptionsItem
    from .survey_section_request_question_type import SurveySectionRequestQuestionType
    from .survey_section_request_type import SurveySectionRequestType
    from .template_instance import TemplateInstance
    from .template_instance_content_type import TemplateInstanceContentType
    from .template_instance_links_item import TemplateInstanceLinksItem
    from .template_instance_links_item_method import TemplateInstanceLinksItemMethod
    from .unsubscribes import Unsubscribes
    from .unsubscribes_links_item import UnsubscribesLinksItem
    from .unsubscribes_links_item_method import UnsubscribesLinksItemMethod
    from .unsubscribes_merge_fields_value import UnsubscribesMergeFieldsValue
    from .unsubscribes_merge_fields_value_addr1 import UnsubscribesMergeFieldsValueAddr1
_dynamic_imports: typing.Dict[str, str] = {
    "AbTestingOptions": ".ab_testing_options",
    "AbTestingOptionsPickWinner": ".ab_testing_options_pick_winner",
    "AbTestingOptionsSplitTest": ".ab_testing_options_split_test",
    "AbTestingOptionsWaitUnits": ".ab_testing_options_wait_units",
    "AbuseComplaint": ".abuse_complaint",
    "AbuseComplaintLinksItem": ".abuse_complaint_links_item",
    "AbuseComplaintLinksItemMethod": ".abuse_complaint_links_item_method",
    "AbuseComplaintMergeFieldsValue": ".abuse_complaint_merge_fields_value",
    "AbuseComplaintMergeFieldsValueAddr1": ".abuse_complaint_merge_fields_value_addr1",
    "AddWebhook": ".add_webhook",
    "AddWebhookEvents": ".add_webhook_events",
    "AddWebhookSources": ".add_webhook_sources",
    "AudiencesContact": ".audiences_contact",
    "AudiencesContactEmailChannel": ".audiences_contact_email_channel",
    "AudiencesContactEmailChannelEffectiveSubscriptionStatus": ".audiences_contact_email_channel_effective_subscription_status",
    "AudiencesContactEmailChannelEffectiveSubscriptionStatusValue": ".audiences_contact_email_channel_effective_subscription_status_value",
    "AudiencesContactEmailChannelMarketingConsent": ".audiences_contact_email_channel_marketing_consent",
    "AudiencesContactEmailChannelMarketingConsentSource": ".audiences_contact_email_channel_marketing_consent_source",
    "AudiencesContactEmailChannelMarketingConsentStatus": ".audiences_contact_email_channel_marketing_consent_status",
    "AudiencesContactEmailChannelSource": ".audiences_contact_email_channel_source",
    "AudiencesContactLanguage": ".audiences_contact_language",
    "AudiencesContactMergeFieldsValue": ".audiences_contact_merge_fields_value",
    "AudiencesContactMergeFieldsValueAddr1": ".audiences_contact_merge_fields_value_addr1",
    "AudiencesContactSmsChannel": ".audiences_contact_sms_channel",
    "AudiencesContactSmsChannelEffectiveSubscriptionStatus": ".audiences_contact_sms_channel_effective_subscription_status",
    "AudiencesContactSmsChannelEffectiveSubscriptionStatusValue": ".audiences_contact_sms_channel_effective_subscription_status_value",
    "AudiencesContactSmsChannelMarketingConsent": ".audiences_contact_sms_channel_marketing_consent",
    "AudiencesContactSmsChannelMarketingConsentSource": ".audiences_contact_sms_channel_marketing_consent_source",
    "AudiencesContactSmsChannelMarketingConsentStatus": ".audiences_contact_sms_channel_marketing_consent_status",
    "AudiencesContactSmsChannelSource": ".audiences_contact_sms_channel_source",
    "AudiencesContactSource": ".audiences_contact_source",
    "AudiencesContactStatus": ".audiences_contact_status",
    "AutomationWorkflow": ".automation_workflow",
    "AutomationWorkflowEmail": ".automation_workflow_email",
    "AutomationWorkflowEmailDelay": ".automation_workflow_email_delay",
    "AutomationWorkflowEmailDelayAction": ".automation_workflow_email_delay_action",
    "AutomationWorkflowEmailDelayDirection": ".automation_workflow_email_delay_direction",
    "AutomationWorkflowEmailDelayType": ".automation_workflow_email_delay_type",
    "AutomationWorkflowEmailLinksItem": ".automation_workflow_email_links_item",
    "AutomationWorkflowEmailLinksItemMethod": ".automation_workflow_email_links_item_method",
    "AutomationWorkflowEmailRecipients": ".automation_workflow_email_recipients",
    "AutomationWorkflowEmailRecipientsSegmentOpts": ".automation_workflow_email_recipients_segment_opts",
    "AutomationWorkflowEmailRecipientsSegmentOptsMatch": ".automation_workflow_email_recipients_segment_opts_match",
    "AutomationWorkflowEmailRecipientsSegmentOptsSavedSegmentId": ".automation_workflow_email_recipients_segment_opts_saved_segment_id",
    "AutomationWorkflowEmailReportSummary": ".automation_workflow_email_report_summary",
    "AutomationWorkflowEmailSettings": ".automation_workflow_email_settings",
    "AutomationWorkflowEmailSocialCard": ".automation_workflow_email_social_card",
    "AutomationWorkflowEmailStatus": ".automation_workflow_email_status",
    "AutomationWorkflowEmailTracking": ".automation_workflow_email_tracking",
    "AutomationWorkflowEmailTrackingCapsule": ".automation_workflow_email_tracking_capsule",
    "AutomationWorkflowEmailTrackingSalesforce": ".automation_workflow_email_tracking_salesforce",
    "AutomationWorkflowEmailTriggerSettings": ".automation_workflow_email_trigger_settings",
    "AutomationWorkflowEmailTriggerSettingsRuntime": ".automation_workflow_email_trigger_settings_runtime",
    "AutomationWorkflowEmailTriggerSettingsRuntimeDaysItem": ".automation_workflow_email_trigger_settings_runtime_days_item",
    "AutomationWorkflowEmailTriggerSettingsRuntimeHours": ".automation_workflow_email_trigger_settings_runtime_hours",
    "AutomationWorkflowEmailTriggerSettingsRuntimeHoursType": ".automation_workflow_email_trigger_settings_runtime_hours_type",
    "AutomationWorkflowEmailTriggerSettingsWorkflowType": ".automation_workflow_email_trigger_settings_workflow_type",
    "AutomationWorkflowLinksItem": ".automation_workflow_links_item",
    "AutomationWorkflowLinksItemMethod": ".automation_workflow_links_item_method",
    "AutomationWorkflowRecipients": ".automation_workflow_recipients",
    "AutomationWorkflowReportSummary": ".automation_workflow_report_summary",
    "AutomationWorkflowSettings": ".automation_workflow_settings",
    "AutomationWorkflowStatus": ".automation_workflow_status",
    "AutomationWorkflowTracking": ".automation_workflow_tracking",
    "AutomationWorkflowTrackingCapsule": ".automation_workflow_tracking_capsule",
    "AutomationWorkflowTrackingSalesforce": ".automation_workflow_tracking_salesforce",
    "AutomationWorkflowTriggerSettings": ".automation_workflow_trigger_settings",
    "AutomationWorkflowTriggerSettingsRuntime": ".automation_workflow_trigger_settings_runtime",
    "AutomationWorkflowTriggerSettingsRuntimeDaysItem": ".automation_workflow_trigger_settings_runtime_days_item",
    "AutomationWorkflowTriggerSettingsRuntimeHours": ".automation_workflow_trigger_settings_runtime_hours",
    "AutomationWorkflowTriggerSettingsRuntimeHoursType": ".automation_workflow_trigger_settings_runtime_hours_type",
    "AutomationWorkflowTriggerSettingsWorkflowType": ".automation_workflow_trigger_settings_workflow_type",
    "Batch": ".batch",
    "BatchCompletedAt": ".batch_completed_at",
    "BatchCompletedAtOne": ".batch_completed_at_one",
    "BatchLinksItem": ".batch_links_item",
    "BatchLinksItemMethod": ".batch_links_item_method",
    "BatchStatus": ".batch_status",
    "BatchWebhook": ".batch_webhook",
    "BatchWebhookLinksItemItem": ".batch_webhook_links_item_item",
    "BatchWebhookLinksItemItemMethod": ".batch_webhook_links_item_item_method",
    "Campaign": ".campaign",
    "CampaignContent": ".campaign_content",
    "CampaignContentLinksItem": ".campaign_content_links_item",
    "CampaignContentLinksItemMethod": ".campaign_content_links_item_method",
    "CampaignContentVariateContentsItem": ".campaign_content_variate_contents_item",
    "CampaignDeliveryStatus": ".campaign_delivery_status",
    "CampaignDeliveryStatusStatus": ".campaign_delivery_status_status",
    "CampaignFeedback": ".campaign_feedback",
    "CampaignFeedbackLinksItem": ".campaign_feedback_links_item",
    "CampaignFeedbackLinksItemMethod": ".campaign_feedback_links_item_method",
    "CampaignFeedbackSource": ".campaign_feedback_source",
    "CampaignFolders": ".campaign_folders",
    "CampaignFoldersFoldersItem": ".campaign_folders_folders_item",
    "CampaignFoldersFoldersItemLinksItem": ".campaign_folders_folders_item_links_item",
    "CampaignFoldersFoldersItemLinksItemMethod": ".campaign_folders_folders_item_links_item_method",
    "CampaignFoldersLinksItem": ".campaign_folders_links_item",
    "CampaignFoldersLinksItemMethod": ".campaign_folders_links_item_method",
    "CampaignLinksItem": ".campaign_links_item",
    "CampaignLinksItemMethod": ".campaign_links_item_method",
    "CampaignRecipients": ".campaign_recipients",
    "CampaignRecipientsSegmentOpts": ".campaign_recipients_segment_opts",
    "CampaignRecipientsSegmentOptsMatch": ".campaign_recipients_segment_opts_match",
    "CampaignRecipientsSegmentOptsSavedSegmentId": ".campaign_recipients_segment_opts_saved_segment_id",
    "CampaignRecipientsSegments": ".campaign_recipients_segments",
    "CampaignRecipientsSegmentsExcludedItem": ".campaign_recipients_segments_excluded_item",
    "CampaignRecipientsSegmentsTargetsItem": ".campaign_recipients_segments_targets_item",
    "CampaignReport": ".campaign_report",
    "CampaignReportAbSplit": ".campaign_report_ab_split",
    "CampaignReportAbSplitA": ".campaign_report_ab_split_a",
    "CampaignReportAbSplitB": ".campaign_report_ab_split_b",
    "CampaignReportBounces": ".campaign_report_bounces",
    "CampaignReportClicks": ".campaign_report_clicks",
    "CampaignReportDeliveryStatus": ".campaign_report_delivery_status",
    "CampaignReportDeliveryStatusStatus": ".campaign_report_delivery_status_status",
    "CampaignReportEcommerce": ".campaign_report_ecommerce",
    "CampaignReportFacebookLikes": ".campaign_report_facebook_likes",
    "CampaignReportForwards": ".campaign_report_forwards",
    "CampaignReportIndustryStats": ".campaign_report_industry_stats",
    "CampaignReportLinksItem": ".campaign_report_links_item",
    "CampaignReportLinksItemMethod": ".campaign_report_links_item_method",
    "CampaignReportListStats": ".campaign_report_list_stats",
    "CampaignReportOpens": ".campaign_report_opens",
    "CampaignReportShareReport": ".campaign_report_share_report",
    "CampaignReportSummary": ".campaign_report_summary",
    "CampaignReportSummaryEcommerce": ".campaign_report_summary_ecommerce",
    "CampaignReportTimeseriesItem": ".campaign_report_timeseries_item",
    "CampaignReportTimewarpItem": ".campaign_report_timewarp_item",
    "CampaignRssOpts": ".campaign_rss_opts",
    "CampaignRssOptsFrequency": ".campaign_rss_opts_frequency",
    "CampaignRssOptsSchedule": ".campaign_rss_opts_schedule",
    "CampaignRssOptsScheduleDailySend": ".campaign_rss_opts_schedule_daily_send",
    "CampaignRssOptsScheduleWeeklySendDay": ".campaign_rss_opts_schedule_weekly_send_day",
    "CampaignSettings": ".campaign_settings",
    "CampaignSocialCard": ".campaign_social_card",
    "CampaignStatus": ".campaign_status",
    "CampaignTrackingOptions": ".campaign_tracking_options",
    "CampaignTrackingOptionsCapsule": ".campaign_tracking_options_capsule",
    "CampaignTrackingOptionsSalesforce": ".campaign_tracking_options_salesforce",
    "CampaignType": ".campaign_type",
    "CampaignVariateSettings": ".campaign_variate_settings",
    "CampaignVariateSettingsCombinationsItem": ".campaign_variate_settings_combinations_item",
    "CampaignVariateSettingsWinnerCriteria": ".campaign_variate_settings_winner_criteria",
    "Campaigns": ".campaigns",
    "CampaignsContentType": ".campaigns_content_type",
    "CampaignsDeliveryStatus": ".campaigns_delivery_status",
    "CampaignsDeliveryStatusStatus": ".campaigns_delivery_status_status",
    "CampaignsLinksItem": ".campaigns_links_item",
    "CampaignsLinksItemMethod": ".campaigns_links_item_method",
    "CampaignsRecipients": ".campaigns_recipients",
    "CampaignsRecipientsSegmentOpts": ".campaigns_recipients_segment_opts",
    "CampaignsRecipientsSegmentOptsMatch": ".campaigns_recipients_segment_opts_match",
    "CampaignsRecipientsSegmentOptsSavedSegmentId": ".campaigns_recipients_segment_opts_saved_segment_id",
    "CampaignsRecipientsSegments": ".campaigns_recipients_segments",
    "CampaignsRecipientsSegmentsExcludedItem": ".campaigns_recipients_segments_excluded_item",
    "CampaignsRecipientsSegmentsTargetsItem": ".campaigns_recipients_segments_targets_item",
    "CampaignsReportSummary": ".campaigns_report_summary",
    "CampaignsReportSummaryEcommerce": ".campaigns_report_summary_ecommerce",
    "CampaignsResendShortcutEligibility": ".campaigns_resend_shortcut_eligibility",
    "CampaignsResendShortcutEligibilityToNewSubscribers": ".campaigns_resend_shortcut_eligibility_to_new_subscribers",
    "CampaignsResendShortcutEligibilityToNonClickers": ".campaigns_resend_shortcut_eligibility_to_non_clickers",
    "CampaignsResendShortcutEligibilityToNonOpeners": ".campaigns_resend_shortcut_eligibility_to_non_openers",
    "CampaignsResendShortcutEligibilityToNonPurchasers": ".campaigns_resend_shortcut_eligibility_to_non_purchasers",
    "CampaignsResendShortcutUsage": ".campaigns_resend_shortcut_usage",
    "CampaignsResendShortcutUsageOriginalCampaign": ".campaigns_resend_shortcut_usage_original_campaign",
    "CampaignsResendShortcutUsageOriginalCampaignShortcutType": ".campaigns_resend_shortcut_usage_original_campaign_shortcut_type",
    "CampaignsResendShortcutUsageShortcutCampaignsItem": ".campaigns_resend_shortcut_usage_shortcut_campaigns_item",
    "CampaignsResendShortcutUsageShortcutCampaignsItemShortcutType": ".campaigns_resend_shortcut_usage_shortcut_campaigns_item_shortcut_type",
    "CampaignsResendShortcutUsageShortcutCampaignsItemStatus": ".campaigns_resend_shortcut_usage_shortcut_campaigns_item_status",
    "CampaignsRssOpts": ".campaigns_rss_opts",
    "CampaignsRssOptsFrequency": ".campaigns_rss_opts_frequency",
    "CampaignsRssOptsSchedule": ".campaigns_rss_opts_schedule",
    "CampaignsRssOptsScheduleDailySend": ".campaigns_rss_opts_schedule_daily_send",
    "CampaignsRssOptsScheduleWeeklySendDay": ".campaigns_rss_opts_schedule_weekly_send_day",
    "CampaignsSettings": ".campaigns_settings",
    "CampaignsSocialCard": ".campaigns_social_card",
    "CampaignsStatus": ".campaigns_status",
    "CampaignsType": ".campaigns_type",
    "CampaignsVariateSettings": ".campaigns_variate_settings",
    "CampaignsVariateSettingsCombinationsItem": ".campaigns_variate_settings_combinations_item",
    "CampaignsVariateSettingsWinnerCriteria": ".campaigns_variate_settings_winner_criteria",
    "ClickDetailMember": ".click_detail_member",
    "ClickDetailMemberLinksItem": ".click_detail_member_links_item",
    "ClickDetailMemberLinksItemMethod": ".click_detail_member_links_item_method",
    "ClickDetailMemberMergeFieldsValue": ".click_detail_member_merge_fields_value",
    "ClickDetailMemberMergeFieldsValueAddr1": ".click_detail_member_merge_fields_value_addr1",
    "ClickDetailReport": ".click_detail_report",
    "ClickDetailReportAbSplit": ".click_detail_report_ab_split",
    "ClickDetailReportAbSplitA": ".click_detail_report_ab_split_a",
    "ClickDetailReportAbSplitB": ".click_detail_report_ab_split_b",
    "ClickDetailReportLinksItem": ".click_detail_report_links_item",
    "ClickDetailReportLinksItemMethod": ".click_detail_report_links_item_method",
    "ConnectedSite": ".connected_site",
    "ConnectedSiteLinksItem": ".connected_site_links_item",
    "ConnectedSiteLinksItemMethod": ".connected_site_links_item_method",
    "ConnectedSiteSiteScript": ".connected_site_site_script",
    "ContentTooLargeErrorBody": ".content_too_large_error_body",
    "Conversation": ".conversation",
    "ConversationLastMessage": ".conversation_last_message",
    "ConversationLinksItem": ".conversation_links_item",
    "ConversationLinksItemMethod": ".conversation_links_item_method",
    "ConversationMessage": ".conversation_message",
    "ConversationMessageLinksItem": ".conversation_message_links_item",
    "ConversationMessageLinksItemMethod": ".conversation_message_links_item_method",
    "ECommerceCart": ".e_commerce_cart",
    "ECommerceCartLineItem": ".e_commerce_cart_line_item",
    "ECommerceCartLineItemLinksItem": ".e_commerce_cart_line_item_links_item",
    "ECommerceCartLineItemLinksItemMethod": ".e_commerce_cart_line_item_links_item_method",
    "ECommerceCartLinksItem": ".e_commerce_cart_links_item",
    "ECommerceCartLinksItemMethod": ".e_commerce_cart_links_item_method",
    "ECommerceCustomer": ".e_commerce_customer",
    "ECommerceCustomerAddress": ".e_commerce_customer_address",
    "ECommerceCustomerLinksItem": ".e_commerce_customer_links_item",
    "ECommerceCustomerLinksItemMethod": ".e_commerce_customer_links_item_method",
    "ECommerceCustomerTotalSpent": ".e_commerce_customer_total_spent",
    "ECommerceOrder": ".e_commerce_order",
    "ECommerceOrderBillingAddress": ".e_commerce_order_billing_address",
    "ECommerceOrderLineItem": ".e_commerce_order_line_item",
    "ECommerceOrderLineItemLinksItem": ".e_commerce_order_line_item_links_item",
    "ECommerceOrderLineItemLinksItemMethod": ".e_commerce_order_line_item_links_item_method",
    "ECommerceOrderLineItemPrice": ".e_commerce_order_line_item_price",
    "ECommerceOrderLinksItem": ".e_commerce_order_links_item",
    "ECommerceOrderLinksItemMethod": ".e_commerce_order_links_item_method",
    "ECommerceOrderOrderTotal": ".e_commerce_order_order_total",
    "ECommerceOrderOutreach": ".e_commerce_order_outreach",
    "ECommerceOrderPromosItem": ".e_commerce_order_promos_item",
    "ECommerceOrderPromosItemType": ".e_commerce_order_promos_item_type",
    "ECommerceOrderShippingAddress": ".e_commerce_order_shipping_address",
    "ECommerceOrderShippingTotal": ".e_commerce_order_shipping_total",
    "ECommerceOrderTaxTotal": ".e_commerce_order_tax_total",
    "ECommerceOrderTrackingCode": ".e_commerce_order_tracking_code",
    "ECommerceProduct": ".e_commerce_product",
    "ECommerceProductImagesItem": ".e_commerce_product_images_item",
    "ECommerceProductImagesItemLinksItem": ".e_commerce_product_images_item_links_item",
    "ECommerceProductImagesItemLinksItemMethod": ".e_commerce_product_images_item_links_item_method",
    "ECommerceProductLinksItem": ".e_commerce_product_links_item",
    "ECommerceProductLinksItemMethod": ".e_commerce_product_links_item_method",
    "ECommerceProductVariant": ".e_commerce_product_variant",
    "ECommerceProductVariantLinksItem": ".e_commerce_product_variant_links_item",
    "ECommerceProductVariantLinksItemMethod": ".e_commerce_product_variant_links_item_method",
    "ECommercePromoCode": ".e_commerce_promo_code",
    "ECommercePromoCodeLinksItem": ".e_commerce_promo_code_links_item",
    "ECommercePromoCodeLinksItemMethod": ".e_commerce_promo_code_links_item_method",
    "ECommercePromoRule": ".e_commerce_promo_rule",
    "ECommercePromoRuleLinksItem": ".e_commerce_promo_rule_links_item",
    "ECommercePromoRuleLinksItemMethod": ".e_commerce_promo_rule_links_item_method",
    "ECommercePromoRuleTarget": ".e_commerce_promo_rule_target",
    "ECommercePromoRuleType": ".e_commerce_promo_rule_type",
    "ECommerceStore": ".e_commerce_store",
    "ECommerceStoreAddress": ".e_commerce_store_address",
    "ECommerceStoreAutomations": ".e_commerce_store_automations",
    "ECommerceStoreAutomationsAbandonedBrowse": ".e_commerce_store_automations_abandoned_browse",
    "ECommerceStoreAutomationsAbandonedBrowseStatus": ".e_commerce_store_automations_abandoned_browse_status",
    "ECommerceStoreAutomationsAbandonedCart": ".e_commerce_store_automations_abandoned_cart",
    "ECommerceStoreAutomationsAbandonedCartStatus": ".e_commerce_store_automations_abandoned_cart_status",
    "ECommerceStoreConnectedSite": ".e_commerce_store_connected_site",
    "ECommerceStoreConnectedSiteSiteScript": ".e_commerce_store_connected_site_site_script",
    "ECommerceStoreLinksItem": ".e_commerce_store_links_item",
    "ECommerceStoreLinksItemMethod": ".e_commerce_store_links_item_method",
    "EcommerceStoresCartsPatch": ".ecommerce_stores_carts_patch",
    "EcommerceStoresCartsPatchAddress": ".ecommerce_stores_carts_patch_address",
    "EcommerceStoresCartsPatchTotalSpent": ".ecommerce_stores_carts_patch_total_spent",
    "EcommerceStoresCartsPost": ".ecommerce_stores_carts_post",
    "EcommerceStoresCartsPostAddress": ".ecommerce_stores_carts_post_address",
    "EcommerceStoresOrdersPost": ".ecommerce_stores_orders_post",
    "EcommerceStoresOrdersPostId": ".ecommerce_stores_orders_post_id",
    "EcommerceStoresOrdersPostImagesItem": ".ecommerce_stores_orders_post_images_item",
    "EcommerceStoresOrdersPostImagesItemVariantIdsItem": ".ecommerce_stores_orders_post_images_item_variant_ids_item",
    "EcommerceStoresOrdersPostVariantsItem": ".ecommerce_stores_orders_post_variants_item",
    "EcommerceStoresOrdersPostVariantsItemId": ".ecommerce_stores_orders_post_variants_item_id",
    "EcommerceStoresOrdersPostVariantsItemPrice": ".ecommerce_stores_orders_post_variants_item_price",
    "EmailActivity": ".email_activity",
    "EmailActivityActivityItem": ".email_activity_activity_item",
    "EmailActivityLinksItem": ".email_activity_links_item",
    "EmailActivityLinksItemMethod": ".email_activity_links_item_method",
    "FacebookAd": ".facebook_ad",
    "FacebookAdRecipients": ".facebook_ad_recipients",
    "FacebookAdRecipientsSegmentOpts": ".facebook_ad_recipients_segment_opts",
    "FacebookAdRecipientsSegmentOptsMatch": ".facebook_ad_recipients_segment_opts_match",
    "FacebookAdRecipientsSegmentOptsSavedSegmentId": ".facebook_ad_recipients_segment_opts_saved_segment_id",
    "FacebookAdRecipientsSegments": ".facebook_ad_recipients_segments",
    "FacebookAdRecipientsSegmentsExcludedItem": ".facebook_ad_recipients_segments_excluded_item",
    "FacebookAdRecipientsSegmentsTargetsItem": ".facebook_ad_recipients_segments_targets_item",
    "FacebookAdReportSummary": ".facebook_ad_report_summary",
    "FacebookAdReportSummaryEcommerce": ".facebook_ad_report_summary_ecommerce",
    "FacebookAdStatus": ".facebook_ad_status",
    "FacebookAdType": ".facebook_ad_type",
    "FacebookAds": ".facebook_ads",
    "FacebookAdsAudience": ".facebook_ads_audience",
    "FacebookAdsAudienceEmailSource": ".facebook_ads_audience_email_source",
    "FacebookAdsAudienceSourceType": ".facebook_ads_audience_source_type",
    "FacebookAdsAudienceTargetingSpecs": ".facebook_ads_audience_targeting_specs",
    "FacebookAdsAudienceTargetingSpecsInterestsItem": ".facebook_ads_audience_targeting_specs_interests_item",
    "FacebookAdsAudienceTargetingSpecsLocations": ".facebook_ads_audience_targeting_specs_locations",
    "FacebookAdsAudienceType": ".facebook_ads_audience_type",
    "FacebookAdsBudget": ".facebook_ads_budget",
    "FacebookAdsChannel": ".facebook_ads_channel",
    "FacebookAdsContent": ".facebook_ads_content",
    "FacebookAdsContentAttachmentsItem": ".facebook_ads_content_attachments_item",
    "FacebookAdsFeedback": ".facebook_ads_feedback",
    "FacebookAdsLinksItem": ".facebook_ads_links_item",
    "FacebookAdsLinksItemMethod": ".facebook_ads_links_item_method",
    "FacebookAdsSite": ".facebook_ads_site",
    "GalleryFile": ".gallery_file",
    "GalleryFileLinksItem": ".gallery_file_links_item",
    "GalleryFileLinksItemMethod": ".gallery_file_links_item_method",
    "GalleryFileType": ".gallery_file_type",
    "GrowthHistory": ".growth_history",
    "GrowthHistoryLinksItem": ".growth_history_links_item",
    "GrowthHistoryLinksItemMethod": ".growth_history_links_item_method",
    "Interest": ".interest",
    "InterestCategory": ".interest_category",
    "InterestCategoryLinksItem": ".interest_category_links_item",
    "InterestCategoryLinksItemMethod": ".interest_category_links_item_method",
    "InterestCategoryType": ".interest_category_type",
    "InterestLinksItem": ".interest_links_item",
    "InterestLinksItemMethod": ".interest_links_item_method",
    "LandingPage": ".landing_page",
    "LandingPageLinksItem": ".landing_page_links_item",
    "LandingPageLinksItemMethod": ".landing_page_links_item_method",
    "LandingPageReport": ".landing_page_report",
    "LandingPageReportEcommerce": ".landing_page_report_ecommerce",
    "LandingPageReportLinksItem": ".landing_page_report_links_item",
    "LandingPageReportLinksItemMethod": ".landing_page_report_links_item_method",
    "LandingPageReportSignupTagsItem": ".landing_page_report_signup_tags_item",
    "LandingPageReportTimeseries": ".landing_page_report_timeseries",
    "LandingPageReportTimeseriesDailyStats": ".landing_page_report_timeseries_daily_stats",
    "LandingPageReportTimeseriesDailyStatsClicksItem": ".landing_page_report_timeseries_daily_stats_clicks_item",
    "LandingPageReportTimeseriesDailyStatsUniqueVisitsItem": ".landing_page_report_timeseries_daily_stats_unique_visits_item",
    "LandingPageReportTimeseriesDailyStatsVisitsItem": ".landing_page_report_timeseries_daily_stats_visits_item",
    "LandingPageReportTimeseriesWeeklyStats": ".landing_page_report_timeseries_weekly_stats",
    "LandingPageReportTimeseriesWeeklyStatsClicksItem": ".landing_page_report_timeseries_weekly_stats_clicks_item",
    "LandingPageReportTimeseriesWeeklyStatsUniqueVisitsItem": ".landing_page_report_timeseries_weekly_stats_unique_visits_item",
    "LandingPageReportTimeseriesWeeklyStatsVisitsItem": ".landing_page_report_timeseries_weekly_stats_visits_item",
    "LandingPageStatus": ".landing_page_status",
    "LandingPageTracking": ".landing_page_tracking",
    "List": ".list_",
    "ListLinksItem": ".list_links_item",
    "ListLinksItemMethod": ".list_links_item_method",
    "ListMembers": ".list_members",
    "ListMembersLastNote": ".list_members_last_note",
    "ListMembersLinksItem": ".list_members_links_item",
    "ListMembersLinksItemMethod": ".list_members_links_item_method",
    "ListMembersLocation": ".list_members_location",
    "ListMembersMarketingPermissionsItem": ".list_members_marketing_permissions_item",
    "ListMembersMergeFieldsValue": ".list_members_merge_fields_value",
    "ListMembersMergeFieldsValueAddr1": ".list_members_merge_fields_value_addr1",
    "ListMembersSmsSubscriptionStatus": ".list_members_sms_subscription_status",
    "ListMembersStats": ".list_members_stats",
    "ListMembersStatsEcommerceData": ".list_members_stats_ecommerce_data",
    "ListMembersStatus": ".list_members_status",
    "ListMembersTagsItem": ".list_members_tags_item",
    "ListOptions": ".list_options",
    "ListOptionsMatch": ".list_options_match",
    "ListType": ".list_type",
    "ListWebhooks": ".list_webhooks",
    "ListWebhooksEvents": ".list_webhooks_events",
    "ListWebhooksLinksItem": ".list_webhooks_links_item",
    "ListWebhooksLinksItemMethod": ".list_webhooks_links_item_method",
    "ListWebhooksSources": ".list_webhooks_sources",
    "ListsAbuseReports": ".lists_abuse_reports",
    "ListsAbuseReportsLinksItem": ".lists_abuse_reports_links_item",
    "ListsAbuseReportsLinksItemMethod": ".lists_abuse_reports_links_item_method",
    "ListsAbuseReportsMergeFieldsValue": ".lists_abuse_reports_merge_fields_value",
    "ListsAbuseReportsMergeFieldsValueAddr1": ".lists_abuse_reports_merge_fields_value_addr1",
    "ListsPost": ".lists_post",
    "ListsPostLastNote": ".lists_post_last_note",
    "ListsPostLinksItem": ".lists_post_links_item",
    "ListsPostLinksItemMethod": ".lists_post_links_item_method",
    "ListsPostLocation": ".lists_post_location",
    "ListsPostStats": ".lists_post_stats",
    "ListsPostStatus": ".lists_post_status",
    "ListsPostTagsItem": ".lists_post_tags_item",
    "ListsSegmentsMembers": ".lists_segments_members",
    "ListsSegmentsMembersLastNote": ".lists_segments_members_last_note",
    "ListsSegmentsMembersLinksItem": ".lists_segments_members_links_item",
    "ListsSegmentsMembersLinksItemMethod": ".lists_segments_members_links_item_method",
    "ListsSegmentsMembersLocation": ".lists_segments_members_location",
    "ListsSegmentsMembersMergeFieldsValue": ".lists_segments_members_merge_fields_value",
    "ListsSegmentsMembersMergeFieldsValueAddr1": ".lists_segments_members_merge_fields_value_addr1",
    "ListsSegmentsMembersStats": ".lists_segments_members_stats",
    "ListsSegmentsMembersStatus": ".lists_segments_members_status",
    "MemberNotes": ".member_notes",
    "MemberNotesLinksItem": ".member_notes_links_item",
    "MemberNotesLinksItemMethod": ".member_notes_links_item_method",
    "MergeField": ".merge_field",
    "MergeFieldLinksItem": ".merge_field_links_item",
    "MergeFieldLinksItemMethod": ".merge_field_links_item_method",
    "MergeFieldOptions": ".merge_field_options",
    "MergeFieldType": ".merge_field_type",
    "OpenActivity": ".open_activity",
    "OpenActivityLinksItem": ".open_activity_links_item",
    "OpenActivityLinksItemMethod": ".open_activity_links_item_method",
    "OpenActivityMergeFieldsValue": ".open_activity_merge_fields_value",
    "OpenActivityMergeFieldsValueAddr1": ".open_activity_merge_fields_value_addr1",
    "OpenActivityOpensItem": ".open_activity_opens_item",
    "ReportingFacebookAd": ".reporting_facebook_ad",
    "ReportingFacebookAdAudience": ".reporting_facebook_ad_audience",
    "ReportingFacebookAdAudienceActivity": ".reporting_facebook_ad_audience_activity",
    "ReportingFacebookAdAudienceActivityClicksItem": ".reporting_facebook_ad_audience_activity_clicks_item",
    "ReportingFacebookAdAudienceActivityImpressionsItem": ".reporting_facebook_ad_audience_activity_impressions_item",
    "ReportingFacebookAdAudienceActivityRevenueItem": ".reporting_facebook_ad_audience_activity_revenue_item",
    "ReportingFacebookAdAudienceEmailSource": ".reporting_facebook_ad_audience_email_source",
    "ReportingFacebookAdAudienceSourceType": ".reporting_facebook_ad_audience_source_type",
    "ReportingFacebookAdAudienceTargetingSpecs": ".reporting_facebook_ad_audience_targeting_specs",
    "ReportingFacebookAdAudienceTargetingSpecsInterestsItem": ".reporting_facebook_ad_audience_targeting_specs_interests_item",
    "ReportingFacebookAdAudienceTargetingSpecsLocations": ".reporting_facebook_ad_audience_targeting_specs_locations",
    "ReportingFacebookAdAudienceType": ".reporting_facebook_ad_audience_type",
    "ReportingFacebookAdBudget": ".reporting_facebook_ad_budget",
    "ReportingFacebookAdChannel": ".reporting_facebook_ad_channel",
    "ReportingFacebookAdLinksItem": ".reporting_facebook_ad_links_item",
    "ReportingFacebookAdLinksItemMethod": ".reporting_facebook_ad_links_item_method",
    "ReportingFacebookAdReportSummary": ".reporting_facebook_ad_report_summary",
    "ReportingFacebookAdReportSummaryAverageDailyBudget": ".reporting_facebook_ad_report_summary_average_daily_budget",
    "ReportingFacebookAdReportSummaryAverageOrderAmount": ".reporting_facebook_ad_report_summary_average_order_amount",
    "ReportingFacebookAdReportSummaryCostPerClick": ".reporting_facebook_ad_report_summary_cost_per_click",
    "ReportingFacebookAdReportSummaryEcommerce": ".reporting_facebook_ad_report_summary_ecommerce",
    "ReportingFacebookAdReportSummaryExtendedAt": ".reporting_facebook_ad_report_summary_extended_at",
    "SegmentDefinition": ".segment_definition",
    "SegmentDefinitionContacts": ".segment_definition_contacts",
    "SegmentDefinitionContactsEmail": ".segment_definition_contacts_email",
    "SegmentDefinitionContactsEmailMarketingItem": ".segment_definition_contacts_email_marketing_item",
    "SegmentDefinitionContactsEmailMarketingItemConsent": ".segment_definition_contacts_email_marketing_item_consent",
    "SegmentDefinitionContactsEmailMarketingItemReason": ".segment_definition_contacts_email_marketing_item_reason",
    "SegmentDefinitionContactsEmailTransactionalItem": ".segment_definition_contacts_email_transactional_item",
    "SegmentDefinitionContactsSms": ".segment_definition_contacts_sms",
    "SegmentDefinitionContactsSmsMarketingItem": ".segment_definition_contacts_sms_marketing_item",
    "SegmentDefinitionContactsSmsMarketingItemConsent": ".segment_definition_contacts_sms_marketing_item_consent",
    "SegmentDefinitionContactsSmsMarketingItemReason": ".segment_definition_contacts_sms_marketing_item_reason",
    "SegmentDefinitionContactsSmsTransactionalItem": ".segment_definition_contacts_sms_transactional_item",
    "SegmentDefinitionContactsWhatsapp": ".segment_definition_contacts_whatsapp",
    "SegmentDefinitionContactsWhatsappMarketingItem": ".segment_definition_contacts_whatsapp_marketing_item",
    "SegmentDefinitionContactsWhatsappMarketingItemConsent": ".segment_definition_contacts_whatsapp_marketing_item_consent",
    "SegmentDefinitionContactsWhatsappMarketingItemReason": ".segment_definition_contacts_whatsapp_marketing_item_reason",
    "SegmentDefinitionContactsWhatsappTransactionalItem": ".segment_definition_contacts_whatsapp_transactional_item",
    "SegmentDefinitionLocation": ".segment_definition_location",
    "SegmentDefinitionMatch": ".segment_definition_match",
    "SegmentDefinitionValueOp": ".segment_definition_value_op",
    "SegmentType": ".segment_type",
    "SegmentTypeItem": ".segment_type_item",
    "SegmentTypeItemAddressMerge": ".segment_type_item_address_merge",
    "SegmentTypeItemAddressMergeOp": ".segment_type_item_address_merge_op",
    "SegmentTypeItemAim": ".segment_type_item_aim",
    "SegmentTypeItemAimField": ".segment_type_item_aim_field",
    "SegmentTypeItemAimOp": ".segment_type_item_aim_op",
    "SegmentTypeItemAutomation": ".segment_type_item_automation",
    "SegmentTypeItemAutomationField": ".segment_type_item_automation_field",
    "SegmentTypeItemAutomationOp": ".segment_type_item_automation_op",
    "SegmentTypeItemBirthdayMerge": ".segment_type_item_birthday_merge",
    "SegmentTypeItemBirthdayMergeOp": ".segment_type_item_birthday_merge_op",
    "SegmentTypeItemCampaignPoll": ".segment_type_item_campaign_poll",
    "SegmentTypeItemCampaignPollField": ".segment_type_item_campaign_poll_field",
    "SegmentTypeItemCampaignPollOp": ".segment_type_item_campaign_poll_op",
    "SegmentTypeItemConversation": ".segment_type_item_conversation",
    "SegmentTypeItemConversationField": ".segment_type_item_conversation_field",
    "SegmentTypeItemConversationOp": ".segment_type_item_conversation_op",
    "SegmentTypeItemDate": ".segment_type_item_date",
    "SegmentTypeItemDateField": ".segment_type_item_date_field",
    "SegmentTypeItemDateMerge": ".segment_type_item_date_merge",
    "SegmentTypeItemDateMergeOp": ".segment_type_item_date_merge_op",
    "SegmentTypeItemDateOp": ".segment_type_item_date_op",
    "SegmentTypeItemEcommCategory": ".segment_type_item_ecomm_category",
    "SegmentTypeItemEcommCategoryField": ".segment_type_item_ecomm_category_field",
    "SegmentTypeItemEcommCategoryOp": ".segment_type_item_ecomm_category_op",
    "SegmentTypeItemEcommNumber": ".segment_type_item_ecomm_number",
    "SegmentTypeItemEcommNumberField": ".segment_type_item_ecomm_number_field",
    "SegmentTypeItemEcommNumberOp": ".segment_type_item_ecomm_number_op",
    "SegmentTypeItemEcommNumberValue": ".segment_type_item_ecomm_number_value",
    "SegmentTypeItemEcommPurchased": ".segment_type_item_ecomm_purchased",
    "SegmentTypeItemEcommPurchasedField": ".segment_type_item_ecomm_purchased_field",
    "SegmentTypeItemEcommPurchasedOp": ".segment_type_item_ecomm_purchased_op",
    "SegmentTypeItemEcommSpent": ".segment_type_item_ecomm_spent",
    "SegmentTypeItemEcommSpentField": ".segment_type_item_ecomm_spent_field",
    "SegmentTypeItemEcommSpentOp": ".segment_type_item_ecomm_spent_op",
    "SegmentTypeItemEcommSpentValue": ".segment_type_item_ecomm_spent_value",
    "SegmentTypeItemEcommStore": ".segment_type_item_ecomm_store",
    "SegmentTypeItemEcommStoreField": ".segment_type_item_ecomm_store_field",
    "SegmentTypeItemEcommStoreOp": ".segment_type_item_ecomm_store_op",
    "SegmentTypeItemEmailAddress": ".segment_type_item_email_address",
    "SegmentTypeItemEmailAddressField": ".segment_type_item_email_address_field",
    "SegmentTypeItemEmailAddressOp": ".segment_type_item_email_address_op",
    "SegmentTypeItemEmailClient": ".segment_type_item_email_client",
    "SegmentTypeItemEmailClientField": ".segment_type_item_email_client_field",
    "SegmentTypeItemEmailClientOp": ".segment_type_item_email_client_op",
    "SegmentTypeItemFuzzySegment": ".segment_type_item_fuzzy_segment",
    "SegmentTypeItemFuzzySegmentField": ".segment_type_item_fuzzy_segment_field",
    "SegmentTypeItemFuzzySegmentOp": ".segment_type_item_fuzzy_segment_op",
    "SegmentTypeItemFuzzySegmentValue": ".segment_type_item_fuzzy_segment_value",
    "SegmentTypeItemGoalActivity": ".segment_type_item_goal_activity",
    "SegmentTypeItemGoalActivityField": ".segment_type_item_goal_activity_field",
    "SegmentTypeItemGoalActivityOp": ".segment_type_item_goal_activity_op",
    "SegmentTypeItemGoalTimestamp": ".segment_type_item_goal_timestamp",
    "SegmentTypeItemGoalTimestampField": ".segment_type_item_goal_timestamp_field",
    "SegmentTypeItemGoalTimestampOp": ".segment_type_item_goal_timestamp_op",
    "SegmentTypeItemInterests": ".segment_type_item_interests",
    "SegmentTypeItemInterestsOp": ".segment_type_item_interests_op",
    "SegmentTypeItemIpGeoCountryState": ".segment_type_item_ip_geo_country_state",
    "SegmentTypeItemIpGeoCountryStateField": ".segment_type_item_ip_geo_country_state_field",
    "SegmentTypeItemIpGeoCountryStateOp": ".segment_type_item_ip_geo_country_state_op",
    "SegmentTypeItemIpGeoIn": ".segment_type_item_ip_geo_in",
    "SegmentTypeItemIpGeoInField": ".segment_type_item_ip_geo_in_field",
    "SegmentTypeItemIpGeoInOp": ".segment_type_item_ip_geo_in_op",
    "SegmentTypeItemIpGeoInZip": ".segment_type_item_ip_geo_in_zip",
    "SegmentTypeItemIpGeoInZipField": ".segment_type_item_ip_geo_in_zip_field",
    "SegmentTypeItemIpGeoInZipOp": ".segment_type_item_ip_geo_in_zip_op",
    "SegmentTypeItemIpGeoUnknown": ".segment_type_item_ip_geo_unknown",
    "SegmentTypeItemIpGeoUnknownField": ".segment_type_item_ip_geo_unknown_field",
    "SegmentTypeItemIpGeoUnknownOp": ".segment_type_item_ip_geo_unknown_op",
    "SegmentTypeItemIpGeoZip": ".segment_type_item_ip_geo_zip",
    "SegmentTypeItemIpGeoZipField": ".segment_type_item_ip_geo_zip_field",
    "SegmentTypeItemIpGeoZipOp": ".segment_type_item_ip_geo_zip_op",
    "SegmentTypeItemLanguage": ".segment_type_item_language",
    "SegmentTypeItemLanguageField": ".segment_type_item_language_field",
    "SegmentTypeItemLanguageOp": ".segment_type_item_language_op",
    "SegmentTypeItemMemberRating": ".segment_type_item_member_rating",
    "SegmentTypeItemMemberRatingField": ".segment_type_item_member_rating_field",
    "SegmentTypeItemMemberRatingOp": ".segment_type_item_member_rating_op",
    "SegmentTypeItemMemberRatingValue": ".segment_type_item_member_rating_value",
    "SegmentTypeItemNewSubscribers": ".segment_type_item_new_subscribers",
    "SegmentTypeItemNewSubscribersField": ".segment_type_item_new_subscribers_field",
    "SegmentTypeItemNewSubscribersOp": ".segment_type_item_new_subscribers_op",
    "SegmentTypeItemPredictedAge": ".segment_type_item_predicted_age",
    "SegmentTypeItemPredictedAgeField": ".segment_type_item_predicted_age_field",
    "SegmentTypeItemPredictedAgeOp": ".segment_type_item_predicted_age_op",
    "SegmentTypeItemPredictedAgeValue": ".segment_type_item_predicted_age_value",
    "SegmentTypeItemPredictedGender": ".segment_type_item_predicted_gender",
    "SegmentTypeItemPredictedGenderField": ".segment_type_item_predicted_gender_field",
    "SegmentTypeItemPredictedGenderOp": ".segment_type_item_predicted_gender_op",
    "SegmentTypeItemPredictedGenderValue": ".segment_type_item_predicted_gender_value",
    "SegmentTypeItemSelectMerge": ".segment_type_item_select_merge",
    "SegmentTypeItemSelectMergeOp": ".segment_type_item_select_merge_op",
    "SegmentTypeItemSignupSource": ".segment_type_item_signup_source",
    "SegmentTypeItemSignupSourceField": ".segment_type_item_signup_source_field",
    "SegmentTypeItemSignupSourceOp": ".segment_type_item_signup_source_op",
    "SegmentTypeItemSocialAge": ".segment_type_item_social_age",
    "SegmentTypeItemSocialAgeField": ".segment_type_item_social_age_field",
    "SegmentTypeItemSocialAgeOp": ".segment_type_item_social_age_op",
    "SegmentTypeItemSocialAgeValue": ".segment_type_item_social_age_value",
    "SegmentTypeItemSocialGender": ".segment_type_item_social_gender",
    "SegmentTypeItemSocialGenderField": ".segment_type_item_social_gender_field",
    "SegmentTypeItemSocialGenderOp": ".segment_type_item_social_gender_op",
    "SegmentTypeItemSocialGenderValue": ".segment_type_item_social_gender_value",
    "SegmentTypeItemSocialInfluence": ".segment_type_item_social_influence",
    "SegmentTypeItemSocialInfluenceField": ".segment_type_item_social_influence_field",
    "SegmentTypeItemSocialInfluenceOp": ".segment_type_item_social_influence_op",
    "SegmentTypeItemSocialNetworkFollow": ".segment_type_item_social_network_follow",
    "SegmentTypeItemSocialNetworkFollowField": ".segment_type_item_social_network_follow_field",
    "SegmentTypeItemSocialNetworkFollowOp": ".segment_type_item_social_network_follow_op",
    "SegmentTypeItemSocialNetworkFollowValue": ".segment_type_item_social_network_follow_value",
    "SegmentTypeItemSocialNetworkMember": ".segment_type_item_social_network_member",
    "SegmentTypeItemSocialNetworkMemberField": ".segment_type_item_social_network_member_field",
    "SegmentTypeItemSocialNetworkMemberOp": ".segment_type_item_social_network_member_op",
    "SegmentTypeItemSocialNetworkMemberValue": ".segment_type_item_social_network_member_value",
    "SegmentTypeItemStaticSegment": ".segment_type_item_static_segment",
    "SegmentTypeItemStaticSegmentField": ".segment_type_item_static_segment_field",
    "SegmentTypeItemStaticSegmentOp": ".segment_type_item_static_segment_op",
    "SegmentTypeItemStaticSegmentValue": ".segment_type_item_static_segment_value",
    "SegmentTypeItemSurveyMonkey": ".segment_type_item_survey_monkey",
    "SegmentTypeItemSurveyMonkeyField": ".segment_type_item_survey_monkey_field",
    "SegmentTypeItemSurveyMonkeyOp": ".segment_type_item_survey_monkey_op",
    "SegmentTypeItemTextMerge": ".segment_type_item_text_merge",
    "SegmentTypeItemTextMergeOp": ".segment_type_item_text_merge_op",
    "SegmentTypeItemVip": ".segment_type_item_vip",
    "SegmentTypeItemVipField": ".segment_type_item_vip_field",
    "SegmentTypeItemVipOp": ".segment_type_item_vip_op",
    "SegmentTypeItemZipMerge": ".segment_type_item_zip_merge",
    "SegmentTypeItemZipMergeOp": ".segment_type_item_zip_merge_op",
    "SegmentTypeItem_AddressMerge": ".segment_type_item",
    "SegmentTypeItem_Aim": ".segment_type_item",
    "SegmentTypeItem_Automation": ".segment_type_item",
    "SegmentTypeItem_BirthdayMerge": ".segment_type_item",
    "SegmentTypeItem_CampaignPoll": ".segment_type_item",
    "SegmentTypeItem_Conversation": ".segment_type_item",
    "SegmentTypeItem_Date": ".segment_type_item",
    "SegmentTypeItem_DateMerge": ".segment_type_item",
    "SegmentTypeItem_EcommCategory": ".segment_type_item",
    "SegmentTypeItem_EcommNumber": ".segment_type_item",
    "SegmentTypeItem_EcommPurchased": ".segment_type_item",
    "SegmentTypeItem_EcommSpent": ".segment_type_item",
    "SegmentTypeItem_EcommStore": ".segment_type_item",
    "SegmentTypeItem_EmailAddress": ".segment_type_item",
    "SegmentTypeItem_EmailClient": ".segment_type_item",
    "SegmentTypeItem_FuzzySegment": ".segment_type_item",
    "SegmentTypeItem_GoalActivity": ".segment_type_item",
    "SegmentTypeItem_GoalTimestamp": ".segment_type_item",
    "SegmentTypeItem_Interests": ".segment_type_item",
    "SegmentTypeItem_IpGeoCountryState": ".segment_type_item",
    "SegmentTypeItem_IpGeoIn": ".segment_type_item",
    "SegmentTypeItem_IpGeoInZip": ".segment_type_item",
    "SegmentTypeItem_IpGeoUnknown": ".segment_type_item",
    "SegmentTypeItem_IpGeoZip": ".segment_type_item",
    "SegmentTypeItem_Language": ".segment_type_item",
    "SegmentTypeItem_MemberRating": ".segment_type_item",
    "SegmentTypeItem_NewSubscribers": ".segment_type_item",
    "SegmentTypeItem_PredictedAge": ".segment_type_item",
    "SegmentTypeItem_PredictedGender": ".segment_type_item",
    "SegmentTypeItem_SelectMerge": ".segment_type_item",
    "SegmentTypeItem_SignupSource": ".segment_type_item",
    "SegmentTypeItem_SocialAge": ".segment_type_item",
    "SegmentTypeItem_SocialGender": ".segment_type_item",
    "SegmentTypeItem_SocialInfluence": ".segment_type_item",
    "SegmentTypeItem_SocialNetworkFollow": ".segment_type_item",
    "SegmentTypeItem_SocialNetworkMember": ".segment_type_item",
    "SegmentTypeItem_StaticSegment": ".segment_type_item",
    "SegmentTypeItem_SurveyMonkey": ".segment_type_item",
    "SegmentTypeItem_TextMerge": ".segment_type_item",
    "SegmentTypeItem_Vip": ".segment_type_item",
    "SegmentTypeItem_ZipMerge": ".segment_type_item",
    "SentTo": ".sent_to",
    "SentToAbsplitGroup": ".sent_to_absplit_group",
    "SentToLinksItem": ".sent_to_links_item",
    "SentToLinksItemMethod": ".sent_to_links_item_method",
    "SentToMergeFieldsValue": ".sent_to_merge_fields_value",
    "SentToMergeFieldsValueAddr1": ".sent_to_merge_fields_value_addr1",
    "SentToStatus": ".sent_to_status",
    "SignupForm": ".signup_form",
    "SignupFormContentsItem": ".signup_form_contents_item",
    "SignupFormContentsItemSection": ".signup_form_contents_item_section",
    "SignupFormHeader": ".signup_form_header",
    "SignupFormHeaderImageAlign": ".signup_form_header_image_align",
    "SignupFormHeaderImageBorderStyle": ".signup_form_header_image_border_style",
    "SignupFormHeaderImageTarget": ".signup_form_header_image_target",
    "SignupFormLinksItem": ".signup_form_links_item",
    "SignupFormLinksItemMethod": ".signup_form_links_item_method",
    "SignupFormStylesItem": ".signup_form_styles_item",
    "SignupFormStylesItemOptionsItem": ".signup_form_styles_item_options_item",
    "SignupFormStylesItemSelector": ".signup_form_styles_item_selector",
    "SmsCampaign": ".sms_campaign",
    "SmsCampaignCampaignSegments": ".sms_campaign_campaign_segments",
    "SmsCampaignCampaignSegmentsExclusionsItem": ".sms_campaign_campaign_segments_exclusions_item",
    "SmsCampaignCampaignSegmentsInclusionsItem": ".sms_campaign_campaign_segments_inclusions_item",
    "SmsCampaignContent": ".sms_campaign_content",
    "SmsCampaignContentLinksItem": ".sms_campaign_content_links_item",
    "SmsCampaignContentLinksItemMethod": ".sms_campaign_content_links_item_method",
    "SmsCampaignContentMediaItem": ".sms_campaign_content_media_item",
    "SmsCampaignContentProperties": ".sms_campaign_content_properties",
    "SmsCampaignContentSource": ".sms_campaign_content_source",
    "SmsCampaignLinksItem": ".sms_campaign_links_item",
    "SmsCampaignLinksItemMethod": ".sms_campaign_links_item_method",
    "SubscriberInAutomationQueue": ".subscriber_in_automation_queue",
    "SubscriberInAutomationQueueLinksItemItem": ".subscriber_in_automation_queue_links_item_item",
    "SubscriberInAutomationQueueLinksItemItemMethod": ".subscriber_in_automation_queue_links_item_item_method",
    "SubscriberList": ".subscriber_list",
    "SubscriberListCampaignDefaults": ".subscriber_list_campaign_defaults",
    "SubscriberListContact": ".subscriber_list_contact",
    "SubscriberListLinksItem": ".subscriber_list_links_item",
    "SubscriberListLinksItemMethod": ".subscriber_list_links_item_method",
    "SubscriberListStats": ".subscriber_list_stats",
    "SubscriberListVisibility": ".subscriber_list_visibility",
    "SubscriberRemovedFromAutomationWorkflow": ".subscriber_removed_from_automation_workflow",
    "SubscriberRemovedFromAutomationWorkflowLinksItemItem": ".subscriber_removed_from_automation_workflow_links_item_item",
    "SubscriberRemovedFromAutomationWorkflowLinksItemItemMethod": ".subscriber_removed_from_automation_workflow_links_item_item_method",
    "SurveyQuestionReport": ".survey_question_report",
    "SurveyQuestionReportContactCounts": ".survey_question_report_contact_counts",
    "SurveyQuestionReportMergeField": ".survey_question_report_merge_field",
    "SurveyQuestionReportMergeFieldType": ".survey_question_report_merge_field_type",
    "SurveyQuestionReportOptionsItem": ".survey_question_report_options_item",
    "SurveyQuestionReportType": ".survey_question_report_type",
    "SurveySectionRequest": ".survey_section_request",
    "SurveySectionRequestQuestion": ".survey_section_request_question",
    "SurveySectionRequestQuestionOptionsItem": ".survey_section_request_question_options_item",
    "SurveySectionRequestQuestionType": ".survey_section_request_question_type",
    "SurveySectionRequestType": ".survey_section_request_type",
    "TemplateInstance": ".template_instance",
    "TemplateInstanceContentType": ".template_instance_content_type",
    "TemplateInstanceLinksItem": ".template_instance_links_item",
    "TemplateInstanceLinksItemMethod": ".template_instance_links_item_method",
    "Unsubscribes": ".unsubscribes",
    "UnsubscribesLinksItem": ".unsubscribes_links_item",
    "UnsubscribesLinksItemMethod": ".unsubscribes_links_item_method",
    "UnsubscribesMergeFieldsValue": ".unsubscribes_merge_fields_value",
    "UnsubscribesMergeFieldsValueAddr1": ".unsubscribes_merge_fields_value_addr1",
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
    "AbTestingOptions",
    "AbTestingOptionsPickWinner",
    "AbTestingOptionsSplitTest",
    "AbTestingOptionsWaitUnits",
    "AbuseComplaint",
    "AbuseComplaintLinksItem",
    "AbuseComplaintLinksItemMethod",
    "AbuseComplaintMergeFieldsValue",
    "AbuseComplaintMergeFieldsValueAddr1",
    "AddWebhook",
    "AddWebhookEvents",
    "AddWebhookSources",
    "AudiencesContact",
    "AudiencesContactEmailChannel",
    "AudiencesContactEmailChannelEffectiveSubscriptionStatus",
    "AudiencesContactEmailChannelEffectiveSubscriptionStatusValue",
    "AudiencesContactEmailChannelMarketingConsent",
    "AudiencesContactEmailChannelMarketingConsentSource",
    "AudiencesContactEmailChannelMarketingConsentStatus",
    "AudiencesContactEmailChannelSource",
    "AudiencesContactLanguage",
    "AudiencesContactMergeFieldsValue",
    "AudiencesContactMergeFieldsValueAddr1",
    "AudiencesContactSmsChannel",
    "AudiencesContactSmsChannelEffectiveSubscriptionStatus",
    "AudiencesContactSmsChannelEffectiveSubscriptionStatusValue",
    "AudiencesContactSmsChannelMarketingConsent",
    "AudiencesContactSmsChannelMarketingConsentSource",
    "AudiencesContactSmsChannelMarketingConsentStatus",
    "AudiencesContactSmsChannelSource",
    "AudiencesContactSource",
    "AudiencesContactStatus",
    "AutomationWorkflow",
    "AutomationWorkflowEmail",
    "AutomationWorkflowEmailDelay",
    "AutomationWorkflowEmailDelayAction",
    "AutomationWorkflowEmailDelayDirection",
    "AutomationWorkflowEmailDelayType",
    "AutomationWorkflowEmailLinksItem",
    "AutomationWorkflowEmailLinksItemMethod",
    "AutomationWorkflowEmailRecipients",
    "AutomationWorkflowEmailRecipientsSegmentOpts",
    "AutomationWorkflowEmailRecipientsSegmentOptsMatch",
    "AutomationWorkflowEmailRecipientsSegmentOptsSavedSegmentId",
    "AutomationWorkflowEmailReportSummary",
    "AutomationWorkflowEmailSettings",
    "AutomationWorkflowEmailSocialCard",
    "AutomationWorkflowEmailStatus",
    "AutomationWorkflowEmailTracking",
    "AutomationWorkflowEmailTrackingCapsule",
    "AutomationWorkflowEmailTrackingSalesforce",
    "AutomationWorkflowEmailTriggerSettings",
    "AutomationWorkflowEmailTriggerSettingsRuntime",
    "AutomationWorkflowEmailTriggerSettingsRuntimeDaysItem",
    "AutomationWorkflowEmailTriggerSettingsRuntimeHours",
    "AutomationWorkflowEmailTriggerSettingsRuntimeHoursType",
    "AutomationWorkflowEmailTriggerSettingsWorkflowType",
    "AutomationWorkflowLinksItem",
    "AutomationWorkflowLinksItemMethod",
    "AutomationWorkflowRecipients",
    "AutomationWorkflowReportSummary",
    "AutomationWorkflowSettings",
    "AutomationWorkflowStatus",
    "AutomationWorkflowTracking",
    "AutomationWorkflowTrackingCapsule",
    "AutomationWorkflowTrackingSalesforce",
    "AutomationWorkflowTriggerSettings",
    "AutomationWorkflowTriggerSettingsRuntime",
    "AutomationWorkflowTriggerSettingsRuntimeDaysItem",
    "AutomationWorkflowTriggerSettingsRuntimeHours",
    "AutomationWorkflowTriggerSettingsRuntimeHoursType",
    "AutomationWorkflowTriggerSettingsWorkflowType",
    "Batch",
    "BatchCompletedAt",
    "BatchCompletedAtOne",
    "BatchLinksItem",
    "BatchLinksItemMethod",
    "BatchStatus",
    "BatchWebhook",
    "BatchWebhookLinksItemItem",
    "BatchWebhookLinksItemItemMethod",
    "Campaign",
    "CampaignContent",
    "CampaignContentLinksItem",
    "CampaignContentLinksItemMethod",
    "CampaignContentVariateContentsItem",
    "CampaignDeliveryStatus",
    "CampaignDeliveryStatusStatus",
    "CampaignFeedback",
    "CampaignFeedbackLinksItem",
    "CampaignFeedbackLinksItemMethod",
    "CampaignFeedbackSource",
    "CampaignFolders",
    "CampaignFoldersFoldersItem",
    "CampaignFoldersFoldersItemLinksItem",
    "CampaignFoldersFoldersItemLinksItemMethod",
    "CampaignFoldersLinksItem",
    "CampaignFoldersLinksItemMethod",
    "CampaignLinksItem",
    "CampaignLinksItemMethod",
    "CampaignRecipients",
    "CampaignRecipientsSegmentOpts",
    "CampaignRecipientsSegmentOptsMatch",
    "CampaignRecipientsSegmentOptsSavedSegmentId",
    "CampaignRecipientsSegments",
    "CampaignRecipientsSegmentsExcludedItem",
    "CampaignRecipientsSegmentsTargetsItem",
    "CampaignReport",
    "CampaignReportAbSplit",
    "CampaignReportAbSplitA",
    "CampaignReportAbSplitB",
    "CampaignReportBounces",
    "CampaignReportClicks",
    "CampaignReportDeliveryStatus",
    "CampaignReportDeliveryStatusStatus",
    "CampaignReportEcommerce",
    "CampaignReportFacebookLikes",
    "CampaignReportForwards",
    "CampaignReportIndustryStats",
    "CampaignReportLinksItem",
    "CampaignReportLinksItemMethod",
    "CampaignReportListStats",
    "CampaignReportOpens",
    "CampaignReportShareReport",
    "CampaignReportSummary",
    "CampaignReportSummaryEcommerce",
    "CampaignReportTimeseriesItem",
    "CampaignReportTimewarpItem",
    "CampaignRssOpts",
    "CampaignRssOptsFrequency",
    "CampaignRssOptsSchedule",
    "CampaignRssOptsScheduleDailySend",
    "CampaignRssOptsScheduleWeeklySendDay",
    "CampaignSettings",
    "CampaignSocialCard",
    "CampaignStatus",
    "CampaignTrackingOptions",
    "CampaignTrackingOptionsCapsule",
    "CampaignTrackingOptionsSalesforce",
    "CampaignType",
    "CampaignVariateSettings",
    "CampaignVariateSettingsCombinationsItem",
    "CampaignVariateSettingsWinnerCriteria",
    "Campaigns",
    "CampaignsContentType",
    "CampaignsDeliveryStatus",
    "CampaignsDeliveryStatusStatus",
    "CampaignsLinksItem",
    "CampaignsLinksItemMethod",
    "CampaignsRecipients",
    "CampaignsRecipientsSegmentOpts",
    "CampaignsRecipientsSegmentOptsMatch",
    "CampaignsRecipientsSegmentOptsSavedSegmentId",
    "CampaignsRecipientsSegments",
    "CampaignsRecipientsSegmentsExcludedItem",
    "CampaignsRecipientsSegmentsTargetsItem",
    "CampaignsReportSummary",
    "CampaignsReportSummaryEcommerce",
    "CampaignsResendShortcutEligibility",
    "CampaignsResendShortcutEligibilityToNewSubscribers",
    "CampaignsResendShortcutEligibilityToNonClickers",
    "CampaignsResendShortcutEligibilityToNonOpeners",
    "CampaignsResendShortcutEligibilityToNonPurchasers",
    "CampaignsResendShortcutUsage",
    "CampaignsResendShortcutUsageOriginalCampaign",
    "CampaignsResendShortcutUsageOriginalCampaignShortcutType",
    "CampaignsResendShortcutUsageShortcutCampaignsItem",
    "CampaignsResendShortcutUsageShortcutCampaignsItemShortcutType",
    "CampaignsResendShortcutUsageShortcutCampaignsItemStatus",
    "CampaignsRssOpts",
    "CampaignsRssOptsFrequency",
    "CampaignsRssOptsSchedule",
    "CampaignsRssOptsScheduleDailySend",
    "CampaignsRssOptsScheduleWeeklySendDay",
    "CampaignsSettings",
    "CampaignsSocialCard",
    "CampaignsStatus",
    "CampaignsType",
    "CampaignsVariateSettings",
    "CampaignsVariateSettingsCombinationsItem",
    "CampaignsVariateSettingsWinnerCriteria",
    "ClickDetailMember",
    "ClickDetailMemberLinksItem",
    "ClickDetailMemberLinksItemMethod",
    "ClickDetailMemberMergeFieldsValue",
    "ClickDetailMemberMergeFieldsValueAddr1",
    "ClickDetailReport",
    "ClickDetailReportAbSplit",
    "ClickDetailReportAbSplitA",
    "ClickDetailReportAbSplitB",
    "ClickDetailReportLinksItem",
    "ClickDetailReportLinksItemMethod",
    "ConnectedSite",
    "ConnectedSiteLinksItem",
    "ConnectedSiteLinksItemMethod",
    "ConnectedSiteSiteScript",
    "ContentTooLargeErrorBody",
    "Conversation",
    "ConversationLastMessage",
    "ConversationLinksItem",
    "ConversationLinksItemMethod",
    "ConversationMessage",
    "ConversationMessageLinksItem",
    "ConversationMessageLinksItemMethod",
    "ECommerceCart",
    "ECommerceCartLineItem",
    "ECommerceCartLineItemLinksItem",
    "ECommerceCartLineItemLinksItemMethod",
    "ECommerceCartLinksItem",
    "ECommerceCartLinksItemMethod",
    "ECommerceCustomer",
    "ECommerceCustomerAddress",
    "ECommerceCustomerLinksItem",
    "ECommerceCustomerLinksItemMethod",
    "ECommerceCustomerTotalSpent",
    "ECommerceOrder",
    "ECommerceOrderBillingAddress",
    "ECommerceOrderLineItem",
    "ECommerceOrderLineItemLinksItem",
    "ECommerceOrderLineItemLinksItemMethod",
    "ECommerceOrderLineItemPrice",
    "ECommerceOrderLinksItem",
    "ECommerceOrderLinksItemMethod",
    "ECommerceOrderOrderTotal",
    "ECommerceOrderOutreach",
    "ECommerceOrderPromosItem",
    "ECommerceOrderPromosItemType",
    "ECommerceOrderShippingAddress",
    "ECommerceOrderShippingTotal",
    "ECommerceOrderTaxTotal",
    "ECommerceOrderTrackingCode",
    "ECommerceProduct",
    "ECommerceProductImagesItem",
    "ECommerceProductImagesItemLinksItem",
    "ECommerceProductImagesItemLinksItemMethod",
    "ECommerceProductLinksItem",
    "ECommerceProductLinksItemMethod",
    "ECommerceProductVariant",
    "ECommerceProductVariantLinksItem",
    "ECommerceProductVariantLinksItemMethod",
    "ECommercePromoCode",
    "ECommercePromoCodeLinksItem",
    "ECommercePromoCodeLinksItemMethod",
    "ECommercePromoRule",
    "ECommercePromoRuleLinksItem",
    "ECommercePromoRuleLinksItemMethod",
    "ECommercePromoRuleTarget",
    "ECommercePromoRuleType",
    "ECommerceStore",
    "ECommerceStoreAddress",
    "ECommerceStoreAutomations",
    "ECommerceStoreAutomationsAbandonedBrowse",
    "ECommerceStoreAutomationsAbandonedBrowseStatus",
    "ECommerceStoreAutomationsAbandonedCart",
    "ECommerceStoreAutomationsAbandonedCartStatus",
    "ECommerceStoreConnectedSite",
    "ECommerceStoreConnectedSiteSiteScript",
    "ECommerceStoreLinksItem",
    "ECommerceStoreLinksItemMethod",
    "EcommerceStoresCartsPatch",
    "EcommerceStoresCartsPatchAddress",
    "EcommerceStoresCartsPatchTotalSpent",
    "EcommerceStoresCartsPost",
    "EcommerceStoresCartsPostAddress",
    "EcommerceStoresOrdersPost",
    "EcommerceStoresOrdersPostId",
    "EcommerceStoresOrdersPostImagesItem",
    "EcommerceStoresOrdersPostImagesItemVariantIdsItem",
    "EcommerceStoresOrdersPostVariantsItem",
    "EcommerceStoresOrdersPostVariantsItemId",
    "EcommerceStoresOrdersPostVariantsItemPrice",
    "EmailActivity",
    "EmailActivityActivityItem",
    "EmailActivityLinksItem",
    "EmailActivityLinksItemMethod",
    "FacebookAd",
    "FacebookAdRecipients",
    "FacebookAdRecipientsSegmentOpts",
    "FacebookAdRecipientsSegmentOptsMatch",
    "FacebookAdRecipientsSegmentOptsSavedSegmentId",
    "FacebookAdRecipientsSegments",
    "FacebookAdRecipientsSegmentsExcludedItem",
    "FacebookAdRecipientsSegmentsTargetsItem",
    "FacebookAdReportSummary",
    "FacebookAdReportSummaryEcommerce",
    "FacebookAdStatus",
    "FacebookAdType",
    "FacebookAds",
    "FacebookAdsAudience",
    "FacebookAdsAudienceEmailSource",
    "FacebookAdsAudienceSourceType",
    "FacebookAdsAudienceTargetingSpecs",
    "FacebookAdsAudienceTargetingSpecsInterestsItem",
    "FacebookAdsAudienceTargetingSpecsLocations",
    "FacebookAdsAudienceType",
    "FacebookAdsBudget",
    "FacebookAdsChannel",
    "FacebookAdsContent",
    "FacebookAdsContentAttachmentsItem",
    "FacebookAdsFeedback",
    "FacebookAdsLinksItem",
    "FacebookAdsLinksItemMethod",
    "FacebookAdsSite",
    "GalleryFile",
    "GalleryFileLinksItem",
    "GalleryFileLinksItemMethod",
    "GalleryFileType",
    "GrowthHistory",
    "GrowthHistoryLinksItem",
    "GrowthHistoryLinksItemMethod",
    "Interest",
    "InterestCategory",
    "InterestCategoryLinksItem",
    "InterestCategoryLinksItemMethod",
    "InterestCategoryType",
    "InterestLinksItem",
    "InterestLinksItemMethod",
    "LandingPage",
    "LandingPageLinksItem",
    "LandingPageLinksItemMethod",
    "LandingPageReport",
    "LandingPageReportEcommerce",
    "LandingPageReportLinksItem",
    "LandingPageReportLinksItemMethod",
    "LandingPageReportSignupTagsItem",
    "LandingPageReportTimeseries",
    "LandingPageReportTimeseriesDailyStats",
    "LandingPageReportTimeseriesDailyStatsClicksItem",
    "LandingPageReportTimeseriesDailyStatsUniqueVisitsItem",
    "LandingPageReportTimeseriesDailyStatsVisitsItem",
    "LandingPageReportTimeseriesWeeklyStats",
    "LandingPageReportTimeseriesWeeklyStatsClicksItem",
    "LandingPageReportTimeseriesWeeklyStatsUniqueVisitsItem",
    "LandingPageReportTimeseriesWeeklyStatsVisitsItem",
    "LandingPageStatus",
    "LandingPageTracking",
    "List",
    "ListLinksItem",
    "ListLinksItemMethod",
    "ListMembers",
    "ListMembersLastNote",
    "ListMembersLinksItem",
    "ListMembersLinksItemMethod",
    "ListMembersLocation",
    "ListMembersMarketingPermissionsItem",
    "ListMembersMergeFieldsValue",
    "ListMembersMergeFieldsValueAddr1",
    "ListMembersSmsSubscriptionStatus",
    "ListMembersStats",
    "ListMembersStatsEcommerceData",
    "ListMembersStatus",
    "ListMembersTagsItem",
    "ListOptions",
    "ListOptionsMatch",
    "ListType",
    "ListWebhooks",
    "ListWebhooksEvents",
    "ListWebhooksLinksItem",
    "ListWebhooksLinksItemMethod",
    "ListWebhooksSources",
    "ListsAbuseReports",
    "ListsAbuseReportsLinksItem",
    "ListsAbuseReportsLinksItemMethod",
    "ListsAbuseReportsMergeFieldsValue",
    "ListsAbuseReportsMergeFieldsValueAddr1",
    "ListsPost",
    "ListsPostLastNote",
    "ListsPostLinksItem",
    "ListsPostLinksItemMethod",
    "ListsPostLocation",
    "ListsPostStats",
    "ListsPostStatus",
    "ListsPostTagsItem",
    "ListsSegmentsMembers",
    "ListsSegmentsMembersLastNote",
    "ListsSegmentsMembersLinksItem",
    "ListsSegmentsMembersLinksItemMethod",
    "ListsSegmentsMembersLocation",
    "ListsSegmentsMembersMergeFieldsValue",
    "ListsSegmentsMembersMergeFieldsValueAddr1",
    "ListsSegmentsMembersStats",
    "ListsSegmentsMembersStatus",
    "MemberNotes",
    "MemberNotesLinksItem",
    "MemberNotesLinksItemMethod",
    "MergeField",
    "MergeFieldLinksItem",
    "MergeFieldLinksItemMethod",
    "MergeFieldOptions",
    "MergeFieldType",
    "OpenActivity",
    "OpenActivityLinksItem",
    "OpenActivityLinksItemMethod",
    "OpenActivityMergeFieldsValue",
    "OpenActivityMergeFieldsValueAddr1",
    "OpenActivityOpensItem",
    "ReportingFacebookAd",
    "ReportingFacebookAdAudience",
    "ReportingFacebookAdAudienceActivity",
    "ReportingFacebookAdAudienceActivityClicksItem",
    "ReportingFacebookAdAudienceActivityImpressionsItem",
    "ReportingFacebookAdAudienceActivityRevenueItem",
    "ReportingFacebookAdAudienceEmailSource",
    "ReportingFacebookAdAudienceSourceType",
    "ReportingFacebookAdAudienceTargetingSpecs",
    "ReportingFacebookAdAudienceTargetingSpecsInterestsItem",
    "ReportingFacebookAdAudienceTargetingSpecsLocations",
    "ReportingFacebookAdAudienceType",
    "ReportingFacebookAdBudget",
    "ReportingFacebookAdChannel",
    "ReportingFacebookAdLinksItem",
    "ReportingFacebookAdLinksItemMethod",
    "ReportingFacebookAdReportSummary",
    "ReportingFacebookAdReportSummaryAverageDailyBudget",
    "ReportingFacebookAdReportSummaryAverageOrderAmount",
    "ReportingFacebookAdReportSummaryCostPerClick",
    "ReportingFacebookAdReportSummaryEcommerce",
    "ReportingFacebookAdReportSummaryExtendedAt",
    "SegmentDefinition",
    "SegmentDefinitionContacts",
    "SegmentDefinitionContactsEmail",
    "SegmentDefinitionContactsEmailMarketingItem",
    "SegmentDefinitionContactsEmailMarketingItemConsent",
    "SegmentDefinitionContactsEmailMarketingItemReason",
    "SegmentDefinitionContactsEmailTransactionalItem",
    "SegmentDefinitionContactsSms",
    "SegmentDefinitionContactsSmsMarketingItem",
    "SegmentDefinitionContactsSmsMarketingItemConsent",
    "SegmentDefinitionContactsSmsMarketingItemReason",
    "SegmentDefinitionContactsSmsTransactionalItem",
    "SegmentDefinitionContactsWhatsapp",
    "SegmentDefinitionContactsWhatsappMarketingItem",
    "SegmentDefinitionContactsWhatsappMarketingItemConsent",
    "SegmentDefinitionContactsWhatsappMarketingItemReason",
    "SegmentDefinitionContactsWhatsappTransactionalItem",
    "SegmentDefinitionLocation",
    "SegmentDefinitionMatch",
    "SegmentDefinitionValueOp",
    "SegmentType",
    "SegmentTypeItem",
    "SegmentTypeItemAddressMerge",
    "SegmentTypeItemAddressMergeOp",
    "SegmentTypeItemAim",
    "SegmentTypeItemAimField",
    "SegmentTypeItemAimOp",
    "SegmentTypeItemAutomation",
    "SegmentTypeItemAutomationField",
    "SegmentTypeItemAutomationOp",
    "SegmentTypeItemBirthdayMerge",
    "SegmentTypeItemBirthdayMergeOp",
    "SegmentTypeItemCampaignPoll",
    "SegmentTypeItemCampaignPollField",
    "SegmentTypeItemCampaignPollOp",
    "SegmentTypeItemConversation",
    "SegmentTypeItemConversationField",
    "SegmentTypeItemConversationOp",
    "SegmentTypeItemDate",
    "SegmentTypeItemDateField",
    "SegmentTypeItemDateMerge",
    "SegmentTypeItemDateMergeOp",
    "SegmentTypeItemDateOp",
    "SegmentTypeItemEcommCategory",
    "SegmentTypeItemEcommCategoryField",
    "SegmentTypeItemEcommCategoryOp",
    "SegmentTypeItemEcommNumber",
    "SegmentTypeItemEcommNumberField",
    "SegmentTypeItemEcommNumberOp",
    "SegmentTypeItemEcommNumberValue",
    "SegmentTypeItemEcommPurchased",
    "SegmentTypeItemEcommPurchasedField",
    "SegmentTypeItemEcommPurchasedOp",
    "SegmentTypeItemEcommSpent",
    "SegmentTypeItemEcommSpentField",
    "SegmentTypeItemEcommSpentOp",
    "SegmentTypeItemEcommSpentValue",
    "SegmentTypeItemEcommStore",
    "SegmentTypeItemEcommStoreField",
    "SegmentTypeItemEcommStoreOp",
    "SegmentTypeItemEmailAddress",
    "SegmentTypeItemEmailAddressField",
    "SegmentTypeItemEmailAddressOp",
    "SegmentTypeItemEmailClient",
    "SegmentTypeItemEmailClientField",
    "SegmentTypeItemEmailClientOp",
    "SegmentTypeItemFuzzySegment",
    "SegmentTypeItemFuzzySegmentField",
    "SegmentTypeItemFuzzySegmentOp",
    "SegmentTypeItemFuzzySegmentValue",
    "SegmentTypeItemGoalActivity",
    "SegmentTypeItemGoalActivityField",
    "SegmentTypeItemGoalActivityOp",
    "SegmentTypeItemGoalTimestamp",
    "SegmentTypeItemGoalTimestampField",
    "SegmentTypeItemGoalTimestampOp",
    "SegmentTypeItemInterests",
    "SegmentTypeItemInterestsOp",
    "SegmentTypeItemIpGeoCountryState",
    "SegmentTypeItemIpGeoCountryStateField",
    "SegmentTypeItemIpGeoCountryStateOp",
    "SegmentTypeItemIpGeoIn",
    "SegmentTypeItemIpGeoInField",
    "SegmentTypeItemIpGeoInOp",
    "SegmentTypeItemIpGeoInZip",
    "SegmentTypeItemIpGeoInZipField",
    "SegmentTypeItemIpGeoInZipOp",
    "SegmentTypeItemIpGeoUnknown",
    "SegmentTypeItemIpGeoUnknownField",
    "SegmentTypeItemIpGeoUnknownOp",
    "SegmentTypeItemIpGeoZip",
    "SegmentTypeItemIpGeoZipField",
    "SegmentTypeItemIpGeoZipOp",
    "SegmentTypeItemLanguage",
    "SegmentTypeItemLanguageField",
    "SegmentTypeItemLanguageOp",
    "SegmentTypeItemMemberRating",
    "SegmentTypeItemMemberRatingField",
    "SegmentTypeItemMemberRatingOp",
    "SegmentTypeItemMemberRatingValue",
    "SegmentTypeItemNewSubscribers",
    "SegmentTypeItemNewSubscribersField",
    "SegmentTypeItemNewSubscribersOp",
    "SegmentTypeItemPredictedAge",
    "SegmentTypeItemPredictedAgeField",
    "SegmentTypeItemPredictedAgeOp",
    "SegmentTypeItemPredictedAgeValue",
    "SegmentTypeItemPredictedGender",
    "SegmentTypeItemPredictedGenderField",
    "SegmentTypeItemPredictedGenderOp",
    "SegmentTypeItemPredictedGenderValue",
    "SegmentTypeItemSelectMerge",
    "SegmentTypeItemSelectMergeOp",
    "SegmentTypeItemSignupSource",
    "SegmentTypeItemSignupSourceField",
    "SegmentTypeItemSignupSourceOp",
    "SegmentTypeItemSocialAge",
    "SegmentTypeItemSocialAgeField",
    "SegmentTypeItemSocialAgeOp",
    "SegmentTypeItemSocialAgeValue",
    "SegmentTypeItemSocialGender",
    "SegmentTypeItemSocialGenderField",
    "SegmentTypeItemSocialGenderOp",
    "SegmentTypeItemSocialGenderValue",
    "SegmentTypeItemSocialInfluence",
    "SegmentTypeItemSocialInfluenceField",
    "SegmentTypeItemSocialInfluenceOp",
    "SegmentTypeItemSocialNetworkFollow",
    "SegmentTypeItemSocialNetworkFollowField",
    "SegmentTypeItemSocialNetworkFollowOp",
    "SegmentTypeItemSocialNetworkFollowValue",
    "SegmentTypeItemSocialNetworkMember",
    "SegmentTypeItemSocialNetworkMemberField",
    "SegmentTypeItemSocialNetworkMemberOp",
    "SegmentTypeItemSocialNetworkMemberValue",
    "SegmentTypeItemStaticSegment",
    "SegmentTypeItemStaticSegmentField",
    "SegmentTypeItemStaticSegmentOp",
    "SegmentTypeItemStaticSegmentValue",
    "SegmentTypeItemSurveyMonkey",
    "SegmentTypeItemSurveyMonkeyField",
    "SegmentTypeItemSurveyMonkeyOp",
    "SegmentTypeItemTextMerge",
    "SegmentTypeItemTextMergeOp",
    "SegmentTypeItemVip",
    "SegmentTypeItemVipField",
    "SegmentTypeItemVipOp",
    "SegmentTypeItemZipMerge",
    "SegmentTypeItemZipMergeOp",
    "SegmentTypeItem_AddressMerge",
    "SegmentTypeItem_Aim",
    "SegmentTypeItem_Automation",
    "SegmentTypeItem_BirthdayMerge",
    "SegmentTypeItem_CampaignPoll",
    "SegmentTypeItem_Conversation",
    "SegmentTypeItem_Date",
    "SegmentTypeItem_DateMerge",
    "SegmentTypeItem_EcommCategory",
    "SegmentTypeItem_EcommNumber",
    "SegmentTypeItem_EcommPurchased",
    "SegmentTypeItem_EcommSpent",
    "SegmentTypeItem_EcommStore",
    "SegmentTypeItem_EmailAddress",
    "SegmentTypeItem_EmailClient",
    "SegmentTypeItem_FuzzySegment",
    "SegmentTypeItem_GoalActivity",
    "SegmentTypeItem_GoalTimestamp",
    "SegmentTypeItem_Interests",
    "SegmentTypeItem_IpGeoCountryState",
    "SegmentTypeItem_IpGeoIn",
    "SegmentTypeItem_IpGeoInZip",
    "SegmentTypeItem_IpGeoUnknown",
    "SegmentTypeItem_IpGeoZip",
    "SegmentTypeItem_Language",
    "SegmentTypeItem_MemberRating",
    "SegmentTypeItem_NewSubscribers",
    "SegmentTypeItem_PredictedAge",
    "SegmentTypeItem_PredictedGender",
    "SegmentTypeItem_SelectMerge",
    "SegmentTypeItem_SignupSource",
    "SegmentTypeItem_SocialAge",
    "SegmentTypeItem_SocialGender",
    "SegmentTypeItem_SocialInfluence",
    "SegmentTypeItem_SocialNetworkFollow",
    "SegmentTypeItem_SocialNetworkMember",
    "SegmentTypeItem_StaticSegment",
    "SegmentTypeItem_SurveyMonkey",
    "SegmentTypeItem_TextMerge",
    "SegmentTypeItem_Vip",
    "SegmentTypeItem_ZipMerge",
    "SentTo",
    "SentToAbsplitGroup",
    "SentToLinksItem",
    "SentToLinksItemMethod",
    "SentToMergeFieldsValue",
    "SentToMergeFieldsValueAddr1",
    "SentToStatus",
    "SignupForm",
    "SignupFormContentsItem",
    "SignupFormContentsItemSection",
    "SignupFormHeader",
    "SignupFormHeaderImageAlign",
    "SignupFormHeaderImageBorderStyle",
    "SignupFormHeaderImageTarget",
    "SignupFormLinksItem",
    "SignupFormLinksItemMethod",
    "SignupFormStylesItem",
    "SignupFormStylesItemOptionsItem",
    "SignupFormStylesItemSelector",
    "SmsCampaign",
    "SmsCampaignCampaignSegments",
    "SmsCampaignCampaignSegmentsExclusionsItem",
    "SmsCampaignCampaignSegmentsInclusionsItem",
    "SmsCampaignContent",
    "SmsCampaignContentLinksItem",
    "SmsCampaignContentLinksItemMethod",
    "SmsCampaignContentMediaItem",
    "SmsCampaignContentProperties",
    "SmsCampaignContentSource",
    "SmsCampaignLinksItem",
    "SmsCampaignLinksItemMethod",
    "SubscriberInAutomationQueue",
    "SubscriberInAutomationQueueLinksItemItem",
    "SubscriberInAutomationQueueLinksItemItemMethod",
    "SubscriberList",
    "SubscriberListCampaignDefaults",
    "SubscriberListContact",
    "SubscriberListLinksItem",
    "SubscriberListLinksItemMethod",
    "SubscriberListStats",
    "SubscriberListVisibility",
    "SubscriberRemovedFromAutomationWorkflow",
    "SubscriberRemovedFromAutomationWorkflowLinksItemItem",
    "SubscriberRemovedFromAutomationWorkflowLinksItemItemMethod",
    "SurveyQuestionReport",
    "SurveyQuestionReportContactCounts",
    "SurveyQuestionReportMergeField",
    "SurveyQuestionReportMergeFieldType",
    "SurveyQuestionReportOptionsItem",
    "SurveyQuestionReportType",
    "SurveySectionRequest",
    "SurveySectionRequestQuestion",
    "SurveySectionRequestQuestionOptionsItem",
    "SurveySectionRequestQuestionType",
    "SurveySectionRequestType",
    "TemplateInstance",
    "TemplateInstanceContentType",
    "TemplateInstanceLinksItem",
    "TemplateInstanceLinksItemMethod",
    "Unsubscribes",
    "UnsubscribesLinksItem",
    "UnsubscribesLinksItemMethod",
    "UnsubscribesMergeFieldsValue",
    "UnsubscribesMergeFieldsValueAddr1",
]
