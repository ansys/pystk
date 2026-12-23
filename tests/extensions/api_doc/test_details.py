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

from ansys.stk.extensions.api_doc import get_api_details
from ansys.stk.extensions.api_doc._query import fetch_api_details, search_api

STKOBJECTS_PREFIX = "ansys.stk.core.stkobjects."
SATELLITE = STKOBJECTS_PREFIX + "Satellite"


def test_class_details(sample_connection):
    result = fetch_api_details(sample_connection, "Satellite")
    assert result["found"] is True
    assert result["id"] == SATELLITE
    assert result["kind"] == "class"
    assert result["summary"] == "A satellite object."
    assert result["description"].startswith("A satellite object.\n\nPropagation")
    assert result["parents"] == [STKOBJECTS_PREFIX + "ISTKObject"]
    assert "children" not in result
    assert result["provides"] == [STKOBJECTS_PREFIX + "Propagator"]
    assert "members" not in result
    assert "inherited" not in result
    assert "properties" not in result
    assert "methods" not in result
    assert result["available"] == {"members": 4, "inherited_members": 1}


def test_class_members_in_stored_order(sample_connection):
    result = fetch_api_details(sample_connection, "Satellite", include_members=True)
    assert [member["id"] for member in result["members"]] == [
        SATELLITE + ".propagator_type",
        SATELLITE + ".set_propagator_type",
        SATELLITE + ".get_propagator",
        SATELLITE + ".reset",
    ]
    assert "properties" not in result
    assert "methods" not in result
    property_member, setter = result["members"][:2]
    assert property_member["signature"] == f"propagator_type: {STKOBJECTS_PREFIX}PropagatorType (read-write)"
    assert setter["signature"] == f"set_propagator_type(propagator_type: {STKOBJECTS_PREFIX}PropagatorType) -> None"
    assert set(setter) == {"id", "signature", "summary"}


def test_class_inherited_members_are_counted_by_ancestor(sample_connection):
    result = fetch_api_details(sample_connection, "Satellite", include_members=True)
    assert result["inherited"] == [{"from": STKOBJECTS_PREFIX + "ISTKObject", "count": 1}]
    assert result["available"]["inherited_members"] == 1
    assert STKOBJECTS_PREFIX + "ISTKObject.name" not in [member["id"] for member in result["members"]]


def test_class_without_parents_has_no_inherited_members(sample_connection):
    result = fetch_api_details(sample_connection, "ISTKObject", include_members=True)
    assert result["available"] == {"members": 1, "inherited_members": 0}
    assert result["inherited"] == []


def test_member_contains_turns_on_members_and_filters_by_name_or_summary(sample_connection):
    result = fetch_api_details(sample_connection, "Satellite", member_contains="propagator")
    assert [member["id"] for member in result["members"]] == [
        SATELLITE + ".propagator_type",
        SATELLITE + ".set_propagator_type",
        SATELLITE + ".get_propagator",
    ]
    assert result["available"] == {"members": 4, "inherited_members": 1}
    assert result["inherited"] == [{"from": STKOBJECTS_PREFIX + "ISTKObject", "count": 1}]


def test_member_contains_searches_inherited_members(sample_connection):
    result = fetch_api_details(sample_connection, "Satellite", member_contains="Object NAME")
    assert result["members"] == [
        {
            "id": STKOBJECTS_PREFIX + "ISTKObject.name",
            "signature": "name: str (read-only)",
            "summary": "Return the object name.",
            "inherited_from": STKOBJECTS_PREFIX + "ISTKObject",
        }
    ]


def test_member_contains_ranks_more_words_first(sample_connection):
    result = fetch_api_details(sample_connection, "Satellite", member_contains="satellite reset")
    assert [member["id"] for member in result["members"]] == [SATELLITE + ".reset", SATELLITE + ".set_propagator_type"]


def test_member_contains_without_a_match_keeps_the_counts(sample_connection):
    result = fetch_api_details(sample_connection, "Satellite", member_contains="zzz")
    assert result["members"] == []
    assert result["inherited"] == [{"from": STKOBJECTS_PREFIX + "ISTKObject", "count": 1}]


def test_blank_member_contains_is_ignored(sample_connection):
    result = fetch_api_details(sample_connection, "Satellite", member_contains="   ")
    assert "members" not in result
    assert [member["id"] for member in fetch_api_details(sample_connection, "Satellite", True, "  ")["members"]] == [
        SATELLITE + ".propagator_type",
        SATELLITE + ".set_propagator_type",
        SATELLITE + ".get_propagator",
        SATELLITE + ".reset",
    ]


def test_member_contains_filters_enumeration_values(sample_connection):
    result = fetch_api_details(sample_connection, "PropagatorType", member_contains="PROPAGATOR")
    assert result["members"] == [
        {
            "id": STKOBJECTS_PREFIX + "PropagatorType.J2_PERTURBATION",
            "name": "J2_PERTURBATION",
            "description": "J2 perturbation propagator.",
        }
    ]
    assert result["available"] == {"members": 2}


