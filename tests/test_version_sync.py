"""Package version, license, and repository metadata stay in lockstep."""

from __future__ import annotations

import json
import re
import tomllib
from pathlib import Path

import blue_line

REPO = Path(__file__).resolve().parents[1]


def test_version_matches_pyproject():
    data = tomllib.loads((REPO / "pyproject.toml").read_text(encoding="utf-8"))
    assert data["project"]["version"] == blue_line.__version__


def test_pyproject_uses_pep639_apache_license_and_setuptools_floor():
    data = tomllib.loads((REPO / "pyproject.toml").read_text(encoding="utf-8"))
    project = data["project"]
    assert project["license"] == "Apache-2.0"
    assert project["license-files"] == ["LICENSE"]
    requires = " ".join(data["build-system"]["requires"])
    match = re.search(r"setuptools>=(\d+)", requires)
    assert match is not None and int(match.group(1)) >= 77


def test_license_metadata_and_text_agree():
    citation = (REPO / "CITATION.cff").read_text(encoding="utf-8")
    config = (REPO / "docs/manuscript/config.yaml").read_text(encoding="utf-8")
    zenodo = json.loads((REPO / ".zenodo.json").read_text(encoding="utf-8"))
    license_text = (REPO / "LICENSE").read_text(encoding="utf-8")
    assert re.search(r"^license:\s*Apache-2\.0$", citation, re.MULTILINE)
    assert re.search(r'^  license: "Apache-2\.0"$', config, re.MULTILINE)
    assert zenodo["license"].lower() == "apache-2.0"
    assert "Apache License" in license_text and "Version 2.0" in license_text


def test_codemeta_matches_repository_and_release_metadata():
    codemeta = json.loads((REPO / "codemeta.json").read_text(encoding="utf-8"))
    citation = (REPO / "CITATION.cff").read_text(encoding="utf-8")
    current, archives = citation.split("\nreferences:\n", 1)
    assert not re.search(r"^(doi|date-released):", current, re.MULTILINE)
    archive = archives.split("  - type: software")[1]
    assert '    date-released: "2026-11-09"' in archive
    assert '    version: "0.3.2"' in archive
    assert '    doi: "10.5281/zenodo.24124418"' in archive
    assert codemeta["name"] == "blue_line"
    assert codemeta["version"] == blue_line.__version__
    assert codemeta["codeRepository"] == "https://github.com/docxology/blue_line"
    assert codemeta["license"] == "https://spdx.org/licenses/Apache-2.0"
    assert "datePublished" not in codemeta
    assert codemeta["dateModified"] == blue_line.__version__[:10].replace(".", "-")
    assert "dateCreated" not in codemeta
    assert "Publication and citation guide" not in codemeta["description"]
    assert "Verified" not in codemeta["description"]
    assert "compliance-" not in json.dumps(codemeta).lower()


def test_citation_and_config_declare_current_version():
    citation = (REPO / "CITATION.cff").read_text(encoding="utf-8")
    config = (REPO / "docs/manuscript/config.yaml").read_text(encoding="utf-8")
    assert re.search(
        rf"^version:\s*{re.escape(blue_line.__version__)}$", citation, re.MULTILINE
    )
    assert citation.count(f"version: {blue_line.__version__}") >= 1
    assert f'  version: "{blue_line.__version__}"' in config
    assert "10.5281/zenodo.24124418" in citation


def test_v032_release_note_is_historical_and_not_a_compliance_claim():
    text = (REPO / "docs/releases/v0.3.2.md").read_text(encoding="utf-8")
    assert text.splitlines()[0] == "# v0.3.2 — 2026-11-09"
    assert "Initial repository-standard compliance release" not in text
    assert "2026-12-26" not in text
    assert "10.5281/zenodo.24124418" in text


def test_active_docs_and_metadata_do_not_use_compliance_names():
    active = (
        "README.md",
        "AGENTS.md",
        "CONTRIBUTING.md",
        "CITATION.cff",
        "pyproject.toml",
        "codemeta.json",
        ".zenodo.json",
        "compliance_profile.yaml",
        "docs/README.md",
        "docs/publication.md",
        "docs/verification.md",
        "docs/repository-standard.md",
        "docs/releases/v0.3.2.md",
        "docs/manuscript/README.md",
        "docs/manuscript/config.yaml",
    )
    offenders = [
        path
        for path in active
        if "compliance-" in (REPO / path).read_text(encoding="utf-8").lower()
    ]
    assert offenders == []
