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

"""Parse Python source with tree-sitter and extract public API types.

:func:`parse_source` is the entry point.  It builds one ``TypeInfo`` per public
module-level class:

- A class is an enumeration when one of its bases is named ``Enum``,
  ``IntEnum``, ``StrEnum``, ``Flag``, or ``IntFlag``.  Its members are its
  public assignments, each described by the string statement that follows it.
- Any other class lists its public methods and properties.  Methods drop their
  ``self`` / ``cls`` argument and take argument descriptions from their
  docstring.  A property (``@property`` or ``@cached_property``) is read-write
  when it has a ``@<name>.setter``, and read-only otherwise.
- Names starting with ``_`` are skipped at every level, and nested classes are
  not traversed.

The module reads top-down: entry point, classes, class members, parameters,
enumerations, docstrings, and finally low-level tree-sitter helpers.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import inspect
import re
from typing import Literal

import docstring_parser
from tree_sitter import Language, Node, Parser
import tree_sitter_python

from .models import (
    ArgumentInfo,
    ClassMembers,
    EnumMembers,
    EnumValueInfo,
    MethodInfo,
    PropertyInfo,
    TypeInfo,
)

_ENUM_BASE_NAMES = frozenset({"Enum", "IntEnum", "StrEnum", "Flag", "IntFlag"})
_PROPERTY_DECORATOR_NAMES = frozenset({"property", "cached_property"})
# Keep the stars in the name so ``*args`` and ``**kwargs`` read as in the signature.
_SPLAT_PARAMETER_TYPES = ("list_splat_pattern", "dictionary_splat_pattern")

_PARSER: Parser | None = None

_STRING_PREFIX_RE = re.compile(r"^[bBuUrRfF]*")


def parse_source(source: str, *, module_prefix: str = "") -> list[TypeInfo]:
    """Parse Python source with tree-sitter and collect public top-level types.

    Emits one ``TypeInfo`` per module-level ``class`` whose name does not start
    with ``_``. Private and dunder classes are skipped. Does not traverse nested
    classes. Members whose name starts with ``_`` are skipped, so constructors
    (``__init__``) are not part of the output.

    Parameters
    ----------
    source : str
        Python source code.
    module_prefix : str
        Dotted prefix prepended to each type name, for example ``"pkg.mod"``.
        The default empty string preserves bare names.

    Returns
    -------
    list of TypeInfo
        Public top-level types, in source order.

    Raises
    ------
    SyntaxError
        If tree-sitter reports a syntax error anywhere in ``source``.
    """
    src = source.encode("utf-8")
    tree = _get_parser().parse(src)
    if tree.root_node.has_error:
        raise SyntaxError("syntax error in source")
    types: list[TypeInfo] = []
    for child in tree.root_node.children:
        if child.type == "class_definition":
            name = _get_field_text(child, "name", src) or ""
            if not _is_public(name):
                continue
            types.append(_parse_class(child, src, module_prefix))
    return types


def _parse_class(class_node: Node, src: bytes, module_prefix: str = "") -> TypeInfo:
    name = _get_field_text(class_node, "name", src) or ""
    if module_prefix:
        name = f"{module_prefix}.{name}"
    parents = _collect_parent_names(class_node, src)
    is_enum = _is_enum_class(parents)
    body = class_node.child_by_field_name("body")

    members: ClassMembers | EnumMembers
    kind: Literal["class", "enumeration"] = "class"
    if body is not None:
        if is_enum:
            members = EnumMembers(values=_parse_enum_values(body, src))
            kind = "enumeration"
        else:
            members = _parse_class_body(body, src)
    else:
        members = ClassMembers(properties=[], methods=[])

    return TypeInfo(
        name=name,
        type=kind,
        parents=parents,
        members=members,
        description=_extract_definition_docstring(class_node, src),
    )


def _collect_parent_names(class_node: Node, src: bytes) -> list[str]:
    superclasses = class_node.child_by_field_name("superclasses")
    if superclasses is None:
        return []
    return [_get_text(part, src) for part in superclasses.children if part.type in ("identifier", "attribute")]


def _is_enum_class(parents: list[str]) -> bool:
    return any(parent.rsplit(".", 1)[-1] in _ENUM_BASE_NAMES for parent in parents)


def _is_public(name: str) -> bool:
    return not name.startswith("_")


@dataclass
class _Property:
    type: str | None = None
    description: str | None = None
    writable: bool = False


@dataclass
class _ClassBody:
    # Dicts keep insertion order, so properties are listed in source order.
    properties: dict[str, _Property] = field(default_factory=dict)
    methods: list[MethodInfo] = field(default_factory=list)


def _parse_class_body(body: Node, src: bytes) -> ClassMembers:
    class_body = _ClassBody()
    for child in body.children:
        if child.type == "decorated_definition":
            _add_decorated(child, src, class_body)
        elif child.type == "function_definition":
            name = _get_field_text(child, "name", src)
            if name:
                _add_method(child, name, src, class_body)
    properties = [
        PropertyInfo(
            name=name,
            mode="rw" if draft.writable else "r",
            type=draft.type,
            description=draft.description,
        )
        for name, draft in class_body.properties.items()
    ]
    return ClassMembers(properties=properties, methods=class_body.methods)


def _add_decorated(decorated: Node, src: bytes, class_body: _ClassBody) -> None:
    """Record a decorated function as a property accessor, a property, or a method.

    ``@<name>.setter`` and ``@<name>.deleter`` register the property if it is
    not known yet, and a setter makes it read-write.  ``@property`` and
    ``@cached_property`` register a property typed by the return annotation.
    The first registration of a property wins.  Anything else is a method.
    """
    function = decorated.child_by_field_name("definition")
    if function is None or function.type != "function_definition":
        return
    name = _get_field_text(function, "name", src)
    if not name:
        return
    decorators = [child for child in decorated.children if child.type == "decorator"]

    accessor = next((a for a in (_find_property_accessor(d, src) for d in decorators) if a is not None), None)
    if accessor is not None:
        property_name, kind = accessor
        if _is_public(property_name):
            draft = class_body.properties.setdefault(property_name, _Property())
            if kind == "setter":
                draft.writable = True
        return

    if any(_is_property_decorator(d, src) for d in decorators):
        if _is_public(name) and name not in class_body.properties:
            class_body.properties[name] = _Property(
                type=_get_field_text(function, "return_type", src),
                description=_extract_definition_docstring(function, src),
            )
        return

    _add_method(function, name, src, class_body)


def _add_method(function: Node, name: str, src: bytes, class_body: _ClassBody) -> None:
    if not _is_public(name):
        return
    parameters = function.child_by_field_name("parameters")
    if parameters is None:
        return
    description = _extract_definition_docstring(function, src)
    arguments = _apply_argument_descriptions(_parse_parameters(parameters, src), description)
    class_body.methods.append(
        MethodInfo(
            name=name,
            arguments=arguments,
            returns=_get_field_text(function, "return_type", src),
            description=description,
        ),
    )


def _is_property_decorator(decorator: Node, src: bytes) -> bool:
    for child in decorator.children:
        target = child.child_by_field_name("function") if child.type == "call" else child
        if target is not None and target.type in ("identifier", "attribute"):
            return _get_text(target, src).rsplit(".", 1)[-1] in _PROPERTY_DECORATOR_NAMES
    return False


def _find_property_accessor(decorator: Node, src: bytes) -> tuple[str, str] | None:
    """Return ``(property_name, accessor)`` for ``@name.setter`` or ``@name.deleter``."""
    for child in decorator.children:
        if child.type != "attribute":
            continue
        base, _, accessor = _get_text(child, src).rpartition(".")
        if base and accessor in ("setter", "deleter"):
            return base.split(".")[-1], accessor
    return None


def _parse_parameters(parameters: Node, src: bytes) -> list[ArgumentInfo]:
    """Return the arguments of a ``parameters`` node, without a leading ``self`` or ``cls``."""
    arguments: list[ArgumentInfo] = []
    for child in parameters.children:
        argument: ArgumentInfo | None = None
        if child.type in ("identifier", *_SPLAT_PARAMETER_TYPES):
            argument = ArgumentInfo(name=_get_text(child, src), type=None)
        elif child.type == "typed_parameter":
            argument = _parse_typed_parameter(child, src)
        elif child.type in ("default_parameter", "typed_default_parameter"):
            argument = _parse_default_parameter(child, src)
        if argument is not None:
            arguments.append(argument)
    if arguments and arguments[0].name in ("self", "cls"):
        arguments = arguments[1:]
    return arguments


def _parse_typed_parameter(node: Node, src: bytes) -> ArgumentInfo | None:
    # ``typed_parameter`` has no ``name`` field; the name may be a splat pattern.
    name_node = next(
        (child for child in node.children if child.type in ("identifier", *_SPLAT_PARAMETER_TYPES)),
        None,
    )
    if name_node is None:
        return None
    return ArgumentInfo(name=_get_text(name_node, src), type=_get_field_text(node, "type", src))


def _parse_default_parameter(node: Node, src: bytes) -> ArgumentInfo | None:
    name_node = node.child_by_field_name("name")
    if name_node is None or name_node.type != "identifier":
        return None
    return ArgumentInfo(name=_get_text(name_node, src), type=_get_field_text(node, "type", src))


def _apply_argument_descriptions(
    arguments: list[ArgumentInfo],
    docstring: str | None,
) -> list[ArgumentInfo]:
    """Match parsed docstring parameter docs to argument names."""
    if not docstring or not arguments:
        return arguments
    descriptions: dict[str, str] = {}
    for param in docstring_parser.parse(docstring).params:
        if param.description:
            descriptions[param.arg_name] = param.description.strip()
    if not descriptions:
        return arguments
    return [
        ArgumentInfo(name=argument.name, type=argument.type, description=descriptions.get(argument.name))
        for argument in arguments
    ]


def _parse_enum_values(body: Node, src: bytes) -> list[EnumValueInfo]:
    values: list[EnumValueInfo] = []
    statements = body.children
    for index, statement in enumerate(statements):
        if statement.type != "expression_statement":
            continue
        for child in statement.children:
            if child.type != "assignment":
                continue
            target = child.children[0]
            if target.type != "identifier":
                continue
            name = _get_text(target, src)
            if not _is_public(name):
                continue
            description: str | None = None
            if index + 1 < len(statements):
                string_node = _find_statement_string(statements[index + 1])
                if string_node is not None:
                    description = _clean_string_literal(string_node, src)
            values.append(EnumValueInfo(name=name, description=description))
    return values


def _extract_definition_docstring(definition: Node, src: bytes) -> str | None:
    """Return the cleaned docstring of a class or function definition."""
    body = definition.child_by_field_name("body")
    return _extract_block_docstring(body, src) if body is not None else None


def _extract_block_docstring(body: Node, src: bytes) -> str | None:
    """Extract and clean the docstring from the first statement of a block.

    Comments are skipped.  Returns ``None`` when the first statement is not a
    string or the docstring is whitespace-only.
    """
    for child in body.children:
        if child.type in ("comment", "newline"):
            continue
        string_node = _find_statement_string(child)
        return _clean_string_literal(string_node, src) if string_node is not None else None
    return None


def _find_statement_string(statement: Node) -> Node | None:
    """Return the ``string`` node of a bare string expression statement."""
    if statement.type != "expression_statement":
        return None
    return next((child for child in statement.children if child.type == "string"), None)


def _clean_string_literal(string_node: Node, src: bytes) -> str | None:
    """Return the cleaned contents of a ``string`` node.

    Strips string prefixes and quote delimiters, then normalises whitespace
    with ``inspect.cleandoc``.  Returns ``None`` when the result is
    whitespace-only.
    """
    raw = _STRING_PREFIX_RE.sub("", _get_text(string_node, src))
    if raw.startswith('"""') or raw.startswith("'''"):
        raw = raw[3:-3]
    elif raw.startswith('"') or raw.startswith("'"):
        raw = raw[1:-1]
    cleaned = inspect.cleandoc(raw)
    return cleaned if cleaned.strip() else None


def _get_parser() -> Parser:
    global _PARSER
    if _PARSER is None:
        _PARSER = Parser(Language(tree_sitter_python.language()))
    return _PARSER


def _get_text(node: Node, src: bytes) -> str:
    return src[node.start_byte : node.end_byte].decode("utf-8")


def _get_field_text(node: Node, field_name: str, src: bytes) -> str | None:
    child = node.child_by_field_name(field_name)
    return _get_text(child, src) if child is not None else None
