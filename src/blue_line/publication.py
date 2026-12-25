"""Local publication checks and artifact packaging; no DOI reservation."""

from __future__ import annotations

import json
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from .version import __version__


def publication_checks(repo: Path) -> tuple[tuple[str, bool, str], ...]:
    results: list[tuple[str, bool, str]] = []
    for filename, pattern in (
        ("pyproject.toml", r'^version = "([^"]+)"$'),
        ("CITATION.cff", r"^version: (\S+)$"),
        ("docs/manuscript/config.yaml", r'^  version: "([^"]+)"$'),
        ("docs/manuscript/references.bib", r"note = \{Version ([^; }]+)"),
    ):
        text = (repo / filename).read_text(encoding="utf-8")
        match = re.search(pattern, text, re.MULTILINE)
        results.append(
            (
                filename,
                match is not None and match[1] == __version__,
                "version consistency",
            )
        )
    zenodo = json.loads((repo / ".zenodo.json").read_text(encoding="utf-8"))
    results.append(
        (".zenodo.json", zenodo.get("version") == __version__, "version consistency")
    )
    results.extend(_doi_checks(repo, zenodo))
    results.extend(_license_checks(repo, zenodo))
    return tuple(results)


def _doi_checks(repo: Path, zenodo: dict[str, object]) -> list[tuple[str, bool, str]]:
    canonical_pattern = re.compile(r"10\.5281/zenodo\.\d+")
    config_text = (repo / "docs/manuscript/config.yaml").read_text(encoding="utf-8")
    archived = re.search(
        r'^  archived_version_doi: "([^"]+)"$', config_text, re.MULTILINE
    )
    status = re.search(r'^  doi_status: "([^"]+)"$', config_text, re.MULTILINE)
    canonical = archived[1] if archived is not None else ""
    valid_canonical = canonical_pattern.fullmatch(canonical) is not None
    results: list[tuple[str, bool, str]] = [
        (
            "docs/manuscript/config.yaml",
            valid_canonical and status is not None and canonical in status[1],
            "doi consistency",
        )
    ]
    citations = (repo / "CITATION.cff").read_text(encoding="utf-8")
    match = re.search(r'^doi: "([^"]+)"$', citations, re.MULTILINE)
    message = re.search(r'^message: "([^"]*)"$', citations, re.MULTILINE)
    results.append(
        (
            "CITATION.cff",
            valid_canonical
            and match is not None
            and match[1] == canonical
            and message is not None
            and canonical in message[1],
            "doi consistency",
        )
    )
    notes = zenodo.get("notes")
    notes_text = notes if isinstance(notes, str) else ""
    results.append(
        (
            ".zenodo.json",
            valid_canonical and canonical in canonical_pattern.findall(notes_text),
            "doi consistency",
        )
    )
    bibliography = (repo / "docs/manuscript/references.bib").read_text(encoding="utf-8")
    match = re.search(r"^\s*doi\s*=\s*\{([^}]+)\}", bibliography, re.MULTILINE)
    results.append(
        (
            "docs/manuscript/references.bib",
            valid_canonical and match is not None and match[1].strip() == canonical,
            "doi consistency",
        )
    )
    return results


def _license_checks(
    repo: Path, zenodo: dict[str, object]
) -> list[tuple[str, bool, str]]:
    canonical = "Apache-2.0"
    results: list[tuple[str, bool, str]] = []
    license_text = (repo / "LICENSE").read_text(encoding="utf-8")
    results.append(
        (
            "LICENSE",
            "Apache License" in license_text and "Version 2.0" in license_text,
            "license text",
        )
    )
    for filename, pattern in (
        ("CITATION.cff", r"^license: (\S+)$"),
        ("docs/manuscript/config.yaml", r'^  license: "([^"]+)"$'),
    ):
        text = (repo / filename).read_text(encoding="utf-8")
        match = re.search(pattern, text, re.MULTILINE)
        results.append(
            (
                filename,
                match is not None and match[1] == canonical,
                "license consistency",
            )
        )
    results.append(
        (
            ".zenodo.json",
            zenodo.get("license") == canonical.lower(),
            "license consistency",
        )
    )
    return results


def check_publication_main(repo: Path) -> int:
    results = publication_checks(repo)
    for name, passed, detail in results:
        print(f"{'PASS' if passed else 'FAIL'}  {name}: {detail}")
    return 0 if all(passed for _, passed, _ in results) else 1


def build_manuscript_bundle(repo: Path) -> Path:
    """Bundle the rendered web tree with its local assets, figures and PDF."""
    pdf = repo / "output/pdf/blue_line_combined.pdf"
    web = repo / "output/web"
    for required in (pdf, web / "index.html"):
        if not required.is_file():
            raise FileNotFoundError(required)
    paths = [pdf] + sorted(p for p in web.rglob("*") if p.is_file())
    paths += sorted(p for p in (repo / "output/figures").glob("*") if p.is_file())
    target = repo / "output" / f"blue_line-v{__version__}-manuscript.zip"
    with ZipFile(target, "w") as archive:
        for path in sorted(paths):
            info = ZipInfo(str(path.relative_to(repo)))
            info.compress_type = ZIP_DEFLATED
            archive.writestr(info, path.read_bytes())
    return target