def test_member_contains_is_ignored_for_members(sample_connection):
    result = fetch_api_details(sample_connection, SATELLITE + ".reset", member_contains="reset")
    assert "members" not in result


def test_enumeration_available_counts_its_members(sample_connection):
    assert fetch_api_details(sample_connection, "PropagatorType")["available"] == {"members": 2}


def test_enumeration_values(sample_connection):
    result = fetch_api_details(sample_connection, "PropagatorType", include_members=True)
    assert result["kind"] == "enumeration"
    assert [value["id"] for value in result["members"]] == [
        STKOBJECTS_PREFIX + "PropagatorType.J2_PERTURBATION",
        STKOBJECTS_PREFIX + "PropagatorType.SGP4",
    ]
    assert [value["name"] for value in result["members"]] == ["J2_PERTURBATION", "SGP4"]
    assert result["members"][0]["description"] == "J2 perturbation propagator."
    assert result["members"][1]["description"] == ""


def test_method_details(sample_connection):
    result = fetch_api_details(sample_connection, SATELLITE + ".set_propagator_type")
    assert result["kind"] == "method"
    assert result["parent"] == SATELLITE
    assert result["signature"] == f"set_propagator_type(propagator_type: {STKOBJECTS_PREFIX}PropagatorType) -> None"
    assert result["arguments"][0]["name"] == "propagator_type"
    assert result["arguments"][0]["description"] is None
    assert result["returns"] == "None"
    assert fetch_api_details(sample_connection, SATELLITE + ".reset")["returns"] is None


def test_property_and_value_details(sample_connection):
    prop = fetch_api_details(sample_connection, SATELLITE + ".propagator_type")
    assert prop["kind"] == "property"
    assert prop["parent"] == SATELLITE
    assert prop["signature"] == f"propagator_type: {STKOBJECTS_PREFIX}PropagatorType (read-write)"
    sgp4_enum_member = fetch_api_details(sample_connection, STKOBJECTS_PREFIX + "PropagatorType.SGP4")
    assert sgp4_enum_member["kind"] == "enum_member"
    assert sgp4_enum_member["parent"] == STKOBJECTS_PREFIX + "PropagatorType"


def test_description_only_when_it_adds_to_summary(sample_connection):
    reset = fetch_api_details(sample_connection, SATELLITE + ".reset")
    assert reset["summary"] == "Reset the satellite."
    assert "description" not in reset
    prop = fetch_api_details(sample_connection, SATELLITE + ".propagator_type")
    assert prop["summary"].endswith("The type selects the algorithm.")
    assert "description" not in prop
    satellite = fetch_api_details(sample_connection, "Satellite")
    assert "description" in satellite
    sgp4 = fetch_api_details(sample_connection, STKOBJECTS_PREFIX + "PropagatorType.SGP4")
    assert "description" not in sgp4


def test_unique_leaf_name_resolves(sample_connection):
    assert fetch_api_details(sample_connection, "Satellite")["id"] == SATELLITE
    assert fetch_api_details(sample_connection, "PropagatorType")["id"] == STKOBJECTS_PREFIX + "PropagatorType"


def test_identifier_is_stripped(sample_connection):
    assert fetch_api_details(sample_connection, f"  {SATELLITE}\n")["id"] == SATELLITE


def _candidate_ids(result):
    assert all(set(candidate) == {"id", "kind", "summary"} for candidate in result["candidates"])
    return [candidate["id"] for candidate in result["candidates"]]


def test_ambiguous_leaf_name(sample_connection):
    result = fetch_api_details(sample_connection, "PolarizationType")
    assert result == {
        "found": False,
        "identifier": "PolarizationType",
        "candidates": [
            {"id": STKOBJECTS_PREFIX + "PolarizationType", "kind": "enumeration", "summary": "Polarization types."},
            {
                "id": "ansys.stk.core.stkrfchannelmodeler.PolarizationType",
                "kind": "enumeration",
                "summary": "RF polarization types.",
            },
        ],
    }


def test_unknown_identifier(sample_connection):
    assert fetch_api_details(sample_connection, " Nope ") == {"found": False, "identifier": "Nope", "candidates": []}


def test_unknown_member_suggests_matching_members_of_the_class(sample_connection):
    result = fetch_api_details(sample_connection, "Satellite.propagator")
    assert result["found"] is False
    assert result["identifier"] == "Satellite.propagator"
    assert _candidate_ids(result) == [
        SATELLITE + ".propagator_type",
        SATELLITE + ".get_propagator",
        SATELLITE + ".set_propagator_type",
    ]
    assert result["candidates"][1] == {
        "id": SATELLITE + ".get_propagator",
        "kind": "method",
        "summary": "Return the propagator.",
    }


def test_unknown_member_without_matches_falls_back_to_search(sample_connection):
    result = fetch_api_details(sample_connection, "Satellite.nope")
    assert result["found"] is False
    assert _candidate_ids(result) == [hit["id"] for hit in search_api(sample_connection, ["Satellite.nope"], limit=5)]


