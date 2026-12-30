#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Every markdown link must resolve.

Checks, across every tracked `.md` file outside content/:

  * in-page anchors resolve to a heading in the same file
  * relative file links point at something that exists
  * cross-file anchors resolve to a heading in the target file
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


# GitHub's anchor algorithm: lowercase, drop anything but word
# characters, spaces and hyphens, then spaces to hyphens.
def anchor(heading: str) -> str:
    a = heading.strip().lower()
    a = a.replace("`", "")
    a = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", a)  # links keep their text
    a = re.sub(r"<[^>]+>", "", a)  # inline html
    a = re.sub(r"[^\w\s-]", "", a)
    return re.sub(r"\s+", "-", a.strip())


def headings(text: str) -> set[str]:
    return {anchor(m.group(2)) for m in re.finditer(r"^(#{1,6})\s+(.+)$", text, re.M)}


def broken(path: Path, target: str, heads: dict[Path, set[str]]) -> str:
    """What is wrong with one link, or "" when it resolves."""
    if target.startswith(("http://", "https://", "mailto:")):
        return ""
    file_part, _, frag = target.partition("#")
    if not file_part:
        return "" if frag in heads[path] else f"no heading for #{frag}"
    dest = (path.parent / file_part).resolve()
    if not dest.exists():
        return f"{file_part} does not exist"
    if frag and dest in heads and frag not in heads[dest]:
        return f"{file_part} has no heading #{frag}"
    return ""


def main() -> int:
    # content/ holds site addresses, which `ssg audit` checks in the build.
    listed = subprocess.run(
        ["git", "ls-files", "*.md", ":!content"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    files = [ROOT / name for name in listed.splitlines()]
    texts = {p: p.read_text(encoding="utf-8") for p in files}
    heads = {p: headings(t) for p, t in texts.items()}
    problems = [
        f"{path.relative_to(ROOT)}: {fault}"
        for path, text in texts.items()
        for target in re.findall(r"\[[^\]]*\]\(([^)\s]+)\)", text)
        if (fault := broken(path, target, heads))
    ]
    if problems:
        print(f"{len(problems)} broken markdown link(s):")
        for p in problems:
            print(f"  {p}")
        return 1
    print(f"all markdown links resolve ({len(files)} files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
