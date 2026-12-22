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

from scripts.api_reference_extractor.models import ClassMembers, EnumMembers
from scripts.api_reference_extractor.parser import parse_source

_SOURCE = '''
class Shape:
    """A geometric shape."""

    @property
    def name(self) -> str:
        """The shape name."""
        return "shape"

    @name.setter
    def name(self, value: str) -> None:
        self._name = value

    def area(self, scale: float = 1.0) -> float:
        """Compute the area.

        Parameters
        ----------
        scale : float
            Scale factor.
        """
        return 0.0

    def _hidden(self) -> None:
        pass

    class Nested:
        pass


class Circle(Shape):
    @classmethod
    def unit(cls) -> "Circle":
        return cls()


class Color(enum.Enum):
    """Named colors."""

    RED = 1
    """The color red."""
    BLUE = 2
    _ORDER = 0


class _Internal:
    def visible(self) -> None:
        pass
'''


def test_parse_source_collects_public_classes_methods_properties_and_enums():
    types = {item.name: item for item in parse_source(_SOURCE, module_prefix="pkg.shapes")}

    assert set(types) == {"pkg.shapes.Shape", "pkg.shapes.Circle", "pkg.shapes.Color"}

    shape = types["pkg.shapes.Shape"]
    assert shape.type == "class"
    assert shape.description == "A geometric shape."
    assert isinstance(shape.members, ClassMembers)
    assert [(prop.name, prop.mode, prop.type, prop.description) for prop in shape.members.properties] == [
        ("name", "rw", "str", "The shape name.")
    ]
    area = shape.members.methods[0]
    assert area.name == "area"
    assert area.returns == "float"
    assert [(arg.name, arg.type, arg.description) for arg in area.arguments] == [("scale", "float", "Scale factor.")]
    assert [method.name for method in shape.members.methods] == ["area"]

    circle = types["pkg.shapes.Circle"]
    assert circle.parents == ["Shape"]
    unit = circle.members.methods[0]
    assert unit.name == "unit"
    assert unit.arguments == []
    assert unit.returns == '"Circle"'

    color = types["pkg.shapes.Color"]
    assert color.type == "enumeration"
    assert color.description == "Named colors."
    assert isinstance(color.members, EnumMembers)
    assert [(value.name, value.description) for value in color.members.values] == [
        ("RED", "The color red."),
        ("BLUE", None),
    ]


def test_parse_source_without_prefix_keeps_bare_names():
    names = [item.name for item in parse_source("class Widget:\n    pass\n")]

    assert names == ["Widget"]


_SIGNATURES_SOURCE = '''
class Widget:
    def __init__(self, size: int) -> None:
        self._size = size

    @property
    def size(self) -> int:
        return self._size

    @size.deleter
    def size(self) -> None:
        del self._size

    @functools.cached_property
    def area(self) -> int:
        """The cached area."""
        return 1

    @cached_property
    def perimeter(self) -> int:
        return 4

    def draw(self, x, /, *args: int, key: str = "k", **kwargs) -> None:
        """Draw the widget.

        Parameters
        ----------
        *args : int
            Extra positions.
        **kwargs
            Extra options.
        """

    def move(self, *, dx: int = 0) -> None:
        pass
'''


def test_parse_source_keeps_variadic_parameters_and_drops_separators():
    widget = parse_source(_SIGNATURES_SOURCE)[0]
    methods = {method.name: method for method in widget.members.methods}

    assert [(arg.name, arg.type, arg.description) for arg in methods["draw"].arguments] == [
        ("x", None, None),
        ("*args", "int", "Extra positions."),
        ("key", "str", None),
        ("**kwargs", None, "Extra options."),
    ]
    assert [arg.name for arg in methods["move"].arguments] == ["dx"]


def test_parse_source_folds_deleters_and_cached_properties_into_properties():
    widget = parse_source(_SIGNATURES_SOURCE)[0]

    assert [(prop.name, prop.mode, prop.type, prop.description) for prop in widget.members.properties] == [
        ("size", "r", "int", None),
        ("area", "r", "int", "The cached area."),
        ("perimeter", "r", "int", None),
    ]
    assert [method.name for method in widget.members.methods] == ["draw", "move"]


def test_parse_source_raises_on_syntax_error():
    with pytest.raises(SyntaxError):
        parse_source("class Broken(:\n    pass\n")
