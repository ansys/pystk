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

"""Queries on the documentation database."""

from __future__ import annotations

import json
import sqlite3
from typing import Any

from ansys.stk.extensions.api_doc import _schema
from ansys.stk.extensions.api_doc._terms import STOP_WORDS, prepare_query, segment_identifier

_MAX_CANDIDATES = 5
_KIND_RANK = {"class": 0, "enumeration": 1, "property": 2, "method": 2, "enum_member": 3}
_BM25_WEIGHTS = "10.0, 2.0, 2.0, 3.0, 1.0"
_MEMBER_KINDS = ("property", "method", "enum_member")
_HIT_COLUMNS = "records.id, records.kind, records.parent_id, records.summary, records.signature"


def fetch_api_details(
    connection: sqlite3.Connection,
    identifier: str,
    include_members: bool = False,
    member_contains: str | None = None,
) -> dict[str, Any]:
    """Return the documentation of one class, enumeration, property, method, or enumeration value.

    Parameters
    ----------
    connection : sqlite3.Connection
        Connection to the documentation database, with ``sqlite3.Row`` rows.
    identifier : str
        Full dotted id, the end of an id, or a leaf name such as ``Satellite``. Case,
        surrounding whitespace, and a trailing ``()`` or ``.`` are ignored. See
        ``_find_best_matches`` for how several matches are ranked.
    include_members : bool, default: False
        Add ``members`` and, for a class, ``inherited``: see ``_collect_class_members``. For an
        enumeration, ``members`` are its values. Ignored for every other kind.
    member_contains : str, optional
        Words, any of which the name or summary of a member must contain, ignoring case. Setting
        it turns ``include_members`` on, and keeps only the matching members, best first, see
        ``_rank_members``. A class then also searches its inherited members, which have
        ``inherited_from``. Blank text is ignored.

    Returns
    -------
    dict
        The record, with ``"found": True``, when the identifier resolves to one record.
        Otherwise ``{"found": False, "identifier": ..., "candidates": [...]}``, where
        ``candidates`` holds the records that share an ambiguous leaf name, or, for an unknown
        identifier, the likely matches (see ``_suggest_candidates``). Each candidate is
        ``{"id", "kind", "summary"}``.
    """
    identifier = identifier.strip()
    query = (member_contains or "").strip()
    include_members = include_members or bool(query)
    row, matches = _find_record(connection, identifier)
    if row is None:
        if matches:
            candidate_ids = [match["id"] for match in matches]
        else:
            candidate_ids = _suggest_candidates(connection, identifier)
        return {
            "found": False,
            "identifier": identifier,
            "candidates": _describe_candidates(connection, candidate_ids),
        }

    result: dict[str, Any] = {
        "found": True,
        "id": row["id"],
        "kind": row["kind"],
        "summary": row["summary"],
    }
    if row["body"] != row["summary"]:
        result["description"] = row["body"]
    data = json.loads(row["data"])
    kind = row["kind"]
    if kind == "class":
        result.update(_describe_class(connection, row, data, include_members, query))
    elif kind == "enumeration":
        result.update(_describe_enumeration(connection, row, data, include_members, query))
    else:
        result["parent"] = row["parent_id"]
        if kind == "enum_member":
            enumeration = connection.execute("SELECT data FROM records WHERE id = ?", (row["parent_id"],)).fetchone()
            result.update(json.loads(enumeration["data"]))
        elif kind == "method":
            result.update(signature=row["signature"], arguments=data["arguments"], returns=data["returns"])
        elif kind == "property":
            result["signature"] = row["signature"]
    return result


