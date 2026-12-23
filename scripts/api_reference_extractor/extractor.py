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

"""Collect and parse a library's source files, then link the resulting types.

:func:`extract_api` is the entry point.  It runs these steps in order:

1. Collect the ``.py`` files under the library root and parse each one into
   ``TypeInfo`` models.  Unreadable files and files with syntax errors are
   skipped with a warning.
2. Resolve simple type names in ``parents`` and member annotations to fully
   qualified names, where the name is unambiguous.
3. Fill in each type's ``children`` (types that list it as a parent) and
   ``provides`` (types named in its method return and property annotations).
4. Optionally remove types matching the filter patterns, along with every
   reference to them.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import replace
from pathlib import Path
import re
import sys
import time

from .file_collector import collect_python_files
from .models import (
    ArgumentInfo,
    ClassMembers,
    EnumMembers,
    MethodInfo,
    PropertyInfo,
    TypeInfo,
)
from .parser import parse_source

_PROGRESS_THRESHOLD_SECONDS = 1.0
# Bases that describe implementation mechanics rather than the public hierarchy.
_IGNORED_PARENT_NAMES = frozenset({"object", "SupportsDeleteCallback"})
# An identifier that is not part of a dotted name.
_STANDALONE_IDENTIFIER_RE = re.compile(r"(?<!\.)([A-Za-z_]\w*)(?!\s*\.)")
_DOTTED_NAME_RE = re.compile(r"[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*")


def extract_api(
    library_path: Path,
    exclude_patterns: list[str] | None = None,
    *,
    filter_patterns: list[re.Pattern[str]] | None = None,
) -> list[TypeInfo]:
    """Scan a library directory and merge ``TypeInfo`` from every ``.py`` file.

    Files tree-sitter reports as syntactically invalid are skipped with a stderr
    warning; otherwise results from all parsed files are concatenated.

    Parameters
    ----------
    library_path : pathlib.Path
        Root of the tree to scan, typically the package source root.
    exclude_patterns : list of str or None
        Optional globs relative to ``library_path``. Forwarded to
        :func:`api_reference_extractor.file_collector.collect_python_files`.
    filter_patterns : list of re.Pattern or None
        Optional compiled regexes. Types whose fully qualified name matches
        any pattern, using ``fullmatch``, are removed from the output.

    Returns
    -------
    list of TypeInfo
        All extracted types from successfully parsed files, in discovery order.
    """
    files = collect_python_files(library_path, exclude_patterns)
    types: list[TypeInfo] = []
    total = len(files)
    start = time.perf_counter()
    progress_shown = False

    for index, filepath in enumerate(files, 1):
        elapsed = time.perf_counter() - start
        if elapsed > _PROGRESS_THRESHOLD_SECONDS and total > 1:
            print(
                f"\rProcessing {index}/{total}...",
                end="",
                file=sys.stderr,
                flush=True,
            )
            progress_shown = True

        try:
            source = filepath.read_text(encoding="utf-8")
        except OSError as exc:
            _warn(filepath, f"cannot read file ({exc})")
            continue

        prefix = compute_module_prefix(filepath, library_path)
        try:
            new_types = parse_source(source, module_prefix=prefix)
        except SyntaxError:
            _warn(filepath, "skipped (syntax error in source)")
            continue
        types.extend(new_types)

    if progress_shown:
        print(file=sys.stderr)

    resolved_types = _resolve_cross_references(types)
    resolved_types_with_children = _compute_children(resolved_types)
    resolved_types_with_children_and_provides = _compute_provides(resolved_types_with_children)

    if filter_patterns:
        return _apply_type_filters(resolved_types_with_children_and_provides, filter_patterns)

    return resolved_types_with_children_and_provides


def compute_module_prefix(filepath: Path, root: Path) -> str:
    """Derive the dotted module prefix from a file's position relative to *root*.

    For ``__init__.py`` the prefix is the dotted directory path (the
    ``__init__`` segment is dropped).  For regular ``.py`` files the file stem
    is included.  Returns an empty string when the file is ``<root>/__init__.py``.
    """
    relative_path = filepath.relative_to(root).with_suffix("")
    parts = [part for part in relative_path.parts if part != "__init__"]
    return ".".join(parts)


def _warn(filepath: Path, context: str) -> None:
    """Emit a structured warning to stderr."""
    print(f"WARNING: {filepath}: {context}", file=sys.stderr)


def _resolve_cross_references(types: list[TypeInfo]) -> list[TypeInfo]:
    """Replace simple-name references with qualified names where unambiguous.

    Builds a map of ``simple_name -> [qualified_name, ...]`` from the extracted
    types, then walks every type's ``parents``, method ``returns`` / argument
    ``type``, and property ``type`` fields.  A reference is replaced only when
    the simple name maps to exactly one qualified name and the reference is not
    already dotted.  Parents named ``object`` or ``SupportsDeleteCallback`` are
    dropped before resolution.
    """
    simple_to_qualified: dict[str, list[str]] = {}
    for type_info in types:
        simple_name = type_info.name.rsplit(".", 1)[-1]
        simple_to_qualified.setdefault(simple_name, []).append(type_info.name)

    def _resolve(annotation: str | None) -> str | None:
        return _resolve_annotation(annotation, simple_to_qualified)

    return [
        replace(
            type_info,
            parents=[_resolve(parent) or parent for parent in type_info.parents if not _is_ignored_parent(parent)],
            members=_map_annotations(type_info.members, _resolve),
        )
        for type_info in types
    ]


def _resolve_annotation(
    annotation: str | None,
    simple_to_qualified: dict[str, list[str]],
) -> str | None:
    """Resolve type-name tokens within an annotation string.

    Each Python identifier token that maps to exactly one scanned type is
    replaced with its fully qualified name.  Dotted names, ambiguous names,
    and unrecognized names are left as-is.

    Quoted forward references (the entire string wrapped in double quotes)
    are stripped of quotes before resolution.  If any token is resolved the
    result is returned without quotes; if nothing changed the original
    quoted string is returned as-is.

    Parameters
    ----------
    annotation : str or None
        The annotation string, or ``None``.
    simple_to_qualified : dict
        Map of simple name to a list of qualified candidates.

    Returns
    -------
    str or None
        The annotation with resolved tokens, or ``None`` if *annotation* was ``None``.
    """
    if annotation is None:
        return None

    quoted = annotation.startswith('"') and annotation.endswith('"')
    text = annotation[1:-1] if quoted else annotation

    def _replace(match: re.Match[str]) -> str:
        token = match.group(1)
        candidates = simple_to_qualified.get(token)
        if candidates and len(candidates) == 1:
            return candidates[0]
        return token

    resolved = _STANDALONE_IDENTIFIER_RE.sub(_replace, text)
    if quoted:
        return resolved if resolved != text else annotation
    return resolved


def _is_ignored_parent(name: str) -> bool:
    """Return whether *name* is a base that should be omitted from ``parents``."""
    return name.rsplit(".", 1)[-1] in _IGNORED_PARENT_NAMES


def _map_annotations(
    members: ClassMembers | EnumMembers,
    transform: Callable[[str | None], str | None],
) -> ClassMembers | EnumMembers:
    """Return a copy of *members* with *transform* applied to every type annotation.

    *transform* is applied to method ``returns``, argument ``type``, and
    property ``type`` values.  ``EnumMembers`` have no annotations and are
    returned unchanged.
    """
    if isinstance(members, EnumMembers):
        return members
    methods = [
        MethodInfo(
            name=method.name,
            arguments=[
                ArgumentInfo(
                    name=argument.name,
                    type=transform(argument.type),
                    description=argument.description,
                )
                for argument in method.arguments
            ],
            returns=transform(method.returns),
            description=method.description,
        )
        for method in members.methods
    ]
    properties = [
        PropertyInfo(
            name=prop.name,
            mode=prop.mode,
            type=transform(prop.type),
            description=prop.description,
        )
        for prop in members.properties
    ]
    return ClassMembers(properties=properties, methods=methods)


def _compute_children(types: list[TypeInfo]) -> list[TypeInfo]:
    """Populate the ``children`` field on each type from resolved parent lists.

    Builds an inverse map of ``parent_name -> sorted [child_names]``, then
    rebuilds each ``TypeInfo`` with the ``children`` field set.  Only exact
    matches against a type's fully qualified ``name`` are counted.
    """
    children_by_parent: dict[str, list[str]] = {}
    for type_info in types:
        for parent in type_info.parents:
            children_by_parent.setdefault(parent, []).append(type_info.name)

    return [replace(type_info, children=sorted(children_by_parent.get(type_info.name, []))) for type_info in types]


def _compute_provides(types: list[TypeInfo]) -> list[TypeInfo]:
    """Populate the ``provides`` field on each type from its member annotations.

    Scans method ``returns`` and property ``type`` annotations for tokens that
    match fully qualified names of scanned types.  Each type is rebuilt with a
    sorted, deduplicated ``provides`` list.
    """
    known_names = {type_info.name for type_info in types}
    return [replace(type_info, provides=_find_provided_types(type_info.members, known_names)) for type_info in types]


def _find_provided_types(members: ClassMembers | EnumMembers, known_names: set[str]) -> list[str]:
    if isinstance(members, EnumMembers):
        return []
    annotations = [method.returns for method in members.methods] + [prop.type for prop in members.properties]
    provided: set[str] = set()
    for annotation in annotations:
        if annotation:
            provided.update(name for name in _DOTTED_NAME_RE.findall(annotation) if name in known_names)
    return sorted(provided)


def _apply_type_filters(
    types: list[TypeInfo],
    patterns: list[re.Pattern[str]],
) -> list[TypeInfo]:
    """Remove types whose fully qualified name matches any *pattern* (fullmatch).

    Also strips filtered names from ``parents``, ``children``, and ``provides``
    lists of remaining types, and clears annotations that name a filtered type.
    """
    if not patterns:
        return types

    filtered_names = {
        type_info.name for type_info in types if any(pattern.fullmatch(type_info.name) for pattern in patterns)
    }
    if not filtered_names:
        return types

    def _clean_annotation(annotation: str | None) -> str | None:
        if annotation is None:
            return None
        if any(name in filtered_names for name in _DOTTED_NAME_RE.findall(annotation)):
            return None
        return annotation

    return [
        replace(
            type_info,
            parents=[name for name in type_info.parents if name not in filtered_names],
            members=_map_annotations(type_info.members, _clean_annotation),
            children=[name for name in type_info.children if name not in filtered_names],
            provides=[name for name in type_info.provides if name not in filtered_names],
        )
        for type_info in types
        if type_info.name not in filtered_names
    ]
