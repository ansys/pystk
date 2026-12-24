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

import sqlite3
from pathlib import Path

import pytest

from ansys.stk.extensions.api_doc._ingest import build_database

SAMPLE_JSON = Path(__file__).parent / "data" / "sample_api_reference.json"


@pytest.fixture
def sample_json() -> Path:
    """Return the path of the small handmade API reference used by most tests."""
    return SAMPLE_JSON


@pytest.fixture
def cache_directory(tmp_path, monkeypatch) -> Path:
    """Point the documentation cache at an empty temporary directory."""
    directory = tmp_path / "cache"
    monkeypatch.setenv("ANSYS_PYSTK_API_DOC_CACHE", str(directory))
    return directory


@pytest.fixture
def sample_connection(tmp_path, sample_json):
    """Return a read connection to a database built from the small handmade API reference."""
    target = tmp_path / "sample.sqlite"
    build_database(sample_json, target, "0.0-test", "abc")
    connection = sqlite3.connect(target)
    connection.row_factory = sqlite3.Row
    yield connection
    connection.close()


@pytest.fixture(scope="module")
def real_api_cache(tmp_path_factory):
    """Point the documentation cache at one shared temporary directory for a whole test module.

    The packaged API reference is built into it once, on the first call that needs it.
    """
    directory = tmp_path_factory.mktemp("real_cache")
    with pytest.MonkeyPatch.context() as patch:
        patch.setenv("ANSYS_PYSTK_API_DOC_CACHE", str(directory))
        yield directory
