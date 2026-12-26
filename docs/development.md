# Development

## Setup

The figure, registry and ledger checks rasterize through `rsvg-convert`, which
is not a Python dependency: install librsvg (`apt-get install librsvg2-bin` on
Debian/Ubuntu, `brew install librsvg` on macOS) so that it is on `PATH`.

```bash
uv sync --locked
uv run --locked pytest tests/ --cov=src --cov-report=term
uv run --locked ruff check src tests scripts
uv run --locked ruff format --check src tests scripts
```

## Layout rules

- Business logic only in `src/blue_line/`. Scripts under `scripts/` are thin
  orchestrators that import from the package.
- Runtime code is pure standard library: `from __future__ import annotations`,
  frozen dataclasses, module docstrings bounding claims.
- No mocking framework. Exercise absent/failing input with plain records and
  real temp dirs; the no-mocks test enforces this lexically.
- Sort before emit. Digests and readings must never depend on dict or set
  iteration order (tested in test_serialization and test_invariants).

## Regenerating derived data

```bash
uv run python scripts/gen_formalism_ledger.py   # data/formalism_claim_ledger.json
uv run python scripts/build_figures.py          # output/figures/
```

`uv run python scripts/gen_examples.py` regenerates envelopes and companion
replay reports under `data/`; tests assert live reproducibility and replay.
The formalism generator also emits manuscript variables under `output/data/`.
After a successful render, `uv run python scripts/build_manuscript_bundle.py`
packages the full web tree (including local font loader and favicon), figures
and PDF. Inspect the extracted bundle before distributing it.

Generate examples, manuscript variables, figures and renderer provenance from
the inspected source revision. [Render the manuscript](standalone.md) before
collecting the current artifacts. Keep each version's evidence and receipts
under [release records](releases/README.md). Use Blue Line source and inputs
cleared for its public release.

## Release process

See [publication.md](publication.md) for the complete release procedure.
The suite, coverage floor, ruff lint and format checks,
`uvx --from basedpyright==1.40.2 basedpyright src/blue_line --level error`,
`scripts/build_api_docs.py --check`, figure/registry/ledger/example
regeneration and publication consistency check are release gates. Runtime
remains pure standard library; the type checker runs as an isolated tool, not a
project dependency.

Generic programming-skill library defaults are adapted to this repository's
standard-library runtime and fixed development dependency contract. Existing
lint settings and Python requirements are preserved.

The type gate checks error-severity diagnostics. The checker's recommended
warning profile also reports dynamic JSON types and deliberate runtime guards
of annotated records; no claim of a warning-free recommended-profile run is made.