def _describe_class(
    connection: sqlite3.Connection, row: sqlite3.Row, data: dict[str, Any], include_members: bool, query: str
) -> dict[str, Any]:
    """Return the kind-specific keys of a class record.

    Parameters
    ----------
    connection : sqlite3.Connection
        Connection to the documentation database, with ``sqlite3.Row`` rows.
    row : sqlite3.Row
        The class record.
    data : dict
        Decoded ``data`` column of the record: ``parents``, ``provides``, and any links.
    include_members : bool
        Whether to add ``members`` and ``inherited``.
    query : str
        Words that filter and rank the members, or an empty string for no filter.

    Returns
    -------
    dict
        The ``data`` entries, ``available``, and, when requested, ``members`` and ``inherited``.
    """
    description = dict(data)
    members = _collect_class_members(connection, row["id"], data["parents"])
    own = [member for member in members if "inherited_from" not in member]
    inherited: dict[str, int] = {}
    for member in members:
        if "inherited_from" in member:
            inherited[member["inherited_from"]] = inherited.get(member["inherited_from"], 0) + 1
    description["available"] = {"members": len(own), "inherited_members": len(members) - len(own)}
    if include_members:
        listed = _rank_members(members, query) if query else own
        description["members"] = [
            {key: member[key] for key in ("id", "signature", "summary", "inherited_from") if key in member}
            for member in listed
        ]
        description["inherited"] = [{"from": parent_id, "count": count} for parent_id, count in inherited.items()]
    return description


def _describe_enumeration(
    connection: sqlite3.Connection, row: sqlite3.Row, data: dict[str, Any], include_members: bool, query: str
) -> dict[str, Any]:
    """Return the kind-specific keys of an enumeration record.

    Parameters
    ----------
    connection : sqlite3.Connection
        Connection to the documentation database, with ``sqlite3.Row`` rows.
    row : sqlite3.Row
        The enumeration record.
    data : dict
        Decoded ``data`` column of the record: any links.
    include_members : bool
        Whether to add ``members``.
    query : str
        Words that filter and rank the values, or an empty string for no filter.

    Returns
    -------
    dict
        The ``data`` entries, ``available``, and, when requested, ``members``.
    """
    description = dict(data)
    count = connection.execute("SELECT count(*) FROM records WHERE parent_id = ?", (row["id"],)).fetchone()[0]
    description["available"] = {"members": count}
    if include_members:
        values = _fetch_enumeration_values(connection, row["id"])
        if query:
            values = _rank_members(values, query)
        description["members"] = [{key: value[key] for key in ("id", "name", "description")} for value in values]
    return description


def _find_record(connection: sqlite3.Connection, identifier: str) -> tuple[sqlite3.Row | None, list[sqlite3.Row]]:
    """Find the record for an identifier.

    An exact id wins. Otherwise the identifier is matched loosely, see ``_find_best_matches``.

    Parameters
    ----------
    connection : sqlite3.Connection
        Connection to the documentation database, with ``sqlite3.Row`` rows.
    identifier : str
        Full dotted id, or a looser form of it, already stripped of whitespace.

    Returns
    -------
    tuple
        The matching row, or ``None``, and the best matches when there is no single one:
        up to ``_MAX_CANDIDATES`` rows.
    """
    row = connection.execute("SELECT * FROM records WHERE id = ?", (identifier,)).fetchone()
    if row is not None:
        return row, []
    matches = _find_best_matches(connection, identifier)
    if len(matches) == 1:
        return matches[0], []
    return None, matches[:_MAX_CANDIDATES]


def _find_best_matches(connection: sqlite3.Connection, identifier: str) -> list[sqlite3.Row]:
    """Find the records that an identifier that is not an exact id could mean.

    A trailing ``()`` or ``.`` is ignored. The identifier can then be, ignoring case, a full
    id, the end of an id such as ``Satellite.propagator_type``, or a leaf name, including its
    snake_case form. Matches that agree in case come first, then a class, an enumeration, a
    property or method, and an enumeration member. Only the matches of the best rank are kept,
    so ``satellite`` gives the ``Satellite`` class, and a name shared by a class and an
    enumeration gives the class.

    Parameters
    ----------
    connection : sqlite3.Connection
        Connection to the documentation database, with ``sqlite3.Row`` rows.
    identifier : str
        Identifier that is not an exact id.

    Returns
    -------
    list of sqlite3.Row
        The best matches, in the order they were found. Empty when nothing matches, or the
        identifier is not a single word.
    """
    normalized = _normalize_identifier(identifier)
    if not normalized or len(normalized.split()) != 1:
        return []
    rows = _select_identifier_matches(connection, normalized)

    def rank(row: sqlite3.Row) -> tuple[bool, int]:
        return (not _is_case_exact(normalized, row), _KIND_RANK[row["kind"]])

    ranked = sorted(rows, key=rank)
    return [row for row in ranked if rank(row) == rank(ranked[0])]


