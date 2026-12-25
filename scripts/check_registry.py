"""Thin CLI: run the registry invariants and print the battery."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from blue_line import invariants_hold  # noqa: E402
from blue_line.cli import reject_arguments  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    rejected = reject_arguments("check_registry.py", argv)
    if rejected is not None:
        return rejected
    results = invariants_hold()
    failed = 0
    for name, passed, detail in results:
        mark = "PASS" if passed else "FAIL"
        print(f"{mark}  {name}{'  ' + detail if detail and not passed else ''}")
        failed += 0 if passed else 1
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
