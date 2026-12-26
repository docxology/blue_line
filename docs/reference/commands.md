# Blue Line commands

Run these scripts from the repository root. They handle setup, arguments and
output around the runtime or renderer entry points.

## Inventory

| Script | Purpose | Delegates to | Command |
|--------|---------|--------------|---------|
| `build_figures.py` | Build all declared figures plus the cover plate into `output/figures/` | `blue_line.figures.build_all`, `blue_line.figures.build.build_png` | `uv run python scripts/build_figures.py` |
| `build_api_docs.py` | Generate or verify the AST-derived `docs/api/index.md` reference | `blue_line.api_docs.generate_api_docs`, `write_api_docs`, `api_docs_current` | `uv run python scripts/build_api_docs.py --write` or `--check` |
| `check_registry.py` | Run the registry invariants and print the PASS/FAIL battery | `blue_line.invariants_hold` | `uv run python scripts/check_registry.py` |
| `gen_formalism_ledger.py` | Regenerate `data/formalism_claim_ledger.json` from the live package, or verify it without writing | `blue_line.ledger.write_formalism_ledger`, `check_formalism_ledger` | `uv run python scripts/gen_formalism_ledger.py` or `--check` |
| `read_file_cli.py` | Read one declared commitment file (JSON object on argv, optional `--as-of YYYY-MM-DD`) and print the verdict, intake notes, findings, and signal surfaces as JSON | `blue_line.cli.read_file_main` | `uv run python scripts/read_file_cli.py '{"description": "..."}'` |
| `gen_examples.py` | Read `data/declared_files/` and `data/example_contexts.json` and regenerate envelopes, replay reports and report bindings | `blue_line.examples.write_examples` | `uv run python scripts/gen_examples.py` |
| `check_publication.py` | Check package version and current source DOI agreement across `pyproject.toml`, `CITATION.cff`, manuscript configuration and bibliography, and `.zenodo.json` | `blue_line.publication.check_publication_main` | `uv run python scripts/check_publication.py` |
| `render_manuscript.py` | Hydrate manuscript variables for the pinned renderer | Template rendering APIs | [Clean render procedure](../standalone.md) |
| `build_manuscript_bundle.py` | Package the rendered web tree, figures and PDF after a successful render | `blue_line.publication.build_manuscript_bundle` | `uv run python scripts/build_manuscript_bundle.py` |

The checker compares the current source DOI across local metadata files; it
does not verify external deposit status. Use the [publication procedure](../publication.md)
for external release evidence.
