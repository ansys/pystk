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

from pathlib import Path
import re

from scripts.api_reference_extractor.extractor import compute_module_prefix, extract_api

_SHAPES = '''
class Shape(object):
    """A geometric shape."""

    def outline(self) -> "Shape":
        return self


class Circle(Shape):
    def draw(self) -> Shape:
        return self
'''

_COLORS = '''
class Color(enum.Enum):
    RED = 1
'''


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _library(root):
    _write(root / "pkg" / "__init__.py", '"""Package."""\n')
    _write(root / "pkg" / "shapes.py", _SHAPES)
    _write(root / "pkg" / "colors.py", _COLORS)
    _write(root / "pkg" / "broken.py", "class (\n")
    _write(root / "skip" / "ignored.py", "class Ignored:\n    pass\n")
    return root


def test_compute_module_prefix_drops_init_and_keeps_the_module_stem(tmp_path):
    root = tmp_path
    module = root / "pkg" / "shapes.py"
    package = root / "pkg" / "__init__.py"
    top = root / "__init__.py"
    for path in (module, package, top):
        _write(path, "")

    assert compute_module_prefix(module, root) == "pkg.shapes"
    assert compute_module_prefix(package, root) == "pkg"
    assert compute_module_prefix(top, root) == ""


def test_extract_api_resolves_references_children_and_provides(tmp_path, capsys):
    types = {item.name: item for item in extract_api(_library(tmp_path), ["skip"])}

    assert "skip.ignored.Ignored" not in types
    assert "pkg.broken" not in ".".join(types)
    assert "syntax error" in capsys.readouterr().err

    shape = types["pkg.shapes.Shape"]
    circle = types["pkg.shapes.Circle"]
    assert shape.parents == []
    assert shape.children == ["pkg.shapes.Circle"]
    assert shape.provides == ["pkg.shapes.Shape"]
    assert circle.parents == ["pkg.shapes.Shape"]
    assert circle.members.methods[0].returns == "pkg.shapes.Shape"
    assert types["pkg.colors.Color"].type == "enumeration"


def test_extract_api_filter_removes_types_and_clears_references_to_them(tmp_path, capsys):
    types = {
        item.name: item
        for item in extract_api(
            _library(tmp_path),
            filter_patterns=[re.compile(r"pkg\.shapes\.Circle")],
        )
    }
    capsys.readouterr()

    assert "pkg.shapes.Circle" not in types
    assert types["pkg.shapes.Shape"].children == []


def test_extract_api_can_skip_internal_and_tools_packages(tmp_path):
    root = tmp_path
    _write(root / "pkg" / "public.py", "class Widget:\n    pass\n")
    _write(root / "pkg" / "internal" / "hidden.py", "class Hidden:\n    pass\n")
    _write(root / "pkg" / "tools" / "helper.py", "class Helper:\n    pass\n")

    names = [
        item.name
        for item in extract_api(root, ["pkg/internal", "pkg/tools"])
    ]

    assert names == ["pkg.public.Widget"]


def test_extract_api_collects_provides_from_property_annotations(tmp_path):
    root = tmp_path
    _write(
        root / "pkg" / "ui.py",
        "class Icon:\n"
        "    pass\n"
        "class Widget:\n"
        "    @property\n"
        "    def icon(self) -> Icon:\n"
        "        return Icon()\n"
        "    @property\n"
        "    def nickname(self):\n"
        "        return 'widget'\n",
    )

    types = {item.name: item for item in extract_api(root)}
    widget = types["pkg.ui.Widget"]
    properties = {prop.name: prop for prop in widget.members.properties}

    assert properties["icon"].type == "pkg.ui.Icon"
    assert properties["nickname"].type is None
    assert widget.provides == ["pkg.ui.Icon"]


def test_extract_api_keeps_types_when_a_filter_matches_nothing(tmp_path, capsys):
    types = extract_api(_library(tmp_path), filter_patterns=[re.compile(r"missing\.Type")])
    capsys.readouterr()

    assert {item.name for item in types} >= {"pkg.shapes.Shape", "pkg.shapes.Circle", "pkg.colors.Color"}


def test_extract_api_clears_annotations_that_name_a_filtered_type(tmp_path, capsys):
    root = tmp_path
    _write(
        root / "pkg" / "widgets.py",
        "class Gadget:\n"
        "    pass\n"
        "class Widget:\n"
        "    def child(self) -> Gadget:\n"
        "        return Gadget()\n"
        "    def unlabeled(self):\n"
        "        return None\n",
    )

    types = {
        item.name: item
        for item in extract_api(root, filter_patterns=[re.compile(r"pkg\.widgets\.Gadget")])
    }
    capsys.readouterr()
    methods = {method.name: method for method in types["pkg.widgets.Widget"].members.methods}

    assert "pkg.widgets.Gadget" not in types
    assert methods["child"].returns is None
    assert methods["unlabeled"].returns is None
    assert types["pkg.widgets.Widget"].provides == []


def test_extract_api_warns_when_a_file_cannot_be_read(tmp_path, monkeypatch, capsys):
    root = tmp_path
    _write(root / "pkg" / "ok.py", "class Ok:\n    pass\n")
    _write(root / "pkg" / "bad.py", "class Bad:\n    pass\n")
    real_read = Path.read_text

    def _read(self, *args, **kwargs):
        if self.name == "bad.py":
            raise OSError("denied")
        return real_read(self, *args, **kwargs)

    monkeypatch.setattr(Path, "read_text", _read)

    types = extract_api(root)
    warning = capsys.readouterr().err

    assert "cannot read file" in warning
    assert "bad.py" in warning
    assert [item.name for item in types] == ["pkg.ok.Ok"]


def test_extract_api_reports_progress_for_more_than_one_file(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr("scripts.api_reference_extractor.extractor._PROGRESS_THRESHOLD_SECONDS", 0)
    root = tmp_path
    _write(root / "a.py", "class A:\n    pass\n")
    _write(root / "b.py", "class B:\n    pass\n")

    names = [item.name for item in extract_api(root)]
    progress = capsys.readouterr().err

    assert names == ["a.A", "b.B"]
    assert "Processing 1/2..." in progress
    assert "Processing 2/2..." in progress
