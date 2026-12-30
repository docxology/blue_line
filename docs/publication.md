# Publication and versioned releases

## Source citation and archive objects

For source edition **0.3.2**, cite the [verified Zenodo source ZIP](https://doi.org/10.5281/zenodo.24124418).
The deposit contains `docxology/blue_line-v0.3.2.zip`. Every file matches
the [v0.3.2 Git tag](https://github.com/docxology/blue_line/tree/v0.3.2).
The verified ZIP and DOI identify the `v0.3.2` tag and release, not the current
development tree: the current checkout postdates that tag, so later checkouts
(including the current development tree) must be cited by repository and exact
revision until a new version is released. Do not relabel a later checkout as
the archived v0.3.2 source. A source declaration, GitHub Release, source
archive, and rendered manuscript each have their own publication and
qualification evidence.

The [v0.3.1 archive](https://doi.org/10.5281/zenodo.24069451) is a separate
source ZIP. The [v0.1.0 working paper](https://doi.org/10.5281/zenodo.22833490),
published September 18, 2026, contains one file, `blue_line_combined.pdf`.

For development version 2026.12.29, cite the repository and exact commit.
Use the calendar date for each new development version and a numeric suffix
for a second revision on the same day. Synchronize the package, manifest,
lockfile, citation and manuscript configuration. The manuscript bibliography
continues to cite the archived source. Historical release packets, schema versions and references to another
instrument's version retain their original identities.

Regenerate ledger/manuscript variables, examples/reports and figures; run the full
suite with its coverage floor, lint, type checks, registry, ledger and publication
checks. Follow the [pinned render procedure](standalone.md) in an isolated
Template checkout. Record the engine revision, commands, artifact checksums
and visual inspection. Report any failed engine check in the release packet.
SVG determinism is distinct from PNG determinism: byte-identical PNG reproduction
requires matching renderer, libraries, fonts and environment. Figure builds write
a raster provenance sidecar; it does not certify a fully pinned portable runtime.

Write a dated release packet with current-run gate evidence and a CHANGELOG entry.
Obtain one independent read-only audit of the full diff against the review packet
before tagging. Commit, annotate `vX.Y.Z`, push main and tag with ordinary Git after checking ownership, and verify both remote refs resolve to the release commit.

The owner authorized the November 8, 2026 GitHub Release campaign with the
existing public repositories' Zenodo hooks left active. That is dated authority,
not a receipt for a specific edition or blanket future authorization. For a future
owner-authorized release, inspect authenticated hooks immediately before
publication, retain the authorized integration, and independently verify each
resulting archive's repository, tag, version, and contents. Normal authorized
GitHub Release plus the existing public hook remains allowed. Manual reserve-first
is an alternative for a specifically authorized object, not a universal
prerequisite; a reserved DOI is not a published deposit.

Until its actual record is verified, no new DOI is asserted. Keep previously
verified identifiers assigned to their historical versions. Never guess a DOI
or amend an immutable tag to insert one learned afterward. Without explicit
archive-publication authority, a Zenodo hook or inconclusive hook observation
still blocks a Release object. PyPI publication, disclosure of restricted
material, and new deposit automation for sibling repositories remain
unauthorized.
