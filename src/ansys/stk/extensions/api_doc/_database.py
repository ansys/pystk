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

"""Locate, build, and open the cached API documentation database."""

from __future__ import annotations

import contextlib
import hashlib
import os
from pathlib import Path
import re
import sqlite3
import tempfile
import threading
import time
from urllib.parse import quote

import ansys.stk as pystk
from ansys.stk.extensions.api_doc import _schema
from ansys.stk.extensions.api_doc._ingest import build_database

CACHE_DIR_ENV = "ANSYS_PYSTK_API_DOC_CACHE"
"""Environment variable that overrides the cache directory."""

API_REFERENCE_PATH = Path(__file__).resolve().parent / "assets" / "api_reference" / "api_reference.json"
"""Packaged API reference JSON."""

_CONTENT_HASH_CACHE: dict[tuple[Path, int, int, int], str] = {}
"""Content hashes already computed, by path, size, modification time, and schema version."""

_FILE_PREFIX = "pystk-api-docs-"
_TEMPORARY_MAX_AGE_SECONDS = 3600
_THREAD_STATE = threading.local()
"""Per-thread read-only connection and the database path it was opened for."""


def get_cache_dir() -> Path:
    """Return the directory that holds the documentation databases.

    Returns
    -------
    pathlib.Path
        The ``ANSYS_PYSTK_API_DOC_CACHE`` directory when that variable is set. Otherwise
        ``ansys-pystk/api_doc`` under ``%LOCALAPPDATA%`` on Windows, or under
        ``$XDG_CACHE_HOME`` (default ``~/.cache``) elsewhere.
    """
    environment_override = os.environ.get(CACHE_DIR_ENV)
    if environment_override:
        return Path(environment_override)
    if os.name == "nt":
        root = os.environ.get("LOCALAPPDATA") or (Path.home() / "AppData" / "Local")
    else:
        root = os.environ.get("XDG_CACHE_HOME") or (Path.home() / ".cache")
    return Path(root) / "ansys-pystk" / "api_doc"


def compute_content_hash(json_path: Path) -> str:
    """Return the content hash that identifies one version of the API reference JSON.

    Parameters
    ----------
    json_path : pathlib.Path
        API reference JSON file.

    Returns
    -------
    str
        32 lowercase hex characters: the MD5 of the file bytes followed by the schema
        version. A change to either gives a different hash.
    """
    path = Path(json_path)
    stat = path.stat()
    memo_key = (path.resolve(), stat.st_size, stat.st_mtime_ns, _schema.SCHEMA_VERSION)
    content_hash = _CONTENT_HASH_CACHE.get(memo_key)
    if content_hash is None:
        digest = hashlib.md5(usedforsecurity=False)
        digest.update(path.read_bytes())
        digest.update(str(_schema.SCHEMA_VERSION).encode("utf-8"))
        content_hash = digest.hexdigest()
        _CONTENT_HASH_CACHE[memo_key] = content_hash
    return content_hash


def format_database_name(pystk_version: str, content_hash: str) -> str:
    """Return the file name of the database for one PySTK version and content hash.

    Parameters
    ----------
    pystk_version : str
        PySTK version, such as ``"0.5.dev0"``.
    content_hash : str
        Content hash from :func:`compute_content_hash`.

    Returns
    -------
    str
        ``pystk-api-docs-<version>-<content_hash>.sqlite``.
    """
    return f"pystk-api-docs-{pystk_version}-{content_hash}.sqlite"


def ensure_database(json_path: Path, directory: Path, pystk_version: str) -> Path:
    """Return the documentation database, building it if needed.

    Parameters
    ----------
    json_path : pathlib.Path
        API reference JSON file.
    directory : pathlib.Path
        Cache directory. It is created when a build is needed.
    pystk_version : str
        PySTK version the database belongs to.

    Returns
    -------
    pathlib.Path
        Path of the database. An existing file is returned unchanged.

    Raises
    ------
    FileNotFoundError
        ``json_path`` does not exist. No file is created in that case.
    """
    content_hash = compute_content_hash(json_path)
    database_path = directory / format_database_name(pystk_version, content_hash)
    if database_path.is_file():
        return database_path
    directory.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(dir=directory, prefix=_FILE_PREFIX, suffix=".tmp")
    os.close(handle)
    try:
        build_database(json_path, Path(temporary), pystk_version, content_hash)
        _publish(Path(temporary), database_path)
    except BaseException:
        Path(temporary).unlink(missing_ok=True)
        raise
    _remove_older_databases(directory, pystk_version, current_database_path=database_path)
    return database_path


def _publish(temporary: Path, target: Path) -> None:
    """Move a finished temporary database to its final name.

    On Windows, replacing a file that another thread has just published can fail with
    ``PermissionError``. Both copies come from the same JSON and version, so when the
    target already exists the temporary copy is discarded instead.

    Parameters
    ----------
    temporary : pathlib.Path
        Finished database file.
    target : pathlib.Path
        Final database path.

    Raises
    ------
    PermissionError
        The move failed and the target does not exist.
    """
    try:
        temporary.replace(target)
    except PermissionError:
        if not target.is_file():
            raise
        with contextlib.suppress(OSError):
            temporary.unlink()


def _remove_older_databases(directory: Path, current_pystk_version: str, current_database_path: Path) -> None:
    """Delete databases of the same version with another content hash, and abandoned temporary files.

    Databases of other PySTK versions are never removed. This only cleans up stale databases for the
    current version.

    Deletion errors are ignored, so a file still open elsewhere is simply left for a later run.

    Parameters
    ----------
    directory : pathlib.Path
        Cache directory.
    current_pystk_version : str
        PySTK version whose older databases may be removed.
    current_database_path : pathlib.Path
        Database that was just built by this run and that needs to be preserved.
    """
    same_version = re.compile(rf"{re.escape(_FILE_PREFIX + current_pystk_version)}-[0-9a-f]{{32}}\.sqlite")
    now = time.time()
    for path in directory.iterdir():
        if path == current_database_path:
            continue
        try:
            if same_version.fullmatch(path.name):
                path.unlink()
            elif path.name.startswith(_FILE_PREFIX) and path.name.endswith(".tmp"):
                if now - path.stat().st_mtime > _TEMPORARY_MAX_AGE_SECONDS:
                    path.unlink()
        except OSError:
            continue


def get_connection() -> sqlite3.Connection:
    """Return this thread's read-only connection to the documentation database.

    The database is built on first use. Each thread keeps one connection, which
    is reopened if the database path changes.

    Returns
    -------
    sqlite3.Connection
        Read-only connection with rows accessible by column name. Callers must not close it.
    """
    path = ensure_database(API_REFERENCE_PATH, get_cache_dir(), pystk.__version__)
    entry = getattr(_THREAD_STATE, "entry", None)
    if entry is None or entry[0] != path:
        if entry is not None:
            entry[1].close()
        entry = (path, _open_read_only(path))
        _THREAD_STATE.entry = entry
    return entry[1]


def _open_read_only(path: Path) -> sqlite3.Connection:
    """Open a database file read-only.

    Parameters
    ----------
    path : pathlib.Path
        Database file.

    Returns
    -------
    sqlite3.Connection
        Connection whose rows support access by column name.
    """
    uri = "file:" + quote(path.as_posix(), safe="/:") + "?mode=ro"
    connection = sqlite3.connect(uri, uri=True)
    connection.row_factory = sqlite3.Row
    return connection
