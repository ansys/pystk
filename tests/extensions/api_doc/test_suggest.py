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

import pytest

from ansys.stk.extensions.api_doc import suggest_api
from ansys.stk.extensions.api_doc._ingest import build_database
from ansys.stk.extensions.api_doc._query import search_api

STKOBJECTS_PREFIX = "ansys.stk.core.stkobjects."
SATELLITE = STKOBJECTS_PREFIX + "Satellite"


def test_propagator_type_query(sample_connection):
    hits = search_api(sample_connection, ["propagator", "type"])
    first_five = [hit["id"] for hit in hits[:5]]
    assert SATELLITE + ".set_propagator_type" in first_five
    assert STKOBJECTS_PREFIX + "PropagatorType" in first_five


def test_stop_words_do_not_hide_a_named_record(sample_connection):
    assert search_api(sample_connection, "the satellite") == search_api(sample_connection, "satellite")
    assert search_api(sample_connection, ["propagator", "of", "type"]) == search_api(sample_connection, "propagator type")


def test_camel_case_name_is_searchable(sample_connection):
    hits = search_api(sample_connection, ["coverage"])
    assert [hit["id"] for hit in hits] == [STKOBJECTS_PREFIX + "CoverageDefinition"]


def test_stemming(sample_connection):
    hits = search_api(sample_connection, ["propagators"])
    assert STKOBJECTS_PREFIX + "PropagatorType" in [hit["id"] for hit in hits]


def test_kinds_filter(sample_connection):
    hits = search_api(sample_connection, ["propagator"], kinds=["method"])
    assert hits
    assert {hit["kind"] for hit in hits} == {"method"}


def test_module_filter_keeps_one_module_before_the_limit(sample_connection):
    rf_module = "ansys.stk.core.stkrfchannelmodeler.PolarizationType"
    hits = search_api(sample_connection, ["polarization"], limit=1, module="StkRfChannelModeler ")
    assert len(hits) == 1
    assert hits[0]["id"].startswith(rf_module)
    hits = search_api(sample_connection, ["polarization"], kinds=["enumeration"], module="stkrfchannelmodeler")
    assert [hit["id"] for hit in hits] == [rf_module]
    assert search_api(sample_connection, ["polarization"], module="nope") == []


def test_module_can_be_a_class_name(sample_connection):
    hits = search_api(sample_connection, ["propagator"], module="satellite")
    assert hits
    assert all(hit["id"].startswith(SATELLITE) for hit in hits)


def test_blank_module_means_no_filter(sample_connection):
    assert search_api(sample_connection, ["propagator"], module="  ") == search_api(sample_connection, ["propagator"])


def test_empty_kinds_means_no_filter(sample_connection):
    everything = search_api(sample_connection, ["propagator"])
    assert search_api(sample_connection, ["propagator"], kinds=[]) == everything
    assert len({hit["kind"] for hit in everything}) > 1


def test_unknown_kind_raises(sample_connection):
    with pytest.raises(ValueError, match="class, enumeration, property, method, enum_member"):
        search_api(sample_connection, ["propagator"], kinds=["bogus"])


def test_hit_shape(sample_connection):
    hits = {hit["id"]: hit for hit in search_api(sample_connection, ["propagator"])}
    method = hits[SATELLITE + ".set_propagator_type"]
    assert set(method) == {"id", "kind", "summary", "parent", "signature"}
    assert method["parent"] == SATELLITE
    assert method["signature"].startswith("set_propagator_type(")
    prop = hits[SATELLITE + ".propagator_type"]
    assert set(prop) == {"id", "kind", "summary", "parent", "signature"}
    assert set(hits[STKOBJECTS_PREFIX + "PropagatorType"]) == {"id", "kind", "summary"}
    value = search_api(sample_connection, ["perturbation"])[0]
    assert value["kind"] == "enum_member"
    assert set(value) == {"id", "kind", "summary", "parent"}


def test_access_label_is_not_searchable(sample_connection):
    assert search_api(sample_connection, ["read", "write", "only"]) == []


def test_plain_string_is_one_query(sample_connection):
    expected = search_api(sample_connection, ["propagator", "type"])
    assert expected
    assert search_api(sample_connection, "propagator type") == expected
    assert search_api(sample_connection, ["propagator type"]) == expected
    assert search_api(sample_connection, "") == []


def test_limit(sample_connection):
    assert len(search_api(sample_connection, ["propagator"], limit=2)) == 2
    assert search_api(sample_connection, ["propagator"], limit=0) == []


@pytest.mark.parametrize("words", [[], [""], ["..."], ["the", "ansys"], ['say "hi"']])
def test_empty_inputs_return_nothing(sample_connection, words):
    assert search_api(sample_connection, words) == []


def test_real_file_public_function(real_api_cache):
    hits = suggest_api(["propagator", "type"])
    assert len(hits) == 10
    assert all({"id", "kind", "summary"} <= set(hit) for hit in hits)


