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

"""Build the API documentation database from the bundled JSON assets."""

from __future__ import annotations

import json
from pathlib import Path
import re
import sqlite3
from typing import Any

from ansys.stk.extensions.api_doc._references import assign_ids, compute_links
from ansys.stk.extensions.api_doc._schema import ID_QUALIFIER, SCHEMA_VERSION, create_schema
from ansys.stk.extensions.api_doc._terms import segment_identifier

_PACKAGE_PREFIX = "ansys.stk.core."
_ENTRY_TYPES = frozenset({"class", "enumeration"})
_ACCESS_LABELS = {"r": "read-only", "rw": "read-write"}
_PARAGRAPH_BREAK = re.compile(r"\n\s*\n")
# A numpydoc section heading, such as "Examples" underlined with dashes.
_NUMPYDOC_SECTION = re.compile(r"^[ \t]*[A-Z][A-Za-z ]*[ \t]*\n[ \t]*-{3,}[ \t]*$", re.MULTILINE)

_INSERT_RECORD = """
INSERT INTO records (id, kind, parent_id, title, summary, signature, body, data)
VALUES (?, ?, ?, ?, ?, ?, ?, ?)
"""

_INSERT_TEXT = """
INSERT INTO records_fts (rowid, leaf_name, terms, summary, signature, description)
VALUES (?, ?, ?, ?, ?, ?)
"""


def build_database(json_path: Path, target: Path, pystk_version: str, content_hash: str) -> None:
    """Write a complete documentation database built from an API reference file.

    Parameters
    ----------
    json_path : pathlib.Path
        API reference JSON: a list of class and enumeration entries.
    target : pathlib.Path
        Database file to create. It must not already contain tables.
    pystk_version : str
        PySTK version, stored in the ``metadata`` table.
    content_hash : str
        Key of the JSON file, stored in the ``metadata`` table.

    Raises
    ------
    ValueError
        An entry has a type other than ``class`` or ``enumeration``. Nothing is
        written to ``target`` in that case.
    """
    entries = json.loads(Path(json_path).read_text(encoding="utf-8"))
    for entry in entries:
        if entry["type"] not in _ENTRY_TYPES:
            raise ValueError(f"Unknown entry type {entry['type']!r} for {entry['name']}")
    connection = sqlite3.connect(target)
    try:
        create_schema(connection)
        with connection:
            connection.executemany(
                "INSERT INTO metadata (key, value) VALUES (?, ?)",
                [
                    ("schema_version", str(SCHEMA_VERSION)),
                    ("pystk_version", pystk_version),
                    ("content_hash", content_hash),
                ],
            )
            links = compute_links(entries)
            for entry, entry_id in zip(entries, assign_ids(entries), strict=True):
                _insert_entry(connection, entry, entry_id, links.get(entry_id, {}))
    finally:
        connection.close()


def _insert_entry(
    connection: sqlite3.Connection, entry: dict[str, Any], entry_id: str, links: dict[str, list[str]]
) -> None:
    """Insert one class or enumeration, followed by its members.

    Parameters
    ----------
    connection : sqlite3.Connection
        Open connection inside a transaction.
    entry : dict
        One entry from the API reference JSON.
    entry_id : str
        Record id of the entry, from ``assign_ids``. The ids of its members start with it.
    links : dict
        The non-empty link lists of the entry, from ``compute_links``.

    Raises
    ------
    ValueError
        The entry type is neither ``class`` nor ``enumeration``.
    """
    name = entry["name"]
    kind = entry["type"]
    if kind == "class":
        data = {"parents": entry["parents"], "provides": entry["provides"], **links}
    elif kind == "enumeration":
        data = dict(links)
    else:
        raise ValueError(f"Unknown entry type {kind!r} for {name}")
    _insert_record(connection, entry_id, kind, None, name.rpartition(".")[2], entry["description"], "", data)

    members = entry["members"]
    for prop in members.get("properties", []):
        member_id = f"{entry_id}.{prop['name']}"
        plain_signature = f"{prop['name']}: {prop['type']}"
        signature = f"{plain_signature} ({_ACCESS_LABELS[prop['mode']]})"
        _insert_record(
            connection,
            member_id,
            "property",
            entry_id,
            prop["name"],
            prop["description"],
            signature,
            {},
            plain_signature,
        )
    for method in members.get("methods", []):
        member_id = f"{entry_id}.{method['name']}"
        data = {"arguments": method["arguments"], "returns": method["returns"]}
        _insert_record(
            connection,
            member_id,
            "method",
            entry_id,
            method["name"],
            method["description"],
            _format_method_signature(method),
            data,
        )
    for value in members.get("values", []):
        _insert_record(
            connection,
            f"{entry_id}.{value['name']}",
            "enum_member",
            entry_id,
            value["name"],
            value["description"],
            "",
            {},
        )


def _format_method_signature(method: dict[str, Any]) -> str:
    """Return ``name(arg: type, ...)``, with `` -> returns`` when the return type is known.

    Parameters
    ----------
    method : dict
        One method from the API reference JSON.

    Returns
    -------
    str
        The signature text stored in the index.
    """
    arguments = ", ".join(f"{argument['name']}: {argument['type']}" for argument in method["arguments"])
    signature = f"{method['name']}({arguments})"
    if method["returns"] is not None:
        signature += f" -> {method['returns']}"
    return signature


def _insert_record(
    connection: sqlite3.Connection,
    identifier: str,
    kind: str,
    parent_id: str | None,
    title: str,
    description: str | None,
    signature: str,
    data: dict[str, Any],
    indexed_signature: str | None = None,
) -> None:
    """Insert one record and its row in the full-text index.

    Parameters
    ----------
    connection : sqlite3.Connection
        Open connection inside a transaction.
    identifier : str
        Full dotted id of the record.
    kind : str
        One of the kinds in ``schema.KINDS``.
    parent_id : str or None
        Id of the owning class or enumeration, or ``None``.
    title : str
        Leaf name of the record.
    description : str or None
        Description from the JSON. ``None`` is stored as empty text.
    signature : str
        Signature text, or an empty string.
    data : dict
        Kind-specific values, stored as JSON text.
    indexed_signature : str, optional
        Signature text for the full-text index. Defaults to ``signature``.
    """
    body = description or ""
    summary = _summarize(description)
    cursor = connection.execute(
        _INSERT_RECORD,
        (identifier, kind, parent_id, title, summary, signature, body, json.dumps(data, ensure_ascii=False)),
    )
    stripped = ID_QUALIFIER.sub("", identifier).removeprefix(_PACKAGE_PREFIX)
    terms = " ".join(segment_identifier(stripped))
    indexed = signature if indexed_signature is None else indexed_signature
    connection.execute(_INSERT_TEXT, (cursor.lastrowid, title, terms, summary, indexed, body))


def _summarize(description: str | None) -> str:
    """Return the lead paragraph of a description.

    Parameters
    ----------
    description : str or None
        Description from the JSON.

    Returns
    -------
    str
        The text before the first blank line or the first numpydoc section heading, such as
        ``Examples`` underlined with dashes, whichever comes first, with whitespace collapsed
        to single spaces. Empty when the description is ``None`` or blank.
    """
    if not description:
        return ""
    text = description.strip()
    section = _NUMPYDOC_SECTION.search(text)
    lead = text[: section.start()] if section else text
    paragraph = _PARAGRAPH_BREAK.split(lead.strip(), maxsplit=1)[0]
    return " ".join(paragraph.split())
