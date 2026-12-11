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
    from .get_survey_reporting_response import GetSurveyReportingResponse
    from .get_survey_reporting_response_status import GetSurveyReportingResponseStatus
    from .get_survey_respons_reporting_response import GetSurveyResponsReportingResponse
    from .get_survey_respons_reporting_response_contact import GetSurveyResponsReportingResponseContact
    from .get_survey_respons_reporting_response_contact_status import GetSurveyResponsReportingResponseContactStatus
    from .get_survey_respons_reporting_response_results_item import GetSurveyResponsReportingResponseResultsItem
    from .get_survey_respons_reporting_response_results_item_question_type import (
        GetSurveyResponsReportingResponseResultsItemQuestionType,
    )
    from .list_facebook_ad_ecommerce_product_activity_reporting_request_sort_field import (
        ListFacebookAdEcommerceProductActivityReportingRequestSortField,
    )
    from .list_facebook_ad_ecommerce_product_activity_reporting_response import (
        ListFacebookAdEcommerceProductActivityReportingResponse,
    )
    from .list_facebook_ad_ecommerce_product_activity_reporting_response_links_item import (
        ListFacebookAdEcommerceProductActivityReportingResponseLinksItem,
    )
    from .list_facebook_ad_ecommerce_product_activity_reporting_response_links_item_method import (
        ListFacebookAdEcommerceProductActivityReportingResponseLinksItemMethod,
    )
    from .list_facebook_ad_ecommerce_product_activity_reporting_response_products_item import (
        ListFacebookAdEcommerceProductActivityReportingResponseProductsItem,
    )
    from .list_facebook_ads_reporting_request_sort_dir import ListFacebookAdsReportingRequestSortDir
    from .list_facebook_ads_reporting_request_sort_field import ListFacebookAdsReportingRequestSortField
    from .list_facebook_ads_reporting_response import ListFacebookAdsReportingResponse
    from .list_facebook_ads_reporting_response_links_item import ListFacebookAdsReportingResponseLinksItem
    from .list_facebook_ads_reporting_response_links_item_method import ListFacebookAdsReportingResponseLinksItemMethod
    from .list_landing_pages_reporting_response import ListLandingPagesReportingResponse
    from .list_landing_pages_reporting_response_links_item import ListLandingPagesReportingResponseLinksItem
    from .list_landing_pages_reporting_response_links_item_method import (
        ListLandingPagesReportingResponseLinksItemMethod,
    )
    from .list_reporting_response_item import ListReportingResponseItem
    from .list_reporting_response_item_method import ListReportingResponseItemMethod
    from .list_survey_question_answers_reporting_request_respondent_familiarity_is import (
        ListSurveyQuestionAnswersReportingRequestRespondentFamiliarityIs,
    )
    from .list_survey_question_answers_reporting_response import ListSurveyQuestionAnswersReportingResponse
    from .list_survey_question_answers_reporting_response_answers_item import (
        ListSurveyQuestionAnswersReportingResponseAnswersItem,
    )
    from .list_survey_question_answers_reporting_response_answers_item_contact import (
        ListSurveyQuestionAnswersReportingResponseAnswersItemContact,
    )
    from .list_survey_question_answers_reporting_response_answers_item_contact_status import (
        ListSurveyQuestionAnswersReportingResponseAnswersItemContactStatus,
    )
    from .list_survey_question_answers_reporting_response_links_item import (
        ListSurveyQuestionAnswersReportingResponseLinksItem,
    )
    from .list_survey_question_answers_reporting_response_links_item_method import (
        ListSurveyQuestionAnswersReportingResponseLinksItemMethod,
    )
    from .list_survey_questions_reporting_response import ListSurveyQuestionsReportingResponse
    from .list_survey_questions_reporting_response_links_item import ListSurveyQuestionsReportingResponseLinksItem
    from .list_survey_questions_reporting_response_links_item_method import (
        ListSurveyQuestionsReportingResponseLinksItemMethod,
    )
    from .list_survey_responses_reporting_request_respondent_familiarity_is import (
        ListSurveyResponsesReportingRequestRespondentFamiliarityIs,
    )
    from .list_survey_responses_reporting_response import ListSurveyResponsesReportingResponse
    from .list_survey_responses_reporting_response_links_item import ListSurveyResponsesReportingResponseLinksItem
    from .list_survey_responses_reporting_response_links_item_method import (
        ListSurveyResponsesReportingResponseLinksItemMethod,
    )
    from .list_survey_responses_reporting_response_responses_item import (
        ListSurveyResponsesReportingResponseResponsesItem,
    )
    from .list_survey_responses_reporting_response_responses_item_contact import (
        ListSurveyResponsesReportingResponseResponsesItemContact,
    )
    from .list_survey_responses_reporting_response_responses_item_contact_status import (
        ListSurveyResponsesReportingResponseResponsesItemContactStatus,
    )
    from .list_surveys_reporting_response import ListSurveysReportingResponse
    from .list_surveys_reporting_response_links_item import ListSurveysReportingResponseLinksItem
    from .list_surveys_reporting_response_links_item_method import ListSurveysReportingResponseLinksItemMethod
    from .list_surveys_reporting_response_surveys_item import ListSurveysReportingResponseSurveysItem
    from .list_surveys_reporting_response_surveys_item_status import ListSurveysReportingResponseSurveysItemStatus
