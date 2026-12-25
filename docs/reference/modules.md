# Blue Line runtime modules

Runtime package. Pure standard library, frozen dataclasses, no mocking.

| Module | Contents |
|--------|----------|
| `__init__.py` | Public API re-exports (`blue_line.__all__`) |
| `enums.py` | Verdict, file-status and commitment-kind enumerations |
| `records.py` | Frozen record types for commitments, declared files, readings and surfaces |
| `registry.py` | Versioned commitment registry, tag vocabulary, ID listing |
| `validation.py` | Shared registry shape checks plus optional canonical size/kind policy |
| `intake.py` | Fail-closed staged intake: set-asides with notes, never exceptions or invented values |
| `json_adapter.py` | Strict JSON shape boundary for CLI input |
| `evaluator.py` | Staged evaluation, verdict function, registry invariants |
| `serialization.py` | Canonical serialization and derived digests (registry, reading, context, replay) |
| `report.py` | Versioned replay reports and the declaration worklist |
| `envelope.py` | `line.report-envelope/1.0` construction and eligibility |
| `ledger.py` | Formalism claim ledger derived from the live package |
| [`examples.py`](../../src/blue_line/examples.py) | Reads authored declarations and contexts, then regenerates envelopes, companion reports and bindings under `data/` |
| [`publication.py`](../../src/blue_line/publication.py) | Checks local package version, license and current DOI agreement and packages rendered manuscripts. The [publication procedure](../publication.md) governs external release verification. |
| `cli.py` | Command bodies for the thin `scripts/` entrypoints |
| `version.py` | Package version marker |
| `figures/` | Deterministic figure specs, SVG/PNG builders |

See the [report contract](../reports.md) and [claim register](../claim_boundaries.md)
for behavior. The supporting guides cover [figures](figures.md),
[data](data.md), [envelopes](envelopes.md) and [verification](verification.md).

The [API index](../api/README.md) lists the public exports from
`blue_line.__all__`. Use the [release version rules](../publication.md) when
changing behavior. Replay requires the recorded schema, registry and evaluator
version. Reproduce older reports with the matching evaluator and preserve the
schema identities in archived release packets.
