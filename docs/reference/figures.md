# figures

Deterministic figure building. Every figure is derived from repo data; no
network access and no sibling-repo reads.

| Module | Contents |
|--------|----------|
| [`specs.py`](../../src/blue_line/figures/specs.py) | Figure IDs, labels, titles and descriptions |
| [`svg.py`](../../src/blue_line/figures/svg.py) | Deterministic SVG emission from derived data |
| [`cover.py`](../../src/blue_line/figures/cover.py) | Source SVG for the title-page motif |
| [`build.py`](../../src/blue_line/figures/build.py) | SVG and registry generation, PNG rasterization and provenance |

Build with `uv run python scripts/build_figures.py`, which writes into
`output/figures/` (gitignored generated output). SVG bytes are reproducible
from the repo. Byte-identical PNG reproduction depends on the rasterizer,
libraries, fonts and environment. Each PNG has an
`output/figures/<figure_id>.provenance.json` sidecar with schema
`blue_line.raster-provenance/1.0`. It records the renderer path, version and
digest, the platform, relevant locale and font settings, and the SVG and PNG
digests. The registry entry links the sidecar through `raster_provenance`.

The current `figure_registry.json` uses metadata schema `2.0`. Each figure
and the repeated cover entry carry authored accessibility text under
`alt_text`. Rasterizing a figure changes its file metadata while preserving
its accessibility text. The separate
[manuscript configuration](../manuscript/config.yaml) sets `paper.cover.alt`
for the rendered title page.

Every publication SVG includes the cover's opaque house-paper canvas.
Its dark labels therefore retain their intended contrast when an SVG or PNG
is embedded in a dark reader. Native rasterization controls exercise both
light and dark reader backgrounds. The
[figure tests](../../tests/test_figures.py) check the SVG and registry bytes,
raster provenance, retained accessibility text and background controls.
