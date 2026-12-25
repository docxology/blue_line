from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--template-root", type=Path, required=True)
    parser.add_argument(
        "--prepare-only",
        action="store_true",
        help="Hydrate sources for Template Stage 03.",
    )
    args = parser.parse_args(argv)
    template_root = args.template_root.resolve()
    if not template_root.is_dir():
        print(
            f"error: --template-root is not an existing directory: {template_root}",
            file=sys.stderr,
        )
        return 2
    root = Path(__file__).resolve().parents[1]
    variables_path = root / "output/data/manuscript_variables.json"
    if not variables_path.is_file():
        print(
            f"error: manuscript variables not found at {variables_path}; "
            "run scripts/gen_formalism_ledger.py first",
            file=sys.stderr,
        )
        return 2
    sys.path.insert(0, str(template_root))
    try:
        from infrastructure.rendering.manuscript_injection import (
            write_resolved_manuscript_tree,
        )
        from infrastructure.rendering.pipeline import execute_render_pipeline
    except ImportError as exc:
        print(
            f"error: --template-root does not provide the Template rendering "
            f"package: {template_root} ({exc})",
            file=sys.stderr,
        )
        return 2
    try:
        variables = json.loads(variables_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(
            f"error: could not read manuscript variables at {variables_path}: {exc}",
            file=sys.stderr,
        )
        return 2
    if not isinstance(variables, dict):
        print(
            f"error: manuscript variables at {variables_path} must be a JSON object",
            file=sys.stderr,
        )
        return 2
    write_resolved_manuscript_tree(
        root, {key.upper(): str(value) for key, value in variables.items()}
    )
    if not args.prepare_only:
        raise SystemExit(
            execute_render_pipeline("working/blue_line", repo_root=template_root)
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
