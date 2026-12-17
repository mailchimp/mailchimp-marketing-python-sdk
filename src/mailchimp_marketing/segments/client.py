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

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.segment_definition import SegmentDefinition
from .raw_client import AsyncRawSegmentsClient, RawSegmentsClient
from .types.create_segment_response import CreateSegmentResponse
from .types.create_segment_snapshot_response import CreateSegmentSnapshotResponse
from .types.get_segment_count_response import GetSegmentCountResponse
from .types.get_segment_list_request_sort_dir import GetSegmentListRequestSortDir
from .types.get_segment_list_request_sort_field import GetSegmentListRequestSortField
from .types.get_segment_list_response import GetSegmentListResponse
from .types.get_segment_response import GetSegmentResponse
from .types.get_segment_snapshot_contact_id_list_response import GetSegmentSnapshotContactIdListResponse
from .types.get_segment_snapshot_response import GetSegmentSnapshotResponse
from .types.update_segment_response import UpdateSegmentResponse

# this is used as the default value for optional parameters
OMIT = typing.cast(typing.Any, ...)


class SegmentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSegmentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSegmentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSegmentsClient
        """
        return self._raw_client

    def get_segment_list(
        self,
        *,
        list_id: str,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        sort_field: typing.Optional[GetSegmentListRequestSortField] = None,
        sort_dir: typing.Optional[GetSegmentListRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSegmentListResponse:
        """
        Get the segments of a list. The response contains only metadata. It includes advanced segments and read-only segments that other Mailchimp tools made, for example Google Analytics segments and segments from the AI segment builder. The `read_only` property of each segment shows if you can update it.

        Parameters
        ----------
        list_id : str
            The unique ID of the list to get segments from.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of segments to return. The default is 10. Use a whole number from 1 to 1000. If you use a different value, the API returns a 400 error. The API does not change the value.

        cursor : typing.Optional[str]
            To get the next page of segments, set `cursor` to the `next_cursor` value from the previous response. Do not make or change a cursor value. If you do, pagination can stop without notice. To get the first page, do not include `cursor`. If a response does not contain `next_cursor`, there are no more pages. If segments are created or deleted while you get the pages, the response can skip or repeat a segment.

        sort_field : typing.Optional[GetSegmentListRequestSortField]
            The field to sort the segments by.

        sort_dir : typing.Optional[GetSegmentListRequestSortDir]
            The sort direction. The default is DESC. Use ASC or DESC. The value is not case-sensitive. If you use a different value, the API returns a 400 error.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSegmentListResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.segments.get_segment_list(
            list_id="list_id",
        )
        """
        _response = self._raw_client.get_segment_list(
            list_id=list_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            cursor=cursor,
            sort_field=sort_field,
            sort_dir=sort_dir,
            request_options=request_options,
        )
        return _response.data

    def create_segment(
        self,
        *,
        definition: SegmentDefinition,
        list_id: str,
        name: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateSegmentResponse:
        """
        Create an advanced segment from a segment definition. The account's plan must include advanced segmentation. If it does not, the API returns a 403 error.

        Parameters
        ----------
        definition : SegmentDefinition

        list_id : str
            The unique ID of the list that contains the segment.

        name : str
            The name of the segment.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateSegmentResponse


        Examples
        --------
        from mailchimp_marketing import (
            MailchimpClient,
            SegmentDefinition,
            SegmentDefinitionContacts,
            SegmentDefinitionContactsEmail,
            SegmentDefinitionContactsEmailMarketingItem,
        )

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.segments.create_segment(
            definition=SegmentDefinition(
                conditions=[
                    {"field": "merge0", "op": "contains", "value": ["yahoo.com"]}
                ],
                contacts=SegmentDefinitionContacts(
                    email=SegmentDefinitionContactsEmail(
                        marketing=[
                            SegmentDefinitionContactsEmailMarketingItem(
                                sendable=True,
                            )
                        ],
                    ),
                ),
                match="all",
                schema_version=2,
            ),
            list_id="a1b2c3d4e5",
            name="Example Segment",
        )
        """
        _response = self._raw_client.create_segment(
            definition=definition, list_id=list_id, name=name, request_options=request_options
        )
        return _response.data

    def get_segment(
        self,
        segment_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSegmentResponse:
        """
        Get the metadata of a segment. If the segment is not read-only, the response also contains its definition. Read-only segments do not have a definition.

        Parameters
        ----------
        segment_id : str
            The unique id for the segment.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSegmentResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.segments.get_segment(
            segment_id="segment_id",
        )
        """
        _response = self._raw_client.get_segment(
            segment_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def delete_segment(self, segment_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an advanced segment. You cannot delete a read-only segment.

        Parameters
        ----------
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
        client.segments.delete_segment(
            segment_id="segment_id",
        )
        """
        _response = self._raw_client.delete_segment(segment_id, request_options=request_options)
        return _response.data

    def update_segment(
        self,
        segment_id: str,
        *,
        definition: typing.Optional[SegmentDefinition] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateSegmentResponse:
        """
        Update the name, the definition, or both of an advanced segment. You cannot update a read-only segment. The account's plan must include advanced segmentation. If it does not, the API returns a 403 error. You cannot change `list_id` or `read_only`. If a request includes one of them, the API returns a 400 error.

        Parameters
        ----------
        segment_id : str
            The unique id for the segment.

        definition : typing.Optional[SegmentDefinition]

        name : typing.Optional[str]
            The name of the segment.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateSegmentResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.segments.update_segment(
            segment_id="segment_id",
        )
        """
        _response = self._raw_client.update_segment(
            segment_id, definition=definition, name=name, request_options=request_options
        )
        return _response.data

    def create_segment_snapshot(
        self, segment_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateSegmentSnapshotResponse:
        """
        Start a snapshot of the members of a segment. The API makes the snapshot in the background. Use Get Segment Snapshot to see its status. To snapshot an advanced segment, the account's plan must include advanced segmentation. If it does not, the API returns a 403 error. Other types of segment do not need advanced segmentation.

        Parameters
        ----------
        segment_id : str
            The unique id for the segment.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateSegmentSnapshotResponse
            The snapshot request that the API accepted.

        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.segments.create_segment_snapshot(
            segment_id="segment_id",
        )
        """
        _response = self._raw_client.create_segment_snapshot(segment_id, request_options=request_options)
        return _response.data

    def get_segment_snapshot(
        self, segment_id: str, snapshot_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetSegmentSnapshotResponse:
        """
        Get the status of a segment snapshot.

        Parameters
        ----------
        segment_id : str
            The unique id for the segment.

        snapshot_id : str
            The unique id for the snapshot.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSegmentSnapshotResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.segments.get_segment_snapshot(
            segment_id="segment_id",
            snapshot_id="snapshot_id",
        )
        """
        _response = self._raw_client.get_segment_snapshot(segment_id, snapshot_id, request_options=request_options)
        return _response.data

    def get_segment_snapshot_contact_id_list(
        self,
        segment_id: str,
        snapshot_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSegmentSnapshotContactIdListResponse:
        """
        Get the contact IDs of the members in a segment snapshot, one page at a time.

        Parameters
        ----------
        segment_id : str
            The unique id for the segment.

        snapshot_id : str
            The unique id for the snapshot.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        limit : typing.Optional[int]
            The number of members to return in one page. The default is 1000. The maximum is 100000.

        cursor : typing.Optional[str]
            Paginate through a collection of records by setting the `cursor` parameter to a `next_cursor` attribute returned by a previous request. Default value fetches the first "page" of results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSegmentSnapshotContactIdListResponse
            The API returns this when the snapshot is complete.

        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.segments.get_segment_snapshot_contact_id_list(
            segment_id="segment_id",
            snapshot_id="snapshot_id",
        )
        """
        _response = self._raw_client.get_segment_snapshot_contact_id_list(
            segment_id,
            snapshot_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            limit=limit,
            cursor=cursor,
            request_options=request_options,
        )
        return _response.data

    def get_segment_count(
        self, segment_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetSegmentCountResponse:
        """
        Get the current number of members in a segment. If there is no recent count, the API calculates a new count. The request waits until the count is complete.

        Parameters
        ----------
        segment_id : str
            The unique id for the segment.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSegmentCountResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.segments.get_segment_count(
            segment_id="segment_id",
        )
        """
        _response = self._raw_client.get_segment_count(segment_id, request_options=request_options)
        return _response.data


class AsyncSegmentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSegmentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSegmentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSegmentsClient
        """
        return self._raw_client

    async def get_segment_list(
        self,
        *,
        list_id: str,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        sort_field: typing.Optional[GetSegmentListRequestSortField] = None,
        sort_dir: typing.Optional[GetSegmentListRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSegmentListResponse:
        """
        Get the segments of a list. The response contains only metadata. It includes advanced segments and read-only segments that other Mailchimp tools made, for example Google Analytics segments and segments from the AI segment builder. The `read_only` property of each segment shows if you can update it.

        Parameters
        ----------
        list_id : str
            The unique ID of the list to get segments from.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of segments to return. The default is 10. Use a whole number from 1 to 1000. If you use a different value, the API returns a 400 error. The API does not change the value.

        cursor : typing.Optional[str]
            To get the next page of segments, set `cursor` to the `next_cursor` value from the previous response. Do not make or change a cursor value. If you do, pagination can stop without notice. To get the first page, do not include `cursor`. If a response does not contain `next_cursor`, there are no more pages. If segments are created or deleted while you get the pages, the response can skip or repeat a segment.

        sort_field : typing.Optional[GetSegmentListRequestSortField]
            The field to sort the segments by.

        sort_dir : typing.Optional[GetSegmentListRequestSortDir]
            The sort direction. The default is DESC. Use ASC or DESC. The value is not case-sensitive. If you use a different value, the API returns a 400 error.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSegmentListResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.segments.get_segment_list(
                list_id="list_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_segment_list(
            list_id=list_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            cursor=cursor,
            sort_field=sort_field,
            sort_dir=sort_dir,
            request_options=request_options,
        )
        return _response.data

    async def create_segment(
        self,
        *,
        definition: SegmentDefinition,
        list_id: str,
        name: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateSegmentResponse:
        """
        Create an advanced segment from a segment definition. The account's plan must include advanced segmentation. If it does not, the API returns a 403 error.

        Parameters
        ----------
        definition : SegmentDefinition

        list_id : str
            The unique ID of the list that contains the segment.

        name : str
            The name of the segment.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateSegmentResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import (
            AsyncMailchimpClient,
            SegmentDefinition,
            SegmentDefinitionContacts,
            SegmentDefinitionContactsEmail,
            SegmentDefinitionContactsEmailMarketingItem,
        )

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.segments.create_segment(
                definition=SegmentDefinition(
                    conditions=[
                        {"field": "merge0", "op": "contains", "value": ["yahoo.com"]}
                    ],
                    contacts=SegmentDefinitionContacts(
                        email=SegmentDefinitionContactsEmail(
                            marketing=[
                                SegmentDefinitionContactsEmailMarketingItem(
                                    sendable=True,
                                )
                            ],
                        ),
                    ),
                    match="all",
                    schema_version=2,
                ),
                list_id="a1b2c3d4e5",
                name="Example Segment",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_segment(
            definition=definition, list_id=list_id, name=name, request_options=request_options
        )
        return _response.data

    async def get_segment(
        self,
        segment_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSegmentResponse:
        """
        Get the metadata of a segment. If the segment is not read-only, the response also contains its definition. Read-only segments do not have a definition.

        Parameters
        ----------
        segment_id : str
            The unique id for the segment.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSegmentResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.segments.get_segment(
                segment_id="segment_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_segment(
            segment_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def delete_segment(self, segment_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an advanced segment. You cannot delete a read-only segment.

        Parameters
        ----------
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
            await client.segments.delete_segment(
                segment_id="segment_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_segment(segment_id, request_options=request_options)
        return _response.data

    async def update_segment(
        self,
        segment_id: str,
        *,
        definition: typing.Optional[SegmentDefinition] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateSegmentResponse:
        """
        Update the name, the definition, or both of an advanced segment. You cannot update a read-only segment. The account's plan must include advanced segmentation. If it does not, the API returns a 403 error. You cannot change `list_id` or `read_only`. If a request includes one of them, the API returns a 400 error.

        Parameters
        ----------
        segment_id : str
            The unique id for the segment.

        definition : typing.Optional[SegmentDefinition]

        name : typing.Optional[str]
            The name of the segment.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateSegmentResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.segments.update_segment(
                segment_id="segment_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_segment(
            segment_id, definition=definition, name=name, request_options=request_options
        )
        return _response.data

    async def create_segment_snapshot(
        self, segment_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateSegmentSnapshotResponse:
        """
        Start a snapshot of the members of a segment. The API makes the snapshot in the background. Use Get Segment Snapshot to see its status. To snapshot an advanced segment, the account's plan must include advanced segmentation. If it does not, the API returns a 403 error. Other types of segment do not need advanced segmentation.

        Parameters
        ----------
        segment_id : str
            The unique id for the segment.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateSegmentSnapshotResponse
            The snapshot request that the API accepted.

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.segments.create_segment_snapshot(
                segment_id="segment_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_segment_snapshot(segment_id, request_options=request_options)
        return _response.data

    async def get_segment_snapshot(
        self, segment_id: str, snapshot_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetSegmentSnapshotResponse:
        """
        Get the status of a segment snapshot.

        Parameters
        ----------
        segment_id : str
            The unique id for the segment.

        snapshot_id : str
            The unique id for the snapshot.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSegmentSnapshotResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.segments.get_segment_snapshot(
                segment_id="segment_id",
                snapshot_id="snapshot_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_segment_snapshot(
            segment_id, snapshot_id, request_options=request_options
        )
        return _response.data

    async def get_segment_snapshot_contact_id_list(
        self,
        segment_id: str,
        snapshot_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSegmentSnapshotContactIdListResponse:
        """
        Get the contact IDs of the members in a segment snapshot, one page at a time.

        Parameters
        ----------
        segment_id : str
            The unique id for the segment.

        snapshot_id : str
            The unique id for the snapshot.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        limit : typing.Optional[int]
            The number of members to return in one page. The default is 1000. The maximum is 100000.

        cursor : typing.Optional[str]
            Paginate through a collection of records by setting the `cursor` parameter to a `next_cursor` attribute returned by a previous request. Default value fetches the first "page" of results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSegmentSnapshotContactIdListResponse
            The API returns this when the snapshot is complete.

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.segments.get_segment_snapshot_contact_id_list(
                segment_id="segment_id",
                snapshot_id="snapshot_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_segment_snapshot_contact_id_list(
            segment_id,
            snapshot_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            limit=limit,
            cursor=cursor,
            request_options=request_options,
        )
        return _response.data

    async def get_segment_count(
        self, segment_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetSegmentCountResponse:
        """
        Get the current number of members in a segment. If there is no recent count, the API calculates a new count. The request waits until the count is complete.

        Parameters
        ----------
        segment_id : str
            The unique id for the segment.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSegmentCountResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.segments.get_segment_count(
                segment_id="segment_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_segment_count(segment_id, request_options=request_options)
        return _response.data
