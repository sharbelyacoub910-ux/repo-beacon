from pathlib import Path

from repo_beacon.cli import check_repository


def test_reports_missing_required_files(tmp_path: Path):
    findings = check_repository(tmp_path)
    checks = {item["check"] for item in findings}
    assert "required-file" in checks
    assert "recommended-file" in checks


def test_detects_broken_relative_markdown_link(tmp_path: Path):
    (tmp_path / "README.md").write_text("[Missing](docs/not-here.md)", encoding="utf-8")
    (tmp_path / "LICENSE").write_text("MIT", encoding="utf-8")
    findings = check_repository(tmp_path)
    assert any(item["check"] == "broken-link" for item in findings)


def test_clean_minimum_repository_has_no_findings(tmp_path: Path):
    for filename in ("README.md", "LICENSE", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md"):
        (tmp_path / filename).write_text("Example content", encoding="utf-8")
    assert check_repository(tmp_path) == []