def _is_case_exact(normalized: str, row: sqlite3.Row) -> bool:
    """Return whether an identifier matches a record without ignoring case.

    Parameters
    ----------
    normalized : str
        Identifier from ``_normalize_identifier``.
    row : sqlite3.Row
        Record with ``id`` and ``title``.

    Returns
    -------
    bool
        ``True`` when the identifier is the id, without the ending of a class and enumeration
        that share a name, the end of that id after a dot, or the leaf name.
    """
    unqualified = _schema.ID_QUALIFIER.sub("", row["id"])
    return normalized in (unqualified, row["title"]) or unqualified.endswith(f".{normalized}")


def _normalize_identifier(identifier: str) -> str:
    """Strip whitespace, then trailing ``()`` and ``.``, from an identifier.

    Parameters
    ----------
    identifier : str
        Identifier as typed.

    Returns
    -------
    str
        The identifier without those endings, such as ``Satellite.reset`` for
        ``Satellite.reset()``.
    """
    normalized = identifier.strip()
    while normalized.endswith(("()", ".")):
        normalized = normalized.removesuffix("()").removesuffix(".").rstrip()
    return normalized


def _select_identifier_matches(
    connection: sqlite3.Connection, normalized: str, record_filter: str = "", record_parameters: list[str] | None = None
) -> list[sqlite3.Row]:
    """Select the records that a normalized identifier matches, ignoring case.

    Parameters
    ----------
    connection : sqlite3.Connection
        Connection to the documentation database, with ``sqlite3.Row`` rows.
    normalized : str
        One word, without trailing ``()`` or ``.``.
    record_filter : str, default: ""
        Condition from ``_make_record_filter``.
    record_parameters : list of str, optional
        Parameters of ``record_filter``.

    Returns
    -------
    list of sqlite3.Row
        First the records whose id is the identifier, with or without the ending of a
        class and enumeration that share a name. Then those whose id ends with
        ``.`` and the identifier. Then, only when the identifier has no dot, those with that
        leaf name or its snake_case form. A dotted identifier never falls back to its leaf,
        so ``Satellite.propagator`` does not resolve to an unrelated ``Propagator`` class.
        Each record appears once.
    """
    names = []
    if "." not in normalized:
        for name in (normalized, _snake(normalized)):
            if name and name.lower() not in names:
                names.append(name.lower())
    queries = [
        (
            "lower(id) IN (?, ?, ?)",
            (normalized.lower(), f"{normalized.lower()}:class", f"{normalized.lower()}:enumeration"),
        ),
        ("lower(id) LIKE ? ESCAPE '\\'", (_like_suffix(normalized),)),
    ]
    queries += [
        ("lower(title) = ? OR lower(id) = ? OR lower(id) LIKE ? ESCAPE '\\'", (name, name, _like_suffix(name)))
        for name in names
    ]
    found: dict[str, sqlite3.Row] = {}
    for condition, parameters in queries:
        statement = f"SELECT * FROM records WHERE ({condition}) {record_filter} ORDER BY id"
        for row in connection.execute(statement, (*parameters, *(record_parameters or []))):
            found.setdefault(row["id"], row)
    return list(found.values())


def _like_suffix(text: str) -> str:
    """Return a ``LIKE`` pattern for the ids that end with ``.`` and a text, ignoring case.

    Parameters
    ----------
    text : str
        Identifier fragment. ``%`` and ``_`` in it match themselves.

    Returns
    -------
    str
        The pattern, using a backslash as the escape character.
    """
    escaped = text.lower().replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
    return "%." + escaped


def _snake(identifier: str) -> str:
    """Return the snake_case form of a dotted or CamelCase name.

    Parameters
    ----------
    identifier : str
        Name to convert.

    Returns
    -------
    str
        The words of the name, as split for the index, joined with underscores.
    """
    return "_".join(segment_identifier(identifier))


def _describe_candidates(connection: sqlite3.Connection, record_ids: list[str]) -> list[dict[str, str]]:
    """Return the kind and summary of each candidate record.

    Parameters
    ----------
    connection : sqlite3.Connection
        Connection to the documentation database, with ``sqlite3.Row`` rows.
    record_ids : list of str
        Ids of the candidate records.

    Returns
    -------
    list of dict
        One ``{"id", "kind", "summary"}`` entry per id, in the order of ``record_ids``.
    """
    if not record_ids:
        return []
    placeholders = ", ".join("?" * len(record_ids))
    rows = connection.execute(f"SELECT id, kind, summary FROM records WHERE id IN ({placeholders})", record_ids)
    by_id = {row["id"]: dict(row) for row in rows}
    return [by_id[record_id] for record_id in record_ids]


