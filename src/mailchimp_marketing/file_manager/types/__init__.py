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
    from .create_folder_file_manager_response import CreateFolderFileManagerResponse
    from .create_folder_file_manager_response_links_item import CreateFolderFileManagerResponseLinksItem
    from .create_folder_file_manager_response_links_item_method import CreateFolderFileManagerResponseLinksItemMethod
    from .get_folder_file_manager_response import GetFolderFileManagerResponse
    from .get_folder_file_manager_response_links_item import GetFolderFileManagerResponseLinksItem
    from .get_folder_file_manager_response_links_item_method import GetFolderFileManagerResponseLinksItemMethod
    from .list_file_manager_response_item import ListFileManagerResponseItem
    from .list_file_manager_response_item_method import ListFileManagerResponseItemMethod
    from .list_files_file_manager_request_sort_dir import ListFilesFileManagerRequestSortDir
    from .list_files_file_manager_request_sort_field import ListFilesFileManagerRequestSortField
    from .list_files_file_manager_response import ListFilesFileManagerResponse
    from .list_files_file_manager_response_links_item import ListFilesFileManagerResponseLinksItem
    from .list_files_file_manager_response_links_item_method import ListFilesFileManagerResponseLinksItemMethod
    from .list_folder_files_file_manager_request_sort_dir import ListFolderFilesFileManagerRequestSortDir
    from .list_folder_files_file_manager_request_sort_field import ListFolderFilesFileManagerRequestSortField
    from .list_folder_files_file_manager_response import ListFolderFilesFileManagerResponse
    from .list_folder_files_file_manager_response_links_item import ListFolderFilesFileManagerResponseLinksItem
    from .list_folder_files_file_manager_response_links_item_method import (
        ListFolderFilesFileManagerResponseLinksItemMethod,
    )
    from .list_folders_file_manager_response import ListFoldersFileManagerResponse
    from .list_folders_file_manager_response_folders_item import ListFoldersFileManagerResponseFoldersItem
    from .list_folders_file_manager_response_folders_item_links_item import (
        ListFoldersFileManagerResponseFoldersItemLinksItem,
    )
    from .list_folders_file_manager_response_folders_item_links_item_method import (
        ListFoldersFileManagerResponseFoldersItemLinksItemMethod,
    )
    from .list_folders_file_manager_response_links_item import ListFoldersFileManagerResponseLinksItem
    from .list_folders_file_manager_response_links_item_method import ListFoldersFileManagerResponseLinksItemMethod
    from .update_folder_file_manager_response import UpdateFolderFileManagerResponse
    from .update_folder_file_manager_response_links_item import UpdateFolderFileManagerResponseLinksItem
    from .update_folder_file_manager_response_links_item_method import UpdateFolderFileManagerResponseLinksItemMethod
_dynamic_imports: typing.Dict[str, str] = {
    "CreateFolderFileManagerResponse": ".create_folder_file_manager_response",
    "CreateFolderFileManagerResponseLinksItem": ".create_folder_file_manager_response_links_item",
    "CreateFolderFileManagerResponseLinksItemMethod": ".create_folder_file_manager_response_links_item_method",
    "GetFolderFileManagerResponse": ".get_folder_file_manager_response",
    "GetFolderFileManagerResponseLinksItem": ".get_folder_file_manager_response_links_item",
    "GetFolderFileManagerResponseLinksItemMethod": ".get_folder_file_manager_response_links_item_method",
    "ListFileManagerResponseItem": ".list_file_manager_response_item",
    "ListFileManagerResponseItemMethod": ".list_file_manager_response_item_method",
    "ListFilesFileManagerRequestSortDir": ".list_files_file_manager_request_sort_dir",
    "ListFilesFileManagerRequestSortField": ".list_files_file_manager_request_sort_field",
    "ListFilesFileManagerResponse": ".list_files_file_manager_response",
    "ListFilesFileManagerResponseLinksItem": ".list_files_file_manager_response_links_item",
    "ListFilesFileManagerResponseLinksItemMethod": ".list_files_file_manager_response_links_item_method",
    "ListFolderFilesFileManagerRequestSortDir": ".list_folder_files_file_manager_request_sort_dir",
    "ListFolderFilesFileManagerRequestSortField": ".list_folder_files_file_manager_request_sort_field",
    "ListFolderFilesFileManagerResponse": ".list_folder_files_file_manager_response",
    "ListFolderFilesFileManagerResponseLinksItem": ".list_folder_files_file_manager_response_links_item",
    "ListFolderFilesFileManagerResponseLinksItemMethod": ".list_folder_files_file_manager_response_links_item_method",
    "ListFoldersFileManagerResponse": ".list_folders_file_manager_response",
    "ListFoldersFileManagerResponseFoldersItem": ".list_folders_file_manager_response_folders_item",
    "ListFoldersFileManagerResponseFoldersItemLinksItem": ".list_folders_file_manager_response_folders_item_links_item",
    "ListFoldersFileManagerResponseFoldersItemLinksItemMethod": ".list_folders_file_manager_response_folders_item_links_item_method",
    "ListFoldersFileManagerResponseLinksItem": ".list_folders_file_manager_response_links_item",
    "ListFoldersFileManagerResponseLinksItemMethod": ".list_folders_file_manager_response_links_item_method",
    "UpdateFolderFileManagerResponse": ".update_folder_file_manager_response",
    "UpdateFolderFileManagerResponseLinksItem": ".update_folder_file_manager_response_links_item",
    "UpdateFolderFileManagerResponseLinksItemMethod": ".update_folder_file_manager_response_links_item_method",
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
    "CreateFolderFileManagerResponse",
    "CreateFolderFileManagerResponseLinksItem",
    "CreateFolderFileManagerResponseLinksItemMethod",
    "GetFolderFileManagerResponse",
    "GetFolderFileManagerResponseLinksItem",
    "GetFolderFileManagerResponseLinksItemMethod",
    "ListFileManagerResponseItem",
    "ListFileManagerResponseItemMethod",
    "ListFilesFileManagerRequestSortDir",
    "ListFilesFileManagerRequestSortField",
    "ListFilesFileManagerResponse",
    "ListFilesFileManagerResponseLinksItem",
    "ListFilesFileManagerResponseLinksItemMethod",
    "ListFolderFilesFileManagerRequestSortDir",
    "ListFolderFilesFileManagerRequestSortField",
    "ListFolderFilesFileManagerResponse",
    "ListFolderFilesFileManagerResponseLinksItem",
    "ListFolderFilesFileManagerResponseLinksItemMethod",
    "ListFoldersFileManagerResponse",
    "ListFoldersFileManagerResponseFoldersItem",
    "ListFoldersFileManagerResponseFoldersItemLinksItem",
    "ListFoldersFileManagerResponseFoldersItemLinksItemMethod",
    "ListFoldersFileManagerResponseLinksItem",
    "ListFoldersFileManagerResponseLinksItemMethod",
    "UpdateFolderFileManagerResponse",
    "UpdateFolderFileManagerResponseLinksItem",
    "UpdateFolderFileManagerResponseLinksItemMethod",
]
