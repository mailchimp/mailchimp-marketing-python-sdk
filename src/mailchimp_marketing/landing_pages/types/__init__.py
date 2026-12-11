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
    from .create_landing_pages_request_tracking import CreateLandingPagesRequestTracking
    from .create_landing_pages_request_type import CreateLandingPagesRequestType
    from .list_content_landing_pages_response import ListContentLandingPagesResponse
    from .list_content_landing_pages_response_links_item import ListContentLandingPagesResponseLinksItem
    from .list_content_landing_pages_response_links_item_method import ListContentLandingPagesResponseLinksItemMethod
    from .list_landing_pages_request_sort_dir import ListLandingPagesRequestSortDir
    from .list_landing_pages_request_sort_field import ListLandingPagesRequestSortField
    from .list_landing_pages_response import ListLandingPagesResponse
    from .list_landing_pages_response_links_item import ListLandingPagesResponseLinksItem
    from .list_landing_pages_response_links_item_method import ListLandingPagesResponseLinksItemMethod
    from .update_landing_pages_request_tracking import UpdateLandingPagesRequestTracking
_dynamic_imports: typing.Dict[str, str] = {
    "CreateLandingPagesRequestTracking": ".create_landing_pages_request_tracking",
    "CreateLandingPagesRequestType": ".create_landing_pages_request_type",
    "ListContentLandingPagesResponse": ".list_content_landing_pages_response",
    "ListContentLandingPagesResponseLinksItem": ".list_content_landing_pages_response_links_item",
    "ListContentLandingPagesResponseLinksItemMethod": ".list_content_landing_pages_response_links_item_method",
    "ListLandingPagesRequestSortDir": ".list_landing_pages_request_sort_dir",
    "ListLandingPagesRequestSortField": ".list_landing_pages_request_sort_field",
    "ListLandingPagesResponse": ".list_landing_pages_response",
    "ListLandingPagesResponseLinksItem": ".list_landing_pages_response_links_item",
    "ListLandingPagesResponseLinksItemMethod": ".list_landing_pages_response_links_item_method",
    "UpdateLandingPagesRequestTracking": ".update_landing_pages_request_tracking",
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
    "CreateLandingPagesRequestTracking",
    "CreateLandingPagesRequestType",
    "ListContentLandingPagesResponse",
    "ListContentLandingPagesResponseLinksItem",
    "ListContentLandingPagesResponseLinksItemMethod",
    "ListLandingPagesRequestSortDir",
    "ListLandingPagesRequestSortField",
    "ListLandingPagesResponse",
    "ListLandingPagesResponseLinksItem",
    "ListLandingPagesResponseLinksItemMethod",
    "UpdateLandingPagesRequestTracking",
]
