"""Generate data/formalism_claim_ledger.json from the live package.

Every entry is derived at run time from the registry, the evaluator surface,
and the figure specs. Nothing is hardcoded; the ledger is a projection of
what the package actually exposes, stamped with the registry digest.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from blue_line.cli import reject_arguments  # noqa: E402
from blue_line.ledger import check_formalism_ledger, write_formalism_ledger  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    root = Path(__file__).resolve().parents[1]
    if args == ["--check"]:
        if check_formalism_ledger(root):
            print("data/formalism_claim_ledger.json is current")
            return 0
        print(
            "data/formalism_claim_ledger.json is stale; "
            "run scripts/gen_formalism_ledger.py",
            file=sys.stderr,
        )
        return 1
    rejected = reject_arguments("gen_formalism_ledger.py", args)
    if rejected is not None:
        return rejected
    out = write_formalism_ledger(root)
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
