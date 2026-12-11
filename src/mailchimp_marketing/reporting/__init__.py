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
        GetSurveyReportingResponse,
        GetSurveyReportingResponseStatus,
        GetSurveyResponsReportingResponse,
        GetSurveyResponsReportingResponseContact,
        GetSurveyResponsReportingResponseContactStatus,
        GetSurveyResponsReportingResponseResultsItem,
        GetSurveyResponsReportingResponseResultsItemQuestionType,
        ListFacebookAdEcommerceProductActivityReportingRequestSortField,
        ListFacebookAdEcommerceProductActivityReportingResponse,
        ListFacebookAdEcommerceProductActivityReportingResponseLinksItem,
        ListFacebookAdEcommerceProductActivityReportingResponseLinksItemMethod,
        ListFacebookAdEcommerceProductActivityReportingResponseProductsItem,
        ListFacebookAdsReportingRequestSortDir,
        ListFacebookAdsReportingRequestSortField,
        ListFacebookAdsReportingResponse,
        ListFacebookAdsReportingResponseLinksItem,
        ListFacebookAdsReportingResponseLinksItemMethod,
        ListLandingPagesReportingResponse,
        ListLandingPagesReportingResponseLinksItem,
        ListLandingPagesReportingResponseLinksItemMethod,
        ListReportingResponseItem,
        ListReportingResponseItemMethod,
        ListSurveyQuestionAnswersReportingRequestRespondentFamiliarityIs,
        ListSurveyQuestionAnswersReportingResponse,
        ListSurveyQuestionAnswersReportingResponseAnswersItem,
        ListSurveyQuestionAnswersReportingResponseAnswersItemContact,
        ListSurveyQuestionAnswersReportingResponseAnswersItemContactStatus,
        ListSurveyQuestionAnswersReportingResponseLinksItem,
        ListSurveyQuestionAnswersReportingResponseLinksItemMethod,
        ListSurveyQuestionsReportingResponse,
        ListSurveyQuestionsReportingResponseLinksItem,
        ListSurveyQuestionsReportingResponseLinksItemMethod,
        ListSurveyResponsesReportingRequestRespondentFamiliarityIs,
        ListSurveyResponsesReportingResponse,
        ListSurveyResponsesReportingResponseLinksItem,
        ListSurveyResponsesReportingResponseLinksItemMethod,
        ListSurveyResponsesReportingResponseResponsesItem,
        ListSurveyResponsesReportingResponseResponsesItemContact,
        ListSurveyResponsesReportingResponseResponsesItemContactStatus,
        ListSurveysReportingResponse,
        ListSurveysReportingResponseLinksItem,
        ListSurveysReportingResponseLinksItemMethod,
        ListSurveysReportingResponseSurveysItem,
        ListSurveysReportingResponseSurveysItemStatus,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetSurveyReportingResponse": ".types",
    "GetSurveyReportingResponseStatus": ".types",
    "GetSurveyResponsReportingResponse": ".types",
    "GetSurveyResponsReportingResponseContact": ".types",
    "GetSurveyResponsReportingResponseContactStatus": ".types",
    "GetSurveyResponsReportingResponseResultsItem": ".types",
    "GetSurveyResponsReportingResponseResultsItemQuestionType": ".types",
    "ListFacebookAdEcommerceProductActivityReportingRequestSortField": ".types",
    "ListFacebookAdEcommerceProductActivityReportingResponse": ".types",
    "ListFacebookAdEcommerceProductActivityReportingResponseLinksItem": ".types",
    "ListFacebookAdEcommerceProductActivityReportingResponseLinksItemMethod": ".types",
    "ListFacebookAdEcommerceProductActivityReportingResponseProductsItem": ".types",
    "ListFacebookAdsReportingRequestSortDir": ".types",
    "ListFacebookAdsReportingRequestSortField": ".types",
    "ListFacebookAdsReportingResponse": ".types",
    "ListFacebookAdsReportingResponseLinksItem": ".types",
    "ListFacebookAdsReportingResponseLinksItemMethod": ".types",
    "ListLandingPagesReportingResponse": ".types",
    "ListLandingPagesReportingResponseLinksItem": ".types",
    "ListLandingPagesReportingResponseLinksItemMethod": ".types",
    "ListReportingResponseItem": ".types",
    "ListReportingResponseItemMethod": ".types",
    "ListSurveyQuestionAnswersReportingRequestRespondentFamiliarityIs": ".types",
    "ListSurveyQuestionAnswersReportingResponse": ".types",
    "ListSurveyQuestionAnswersReportingResponseAnswersItem": ".types",
    "ListSurveyQuestionAnswersReportingResponseAnswersItemContact": ".types",
    "ListSurveyQuestionAnswersReportingResponseAnswersItemContactStatus": ".types",
    "ListSurveyQuestionAnswersReportingResponseLinksItem": ".types",
    "ListSurveyQuestionAnswersReportingResponseLinksItemMethod": ".types",
    "ListSurveyQuestionsReportingResponse": ".types",
    "ListSurveyQuestionsReportingResponseLinksItem": ".types",
    "ListSurveyQuestionsReportingResponseLinksItemMethod": ".types",
    "ListSurveyResponsesReportingRequestRespondentFamiliarityIs": ".types",
    "ListSurveyResponsesReportingResponse": ".types",
    "ListSurveyResponsesReportingResponseLinksItem": ".types",
    "ListSurveyResponsesReportingResponseLinksItemMethod": ".types",
    "ListSurveyResponsesReportingResponseResponsesItem": ".types",
    "ListSurveyResponsesReportingResponseResponsesItemContact": ".types",
    "ListSurveyResponsesReportingResponseResponsesItemContactStatus": ".types",
    "ListSurveysReportingResponse": ".types",
    "ListSurveysReportingResponseLinksItem": ".types",
    "ListSurveysReportingResponseLinksItemMethod": ".types",
    "ListSurveysReportingResponseSurveysItem": ".types",
    "ListSurveysReportingResponseSurveysItemStatus": ".types",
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
