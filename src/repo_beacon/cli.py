
"""Command-line checks for common repository maintenance issues."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

from .dependencies import check_dependencies

REQUIRED_FILES = {
    "README.md": "Add a README explaining what the project does and how to use it.",
    "LICENSE": "Add a license so others know how they may use the project.",
}
RECOMMENDED_FILES = {
    "CONTRIBUTING.md": "Add contribution instructions for prospective contributors.",
    "CODE_OF_CONDUCT.md": "Add a code of conduct for your community.",
}
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def check_repository(repo: Path) -> list[dict[str, str]]:
    """Return findings for the repository at *repo*."""
    findings: list[dict[str, str]] = []
    repo = repo.resolve()

    for filename, advice in REQUIRED_FILES.items():
        if not (repo / filename).is_file():
            findings.append({
                "severity": "error",
                "check": "required-file",
                "message": f"Missing {filename}. {advice}",
            })

    for filename, advice in RECOMMENDED_FILES.items():
        if not (repo / filename).is_file():
            findings.append({
                "severity": "warning",
                "check": "recommended-file",
                "message": f"Missing {filename}. {advice}",
            })

    markdown_files = sorted(repo.rglob("*.md"))
    ignored_dirs = {".git", ".venv", "venv", "node_modules", "__pycache__"}
    markdown_files = [
        p for p in markdown_files
        if not any(part in ignored_dirs for part in p.relative_to(repo).parts)
    ]

    for markdown_file in markdown_files:
        try:
            content = markdown_file.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            findings.append({
                "severity": "warning",
                "check": "markdown-readable",
                "message": f"Could not read {markdown_file.relative_to(repo)} as UTF-8.",
            })
            continue

        for target in LINK_RE.findall(content):
            target = target.strip().split()[0].strip("<>")
            parsed = urlparse(target)
            if parsed.scheme or target.startswith("//") or target.startswith("#"):
                continue
            path_part = target.split("#", 1)[0].split("?", 1)[0]
            if not path_part:
                continue
            linked_path = (markdown_file.parent / path_part).resolve()
            try:
                linked_path.relative_to(repo)
            except ValueError:
                findings.append({
                    "severity": "warning",
                    "check": "link-outside-repository",
                    "message": f"{markdown_file.relative_to(repo)} links outside the repository: {target}",
                })
                continue
            if not linked_path.exists():
                findings.append({
                    "severity": "warning",
                    "check": "broken-link",
                    "message": f"{markdown_file.relative_to(repo)} links to missing path: {target}",
                })

    # Check pinned Python dependencies.
    findings.extend(check_dependencies(repo))

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="repo-beacon",
        description="Check a repository for common maintenance issues.",
    )
    parser.add_argument("path", nargs="?", default=".", help="Repository directory (default: current directory)")
    parser.add_argument("--json", action="store_true", help="Print findings as JSON")
    args = parser.parse_args()

    repo = Path(args.path)
    if not repo.is_dir():
        print(f"Error: {repo} is not a directory.", file=sys.stderr)
        return 2

    findings = check_repository(repo)
    if args.json:
        print(json.dumps({"path": str(repo.resolve()), "findings": findings}, indent=2))
    elif not findings:
        print("RepoBeacon: no issues found. Your basic repository checks look good!")
    else:
        errors = sum(item["severity"] == "error" for item in findings)
        warnings = sum(item["severity"] == "warning" for item in findings)
        print(f"RepoBeacon found {errors} error(s) and {warnings} warning(s):\n")
        for item in findings:
            print(f"[{item['severity'].upper()}] {item['message']}")
    return 1 if any(item["severity"] == "error" for item in findings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
