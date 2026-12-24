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

"""Identifier splitting and search-query preparation.

The SQLite ``porter unicode61`` tokenizer splits on dots and underscores, but not on
case changes. ``CoverageDefinition`` would otherwise be one token, so a query for
``coverage`` would miss it. Used to split names both for the index and for the query.
"""

from __future__ import annotations

import re

__all__ = [
    "STOP_WORDS",
    "prepare_query",
    "segment_identifier",
    "tokenize_query",
]

# Words that match almost every record when a query is an OR of its tokens.
# ``ansys``, ``stk``, and ``core`` are the package prefix on every API id.
STOP_WORDS = frozenset(
    {
        "a",
        "an",
        "and",
        "ansys",
        "are",
        "as",
        "at",
        "be",
        "been",
        "by",
        "core",
        "do",
        "does",
        "for",
        "from",
        "how",
        "in",
        "into",
        "is",
        "it",
        "of",
        "on",
        "or",
        "stk",
        "that",
        "the",
        "this",
        "to",
        "was",
        "were",
        "what",
        "which",
        "with",
    }
)

# Dots and underscores are included so this split agrees with the tokenizer. The extra
# punctuation shows up in snippet association identifiers.
_SEPARATORS = re.compile(r"""[.\-_/\\~|,;:()\[\]{}<>"'`=*&!?+\u2018\u2019\u201c\u201d\s]+""")

# Split before a capital that starts a new word, and between a run of capitals and the
# capitalized word that follows it. Letter-digit compounds stay whole: "J2Perturbation"
# yields "J2" and "Perturbation", while "SGP4" and "3D" each stay whole.
_CASE_BOUNDARY = re.compile(
    r"""
    (?<=[a-z])(?=[A-Z])
    | (?<=[a-zA-Z][0-9])(?=[A-Z])
    | (?<=[A-Z])(?=[A-Z][a-z])
    """,
    re.VERBOSE,
)

_QUERY_TOKEN = re.compile(r"\S+")
_EDGE_PUNCTUATION = re.compile(r"^[^\w\"]+|[^\w\"]+$")


def segment_identifier(identifier: str) -> list[str]:
    """Split an identifier into searchable words.

    Parameters
    ----------
    identifier : str
        Dotted, underscored, or CamelCase name.

    Returns
    -------
    list of str
        Lowercase words in order of first appearance, without duplicates. Single-character
        parts are omitted.

    Examples
    --------
    >>> segment_identifier("CoverageDefinition")
    ['coverage', 'definition']
    """
    parts: list[str] = []
    for chunk in _SEPARATORS.split(identifier):
        for word in _CASE_BOUNDARY.split(chunk):
            lowered = word.lower()
            if len(lowered) > 1 and lowered not in parts:
                parts.append(lowered)
    return parts


def tokenize_query(text: str) -> list[str]:
    """Split a query into searchable words.

    Parameters
    ----------
    text : str
        Raw query text.

    Returns
    -------
    list of str
        Lowercase words from ``segment_identifier``, with stop words removed.
        Dotted and CamelCase names become their separate words. A CamelCase word is
        also kept whole when it is not already one of the parts, so a name such as
        ``PropagatorType`` also matches the single token ``propagatortype``. Empty
        when every word is a stop word or the text is blank.
    """
    tokens: list[str] = []
    for match in _QUERY_TOKEN.finditer(text):
        word = _EDGE_PUNCTUATION.sub("", match.group())
        if not word:
            continue
        parts = segment_identifier(word)
        for token in parts:
            if token in STOP_WORDS or token in tokens:
                continue
            tokens.append(token)
        # A CamelCase word is also kept whole. Dotted and underscored words are already
        # split the way the index splits them, so they are not added again.
        if _SEPARATORS.search(word) is None:
            whole = word.lower()
            if len(whole) > 1 and whole not in STOP_WORDS and whole not in tokens and whole not in parts:
                tokens.append(whole)
    return tokens


def prepare_query(text: str) -> str:
    """Turn a query into an FTS5 ``OR`` expression.

    Parameters
    ----------
    text : str
        Raw query text.

    Returns
    -------
    str
        Quoted tokens joined with ``OR``, with stop words removed. Empty when every token
        is a stop word or the text is blank. A double quote inside a token is doubled so
        FTS5 reads it as part of the token.
    """
    return " OR ".join(_quote(token) for token in tokenize_query(text))


def _quote(token: str) -> str:
    """Return an FTS5 string literal for one token.

    Parameters
    ----------
    token : str
        One lowercase query token.

    Returns
    -------
    str
        The token wrapped in double quotes, with any inner quote doubled.
    """
    return '"' + token.replace('"', '""') + '"'
