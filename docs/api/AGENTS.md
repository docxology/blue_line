# API index maintenance

`docs/api/index.md` is generated from the package source by
`scripts/build_api_docs.py` (standard-library AST). Regenerate it with
`uv run --no-sync python scripts/build_api_docs.py --write` after changing
`__all__` in [`src/blue_line/__init__.py`](../../src/blue_line/__init__.py),
module docstrings, public signatures, or script entry points, and verify with
`--check`. Never hand-edit the generated index.

Update the [API overview](README.md) when the public surface or contract owners
change. Keep details with the [technical reference](../reference/README.md) and
link there. Preserve the [claim boundaries](../claim_boundaries.md) when
describing returned records, reports, or envelopes.
