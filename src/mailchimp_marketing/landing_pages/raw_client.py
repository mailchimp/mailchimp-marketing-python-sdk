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
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.landing_page import LandingPage
from .types.create_landing_pages_request_tracking import CreateLandingPagesRequestTracking
from .types.create_landing_pages_request_type import CreateLandingPagesRequestType
from .types.list_content_landing_pages_response import ListContentLandingPagesResponse
from .types.list_landing_pages_request_sort_dir import ListLandingPagesRequestSortDir
from .types.list_landing_pages_request_sort_field import ListLandingPagesRequestSortField
from .types.list_landing_pages_response import ListLandingPagesResponse
from .types.update_landing_pages_request_tracking import UpdateLandingPagesRequestTracking
from pydantic import ValidationError

# this is used as the default value for optional parameters
OMIT = typing.cast(typing.Any, ...)


class RawLandingPagesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list(
        self,
        *,
        sort_dir: typing.Optional[ListLandingPagesRequestSortDir] = None,
        sort_field: typing.Optional[ListLandingPagesRequestSortField] = None,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListLandingPagesResponse]:
        """
        Get all landing pages.

        Parameters
        ----------
        sort_dir : typing.Optional[ListLandingPagesRequestSortDir]
            Determines the order direction for sorted results.

        sort_field : typing.Optional[ListLandingPagesRequestSortField]
            Returns files sorted by the specified field.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListLandingPagesResponse]
            Landing Pages Collection
        """
        _response = self._client_wrapper.httpx_client.request(
            "3.0/landing-pages",
            method="GET",
            params={
                "sort_dir": sort_dir,
                "sort_field": sort_field,
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "exclude_fields": ",".join(map(str, exclude_fields))
                if isinstance(exclude_fields, (list, tuple, set))
                else exclude_fields,
                "count": count,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListLandingPagesResponse,
                    parse_obj_as(
                        type_=ListLandingPagesResponse,  # type: ignore
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create(
        self,
        *,
        use_default_list: typing.Optional[bool] = None,
        description: typing.Optional[str] = OMIT,
        list_id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        store_id: typing.Optional[str] = OMIT,
        template_id: typing.Optional[int] = OMIT,
        title: typing.Optional[str] = OMIT,
        tracking: typing.Optional[CreateLandingPagesRequestTracking] = OMIT,
        type: typing.Optional[CreateLandingPagesRequestType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LandingPage]:
        """
        Create an unpublished and contentless Mailchimp landing page.

        Parameters
        ----------
        use_default_list : typing.Optional[bool]
            Will create the Landing Page using the account's Default List instead of requiring a list_id.

        description : typing.Optional[str]
            The description of this landing page.

        list_id : typing.Optional[str]
            The list's ID associated with this landing page.

        name : typing.Optional[str]
            The name of this landing page.

        store_id : typing.Optional[str]
            The ID of the store associated with this landing page.

        template_id : typing.Optional[int]
            The template_id of this landing page.

        title : typing.Optional[str]
            The title of this landing page seen in the browser's title bar.

        tracking : typing.Optional[CreateLandingPagesRequestTracking]
            The tracking settings applied to this landing page.

        type : typing.Optional[CreateLandingPagesRequestType]
            The type of template the landing page has.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LandingPage]

        """
        _response = self._client_wrapper.httpx_client.request(
            "3.0/landing-pages",
            method="POST",
            params={
                "use_default_list": use_default_list,
            },
            json={
                "description": description,
                "list_id": list_id,
                "name": name,
                "store_id": store_id,
                "template_id": template_id,
                "title": title,
                "tracking": convert_and_respect_annotation_metadata(
                    object_=tracking, annotation=CreateLandingPagesRequestTracking, direction="write"
                ),
                "type": type,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LandingPage,
                    parse_obj_as(
                        type_=LandingPage,  # type: ignore
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get(
        self,
        page_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LandingPage]:
        """
        Get information about a specific page.

        Parameters
        ----------
        page_id : str
            The unique id for the page.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LandingPage]
            Landing Pages Instance
        """
        _response = self._client_wrapper.httpx_client.request(
            f"3.0/landing-pages/{encode_path_param(page_id)}",
            method="GET",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "exclude_fields": ",".join(map(str, exclude_fields))
                if isinstance(exclude_fields, (list, tuple, set))
                else exclude_fields,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LandingPage,
                    parse_obj_as(
                        type_=LandingPage,  # type: ignore
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete(self, page_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Delete a landing page.

        Parameters
        ----------
        page_id : str
            The unique id for the page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"3.0/landing-pages/{encode_path_param(page_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update(
        self,
        page_id: str,
        *,
        description: typing.Optional[str] = OMIT,
        list_id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        store_id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        tracking: typing.Optional[UpdateLandingPagesRequestTracking] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LandingPage]:
        """
        Update a landing page.

        Parameters
        ----------
        page_id : str
            The unique id for the page.

        description : typing.Optional[str]
            The description of this landing page.

        list_id : typing.Optional[str]
            The list's ID associated with this landing page.

        name : typing.Optional[str]
            The name of this landing page.

        store_id : typing.Optional[str]
            The ID of the store associated with this landing page.

        title : typing.Optional[str]
            The title of this landing page seen in the browser's title bar.

        tracking : typing.Optional[UpdateLandingPagesRequestTracking]
            The tracking settings applied to this landing page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LandingPage]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"3.0/landing-pages/{encode_path_param(page_id)}",
            method="PATCH",
            json={
                "description": description,
                "list_id": list_id,
                "name": name,
                "store_id": store_id,
                "title": title,
                "tracking": convert_and_respect_annotation_metadata(
                    object_=tracking, annotation=UpdateLandingPagesRequestTracking, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LandingPage,
                    parse_obj_as(
                        type_=LandingPage,  # type: ignore
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_action_publish(
        self, page_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Publish a landing page that is in draft, unpublished, or has been previously published and edited.

        Parameters
        ----------
        page_id : str
            The unique id for the page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"3.0/landing-pages/{encode_path_param(page_id)}/actions/publish",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_action_unpublish(
        self, page_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Unpublish a landing page that is in draft or has been published.

        Parameters
        ----------
        page_id : str
            The unique id for the page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"3.0/landing-pages/{encode_path_param(page_id)}/actions/unpublish",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_content(
        self,
        page_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListContentLandingPagesResponse]:
        """
        Get the the HTML for your landing page.

        Parameters
        ----------
        page_id : str
            The unique id for the page.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListContentLandingPagesResponse]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"3.0/landing-pages/{encode_path_param(page_id)}/content",
            method="GET",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "exclude_fields": ",".join(map(str, exclude_fields))
                if isinstance(exclude_fields, (list, tuple, set))
                else exclude_fields,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListContentLandingPagesResponse,
                    parse_obj_as(
                        type_=ListContentLandingPagesResponse,  # type: ignore
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawLandingPagesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list(
        self,
        *,
        sort_dir: typing.Optional[ListLandingPagesRequestSortDir] = None,
        sort_field: typing.Optional[ListLandingPagesRequestSortField] = None,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListLandingPagesResponse]:
        """
        Get all landing pages.

        Parameters
        ----------
        sort_dir : typing.Optional[ListLandingPagesRequestSortDir]
            Determines the order direction for sorted results.

        sort_field : typing.Optional[ListLandingPagesRequestSortField]
            Returns files sorted by the specified field.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListLandingPagesResponse]
            Landing Pages Collection
        """
        _response = await self._client_wrapper.httpx_client.request(
            "3.0/landing-pages",
            method="GET",
            params={
                "sort_dir": sort_dir,
                "sort_field": sort_field,
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "exclude_fields": ",".join(map(str, exclude_fields))
                if isinstance(exclude_fields, (list, tuple, set))
                else exclude_fields,
                "count": count,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListLandingPagesResponse,
                    parse_obj_as(
                        type_=ListLandingPagesResponse,  # type: ignore
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create(
        self,
        *,
        use_default_list: typing.Optional[bool] = None,
        description: typing.Optional[str] = OMIT,
        list_id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        store_id: typing.Optional[str] = OMIT,
        template_id: typing.Optional[int] = OMIT,
        title: typing.Optional[str] = OMIT,
        tracking: typing.Optional[CreateLandingPagesRequestTracking] = OMIT,
        type: typing.Optional[CreateLandingPagesRequestType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LandingPage]:
        """
        Create an unpublished and contentless Mailchimp landing page.

        Parameters
        ----------
        use_default_list : typing.Optional[bool]
            Will create the Landing Page using the account's Default List instead of requiring a list_id.

        description : typing.Optional[str]
            The description of this landing page.

        list_id : typing.Optional[str]
            The list's ID associated with this landing page.

        name : typing.Optional[str]
            The name of this landing page.

        store_id : typing.Optional[str]
            The ID of the store associated with this landing page.

        template_id : typing.Optional[int]
            The template_id of this landing page.

        title : typing.Optional[str]
            The title of this landing page seen in the browser's title bar.

        tracking : typing.Optional[CreateLandingPagesRequestTracking]
            The tracking settings applied to this landing page.

        type : typing.Optional[CreateLandingPagesRequestType]
            The type of template the landing page has.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LandingPage]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "3.0/landing-pages",
            method="POST",
            params={
                "use_default_list": use_default_list,
            },
            json={
                "description": description,
                "list_id": list_id,
                "name": name,
                "store_id": store_id,
                "template_id": template_id,
                "title": title,
                "tracking": convert_and_respect_annotation_metadata(
                    object_=tracking, annotation=CreateLandingPagesRequestTracking, direction="write"
                ),
                "type": type,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LandingPage,
                    parse_obj_as(
                        type_=LandingPage,  # type: ignore
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get(
        self,
        page_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LandingPage]:
        """
        Get information about a specific page.

        Parameters
        ----------
        page_id : str
            The unique id for the page.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LandingPage]
            Landing Pages Instance
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"3.0/landing-pages/{encode_path_param(page_id)}",
            method="GET",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "exclude_fields": ",".join(map(str, exclude_fields))
                if isinstance(exclude_fields, (list, tuple, set))
                else exclude_fields,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LandingPage,
                    parse_obj_as(
                        type_=LandingPage,  # type: ignore
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete(
        self, page_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete a landing page.

        Parameters
        ----------
        page_id : str
            The unique id for the page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"3.0/landing-pages/{encode_path_param(page_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update(
        self,
        page_id: str,
        *,
        description: typing.Optional[str] = OMIT,
        list_id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        store_id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        tracking: typing.Optional[UpdateLandingPagesRequestTracking] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LandingPage]:
        """
        Update a landing page.

        Parameters
        ----------
        page_id : str
            The unique id for the page.

        description : typing.Optional[str]
            The description of this landing page.

        list_id : typing.Optional[str]
            The list's ID associated with this landing page.

        name : typing.Optional[str]
            The name of this landing page.

        store_id : typing.Optional[str]
            The ID of the store associated with this landing page.

        title : typing.Optional[str]
            The title of this landing page seen in the browser's title bar.

        tracking : typing.Optional[UpdateLandingPagesRequestTracking]
            The tracking settings applied to this landing page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LandingPage]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"3.0/landing-pages/{encode_path_param(page_id)}",
            method="PATCH",
            json={
                "description": description,
                "list_id": list_id,
                "name": name,
                "store_id": store_id,
                "title": title,
                "tracking": convert_and_respect_annotation_metadata(
                    object_=tracking, annotation=UpdateLandingPagesRequestTracking, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LandingPage,
                    parse_obj_as(
                        type_=LandingPage,  # type: ignore
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_action_publish(
        self, page_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Publish a landing page that is in draft, unpublished, or has been previously published and edited.

        Parameters
        ----------
        page_id : str
            The unique id for the page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"3.0/landing-pages/{encode_path_param(page_id)}/actions/publish",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_action_unpublish(
        self, page_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Unpublish a landing page that is in draft or has been published.

        Parameters
        ----------
        page_id : str
            The unique id for the page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"3.0/landing-pages/{encode_path_param(page_id)}/actions/unpublish",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_content(
        self,
        page_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListContentLandingPagesResponse]:
        """
        Get the the HTML for your landing page.

        Parameters
        ----------
        page_id : str
            The unique id for the page.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListContentLandingPagesResponse]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"3.0/landing-pages/{encode_path_param(page_id)}/content",
            method="GET",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "exclude_fields": ",".join(map(str, exclude_fields))
                if isinstance(exclude_fields, (list, tuple, set))
                else exclude_fields,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListContentLandingPagesResponse,
                    parse_obj_as(
                        type_=ListContentLandingPagesResponse,  # type: ignore
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