def _suggest_candidates(connection: sqlite3.Connection, identifier: str) -> list[str]:
    """Suggest ids for an identifier that matches nothing.

    For ``Class.name``, the members of the class whose leaf name contains ``name`` come first,
    the ones that start with it ahead of the rest. Otherwise the keyword search is used.

    Parameters
    ----------
    connection : sqlite3.Connection
        Connection to the documentation database, with ``sqlite3.Row`` rows.
    identifier : str
        Unknown identifier, already stripped of whitespace.

    Returns
    -------
    list of str
        Up to ``_MAX_CANDIDATES`` ids.
    """
    owner, _, leaf = identifier.rpartition(".")
    parent, _ = _find_record(connection, owner) if owner and leaf else (None, [])
    if parent is not None:
        wanted = leaf.lower()
        ranked = []
        for member in connection.execute("SELECT id, title FROM records WHERE parent_id = ?", (parent["id"],)):
            name = member["title"].lower()
            if name == wanted:
                ranked.append((0, member["id"]))
            elif name.startswith(wanted):
                ranked.append((1, member["id"]))
            elif wanted in name:
                ranked.append((2, member["id"]))
        if ranked:
            return [member_id for _, member_id in sorted(ranked)[:_MAX_CANDIDATES]]
    return [hit["id"] for hit in search_api(connection, [identifier], limit=_MAX_CANDIDATES)]


def _select_class_members(connection: sqlite3.Connection, class_id: str) -> list[dict[str, Any]]:
    """Return the properties, then the methods, defined by a class, each in the API reference order.

    Parameters
    ----------
    connection : sqlite3.Connection
        Connection to the documentation database.
    class_id : str
        Id of the class.

    Returns
    -------
    list of dict
        One ``{"id", "title", "signature", "summary"}`` entry per member.
    """
    rows = connection.execute(
        "SELECT id, title, signature, summary FROM records "
        "WHERE parent_id = ? AND kind IN ('property', 'method') ORDER BY kind = 'method', record_key",
        (class_id,),
    )
    return [dict(row) for row in rows]


def _collect_class_members(connection: sqlite3.Connection, class_id: str, parents: list[str]) -> list[dict[str, Any]]:
    """Return the members a class defines, then the ones it inherits.

    The ancestors are walked breadth first through their ``parents``. A member of an
    ancestor is skipped when the class or a closer ancestor already has a member with the same
    name. A parent that is not in the API reference, and a parent already visited, are skipped.

    Parameters
    ----------
    connection : sqlite3.Connection
        Connection to the documentation database.
    class_id : str
        Id of the class.
    parents : list of str
        Dotted names of the parents of the class, as in the API reference.

    Returns
    -------
    list of dict
        The members as in ``_select_class_members``. Each inherited member also has
        ``inherited_from``, the id of the ancestor that defines it.
    """
    members = _select_class_members(connection, class_id)
    seen = {member["title"] for member in members}
    visited = {class_id}
    queue = list(parents)
    while queue:
        name = queue.pop(0)
        parent = connection.execute(
            "SELECT id, data FROM records WHERE kind = 'class' AND id IN (?, ?)", (name, f"{name}:class")
        ).fetchone()
        if parent is None or parent["id"] in visited:
            continue
        visited.add(parent["id"])
        for member in _select_class_members(connection, parent["id"]):
            if member["title"] not in seen:
                seen.add(member["title"])
                members.append({**member, "inherited_from": parent["id"]})
        queue.extend(json.loads(parent["data"])["parents"])
    return members


