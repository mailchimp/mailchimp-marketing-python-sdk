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
    from .create_action_verify_verified_domains_response import CreateActionVerifyVerifiedDomainsResponse
    from .create_action_verify_verified_domains_response_status import CreateActionVerifyVerifiedDomainsResponseStatus
    from .create_verified_domains_response import CreateVerifiedDomainsResponse
    from .create_verified_domains_response_status import CreateVerifiedDomainsResponseStatus
    from .get_verified_domains_response import GetVerifiedDomainsResponse
    from .get_verified_domains_response_status import GetVerifiedDomainsResponseStatus
    from .list_verified_domains_response import ListVerifiedDomainsResponse
    from .list_verified_domains_response_domains_item import ListVerifiedDomainsResponseDomainsItem
    from .list_verified_domains_response_domains_item_status import ListVerifiedDomainsResponseDomainsItemStatus
_dynamic_imports: typing.Dict[str, str] = {
    "CreateActionVerifyVerifiedDomainsResponse": ".create_action_verify_verified_domains_response",
    "CreateActionVerifyVerifiedDomainsResponseStatus": ".create_action_verify_verified_domains_response_status",
    "CreateVerifiedDomainsResponse": ".create_verified_domains_response",
    "CreateVerifiedDomainsResponseStatus": ".create_verified_domains_response_status",
    "GetVerifiedDomainsResponse": ".get_verified_domains_response",
    "GetVerifiedDomainsResponseStatus": ".get_verified_domains_response_status",
    "ListVerifiedDomainsResponse": ".list_verified_domains_response",
    "ListVerifiedDomainsResponseDomainsItem": ".list_verified_domains_response_domains_item",
    "ListVerifiedDomainsResponseDomainsItemStatus": ".list_verified_domains_response_domains_item_status",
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
    "CreateActionVerifyVerifiedDomainsResponse",
    "CreateActionVerifyVerifiedDomainsResponseStatus",
    "CreateVerifiedDomainsResponse",
    "CreateVerifiedDomainsResponseStatus",
    "GetVerifiedDomainsResponse",
    "GetVerifiedDomainsResponseStatus",
    "ListVerifiedDomainsResponse",
    "ListVerifiedDomainsResponseDomainsItem",
    "ListVerifiedDomainsResponseDomainsItemStatus",
]
