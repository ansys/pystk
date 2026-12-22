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

import pytest

from scripts.api_reference_extractor.cli import main


def _library(root):
    package = root / "pkg"
    package.mkdir(parents=True)
    (package / "__init__.py").write_text('"""Package."""\n', encoding="utf-8")
    (package / "shapes.py").write_text(
        "class Shape:\n"
        "    def area(self, scale: float) -> float:\n"
        "        return 0.0\n"
        "class Circle(Shape):\n"
        "    pass\n",
        encoding="utf-8",
    )
    return root


def test_cli_rejects_a_missing_path_a_file_and_a_bad_filter(tmp_path, capsys):
    missing = tmp_path / "missing"
    with pytest.raises(SystemExit) as missing_exit:
        main([str(missing)])
    assert missing_exit.value.code == 1
    assert "does not exist" in capsys.readouterr().err

    source = tmp_path / "module.py"
    source.write_text("class Widget:\n    pass\n", encoding="utf-8")
    with pytest.raises(SystemExit) as file_exit:
        main([str(source)])
    assert file_exit.value.code == 1
    assert "not a directory" in capsys.readouterr().err

    with pytest.raises(SystemExit) as empty_filter:
        main(["--filter", "", str(tmp_path)])
    assert empty_filter.value.code == 1
    assert "must not be empty" in capsys.readouterr().err

    with pytest.raises(SystemExit) as bad_filter:
        main(["--filter", "[", str(tmp_path)])
    assert bad_filter.value.code == 1
    assert "invalid --filter regex" in capsys.readouterr().err


def test_cli_writes_api_json(tmp_path, capsys):
    library = _library(tmp_path / "library")
    output = tmp_path / "api.json"

    main([str(library), "-o", str(output), "-e", "skip"])
    capsys.readouterr()

    document = json.loads(output.read_text(encoding="utf-8"))
    assert [item["name"] for item in document] == ["pkg.shapes.Shape", "pkg.shapes.Circle"]


def test_cli_creates_a_missing_output_directory(tmp_path, capsys):
    library = _library(tmp_path / "library")
    output = tmp_path / "assets" / "api_reference" / "api_reference.json"

    main([str(library), "-o", str(output)])
    capsys.readouterr()

    assert output.is_file()


def test_cli_writes_lf_line_endings_on_every_platform(tmp_path, capsys):
    library = _library(tmp_path / "library")
    output = tmp_path / "api.json"

    main([str(library), "-o", str(output)])
    capsys.readouterr()

    content = output.read_bytes()
    assert b"\n" in content
    assert b"\r" not in content


def test_cli_summary_reports_no_types(tmp_path, capsys):
    library = tmp_path / "empty"
    library.mkdir()

    main([str(library), "--summary"])

    assert capsys.readouterr().out == "No types found.\n"


def test_cli_summary_lists_properties_and_enum_values(tmp_path, capsys):
    library = tmp_path / "library" / "pkg"
    library.mkdir(parents=True)
    (library / "widget.py").write_text(
        "class Widget:\n"
        "    @property\n"
        "    def label(self) -> str:\n"
        "        return 'widget'\n"
        "class Color(enum.Enum):\n"
        "    RED = 1\n",
        encoding="utf-8",
    )

    main([str(library.parent.parent), "--summary"])

    summary = capsys.readouterr().out
    assert "property   label [r] -> str" in summary
    assert "value      RED" in summary


def test_cli_summary_lists_discovered_types(tmp_path, capsys):
    library = _library(tmp_path / "library")

    main([str(library), "--summary"])

    summary = capsys.readouterr().out
    assert "Found 2 type(s):" in summary
    assert "pkg.shapes.Shape" in summary
    assert "method     area(scale: float) -> float" in summary
    assert "pkg.shapes.Circle" in summary


def test_cli_prints_json_to_stdout_without_an_output_file(tmp_path, capsys):
    library = _library(tmp_path / "library")

    main([str(library)])

    document = json.loads(capsys.readouterr().out)
    assert document[1]["parents"] == ["pkg.shapes.Shape"]


def test_cli_check_accepts_a_matching_file(tmp_path, capsys):
    library = _library(tmp_path / "library")
    output = tmp_path / "api.json"
    main([str(library), "-o", str(output)])
    capsys.readouterr()

    main([str(library), "--check", str(output)])

    assert capsys.readouterr().err == ""


def test_cli_check_rejects_a_different_file(tmp_path, capsys):
    library = _library(tmp_path / "library")
    output = tmp_path / "api.json"
    output.write_text("{}\n", encoding="utf-8")

    with pytest.raises(SystemExit) as exc:
        main([str(library), "--check", str(output)])

    assert exc.value.code == 1
    assert "does not match" in capsys.readouterr().err


def test_cli_check_rejects_a_missing_file_and_conflicting_options(tmp_path, capsys):
    library = _library(tmp_path / "library")

    with pytest.raises(SystemExit) as missing:
        main([str(library), "--check", str(tmp_path / "missing.json")])
    assert missing.value.code == 1
    assert "does not exist" in capsys.readouterr().err

    with pytest.raises(SystemExit) as combined:
        main([str(library), "--check", str(tmp_path / "api.json"), "-o", str(tmp_path / "other.json")])
    assert combined.value.code == 1
    assert "cannot be combined" in capsys.readouterr().err


def test_cli_reports_the_script_version():
    with pytest.raises(SystemExit) as exc:
        main(["--version"])

    assert exc.value.code == 0


def test_cli_exits_with_status_2_when_extraction_fails(tmp_path, monkeypatch, capsys):
    def _fail(*args, **kwargs):
        raise RuntimeError("boom")

    monkeypatch.setattr("scripts.api_reference_extractor.extractor.extract_api", _fail)

    with pytest.raises(SystemExit) as exc:
        main([str(tmp_path)])

    assert exc.value.code == 2
    assert "boom" in capsys.readouterr().err
