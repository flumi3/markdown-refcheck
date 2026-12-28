# Development Guide

## Setup

**Prerequisites**: Python 3.10+, [Poetry](https://python-poetry.org/)

```bash
# Configure Poetry to create venvs in-project
poetry config virtualenvs.in-project true

# Clone and initialize
git clone https://github.com/YOUR_USERNAME/refcheck.git
cd refcheck
make init    # Installs deps + pre-commit hooks

# Verify
poetry run refcheck --help
```

## Development Commands

```bash
make qa              # Format, lint, type-check, dead code, unused deps
make test            # Run tests with coverage (minimum 80%)
make test-coverage   # Tests + HTML coverage report in htmlcov/
make format          # Ruff auto-format
make lint            # Ruff linting with --fix
make check-types     # MyPy type checking
make help            # Show all available commands
```

## Architecture

### Core Pipeline

1. **CLI** → `argparse` in `cli.py`, exposed as singleton `settings` in `settings.py`
2. **File Discovery** → `get_markdown_files_from_args()` in `utils.py` collects `.md` files
   respecting `--exclude`
3. **Parsing** → `MarkdownParser` extracts references using regex patterns, filters out code blocks
4. **Validation** → `ReferenceChecker` validates each reference (local files, headers, remote URLs)
5. **Reporting** → Aggregates broken refs, prints summary with colored output

### Key Components

- **`parsers.py`** — Regex-based extraction of references. Code blocks/inline code are extracted
  first to filter false positives. Returns dict with keys: `basic_references`, `basic_images`,
  `inline_links`.
- **`validators.py`** — `file_exists()` handles relative, Windows backslash, and absolute paths.
  `is_valid_markdown_reference()` validates `.md` files and header anchors. Remote checks use
  `send_head_request()`, which verifies TLS certificates, never sends `.netrc` credentials and
  limits the total time per link.
- **`settings.py`** — Properties only (no setters), initialized once from CLI args. Returns empty
  defaults when running under pytest.

## Project Conventions

- **Untrusted input**: Markdown content and file names may come from untrusted pull requests. Pass
  them through `sanitize_output()` before printing.
- **Path handling**: `os.path` (not `pathlib`), normalize with `os.path.abspath()`
- **Logging**: Module-level `logger = logging.getLogger()`, setup via `log_conf.py`
- **Color output**: `print_red()`, `print_green()`, `print_yellow()` in `utils.py` — respect
  `settings.no_color`
- **Regex patterns**: Defined at module level as compiled patterns
- **Error handling**: Broad try-except for file I/O, `requests.exceptions.RequestException` for HTTP

## Testing

- All new code requires tests. Minimum 80% coverage overall, aim for 90%+ on new modules.
- Validators have dedicated test directories (`tests/test_validators/`).
- Heavy use of `unittest.mock` for patching OS and settings.
- Test fixtures live in `tests/fixtures/` for realistic scenarios.

```bash
# Run specific test file
poetry run pytest tests/test_validators/test_file_exists.py

# Run tests matching a pattern
poetry run pytest -k "test_header"
```

## Tooling

| Tool        | Purpose                     | Config                          |
| ----------- | --------------------------- | ------------------------------- |
| **Poetry**  | Package management          | `pyproject.toml`                |
| **Ruff**    | Format + lint               | Line length: 100                |
| **MyPy**    | Type checking               | `disallow_untyped_defs = false` |
| **Vulture** | Dead code detection         | Min confidence: 80              |
| **Deptry**  | Unused dependency detection | —                               |

## Release Process

Automated via GitHub Actions on push to `main` (see
[`ci-cd.yml`](../../.github/workflows/ci-cd.yml)):

1. **`build`** — `python-semantic-release` determines the next version from the commit types (see
   [CONTRIBUTING.md](../../CONTRIBUTING.md#commit-convention)) and builds the package. If no release
   is needed, the remaining jobs are skipped.
2. **`tag`** — Updates the version and `CHANGELOG.md`, then pushes the release commit and tag. Needs
   approval. Fails without publishing anything if `main` has changed since the build.
3. **`publish`** — Uploads the built package to PyPI. Needs approval.
4. **`github-release`** — Creates the GitHub release with the package files.

If a job fails, re-run only the failed jobs. The release tools are pinned with hashes in
`.github/release/requirements.txt`. To update them, change `requirements.in` and run the command
described there.

Version tracked in: `pyproject.toml`, `README.md` (pre-commit hook ref).

## Common Gotchas

1. **Absolute paths**: `/file.md` is NOT treated as root unless `--allow-absolute` is set — it
   searches up the directory tree from the origin file.
2. **Windows backslash**: `\file.md` is treated as relative (leading backslash removed).
3. **Code block filtering**: References inside ` ```...``` ` or `` `...` `` are intentionally
   ignored.
4. **Remote checks**: Default OFF — must use `--check-remote` flag.
5. **Settings in tests**: Settings object returns empty defaults when pytest is running.

## Adding New Reference Types

1. Add regex pattern to `parsers.py` (e.g., `NEW_PATTERN = re.compile(...)`)
2. Extract matches in `parse_markdown_file()` using `_find_matches_with_line_numbers()`
3. Filter code blocks: `_drop_code_references(matches, all_code)`
4. Process to `Reference` objects: `_process_basic_references()` or custom processor
5. Add validation logic to `validators.py` or handle in `ReferenceChecker.check_references()`
6. Add comprehensive tests in `tests/test_validators/`
