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
    from .list_default_content_templates_response import ListDefaultContentTemplatesResponse
    from .list_default_content_templates_response_links_item import ListDefaultContentTemplatesResponseLinksItem
    from .list_default_content_templates_response_links_item_method import (
        ListDefaultContentTemplatesResponseLinksItemMethod,
    )
    from .list_templates_request_content_type import ListTemplatesRequestContentType
    from .list_templates_request_sort_dir import ListTemplatesRequestSortDir
    from .list_templates_request_sort_field import ListTemplatesRequestSortField
    from .list_templates_response import ListTemplatesResponse
    from .list_templates_response_links_item import ListTemplatesResponseLinksItem
    from .list_templates_response_links_item_method import ListTemplatesResponseLinksItemMethod
_dynamic_imports: typing.Dict[str, str] = {
    "ListDefaultContentTemplatesResponse": ".list_default_content_templates_response",
    "ListDefaultContentTemplatesResponseLinksItem": ".list_default_content_templates_response_links_item",
    "ListDefaultContentTemplatesResponseLinksItemMethod": ".list_default_content_templates_response_links_item_method",
    "ListTemplatesRequestContentType": ".list_templates_request_content_type",
    "ListTemplatesRequestSortDir": ".list_templates_request_sort_dir",
    "ListTemplatesRequestSortField": ".list_templates_request_sort_field",
    "ListTemplatesResponse": ".list_templates_response",
    "ListTemplatesResponseLinksItem": ".list_templates_response_links_item",
    "ListTemplatesResponseLinksItemMethod": ".list_templates_response_links_item_method",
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
    "ListDefaultContentTemplatesResponse",
    "ListDefaultContentTemplatesResponseLinksItem",
    "ListDefaultContentTemplatesResponseLinksItemMethod",
    "ListTemplatesRequestContentType",
    "ListTemplatesRequestSortDir",
    "ListTemplatesRequestSortField",
    "ListTemplatesResponse",
    "ListTemplatesResponseLinksItem",
    "ListTemplatesResponseLinksItemMethod",
]
