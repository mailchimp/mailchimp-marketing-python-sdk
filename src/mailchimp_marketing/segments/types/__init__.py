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
    from .create_segment_response import CreateSegmentResponse
    from .create_segment_snapshot_response import CreateSegmentSnapshotResponse
    from .create_segment_snapshot_response_status import CreateSegmentSnapshotResponseStatus
    from .get_segment_count_response import GetSegmentCountResponse
    from .get_segment_list_request_sort_dir import GetSegmentListRequestSortDir
    from .get_segment_list_request_sort_field import GetSegmentListRequestSortField
    from .get_segment_list_response import GetSegmentListResponse
    from .get_segment_list_response_links_item import GetSegmentListResponseLinksItem
    from .get_segment_list_response_links_item_method import GetSegmentListResponseLinksItemMethod
    from .get_segment_list_response_segments_item import GetSegmentListResponseSegmentsItem
    from .get_segment_response import GetSegmentResponse
    from .get_segment_snapshot_contact_id_list_response import GetSegmentSnapshotContactIdListResponse
    from .get_segment_snapshot_contact_id_list_response_links_item import (
        GetSegmentSnapshotContactIdListResponseLinksItem,
    )
    from .get_segment_snapshot_contact_id_list_response_links_item_method import (
        GetSegmentSnapshotContactIdListResponseLinksItemMethod,
    )
    from .get_segment_snapshot_contact_id_list_response_members_item import (
        GetSegmentSnapshotContactIdListResponseMembersItem,
    )
    from .get_segment_snapshot_response import GetSegmentSnapshotResponse
    from .get_segment_snapshot_response_status import GetSegmentSnapshotResponseStatus
    from .update_segment_response import UpdateSegmentResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CreateSegmentResponse": ".create_segment_response",
    "CreateSegmentSnapshotResponse": ".create_segment_snapshot_response",
    "CreateSegmentSnapshotResponseStatus": ".create_segment_snapshot_response_status",
    "GetSegmentCountResponse": ".get_segment_count_response",
    "GetSegmentListRequestSortDir": ".get_segment_list_request_sort_dir",
    "GetSegmentListRequestSortField": ".get_segment_list_request_sort_field",
    "GetSegmentListResponse": ".get_segment_list_response",
    "GetSegmentListResponseLinksItem": ".get_segment_list_response_links_item",
    "GetSegmentListResponseLinksItemMethod": ".get_segment_list_response_links_item_method",
    "GetSegmentListResponseSegmentsItem": ".get_segment_list_response_segments_item",
    "GetSegmentResponse": ".get_segment_response",
    "GetSegmentSnapshotContactIdListResponse": ".get_segment_snapshot_contact_id_list_response",
    "GetSegmentSnapshotContactIdListResponseLinksItem": ".get_segment_snapshot_contact_id_list_response_links_item",
    "GetSegmentSnapshotContactIdListResponseLinksItemMethod": ".get_segment_snapshot_contact_id_list_response_links_item_method",
    "GetSegmentSnapshotContactIdListResponseMembersItem": ".get_segment_snapshot_contact_id_list_response_members_item",
    "GetSegmentSnapshotResponse": ".get_segment_snapshot_response",
    "GetSegmentSnapshotResponseStatus": ".get_segment_snapshot_response_status",
    "UpdateSegmentResponse": ".update_segment_response",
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
    "CreateSegmentResponse",
    "CreateSegmentSnapshotResponse",
    "CreateSegmentSnapshotResponseStatus",
    "GetSegmentCountResponse",
    "GetSegmentListRequestSortDir",
    "GetSegmentListRequestSortField",
    "GetSegmentListResponse",
    "GetSegmentListResponseLinksItem",
    "GetSegmentListResponseLinksItemMethod",
    "GetSegmentListResponseSegmentsItem",
    "GetSegmentResponse",
    "GetSegmentSnapshotContactIdListResponse",
    "GetSegmentSnapshotContactIdListResponseLinksItem",
    "GetSegmentSnapshotContactIdListResponseLinksItemMethod",
    "GetSegmentSnapshotContactIdListResponseMembersItem",
    "GetSegmentSnapshotResponse",
    "GetSegmentSnapshotResponseStatus",
    "UpdateSegmentResponse",
]
