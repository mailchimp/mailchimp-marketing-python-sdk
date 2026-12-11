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
    from .create_account_exports_request_include_stages_item import CreateAccountExportsRequestIncludeStagesItem
    from .create_account_exports_response import CreateAccountExportsResponse
    from .create_account_exports_response_links_item import CreateAccountExportsResponseLinksItem
    from .create_account_exports_response_links_item_method import CreateAccountExportsResponseLinksItemMethod
    from .get_account_exports_response import GetAccountExportsResponse
    from .get_account_exports_response_links_item import GetAccountExportsResponseLinksItem
    from .get_account_exports_response_links_item_method import GetAccountExportsResponseLinksItemMethod
    from .list_account_exports_response import ListAccountExportsResponse
    from .list_account_exports_response_exports_item import ListAccountExportsResponseExportsItem
    from .list_account_exports_response_exports_item_links_item import ListAccountExportsResponseExportsItemLinksItem
    from .list_account_exports_response_exports_item_links_item_method import (
        ListAccountExportsResponseExportsItemLinksItemMethod,
    )
    from .list_account_exports_response_links_item import ListAccountExportsResponseLinksItem
    from .list_account_exports_response_links_item_method import ListAccountExportsResponseLinksItemMethod
_dynamic_imports: typing.Dict[str, str] = {
    "CreateAccountExportsRequestIncludeStagesItem": ".create_account_exports_request_include_stages_item",
    "CreateAccountExportsResponse": ".create_account_exports_response",
    "CreateAccountExportsResponseLinksItem": ".create_account_exports_response_links_item",
    "CreateAccountExportsResponseLinksItemMethod": ".create_account_exports_response_links_item_method",
    "GetAccountExportsResponse": ".get_account_exports_response",
    "GetAccountExportsResponseLinksItem": ".get_account_exports_response_links_item",
    "GetAccountExportsResponseLinksItemMethod": ".get_account_exports_response_links_item_method",
    "ListAccountExportsResponse": ".list_account_exports_response",
    "ListAccountExportsResponseExportsItem": ".list_account_exports_response_exports_item",
    "ListAccountExportsResponseExportsItemLinksItem": ".list_account_exports_response_exports_item_links_item",
    "ListAccountExportsResponseExportsItemLinksItemMethod": ".list_account_exports_response_exports_item_links_item_method",
    "ListAccountExportsResponseLinksItem": ".list_account_exports_response_links_item",
    "ListAccountExportsResponseLinksItemMethod": ".list_account_exports_response_links_item_method",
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
    "CreateAccountExportsRequestIncludeStagesItem",
    "CreateAccountExportsResponse",
    "CreateAccountExportsResponseLinksItem",
    "CreateAccountExportsResponseLinksItemMethod",
    "GetAccountExportsResponse",
    "GetAccountExportsResponseLinksItem",
    "GetAccountExportsResponseLinksItemMethod",
    "ListAccountExportsResponse",
    "ListAccountExportsResponseExportsItem",
    "ListAccountExportsResponseExportsItemLinksItem",
    "ListAccountExportsResponseExportsItemLinksItemMethod",
    "ListAccountExportsResponseLinksItem",
    "ListAccountExportsResponseLinksItemMethod",
]
