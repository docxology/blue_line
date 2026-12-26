# Verification — blue_line

Run these checks from a clean checkout after `uv sync --locked`, with
`rsvg-convert` installed on `PATH` (the figure builder and raster regressions
require it).

```bash
uv run --locked pytest tests/ --cov=src --cov-report=term
uv run --locked ruff check src tests scripts
uv run --locked ruff format --check src tests scripts
uvx --from basedpyright==1.40.2 basedpyright src/blue_line --level error
uv lock --check
uv run --locked python scripts/build_api_docs.py --check
uv run --locked python scripts/gen_formalism_ledger.py --check
uv run --locked python scripts/check_registry.py
uv run --locked python scripts/check_publication.py
uv run --locked python scripts/build_figures.py
```

| Surface | Verified by |
| --- | --- |
| Tests | `uv run --locked pytest tests/ --cov=src --cov-report=term` enforces the configured coverage floor |
| Lint and formatting | `ruff check` and `ruff format --check` over `src tests scripts` |
| Types | `basedpyright src/blue_line --level error`; CI gates zero errors while surfacing advisory warnings |
| Lockfile | `uv lock --check` |
| API reference | `scripts/build_api_docs.py --check` and `tests/test_api_docs.py` verify the generated `docs/api/index.md` covers every public export and script entry point |
| Version and metadata | `tests/test_version_sync.py` checks package, pyproject, CITATION, CodeMeta, license, and release-date parity; `scripts/check_publication.py` checks version, license, and current DOI agreement |
| Manuscript sources | `tests/test_figures.py` and `tests/test_ledger.py` check that files listed in `docs/manuscript/config.yaml` exist, are non-empty, contain no unresolved placeholders, and resolve their figure links to declared targets under `output/figures/`; the root template token is supplied by `output/data/manuscript_variables.json` |
| Documentation | `tests/test_docs_links.py` checks that local links resolve, that the documentation index lists every maintained docs page once, and that links into `output/figures/` are declared generated targets |
| Derived artifacts | `scripts/gen_formalism_ledger.py --check`, `scripts/check_registry.py`, and the ledger/report/example tests re-derive committed data from the live package |
| Full manuscript render | The pinned Template procedure in [standalone.md](standalone.md), which requires a separate Template checkout and Pandoc/XeLaTeX; it is not part of the clean-checkout unit run |

## Expected results

Tests pass and the repository satisfies the required checks of
`docs/repository-standard.md`. Figure links under `output/figures/` are
generated build artifacts intentionally absent from a clean checkout: run
`scripts/build_figures.py` before rendering or inspecting rendered figures.
Record the exact output when changing results, figures, or manuscript claims.
