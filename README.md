# blue_line

**Blue Line v2026.12.29** by Daniel Ari Friedman. [Verified v0.3.2 source archive](https://doi.org/10.5281/zenodo.24124418) · [Publication and citation guide](docs/publication.md)

The verified v0.3.2 source archive and DOI identify the `v0.3.2` tag and
release. The current development tree postdates that tag, so later checkouts
(including this tree) are cited by repository and exact commit until a new
version is released.

A stewardship instrument for maintained commitments: systems, obligations,
and relationships to past work.

`blue_line` is the blue color in the docxology line set. It answers one
question — **What must I keep working?** — by reading a declared file of
commitments against a versioned registry and returning a verdict that
describes declaration coverage of care signals at a review date.

[Documentation](docs/README.md) · [Read a declaration](docs/usage.md) · [Render the manuscript](docs/standalone.md)

![blue_line record-flow architecture: CommitmentFile and CareSignal staged intake, 12-commitment registry, stewardship surface reader and worklist, and MAINTAINED / NEEDS_ATTENTION / STALE / OUTSIDE_SCOPE verdicts and report envelopes](docs/assets/architecture-overview.svg)

## What it is

- A versioned registry of keepable commitments, each with required
  care signals (handover notes, check runs, response logs, cadence
  statements).
- A fail-closed staged intake that sets aside malformed input with notes
  rather than crashing or inventing values.
- An evaluator that returns MAINTAINED / NEEDS_ATTENTION / STALE /
  OUTSIDE_SCOPE, plus per-commitment signal surfaces.
- Deterministic figure builders, a generated formalism ledger, and
  witness-register envelopes prepared for admission.
- Replay reports binding normalized declarations, effective policy and evaluator
  version, plus a declaration-level worklist derived from the same surfaces.

## Scope

MAINTAINED means the steward declared fresh care signals at the review date.
The [claim register](docs/claim_boundaries.md) defines that coverage result
and the evidence required for assertions about actual work or availability.

## Usage

```bash
uv sync --locked
uv run --locked python scripts/read_file_cli.py \
  '{"description":"my repo","tags":["code","docs"],"evidence":["handover_note"]}'
```

Pure standard library at runtime; dev dependencies are pytest, pytest-cov,
and ruff only. The repo installs, tests, checks, builds figures, and renders
with zero sibling line projects present; sibling absence is an explicit
NOT_INSTALLED outcome, never an exception.

The CLI deliberately resolves an omitted `--as-of` to the current local date.
Pass `--as-of YYYY-MM-DD` for replay; only that canonical calendar-date spelling
is accepted. Invalid or noncanonical dates exit with code 2 and stderr only.
Every successful output exposes the resolved date, effective freshness window
and registry identity. Invalid JSON syntax or shape exits with code 2; a
well-formed unmatched declaration returns OUTSIDE_SCOPE.
Labels and dated records must be JSON arrays, never objects, strings or null
containers. Optional `declared_owner`, `declared_next_review` (`YYYY-MM-DD`) and
`source_reference` describe file-level declarations, not verified obligations.

See [the report contract](docs/reports.md) for projection versus replay identity,
schema migration, intake-container policy and envelope eligibility, and
[publication](docs/publication.md) for source-edition citation, historical archive boundaries, and authorized release procedures.

Use the [development guide](docs/development.md) to verify a checkout and
regenerate figures and ledgers.

## The Line Set

The [current Line Set declaration](https://github.com/docxology/line_set/blob/main/src/line_set/registry.py)
identifies the instruments and their colorless cross-line reader. The Witness
Register is a separate companion, not a Line Set instrument. This orientation
does not guarantee local source availability: unavailable sources remain
explicit, never substituted.

- [Black Line](https://github.com/docxology/black_line) — declared practice and evidence-label coverage
- [Golden Line](https://github.com/docxology/golden_line) — the aspiration and horizon registry
- [Red Line](https://github.com/docxology/red_line) — the cognitive-security registry of self-assessments
- [White Line](https://github.com/docxology/white_line) — the absence and omission ledger
- [Silver Line](https://github.com/docxology/silver_line) — the memory-and-succession instrument
- [Violet Line](https://github.com/docxology/violet_line) — affected-party consent ledger
- [Green Line](https://github.com/docxology/green_line) — the capacity-under-development instrument
- [Copper Line](https://github.com/docxology/copper_line) — dimensioned resource use, outstanding commitments, and burden attribution
- [Iron Line](https://github.com/docxology/iron_line) — named-disruption recovery records and recorded exercise-target comparisons
- [The Line Set](https://github.com/docxology/line_set) — the cross-line set reader holding instruments apart
- [The Witness Register](https://github.com/docxology/witness_register) — co-registration without aggregation

Blue remains ongoing care: fresh declared maintenance signals do not calculate
finite resource exposure or compare a disruption exercise with recovery targets.
Copper allocation and Iron recovery findings do not establish consent, grant
permission, or compensate for Red refusals or missing Violet consent. Listing an
instrument is not access to its source or provenance.

## License

Apache License 2.0. See [LICENSE](LICENSE).
