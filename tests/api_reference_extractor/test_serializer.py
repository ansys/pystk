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

import json

from scripts.api_reference_extractor.models import (
    ArgumentInfo,
    ClassMembers,
    EnumMembers,
    EnumValueInfo,
    MethodInfo,
    PropertyInfo,
    TypeInfo,
)
from scripts.api_reference_extractor.serializer import serialize


def test_serialize_emits_pretty_json_and_omits_hierarchy_for_enumerations():
    types = [
        TypeInfo(
            name="pkg.Widget",
            type="class",
            parents=["pkg.Base"],
            members=ClassMembers(
                properties=[PropertyInfo(name="label", mode="r", type="str", description="Label.")],
                methods=[
                    MethodInfo(
                        name="rename",
                        arguments=[ArgumentInfo(name="label", type="str", description="New label.")],
                        returns="None",
                        description="Rename it.",
                    )
                ],
            ),
            description="A widget.",
            children=["pkg.Button"],
            provides=["pkg.Icon"],
        ),
        TypeInfo(
            name="pkg.Color",
            type="enumeration",
            parents=["enum.Enum"],
            members=EnumMembers(values=[EnumValueInfo(name="RED", description="Red.")]),
            description="Colors.",
        ),
    ]

    document = json.loads(serialize(types))

    assert serialize(types).startswith("[\n  {")
    assert document[0]["parents"] == ["pkg.Base"]
    assert document[0]["children"] == ["pkg.Button"]
    assert document[0]["provides"] == ["pkg.Icon"]
    assert document[0]["members"]["properties"][0]["mode"] == "r"
    assert document[0]["members"]["methods"][0]["arguments"][0]["description"] == "New label."
    assert "parents" not in document[1]
    assert "children" not in document[1]
    assert "provides" not in document[1]
    assert document[1]["members"]["values"] == [{"name": "RED", "description": "Red."}]