@pytest.fixture
def leaf_clash_connection(tmp_path):
    """Return a database where short value records outrank the class that has the same name.

    The ``Satellite`` class has a long description, and two enumeration values are named
    ``SATELLITE`` with a one-word description, so plain ranking puts the class last.
    """
    description = "A satellite object. " + " ".join(["It supports many features such as propagation."] * 6)
    entries = [
        {
            "name": SATELLITE,
            "type": "class",
            "description": description,
            "parents": [],
            "children": [],
            "provides": [],
            "members": {"properties": [], "methods": []},
        },
        {
            "name": STKOBJECTS_PREFIX + "STKObjectType",
            "type": "enumeration",
            "description": "Object types.",
            "members": {"values": [{"name": "SATELLITE", "description": "Satellite."}]},
        },
        {
            "name": STKOBJECTS_PREFIX + "CoverageGridClass",
            "type": "enumeration",
            "description": "Grid classes.",
            "members": {"values": [{"name": "SATELLITE", "description": "Satellite."}]},
        },
    ]
    source = tmp_path / "leaf_clash.json"
    source.write_text(json.dumps(entries), encoding="utf-8")
    target = tmp_path / "leaf_clash.sqlite"
    build_database(source, target, "0.0-test", "abc")
    connection = sqlite3.connect(target)
    connection.row_factory = sqlite3.Row
    yield connection
    connection.close()


def test_exact_id_ranks_first(leaf_clash_connection):
    hits = search_api(leaf_clash_connection, [SATELLITE])
    assert hits[0]["id"] == SATELLITE


def test_leaf_name_ignores_case(leaf_clash_connection):
    assert search_api(leaf_clash_connection, ["satellite"])[0]["id"] == SATELLITE
    assert search_api(leaf_clash_connection, ["Satellite"])[0]["id"] == SATELLITE


def test_exact_matches_respect_kinds(leaf_clash_connection):
    assert search_api(leaf_clash_connection, ["Satellite"], kinds=["enumeration"]) == []
    hits = search_api(leaf_clash_connection, ["Satellite"], kinds=["enum_member"])
    assert {hit["kind"] for hit in hits} == {"enum_member"}


def test_exact_matches_respect_limit(leaf_clash_connection):
    assert [hit["id"] for hit in search_api(leaf_clash_connection, ["Satellite"], limit=1)] == [SATELLITE]


def test_ambiguous_leaf_returns_both(sample_connection):
    hits = search_api(sample_connection, ["PolarizationType"])
    assert [hit["id"] for hit in hits[:2]] == [
        STKOBJECTS_PREFIX + "PolarizationType",
        "ansys.stk.core.stkrfchannelmodeler.PolarizationType",
    ]


def test_no_duplicate_ids(leaf_clash_connection, sample_connection):
    for connection, words in ((leaf_clash_connection, ["Satellite"]), (sample_connection, "PolarizationType")):
        ids = [hit["id"] for hit in search_api(connection, words, limit=50)]
        assert len(ids) == len(set(ids))


def test_several_words_that_spell_a_leaf_name_rank_first(sample_connection):
    expected = [STKOBJECTS_PREFIX + "PropagatorType", SATELLITE + ".propagator_type"]
    assert [hit["id"] for hit in search_api(sample_connection, ["propagator", "type"])[:2]] == expected
    assert [hit["id"] for hit in search_api(sample_connection, "Propagator  Type")[:2]] == expected
    assert search_api(sample_connection, "set propagator type")[0]["id"] == SATELLITE + ".set_propagator_type"


def test_end_of_an_id_ranks_first(sample_connection):
    assert search_api(sample_connection, "Satellite.propagator_type")[0]["id"] == SATELLITE + ".propagator_type"
    assert search_api(sample_connection, "set_propagator_type()")[0]["id"] == SATELLITE + ".set_propagator_type"
    assert search_api(sample_connection, "stkobjects.satellite")[0]["id"] == SATELLITE


def test_name_matches_respect_kinds_and_module(sample_connection):
    hits = search_api(sample_connection, ["propagator", "type"], kinds=["property", "method"])
    assert hits[0]["id"] == SATELLITE + ".propagator_type"
    hits = search_api(sample_connection, "PolarizationType", module="stkrfchannelmodeler")
    assert hits[0]["id"] == "ansys.stk.core.stkrfchannelmodeler.PolarizationType"
    assert STKOBJECTS_PREFIX + "PolarizationType" not in [hit["id"] for hit in hits]


def test_several_words_that_spell_no_name_are_not_boosted(leaf_clash_connection):
    hits = search_api(leaf_clash_connection, ["Satellite", "object"])
    assert hits == search_api(leaf_clash_connection, "satellite object")


def test_real_file_class_name_ranks_first(real_api_cache):
    assert suggest_api(["Satellite"])[0]["id"] == SATELLITE


def test_common_leaf_name_is_capped(real_api_cache):
    hits = suggest_api(["name"])
    assert len(hits) == 10
    assert hits[0]["id"].endswith(".name")
