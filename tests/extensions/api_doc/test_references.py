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

from ansys.stk.extensions.api_doc._references import assign_ids, compute_links

PREFIX = "ansys.stk.core.stkobjects."


def make_class(name, children=(), properties=(), methods=()):
    return {
        "name": PREFIX + name,
        "type": "class",
        "description": None,
        "parents": [],
        "children": [PREFIX + child for child in children],
        "provides": [],
        "members": {"properties": list(properties), "methods": list(methods)},
    }


def make_enumeration(name):
    return {"name": PREFIX + name, "type": "enumeration", "description": None, "members": {"values": []}}


def make_property(name, type_, mode="rw"):
    return {"name": name, "mode": mode, "type": type_, "description": None}


def make_method(name, argument_types=(), returns=None):
    arguments = [{"name": f"arg{i}", "type": type_, "description": None} for i, type_ in enumerate(argument_types)]
    return {"name": name, "arguments": arguments, "returns": returns, "description": None}


def test_interface_lists_every_concrete_descendant():
    entries = [
        make_class("IVehicle", children=["IMovable", "Ship"]),
        make_class("IMovable", children=["Car", "Bike"]),
        make_class("Ship"),
        make_class("Car"),
        make_class("Bike"),
    ]
    links = compute_links(entries)
    assert links[PREFIX + "IVehicle"]["implemented_by"] == [PREFIX + "Bike", PREFIX + "Car", PREFIX + "Ship"]
    assert links[PREFIX + "IMovable"]["implemented_by"] == [PREFIX + "Bike", PREFIX + "Car"]
    assert "derived_classes" not in links[PREFIX + "IVehicle"]


def test_class_lists_its_direct_children():
    entries = [
        make_class("Vehicle", children=["Ship", "Car"]),
        make_class("Ship", children=["Ferry"]),
        make_class("Car"),
        make_class("Ferry"),
    ]
    links = compute_links(entries)
    assert links[PREFIX + "Vehicle"]["derived_classes"] == [PREFIX + "Car", PREFIX + "Ship"]
    assert links[PREFIX + "Ship"] == {"derived_classes": [PREFIX + "Ferry"]}
    assert PREFIX + "Car" not in links


def test_children_that_are_not_in_the_file_are_ignored():
    links = compute_links([make_class("Vehicle", children=["Missing"])])
    assert links == {}


def test_property_returns_and_writable_property_accepts():
    properties = [make_property("color", PREFIX + "Color"), make_property("shade", PREFIX + "Color", "r")]
    entries = [make_class("Owner", properties=properties), make_enumeration("Color")]
    links = compute_links(entries)
    assert links[PREFIX + "Color"] == {
        "returned_by": [PREFIX + "Owner.color", PREFIX + "Owner.shade"],
        "accepted_by": [PREFIX + "Owner.color"],
    }


def test_method_returns_and_accepts():
    entries = [
        make_class("Owner", methods=[make_method("paint", [PREFIX + "Color"], PREFIX + "Brush")]),
        make_enumeration("Color"),
        make_class("Brush"),
    ]
    links = compute_links(entries)
    assert links[PREFIX + "Color"] == {"accepted_by": [PREFIX + "Owner.paint"]}
    assert links[PREFIX + "Brush"] == {"returned_by": [PREFIX + "Owner.paint"]}


def test_annotation_with_several_types():
    entries = [
        make_class("Owner", properties=[make_property("pair", f"list[{PREFIX}Color] | {PREFIX}Brush | None")]),
        make_enumeration("Color"),
        make_class("Brush"),
    ]
    links = compute_links(entries)
    assert links[PREFIX + "Color"]["returned_by"] == [PREFIX + "Owner.pair"]
    assert links[PREFIX + "Brush"]["returned_by"] == [PREFIX + "Owner.pair"]


def test_leaf_name_resolves_only_when_unique():
    other = "ansys.stk.core.other."
    entries = [
        make_class("Owner", properties=[make_property("color", "Color"), make_property("brush", "Brush")]),
        make_enumeration("Color"),
        {**make_enumeration("Color"), "name": other + "Color"},
        make_class("Brush"),
    ]
    links = compute_links(entries)
    assert PREFIX + "Color" not in links
    assert links[PREFIX + "Brush"]["returned_by"] == [PREFIX + "Owner.brush"]


def test_unknown_types_and_no_returns_are_ignored():
    entries = [make_class("Owner", properties=[make_property("size", "int")], methods=[make_method("reset")])]
    assert compute_links(entries) == {}


def test_clashing_names_get_the_entry_type_as_a_suffix():
    entries = [make_class("Mode"), make_enumeration("Mode"), make_class("Other")]
    assert assign_ids(entries) == [PREFIX + "Mode:class", PREFIX + "Mode:enumeration", PREFIX + "Other"]


def test_links_use_the_suffixed_ids():
    entries = [
        make_class("IMode", children=["Mode"]),
        make_class("Mode", properties=[make_property("current", PREFIX + "Mode")]),
        make_enumeration("Mode"),
    ]
    links = compute_links(entries)
    assert links[PREFIX + "IMode"] == {"implemented_by": [PREFIX + "Mode:class"]}
    expected = {"returned_by": [PREFIX + "Mode:class.current"], "accepted_by": [PREFIX + "Mode:class.current"]}
    assert links[PREFIX + "Mode:class"] == expected
    assert links[PREFIX + "Mode:enumeration"] == expected
