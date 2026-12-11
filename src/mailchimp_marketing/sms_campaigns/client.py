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
from ..types.sms_campaign import SmsCampaign
from ..types.sms_campaign_content import SmsCampaignContent
from .raw_client import AsyncRawSmsCampaignsClient, RawSmsCampaignsClient
from .types.list_sms_campaigns_response import ListSmsCampaignsResponse
from .types.upsert_content_sms_campaigns_request_media_item import UpsertContentSmsCampaignsRequestMediaItem

# this is used as the default value for optional parameters
OMIT = typing.cast(typing.Any, ...)


class SmsCampaignsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSmsCampaignsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSmsCampaignsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSmsCampaignsClient
        """
        return self._raw_client

    def list(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[SmsCampaign, ListSmsCampaignsResponse]:
        """
        Get all SMS campaigns in an account.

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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[SmsCampaign, ListSmsCampaignsResponse]


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        response = client.sms_campaigns.list()
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list(
            fields=fields, exclude_fields=exclude_fields, count=count, offset=offset, request_options=request_options
        )

    def create(
        self,
        *,
        name: str,
        list_id: int,
        folder_id: typing.Optional[str] = OMIT,
        segments: typing.Optional[typing.Sequence[int]] = OMIT,
        excluded_segments: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SmsCampaign:
        """
        Create a new SMS campaign.

        Parameters
        ----------
        name : str
            The name of the campaign.

        list_id : int
            The numeric ID of the list to send the campaign to.

        folder_id : typing.Optional[str]
            The ID of the folder to place this campaign in.

        segments : typing.Optional[typing.Sequence[int]]
            The segment IDs to target for this campaign.

        excluded_segments : typing.Optional[typing.Sequence[int]]
            The segment IDs to exclude from this campaign.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SmsCampaign


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.sms_campaigns.create(
            name="name",
            list_id=1,
        )
        """
        _response = self._raw_client.create(
            name=name,
            list_id=list_id,
            folder_id=folder_id,
            segments=segments,
            excluded_segments=excluded_segments,
            request_options=request_options,
        )
        return _response.data

    def get(
        self,
        sms_campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SmsCampaign:
        """
        Get the details for a single SMS campaign.

        Parameters
        ----------
        sms_campaign_id : str
            The unique id for the SMS campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SmsCampaign


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.sms_campaigns.get(
            sms_campaign_id="sms_campaign_id",
        )
        """
        _response = self._raw_client.get(
            sms_campaign_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def delete(self, sms_campaign_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Remove a campaign from your Mailchimp account.

        Parameters
        ----------
        sms_campaign_id : str
            The unique id for the SMS campaign.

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
        client.sms_campaigns.delete(
            sms_campaign_id="sms_campaign_id",
        )
        """
        _response = self._raw_client.delete(sms_campaign_id, request_options=request_options)
        return _response.data

    def update(
        self,
        sms_campaign_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        folder_id: typing.Optional[str] = OMIT,
        segments: typing.Optional[typing.Sequence[int]] = OMIT,
        excluded_segments: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SmsCampaign:
        """
        Update an SMS campaign.

        Parameters
        ----------
        sms_campaign_id : str
            The unique id for the SMS campaign.

        name : typing.Optional[str]
            The name of the campaign.

        folder_id : typing.Optional[str]
            The ID of the folder to place this campaign in.

        segments : typing.Optional[typing.Sequence[int]]
            The segment IDs to target for this campaign.

        excluded_segments : typing.Optional[typing.Sequence[int]]
            The segment IDs to exclude from this campaign.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SmsCampaign


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.sms_campaigns.update(
            sms_campaign_id="sms_campaign_id",
        )
        """
        _response = self._raw_client.update(
            sms_campaign_id,
            name=name,
            folder_id=folder_id,
            segments=segments,
            excluded_segments=excluded_segments,
            request_options=request_options,
        )
        return _response.data

    def create_action_cancel_send(
        self, sms_campaign_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Cancel a scheduled or sending SMS campaign.

        Parameters
        ----------
        sms_campaign_id : str
            The unique id for the SMS campaign.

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
        client.sms_campaigns.create_action_cancel_send(
            sms_campaign_id="sms_campaign_id",
        )
        """
        _response = self._raw_client.create_action_cancel_send(sms_campaign_id, request_options=request_options)
        return _response.data

    def create_action_schedule(
        self,
        sms_campaign_id: str,
        *,
        schedule_time: dt.datetime,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Schedule an SMS campaign for delivery.

        Parameters
        ----------
        sms_campaign_id : str
            The unique id for the SMS campaign.

        schedule_time : dt.datetime
            The UTC date and time to schedule the campaign.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import datetime

        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.sms_campaigns.create_action_schedule(
            sms_campaign_id="sms_campaign_id",
            schedule_time=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.create_action_schedule(
            sms_campaign_id, schedule_time=schedule_time, request_options=request_options
        )
        return _response.data

    def create_action_send(
        self, sms_campaign_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Send an SMS campaign.

        Parameters
        ----------
        sms_campaign_id : str
            The unique id for the SMS campaign.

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
        client.sms_campaigns.create_action_send(
            sms_campaign_id="sms_campaign_id",
        )
        """
        _response = self._raw_client.create_action_send(sms_campaign_id, request_options=request_options)
        return _response.data

    def get_content(
        self,
        sms_campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SmsCampaignContent:
        """
        Get the content for an SMS campaign.

        Parameters
        ----------
        sms_campaign_id : str
            The unique id for the SMS campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SmsCampaignContent


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.sms_campaigns.get_content(
            sms_campaign_id="sms_campaign_id",
        )
        """
        _response = self._raw_client.get_content(
            sms_campaign_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    def upsert_content(
        self,
        sms_campaign_id: str,
        *,
        message_body: str,
        media: typing.Optional[typing.Sequence[UpsertContentSmsCampaignsRequestMediaItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SmsCampaignContent:
        """
        Set the content for an SMS campaign.

        Parameters
        ----------
        sms_campaign_id : str
            The unique id for the SMS campaign.

        message_body : str
            The SMS message body.

        media : typing.Optional[typing.Sequence[UpsertContentSmsCampaignsRequestMediaItem]]
            Attached images or files. Limited to one item. Omitting this field or sending an empty array removes any existing media; to keep the current media while updating other fields, re-send the media array.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SmsCampaignContent


        Examples
        --------
        from mailchimp_marketing import MailchimpClient

        client = MailchimpClient(
            token="YOUR_TOKEN",
        )
        client.sms_campaigns.upsert_content(
            sms_campaign_id="sms_campaign_id",
            message_body="message_body",
        )
        """
        _response = self._raw_client.upsert_content(
            sms_campaign_id, message_body=message_body, media=media, request_options=request_options
        )
        return _response.data


class AsyncSmsCampaignsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSmsCampaignsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSmsCampaignsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSmsCampaignsClient
        """
        return self._raw_client

    async def list(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        count: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[SmsCampaign, ListSmsCampaignsResponse]:
        """
        Get all SMS campaigns in an account.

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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[SmsCampaign, ListSmsCampaignsResponse]


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = await client.sms_campaigns.list()
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list(
            fields=fields, exclude_fields=exclude_fields, count=count, offset=offset, request_options=request_options
        )

    async def create(
        self,
        *,
        name: str,
        list_id: int,
        folder_id: typing.Optional[str] = OMIT,
        segments: typing.Optional[typing.Sequence[int]] = OMIT,
        excluded_segments: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SmsCampaign:
        """
        Create a new SMS campaign.

        Parameters
        ----------
        name : str
            The name of the campaign.

        list_id : int
            The numeric ID of the list to send the campaign to.

        folder_id : typing.Optional[str]
            The ID of the folder to place this campaign in.

        segments : typing.Optional[typing.Sequence[int]]
            The segment IDs to target for this campaign.

        excluded_segments : typing.Optional[typing.Sequence[int]]
            The segment IDs to exclude from this campaign.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SmsCampaign


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sms_campaigns.create(
                name="name",
                list_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create(
            name=name,
            list_id=list_id,
            folder_id=folder_id,
            segments=segments,
            excluded_segments=excluded_segments,
            request_options=request_options,
        )
        return _response.data

    async def get(
        self,
        sms_campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SmsCampaign:
        """
        Get the details for a single SMS campaign.

        Parameters
        ----------
        sms_campaign_id : str
            The unique id for the SMS campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SmsCampaign


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sms_campaigns.get(
                sms_campaign_id="sms_campaign_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get(
            sms_campaign_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def delete(self, sms_campaign_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Remove a campaign from your Mailchimp account.

        Parameters
        ----------
        sms_campaign_id : str
            The unique id for the SMS campaign.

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
            await client.sms_campaigns.delete(
                sms_campaign_id="sms_campaign_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete(sms_campaign_id, request_options=request_options)
        return _response.data

    async def update(
        self,
        sms_campaign_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        folder_id: typing.Optional[str] = OMIT,
        segments: typing.Optional[typing.Sequence[int]] = OMIT,
        excluded_segments: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SmsCampaign:
        """
        Update an SMS campaign.

        Parameters
        ----------
        sms_campaign_id : str
            The unique id for the SMS campaign.

        name : typing.Optional[str]
            The name of the campaign.

        folder_id : typing.Optional[str]
            The ID of the folder to place this campaign in.

        segments : typing.Optional[typing.Sequence[int]]
            The segment IDs to target for this campaign.

        excluded_segments : typing.Optional[typing.Sequence[int]]
            The segment IDs to exclude from this campaign.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SmsCampaign


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sms_campaigns.update(
                sms_campaign_id="sms_campaign_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update(
            sms_campaign_id,
            name=name,
            folder_id=folder_id,
            segments=segments,
            excluded_segments=excluded_segments,
            request_options=request_options,
        )
        return _response.data

    async def create_action_cancel_send(
        self, sms_campaign_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Cancel a scheduled or sending SMS campaign.

        Parameters
        ----------
        sms_campaign_id : str
            The unique id for the SMS campaign.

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
            await client.sms_campaigns.create_action_cancel_send(
                sms_campaign_id="sms_campaign_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_action_cancel_send(sms_campaign_id, request_options=request_options)
        return _response.data

    async def create_action_schedule(
        self,
        sms_campaign_id: str,
        *,
        schedule_time: dt.datetime,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Schedule an SMS campaign for delivery.

        Parameters
        ----------
        sms_campaign_id : str
            The unique id for the SMS campaign.

        schedule_time : dt.datetime
            The UTC date and time to schedule the campaign.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio
        import datetime

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sms_campaigns.create_action_schedule(
                sms_campaign_id="sms_campaign_id",
                schedule_time=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_action_schedule(
            sms_campaign_id, schedule_time=schedule_time, request_options=request_options
        )
        return _response.data

    async def create_action_send(
        self, sms_campaign_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Send an SMS campaign.

        Parameters
        ----------
        sms_campaign_id : str
            The unique id for the SMS campaign.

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
            await client.sms_campaigns.create_action_send(
                sms_campaign_id="sms_campaign_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_action_send(sms_campaign_id, request_options=request_options)
        return _response.data

    async def get_content(
        self,
        sms_campaign_id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        exclude_fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SmsCampaignContent:
        """
        Get the content for an SMS campaign.

        Parameters
        ----------
        sms_campaign_id : str
            The unique id for the SMS campaign.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to return. Reference parameters of sub-objects with dot notation.

        exclude_fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma-separated list of fields to exclude. Reference parameters of sub-objects with dot notation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SmsCampaignContent


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sms_campaigns.get_content(
                sms_campaign_id="sms_campaign_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_content(
            sms_campaign_id, fields=fields, exclude_fields=exclude_fields, request_options=request_options
        )
        return _response.data

    async def upsert_content(
        self,
        sms_campaign_id: str,
        *,
        message_body: str,
        media: typing.Optional[typing.Sequence[UpsertContentSmsCampaignsRequestMediaItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SmsCampaignContent:
        """
        Set the content for an SMS campaign.

        Parameters
        ----------
        sms_campaign_id : str
            The unique id for the SMS campaign.

        message_body : str
            The SMS message body.

        media : typing.Optional[typing.Sequence[UpsertContentSmsCampaignsRequestMediaItem]]
            Attached images or files. Limited to one item. Omitting this field or sending an empty array removes any existing media; to keep the current media while updating other fields, re-send the media array.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SmsCampaignContent


        Examples
        --------
        import asyncio

        from mailchimp_marketing import AsyncMailchimpClient

        client = AsyncMailchimpClient(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sms_campaigns.upsert_content(
                sms_campaign_id="sms_campaign_id",
                message_body="message_body",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upsert_content(
            sms_campaign_id, message_body=message_body, media=media, request_options=request_options
        )
        return _response.data
