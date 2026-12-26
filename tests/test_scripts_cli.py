"""Thin CLIs run as subprocesses against real data."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from blue_line.figures import FIGURE_SPECS
from blue_line.ledger import build_formalism_ledger
from blue_line.serialization import registry_digest
from blue_line.version import __version__

REPO = Path(__file__).resolve().parents[1]
PY = sys.executable

ZERO_ARGUMENT_SCRIPTS = (
    "build_figures.py",
    "check_registry.py",
    "gen_formalism_ledger.py",
    "gen_examples.py",
    "check_publication.py",
    "build_manuscript_bundle.py",
)


def _run(script: str, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [PY, str(REPO / "scripts" / script), *args],
        capture_output=True,
        text=True,
        timeout=120,
    )


def test_check_registry_cli_passes():
    result = _run("check_registry.py")
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize("script", ZERO_ARGUMENT_SCRIPTS)
def test_zero_argument_scripts_reject_arguments(script):
    result = _run(script, "--unexpected")
    assert result.returncode == 2
    assert "usage:" in result.stderr
    assert script in result.stderr
    assert not result.stdout


def test_read_file_cli_maintained():
    payload = json.dumps(
        {
            "description": "a well-tended repo",
            "tags": ["code", "docs"],
            "evidence": [
                "cadence_statement",
                "check_result",
                "check_run",
                "continuity_note",
                "dependency_review",
                "downstream_list",
                "handover_note",
                "obligation_entry",
                "rerun_result",
                "retirement_note",
                "review_note",
                "run_instructions",
                "status_note",
                "triage_log",
            ],
        }
    )
    result = _run("read_file_cli.py", payload)
    assert result.returncode == 0, result.stderr
    data = json.loads(result.stdout)
    assert data["status"] == "MAINTAINED"


def test_read_file_cli_as_of_override():
    payload = json.dumps(
        {
            "description": "an aging repo",
            "tags": ["code"],
            "dated_evidence": [{"label": "check_run", "noted_on": "2025-06-01"}],
        }
    )
    fresh = _run("read_file_cli.py", payload, "--as-of", "2025-07-01")
    stale = _run("read_file_cli.py", payload, "--as-of", "2026-08-01")
    assert fresh.returncode == 0 and stale.returncode == 0
    # tag "code" matches commitments that need more signals than check_run,
    # so the fresh case is NEEDS_ATTENTION while the stale case flips to STALE.
    assert json.loads(fresh.stdout)["status"] == "NEEDS_ATTENTION"
    assert json.loads(stale.stdout)["status"] == "STALE"


def test_read_file_cli_as_of_missing_value():
    result = _run("read_file_cli.py", '{"description": "x"}', "--as-of")
    assert result.returncode == 2
    assert result.stderr
    assert not result.stdout


def test_read_file_cli_bad_json():
    result = _run("read_file_cli.py", "{not json")
    assert result.returncode == 2


def test_read_file_cli_no_args():
    result = _run("read_file_cli.py")
    assert result.returncode == 2


def _sandbox(tmp_path: Path) -> Path:
    sandbox = tmp_path / "blue_line"
    shutil.copytree(REPO / "src", sandbox / "src")
    shutil.copytree(REPO / "scripts", sandbox / "scripts")
    return sandbox


def test_build_figures_script(tmp_path: Path):
    sandbox = _sandbox(tmp_path)
    result = subprocess.run(
        [PY, str(sandbox / "scripts" / "build_figures.py")],
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert result.returncode == 0, result.stderr
    out = sandbox / "output" / "figures"
    manifest = json.loads((out / "figure_registry.json").read_text())
    assert manifest["registry_digest"] == registry_digest()
    assert {entry["figure_id"] for entry in manifest["figures"]} == {
        spec.figure_id for spec in FIGURE_SPECS
    }
    for entry in manifest["figures"]:
        image = out / entry["filename"]
        assert image.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
        assert image.stat().st_size == entry["bytes"]


def test_gen_ledger_script(tmp_path: Path):
    sandbox = _sandbox(tmp_path)
    result = subprocess.run(
        [PY, str(sandbox / "scripts" / "gen_formalism_ledger.py")],
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert result.returncode == 0, result.stderr
    ledger = sandbox / "data" / "formalism_claim_ledger.json"
    assert json.loads(ledger.read_text()) == (build_formalism_ledger())
    checked = subprocess.run(
        [PY, str(sandbox / "scripts" / "gen_formalism_ledger.py"), "--check"],
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert checked.returncode == 0, checked.stdout + checked.stderr
    assert "current" in checked.stdout
    ledger.write_text("{}", encoding="utf-8")
    stale = subprocess.run(
        [PY, str(sandbox / "scripts" / "gen_formalism_ledger.py"), "--check"],
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert stale.returncode == 1
    assert "stale" in stale.stderr


def test_build_api_docs_script_check_and_rejection():
    checked = _run("build_api_docs.py", "--check")
    assert checked.returncode == 0, checked.stdout + checked.stderr
    assert "current" in checked.stdout
    bad = _run("build_api_docs.py", "--unexpected")
    assert bad.returncode == 2
    assert "usage:" in bad.stderr
    assert not bad.stdout


def test_gen_examples_script(tmp_path: Path):
    sandbox = _sandbox(tmp_path)
    shutil.copytree(
        REPO / "data" / "declared_files", sandbox / "data" / "declared_files"
    )
    shutil.copyfile(
        REPO / "data" / "example_contexts.json",
        sandbox / "data" / "example_contexts.json",
    )
    result = subprocess.run(
        [PY, str(sandbox / "scripts" / "gen_examples.py")],
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert result.returncode == 0, result.stderr
    assert (sandbox / "data" / "envelopes" / "blue_line_worked.json").is_file()


def test_check_publication_script(tmp_path: Path):
    sandbox = _sandbox(tmp_path)
    for name in ("LICENSE", "pyproject.toml", "CITATION.cff", ".zenodo.json"):
        shutil.copyfile(REPO / name, sandbox / name)
    shutil.copytree(REPO / "docs" / "manuscript", sandbox / "docs" / "manuscript")
    result = subprocess.run(
        [PY, str(sandbox / "scripts" / "check_publication.py")],
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_build_manuscript_bundle_script(tmp_path: Path):
    sandbox = _sandbox(tmp_path)
    pdf = sandbox / "output" / "pdf" / "blue_line_combined.pdf"
    pdf.parent.mkdir(parents=True, exist_ok=True)
    pdf.write_bytes(b"%PDF-1.4\n")
    web = sandbox / "output" / "web"
    (web / "assets").mkdir(parents=True, exist_ok=True)
    (web / "index.html").write_text("<html></html>", encoding="utf-8")
    (web / "assets" / "app.js").write_text("// app", encoding="utf-8")
    figures = sandbox / "output" / "figures"
    figures.mkdir(parents=True, exist_ok=True)
    (figures / "blue_registry_map.png").write_bytes(b"\x89PNG\r\n\x1a\n")
    result = subprocess.run(
        [PY, str(sandbox / "scripts" / "build_manuscript_bundle.py")],
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert result.returncode == 0, result.stderr
    archive = sandbox / "output" / f"blue_line-v{__version__}-manuscript.zip"
    assert archive.is_file()


def test_render_manuscript_rejects_missing_template_root(tmp_path: Path):
    result = _run(
        "render_manuscript.py", "--template-root", str(tmp_path / "missing-template")
    )
    assert result.returncode == 2
    assert "template-root" in result.stderr
    assert "Traceback" not in result.stderr
    assert not result.stdout


def test_render_manuscript_rejects_missing_variables(tmp_path: Path):
    sandbox = _sandbox(tmp_path)
    template_root = tmp_path / "template"
    template_root.mkdir()
    result = subprocess.run(
        [
            PY,
            str(sandbox / "scripts" / "render_manuscript.py"),
            "--template-root",
            str(template_root),
        ],
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert result.returncode == 2
    assert "manuscript_variables.json" in result.stderr
    assert "Traceback" not in result.stderr
    assert not result.stdout
