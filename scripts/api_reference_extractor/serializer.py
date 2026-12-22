# Copyright (C) 2022 - 2026 Synopsys, Inc. and ANSYS, Inc. All rights reserved.
# SPDX-License-Identifier: MIT
#
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

"""Convert extracted API models to JSON."""

from __future__ import annotations

import json
from typing import Any

from .models import (
    ClassMembers,
    EnumMembers,
    TypeInfo,
)


def serialize(types: list[TypeInfo]) -> str:
    """Convert ``TypeInfo`` models to a pretty-printed JSON string (UTF-8 text, indent 2)."""
    data = [_serialize_type(type_info) for type_info in types]
    return json.dumps(data, indent=2)


def _serialize_type(type_info: TypeInfo) -> dict[str, Any]:
    entry: dict[str, Any] = {
        "name": type_info.name,
        "type": type_info.type,
    }
    if type_info.type != "enumeration":
        entry["parents"] = list(type_info.parents)
        entry["children"] = list(type_info.children)
        entry["provides"] = list(type_info.provides)
    entry["members"] = _serialize_members(type_info.members)
    entry["description"] = type_info.description
    return entry


def _serialize_members(members: ClassMembers | EnumMembers) -> dict[str, Any]:
    if isinstance(members, ClassMembers):
        return {
            "properties": [
                {
                    "name": prop.name,
                    "mode": prop.mode,
                    "type": prop.type,
                    "description": prop.description,
                }
                for prop in members.properties
            ],
            "methods": [
                {
                    "name": method.name,
                    "arguments": [
                        {
                            "name": argument.name,
                            "type": argument.type,
                            "description": argument.description,
                        }
                        for argument in method.arguments
                    ],
                    "returns": method.returns,
                    "description": method.description,
                }
                for method in members.methods
            ],
        }
    return {"values": [{"name": value.name, "description": value.description} for value in members.values]}
