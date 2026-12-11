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
    from .list_search_members_response import ListSearchMembersResponse
    from .list_search_members_response_exact_matches import ListSearchMembersResponseExactMatches
    from .list_search_members_response_full_search import ListSearchMembersResponseFullSearch
    from .list_search_members_response_links_item import ListSearchMembersResponseLinksItem
    from .list_search_members_response_links_item_method import ListSearchMembersResponseLinksItemMethod
_dynamic_imports: typing.Dict[str, str] = {
    "ListSearchMembersResponse": ".list_search_members_response",
    "ListSearchMembersResponseExactMatches": ".list_search_members_response_exact_matches",
    "ListSearchMembersResponseFullSearch": ".list_search_members_response_full_search",
    "ListSearchMembersResponseLinksItem": ".list_search_members_response_links_item",
    "ListSearchMembersResponseLinksItemMethod": ".list_search_members_response_links_item_method",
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
    "ListSearchMembersResponse",
    "ListSearchMembersResponseExactMatches",
    "ListSearchMembersResponseFullSearch",
    "ListSearchMembersResponseLinksItem",
    "ListSearchMembersResponseLinksItemMethod",
]
