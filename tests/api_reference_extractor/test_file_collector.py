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

from scripts.api_reference_extractor.file_collector import collect_python_files


def _library(root):
    (root / "pkg").mkdir()
    (root / "pkg" / "a.py").write_text("class A:\n    pass\n", encoding="utf-8")
    (root / "pkg" / "b.py").write_text("class B:\n    pass\n", encoding="utf-8")
    (root / "pkg" / "notes.txt").write_text("not python", encoding="utf-8")
    (root / "skip").mkdir()
    (root / "skip" / "hidden.py").write_text("class Hidden:\n    pass\n", encoding="utf-8")
    (root / "nested").mkdir()
    (root / "nested" / "sample.py").write_text("class Sample:\n    pass\n", encoding="utf-8")
    return root


def test_scan_returns_python_files_sorted_and_ignores_other_files(tmp_path):
    root = _library(tmp_path)

    found = collect_python_files(root)

    assert found == sorted(
        [
            root / "nested" / "sample.py",
            root / "pkg" / "a.py",
            root / "pkg" / "b.py",
            root / "skip" / "hidden.py",
        ]
    )


def test_scan_excludes_a_directory_and_a_recursive_glob(tmp_path):
    root = _library(tmp_path)

    found = collect_python_files(root, ["skip", "**/sample.py"])

    assert found == [root / "pkg" / "a.py", root / "pkg" / "b.py"]


def test_scan_sorts_by_case_sensitive_relative_path_on_every_platform(tmp_path):
    for name in ("alpha.py", "Zeta.py", "pkg_extra.py", "pkg/a.py"):
        path = tmp_path / name
        path.parent.mkdir(exist_ok=True)
        path.write_text("", encoding="utf-8")

    found = [path.relative_to(tmp_path).as_posix() for path in collect_python_files(tmp_path)]

    assert found == ["Zeta.py", "alpha.py", "pkg/a.py", "pkg_extra.py"]


def test_scan_without_patterns_keeps_every_python_file(tmp_path):
    root = _library(tmp_path)

    assert collect_python_files(root, []) == collect_python_files(root, None)
