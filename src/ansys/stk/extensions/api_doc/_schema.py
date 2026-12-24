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

"""Table definitions for the API documentation database."""

from __future__ import annotations

import re
import sqlite3

SCHEMA_VERSION = 1
"""Version of the table layout. Changing the layout requires a new value."""

KINDS = ("class", "enumeration", "property", "method", "enum_member")
"""Record kinds, in the order used for ranking and for error messages."""

ID_QUALIFIER = re.compile(r":(?:class|enumeration)(?=\.|$)")
"""Ending added to the id of a class and an enumeration that share a name."""

_RECORDS = """
CREATE TABLE records (
    record_key INTEGER PRIMARY KEY,
    id TEXT UNIQUE NOT NULL,
    kind TEXT NOT NULL,
    parent_id TEXT,
    title TEXT NOT NULL,
    summary TEXT NOT NULL,
    signature TEXT NOT NULL,
    body TEXT NOT NULL,
    data TEXT NOT NULL
)
"""

# Contentless: the index keeps no copy of the text, and rows join to ``records`` on row id.
_RECORDS_FTS = """
CREATE VIRTUAL TABLE records_fts USING fts5 (
    leaf_name,
    terms,
    summary,
    signature,
    description,
    content = '',
    tokenize = 'porter unicode61'
)
"""

_METADATA = """
CREATE TABLE metadata (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
)
"""


def create_schema(connection: sqlite3.Connection) -> None:
    """Create the empty tables in a new database.

    Parameters
    ----------
    connection : sqlite3.Connection
        Open connection to an empty database.
    """
    for statement in (_RECORDS, _RECORDS_FTS, _METADATA):
        connection.execute(statement)
