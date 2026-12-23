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

import os
import sqlite3
import threading
import time

import pytest

from ansys.stk.extensions.api_doc import _database

OLD_KEY = "0" * 32


def _copy_json(sample_json, tmp_path, name="ref.json"):
    path = tmp_path / name
    path.write_bytes(sample_json.read_bytes())
    return path


def test_first_call_builds_and_second_reuses(tmp_path, sample_json, monkeypatch):
    calls = []
    real_build = _database.build_database

    def counting_build(*args, **kwargs):
        calls.append(args)
        return real_build(*args, **kwargs)

    monkeypatch.setattr(_database, "build_database", counting_build)
    directory = tmp_path / "cache"
    first = _database.ensure_database(sample_json, directory, "1.0")
    second = _database.ensure_database(sample_json, directory, "1.0")
    assert first == second
    assert first.is_file()
    assert len(calls) == 1


def test_changed_json_gets_new_file_and_old_one_is_removed(tmp_path, sample_json):
    source = _copy_json(sample_json, tmp_path)
    directory = tmp_path / "cache"
    first = _database.ensure_database(source, directory, "1.0")
    source.write_bytes(source.read_bytes() + b"\n")
    second = _database.ensure_database(source, directory, "1.0")
    assert first != second
    assert not first.exists()
    assert second.is_file()


def test_two_versions_coexist(tmp_path, sample_json):
    directory = tmp_path / "cache"
    one = _database.ensure_database(sample_json, directory, "1.0")
    two = _database.ensure_database(sample_json, directory, "2.0")
    assert one.is_file()
    assert two.is_file()


def test_cleanup_rules(tmp_path, sample_json):
    directory = tmp_path / "cache"
    directory.mkdir()
    stale = directory / f"pystk-api-docs-1.0-{OLD_KEY}.sqlite"
    other_version = directory / f"pystk-api-docs-2.0-{'1' * 32}.sqlite"
    old_tmp = directory / "pystk-api-docs-old.tmp"
    recent_tmp = directory / "pystk-api-docs-recent.tmp"
    notes = directory / "notes.txt"
    for path in (stale, other_version, old_tmp, recent_tmp, notes):
        path.write_bytes(b"")
    two_hours_ago = time.time() - 7200
    os.utime(old_tmp, (two_hours_ago, two_hours_ago))

    built = _database.ensure_database(sample_json, directory, "1.0")

    assert built.is_file()
    assert not stale.exists()
    assert not old_tmp.exists()
    assert other_version.exists()
    assert recent_tmp.exists()
    assert notes.exists()


def test_deletion_error_does_not_fail_the_build(tmp_path, sample_json, monkeypatch):
    source = _copy_json(sample_json, tmp_path)
    directory = tmp_path / "cache"
    first = _database.ensure_database(source, directory, "1.0")
    source.write_bytes(source.read_bytes() + b"\n")

    def refuse(self, *args, **kwargs):
        raise PermissionError("locked")

    monkeypatch.setattr(type(first), "unlink", refuse)
    second = _database.ensure_database(source, directory, "1.0")
    assert second.is_file()
    assert second != first


def test_refused_replace_accepts_database_published_by_another_caller(tmp_path, sample_json, monkeypatch):
    directory = tmp_path / "cache"
    directory.mkdir()
    target = directory / _database.format_database_name("1.0", _database.compute_content_hash(sample_json))
    real_build = _database.build_database

    def build_while_another_caller_publishes(json_path, temporary, version, content_hash):
        real_build(json_path, temporary, version, content_hash)
        real_build(json_path, target, version, content_hash)

    def refuse_replace(self, destination):
        raise PermissionError("in use by another thread")

    monkeypatch.setattr(_database, "build_database", build_while_another_caller_publishes)
    monkeypatch.setattr(type(target), "replace", refuse_replace)
    assert _database.ensure_database(sample_json, directory, "1.0") == target
    assert target.is_file()
    assert list(directory.glob("*.tmp")) == []


def test_missing_json_raises_file_not_found(tmp_path):
    directory = tmp_path / "cache"
    with pytest.raises(FileNotFoundError):
        _database.ensure_database(tmp_path / "missing.json", directory, "1.0")
    assert not directory.exists() or list(directory.glob("*.tmp")) == []


def test_concurrent_first_calls(tmp_path, sample_json):
    directory = tmp_path / "cache"
    barrier = threading.Barrier(4)
    results = []
    errors = []

    def worker():
        try:
            barrier.wait()
            results.append(_database.ensure_database(sample_json, directory, "1.0"))
        except Exception as exc:  # noqa: BLE001 - collected and asserted below
            errors.append(exc)

    threads = [threading.Thread(target=worker) for _ in range(4)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    assert errors == []
    assert len(results) == 4
    assert len(set(results)) == 1
    assert len(list(directory.glob("*.sqlite"))) == 1
    assert list(directory.glob("*.tmp")) == []


def test_get_connection_is_read_only_and_per_thread(sample_json, monkeypatch):
    monkeypatch.setattr(_database, "API_REFERENCE_PATH", sample_json)
    first = _database.get_connection()
    assert _database.get_connection() is first

    other_thread = []
    worker = threading.Thread(target=lambda: other_thread.append(_database.get_connection()))
    worker.start()
    worker.join()
    assert other_thread[0] is not first

    assert first.execute("SELECT count(*) FROM records").fetchone()[0] == 16
    with pytest.raises(sqlite3.OperationalError):
        first.execute("INSERT INTO metadata VALUES ('x', 'y')")
