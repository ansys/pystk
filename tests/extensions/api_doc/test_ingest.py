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
import sqlite3
from collections import Counter
from pathlib import Path

import pytest

import ansys.stk.extensions.api_doc as package
from ansys.stk.extensions.api_doc._ingest import _summarize, build_database
from ansys.stk.extensions.api_doc._query import fetch_api_details, search_api

STKOBJECTS_PREFIX = "ansys.stk.core.stkobjects."
REAL_JSON = Path(package.__file__).parent / "assets" / "api_reference" / "api_reference.json"
TERMS_QUERY = """
SELECT records.id FROM records_fts
JOIN records ON records.record_key = records_fts.rowid
WHERE records_fts MATCH 'terms : "propagator"'
"""


@pytest.fixture
def sample_db(tmp_path, sample_json):
    target = tmp_path / "sample.sqlite"
    build_database(sample_json, target, "0.0-test", "abc")
    connection = sqlite3.connect(target)
    connection.row_factory = sqlite3.Row
    yield connection
    connection.close()


@pytest.fixture(scope="module")
def real_db(tmp_path_factory):
    target = tmp_path_factory.mktemp("full") / "full.sqlite"
    build_database(REAL_JSON, target, "0.0-test", "abc")
    connection = sqlite3.connect(target)
    connection.row_factory = sqlite3.Row
    yield connection
    connection.close()


def fetch_record(connection, identifier):
    row = connection.execute("SELECT * FROM records WHERE id = ?", (identifier,)).fetchone()
    assert row is not None, identifier
    return row


def test_record_counts_by_kind(sample_db):
    counts = {row[0]: row[1] for row in sample_db.execute("SELECT kind, count(*) FROM records GROUP BY kind")}
    assert counts == {"class": 4, "enumeration": 3, "property": 2, "method": 3, "enum_member": 4}
    assert sample_db.execute("SELECT count(*) FROM records_fts").fetchone()[0] == 16


def test_summary_and_body(sample_db):
    assert (
        fetch_record(sample_db, STKOBJECTS_PREFIX + "Satellite.propagator_type")["summary"]
        == "Get or set the propagator type. The type selects the algorithm."
    )
    satellite = fetch_record(sample_db, STKOBJECTS_PREFIX + "Satellite")
    assert satellite["summary"] == "A satellite object."
    assert satellite["body"] == "A satellite object.\n\nPropagation is configured through its propagator."
    sgp4 = fetch_record(sample_db, STKOBJECTS_PREFIX + "PropagatorType.SGP4")
    assert sgp4["summary"] == ""
    assert sgp4["body"] == ""


def test_signatures_including_null_returns(sample_db):
    method = fetch_record(sample_db, STKOBJECTS_PREFIX + "Satellite.set_propagator_type")
    assert (
        method["signature"] == "set_propagator_type(propagator_type: " + STKOBJECTS_PREFIX + "PropagatorType) -> None"
    )
    reset = fetch_record(sample_db, STKOBJECTS_PREFIX + "Satellite.reset")
    assert reset["signature"] == "reset()"
    assert json.loads(reset["data"])["returns"] is None
    prop = fetch_record(sample_db, STKOBJECTS_PREFIX + "Satellite.propagator_type")
    assert prop["signature"] == "propagator_type: " + STKOBJECTS_PREFIX + "PropagatorType (read-write)"
    read_only = fetch_record(sample_db, STKOBJECTS_PREFIX + "ISTKObject.name")
    assert read_only["signature"].endswith(" (read-only)")


def test_kinds_and_parent_ids(sample_db):
    assert fetch_record(sample_db, STKOBJECTS_PREFIX + "Satellite")["parent_id"] is None
    prop = fetch_record(sample_db, STKOBJECTS_PREFIX + "Satellite.propagator_type")
    assert prop["kind"] == "property"
    assert prop["parent_id"] == STKOBJECTS_PREFIX + "Satellite"
    value = fetch_record(sample_db, STKOBJECTS_PREFIX + "PropagatorType.SGP4")
    assert value["kind"] == "enum_member"
    assert value["parent_id"] == STKOBJECTS_PREFIX + "PropagatorType"


def test_data_columns(sample_db):
    satellite = json.loads(fetch_record(sample_db, STKOBJECTS_PREFIX + "Satellite")["data"])
    assert satellite["parents"] == [STKOBJECTS_PREFIX + "ISTKObject"]
    prop = json.loads(fetch_record(sample_db, STKOBJECTS_PREFIX + "Satellite.propagator_type")["data"])
    assert prop == {}


def test_title_is_the_leaf_name(sample_db):
    assert fetch_record(sample_db, STKOBJECTS_PREFIX + "Satellite")["title"] == "Satellite"
    assert fetch_record(sample_db, STKOBJECTS_PREFIX + "PropagatorType")["title"] == "PropagatorType"
    assert fetch_record(sample_db, STKOBJECTS_PREFIX + "Satellite.reset")["title"] == "reset"
    assert fetch_record(sample_db, STKOBJECTS_PREFIX + "PropagatorType.SGP4")["title"] == "SGP4"


def test_leaf_name_column_holds_only_the_leaf_name(sample_db):
    query = "SELECT count(*) FROM records_fts WHERE records_fts MATCH 'leaf_name : \"stkobjects\"'"
    assert sample_db.execute(query).fetchone()[0] == 0


def test_metadata_rows(sample_db):
    rows = {row[0]: row[1] for row in sample_db.execute("SELECT key, value FROM metadata")}
    assert rows == {"schema_version": "1", "pystk_version": "0.0-test", "content_hash": "abc"}


