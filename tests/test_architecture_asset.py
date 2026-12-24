"""The hand-maintained architecture asset stays in sync with derived values."""

from __future__ import annotations

from pathlib import Path

import blue_line

REPO = Path(__file__).resolve().parents[1]


def test_architecture_overview_uses_live_registry_counts_and_version():
    svg = (REPO / "docs/assets/architecture-overview.svg").read_text(encoding="utf-8")
    commitment_count = len(blue_line.BLUE_COMMITMENTS)
    tag_family_count = len(blue_line.COMMITMENT_TAG_VOCABULARY)
    assert f"the {commitment_count}-commitment registry" in svg
    assert f"BLUE_COMMITMENTS ({commitment_count} items)" in svg
    assert f"{tag_family_count} commitment tag families" in svg
    assert f"v{blue_line.__version__} · stageless" in svg


def test_readme_alt_text_uses_live_registry_count():
    readme = (REPO / "README.md").read_text(encoding="utf-8")
    commitment_count = len(blue_line.BLUE_COMMITMENTS)
    assert f"{commitment_count}-commitment registry" in readme
