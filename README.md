# RepoBeacon

**A lightweight command-line tool for checking the health and maintenance of software repositories.**

RepoBeacon helps maintainers identify common repository maintenance issues before they become frustrating for contributors. It provides simple checks for repository documentation, Markdown links, and outdated Python dependencies.

## Features

RepoBeacon currently checks for:

- **Required files:** Detects missing `README.md` and `LICENSE` files.
- **Community files:** Warns when `CONTRIBUTING.md` or `CODE_OF_CONDUCT.md` is missing.
- **Broken Markdown links:** Finds relative links pointing to files or directories that do not exist.
- **External repository links:** Warns about Markdown links that point outside the repository.
- **Outdated dependencies:** Checks pinned Python dependencies in `requirements.txt` against the latest versions published on PyPI.
- **JSON output:** Provides machine-readable results for automation and other tools.

### Dependency checker limitations

The dependency checker currently supports exact version pins, such as `requests==2.28.0`.

It skips unpinned requirements and other requirement formats. Checking package versions requires an internet connection to access PyPI. It does not currently audit security vulnerabilities.

## Requirements

- Python 3.9 or newer
- Git (required for installation directly from GitHub)
- Internet connection for dependency version checks

## Installation

Install the latest release directly from GitHub:

```bash
python -m pip install "git+https://github.com/sharbelyacoub910-ux/repo-beacon.git@v0.1.0"
```

Verify the installation:

```bash
repo-beacon --help
```

### Installing from source

If you want to contribute to RepoBeacon or modify its code:

```bash
git clone https://github.com/sharbelyacoub910-ux/repo-beacon.git
cd repo-beacon
python -m pip install -e ".[dev]"
```

## Usage

Check the current directory:

```bash
repo-beacon
```

Check another repository:

```bash
repo-beacon C:/path/to/project
```

Get machine-readable JSON output:

```bash
repo-beacon . --json
```

## Exit codes

| Code | Meaning |
|---|---|
| `0` | No required-file errors found |
| `1` | One or more required-file errors found |
| `2` | The supplied path is not a directory |

Warnings are reported but do not cause a failing exit status.

## Development

Install the development dependencies:

```bash
python -m pip install -e ".[dev]"
```

Run the test suite:

```bash
python -m pytest -v
```

RepoBeacon uses GitHub Actions to automatically run its tests when changes are pushed or pull requests are opened.

## Roadmap

- [ ] Add configurable checks
- [ ] Support more Python dependency requirement formats
- [ ] Improve Markdown link parsing and reporting
- [ ] Publish package documentation

## Contributing

Contributions, bug reports, and suggestions are welcome!

Please open an issue before making a large change. See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

## License

RepoBeacon is released under the MIT License. See [LICENSE](LICENSE) for details.
