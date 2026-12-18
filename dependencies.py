
"""Check pinned Python dependencies against the latest PyPI releases."""

import json
import re
from urllib.error import URLError
from urllib.request import urlopen

from packaging.version import InvalidVersion, Version


def check_dependencies(repo):
    """Return findings for outdated pinned requirements."""
    findings = []
    requirements = repo / "requirements.txt"

    if not requirements.is_file():
        return findings

    for line_number, line in enumerate(
        requirements.read_text(encoding="utf-8").splitlines(), start=1
    ):
        line = line.strip()

        if not line or line.startswith("#") or line.startswith("-"):
            continue

        match = re.match(
            r"^([A-Za-z0-9_.-]+)\s*==\s*([A-Za-z0-9_.+-]+)",
            line,
        )

        if not match:
            continue

        package, installed = match.groups()
        url = f"https://pypi.org/pypi/{package}/json"

        try:
            with urlopen(url, timeout=5) as response:
                data = json.loads(response.read().decode("utf-8"))

            latest = data["info"]["version"]

            if Version(latest) > Version(installed):
                findings.append({
                    "severity": "warning",
                    "check": "outdated-dependency",
                    "message": (
                        f"{package} is outdated: "
                        f"{installed} installed, {latest} latest "
                        f"(requirements.txt line {line_number})."
                    ),
                })

        except (URLError, TimeoutError, KeyError, ValueError, InvalidVersion):
            findings.append({
                "severity": "warning",
                "check": "dependency-check",
                "message": f"Could not check the latest version of {package}.",
            })

    return findings
