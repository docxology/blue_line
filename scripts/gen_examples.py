from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from blue_line.cli import reject_arguments  # noqa: E402
from blue_line.examples import write_examples  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    rejected = reject_arguments("gen_examples.py", argv)
    if rejected is not None:
        return rejected
    for path in write_examples(Path(__file__).resolve().parents[1]):
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