def test_terms_column_matches_split_words(sample_db):
    ids = {row[0] for row in sample_db.execute(TERMS_QUERY)}
    assert STKOBJECTS_PREFIX + "Satellite.set_propagator_type" in ids
    assert STKOBJECTS_PREFIX + "PropagatorType" in ids


def test_unknown_entry_type_raises(tmp_path):
    source = tmp_path / "bad.json"
    entry = {"name": "ansys.stk.core.demo.Thing", "type": "module", "description": None, "members": {}}
    source.write_text(json.dumps([entry]), encoding="utf-8")
    target = tmp_path / "bad.sqlite"
    with pytest.raises(ValueError):
        build_database(source, target, "0.0-test", "abc")
    assert not target.exists()


def test_full_file_counts(real_db):
    entries = json.loads(REAL_JSON.read_text(encoding="utf-8"))
    expected = Counter()
    for entry in entries:
        expected[entry["type"]] += 1
        expected["property"] += len(entry["members"].get("properties", []))
        expected["method"] += len(entry["members"].get("methods", []))
        expected["enum_member"] += len(entry["members"].get("values", []))
    counts = {row[0]: row[1] for row in real_db.execute("SELECT kind, count(*) FROM records GROUP BY kind")}
    indexed = real_db.execute("SELECT count(*) FROM records_fts").fetchone()[0]
    assert counts == dict(expected)
    assert indexed == sum(expected.values())


def test_clashing_names_are_qualified_with_the_entry_type(tmp_path):
    conflicting_name = STKOBJECTS_PREFIX + "Mode"
    entries = [
        {
            "name": conflicting_name,
            "type": "class",
            "description": "A mode.",
            "parents": [],
            "children": [],
            "provides": [],
            "members": {
                "properties": [{"name": "current", "mode": "rw", "type": conflicting_name, "description": "The mode."}],
                "methods": [],
            },
        },
        {
            "name": conflicting_name,
            "type": "enumeration",
            "description": "Modes.",
            "members": {"values": [{"name": "FAST", "description": "Fast."}]},
        },
    ]
    source = tmp_path / "clash.json"
    source.write_text(json.dumps(entries), encoding="utf-8")
    target = tmp_path / "clash.sqlite"
    build_database(source, target, "0.0-test", "abc")
    connection = sqlite3.connect(target)
    connection.row_factory = sqlite3.Row
    try:
        ids = {row["id"]: row["parent_id"] for row in connection.execute("SELECT id, parent_id FROM records")}
        assert ids == {
            conflicting_name + ":class": None,
            conflicting_name + ":enumeration": None,
            conflicting_name + ":class.current": conflicting_name + ":class",
            conflicting_name + ":enumeration.FAST": conflicting_name + ":enumeration",
        }
        titles = connection.execute("SELECT title FROM records WHERE parent_id IS NULL")
        assert {row["title"] for row in titles} == {"Mode"}
        for kind in ("class", "enumeration"):
            data = json.loads(fetch_record(connection, f"{conflicting_name}:{kind}")["data"])
            assert data["returned_by"] == [conflicting_name + ":class.current"]
            assert data["accepted_by"] == [conflicting_name + ":class.current"]
        assert fetch_api_details(connection, conflicting_name)["id"] == conflicting_name + ":class"
        assert fetch_api_details(connection, conflicting_name + ":enumeration")["kind"] == "enumeration"
        enumeration_member = fetch_api_details(connection, conflicting_name + ":enumeration.FAST")
        assert enumeration_member["parent"] == conflicting_name + ":enumeration"
        assert search_api(connection, ["class"]) == []
        module_hits = search_api(connection, ["current"], module="MODE")
        assert [hit["id"] for hit in module_hits] == [conflicting_name + ":class.current"]
    finally:
        connection.close()


def test_inherited_members_come_from_the_class_of_a_clashing_name(tmp_path):
    clashing_name = STKOBJECTS_PREFIX + "Mode"
    members = {"properties": [], "methods": []}
    entries = [
        {
            "name": clashing_name,
            "type": "class",
            "description": "A mode.",
            "parents": [],
            "children": [STKOBJECTS_PREFIX + "Fast"],
            "provides": [],
            "members": {
                "properties": [{"name": "current", "mode": "r", "type": "int", "description": "The mode."}],
                "methods": [],
            },
        },
        {
            "name": clashing_name,
            "type": "enumeration",
            "description": "Modes.",
            "members": {"values": [{"name": "FAST", "description": "Fast."}]},
        },
        {
            "name": STKOBJECTS_PREFIX + "Fast",
            "type": "class",
            "description": "A fast mode.",
            "parents": [clashing_name],
            "children": [],
            "provides": [],
            "members": members,
        },
    ]
    source = tmp_path / "clash.json"
    source.write_text(json.dumps(entries), encoding="utf-8")
    target = tmp_path / "clash.sqlite"
    build_database(source, target, "0.0-test", "abc")
    connection = sqlite3.connect(target)
    connection.row_factory = sqlite3.Row
    try:
        result = fetch_api_details(connection, "Fast", include_members=True)
        assert result["inherited"] == [{"from": clashing_name + ":class", "count": 1}]
        assert result["available"] == {"members": 0, "inherited_members": 1}
    finally:
        connection.close()


def test_summary_is_the_lead_paragraph():
    assert _summarize(None) == ""
    assert _summarize("  \n ") == ""
    assert _summarize("One. Two!  Three?\nStill the first paragraph.\n\nSecond paragraph.") == (
        "One. Two! Three? Still the first paragraph."
    )


def test_summary_stops_at_a_numpydoc_section():
    assert _summarize("Lead text\nwithout a period.\nExamples\n--------\n>>> run()") == "Lead text without a period."
    assert _summarize("Examples\n--------\n>>> run()") == ""
    assert _summarize("A line.\n\nNotes\n-----\nMore.") == "A line."
