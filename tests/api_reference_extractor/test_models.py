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

import pytest

from scripts.api_reference_extractor.models import (
    ArgumentInfo,
    ClassMembers,
    EnumMembers,
    EnumValueInfo,
    MethodInfo,
    PropertyInfo,
    TypeInfo,
)


def test_argument_name_must_not_be_empty():
    with pytest.raises(ValueError, match="ArgumentInfo.name"):
        ArgumentInfo(name="", type=None)


def test_method_name_must_be_public():
    with pytest.raises(ValueError, match="MethodInfo.name"):
        MethodInfo(name="_hidden", arguments=[], returns=None)


def test_property_name_must_be_public_and_mode_must_be_known():
    with pytest.raises(ValueError, match="PropertyInfo.name"):
        PropertyInfo(name="_hidden", mode="r", type=None)
    with pytest.raises(ValueError, match="PropertyInfo.mode"):
        PropertyInfo(name="visible", mode="w", type=None)


def test_enum_value_name_must_be_public_and_non_empty():
    with pytest.raises(ValueError, match="must not be empty"):
        EnumValueInfo(name="")
    with pytest.raises(ValueError, match="EnumValueInfo.name"):
        EnumValueInfo(name="_HIDDEN")


def test_enum_members_reject_private_values():
    class _Named:
        name = "_HIDDEN"

    with pytest.raises(ValueError, match="EnumMembers value"):
        EnumMembers(values=[_Named()])


def test_type_info_requires_members_matching_its_kind():
    with pytest.raises(ValueError, match="must not be empty"):
        TypeInfo(name="", type="class", parents=[], members=ClassMembers(properties=[], methods=[]))
    with pytest.raises(ValueError, match="requires ClassMembers"):
        TypeInfo(name="Widget", type="class", parents=[], members=EnumMembers(values=[]))
    with pytest.raises(ValueError, match="requires EnumMembers"):
        TypeInfo(
            name="Color",
            type="enumeration",
            parents=[],
            members=ClassMembers(properties=[], methods=[]),
        )
