from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from blue_line.cli import reject_arguments  # noqa: E402
from blue_line.publication import build_manuscript_bundle  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    rejected = reject_arguments("build_manuscript_bundle.py", argv)
    if rejected is not None:
        return rejected
    print(build_manuscript_bundle(Path(__file__).resolve().parents[1]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
