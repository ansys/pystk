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

import hashlib

from ansys.stk.extensions.api_doc import _database, _schema


def test_cache_dir_uses_environment_override(cache_directory):
    assert _database.get_cache_dir() == cache_directory


def test_cache_dir_default_ends_with_ansys_pystk_api_doc(monkeypatch):
    monkeypatch.delenv(_database.CACHE_DIR_ENV, raising=False)
    assert _database.get_cache_dir().parts[-2:] == ("ansys-pystk", "api_doc")


def test_content_hash_is_stable_and_content_sensitive(tmp_path, sample_json):
    content_hash = _database.compute_content_hash(sample_json)
    assert len(content_hash) == 32
    assert content_hash == _database.compute_content_hash(sample_json)
    other = tmp_path / "other.json"
    other.write_text("[]", encoding="utf-8")
    assert _database.compute_content_hash(other) != content_hash


def test_content_hash_matches_md5_of_bytes_and_schema_version(sample_json):
    expected = hashlib.md5(sample_json.read_bytes() + str(_schema.SCHEMA_VERSION).encode("utf-8")).hexdigest()
    assert _database.compute_content_hash(sample_json) == expected


def test_content_hash_follows_file_changes(tmp_path, sample_json):
    path = tmp_path / "ref.json"
    path.write_bytes(sample_json.read_bytes())
    before = _database.compute_content_hash(path)
    path.write_text(path.read_text(encoding="utf-8") + "\n\n", encoding="utf-8")
    assert _database.compute_content_hash(path) != before


def test_content_hash_includes_schema_version(monkeypatch, sample_json):
    before = _database.compute_content_hash(sample_json)
    monkeypatch.setattr(_schema, "SCHEMA_VERSION", 2)
    assert _database.compute_content_hash(sample_json) != before


def test_database_name():
    assert _database.format_database_name("0.5.dev0", "a" * 32) == "pystk-api-docs-0.5.dev0-" + "a" * 32 + ".sqlite"


def test_api_reference_path_points_to_packaged_json():
    assert _database.API_REFERENCE_PATH.is_file()
    assert _database.API_REFERENCE_PATH.name == "api_reference.json"
