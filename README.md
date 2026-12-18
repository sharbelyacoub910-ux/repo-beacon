# RepoBeacon

**A lightweight command-line tool for checking the health of GitHub repositories.**

RepoBeacon helps maintainers catch basic repository hygiene issues before they become frustrating for contributors. The first release checks for essential community files and broken relative links in Markdown files.

## Current checks

- Required files: `README.md` and `LICENSE`
- Recommended community files: `CONTRIBUTING.md` and `CODE_OF_CONDUCT.md`
- Broken relative links in Markdown files
- Markdown links that point outside the repository

RepoBeacon is an early-stage project. It does not currently audit dependency freshness, security vulnerabilities, or repository traffic.

## Requirements

- Python 3.9 or newer

## Install locally

From the repository root:

```bash
python -m pip install -e .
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

Get machine-readable output:

```bash
repo-beacon . --json
```

The command exits with:
- `0` when no required-file errors are found
- `1` when required-file errors are found
- `2` when the supplied path is not a directory

Warnings (such as missing recommended files or broken links) are reported but do not cause a failing exit status in this first release.

## Development

Run the tests:

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

## Roadmap

- [ ] Add configurable checks
- [ ] Add GitHub Actions integration
- [ ] Add dependency metadata checks
- [ ] Improve Markdown link parsing and reporting
- [ ] Publish package documentation

## Contributing

Contributions, bug reports, and suggestions are welcome. Please open an issue before making a large change.

## License

MIT. See [LICENSE](LICENSE).
