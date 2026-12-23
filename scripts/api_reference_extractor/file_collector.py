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

"""Recursive Python file discovery with optional exclusion filtering."""

from __future__ import annotations

from pathlib import Path


def collect_python_files(
    root: Path,
    exclude_patterns: list[str] | None = None,
) -> list[Path]:
    """Discover all .py files under ``root``, sorted by path.

    Paths are compared as case-sensitive, forward-slash strings relative to
    ``root`` so the order is the same on every platform.

    Parameters
    ----------
    root : pathlib.Path
        Directory to scan recursively.
    exclude_patterns : list of str or None
        Optional glob patterns matched against paths relative to ``root``.
        A file is excluded when its relative path matches at least one pattern.

    Returns
    -------
    list of pathlib.Path
        Sorted absolute paths.
    """
    files = sorted(
        (p for p in root.rglob("*.py") if p.is_file()),
        key=lambda p: p.relative_to(root).as_posix(),
    )

    if not exclude_patterns:
        return files

    excluded: set[Path] = set()
    for pattern in exclude_patterns:
        for match in root.glob(pattern):
            if match.is_file():
                excluded.add(match.resolve())
            elif match.is_dir():
                excluded.update(p.resolve() for p in match.rglob("*.py") if p.is_file())

    return [f for f in files if f.resolve() not in excluded]
