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

"""Command-line interface for the API Reference Extractor."""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys
from typing import TYPE_CHECKING

from . import __version__

if TYPE_CHECKING:
    from .models import TypeInfo


def _build_parser() -> argparse.ArgumentParser:
    """Configure ``argparse`` for ``python -m scripts.api_reference_extractor``."""
    parser = argparse.ArgumentParser(
        prog="python -m scripts.api_reference_extractor",
        description="Extract public API from a Python library into a JSON file.",
        epilog=(
            "examples:\n"
            "  python -m scripts.api_reference_extractor ./src/mylib\n"
            "  python -m scripts.api_reference_extractor -o api.json -e tests/ -e _internal/ ./src/mylib\n"
            "  python -m scripts.api_reference_extractor --summary ./src/mylib\n"
            "  python -m scripts.api_reference_extractor --filter 'pkg\\.internal\\..*' ./src/mylib\n"
            "\n"
            "exit codes:\n"
            "  0  Success\n"
            "  1  Input error (path not found, invalid filter, API reference mismatch)\n"
            "  2  Invalid command-line arguments, or an unexpected runtime failure\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "library_path",
        metavar="LIBRARY_PATH",
        type=Path,
        help="Path to the Python library folder to scan.",
    )
    parser.add_argument(
        "-o",
        "--output",
        metavar="FILE",
        type=Path,
        default=None,
        help="Write JSON to FILE instead of stdout. Missing parent directories are created.",
    )
    parser.add_argument(
        "-e",
        "--exclude",
        metavar="PATTERN",
        action="append",
        default=[],
        help="Glob pattern for files/directories to skip (repeatable).",
    )
    parser.add_argument(
        "--filter",
        metavar="PATTERN",
        action="append",
        default=[],
        help="Regex to exclude matching type names (repeatable, fullmatch semantics).",
    )
    parser.add_argument(
        "--summary",
        action="store_true",
        default=False,
        help="Print a human-readable type summary instead of JSON.",
    )
    parser.add_argument(
        "--check",
        metavar="FILE",
        type=Path,
        default=None,
        help="Regenerate the API JSON and exit 1 if FILE differs. FILE is not modified.",
    )
    parser.add_argument(
        "-V",
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    return parser


def main(argv: list[str] | None = None) -> None:
    """Run the CLI: validate paths, extract the API, then emit JSON or a summary.

    Exits with status 1 for a missing path, an invalid filter, or a failed API
    reference check. Exits with status 2 for invalid command-line arguments and
    unexpected errors.
    """
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.check is not None and (args.output is not None or args.summary):
        print("error: --check cannot be combined with -o or --summary", file=sys.stderr)
        sys.exit(1)

    library_path: Path = args.library_path

    if not library_path.exists():
        print(f"error: path does not exist: {library_path}", file=sys.stderr)
        sys.exit(1)
    if not library_path.is_dir():
        print(f"error: path is not a directory: {library_path}", file=sys.stderr)
        sys.exit(1)

    compiled_filters = _compile_filters(args.filter)

    try:
        from .extractor import extract_api
        from .serializer import serialize

        types = extract_api(
            library_path,
            args.exclude or None,
            filter_patterns=compiled_filters or None,
        )

        if args.summary:
            _print_summary(types)
        else:
            document = serialize(types)
            if args.check is not None:
                _check_api_reference(document, args.check)
            elif args.output is None:
                print(document)
            else:
                args.output.parent.mkdir(parents=True, exist_ok=True)
                args.output.write_text(document, encoding="utf-8", newline="\n")

    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(2)


def _compile_filters(patterns: list[str]) -> list[re.Pattern[str]]:
    """Compile ``--filter`` patterns, exiting 1 on an empty or invalid regex."""
    compiled_filters: list[re.Pattern[str]] = []
    for pattern in patterns:
        if pattern == "":
            print("error: --filter pattern must not be empty", file=sys.stderr)
            sys.exit(1)
        try:
            compiled_filters.append(re.compile(pattern))
        except re.error as exc:
            print(f"error: invalid --filter regex {pattern!r}: {exc}", file=sys.stderr)
            sys.exit(1)
    return compiled_filters


def _check_api_reference(document: str, path: Path) -> None:
    """Exit 1 when ``path`` is missing or its text differs from ``document``."""
    if not path.is_file():
        print(f"error: API reference file does not exist: {path}", file=sys.stderr)
        sys.exit(1)
    if path.read_text(encoding="utf-8") != document:
        print(
            f"error: {path} does not match the extracted API. Regenerate it with the command in the developer guide.",
            file=sys.stderr,
        )
        sys.exit(1)


def _print_summary(types: list[TypeInfo]) -> None:
    """Print a human-readable summary of extracted types."""
    from .models import ClassMembers

    if not types:
        print("No types found.")
        return

    print(f"Found {len(types)} type(s):\n")
    for type_info in types:
        parents_suffix = f" ({', '.join(type_info.parents)})" if type_info.parents else ""
        print(f"  {type_info.type:<13} {type_info.name}{parents_suffix}")
        if isinstance(type_info.members, ClassMembers):
            for prop in type_info.members.properties:
                type_suffix = f" -> {prop.type}" if prop.type else ""
                print(f"    property   {prop.name} [{prop.mode}]{type_suffix}")
            for method in type_info.members.methods:
                arguments = ", ".join(
                    f"{argument.name}: {argument.type}" if argument.type else argument.name
                    for argument in method.arguments
                )
                returns_suffix = f" -> {method.returns}" if method.returns else ""
                print(f"    method     {method.name}({arguments}){returns_suffix}")
        else:
            for value in type_info.members.values:
                print(f"    value      {value.name}")