def test_unknown_leaf_name_without_class_falls_back_to_search(sample_connection):
    result = fetch_api_details(sample_connection, "propagators")
    assert result["found"] is False
    assert len(result["candidates"]) == 5


def test_identifier_ignores_case_and_a_trailing_call(sample_connection):
    assert fetch_api_details(sample_connection, "satellite")["id"] == SATELLITE
    assert fetch_api_details(sample_connection, SATELLITE.upper())["id"] == SATELLITE
    assert fetch_api_details(sample_connection, SATELLITE + ".reset()")["id"] == SATELLITE + ".reset"
    assert fetch_api_details(sample_connection, "Satellite.")["id"] == SATELLITE


def test_identifier_can_be_the_end_of_an_id(sample_connection):
    assert fetch_api_details(sample_connection, "Satellite.propagator_type")["id"] == SATELLITE + ".propagator_type"
    assert fetch_api_details(sample_connection, "stkobjects.Satellite")["id"] == SATELLITE
    assert fetch_api_details(sample_connection, "propagator_type")["id"] == SATELLITE + ".propagator_type"


def test_identifier_can_be_snake_case(sample_connection):
    assert fetch_api_details(sample_connection, "propagator_type")["id"] == SATELLITE + ".propagator_type"
    assert fetch_api_details(sample_connection, "set_propagator_type")["id"] == SATELLITE + ".set_propagator_type"


def test_identifier_prefers_a_matching_case_then_a_class(sample_connection):
    assert fetch_api_details(sample_connection, "SATELLITE")["id"] == SATELLITE
    assert fetch_api_details(sample_connection, "Propagator")["id"] == STKOBJECTS_PREFIX + "Propagator"
    result = fetch_api_details(sample_connection, "propagatortype")
    assert result["id"] == STKOBJECTS_PREFIX + "PropagatorType"


def test_identifier_with_a_dot_does_not_fall_back_to_its_leaf(sample_connection):
    result = fetch_api_details(sample_connection, "Satellite.propagator")
    assert result["found"] is False
    assert STKOBJECTS_PREFIX + "Propagator" not in _candidate_ids(result)


def test_enumeration_values_only_with_include_members(sample_connection):
    assert "members" not in fetch_api_details(sample_connection, "PropagatorType")
    result = fetch_api_details(sample_connection, "PropagatorType", include_members=True)
    assert "properties" not in result
    assert "methods" not in result
    assert len(result["members"]) == 2


def test_enumeration_cross_references(sample_connection):
    result = fetch_api_details(sample_connection, "PropagatorType")
    assert result["returned_by"] == [SATELLITE + ".propagator_type"]
    assert result["accepted_by"] == [SATELLITE + ".propagator_type", SATELLITE + ".set_propagator_type"]


def test_enumeration_member_inherits_cross_references(sample_connection):
    enumeration = fetch_api_details(sample_connection, "PropagatorType")
    member = fetch_api_details(sample_connection, STKOBJECTS_PREFIX + "PropagatorType.SGP4")
    assert member["returned_by"] == enumeration["returned_by"]
    assert member["accepted_by"] == enumeration["accepted_by"]


def test_class_cross_references(sample_connection):
    propagator = fetch_api_details(sample_connection, "Propagator")
    assert propagator["returned_by"] == [SATELLITE + ".get_propagator"]
    assert "accepted_by" not in propagator


def test_empty_links_are_omitted(sample_connection):
    result = fetch_api_details(sample_connection, "CoverageDefinition")
    assert not {"derived_classes", "implemented_by", "returned_by", "accepted_by"} & set(result)
    assert not {"returned_by", "accepted_by"} & set(fetch_api_details(sample_connection, "PolarizationType"))


def test_interface_lists_implementations(sample_connection):
    result = fetch_api_details(sample_connection, "ISTKObject")
    assert result["implemented_by"] == [SATELLITE]
    assert "derived_classes" not in result
    assert "implemented_by" not in fetch_api_details(sample_connection, "Satellite")


def test_real_file_class(real_api_cache):
    result = get_api_details(STKOBJECTS_PREFIX + "Satellite")
    assert result["found"] is True
    assert result["kind"] == "class"
    assert STKOBJECTS_PREFIX + "ISTKObject" in result["parents"]


def test_real_file_ambiguous_leaf(real_api_cache):
    result = get_api_details("PolarizationType")
    assert result["found"] is False
    assert _candidate_ids(result) == [
        STKOBJECTS_PREFIX + "PolarizationType",
        "ansys.stk.core.stkrfchannelmodeler.PolarizationType",
    ]
    assert {candidate["kind"] for candidate in result["candidates"]} == {"enumeration"}
    assert all(candidate["summary"] for candidate in result["candidates"])


def test_real_file_unknown_member_candidates(real_api_cache):
    result = get_api_details(STKOBJECTS_PREFIX + "Satellite.propagator_typ")
    assert result["found"] is False
    assert result["candidates"][0]["id"] == STKOBJECTS_PREFIX + "Satellite.propagator_type"
    assert result["candidates"][0]["kind"] == "property"
