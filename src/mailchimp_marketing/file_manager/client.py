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
from ..core.pagination import AsyncPager, SyncPager
from ..core.request_options import RequestOptions
from ..types.gallery_file import GalleryFile
from .raw_client import AsyncRawFileManagerClient, RawFileManagerClient
from .types.create_folder_file_manager_response import CreateFolderFileManagerResponse
from .types.get_folder_file_manager_response import GetFolderFileManagerResponse
from .types.list_file_manager_response_item import ListFileManagerResponseItem
from .types.list_files_file_manager_request_sort_dir import ListFilesFileManagerRequestSortDir
from .types.list_files_file_manager_request_sort_field import ListFilesFileManagerRequestSortField
from .types.list_files_file_manager_response import ListFilesFileManagerResponse
from .types.list_folder_files_file_manager_request_sort_dir import ListFolderFilesFileManagerRequestSortDir
from .types.list_folder_files_file_manager_request_sort_field import ListFolderFilesFileManagerRequestSortField
from .types.list_folder_files_file_manager_response import ListFolderFilesFileManagerResponse
from .types.list_folders_file_manager_response import ListFoldersFileManagerResponse
from .types.list_folders_file_manager_response_folders_item import ListFoldersFileManagerResponseFoldersItem
from .types.update_folder_file_manager_response import UpdateFolderFileManagerResponse

# this is used as the default value for optional parameters
OMIT = typing.cast(typing.Any, ...)


class FileManagerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFileManagerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFileManagerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFileManagerClient
        """
        return self._raw_client

    def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ListFileManagerResponseItem]:
        """
        Get information about the file-manager endpoint's resources

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ListFileManagerResponseItem]
            A file manager.

        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.file_manager.list()
        """
        _response = self._raw_client.list(request_options=request_options)
        return _response.data

    def list_files(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        type: typing.Optional[str] = None,
        created_by: typing.Optional[str] = None,
        before_created_at: typing.Optional[str] = None,
        since_created_at: typing.Optional[str] = None,
        sort_field: typing.Optional[ListFilesFileManagerRequestSortField] = None,
        sort_dir: typing.Optional[ListFilesFileManagerRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[GalleryFile, ListFilesFileManagerResponse]:
        """
        Get a list of available images and files stored in the File Manager for the account.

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

        type : typing.Optional[str]
            The file type for the File Manager file.

        created_by : typing.Optional[str]
            The Mailchimp account user who created the File Manager file.

        before_created_at : typing.Optional[str]
            Restrict the response to files created before the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        since_created_at : typing.Optional[str]
            Restrict the response to files created after the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        sort_field : typing.Optional[ListFilesFileManagerRequestSortField]
            Returns files sorted by the specified field.

        sort_dir : typing.Optional[ListFilesFileManagerRequestSortDir]
            Determines the order direction for sorted results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[GalleryFile, ListFilesFileManagerResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.file_manager.list_files()
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_files(
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            type=type,
            created_by=created_by,
            before_created_at=before_created_at,
            since_created_at=since_created_at,
            sort_field=sort_field,
            sort_dir=sort_dir,
            request_options=request_options,
        )

    def create_file(
        self,
        *,
        file_data: str,
        name: str,
        folder_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GalleryFile:
        """
        Upload a new image or file to the File Manager.

        Parameters
        ----------
        file_data : str
            The base64-encoded contents of the file.

        name : str
            The name of the file.

        folder_id : typing.Optional[int]
            The id of the folder.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GalleryFile


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.file_manager.create_file(
            file_data="file_data",
            name="name",
        )
        """
        _response = self._raw_client.create_file(
            file_data=file_data, name=name, folder_id=folder_id, request_options=request_options
        )
        return _response.data

    def get_file(
        self,
        file_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GalleryFile:
        """
        Get information about a specific file in the File Manager.

        Parameters
        ----------
        file_id : str
            The unique id for the File Manager file.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GalleryFile


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.file_manager.get_file(
            file_id="file_id",
        )
        """
        _response = self._raw_client.get_file(
            file_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def delete_file(self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Remove a specific file from the File Manager.

        Parameters
        ----------
        file_id : str
            The unique id for the File Manager file.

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
        client.file_manager.delete_file(
            file_id="file_id",
        )
        """
        _response = self._raw_client.delete_file(file_id, request_options=request_options)
        return _response.data

    def update_file(
        self,
        file_id: str,
        *,
        folder_id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GalleryFile:
        """
        Update a file in the File Manager.

        Parameters
        ----------
        file_id : str
            The unique id for the File Manager file.

        folder_id : typing.Optional[int]
            The id of the folder. Setting `folder_id` to `0` will remove a file from its current folder.

        name : typing.Optional[str]
            The name of the file.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GalleryFile


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.file_manager.update_file(
            file_id="file_id",
        )
        """
        _response = self._raw_client.update_file(
            file_id, folder_id=folder_id, name=name, request_options=request_options
        )
        return _response.data

    def list_folders(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        created_by: typing.Optional[str] = None,
        before_created_at: typing.Optional[str] = None,
        since_created_at: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[ListFoldersFileManagerResponseFoldersItem, ListFoldersFileManagerResponse]:
        """
        Get a list of all folders in the File Manager.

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

        created_by : typing.Optional[str]
            The Mailchimp account user who created the File Manager file.

        before_created_at : typing.Optional[str]
            Restrict the response to files created before the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        since_created_at : typing.Optional[str]
            Restrict the response to files created after the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[ListFoldersFileManagerResponseFoldersItem, ListFoldersFileManagerResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.file_manager.list_folders()
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_folders(
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            created_by=created_by,
            before_created_at=before_created_at,
            since_created_at=since_created_at,
            request_options=request_options,
        )

    def create_folder(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateFolderFileManagerResponse:
        """
        Create a new folder in the File Manager.

        Parameters
        ----------
        name : str
            The name of the folder.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateFolderFileManagerResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.file_manager.create_folder(
            name="name",
        )
        """
        _response = self._raw_client.create_folder(name=name, request_options=request_options)
        return _response.data

    def get_folder(
        self,
        folder_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetFolderFileManagerResponse:
        """
        Get information about a specific folder in the File Manager.

        Parameters
        ----------
        folder_id : str
            The unique id for the File Manager folder.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFolderFileManagerResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.file_manager.get_folder(
            folder_id="folder_id",
        )
        """
        _response = self._raw_client.get_folder(
            folder_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def delete_folder(self, folder_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific folder in the File Manager.

        Parameters
        ----------
        folder_id : str
            The unique id for the File Manager folder.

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
        client.file_manager.delete_folder(
            folder_id="folder_id",
        )
        """
        _response = self._raw_client.delete_folder(folder_id, request_options=request_options)
        return _response.data

    def update_folder(
        self, folder_id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UpdateFolderFileManagerResponse:
        """
        Update a specific File Manager folder.

        Parameters
        ----------
        folder_id : str
            The unique id for the File Manager folder.

        name : str
            The name of the folder.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateFolderFileManagerResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.file_manager.update_folder(
            folder_id="folder_id",
            name="name",
        )
        """
        _response = self._raw_client.update_folder(folder_id, name=name, request_options=request_options)
        return _response.data

    def list_folder_files(
        self,
        folder_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        type: typing.Optional[str] = None,
        created_by: typing.Optional[str] = None,
        before_created_at: typing.Optional[str] = None,
        since_created_at: typing.Optional[str] = None,
        sort_field: typing.Optional[ListFolderFilesFileManagerRequestSortField] = None,
        sort_dir: typing.Optional[ListFolderFilesFileManagerRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[GalleryFile, ListFolderFilesFileManagerResponse]:
        """
        Get a list of available images and files stored in this folder.

        Parameters
        ----------
        folder_id : str
            The unique id for the File Manager folder.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        type : typing.Optional[str]
            The file type for the File Manager file.

        created_by : typing.Optional[str]
            The Mailchimp account user who created the File Manager file.

        before_created_at : typing.Optional[str]
            Restrict the response to files created before the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        since_created_at : typing.Optional[str]
            Restrict the response to files created after the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        sort_field : typing.Optional[ListFolderFilesFileManagerRequestSortField]
            Returns files sorted by the specified field.

        sort_dir : typing.Optional[ListFolderFilesFileManagerRequestSortDir]
            Determines the order direction for sorted results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[GalleryFile, ListFolderFilesFileManagerResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.file_manager.list_folder_files(
            folder_id="folder_id",
        )
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_folder_files(
            folder_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            type=type,
            created_by=created_by,
            before_created_at=before_created_at,
            since_created_at=since_created_at,
            sort_field=sort_field,
            sort_dir=sort_dir,
            request_options=request_options,
        )


class AsyncFileManagerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFileManagerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFileManagerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFileManagerClient
        """
        return self._raw_client

    async def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ListFileManagerResponseItem]:
        """
        Get information about the file-manager endpoint's resources

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ListFileManagerResponseItem]
            A file manager.

        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.file_manager.list()


        asyncio.run(main())
        """
        _response = await self._raw_client.list(request_options=request_options)
        return _response.data

    async def list_files(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        type: typing.Optional[str] = None,
        created_by: typing.Optional[str] = None,
        before_created_at: typing.Optional[str] = None,
        since_created_at: typing.Optional[str] = None,
        sort_field: typing.Optional[ListFilesFileManagerRequestSortField] = None,
        sort_dir: typing.Optional[ListFilesFileManagerRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[GalleryFile, ListFilesFileManagerResponse]:
        """
        Get a list of available images and files stored in the File Manager for the account.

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

        type : typing.Optional[str]
            The file type for the File Manager file.

        created_by : typing.Optional[str]
            The Mailchimp account user who created the File Manager file.

        before_created_at : typing.Optional[str]
            Restrict the response to files created before the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        since_created_at : typing.Optional[str]
            Restrict the response to files created after the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        sort_field : typing.Optional[ListFilesFileManagerRequestSortField]
            Returns files sorted by the specified field.

        sort_dir : typing.Optional[ListFilesFileManagerRequestSortDir]
            Determines the order direction for sorted results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[GalleryFile, ListFilesFileManagerResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.file_manager.list_files()
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_files(
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            type=type,
            created_by=created_by,
            before_created_at=before_created_at,
            since_created_at=since_created_at,
            sort_field=sort_field,
            sort_dir=sort_dir,
            request_options=request_options,
        )

    async def create_file(
        self,
        *,
        file_data: str,
        name: str,
        folder_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GalleryFile:
        """
        Upload a new image or file to the File Manager.

        Parameters
        ----------
        file_data : str
            The base64-encoded contents of the file.

        name : str
            The name of the file.

        folder_id : typing.Optional[int]
            The id of the folder.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GalleryFile


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.file_manager.create_file(
                file_data="file_data",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_file(
            file_data=file_data, name=name, folder_id=folder_id, request_options=request_options
        )
        return _response.data

    async def get_file(
        self,
        file_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GalleryFile:
        """
        Get information about a specific file in the File Manager.

        Parameters
        ----------
        file_id : str
            The unique id for the File Manager file.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GalleryFile


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.file_manager.get_file(
                file_id="file_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_file(
            file_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def delete_file(self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Remove a specific file from the File Manager.

        Parameters
        ----------
        file_id : str
            The unique id for the File Manager file.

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
            await client.file_manager.delete_file(
                file_id="file_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_file(file_id, request_options=request_options)
        return _response.data

    async def update_file(
        self,
        file_id: str,
        *,
        folder_id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GalleryFile:
        """
        Update a file in the File Manager.

        Parameters
        ----------
        file_id : str
            The unique id for the File Manager file.

        folder_id : typing.Optional[int]
            The id of the folder. Setting `folder_id` to `0` will remove a file from its current folder.

        name : typing.Optional[str]
            The name of the file.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GalleryFile


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.file_manager.update_file(
                file_id="file_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_file(
            file_id, folder_id=folder_id, name=name, request_options=request_options
        )
        return _response.data

    async def list_folders(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        created_by: typing.Optional[str] = None,
        before_created_at: typing.Optional[str] = None,
        since_created_at: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[ListFoldersFileManagerResponseFoldersItem, ListFoldersFileManagerResponse]:
        """
        Get a list of all folders in the File Manager.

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

        created_by : typing.Optional[str]
            The Mailchimp account user who created the File Manager file.

        before_created_at : typing.Optional[str]
            Restrict the response to files created before the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        since_created_at : typing.Optional[str]
            Restrict the response to files created after the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[ListFoldersFileManagerResponseFoldersItem, ListFoldersFileManagerResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.file_manager.list_folders()
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_folders(
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            created_by=created_by,
            before_created_at=before_created_at,
            since_created_at=since_created_at,
            request_options=request_options,
        )

    async def create_folder(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateFolderFileManagerResponse:
        """
        Create a new folder in the File Manager.

        Parameters
        ----------
        name : str
            The name of the folder.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateFolderFileManagerResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.file_manager.create_folder(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_folder(name=name, request_options=request_options)
        return _response.data

    async def get_folder(
        self,
        folder_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetFolderFileManagerResponse:
        """
        Get information about a specific folder in the File Manager.

        Parameters
        ----------
        folder_id : str
            The unique id for the File Manager folder.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFolderFileManagerResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.file_manager.get_folder(
                folder_id="folder_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_folder(
            folder_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def delete_folder(self, folder_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific folder in the File Manager.

        Parameters
        ----------
        folder_id : str
            The unique id for the File Manager folder.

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
            await client.file_manager.delete_folder(
                folder_id="folder_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_folder(folder_id, request_options=request_options)
        return _response.data

    async def update_folder(
        self, folder_id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UpdateFolderFileManagerResponse:
        """
        Update a specific File Manager folder.

        Parameters
        ----------
        folder_id : str
            The unique id for the File Manager folder.

        name : str
            The name of the folder.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateFolderFileManagerResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.file_manager.update_folder(
                folder_id="folder_id",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_folder(folder_id, name=name, request_options=request_options)
        return _response.data

    async def list_folder_files(
        self,
        folder_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        type: typing.Optional[str] = None,
        created_by: typing.Optional[str] = None,
        before_created_at: typing.Optional[str] = None,
        since_created_at: typing.Optional[str] = None,
        sort_field: typing.Optional[ListFolderFilesFileManagerRequestSortField] = None,
        sort_dir: typing.Optional[ListFolderFilesFileManagerRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[GalleryFile, ListFolderFilesFileManagerResponse]:
        """
        Get a list of available images and files stored in this folder.

        Parameters
        ----------
        folder_id : str
            The unique id for the File Manager folder.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        count : typing.Optional[int]
            The number of records to return. Default value is 10. Maximum value is 1000

        offset : typing.Optional[int]
            Used for [pagination](https://mailchimp.com/developer/marketing/docs/methods-parameters/#pagination), this is the number of records from a collection to skip. Default value is 0.

        type : typing.Optional[str]
            The file type for the File Manager file.

        created_by : typing.Optional[str]
            The Mailchimp account user who created the File Manager file.

        before_created_at : typing.Optional[str]
            Restrict the response to files created before the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        since_created_at : typing.Optional[str]
            Restrict the response to files created after the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        sort_field : typing.Optional[ListFolderFilesFileManagerRequestSortField]
            Returns files sorted by the specified field.

        sort_dir : typing.Optional[ListFolderFilesFileManagerRequestSortDir]
            Determines the order direction for sorted results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[GalleryFile, ListFolderFilesFileManagerResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.file_manager.list_folder_files(
                folder_id="folder_id",
            )
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_folder_files(
            folder_id,
            fields=fields,
            exclude_fields=exclude_fields,
            count=count,
            offset=offset,
            type=type,
            created_by=created_by,
            before_created_at=before_created_at,
            since_created_at=since_created_at,
            sort_field=sort_field,
            sort_dir=sort_dir,
            request_options=request_options,
        )
