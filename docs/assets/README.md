# Documentation assets

[Architecture overview](architecture-overview.svg) is a tracked illustration for
the repository documentation. Edit its SVG when the documented runtime flow
changes.

The manuscript's registry map, verdict paths, freshness diagram, and cover are
built from the checked-out Blue Line source by
[`scripts/build_figures.py`](../../scripts/build_figures.py). Follow the
[standalone render procedure](../standalone.md) to produce their PNGs in
`output/figures/` with `rsvg-convert`. Keep the generated `figure_registry.json`
and raster provenance sidecars with the images for validation. The
[figure reference](../reference/figures.md) documents how the builder records
accessibility and raster provenance.

[Documentation index](../README.md)