_dynamic_imports: typing.Dict[str, str] = {
    "GetSurveyReportingResponse": ".get_survey_reporting_response",
    "GetSurveyReportingResponseStatus": ".get_survey_reporting_response_status",
    "GetSurveyResponsReportingResponse": ".get_survey_respons_reporting_response",
    "GetSurveyResponsReportingResponseContact": ".get_survey_respons_reporting_response_contact",
    "GetSurveyResponsReportingResponseContactStatus": ".get_survey_respons_reporting_response_contact_status",
    "GetSurveyResponsReportingResponseResultsItem": ".get_survey_respons_reporting_response_results_item",
    "GetSurveyResponsReportingResponseResultsItemQuestionType": ".get_survey_respons_reporting_response_results_item_question_type",
    "ListFacebookAdEcommerceProductActivityReportingRequestSortField": ".list_facebook_ad_ecommerce_product_activity_reporting_request_sort_field",
    "ListFacebookAdEcommerceProductActivityReportingResponse": ".list_facebook_ad_ecommerce_product_activity_reporting_response",
    "ListFacebookAdEcommerceProductActivityReportingResponseLinksItem": ".list_facebook_ad_ecommerce_product_activity_reporting_response_links_item",
    "ListFacebookAdEcommerceProductActivityReportingResponseLinksItemMethod": ".list_facebook_ad_ecommerce_product_activity_reporting_response_links_item_method",
    "ListFacebookAdEcommerceProductActivityReportingResponseProductsItem": ".list_facebook_ad_ecommerce_product_activity_reporting_response_products_item",
    "ListFacebookAdsReportingRequestSortDir": ".list_facebook_ads_reporting_request_sort_dir",
    "ListFacebookAdsReportingRequestSortField": ".list_facebook_ads_reporting_request_sort_field",
    "ListFacebookAdsReportingResponse": ".list_facebook_ads_reporting_response",
    "ListFacebookAdsReportingResponseLinksItem": ".list_facebook_ads_reporting_response_links_item",
    "ListFacebookAdsReportingResponseLinksItemMethod": ".list_facebook_ads_reporting_response_links_item_method",
    "ListLandingPagesReportingResponse": ".list_landing_pages_reporting_response",
    "ListLandingPagesReportingResponseLinksItem": ".list_landing_pages_reporting_response_links_item",
    "ListLandingPagesReportingResponseLinksItemMethod": ".list_landing_pages_reporting_response_links_item_method",
    "ListReportingResponseItem": ".list_reporting_response_item",
    "ListReportingResponseItemMethod": ".list_reporting_response_item_method",
    "ListSurveyQuestionAnswersReportingRequestRespondentFamiliarityIs": ".list_survey_question_answers_reporting_request_respondent_familiarity_is",
    "ListSurveyQuestionAnswersReportingResponse": ".list_survey_question_answers_reporting_response",
    "ListSurveyQuestionAnswersReportingResponseAnswersItem": ".list_survey_question_answers_reporting_response_answers_item",
    "ListSurveyQuestionAnswersReportingResponseAnswersItemContact": ".list_survey_question_answers_reporting_response_answers_item_contact",
    "ListSurveyQuestionAnswersReportingResponseAnswersItemContactStatus": ".list_survey_question_answers_reporting_response_answers_item_contact_status",
    "ListSurveyQuestionAnswersReportingResponseLinksItem": ".list_survey_question_answers_reporting_response_links_item",
    "ListSurveyQuestionAnswersReportingResponseLinksItemMethod": ".list_survey_question_answers_reporting_response_links_item_method",
    "ListSurveyQuestionsReportingResponse": ".list_survey_questions_reporting_response",
    "ListSurveyQuestionsReportingResponseLinksItem": ".list_survey_questions_reporting_response_links_item",
    "ListSurveyQuestionsReportingResponseLinksItemMethod": ".list_survey_questions_reporting_response_links_item_method",
    "ListSurveyResponsesReportingRequestRespondentFamiliarityIs": ".list_survey_responses_reporting_request_respondent_familiarity_is",
    "ListSurveyResponsesReportingResponse": ".list_survey_responses_reporting_response",
    "ListSurveyResponsesReportingResponseLinksItem": ".list_survey_responses_reporting_response_links_item",
    "ListSurveyResponsesReportingResponseLinksItemMethod": ".list_survey_responses_reporting_response_links_item_method",
    "ListSurveyResponsesReportingResponseResponsesItem": ".list_survey_responses_reporting_response_responses_item",
    "ListSurveyResponsesReportingResponseResponsesItemContact": ".list_survey_responses_reporting_response_responses_item_contact",
    "ListSurveyResponsesReportingResponseResponsesItemContactStatus": ".list_survey_responses_reporting_response_responses_item_contact_status",
    "ListSurveysReportingResponse": ".list_surveys_reporting_response",
    "ListSurveysReportingResponseLinksItem": ".list_surveys_reporting_response_links_item",
    "ListSurveysReportingResponseLinksItemMethod": ".list_surveys_reporting_response_links_item_method",
    "ListSurveysReportingResponseSurveysItem": ".list_surveys_reporting_response_surveys_item",
    "ListSurveysReportingResponseSurveysItemStatus": ".list_surveys_reporting_response_surveys_item_status",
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
    "GetSurveyReportingResponse",
    "GetSurveyReportingResponseStatus",
    "GetSurveyResponsReportingResponse",
    "GetSurveyResponsReportingResponseContact",
    "GetSurveyResponsReportingResponseContactStatus",
    "GetSurveyResponsReportingResponseResultsItem",
    "GetSurveyResponsReportingResponseResultsItemQuestionType",
    "ListFacebookAdEcommerceProductActivityReportingRequestSortField",
    "ListFacebookAdEcommerceProductActivityReportingResponse",
    "ListFacebookAdEcommerceProductActivityReportingResponseLinksItem",
    "ListFacebookAdEcommerceProductActivityReportingResponseLinksItemMethod",
    "ListFacebookAdEcommerceProductActivityReportingResponseProductsItem",
    "ListFacebookAdsReportingRequestSortDir",
    "ListFacebookAdsReportingRequestSortField",
    "ListFacebookAdsReportingResponse",
    "ListFacebookAdsReportingResponseLinksItem",
    "ListFacebookAdsReportingResponseLinksItemMethod",
    "ListLandingPagesReportingResponse",
    "ListLandingPagesReportingResponseLinksItem",
    "ListLandingPagesReportingResponseLinksItemMethod",
    "ListReportingResponseItem",
    "ListReportingResponseItemMethod",
    "ListSurveyQuestionAnswersReportingRequestRespondentFamiliarityIs",
    "ListSurveyQuestionAnswersReportingResponse",
    "ListSurveyQuestionAnswersReportingResponseAnswersItem",
    "ListSurveyQuestionAnswersReportingResponseAnswersItemContact",
    "ListSurveyQuestionAnswersReportingResponseAnswersItemContactStatus",
    "ListSurveyQuestionAnswersReportingResponseLinksItem",
    "ListSurveyQuestionAnswersReportingResponseLinksItemMethod",
    "ListSurveyQuestionsReportingResponse",
    "ListSurveyQuestionsReportingResponseLinksItem",
    "ListSurveyQuestionsReportingResponseLinksItemMethod",
    "ListSurveyResponsesReportingRequestRespondentFamiliarityIs",
    "ListSurveyResponsesReportingResponse",
    "ListSurveyResponsesReportingResponseLinksItem",
    "ListSurveyResponsesReportingResponseLinksItemMethod",
    "ListSurveyResponsesReportingResponseResponsesItem",
    "ListSurveyResponsesReportingResponseResponsesItemContact",
    "ListSurveyResponsesReportingResponseResponsesItemContactStatus",
    "ListSurveysReportingResponse",
    "ListSurveysReportingResponseLinksItem",
    "ListSurveysReportingResponseLinksItemMethod",
    "ListSurveysReportingResponseSurveysItem",
    "ListSurveysReportingResponseSurveysItemStatus",
]
