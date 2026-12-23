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

from ansys.stk.extensions.api_doc._terms import prepare_query, segment_identifier, tokenize_query


def test_camel_case_is_split():
    assert segment_identifier("CoverageDefinition") == ["coverage", "definition"]


def test_acronym_before_word_is_split():
    assert segment_identifier("STKObject") == ["stk", "object"]


def test_letter_digit_then_capital_is_split():
    assert segment_identifier("J2Perturbation") == ["j2", "perturbation"]


def test_letter_digit_compounds_stay_whole():
    assert segment_identifier("SGP4") == ["sgp4"]
    assert segment_identifier("3D") == ["3d"]


def test_single_character_parts_are_dropped():
    assert segment_identifier("a_b") == []


def test_dotted_and_underscored_ids_are_split():
    assert segment_identifier("stkobjects.Satellite.set_propagator_type") == [
        "stkobjects",
        "satellite",
        "set",
        "propagator",
        "type",
    ]


def test_query_drops_stop_words():
    assert tokenize_query("the Satellite") == ["satellite"]


def test_query_keeps_whole_camel_case_word():
    assert tokenize_query("PropagatorType") == ["propagator", "type", "propagatortype"]


def test_query_of_package_prefix_is_empty():
    assert tokenize_query("ansys stk core") == []


def test_prepare_query_quotes_and_joins_with_or():
    assert prepare_query('say "hi"') == '"say" OR "hi"'


def test_prepare_query_blank_is_empty():
    assert prepare_query("   ") == ""
