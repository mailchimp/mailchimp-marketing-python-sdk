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
from ..types.template_instance import TemplateInstance
from .raw_client import AsyncRawTemplatesClient, RawTemplatesClient
from .types.list_default_content_templates_response import ListDefaultContentTemplatesResponse
from .types.list_templates_request_content_type import ListTemplatesRequestContentType
from .types.list_templates_request_sort_dir import ListTemplatesRequestSortDir
from .types.list_templates_request_sort_field import ListTemplatesRequestSortField
from .types.list_templates_response import ListTemplatesResponse

# this is used as the default value for optional parameters
OMIT = typing.cast(typing.Any, ...)


class TemplatesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTemplatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTemplatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTemplatesClient
        """
        return self._raw_client

    def list(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        created_by: typing.Optional[str] = None,
        since_date_created: typing.Optional[str] = None,
        before_date_created: typing.Optional[str] = None,
        type: typing.Optional[str] = None,
        category: typing.Optional[str] = None,
        folder_id: typing.Optional[str] = None,
        sort_field: typing.Optional[ListTemplatesRequestSortField] = None,
        content_type: typing.Optional[ListTemplatesRequestContentType] = None,
        sort_dir: typing.Optional[ListTemplatesRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[TemplateInstance, ListTemplatesResponse]:
        """
        Get a list of an account's available templates.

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
            The Mailchimp account user who created the template.

        since_date_created : typing.Optional[str]
            Restrict the response to templates created after the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        before_date_created : typing.Optional[str]
            Restrict the response to templates created before the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        type : typing.Optional[str]
            Limit results based on template type.

        category : typing.Optional[str]
            Limit results based on category.

        folder_id : typing.Optional[str]
            The unique folder id.

        sort_field : typing.Optional[ListTemplatesRequestSortField]
            Returns user templates sorted by the specified field.

        content_type : typing.Optional[ListTemplatesRequestContentType]
            Limit results based on how the template's content is put together. Only templates of type `user` can be filtered by `content_type`. If you want to retrieve saved templates created with the legacy email editor, then filter `content_type` to `template`. If you'd rather pull your saved templates for the new editor, filter to `multichannel`. For code your own templates, filter to `html`.

        sort_dir : typing.Optional[ListTemplatesRequestSortDir]
            Determines the order direction for sorted results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[TemplateInstance, ListTemplatesResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.templates.list()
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
            created_by=created_by,
            since_date_created=since_date_created,
            before_date_created=before_date_created,
            type=type,
            category=category,
            folder_id=folder_id,
            sort_field=sort_field,
            content_type=content_type,
            sort_dir=sort_dir,
            request_options=request_options,
        )

    def create(
        self,
        *,
        html: str,
        name: str,
        folder_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TemplateInstance:
        """
        Create a new template for the account. Only Classic templates are supported.

        Parameters
        ----------
        html : str
            The raw HTML for the template. We  support the Mailchimp [Template Language](https://mailchimp.com/help/getting-started-with-mailchimps-template-language/) in any HTML code passed via the API.

        name : str
            The name of the template.

        folder_id : typing.Optional[str]
            The id of the folder the template is currently in.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateInstance


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.templates.create(
            html="html",
            name="Freddie's Jokes",
        )
        """
        _response = self._raw_client.create(html=html, name=name, folder_id=folder_id, request_options=request_options)
        return _response.data

    def get(
        self,
        template_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TemplateInstance:
        """
        Get information about a specific template.

        Parameters
        ----------
        template_id : str
            The unique id for the template.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateInstance


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.templates.get(
            template_id="template_id",
        )
        """
        _response = self._raw_client.get(
            template_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def delete(self, template_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific template.

        Parameters
        ----------
        template_id : str
            The unique id for the template.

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
        client.templates.delete(
            template_id="template_id",
        )
        """
        _response = self._raw_client.delete(template_id, request_options=request_options)
        return _response.data

    def update(
        self,
        template_id: str,
        *,
        folder_id: typing.Optional[str] = OMIT,
        html: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TemplateInstance:
        """
        Update the name, HTML, or `folder_id` of an existing template.

        Parameters
        ----------
        template_id : str
            The unique id for the template.

        folder_id : typing.Optional[str]
            The id of the folder the template is currently in.

        html : typing.Optional[str]
            The raw HTML for the template. We  support the Mailchimp [Template Language](https://mailchimp.com/help/getting-started-with-mailchimps-template-language/) in any HTML code passed via the API.

        name : typing.Optional[str]
            The name of the template.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateInstance


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.templates.update(
            template_id="template_id",
        )
        """
        _response = self._raw_client.update(
            template_id, folder_id=folder_id, html=html, name=name, request_options=request_options
        )
        return _response.data

    def list_default_content(
        self,
        template_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListDefaultContentTemplatesResponse:
        """
        Get the sections that you can edit in a template, including each section's default content.

        Parameters
        ----------
        template_id : str
            The unique id for the template.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListDefaultContentTemplatesResponse


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.templates.list_default_content(
            template_id="template_id",
        )
        """
        _response = self._raw_client.list_default_content(
            template_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data


class AsyncTemplatesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTemplatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTemplatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTemplatesClient
        """
        return self._raw_client

    async def list(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        created_by: typing.Optional[str] = None,
        since_date_created: typing.Optional[str] = None,
        before_date_created: typing.Optional[str] = None,
        type: typing.Optional[str] = None,
        category: typing.Optional[str] = None,
        folder_id: typing.Optional[str] = None,
        sort_field: typing.Optional[ListTemplatesRequestSortField] = None,
        content_type: typing.Optional[ListTemplatesRequestContentType] = None,
        sort_dir: typing.Optional[ListTemplatesRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[TemplateInstance, ListTemplatesResponse]:
        """
        Get a list of an account's available templates.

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
            The Mailchimp account user who created the template.

        since_date_created : typing.Optional[str]
            Restrict the response to templates created after the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        before_date_created : typing.Optional[str]
            Restrict the response to templates created before the set date. Uses ISO 8601 time format: 2015-10-21T15:41:36+00:00.

        type : typing.Optional[str]
            Limit results based on template type.

        category : typing.Optional[str]
            Limit results based on category.

        folder_id : typing.Optional[str]
            The unique folder id.

        sort_field : typing.Optional[ListTemplatesRequestSortField]
            Returns user templates sorted by the specified field.

        content_type : typing.Optional[ListTemplatesRequestContentType]
            Limit results based on how the template's content is put together. Only templates of type `user` can be filtered by `content_type`. If you want to retrieve saved templates created with the legacy email editor, then filter `content_type` to `template`. If you'd rather pull your saved templates for the new editor, filter to `multichannel`. For code your own templates, filter to `html`.

        sort_dir : typing.Optional[ListTemplatesRequestSortDir]
            Determines the order direction for sorted results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[TemplateInstance, ListTemplatesResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.templates.list()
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
            created_by=created_by,
            since_date_created=since_date_created,
            before_date_created=before_date_created,
            type=type,
            category=category,
            folder_id=folder_id,
            sort_field=sort_field,
            content_type=content_type,
            sort_dir=sort_dir,
            request_options=request_options,
        )

    async def create(
        self,
        *,
        html: str,
        name: str,
        folder_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TemplateInstance:
        """
        Create a new template for the account. Only Classic templates are supported.

        Parameters
        ----------
        html : str
            The raw HTML for the template. We  support the Mailchimp [Template Language](https://mailchimp.com/help/getting-started-with-mailchimps-template-language/) in any HTML code passed via the API.

        name : str
            The name of the template.

        folder_id : typing.Optional[str]
            The id of the folder the template is currently in.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateInstance


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.templates.create(
                html="html",
                name="Freddie's Jokes",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create(
            html=html, name=name, folder_id=folder_id, request_options=request_options
        )
        return _response.data

    async def get(
        self,
        template_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TemplateInstance:
        """
        Get information about a specific template.

        Parameters
        ----------
        template_id : str
            The unique id for the template.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateInstance


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.templates.get(
                template_id="template_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get(
            template_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def delete(self, template_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific template.

        Parameters
        ----------
        template_id : str
            The unique id for the template.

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
            await client.templates.delete(
                template_id="template_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete(template_id, request_options=request_options)
        return _response.data

    async def update(
        self,
        template_id: str,
        *,
        folder_id: typing.Optional[str] = OMIT,
        html: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TemplateInstance:
        """
        Update the name, HTML, or `folder_id` of an existing template.

        Parameters
        ----------
        template_id : str
            The unique id for the template.

        folder_id : typing.Optional[str]
            The id of the folder the template is currently in.

        html : typing.Optional[str]
            The raw HTML for the template. We  support the Mailchimp [Template Language](https://mailchimp.com/help/getting-started-with-mailchimps-template-language/) in any HTML code passed via the API.

        name : typing.Optional[str]
            The name of the template.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateInstance


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.templates.update(
                template_id="template_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update(
            template_id, folder_id=folder_id, html=html, name=name, request_options=request_options
        )
        return _response.data

    async def list_default_content(
        self,
        template_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListDefaultContentTemplatesResponse:
        """
        Get the sections that you can edit in a template, including each section's default content.

        Parameters
        ----------
        template_id : str
            The unique id for the template.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListDefaultContentTemplatesResponse


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.templates.list_default_content(
                template_id="template_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_default_content(
            template_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data
