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

"""Assign record ids and derive the links between API types from the API reference entries.

Two kinds of links are derived:

- Class relationships: ``derived_classes`` for a class, or ``implemented_by`` for an
  interface.
- Type cross-references: ``returned_by`` and ``accepted_by``, the members that return
  or accept a class or enumeration.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Callable
import re
from typing import Any

_IDENTIFIER = re.compile(r"[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*")


def assign_ids(entries: list[dict[str, Any]]) -> list[str]:
    """Return the record id of each class and enumeration.

    Parameters
    ----------
    entries : list of dict
        Class and enumeration entries of the API reference JSON.

    Returns
    -------
    list of str
        The dotted name of each entry, in the order of ``entries``. When several entries
        share a name, the type is appended, as in ``ansys.stk.core.stkobjects.Name:class``
        and ``ansys.stk.core.stkobjects.Name:enumeration``.
    """
    counts = Counter(entry["name"] for entry in entries)
    return [f"{entry['name']}:{entry['type']}" if counts[entry["name"]] > 1 else entry["name"] for entry in entries]


def compute_links(entries: list[dict[str, Any]]) -> dict[str, dict[str, list[str]]]:
    """Return the non-empty link lists of every class and enumeration.

    Parameters
    ----------
    entries : list of dict
        Class and enumeration entries of the API reference JSON.

    Returns
    -------
    dict
        Entry id, as given by ``assign_ids``, to a dict with any of ``derived_classes``
        (a class that is not an interface), ``implemented_by`` (an interface),
        ``returned_by``, and ``accepted_by``. Empty lists are omitted, and so are entries
        with no links. Each list holds sorted ids.
    """
    ids = assign_ids(entries)
    links: dict[str, dict[str, list[str]]] = {}
    for entry_id, key, linked_ids in _find_relationships(entries, ids) + _find_cross_references(entries, ids):
        if linked_ids:
            links.setdefault(entry_id, {})[key] = linked_ids
    return links


def _is_interface(name: str) -> bool:
    """Return whether the leaf of a dotted name is ``I`` followed by a capital letter.

    Parameters
    ----------
    name : str
        Dotted class name.

    Returns
    -------
    bool
        ``True`` for names such as ``ISTKObject``.
    """
    leaf = name.rpartition(".")[2]
    return leaf[:1] == "I" and leaf[1:2].isupper()


def _find_relationships(entries: list[dict[str, Any]], ids: list[str]) -> list[tuple[str, str, list[str]]]:
    """Find the derived classes of each class and the implementations of each interface.

    Parameters
    ----------
    entries : list of dict
        Class and enumeration entries of the API reference JSON.
    ids : list of str
        The id of each entry.

    Returns
    -------
    list of tuple
        ``(class id, key, ids)`` for each class. The key is ``implemented_by`` for an
        interface, whose ids are every concrete descendant, and ``derived_classes``
        otherwise, whose ids are the direct children.
    """
    class_ids = {
        entry["name"]: entry_id for entry, entry_id in zip(entries, ids, strict=True) if entry["type"] == "class"
    }
    children = {entry["name"]: entry["children"] for entry in entries if entry["type"] == "class"}
    found = []
    for name, direct in children.items():
        if _is_interface(name):
            linked = _collect_implementations(name, children)
            found.append((class_ids[name], "implemented_by", _sort_ids(class_ids[child] for child in linked)))
        else:
            found.append(
                (
                    class_ids[name],
                    "derived_classes",
                    _sort_ids(class_ids[child] for child in direct if child in children),
                )
            )
    return found


def _sort_ids(ids: Any) -> list[str]:
    """Return ids sorted ignoring case.

    Parameters
    ----------
    ids : iterable of str
        Record ids.

    Returns
    -------
    list of str
        The sorted ids.
    """
    return sorted(ids, key=str.casefold)


def _collect_implementations(name: str, children: dict[str, list[str]]) -> set[str]:
    """Collect the classes that are not interfaces among all descendants of a class.

    Parameters
    ----------
    name : str
        Dotted name of the interface.
    children : dict
        Class name to the names of its direct children.

    Returns
    -------
    set of str
        Names of the concrete descendants.
    """
    implementations: set[str] = set()
    visited: set[str] = set()
    pending = [name]
    while pending:
        parent = pending.pop()
        if parent in visited:
            continue
        visited.add(parent)
        for child in children.get(parent, ()):
            if child not in children:
                continue
            if not _is_interface(child):
                implementations.add(child)
            pending.append(child)
    return implementations


def _find_cross_references(entries: list[dict[str, Any]], ids: list[str]) -> list[tuple[str, str, list[str]]]:
    """Find the members that return or accept each class and enumeration.

    A property returns its type, and accepts it when it is writable. A method returns
    its return type and accepts the type of each argument.

    Parameters
    ----------
    entries : list of dict
        Class and enumeration entries of the API reference JSON.
    ids : list of str
        The id of each entry.

    Returns
    -------
    list of tuple
        ``(entry id, key, ids)`` where the key is ``returned_by`` or ``accepted_by``
        and the ids are the sorted member ids.
    """
    resolve = _make_resolver(entries, ids)
    returned: dict[str, set[str]] = {}
    accepted: dict[str, set[str]] = {}
    for entry, entry_id in zip(entries, ids, strict=True):
        if entry["type"] != "class":
            continue
        members = entry["members"]
        for prop in members.get("properties", []):
            member_id = f"{entry_id}.{prop['name']}"
            for target in resolve(prop["type"]):
                returned.setdefault(target, set()).add(member_id)
                if prop["mode"] == "rw":
                    accepted.setdefault(target, set()).add(member_id)
        for method in members.get("methods", []):
            member_id = f"{entry_id}.{method['name']}"
            for target in resolve(method["returns"]):
                returned.setdefault(target, set()).add(member_id)
            for argument in method["arguments"]:
                for target in resolve(argument["type"]):
                    accepted.setdefault(target, set()).add(member_id)
    found = [(target, "returned_by", sorted(member_ids)) for target, member_ids in returned.items()]
    found += [(target, "accepted_by", sorted(member_ids)) for target, member_ids in accepted.items()]
    return found


def _make_resolver(entries: list[dict[str, Any]], ids: list[str]) -> Callable[[str | None], list[str]]:
    """Make a function that finds the entries mentioned by a type annotation.

    Parameters
    ----------
    entries : list of dict
        Class and enumeration entries of the API reference JSON.
    ids : list of str
        The id of each entry.

    Returns
    -------
    Callable
        A function taking an annotation, or ``None``, and returning the ids of the entries
        it mentions. A dotted identifier matches a full name, or a leaf name that only one
        name has. A name shared by a class and an enumeration gives both ids.
    """
    ids_by_name: dict[str, list[str]] = {}
    for entry, entry_id in zip(entries, ids, strict=True):
        ids_by_name.setdefault(entry["name"], []).append(entry_id)
    names_by_leaf: dict[str, list[str]] = {}
    for name in ids_by_name:
        names_by_leaf.setdefault(name.rpartition(".")[2], []).append(name)
    unique_leaf = {leaf: names[0] for leaf, names in names_by_leaf.items() if len(names) == 1}

    def resolve(annotation: str | None) -> list[str]:
        found: list[str] = []
        for token in _IDENTIFIER.findall(annotation or ""):
            name = token if token in ids_by_name else unique_leaf.get(token)
            for entry_id in ids_by_name.get(name, ()):
                if entry_id not in found:
                    found.append(entry_id)
        return found

    return resolve
