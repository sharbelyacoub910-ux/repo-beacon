
import io
import json
from pathlib import Path

from repo_beacon.cli import check_repository


def test_reports_missing_required_files(tmp_path: Path):
    findings = check_repository(tmp_path)
    checks = {item["check"] for item in findings}
    assert "required-file" in checks
    assert "recommended-file" in checks


def test_detects_broken_relative_markdown_link(tmp_path: Path):
    (tmp_path / "README.md").write_text(
        "[Missing](docs/not-here.md)", encoding="utf-8"
    )
    (tmp_path / "LICENSE").write_text("MIT", encoding="utf-8")
    findings = check_repository(tmp_path)
    assert any(item["check"] == "broken-link" for item in findings)


def test_clean_minimum_repository_has_no_findings(tmp_path: Path):
    for filename in (
        "README.md",
        "LICENSE",
        "CONTRIBUTING.md",
        "CODE_OF_CONDUCT.md",
    ):
        (tmp_path / filename).write_text(
            "Example content", encoding="utf-8"
        )
    assert check_repository(tmp_path) == []


def test_detects_outdated_dependency(tmp_path: Path, monkeypatch):
    (tmp_path / "requirements.txt").write_text(
        "requests==2.28.0", encoding="utf-8"
    )

    response_data = {
        "info": {"version": "2.32.0"}
    }

    def fake_urlopen(url, timeout):
        return io.BytesIO(json.dumps(response_data).encode("utf-8"))

    monkeypatch.setattr(
        "repo_beacon.dependencies.urlopen", fake_urlopen
    )

    findings = check_repository(tmp_path)

    assert any(
        item["check"] == "outdated-dependency"
        for item in findings
    )


def test_does_not_flag_up_to_date_dependency(tmp_path: Path, monkeypatch):
    (tmp_path / "requirements.txt").write_text(
        "requests==2.32.0", encoding="utf-8"
    )

    response_data = {
        "info": {"version": "2.32.0"}
    }

    def fake_urlopen(url, timeout):
        return io.BytesIO(json.dumps(response_data).encode("utf-8"))

    monkeypatch.setattr(
        "repo_beacon.dependencies.urlopen", fake_urlopen
    )

    findings = check_repository(tmp_path)

    assert not any(
        item["check"] == "outdated-dependency"
        for item in findings
    )
