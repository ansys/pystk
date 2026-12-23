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

"""
PySTK API documentation extension.

Offline keyword search and detailed documentation for the PySTK API.
"""

from __future__ import annotations

from typing import Any

from ansys.stk.extensions.api_doc import _database, _query

__all__ = ["get_api_details", "suggest_api"]


def get_api_details(
    identifier: str, include_members: bool = False, member_contains: str | None = None
) -> dict[str, Any]:
    """Return the documentation of one element of the PySTK API.

    An element is a class, an enumeration, a property, a method, or an enumeration member.

    Parameters
    ----------
    identifier : str
        The name of the element. Use the full id, such as
        ``ansys.stk.core.stkobjects.Satellite``, or a shorter name:

        - A leaf name, such as ``Satellite``, ``satellite``, or ``propagator_type``.
        - The end of an id, such as ``Satellite.propagator_type``.

        A name with a dot must match the end of an id. It never matches only its leaf name.
        The function ignores case, spaces around the text, and a trailing ``()`` or ``.``.

        If several elements match, the function keeps the elements with the best match:

        1. A match in the same case is better than a match in a different case.
        2. A class is better than an enumeration. An enumeration is better than a property
           or a method. A property or a method is better than an enumeration member.

        If more than one element is left, the result has ``candidates``. A class and an
        enumeration can have the same full name. Then their ids end with ``:class`` and
        ``:enumeration``.
    include_members : bool, default: False
        Set to ``True`` to add the members of a class or an enumeration. Other kinds ignore
        this parameter.

        - For a class, ``members`` lists the properties, then the methods, that the class
          defines. Each entry has ``id``, ``signature``, and ``summary``.
        - For a class, ``inherited`` lists each ancestor that gives members. Each entry has
          ``from`` (the id of the ancestor) and ``count`` (the number of members). The count
          does not include a member that the class overrides.
        - For an enumeration, ``members`` lists the values. Each entry has ``id``, ``name``,
          and ``description``.
    member_contains : str, optional
        Words to look for in the members, separated by spaces. When you set this parameter,
        the function also sets ``include_members``. Blank text has no effect.

        - A member is in the list when its name or its summary contains at least one word.
          The function ignores case.
        - Members with more words come first. Then come members with more words in the name.
        - A class also searches its inherited members. Each inherited member has
          ``inherited_from``, the id of the ancestor that defines it.
        - ``inherited`` still counts all inherited members.

    Returns
    -------
    dict
        The result. Read ``found`` first.

        When ``found`` is ``True``, the result has these keys for every kind:

        - ``id``: the full id of the element.
        - ``kind``: ``class``, ``enumeration``, ``property``, ``method``, or ``enum_member``.
        - ``summary``: the first paragraph of the description.
        - ``description``: the complete description. This key is absent when it is the same
          as ``summary``.

        Each kind has more keys:

        - Class: ``parents``, ``provides``, ``available``, ``derived_classes`` (or
          ``implemented_by`` for an interface), ``returned_by``, and ``accepted_by``.
          ``available`` has ``members`` (the number of members that the class defines) and
          ``inherited_members``.
        - Enumeration: ``available`` (with ``members``), ``returned_by``, and ``accepted_by``.
        - Enumeration member: ``parent``, ``returned_by``, and ``accepted_by``.
        - Property: ``parent`` and ``signature``. The signature ends with ``(read-only)`` or
          ``(read-write)``.
        - Method: ``parent``, ``signature``, ``arguments``, and ``returns``.

        ``derived_classes``, ``implemented_by``, ``returned_by``, and ``accepted_by`` are
        absent when they are empty. ``returned_by`` and ``accepted_by`` list the ids of the
        members that return or accept the element.

        When ``found`` is ``False``, the result has ``identifier`` (the text that you gave,
        without surrounding spaces) and ``candidates``. ``candidates`` has up to five entries.
        Each entry has ``id``, ``kind``, and ``summary``. There are two cases:

        - The name matches more than one element. ``candidates`` lists these elements.
        - The name matches no element. ``candidates`` lists the most likely elements. The
          list is empty when there are none.
    """
    return _query.fetch_api_details(_database.get_connection(), identifier, include_members, member_contains)


def suggest_api(
    words: list[str] | str, limit: int = 10, kinds: list[str] | None = None, module: str | None = None
) -> list[dict[str, Any]]:
    """Search the PySTK API documentation by keyword.

    Use this function to find the id of an element. Then give the id to
    ``get_api_details`` to get the complete documentation.

    Parameters
    ----------
    words : list of str or str
        The words to look for. Use a list, such as ``["propagator", "type"]``, or one string,
        such as ``"propagator type"``. Both forms give the same result.

        The function splits an identifier, such as ``PropagatorType``, into words. It
        ignores common words such as ``the`` and ``of``, and the words ``ansys``, ``stk``,
        and ``core``. An element matches when it contains at least one word. An element with
        more words ranks higher.

        The function puts the elements that the words name before all other matches:

        - One word names the elements with that full id, that end of an id (such as
          ``Satellite.propagator_type``), or that leaf name. A leaf name can have the
          CamelCase or the snake_case form. The function ignores case.
        - Several words name the elements with a leaf name that the words spell. The words
          ``propagator type`` spell ``PropagatorType`` and ``propagator_type``.
        - Among these elements, a class comes first, then an enumeration, then a property
          or a method, then an enumeration member.
    limit : int, default: 10
        The maximum number of hits to return.
    kinds : list of str, optional
        Return only elements of these kinds: ``class``, ``enumeration``, ``property``,
        ``method``, or ``enum_member``. ``None`` or an empty list returns all kinds.
    module : str, optional
        Return only elements whose id contains this dotted segment, such as ``stkobjects``.
        The function ignores case. A class name also works. Then the function returns the
        class and its members. ``None`` or blank text has no effect. The filter applies
        before ``limit``.

    Returns
    -------
    list of dict
        The hits, best first. Each hit has these keys:

        - ``id``, ``kind``, and ``summary``, for every hit.
        - ``parent``, for a property, a method, and an enumeration member.
        - ``signature``, for a property and a method.

        The list is empty when no word is searchable or when ``limit`` is zero or less.

    Raises
    ------
    ValueError
        ``kinds`` has a value that is not one of the kinds above.
    """
    return _query.search_api(_database.get_connection(), words, limit, kinds, module)