def _rank_members(members: list[dict[str, Any]], query: str) -> list[dict[str, Any]]:
    """Keep the members that contain a word of a query, best first.

    A member contains a word when its name or its summary does, ignoring case. Members that
    contain more of the words come first, then those with more words in the name. Ties keep the
    order of ``members``.

    Parameters
    ----------
    members : list of dict
        Members with ``id`` and ``summary``, and ``title`` or ``name``.
    query : str
        Words separated by whitespace.

    Returns
    -------
    list of dict
        The members that contain at least one word.
    """
    words = list(dict.fromkeys(query.casefold().split()))
    ranked = []
    for index, member in enumerate(members):
        name = str(member.get("title", member.get("name"))).casefold()
        summary = str(member["summary"]).casefold()
        in_name = sum(word in name for word in words)
        matched = sum(word in name or word in summary for word in words)
        if matched:
            ranked.append((-matched, -in_name, index, member))
    ranked.sort(key=lambda item: item[:3])
    return [member for *_, member in ranked]


def _fetch_enumeration_values(connection: sqlite3.Connection, parent_id: str) -> list[dict[str, Any]]:
    """Return the values of an enumeration, in the order of the API reference.

    Parameters
    ----------
    connection : sqlite3.Connection
        Connection to the documentation database.
    parent_id : str
        Id of the enumeration.

    Returns
    -------
    list of dict
        One ``{"id", "name", "description", "summary"}`` entry per value.
    """
    rows = connection.execute(
        "SELECT id, title AS name, body AS description, summary FROM records "
        "WHERE parent_id = ? AND kind = 'enum_member' "
        "ORDER BY record_key",
        (parent_id,),
    )
    return [dict(row) for row in rows]


def search_api(
    connection: sqlite3.Connection,
    words: list[str] | str,
    limit: int = 10,
    kinds: list[str] | None = None,
    module: str | None = None,
) -> list[dict[str, Any]]:
    """Search the documentation by keyword.

    Parameters
    ----------
    connection : sqlite3.Connection
        Connection to the documentation database, with ``sqlite3.Row`` rows.
    words : list of str or str
        Words to look for. Identifiers such as ``PropagatorType`` or ``set_propagator_type``
        are split into their words. A record matches when it contains any of the words.
        A single string is searched as one piece of text, so ``"propagator type"`` is the
        same as ``["propagator type"]``. The records the query names come first, before the
        keyword matches, see ``_select_name_matches``: for one word, a full id, the end of an
        id, or a leaf name; for several, the leaf name they spell, such as ``propagator_type``
        for ``propagator type``.
    limit : int, default: 10
        Maximum number of hits.
    kinds : list of str, optional
        Keep only these kinds. ``None`` or an empty list keeps every kind.
    module : str, optional
        Keep only the records whose id contains this dotted segment, ignoring case, such as
        ``stkobjects``. The segment can also be a class name, which keeps the class and its
        members. ``None`` or blank keeps every record. Applies before ``limit``.

    Returns
    -------
    list of dict
        Hits, best first. Each has ``id``, ``kind``, and ``summary``. Properties, methods,
        and values also have ``parent``. Properties and methods also have ``signature``.
        Empty when no word is searchable or ``limit`` is not positive.

    Raises
    ------
    ValueError
        A value in ``kinds`` is not one of the record kinds.
    """
    if isinstance(words, str):
        words = [words]
    kinds = list(kinds or [])
    unknown_kind = [kind for kind in kinds if kind not in _schema.KINDS]
    if unknown_kind:
        raise ValueError(f"Unknown kind {unknown_kind}. Valid kinds: {', '.join(_schema.KINDS)}")
    expression = prepare_query(" ".join(words))
    if not expression or limit <= 0:
        return []

    record_filter, record_parameters = _make_record_filter(kinds, (module or "").strip().lower())
    name_tokens = [token for token in " ".join(words).split() if token.lower() not in STOP_WORDS]
    hits = _select_name_matches(connection, name_tokens, record_filter, record_parameters)[:limit]
    if len(hits) < limit:
        # Ask for enough rows that dropping the ones already found still leaves `limit` hits.
        found = {hit["id"] for hit in hits}
        for hit in _select_text_matches(connection, expression, record_filter, record_parameters, limit + len(found)):
            if hit["id"] not in found:
                hits.append(hit)
    return hits[:limit]


