#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Run the script tests and fail when their line coverage falls.

    python3 scripts/coverage_gate.py          # tests, report and floor
    python3 scripts/coverage_gate.py --write  # raise the floor

Standard library only: `trace` records the lines of scripts/*.py that the
tests run in this process. The floor in scripts/coverage-floor.json may
only go up, so a script that loses a test fails here.
"""

from __future__ import annotations

import json
import sys
import trace
import unittest
from pathlib import Path
from types import CodeType

ROOT = Path(__file__).resolve().parent.parent
FLOOR = ROOT / "scripts" / "coverage-floor.json"


def executable_lines(code: CodeType) -> set[int]:
    """Every line that holds an instruction, nested functions included."""
    lines = {line for _, _, line in code.co_lines() if line}
    for constant in code.co_consts:
        if isinstance(constant, CodeType):
            lines |= executable_lines(constant)
    return lines


def lines_run_by_tests() -> set[tuple[str, int]]:
    tracer = trace.Trace(count=1, trace=0, ignoredirs=[sys.prefix, sys.base_prefix])
    suite = unittest.defaultTestLoader.discover(str(ROOT / "tests"))
    result = tracer.runfunc(unittest.TextTestRunner().run, suite)
    if not result.wasSuccessful():
        raise SystemExit(1)
    return set(tracer.results().counts)


def percent_covered() -> float:
    """Lines run, out of all executable lines in scripts/, as a percentage."""
    ran = lines_run_by_tests()
    total = covered = 0
    for path in sorted((ROOT / "scripts").glob("*.py")):
        if path == Path(__file__).resolve():
            continue
        lines = executable_lines(
            compile(path.read_text(encoding="utf-8"), str(path), "exec")
        )
        hit = {line for line in lines if (str(path), line) in ran}
        print(f"{len(hit):4}/{len(lines):<4} {path.name}")
        total, covered = total + len(lines), covered + len(hit)
    return round(100 * covered / total, 1)


def main() -> int:
    percent = percent_covered()
    floor = (
        json.loads(FLOOR.read_text(encoding="utf-8"))["lines"]
        if FLOOR.exists()
        else 0.0
    )
    print(f"line coverage: {percent}% (floor {floor}%)")
    if percent < floor:
        return 1
    if "--write" in sys.argv[1:]:
        FLOOR.write_text(json.dumps({"lines": percent}) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
