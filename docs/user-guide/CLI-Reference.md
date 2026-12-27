# CLI Reference

```text
refcheck [OPTIONS] [PATH ...]
```

## Arguments

| Argument | Description                                                                                               |
| -------- | --------------------------------------------------------------------------------------------------------- |
| `PATH`   | One or more Markdown files or directories to check. Directories are searched recursively for `.md` files. |

## Options

| Option                  | Description                                                                                                          |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------- |
| `-h`, `--help`          | Show help message and exit.                                                                                          |
| `-e`, `--exclude [...]` | Exclude files or directories from checking.                                                                          |
| `-cm`, `--check-remote` | Validate remote HTTP/HTTPS URLs (skipped by default). Uses HEAD requests with a 5s timeout and at most 15s per link. |
| `--insecure`            | Do not verify TLS certificates of remote URLs, e.g. for sites with self-signed certificates.                         |
| `-nc`, `--no-color`     | Disable colored output. Useful for CI/CD or redirecting to files.                                                    |
| `-v`, `--verbose`       | Enable verbose logging (file parsing details, validation steps, HTTP info).                                          |
| `--allow-absolute`      | Allow absolute path references like `/docs/file.md`. Without this flag, absolute paths are flagged as broken.        |
|  `-q`, `--quiet`        | Suppress all output except for broken reference details. Overrides other output options.                             |

## Remote Checks

- TLS certificates are verified. To trust a private certificate authority, set the
  `REQUESTS_CA_BUNDLE` environment variable to its certificate file. Prefer this over `--insecure`.
- Credentials from your `.netrc` file are never sent.

## Limits

- Links that Windows could resolve to a network share, such as links that start with two slashes or
  backslashes, are never opened and are reported as broken on all platforms.
- A `.refcheckignore` file that is a symbolic link is not used.
- Only regular files of up to 10 million characters are read.

## Exit Codes

| Code | Meaning                                                             |
| ---- | ------------------------------------------------------------------- |
| `0`  | No broken references found.                                         |
| `1`  | Broken references detected, unreadable files, or invalid arguments. |

## Examples

```bash
# Check a single file
refcheck README.md

# Check a directory recursively
refcheck docs/

# Exclude files or directories
refcheck docs/ -e docs/archive/ docs/draft.md

# Full validation including remote URLs
refcheck docs/ --check-remote

# CI-friendly output
refcheck docs/ --no-color
```