def _make_record_filter(kinds: list[str], module: str) -> tuple[str, list[str]]:
    """Return the SQL condition that keeps only some kinds of record, or the ones of a module.

    Parameters
    ----------
    kinds : list of str
        Kinds to keep. Empty keeps every kind.
    module : str
        Lowercase dotted segment that the id of a record must contain, such as ``stkobjects``,
        ignoring the ``:class`` and ``:enumeration`` endings. Empty keeps every module.

    Returns
    -------
    tuple
        An ``AND ...`` condition for a query on ``records``, and its parameters. Both are
        empty when ``kinds`` and ``module`` are empty.
    """
    conditions = []
    parameters: list[str] = []
    if kinds:
        conditions.append(f"AND records.kind IN ({', '.join('?' * len(kinds))})")
        parameters.extend(kinds)
    if module:
        conditions.append(
            "AND instr('.' || replace(replace(lower(records.id), ':class', ''), ':enumeration', '') || '.', "
            "'.' || ? || '.') > 0"
        )
        parameters.append(module)
    return " ".join(conditions), parameters


def _select_name_matches(
    connection: sqlite3.Connection, tokens: list[str], record_filter: str, record_parameters: list[str]
) -> list[dict[str, Any]]:
    """Return the records that the query names, best first.

    One token is matched like an identifier given to ``fetch_api_details``: a full id, the
    end of an id, or a leaf name, including its snake_case form. Matches that agree in case
    come first. Several tokens match the records whose leaf name they spell, ignoring case,
    joined by underscores or by nothing, so ``propagator type`` names ``propagator_type`` and
    ``PropagatorType``. Then a class comes first, an enumeration, a property or method, and an
    enumeration member.

    Parameters
    ----------
    connection : sqlite3.Connection
        Connection to the documentation database, with ``sqlite3.Row`` rows.
    tokens : list of str
        The query split on whitespace.
    record_filter : str
        Condition from ``_make_record_filter``.
    record_parameters : list of str
        Parameters of ``record_filter``.

    Returns
    -------
    list of dict
        Hits as in ``_make_hit``. Empty when there are no tokens.
    """
    if len(tokens) == 1:
        normalized = _normalize_identifier(tokens[0])
        rows = (
            _select_identifier_matches(connection, normalized, record_filter, record_parameters) if normalized else []
        )
        ranked = sorted(rows, key=lambda row: (not _is_case_exact(normalized, row), _KIND_RANK[row["kind"]]))
    elif tokens:
        rows = connection.execute(
            f"SELECT * FROM records WHERE lower(title) IN (?, ?) {record_filter} ORDER BY id",
            ["_".join(tokens).lower(), "".join(tokens).lower(), *record_parameters],
        )
        ranked = sorted(rows, key=lambda row: _KIND_RANK[row["kind"]])
    else:
        ranked = []
    return [_make_hit(row) for row in ranked]


def _select_text_matches(
    connection: sqlite3.Connection, expression: str, record_filter: str, record_parameters: list[str], limit: int
) -> list[dict[str, Any]]:
    """Return the records that match a full-text expression, best first.

    Parameters
    ----------
    connection : sqlite3.Connection
        Connection to the documentation database.
    expression : str
        FTS5 expression from ``prepare_query``.
    record_filter : str
        Condition from ``_make_record_filter``.
    record_parameters : list of str
        Parameters of ``record_filter``.
    limit : int
        Maximum number of hits.

    Returns
    -------
    list of dict
        Hits ordered by relevance, then id.
    """
    rows = connection.execute(
        f"""
        SELECT {_HIT_COLUMNS}
        FROM records_fts
        JOIN records ON records.record_key = records_fts.rowid
        WHERE records_fts MATCH ? {record_filter}
        ORDER BY bm25(records_fts, {_BM25_WEIGHTS}), records.id
        LIMIT ?
        """,
        [expression, *record_parameters, limit],
    )
    return [_make_hit(row) for row in rows]


def _make_hit(row: sqlite3.Row) -> dict[str, Any]:
    """Return the search hit for one record row.

    Parameters
    ----------
    row : sqlite3.Row
        A row with ``id``, ``kind``, ``parent_id``, ``summary``, and ``signature``.

    Returns
    -------
    dict
        ``id``, ``kind``, and ``summary``, plus ``parent`` for members and ``signature``
        for properties and methods.
    """
    hit = {"id": row["id"], "kind": row["kind"], "summary": row["summary"]}
    if row["kind"] in _MEMBER_KINDS:
        hit["parent"] = row["parent_id"]
    if row["kind"] in ("property", "method"):
        hit["signature"] = row["signature"]
    return hit
