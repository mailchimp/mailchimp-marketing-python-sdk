# Integration tests for mailchimp-marketing-sdk.
#
# These tests install the built wheel (see ../run.sh) and make real requests to
# https://api.mailchimp.com. They run in order because later steps use IDs from
# earlier ones, and they clean up the member and contact they create.

import hashlib
import os
import time
import typing

import pytest
from mailchimp_marketing import MailchimpClient
from mailchimp_marketing.audiences import (
    CreateAudienceContactRequestEmailChannel,
    CreateAudienceContactRequestEmailChannelMarketingConsent,
)
from mailchimp_marketing.lists import CreateListsRequestCampaignDefaults, CreateListsRequestContact

token = os.environ.get("MAILCHIMP_MARKETING_INTEGRATION_TEST_TOKEN")
base_email = os.environ.get("MAILCHIMP_MARKETING_INTEGRATION_TEST_EMAIL")

if not token or not base_email:
    raise RuntimeError(
        "MAILCHIMP_MARKETING_INTEGRATION_TEST_TOKEN and MAILCHIMP_MARKETING_INTEGRATION_TEST_EMAIL must be set"
    )

# Tag each run's addresses so parallel or repeated runs never collide.
if os.environ.get("GITHUB_RUN_ID"):
    run_id = f"{os.environ['GITHUB_RUN_ID']}-{os.environ.get('GITHUB_RUN_ATTEMPT', '1')}"
else:
    run_id = str(int(time.time() * 1000))


def tagged_email(tag: str) -> str:
    local, domain = base_email.split("@")
    return f"{local}+python-{tag}-{run_id}@{domain}".lower()


def subscriber_hash(email: str) -> str:
    return hashlib.md5(email.lower().encode("utf-8")).hexdigest()


client = MailchimpClient(token=token)

member_email = tagged_email("member")
contact_email = tagged_email("contact")


class State:
    # An audience's ID is the same as its list's ID.
    list_id: typing.Optional[str] = None
    contact_id: typing.Optional[str] = None
    member_created = False
    member_deleted = False
    contact_forgotten = False


state = State()


@pytest.fixture(scope="module", autouse=True)
def run_and_clean_up() -> typing.Iterator[None]:
    print(f"Member: {member_email}")
    print(f"Contact: {contact_email}")

    yield

    # If a step fails partway through, still remove what this run created.
    if state.contact_id and not state.contact_forgotten:
        try:
            client.audiences.post_audiences_contacts_actions_forget(state.list_id, state.contact_id)
        except Exception as error:
            print(f"Cleanup: forgetting the contact failed: {error}")
    if state.member_created and not state.member_deleted:
        try:
            client.lists.create_member_action_delete_permanent(state.list_id, subscriber_hash(member_email))
        except Exception as error:
            print(f"Cleanup: deleting the member failed: {error}")


def ping() -> None:
    response = client.ping.list()
    assert response.health_status, "ping returned no health_status"


def get_or_create_list() -> None:
    page = client.lists.list(count=1)
    first = page.items[0] if page.items else None

    if first is not None and first.id:
        state.list_id = first.id
        return

    local, domain = base_email.split("@")
    created = client.lists.create(
        name="SDK integration tests",
        contact=CreateListsRequestContact(
            company="Mailchimp",
            address1="405 N Angier Ave NE",
            city="Atlanta",
            state="GA",
            zip="30308",
            country="US",
        ),
        permission_reminder="You are receiving this because this address is used for SDK integration tests.",
        campaign_defaults=CreateListsRequestCampaignDefaults(
            from_name="Mailchimp SDK integration tests",
            from_email=f"{local}@{domain}",
            subject="SDK integration tests",
            language="en",
        ),
        email_type_option=False,
    )
    assert created.id, "creating a list returned no id"
    state.list_id = created.id


def get_list() -> None:
    subscriber_list = client.lists.get(state.list_id)
    assert subscriber_list.id == state.list_id


def create_member() -> None:
    member = client.lists.create_member(
        state.list_id,
        email_address=member_email,
        status="subscribed",
    )
    state.member_created = True
    assert (member.email_address or "").lower() == member_email
    assert member.status == "subscribed"


def create_contact() -> None:
    contact = client.audiences.create_audience_contact(
        state.list_id,
        email_channel=CreateAudienceContactRequestEmailChannel(
            email=contact_email,
            marketing_consent=CreateAudienceContactRequestEmailChannelMarketingConsent(status="confirmed"),
        ),
    )
    assert contact.id, "creating a contact returned no id"
    state.contact_id = contact.id


def get_contact() -> None:
    contact = client.audiences.get_audience_contact(state.list_id, state.contact_id)
    assert contact.id == state.contact_id
    assert contact.source is not None and contact.source.name == "API - Generic"


def patch_contact() -> None:
    contact = client.audiences.patch_audience_contact(
        state.list_id,
        state.contact_id,
        merge_fields={"FNAME": "Freddie"},
    )
    assert (contact.merge_fields or {}).get("FNAME") == "Freddie"


def forget_contact() -> None:
    client.audiences.post_audiences_contacts_actions_forget(state.list_id, state.contact_id)
    state.contact_forgotten = True


def delete_member() -> None:
    client.lists.create_member_action_delete_permanent(state.list_id, subscriber_hash(member_email))
    state.member_deleted = True


def list_batches() -> None:
    page = client.batches.list(count=1)
    assert isinstance(page.items, list)


def list_stores() -> None:
    page = client.ecommerce.list_stores(count=1)
    assert isinstance(page.items, list)


# Parametrized cases run in this order, under the same names as the other SDKs' tests.
STEPS: typing.List[typing.Tuple[str, typing.Callable[[], None]]] = [
    ("GET /3.0/ping", ping),
    ("GET /3.0/lists, creating a list if there are none", get_or_create_list),
    ("GET /3.0/lists/{list_id}", get_list),
    ("POST /3.0/lists/{list_id}/members", create_member),
    ("POST /3.0/audiences/{audience_id}/contacts", create_contact),
    ("GET /3.0/audiences/{audience_id}/contacts/{contact_id} has source API - Generic", get_contact),
    ("PATCH /3.0/audiences/{audience_id}/contacts/{contact_id} sets FNAME", patch_contact),
    ("POST /3.0/audiences/{audience_id}/contacts/{contact_id}/actions/forget", forget_contact),
    ("POST /3.0/lists/{list_id}/members/{subscriber_hash}/actions/delete-permanent", delete_member),
    ("GET /3.0/batches", list_batches),
    ("GET /3.0/ecommerce/stores", list_stores),
]


@pytest.mark.parametrize("step", [step for _, step in STEPS], ids=[name for name, _ in STEPS])
def test_mailchimp_marketing_api(step: typing.Callable[[], None]) -> None:
    step()
