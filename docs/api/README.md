# Blue Line API index

Blue Line exposes a standard-library Python package and a local command-line
reader for declared stewardship commitments. Review the
[claim boundaries](../claim_boundaries.md) before interpreting a result.

The complete generated reference — every public export with its defining
module and signature, every runtime module, and the script/CLI entry points — is
in the [API reference index](index.md). It is generated from the package source
with the standard-library AST by
[`scripts/build_api_docs.py`](../../scripts/build_api_docs.py)
(`--write` / `--check`); do not edit it by hand.

## Public Python package

The export list in [`blue_line.__all__`](../../src/blue_line/__init__.py) defines
the top-level package surface. The owning modules and guides describe each
contract.

| Surface | Public exports | Reference |
| --- | --- | --- |
| Declarations and readings | `Commitment`, `CommitmentFile`, `CommitmentFinding`, `CommitmentKind`, `EvaluationContext`, `FileStatus`, `StewardshipReading`, `StewardshipStatus`, `CareSignal`, `SignalSurfaces`, `read_file`, `read_with_surfaces` | [Report contracts](../reports.md) and [runtime module map](../reference/modules.md) |
| Registry and stable representations | `BLUE_COMMITMENTS`, `COMMITMENT_TAG_VOCABULARY`, `registry_ids`, `validate_registry`, `invariants_hold`, `canonical_reading`, `canonical_registry`, `reading_digest`, `registry_digest`, `context_digest`, `replay_digest` | [Registry extension](../extensibility.md) and [runtime module map](../reference/modules.md) |
| Replay, worklists, and envelopes | `build_report`, `replay_report`, `stewardship_worklist`, `build_envelope`, `envelope_matches_reading`, `envelope_digest`, `EnvelopeEligibilityError`, `BLUE_LINE_ID`, `ENVELOPE_SCHEMA`, `SCOPE_AND_NONCLAIMS` | [Reports and replay](../reports.md) and [envelope bindings](../reference/envelopes.md) |
| Figure generation and package version | `FIGURE_SPECS`, `FigureSpec`, `figure_ids`, `build_all`, `__version__` | [Figure contract](../reference/figures.md) and [publication procedure](../publication.md) |

## CLI and internal entry points

- The [declaration reader](../usage.md) covers the JSON input, review date,
  output, and exit behavior of `scripts/read_file_cli.py`.
- The [command inventory](../reference/commands.md) names the entry points that
  build figures, check the registry, derive ledgers, generate examples, build
  or verify API docs, prepare manuscripts, and package release artifacts.
- The [runtime module map](../reference/modules.md) locates internal intake,
  validation, serialization, and publication implementations. The
  [data inventory](../reference/data.md) tracks committed and generated inputs.
- The [verification guide](../reference/verification.md) maps the tests to the
  package behavior and native subprocess boundaries.

[Documentation index](../README.md) · [Complete API reference](index.md)
