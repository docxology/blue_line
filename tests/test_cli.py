"""The read-file command body in blue_line.cli, exercised directly."""

from __future__ import annotations

import json

import pytest

from blue_line.cli import read_file_main

STALE_PAYLOAD = json.dumps(
    {
        "description": "an aging repo",
        "tags": ["code"],
        "dated_evidence": [{"label": "check_run", "noted_on": "2025-06-01"}],
    }
)


def test_read_file_main_rejects_bad_json(capsys):
    assert read_file_main(["{not json"]) == 2
    captured = capsys.readouterr()
    assert captured.err
    assert not captured.out


@pytest.mark.parametrize(
    ("payload", "field"),
    [
        ('{"tags": ["first"], "tags": ["second"]}', "tags"),
        (
            '{"dated_evidence": [{"label": "check_run", "noted_on": "2025-06-01", '
            '"noted_on": "2026-06-01"}]}',
            "noted_on",
        ),
    ],
)
def test_read_file_main_rejects_duplicate_json_fields(payload, field, capsys):
    assert read_file_main([payload]) == 2
    captured = capsys.readouterr()
    assert f"{field!r}: duplicate JSON field" in captured.err
    assert not captured.out


def test_read_file_main_rejects_missing_as_of_value(capsys):
    assert read_file_main(['{"description": "x"}', "--as-of"]) == 2
    captured = capsys.readouterr()
    assert captured.err
    assert not captured.out


def test_read_file_main_rejects_wrong_arity(capsys):
    assert read_file_main([]) == 2
    captured = capsys.readouterr()
    assert captured.err
    assert not captured.out


def test_read_file_main_prints_reading_json(capsys):
    code = read_file_main([STALE_PAYLOAD, "--as-of", "2026-08-01"])
    assert code == 0
    data = json.loads(capsys.readouterr().out)
    assert data["status"] == "STALE"
    assert isinstance(data["findings"], list)
    assert isinstance(data["surfaces"], list)
