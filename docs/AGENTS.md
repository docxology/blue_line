# AGENTS.md — `blue_line/docs`

## Scope
- Committed documentation for this standalone repo (GitHub `docxology/blue_line`);
  no dependency on a sibling checkout or a local-only path.
- `claim_boundaries.md` is the register of record for what may and may not be
  claimed; file inventory in `README.md`.

## Layout
- Contract and procedure docs at this level (`reports.md`, `development.md`,
  `publication.md`, `extensibility.md`, `claim_boundaries.md`), plus
  `manuscript/` and `releases/`.
- Technical inventories live in [reference/](reference/README.md). Dated
  implementation and audit records live in [reviews/](reviews/README.md).
- The [API overview](api/README.md) routes callers to the contract owners; the
  [generated API reference](api/index.md) is produced by
  `scripts/build_api_docs.py` (`--write` / `--check`) and must not be hand
  edited. The [asset guide](assets/README.md) inventories tracked illustrations
  and points to the manuscript figure producer.

## Gotchas
- Keep command examples aligned with the [development setup](development.md)
  and [tested entry points](reference/verification.md).
- Do not hardcode derived numbers or digests in prose; they are generated from
  the live package and checked by test.
