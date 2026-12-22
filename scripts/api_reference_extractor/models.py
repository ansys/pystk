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

"""Immutable dataclasses for extracted public classes, enums, methods, and parameters."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal


@dataclass(frozen=True)
class ArgumentInfo:
    """Formal parameter on a method: name, optional annotation, and optional description."""

    name: str
    type: str | None
    description: str | None = None

    def __post_init__(self) -> None:
        """Perform post-initialization processing and calculations."""
        if not self.name:
            raise ValueError("ArgumentInfo.name must not be empty")


@dataclass(frozen=True)
class MethodInfo:
    """Public instance or class method with arguments, optional return type, and docstring."""

    name: str
    arguments: list[ArgumentInfo]
    returns: str | None
    description: str | None = None

    def __post_init__(self) -> None:
        """Perform post-initialization processing and calculations."""
        if self.name.startswith("_"):
            raise ValueError(f"MethodInfo.name must not start with '_': {self.name!r}")


@dataclass(frozen=True)
class PropertyInfo:
    """Public ``@property`` with access mode, optional type annotation, and docstring.

    Attributes
    ----------
    name : str
        Property name. Must not start with ``_``.
    mode : {"r", "rw"}
        ``"r"`` for read-only, ``"rw"`` if a setter exists.
    type : str or None
        Return-type annotation from the getter as source text, or ``None``
        when the getter has no annotation.
    description : str or None
        Docstring text from the getter, or ``None`` when absent.
    """

    name: str
    mode: Literal["r", "rw"]
    type: str | None
    description: str | None = None

    def __post_init__(self) -> None:
        """Perform post-initialization processing and calculations."""
        if self.name.startswith("_"):
            raise ValueError(f"PropertyInfo.name must not start with '_': {self.name!r}")
        if self.mode not in ("r", "rw"):
            raise ValueError(f"PropertyInfo.mode must be 'r' or 'rw', got {self.mode!r}")


@dataclass(frozen=True)
class ClassMembers:
    """Aggregated public properties and methods for a class ``TypeInfo``."""

    properties: list[PropertyInfo]
    methods: list[MethodInfo]


@dataclass(frozen=True)
class EnumValueInfo:
    """A single public enum member with its name and optional inline docstring.

    Attributes
    ----------
    name : str
        Enum member name. Must not be empty or start with ``_``.
    description : str or None
        Inline docstring text following the assignment, or ``None``.
    """

    name: str
    description: str | None = None

    def __post_init__(self) -> None:
        """Perform post-initialization processing and calculations."""
        if not self.name:
            raise ValueError("EnumValueInfo.name must not be empty")
        if self.name.startswith("_"):
            raise ValueError(f"EnumValueInfo.name must not start with '_': {self.name!r}")


@dataclass(frozen=True)
class EnumMembers:
    """Public enum member values for an enumeration ``TypeInfo``."""

    values: list[EnumValueInfo]

    def __post_init__(self) -> None:
        """Perform post-initialization processing and calculations."""
        for v in self.values:
            if v.name.startswith("_"):
                raise ValueError(f"EnumMembers value must not start with '_': {v.name!r}")


@dataclass(frozen=True)
class TypeInfo:
    """One top-level public class or enum from a module, with parents and members."""

    name: str
    type: Literal["class", "enumeration"]
    parents: list[str]
    members: ClassMembers | EnumMembers
    description: str | None = None
    children: list[str] = field(default_factory=list)
    provides: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        """Perform post-initialization processing and calculations."""
        if not self.name:
            raise ValueError("TypeInfo.name must not be empty")
        if self.type == "class" and not isinstance(self.members, ClassMembers):
            raise ValueError("TypeInfo with type='class' requires ClassMembers")
        if self.type == "enumeration" and not isinstance(self.members, EnumMembers):
            raise ValueError("TypeInfo with type='enumeration' requires EnumMembers")
