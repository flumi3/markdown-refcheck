# CHANGELOG


## v0.7.2 (2026-12-31)

### Bug Fixes

- **parser**: Check images with empty alt text
  ([#143](https://github.com/flumi3/markdown-refcheck/pull/143),
  [`767be99`](https://github.com/flumi3/markdown-refcheck/commit/767be99cf58f2b6e5fa4143c70cc638bb0ea771c))

### Chores

- **deps**: Bump the actions group with 7 updates
  ([#140](https://github.com/flumi3/markdown-refcheck/pull/140),
  [`5dab8b8`](https://github.com/flumi3/markdown-refcheck/commit/5dab8b8c145a4b3fcdd007a5a952c4417aaa8404))

Bumps the actions group with 7 updates:

| Package | From | To | | --- | --- | --- | |
  [actions/checkout](https://github.com/actions/checkout) | `4.4.0` | `7.0.1` | |
  [actions/setup-python](https://github.com/actions/setup-python) | `5.6.0` | `7.1.0` | |
  [actions/setup-node](https://github.com/actions/setup-node) | `4.4.0` | `7.2.0` | |
  [actions/upload-artifact](https://github.com/actions/upload-artifact) | `4.6.2` | `7.0.2` | |
  [actions/download-artifact](https://github.com/actions/download-artifact) | `4.3.0` | `8.0.2` | |
  [actions/cache](https://github.com/actions/cache) | `4.3.0` | `6.1.0` | |
  [actions/github-script](https://github.com/actions/github-script) | `7.1.0` | `9.0.0` |

Updates `actions/checkout` from 4.4.0 to 7.0.1 - [Release
  notes](https://github.com/actions/checkout/releases) -
  [Changelog](https://github.com/actions/checkout/blob/main/CHANGELOG.md) -
  [Commits](https://github.com/actions/checkout/compare/11d5960a326750d5838078e36cf38b85af677262...3d3c42e5aac5ba805825da76410c181273ba90b1)

Updates `actions/setup-python` from 5.6.0 to 7.1.0 - [Release
  notes](https://github.com/actions/setup-python/releases) -
  [Commits](https://github.com/actions/setup-python/compare/a26af69be951a213d495a4c3e4e4022e16d87065...6d4fd22b20465ccc0f7354476588e8df7c9ca0e0)

Updates `actions/setup-node` from 4.4.0 to 7.2.0 - [Release
  notes](https://github.com/actions/setup-node/releases) -
  [Commits](https://github.com/actions/setup-node/compare/49933ea5288caeca8642d1e84afbd3f7d6820020...8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce)

Updates `actions/upload-artifact` from 4.6.2 to 7.0.2 - [Release
  notes](https://github.com/actions/upload-artifact/releases) -
  [Commits](https://github.com/actions/upload-artifact/compare/ea165f8d65b6e75b540449e92b4886f43607fa02...cf430e030ddbb5b0abf93d22962f4752f3646cd9)

Updates `actions/download-artifact` from 4.3.0 to 8.0.2 - [Release
  notes](https://github.com/actions/download-artifact/releases) -
  [Commits](https://github.com/actions/download-artifact/compare/d3f86a106a0bac45b974a628896c90dbdf5c8093...9000827ccba6bdab643e8b6fd33ac0654aef8333)

Updates `actions/cache` from 4.3.0 to 6.1.0 - [Release
  notes](https://github.com/actions/cache/releases) -
  [Changelog](https://github.com/actions/cache/blob/main/RELEASES.md) -
  [Commits](https://github.com/actions/cache/compare/0057852bfaa89a56745cba8c7296529d2fc39830...55cc8345863c7cc4c66a329aec7e433d2d1c52a9)

Updates `actions/github-script` from 7.1.0 to 9.0.0 - [Release
  notes](https://github.com/actions/github-script/releases) -
  [Commits](https://github.com/actions/github-script/compare/f28e40c7f34bde8b3046d885e986cb6290c5673b...3a2844b7e9c422d3c10d287c895573f7108da1b3)

--- updated-dependencies: - dependency-name: actions/checkout dependency-version: 7.0.1

dependency-type: direct:production

update-type: version-update:semver-major

dependency-group: actions

- dependency-name: actions/setup-python dependency-version: 7.1.0

- dependency-name: actions/setup-node dependency-version: 7.2.0

- dependency-name: actions/upload-artifact dependency-version: 7.0.2

- dependency-name: actions/download-artifact dependency-version: 8.0.2

- dependency-name: actions/cache dependency-version: 6.1.0

- dependency-name: actions/github-script dependency-version: 9.0.0

dependency-group: actions ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>


## v0.7.1 (2026-12-28)

### Bug Fixes

- Limit the total time for checking a remote reference
  ([#139](https://github.com/flumi3/markdown-refcheck/pull/139),
  [`9fbec8b`](https://github.com/flumi3/markdown-refcheck/commit/9fbec8b37f66a9486db929e11262ab2d18af91b7))

The timeout of requests only limits each single wait for data. A server that sends its response a
  few bytes at a time could block --check-remote for hours. Give up after 15 seconds in total and
  report the reference as broken.

Co-authored-by: Claude Opus 5.6 <noreply@anthropic.com>

### Continuous Integration

- Harden the release pipeline ([#138](https://github.com/flumi3/markdown-refcheck/pull/138),
  [`4862d37`](https://github.com/flumi3/markdown-refcheck/commit/4862d37b5a6bdb0ff0e288dac7d0f9e4004155ff))

- Split the release into jobs that only have the permissions they need - Pin actions to commit
  hashes and release tools to package hashes - Limit the token of the test workflow to read access -
  Attach the package files when the GitHub release is created, since immutable releases cannot be
  changed afterwards - Let Dependabot update the pinned actions once a month

Co-authored-by: Claude Opus 5.6 <noreply@anthropic.com>


## v0.7.0 (2026-12-27)

### Chores

- Fix remaining Dependabot advisories (js-yaml, pypi-publish action)
  ([#128](https://github.com/flumi3/markdown-refcheck/pull/128),
  [`f432b69`](https://github.com/flumi3/markdown-refcheck/commit/f432b698dc5f5172cf06bdcc2b7a507ae4f0b95d))

* ci: bump pypa/gh-action-pypi-publish to v1.14.2

Fixes GHSA-vxmw-7h4f-hqxh (expression injection in set-repo-and-ref step).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>

* chore(deps-dev): override js-yaml to ^5.4.2

markdownlint-cli pins js-yaml to ~5.2.1, which blocks Dependabot from reaching the patched 5.4.1
  (GHSA-r3ph-w7gj-g6xm).

---------

Co-authored-by: Claude Sonnet 5.5 <noreply@anthropic.com>

- **deps**: Bump certifi ([#130](https://github.com/flumi3/markdown-refcheck/pull/130),
  [`6be1a91`](https://github.com/flumi3/markdown-refcheck/commit/6be1a91c029335de88ae1b27408f11b54d9bc5e4))

Bumps the pip group with 1 update in the / directory:
  [certifi](https://github.com/certifi/python-certifi).

Updates `certifi` from 2024.8.30 to 2026.10.19 -
  [Commits](https://github.com/certifi/python-certifi/compare/2024.08.30...2026.10.19)

--- updated-dependencies: - dependency-name: certifi dependency-version: 2026.10.19

dependency-type: indirect

dependency-group: pip ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps**: Bump gitpython in the pip group across 1 directory
  ([#122](https://github.com/flumi3/markdown-refcheck/pull/122),
  [`4bb4c48`](https://github.com/flumi3/markdown-refcheck/commit/4bb4c482e3539bc348e14c6a2e0925293e9d5583))

Bumps the pip group with 1 update in the / directory:
  [gitpython](https://github.com/gitpython-developers/GitPython).

Updates `gitpython` from 3.1.44 to 3.1.54 - [Release
  notes](https://github.com/gitpython-developers/GitPython/releases) -
  [Changelog](https://github.com/gitpython-developers/GitPython/blob/main/CHANGES) -
  [Commits](https://github.com/gitpython-developers/GitPython/compare/3.1.44...3.1.54)

--- updated-dependencies: - dependency-name: gitpython dependency-version: 3.1.54

dependency-type: indirect

dependency-group: pip ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps**: Bump gitpython in the pip group across 1 directory
  ([#124](https://github.com/flumi3/markdown-refcheck/pull/124),
  [`610dd8a`](https://github.com/flumi3/markdown-refcheck/commit/610dd8a8b17c813b83ea3634340e04844730ce6e))

Bumps the pip group with 1 update in the / directory:
  [gitpython](https://github.com/gitpython-developers/GitPython).

Updates `gitpython` from 3.1.54 to 3.1.58 - [Release
  notes](https://github.com/gitpython-developers/GitPython/releases) -
  [Changelog](https://github.com/gitpython-developers/GitPython/blob/main/CHANGES) -
  [Commits](https://github.com/gitpython-developers/GitPython/compare/3.1.54...3.1.58)

--- updated-dependencies: - dependency-name: gitpython dependency-version: 3.1.58

dependency-type: indirect

dependency-group: pip ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps**: Bump pypa/gh-action-pypi-publish
  ([#134](https://github.com/flumi3/markdown-refcheck/pull/134),
  [`111e3be`](https://github.com/flumi3/markdown-refcheck/commit/111e3bea3a96bb6e55942015deb8141deb046f0d))

Bumps the github_actions group with 1 update in the /.github/workflows directory:
  [pypa/gh-action-pypi-publish](https://github.com/pypa/gh-action-pypi-publish).

Updates `pypa/gh-action-pypi-publish` from 1.14.2 to 1.14.3 - [Release
  notes](https://github.com/pypa/gh-action-pypi-publish/releases) -
  [Commits](https://github.com/pypa/gh-action-pypi-publish/compare/v1.14.2...v1.14.3)

--- updated-dependencies: - dependency-name: pypa/gh-action-pypi-publish dependency-version: 1.14.3

dependency-type: direct:production

dependency-group: github_actions ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps**: Bump re2js ([#133](https://github.com/flumi3/markdown-refcheck/pull/133),
  [`cca31a5`](https://github.com/flumi3/markdown-refcheck/commit/cca31a544540bef3cb4c48b143e5d3f7b7d9f589))

Bumps the npm_and_yarn group with 1 update in the / directory:
  [re2js](https://github.com/le0pard/re2js).

Updates `re2js` from 2.8.6 to 2.9.1 - [Release notes](https://github.com/le0pard/re2js/releases) -
  [Commits](https://github.com/le0pard/re2js/compare/2.8.6...2.9.1)

--- updated-dependencies: - dependency-name: re2js dependency-version: 2.9.1

dependency-type: indirect

dependency-group: npm_and_yarn ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps**: Bump smol-toml ([#132](https://github.com/flumi3/markdown-refcheck/pull/132),
  [`f8d014b`](https://github.com/flumi3/markdown-refcheck/commit/f8d014b97d162e9cc2ac9c5bb6e4abac3cb03d73))

Bumps the npm_and_yarn group with 1 update in the / directory:
  [smol-toml](https://github.com/squirrelchat/smol-toml).

Updates `smol-toml` from 1.7.1 to 1.9.1 - [Release
  notes](https://github.com/squirrelchat/smol-toml/releases) -
  [Commits](https://github.com/squirrelchat/smol-toml/compare/v1.7.1...v1.9.1)

--- updated-dependencies: - dependency-name: smol-toml dependency-version: 1.9.1

dependency-type: indirect

dependency-group: npm_and_yarn ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps**: Bump the npm_and_yarn group across 1 directory with 2 updates
  ([#123](https://github.com/flumi3/markdown-refcheck/pull/123),
  [`bdb506f`](https://github.com/flumi3/markdown-refcheck/commit/bdb506f3a5dc91a52ae2a038e67c70915533c67c))

Bumps the npm_and_yarn group with 1 update in the / directory:
  [js-yaml](https://github.com/nodeca/js-yaml).

Updates `js-yaml` from 4.2.0 to 5.2.2 -
  [Changelog](https://github.com/nodeca/js-yaml/blob/master/CHANGELOG.md) -
  [Commits](https://github.com/nodeca/js-yaml/compare/4.2.0...5.2.2)

Updates `linkify-it` from 5.0.1 to 5.0.2 -
  [Changelog](https://github.com/markdown-it/linkify-it/blob/master/CHANGELOG.md) -
  [Commits](https://github.com/markdown-it/linkify-it/compare/5.0.1...5.0.2)

--- updated-dependencies: - dependency-name: js-yaml dependency-version: 5.2.2

dependency-type: indirect

dependency-group: npm_and_yarn

- dependency-name: linkify-it dependency-version: 5.0.2

dependency-group: npm_and_yarn ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps**: Bump the pip group across 1 directory with 2 updates
  ([#127](https://github.com/flumi3/markdown-refcheck/pull/127),
  [`4539fbc`](https://github.com/flumi3/markdown-refcheck/commit/4539fbcde52408e0133ec31fe3dc7751473fc9d2))

Bumps the pip group with 2 updates in the / directory: [urllib3](https://github.com/urllib3/urllib3)
  and [virtualenv](https://github.com/pypa/virtualenv).

Updates `urllib3` from 2.7.0 to 2.8.0 - [Release notes](https://github.com/urllib3/urllib3/releases)
  - [Changelog](https://github.com/urllib3/urllib3/blob/main/CHANGES.rst) -
  [Commits](https://github.com/urllib3/urllib3/compare/2.7.0...2.8.0)

Updates `virtualenv` from 20.36.1 to 21.7.13 - [Release
  notes](https://github.com/pypa/virtualenv/releases) -
  [Changelog](https://github.com/pypa/virtualenv/blob/main/docs/changelog.rst) -
  [Commits](https://github.com/pypa/virtualenv/compare/20.36.1...21.7.13)

--- updated-dependencies: - dependency-name: urllib3 dependency-version: 2.8.0

dependency-type: indirect

dependency-group: pip

- dependency-name: virtualenv dependency-version: 21.7.13

dependency-group: pip ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps**: Bump the pip group across 1 directory with 2 updates
  ([#131](https://github.com/flumi3/markdown-refcheck/pull/131),
  [`d6180a6`](https://github.com/flumi3/markdown-refcheck/commit/d6180a6d470b5f5036cdc318ccf60b737864bb8e))

Bumps the pip group with 2 updates in the / directory:
  [gitpython](https://github.com/gitpython-developers/GitPython) and
  [virtualenv](https://github.com/pypa/virtualenv).

Updates `gitpython` from 3.1.62 to 3.2.1 - [Release
  notes](https://github.com/gitpython-developers/GitPython/releases) -
  [Changelog](https://github.com/gitpython-developers/GitPython/blob/main/doc/source/changes.rst) -
  [Commits](https://github.com/gitpython-developers/GitPython/compare/3.1.62...3.2.1)

Updates `virtualenv` from 21.7.13 to 21.14.13 - [Release
  notes](https://github.com/pypa/virtualenv/releases) -
  [Changelog](https://github.com/pypa/virtualenv/blob/main/docs/changelog.rst) -
  [Commits](https://github.com/pypa/virtualenv/compare/21.7.13...21.14.13)

--- updated-dependencies: - dependency-name: gitpython dependency-version: 3.2.1

dependency-type: indirect

dependency-group: pip

- dependency-name: virtualenv dependency-version: 21.14.13

dependency-group: pip ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps**: Bump the pip group across 1 directory with 3 updates
  ([#125](https://github.com/flumi3/markdown-refcheck/pull/125),
  [`5083a93`](https://github.com/flumi3/markdown-refcheck/commit/5083a93991eaccd8279428fe95fc54504e851d2e))

Bumps the pip group with 3 updates in the / directory:
  [gitpython](https://github.com/gitpython-developers/GitPython),
  [jinja2](https://github.com/pallets/jinja) and [pygments](https://github.com/pygments/pygments).

Updates `gitpython` from 3.1.58 to 3.1.62 - [Release
  notes](https://github.com/gitpython-developers/GitPython/releases) -
  [Changelog](https://github.com/gitpython-developers/GitPython/blob/main/CHANGES) -
  [Commits](https://github.com/gitpython-developers/GitPython/compare/3.1.58...3.1.62)

Updates `jinja2` from 3.1.5 to 3.1.6 - [Release notes](https://github.com/pallets/jinja/releases) -
  [Changelog](https://github.com/pallets/jinja/blob/main/CHANGES.rst) -
  [Commits](https://github.com/pallets/jinja/compare/3.1.5...3.1.6)

Updates `pygments` from 2.19.1 to 2.20.0 - [Release
  notes](https://github.com/pygments/pygments/releases) -
  [Changelog](https://github.com/pygments/pygments/blob/master/CHANGES) -
  [Commits](https://github.com/pygments/pygments/compare/2.19.1...2.20.0)

--- updated-dependencies: - dependency-name: gitpython dependency-version: 3.1.62

dependency-type: indirect

dependency-group: pip

- dependency-name: jinja2 dependency-version: 3.1.6

- dependency-name: pygments dependency-version: 2.20.0

dependency-group: pip ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps-dev**: Bump brace-expansion ([#121](https://github.com/flumi3/markdown-refcheck/pull/121),
  [`1f0e4e4`](https://github.com/flumi3/markdown-refcheck/commit/1f0e4e4e48f7f17a4d1e3d956ee1ec7240490344))

- **deps-dev**: Bump markdown-it ([#129](https://github.com/flumi3/markdown-refcheck/pull/129),
  [`b08c68a`](https://github.com/flumi3/markdown-refcheck/commit/b08c68acbee1343b8551a21839b4442219350db3))

Bumps the npm_and_yarn group with 1 update in the / directory:
  [markdown-it](https://github.com/markdown-it/markdown-it).

Updates `markdown-it` from 14.3.2 to 14.3.3 -
  [Changelog](https://github.com/markdown-it/markdown-it/blob/14.3.3/CHANGELOG.md) -
  [Commits](https://github.com/markdown-it/markdown-it/compare/14.3.2...14.3.3)

--- updated-dependencies: - dependency-name: markdown-it dependency-version: 14.3.3

dependency-type: indirect

dependency-group: npm_and_yarn ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps-dev**: Bump the npm_and_yarn group across 1 directory with 2 updates
  ([#126](https://github.com/flumi3/markdown-refcheck/pull/126),
  [`2b51b9f`](https://github.com/flumi3/markdown-refcheck/commit/2b51b9f236fcf6e9e46c2dc7a7475e3f166b4c84))

Bumps the npm_and_yarn group with 2 updates in the / directory:
  [brace-expansion](https://github.com/juliangruber/brace-expansion) and
  [markdown-it](https://github.com/markdown-it/markdown-it).

Updates `brace-expansion` from 5.0.8 to 5.0.12 - [Release
  notes](https://github.com/juliangruber/brace-expansion/releases) -
  [Commits](https://github.com/juliangruber/brace-expansion/compare/v5.0.8...v5.0.12)

Updates `markdown-it` from 14.3.0 to 14.3.2 -
  [Changelog](https://github.com/markdown-it/markdown-it/blob/14.3.2/CHANGELOG.md) -
  [Commits](https://github.com/markdown-it/markdown-it/compare/14.3.0...14.3.2)

--- updated-dependencies: - dependency-name: brace-expansion dependency-version: 5.0.12

dependency-type: indirect

dependency-group: npm_and_yarn

- dependency-name: markdown-it dependency-version: 14.3.2

dependency-group: npm_and_yarn ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

### Continuous Integration

- Generate one coverage report after the Python matrix passes
  ([#135](https://github.com/flumi3/markdown-refcheck/pull/135),
  [`e04da47`](https://github.com/flumi3/markdown-refcheck/commit/e04da476c58f1a5f09fde7a1399ef10c581a75b8))

- Prevent shell injection through pull request titles
  ([#136](https://github.com/flumi3/markdown-refcheck/pull/136),
  [`457aa06`](https://github.com/flumi3/markdown-refcheck/commit/457aa062b891f92f7b00f98c529d94592dc33a68))

The PR title was interpolated directly into a shell script, so a title containing $(...) was
  executed on the runner. The workflow also ran on pull_request_target, which bypasses the approval
  required for first-time contributors.

Pass the title through an environment variable, handle title edits with the pull_request trigger,
  and limit the workflow token to read access.

Co-authored-by: Claude Opus 5.6 <noreply@anthropic.com>

### Features

- Handle untrusted Markdown files safely
  ([#137](https://github.com/flumi3/markdown-refcheck/pull/137),
  [`1a6903a`](https://github.com/flumi3/markdown-refcheck/commit/1a6903a8fc872adb4aabb431c69398ad4e0ffb3a))

* fix(deps): require requests 2.33.0 or later

Older versions are affected by CVE-2024-47081 and CVE-2026-25645.

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>

* fix: handle untrusted Markdown files safely

- Do not access Windows network paths, which could leak login hashes - Do not send .netrc
  credentials to remote references - Verify TLS certificates and add --insecure to opt out - Escape
  control characters and CI commands in the output - Only read regular files and limit their size -
  Parse crafted files in linear time - Report unreadable files with exit code 1 instead of a
  traceback

* feat: list unreadable files in the summary

Files that could not be read are listed at the end, and the success message is no longer printed for
  them.

* fix: close remaining gaps in handling untrusted files

- Check links for Windows network paths before any file access - Do not follow a .refcheckignore
  file that is a symbolic link - Do not crash on malformed URLs or unreadable .refcheckignore files
  - Read every linked file only once, however its path is written - Sanitize the printed search
  directory and zero-width characters

* fix: do not treat header anchors as network paths

---------

Co-authored-by: Claude Opus 5.6 <noreply@anthropic.com>


## v0.6.2 (2026-06-30)

### Bug Fixes

- Handle UnicodeEncodeError on Windows consoles with narrow encodings
  ([#120](https://github.com/flumi3/markdown-refcheck/pull/120),
  [`125c712`](https://github.com/flumi3/markdown-refcheck/commit/125c712c683accdd44367210015db730d117eaa0))

On Windows, the default console encoding (e.g. cp1252) cannot represent all Unicode characters that
  may appear in markdown content (e.g. the arrow character → / U+2192). This caused a
  UnicodeEncodeError when refcheck printed reference syntax containing such characters.

Reconfigure sys.stdout and sys.stderr to UTF-8 (with errors='replace' as a safety net) at the start
  of main(). The hasattr guard ensures the fix is a no-op on streams that do not expose reconfigure
  (e.g. legacy redirected streams).

Adds three regression tests: - Asserts reconfigure is called with the correct arguments - Asserts
  main() does not crash when reconfigure is unavailable - Exercises the exact failure scenario (→ in
  reference syntax)

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>

### Chores

- **deps**: Bump markdown-it ([#119](https://github.com/flumi3/markdown-refcheck/pull/119),
  [`2bd3a88`](https://github.com/flumi3/markdown-refcheck/commit/2bd3a88fbf65c389186c2de841003177df64a640))

Bumps the npm_and_yarn group with 1 update in the / directory:
  [markdown-it](https://github.com/markdown-it/markdown-it).

Updates `markdown-it` from 14.1.1 to 14.2.0 -
  [Changelog](https://github.com/markdown-it/markdown-it/blob/master/CHANGELOG.md) -
  [Commits](https://github.com/markdown-it/markdown-it/compare/14.1.1...14.2.0)

--- updated-dependencies: - dependency-name: markdown-it dependency-version: 14.2.0

dependency-type: indirect

dependency-group: npm_and_yarn ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>


## v0.6.1 (2026-06-06)

### Bug Fixes

- Convert "unmatched references" from warning to info log
  ([`6e49635`](https://github.com/flumi3/markdown-refcheck/commit/6e49635163ef0259f984b04bda3e12d5d0992a00))

### Chores

- **linting**: Add type annotations to include these funcs in linting and fix errors
  ([`28283f2`](https://github.com/flumi3/markdown-refcheck/commit/28283f2c1090d1e7e6a30f5c32e16bc4a97da426))

- **qa**: Use quiet output to cut tokens
  ([`f7440c0`](https://github.com/flumi3/markdown-refcheck/commit/f7440c07a6225b9fb87fbc645b85ac9f6b3b5a80))

### Documentation

- Add --quiet -q flag to cli reference
  ([`f82d1b0`](https://github.com/flumi3/markdown-refcheck/commit/f82d1b05d61b8d05981a1368b1511fbdbbc35b1c))


## v0.6.0 (2026-06-06)

### Chores

- **copilot**: Add agentic coding harness
  ([#115](https://github.com/flumi3/markdown-refcheck/pull/115),
  [`b3c0f07`](https://github.com/flumi3/markdown-refcheck/commit/b3c0f07a358e86bb69ab557cd490dca1531e0438))

### Continuous Integration

- Add docs QA pipeline with Prettier, markdownlint, and refcheck
  ([#114](https://github.com/flumi3/markdown-refcheck/pull/114),
  [`dad2d01`](https://github.com/flumi3/markdown-refcheck/commit/dad2d0128c188988766cc05b9bcc4e9d0eb427e1))

* ci: add docs QA pipeline with Prettier, markdownlint, and refcheck

- Add Prettier (3.8.1) for Markdown formatting (prose wrap at 100 chars) - Add markdownlint-cli
  (0.48.0) for Markdown linting - Add refcheck (dogfooding) for broken reference validation - Add 7
  new Makefile targets: docs-format, docs-format-check, docs-lint, docs-lint-check, docs-refcheck,
  docs-qa, docs-qa-check - Add docs-qa job to build-validation.yml (parallel with test jobs) -
  Update make init to also install npm dependencies - Auto-format all existing Markdown files to
  comply - Exclude test fixtures from all docs QA checks

* ci: exclude CHANGELOG.md from Prettier formatting

CHANGELOG.md is auto-generated by semantic-release and should not be reformatted by the docs QA
  pipeline.

### Documentation

- Add Azure DevOps Pipelines integration section
  ([#113](https://github.com/flumi3/markdown-refcheck/pull/113),
  [`041d0f9`](https://github.com/flumi3/markdown-refcheck/commit/041d0f9daa8d8da4f3c24a897d4225aad17a39ca))

- Restructure documentation into user-guide and developer-guide
  ([#112](https://github.com/flumi3/markdown-refcheck/pull/112),
  [`a00331b`](https://github.com/flumi3/markdown-refcheck/commit/a00331bf0d57d2921e279b9181a51c23ff96f218))

- Create docs/user-guide/ for user-facing docs (CLI Reference, Ignoring References, Integration
  Guide) - Create docs/developer-guide/ for contributor docs (Development Guide) - Rewrite
  CLI-Reference.md: 413 -> 48 lines (concise table format) - Merge Examples.md +
  Integration-Guide.md into single Integration-Guide.md - Slim CONTRIBUTING.md: 344 -> 65 lines,
  link to Development Guide for details - Trim README.md: remove duplicate pre-commit/examples
  sections - Delete Examples.md and Understanding-Markdown-References.md (redundant) - Update
  pyproject.toml version_variables for new paths - Net reduction: ~1,377 lines of documentation

### Features

- **cli**: Add --quiet flag ([#118](https://github.com/flumi3/markdown-refcheck/pull/118),
  [`5b39af4`](https://github.com/flumi3/markdown-refcheck/commit/5b39af474ab1744f26eea24fdb3362dd39143e44))

* feat: add -q --quiet flag to enable minimal cli output

This helps reducing token usage if used with agents.

* refactor: merge colored prints into ui_print function

This is done to remove "if settings.no_color" conditions


## v0.5.0 (2026-05-22)

### Features

- Add inline ignore comments for line/section skipping (#103)
  ([#111](https://github.com/flumi3/markdown-refcheck/pull/111),
  [`d9d9b8d`](https://github.com/flumi3/markdown-refcheck/commit/d9d9b8d73245623f0428e8ad5402b520efad890b))

* feat(parsers): add refcheck-ignore comment directives for line/section skipping

Add support for inline markdown comments to skip reference checking: - <!-- refcheck-ignore --> on
  standalone line: skips next line - <!-- refcheck-ignore --> inline with content: skips that line -
  <!-- refcheck-ignore-start --> / <!-- refcheck-ignore-end -->: skips block - All directives
  support optional reason text - Both <!-- and <!--- syntax supported - Directives inside code
  blocks are not honored

Implements #103

* test(parsers): add comprehensive tests for refcheck-ignore directives

Add TestRefcheckIgnore class with 16 tests covering: - Standalone ignore (next-line), inline ignore
  (same-line) - Block ignore with start/end directives - Image and inline link filtering - Optional
  reason text, triple-dash syntax - Ignore directives inside code blocks (not honored) - Unmatched
  block start (ignore to EOF) - Multiple ignore comments, no over-suppression - Fixture file tests
  for all scenarios

Also fix _get_ignored_lines to filter against code blocks and inline code only (not HTML comments),
  since ignore directives are themselves HTML comments.

* docs(readme): add ignore comments documentation

Document the three refcheck-ignore modes: - Standalone: skip next line - Inline: skip same line -
  Block: skip entire section - Optional reason text syntax - Note about triple-dash and code block
  behavior

* style(parsers): apply ruff formatting

* fix(parsers): address review findings for ignore directives

- Add optional reason support to refcheck-ignore-end pattern - Make block suppression exclusive of
  start/end marker lines (only lines between markers are suppressed) - Add regression tests for
  end-with-reason and boundary lines - Update README to mention inline code exclusion and standalone
  marker requirement

* docs: move ignore reference docs from README to docs/Ignoring-References.md

- Create dedicated docs/Ignoring-References.md with full documentation - Keep only a feature bullet
  + link in README - Add to documentation listing in README - Fix fixture files that had
  formatter-injected blank lines


## v0.4.5 (2026-05-22)

### Bug Fixes

- Exclude bare emails from broken reference detection (#108) (#109)
  ([#110](https://github.com/flumi3/markdown-refcheck/pull/110),
  [`960424e`](https://github.com/flumi3/markdown-refcheck/commit/960424eecb8e6573763edfa26144e9bb15e9b3c6))

* chore(deps): bump pytest in the pip group across 1 directory (#105)

Bumps the pip group with 1 update in the / directory:
  [pytest](https://github.com/pytest-dev/pytest).

Updates `pytest` from 8.4.2 to 9.0.3 - [Release
  notes](https://github.com/pytest-dev/pytest/releases) -
  [Changelog](https://github.com/pytest-dev/pytest/blob/main/CHANGELOG.rst) -
  [Commits](https://github.com/pytest-dev/pytest/compare/8.4.2...9.0.3)

--- updated-dependencies: - dependency-name: pytest dependency-version: 9.0.3

dependency-type: direct:development

dependency-group: pip ...

* chore(deps): bump urllib3 in the pip group across 1 directory (#106)

Bumps the pip group with 1 update in the / directory: [urllib3](https://github.com/urllib3/urllib3).

Updates `urllib3` from 2.6.3 to 2.7.0 - [Release notes](https://github.com/urllib3/urllib3/releases)
  - [Changelog](https://github.com/urllib3/urllib3/blob/main/CHANGES.rst) -
  [Commits](https://github.com/urllib3/urllib3/compare/2.6.3...2.7.0)

--- updated-dependencies: - dependency-name: urllib3 dependency-version: 2.7.0

dependency-type: indirect

* chore(deps): bump idna in the pip group across 1 directory (#107)

Bumps the pip group with 1 update in the / directory: [idna](https://github.com/kjd/idna).

Updates `idna` from 3.10 to 3.15 - [Release notes](https://github.com/kjd/idna/releases) -
  [Changelog](https://github.com/kjd/idna/blob/master/HISTORY.md) -
  [Commits](https://github.com/kjd/idna/compare/v3.10...v3.15)

--- updated-dependencies: - dependency-name: idna dependency-version: '3.15'

* fix(parsers): exclude bare emails from inline link detection

Bare email addresses in angle brackets (e.g. <user@example.com>) were matched by INLINE_LINK_PATTERN
  and flagged as broken local references. Remove the email-matching alternative from the regex so
  only URLs (http://, https://) and explicit mailto: links are matched.

Closes #108

* chore(tests): update inline links fixture for email handling

Update the fixture to reflect that bare emails in angle brackets are not validated as references by
  refcheck.

* fix(ci): analyze PR commits for version preview

The version preview workflow was using semantic-release which only analyzes commits on the
  configured release branch (main). In a PR context this meant it never detected version bumps.

Replace with direct commit message analysis of origin/main..HEAD to correctly preview the version
  bump that would occur after merge.

---------

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

### Chores

- **deps**: Bump idna in the pip group across 1 directory
  ([#107](https://github.com/flumi3/markdown-refcheck/pull/107),
  [`2ccfa70`](https://github.com/flumi3/markdown-refcheck/commit/2ccfa70199722ae1e692d9bb968985768ebcc893))

Bumps the pip group with 1 update in the / directory: [idna](https://github.com/kjd/idna).

Updates `idna` from 3.10 to 3.15 - [Release notes](https://github.com/kjd/idna/releases) -
  [Changelog](https://github.com/kjd/idna/blob/master/HISTORY.md) -
  [Commits](https://github.com/kjd/idna/compare/v3.10...v3.15)

--- updated-dependencies: - dependency-name: idna dependency-version: '3.15'

dependency-type: indirect

dependency-group: pip ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps**: Bump pytest in the pip group across 1 directory
  ([#105](https://github.com/flumi3/markdown-refcheck/pull/105),
  [`070c305`](https://github.com/flumi3/markdown-refcheck/commit/070c305f6039dd8dbcbe702421cf4c7649ecde8c))

Bumps the pip group with 1 update in the / directory:
  [pytest](https://github.com/pytest-dev/pytest).

Updates `pytest` from 8.4.2 to 9.0.3 - [Release
  notes](https://github.com/pytest-dev/pytest/releases) -
  [Changelog](https://github.com/pytest-dev/pytest/blob/main/CHANGELOG.rst) -
  [Commits](https://github.com/pytest-dev/pytest/compare/8.4.2...9.0.3)

--- updated-dependencies: - dependency-name: pytest dependency-version: 9.0.3

dependency-type: direct:development

dependency-group: pip ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps**: Bump urllib3 in the pip group across 1 directory
  ([#106](https://github.com/flumi3/markdown-refcheck/pull/106),
  [`78f7c7f`](https://github.com/flumi3/markdown-refcheck/commit/78f7c7f622d50c58b963577d01582944b63e707f))

Bumps the pip group with 1 update in the / directory: [urllib3](https://github.com/urllib3/urllib3).

Updates `urllib3` from 2.6.3 to 2.7.0 - [Release notes](https://github.com/urllib3/urllib3/releases)
  - [Changelog](https://github.com/urllib3/urllib3/blob/main/CHANGES.rst) -
  [Commits](https://github.com/urllib3/urllib3/compare/2.6.3...2.7.0)

--- updated-dependencies: - dependency-name: urllib3 dependency-version: 2.7.0

dependency-type: indirect

dependency-group: pip ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>


## v0.4.4 (2026-04-09)

### Bug Fixes

- Ignore references inside HTML comments (#28)
  ([#104](https://github.com/flumi3/markdown-refcheck/pull/104),
  [`39d236b`](https://github.com/flumi3/markdown-refcheck/commit/39d236bec7ba3dbd2a4b4667a9c92f7468e43275))

* fix(parsers): ignore references inside HTML comments

* fix(parsers): use position-based filtering in _drop_code_references

Replace substring membership check with span comparison to prevent incorrectly dropping references
  that share the same text as a commented-out or code-block reference at a different position.

* chore: make test case a bit more real

* ci(version-preview): pin python-semantic-release to v7

### Chores

- **deps**: Bump filelock in the pip group across 1 directory
  ([#101](https://github.com/flumi3/markdown-refcheck/pull/101),
  [`ce3e78d`](https://github.com/flumi3/markdown-refcheck/commit/ce3e78df411b41e9891e7053269cf9fb5bc3147f))

Bumps the pip group with 1 update in the / directory:
  [filelock](https://github.com/tox-dev/py-filelock).

Updates `filelock` from 3.20.1 to 3.20.3 - [Release
  notes](https://github.com/tox-dev/py-filelock/releases) -
  [Changelog](https://github.com/tox-dev/filelock/blob/main/docs/changelog.rst) -
  [Commits](https://github.com/tox-dev/py-filelock/compare/3.20.1...3.20.3)

--- updated-dependencies: - dependency-name: filelock dependency-version: 3.20.3

dependency-type: indirect

dependency-group: pip ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps**: Bump requests in the pip group across 1 directory
  ([#102](https://github.com/flumi3/markdown-refcheck/pull/102),
  [`58d2464`](https://github.com/flumi3/markdown-refcheck/commit/58d2464cbe9159748d787f1e93aaa764166c7d8a))

Bumps the pip group with 1 update in the / directory: [requests](https://github.com/psf/requests).

Updates `requests` from 2.32.4 to 2.33.0 - [Release notes](https://github.com/psf/requests/releases)
  - [Changelog](https://github.com/psf/requests/blob/main/HISTORY.md) -
  [Commits](https://github.com/psf/requests/compare/v2.32.4...v2.33.0)

--- updated-dependencies: - dependency-name: requests dependency-version: 2.33.0

dependency-type: direct:production

dependency-group: pip ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>


## v0.4.3 (2026-03-06)

### Bug Fixes

- Update exclusion patterns and improve path exclusion logic
  ([#100](https://github.com/flumi3/markdown-refcheck/pull/100),
  [`2ecc2b9`](https://github.com/flumi3/markdown-refcheck/commit/2ecc2b9b77b763f3483f0be49755784171a2f8ef))

### Chores

- **deps**: Bump virtualenv in the pip group across 1 directory
  ([`5709637`](https://github.com/flumi3/markdown-refcheck/commit/5709637b15fe6be2d3f4ddbb13f27c521d35579c))

Bumps the pip group with 1 update in the / directory:
  [virtualenv](https://github.com/pypa/virtualenv).

Updates `virtualenv` from 20.33.1 to 20.36.1 - [Release
  notes](https://github.com/pypa/virtualenv/releases) -
  [Changelog](https://github.com/pypa/virtualenv/blob/main/docs/changelog.rst) -
  [Commits](https://github.com/pypa/virtualenv/compare/20.33.1...20.36.1)

--- updated-dependencies: - dependency-name: virtualenv dependency-version: 20.36.1

dependency-type: indirect

dependency-group: pip ...

Signed-off-by: dependabot[bot] <support@github.com>

### Continuous Integration

- Add validate-pr-title trigger to run on PR title change
  ([`a48e9a7`](https://github.com/flumi3/markdown-refcheck/commit/a48e9a773d501fbb66c4091066d8ab25d8581353))

- Improve PR title validation and commit message checks
  ([`b804e38`](https://github.com/flumi3/markdown-refcheck/commit/b804e383d5bf4782cc6d9bd3fdfb037c3c5fc226))

- remove dependency of lint/test on pr commitizen checks - split up commitizen check into two
  separate jobs: 1) validate-pr-title and 2) validate-commit-messages - get pr title dynamically to
  enable re-run of failed jobs

- Replace commitizen with python semantic release to fix version preview
  ([`0aa7d82`](https://github.com/flumi3/markdown-refcheck/commit/0aa7d82e3e078688b4ce73e2edfb7269ad42653c))

- the version preview workflow was using commitizen, but the actual CI/CD workflow is using python
  semantic release

### Documentation

- Improve README
  ([`6f93bf6`](https://github.com/flumi3/markdown-refcheck/commit/6f93bf60f76cd6fd8e0819fe7bc835a4459c6dc8))


## v0.4.2 (2026-01-20)

### Bug Fixes

- Correct status code handling
  ([`6471dbe`](https://github.com/flumi3/markdown-refcheck/commit/6471dbef2513f2965e9615af05e51094fafcc9b4))

This supplements the previous 'fix status codes' commit with proper semantic versioning format.

### Chores

- **deps**: Bump filelock in the pip group across 1 directory
  ([`818abab`](https://github.com/flumi3/markdown-refcheck/commit/818ababf557795f8c3e7a2ce5f6e1affdc8aabcb))

Bumps the pip group with 1 update in the / directory:
  [filelock](https://github.com/tox-dev/py-filelock).

Updates `filelock` from 3.20.0 to 3.20.1 - [Release
  notes](https://github.com/tox-dev/py-filelock/releases) -
  [Changelog](https://github.com/tox-dev/filelock/blob/main/docs/changelog.rst) -
  [Commits](https://github.com/tox-dev/py-filelock/compare/3.20.0...3.20.1)

--- updated-dependencies: - dependency-name: filelock dependency-version: 3.20.1

dependency-type: indirect

dependency-group: pip ...

Signed-off-by: dependabot[bot] <support@github.com>

- **deps**: Bump urllib3 in the pip group across 1 directory
  ([`2dd5ab6`](https://github.com/flumi3/markdown-refcheck/commit/2dd5ab69c3cc7777e66f8cd0d614367574682487))

Bumps the pip group with 1 update in the / directory: [urllib3](https://github.com/urllib3/urllib3).

Updates `urllib3` from 2.6.0 to 2.6.3 - [Release notes](https://github.com/urllib3/urllib3/releases)
  - [Changelog](https://github.com/urllib3/urllib3/blob/main/CHANGES.rst) -
  [Commits](https://github.com/urllib3/urllib3/compare/2.6.0...2.6.3)

--- updated-dependencies: - dependency-name: urllib3 dependency-version: 2.6.3

dependency-type: indirect

dependency-group: pip ...

Signed-off-by: dependabot[bot] <support@github.com>

### Documentation

- Add pipx installation instructions and update repository metadata in pyproject.toml
  ([`447a75f`](https://github.com/flumi3/markdown-refcheck/commit/447a75fc98c8d9bfee387f4372ffd106d76a7b43))


## v0.4.1 (2025-12-13)

### Bug Fixes

- Remove outdated reference to ideas.md in version_variables
  ([`04c4f46`](https://github.com/flumi3/markdown-refcheck/commit/04c4f46d0f33a605f799d3d8c6bf67fa62a633fc))

### Documentation

- Update badge links and remove outdated coverage badge in README.md
  ([`ca6d611`](https://github.com/flumi3/markdown-refcheck/commit/ca6d611fda0e6cf82047e2bd8e49456c7093860d))


## v0.4.0 (2025-12-13)

### Bug Fixes

- Ensure command line arguments are only parsed when not running under pytest
  ([`b36450b`](https://github.com/flumi3/markdown-refcheck/commit/b36450ba4d3b0f658b854ad2fa42f1528064c8ec))

- Ensure that all docs that reference refchecks version get updated on version update
  ([`750c3d0`](https://github.com/flumi3/markdown-refcheck/commit/750c3d0db050825b587c9ebe385eb69142b03b36))

- Ignore inline code fenced references as they are not real references
  ([`1b7cd7c`](https://github.com/flumi3/markdown-refcheck/commit/1b7cd7cfa3483205f744e3ebec52a322953b7ea3))

- Improve markdown reference validation and parsing
  ([`8f38107`](https://github.com/flumi3/markdown-refcheck/commit/8f38107b5650c4b079ec7ab63e70428e8363461f))

- Optimize regex patterns: replace greedy .+ with specific character classes -
  BASIC_REFERENCE_PATTERN: [^\]]+ for text, [^)]+ for links - INLINE_LINK_PATTERN: [^>]+ instead of
  .+ - Fix _drop_code_block_references: use list filtering instead of modifying during iteration -
  Implement _process_inline_links for processing angle-bracket enclosed links - Activate inline
  links validation in main processing loop - Fix header path resolution: resolve relative markdown
  file paths to absolute before checking for headers (fixes validation of other.md#header patterns)

- Move get_command_line_argumets() from parsers.py to new cli.py to break circular import
  ([`5cb49e7`](https://github.com/flumi3/markdown-refcheck/commit/5cb49e7e33ae95c9b2bf872964f94f4e5d949bb0))

- create new cli.py file and move CLI related code there - update settings.py - update parsers.py

- Outdated lockfile and qa
  ([`bc6ff4a`](https://github.com/flumi3/markdown-refcheck/commit/bc6ff4ac65cd3f772df48b3c228c6d3e07d90b63))

- Qa issues that were only on remote
  ([`146d50f`](https://github.com/flumi3/markdown-refcheck/commit/146d50f9f9d3a63e23f4191ed2ae26e3af7a6f46))

- **cd**: Update build command to ensure poetry is installed before building
  ([`7886095`](https://github.com/flumi3/markdown-refcheck/commit/78860959cc53324b607378a50bba92b020eadc22))

- **ci**: Add contents permission for deploy job
  ([`d66a31f`](https://github.com/flumi3/markdown-refcheck/commit/d66a31f50b1b8c8c7993de12a6936af09ccae9ca))

- **ci**: Comment out code coverage to codecov
  ([`968c632`](https://github.com/flumi3/markdown-refcheck/commit/968c632b995a7b9b0aedbb641f1b52dad1ea97d5))

### Chores

- Make QA happy :)
  ([`53d0a75`](https://github.com/flumi3/markdown-refcheck/commit/53d0a7572b4954fe2b52f4d46eaf054fb8e88305))

- also set line length to 100

- Only enable security updates for dependabot
  ([`49948cd`](https://github.com/flumi3/markdown-refcheck/commit/49948cd9c71b0070b8b5d0a0af58cfacddeb11e2))

- Remove obsolete publish-to-pypi workflow
  ([`5c71104`](https://github.com/flumi3/markdown-refcheck/commit/5c711042d50aeef82f9dfd4e1218116693519576))

- **dependabot**: Configure dependabot to apply security patches
  ([`f471032`](https://github.com/flumi3/markdown-refcheck/commit/f4710328d8a6ac4664184eec389f3d62ec322626))

Add `open-pull-requests-limit: 0`. This will prevent opening of pull requests for normal version
  bumps. Security updates will still be created.

- **deps**: Bump requests from 2.32.3 to 2.32.4
  ([#50](https://github.com/flumi3/markdown-refcheck/pull/50),
  [`d2383f4`](https://github.com/flumi3/markdown-refcheck/commit/d2383f4eafdaadadc1fa3d08b00bc5dde25a2408))

Bumps [requests](https://github.com/psf/requests) from 2.32.3 to 2.32.4. - [Release
  notes](https://github.com/psf/requests/releases) -
  [Changelog](https://github.com/psf/requests/blob/main/HISTORY.md) -
  [Commits](https://github.com/psf/requests/compare/v2.32.3...v2.32.4)

--- updated-dependencies: - dependency-name: requests dependency-version: 2.32.4

dependency-type: direct:production

update-type: version-update:semver-patch ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps**: Bump the pip group with 2 updates
  ([#52](https://github.com/flumi3/markdown-refcheck/pull/52),
  [`185db64`](https://github.com/flumi3/markdown-refcheck/commit/185db642a4202f44c578d6576bbf05ec44e6eb24))

--- updated-dependencies: - dependency-name: requests dependency-version: 2.32.4

dependency-type: direct:production

dependency-group: pip

- dependency-name: urllib3 dependency-version: 2.5.0

dependency-type: indirect

dependency-group: pip ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps**: Bump urllib3 in the pip group across 1 directory
  ([#80](https://github.com/flumi3/markdown-refcheck/pull/80),
  [`cee5d8b`](https://github.com/flumi3/markdown-refcheck/commit/cee5d8bcc690b35818e224a4f66d92d41760e370))

- **deps-dev**: Bump commitizen from 4.4.1 to 4.6.1
  ([#37](https://github.com/flumi3/markdown-refcheck/pull/37),
  [`ec4822f`](https://github.com/flumi3/markdown-refcheck/commit/ec4822f65f6c4bf52d49cd02db64b28515eef202))

Bumps [commitizen](https://github.com/commitizen-tools/commitizen) from 4.4.1 to 4.6.1. - [Release
  notes](https://github.com/commitizen-tools/commitizen/releases) -
  [Changelog](https://github.com/commitizen-tools/commitizen/blob/master/CHANGELOG.md) -
  [Commits](https://github.com/commitizen-tools/commitizen/compare/v4.4.1...v4.6.1)

--- updated-dependencies: - dependency-name: commitizen dependency-version: 4.6.1

dependency-type: direct:development

update-type: version-update:semver-minor ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps-dev**: Bump commitizen from 4.6.1 to 4.8.3
  ([#49](https://github.com/flumi3/markdown-refcheck/pull/49),
  [`4d114b3`](https://github.com/flumi3/markdown-refcheck/commit/4d114b3eefaaa4487c7c78de26dc7e4b9454caf7))

Bumps [commitizen](https://github.com/commitizen-tools/commitizen) from 4.6.1 to 4.8.3. - [Release
  notes](https://github.com/commitizen-tools/commitizen/releases) -
  [Changelog](https://github.com/commitizen-tools/commitizen/blob/master/CHANGELOG.md) -
  [Commits](https://github.com/commitizen-tools/commitizen/compare/v4.6.1...v4.8.3)

--- updated-dependencies: - dependency-name: commitizen dependency-version: 4.8.3

dependency-type: direct:development

update-type: version-update:semver-minor ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps-dev**: Bump pytest from 8.3.5 to 8.4.1
  ([#53](https://github.com/flumi3/markdown-refcheck/pull/53),
  [`c94ac98`](https://github.com/flumi3/markdown-refcheck/commit/c94ac98ec6cd58b100f39516ae0302f8233bd813))

Bumps [pytest](https://github.com/pytest-dev/pytest) from 8.3.5 to 8.4.1. - [Release
  notes](https://github.com/pytest-dev/pytest/releases) -
  [Changelog](https://github.com/pytest-dev/pytest/blob/main/CHANGELOG.rst) -
  [Commits](https://github.com/pytest-dev/pytest/compare/8.3.5...8.4.1)

--- updated-dependencies: - dependency-name: pytest dependency-version: 8.4.1

dependency-type: direct:development

update-type: version-update:semver-minor ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps-dev**: Bump pytest from 8.4.1 to 8.4.2
  ([#69](https://github.com/flumi3/markdown-refcheck/pull/69),
  [`ea9d07c`](https://github.com/flumi3/markdown-refcheck/commit/ea9d07cf232644b578fad26a529d512bb46c1e5a))

Bumps [pytest](https://github.com/pytest-dev/pytest) from 8.4.1 to 8.4.2. - [Release
  notes](https://github.com/pytest-dev/pytest/releases) -
  [Changelog](https://github.com/pytest-dev/pytest/blob/main/CHANGELOG.rst) -
  [Commits](https://github.com/pytest-dev/pytest/compare/8.4.1...8.4.2)

--- updated-dependencies: - dependency-name: pytest dependency-version: 8.4.2

dependency-type: direct:development

update-type: version-update:semver-patch ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps-dev**: Bump python-semantic-release from 10.3.1 to 10.4.1
  ([#73](https://github.com/flumi3/markdown-refcheck/pull/73),
  [`151cf92`](https://github.com/flumi3/markdown-refcheck/commit/151cf929d2f6095bac240c8c5707158b8751a9c6))

Bumps [python-semantic-release](https://github.com/python-semantic-release/python-semantic-release)
  from 10.3.1 to 10.4.1. - [Release
  notes](https://github.com/python-semantic-release/python-semantic-release/releases) -
  [Changelog](https://github.com/python-semantic-release/python-semantic-release/blob/master/CHANGELOG.rst)
  -
  [Commits](https://github.com/python-semantic-release/python-semantic-release/compare/v10.3.1...v10.4.1)

--- updated-dependencies: - dependency-name: python-semantic-release dependency-version: 10.4.1

dependency-type: direct:development

update-type: version-update:semver-minor ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps-dev**: Bump python-semantic-release from 9.21.0 to 9.21.1
  ([#38](https://github.com/flumi3/markdown-refcheck/pull/38),
  [`b2c89f3`](https://github.com/flumi3/markdown-refcheck/commit/b2c89f3e807ad4d3ef80bb6ae1bb1190d76c5299))

Bumps [python-semantic-release](https://github.com/python-semantic-release/python-semantic-release)
  from 9.21.0 to 9.21.1. - [Release
  notes](https://github.com/python-semantic-release/python-semantic-release/releases) -
  [Changelog](https://github.com/python-semantic-release/python-semantic-release/blob/master/CHANGELOG.rst)
  -
  [Commits](https://github.com/python-semantic-release/python-semantic-release/compare/v9.21...v9.21.1)

--- updated-dependencies: - dependency-name: python-semantic-release dependency-version: 9.21.1

dependency-type: direct:development

update-type: version-update:semver-patch ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps-dev**: Bump python-semantic-release from 9.21.1 to 10.3.1
  ([#61](https://github.com/flumi3/markdown-refcheck/pull/61),
  [`4da4e26`](https://github.com/flumi3/markdown-refcheck/commit/4da4e265528e7d54ebc6b6328654ef6e96c0f6a2))

Bumps [python-semantic-release](https://github.com/python-semantic-release/python-semantic-release)
  from 9.21.1 to 10.3.1. - [Release
  notes](https://github.com/python-semantic-release/python-semantic-release/releases) -
  [Changelog](https://github.com/python-semantic-release/python-semantic-release/blob/master/CHANGELOG.rst)
  -
  [Commits](https://github.com/python-semantic-release/python-semantic-release/compare/v9.21.1...v10.3.1)

--- updated-dependencies: - dependency-name: python-semantic-release dependency-version: 10.3.1

dependency-type: direct:development

update-type: version-update:semver-major ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps-dev**: Bump ruff from 0.11.2 to 0.11.8
  ([#36](https://github.com/flumi3/markdown-refcheck/pull/36),
  [`a720223`](https://github.com/flumi3/markdown-refcheck/commit/a7202239bbfeedf251066ccd7cbe07cd415ec476))

Bumps [ruff](https://github.com/astral-sh/ruff) from 0.11.2 to 0.11.8. - [Release
  notes](https://github.com/astral-sh/ruff/releases) -
  [Changelog](https://github.com/astral-sh/ruff/blob/main/CHANGELOG.md) -
  [Commits](https://github.com/astral-sh/ruff/compare/0.11.2...0.11.8)

--- updated-dependencies: - dependency-name: ruff dependency-version: 0.11.8

dependency-type: direct:development

update-type: version-update:semver-patch ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

### Continuous Integration

- Fix trusted publishing exchange failure
  ([`a8d2ee3`](https://github.com/flumi3/markdown-refcheck/commit/a8d2ee3bc03265aecd12bb66ef166a711e7b4765))

- Only upload one coverage report for python 3.12 and not every version that is tested
  ([`41480d2`](https://github.com/flumi3/markdown-refcheck/commit/41480d2b3e84a92c5654c57363490ce61d3264a6))

- Update ci workflows to new makefile setup and tools
  ([`c17632c`](https://github.com/flumi3/markdown-refcheck/commit/c17632cd344a487a6323b8671a56445db56bb91b))

### Documentation

- Add CONTRIBUTING.md and enhance documentation
  ([`ba00727`](https://github.com/flumi3/markdown-refcheck/commit/ba00727303d22ac2dc236a312d78cd49079b09ad))

- Document commit conventions and development workflow
  ([`7549cf3`](https://github.com/flumi3/markdown-refcheck/commit/7549cf3d2d6caa506b71cca44da849008fc69f6b))

- Add Commit Convention section explaining conventional commits format - Document which commit types
  trigger version bumps (feat, fix, perf) - Document types that don't trigger releases (docs, chore,
  ci, style, etc.) - Add practical examples of conventional commit messages - Document new version
  management make targets - Add codecov coverage badge to badges section - Remove development status
  notice (preparing for v1.0.0 stable release) - Update development commands documentation

- Fix mistake in pre commit usage example
  ([`43e8dad`](https://github.com/flumi3/markdown-refcheck/commit/43e8dadf766351a4d1dd0a72c947e2d2d8c97a26))

- Improve commit hook example
  ([`ab9e026`](https://github.com/flumi3/markdown-refcheck/commit/ab9e02609b5ab357cdcd1fe687518f6eea811019))

- Update CONTRIBUTING.md with coverage requirements and test instructions and modify README.md for
  Codecov token visibility
  ([`99252b4`](https://github.com/flumi3/markdown-refcheck/commit/99252b4a05f3555beee484ceb53fa4cf3597d75d))

### Features

- Add makefile QA and test setup
  ([`e33ff96`](https://github.com/flumi3/markdown-refcheck/commit/e33ff96156b7ef75e0e28fd2af01bf2cd53faa9f))

- create makefile for running and grouping QA and test commands - add pytest-cov, mypy, vulture, and
  deptry to dev dependencies. - configure vulture with minimum confidence and excluded specific
  patterns. - set up per-rule ignores for deptry. - configure mypy with Python version and warning
  options.

- Add version management commands and pre-commit hook setup
  ([`9536935`](https://github.com/flumi3/markdown-refcheck/commit/95369355da0751e32c4f0a12eb02c66bd57218b6))

- Update make init to auto-install pre-commit hooks - Add make bump-version to preview next version
  - Add make changelog to show unreleased changes - Add make check-version to display current/next
  versions - Add make update-hooks to keep pre-commit hooks current

- Configure commitizen and semantic-release for v1.0.0 transition
  ([`9cd0282`](https://github.com/flumi3/markdown-refcheck/commit/9cd02823a414eed8f7e0cccf59c583ead80e6b2f))

- Add [tool.commitizen] section with version sync and changelog bumping - Update
  [tool.semantic_release] with angular parser and major_on_zero=true - Simplify build_command to use
  'poetry build' directly - Enable Dependabot for pip and github-actions (5 PR limit each) - Create
  .pre-commit-config.yaml with commitizen commit-msg hook - Add pre-commit to dev dependencies

- Modernize CI/CD workflows with Poetry caching and codecov integration
  ([`56bf8fc`](https://github.com/flumi3/markdown-refcheck/commit/56bf8fc0f2999ac98a3ad3435bf650b90db5fc36))

- Replace curl-based Poetry installation with snok/install-poetry@v1 - Enable isolated virtual
  environments (.venv in project root) for caching - Upgrade setup-python from v2/v4 to v5 for
  consistency - Add dependency caching with GitHub Actions cache - Add codecov integration with XML
  coverage reports and artifacts - Fix build-validation.yml matrix strategy with explicit job
  definitions - Add validation for all PR commits using cz check - Create version-preview workflow
  for automatic version bump detection - Remove redundant publish-to-pypi.yml workflow

### Refactoring

- Improve CLI argument parsing exit behavior
  ([`f89c742`](https://github.com/flumi3/markdown-refcheck/commit/f89c742ed39e3304d00040e92659d1570c433534))

- Add sys.exit(0) when no paths provided for cleaner UX - Print help message and exit cleanly
  instead of continuing

- Improve code quality and type safety
  ([`4abcd26`](https://github.com/flumi3/markdown-refcheck/commit/4abcd26f1d9260e74ecbfbbabf7265f69fa07aeb))

- Replace mutable default arguments with None in utils.py: -
  get_markdown_files_from_dir(exclude=None) - get_markdown_files_from_args(exclude=None) - Add
  proper return type hints (list[str]) to: - load_exclusion_patterns() -
  get_markdown_files_from_dir() - get_markdown_files_from_args() - Fix logging configuration to
  preserve error messages in non-verbose mode - Change handler level from CRITICAL to WARNING

### Testing

- Add new test files and expand existing tests
  ([`f914dea`](https://github.com/flumi3/markdown-refcheck/commit/f914dea34798354c6a5b729d2c9a17d1a015e82a))

- **`tests/test_parsers.py`** (27 tests) - Covers `MarkdownParser` class and all parsing methods -
  Tests code block filtering (critical for correctness) - Tests all reference types (basic, images,
  inline links) - Tests edge cases and error handling

- **`tests/test_main.py`** (20 tests) - Covers `ReferenceChecker` class - Covers `main()`
  orchestration function - Tests broken/valid reference detection - Tests remote checking with
  mocked HTTP responses - Tests summary printing and sorting

- **`tests/test_cli.py`** (18 tests) - Covers all CLI arguments and flags - Tests short and long
  flag variants - Tests flag combinations - Tests help/exit behavior

- **`tests/test_settings.py`** (15 tests) - Covers `Settings` class initialization - Tests all
  property accessors - Tests `is_valid()` method - Tests pytest detection logic

- **`tests/test_validators/test_remote_reference.py`** (16 tests) - Covers
  `is_valid_remote_reference()` function - Tests various HTTP status codes - Tests timeout and
  connection errors - Tests SSL certificate errors

- **`tests/test_utils.py`** - Added 7 tests for `load_exclusion_patterns()` - Tests with
  existing/missing `.refcheckignore` - Tests whitespace handling - Tests empty files and comments

- Create test infrastructure
  ([`d80e598`](https://github.com/flumi3/markdown-refcheck/commit/d80e598d09b889dde4d0326ac40646d54587cf55))

- Created `tests/conftest.py` with centralized fixtures: - Settings mocks for all flag combinations
  - HTTP request mocks (success, 404, timeout, SSL errors) - File system helpers (temp files,
  directory structures) - Common test data (sample markdown content)

- Created `tests/fixtures/` directory structure: - `valid/` - Valid markdown with various reference
  types - `code_blocks/` - Code block edge cases - `broken_refs/` - Intentionally broken references
  - `edge_cases/` - Malformed syntax and special characters

- Enhance test coverage configuration and enforce coverage thresholds
  ([`a33f889`](https://github.com/flumi3/markdown-refcheck/commit/a33f889b263eb440ddef3a755de492d2919c3d9b))


## v0.3.0 (2025-03-29)

### Chores

- Enable manual run of workflows
  ([`a52c18b`](https://github.com/flumi3/markdown-refcheck/commit/a52c18b49f5d479291ee5f8c3d8f1a8b1aec4669))

### Continuous Integration

- Add workflow template for pypi publishing
  ([`bf6f404`](https://github.com/flumi3/markdown-refcheck/commit/bf6f4049070e96aec80b1afab320b625192d9a83))

### Documentation

- Add badges
  ([`0ce4e3f`](https://github.com/flumi3/markdown-refcheck/commit/0ce4e3f6256f1228103a19cbe186044d785149db))

- How to publish to pypi with poetry
  ([`ecc1e86`](https://github.com/flumi3/markdown-refcheck/commit/ecc1e86d6211548634207be53c39c40324bf5168))

### Features

- Enable refcheck to be used as pre-commit hook
  ([`39d77ad`](https://github.com/flumi3/markdown-refcheck/commit/39d77adda324e0331c6d5a241158cba1ac846ff5))


## v0.2.0 (2025-03-28)

### Bug Fixes

- Add fetch depth to checkout so semantic release finds tags
  ([`c71804a`](https://github.com/flumi3/markdown-refcheck/commit/c71804a457a02de32c34a0d2dcc81d8f0d8e4013))

- Add write permission
  ([`b44e18b`](https://github.com/flumi3/markdown-refcheck/commit/b44e18ba5f6518f57098b09a4fb2ac42011b719c))

- Attempt to fix warning "no release corresponds" from semantic release
  ([`1a5a9cc`](https://github.com/flumi3/markdown-refcheck/commit/1a5a9cc0e7be7a30498b5a17b4d0a83feda285c2))

- Dependency install with poetry
  ([`afec62b`](https://github.com/flumi3/markdown-refcheck/commit/afec62b7e0b6b3c036addd1e0544b9ec6eddaa2c))

- Use curl for poetry install in ci workflow
  ([`308ec94`](https://github.com/flumi3/markdown-refcheck/commit/308ec94744a7f50161c882b29fa2029b242e2285))

- **cicd**: Take real pypa action version
  ([`6638d3a`](https://github.com/flumi3/markdown-refcheck/commit/6638d3a5a7b0e32679a64fbeb0474f3bc6d6956e))

### Chores

- Add name to build job
  ([`fd6ec59`](https://github.com/flumi3/markdown-refcheck/commit/fd6ec5979b79175424f2e96f687969800d01bede))

- **deps-dev**: Bump commitizen from 4.2.2 to 4.4.1
  ([#22](https://github.com/flumi3/markdown-refcheck/pull/22),
  [`70afcca`](https://github.com/flumi3/markdown-refcheck/commit/70afcca83009ba5fd5dbada14eca8ab476832e97))

Bumps [commitizen](https://github.com/commitizen-tools/commitizen) from 4.2.2 to 4.4.1. - [Release
  notes](https://github.com/commitizen-tools/commitizen/releases) -
  [Changelog](https://github.com/commitizen-tools/commitizen/blob/master/CHANGELOG.md) -
  [Commits](https://github.com/commitizen-tools/commitizen/compare/v4.2.2...v4.4.1)

--- updated-dependencies: - dependency-name: commitizen dependency-type: direct:development

update-type: version-update:semver-minor ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps-dev**: Bump pytest from 8.3.4 to 8.3.5
  ([#23](https://github.com/flumi3/markdown-refcheck/pull/23),
  [`dcd2b38`](https://github.com/flumi3/markdown-refcheck/commit/dcd2b3889137896b292bf04419e0e52a53d9bf19))

Bumps [pytest](https://github.com/pytest-dev/pytest) from 8.3.4 to 8.3.5. - [Release
  notes](https://github.com/pytest-dev/pytest/releases) -
  [Changelog](https://github.com/pytest-dev/pytest/blob/main/CHANGELOG.rst) -
  [Commits](https://github.com/pytest-dev/pytest/compare/8.3.4...8.3.5)

--- updated-dependencies: - dependency-name: pytest dependency-type: direct:development

update-type: version-update:semver-patch ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps-dev**: Bump python-semantic-release from 9.20.0 to 9.21.0
  ([#21](https://github.com/flumi3/markdown-refcheck/pull/21),
  [`f1a3ad7`](https://github.com/flumi3/markdown-refcheck/commit/f1a3ad7452916c490c64c819880de572d6415df8))

Bumps [python-semantic-release](https://github.com/python-semantic-release/python-semantic-release)
  from 9.20.0 to 9.21.0. - [Release
  notes](https://github.com/python-semantic-release/python-semantic-release/releases) -
  [Changelog](https://github.com/python-semantic-release/python-semantic-release/blob/master/CHANGELOG.rst)
  -
  [Commits](https://github.com/python-semantic-release/python-semantic-release/compare/v9.20...v9.21)

--- updated-dependencies: - dependency-name: python-semantic-release dependency-type:
  direct:development

update-type: version-update:semver-minor ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps-dev**: Bump ruff from 0.11.0 to 0.11.2
  ([#27](https://github.com/flumi3/markdown-refcheck/pull/27),
  [`0913ac6`](https://github.com/flumi3/markdown-refcheck/commit/0913ac6ce5892e0c5d4e446d6040a8c38066e87e))

Bumps [ruff](https://github.com/astral-sh/ruff) from 0.11.0 to 0.11.2. - [Release
  notes](https://github.com/astral-sh/ruff/releases) -
  [Changelog](https://github.com/astral-sh/ruff/blob/main/CHANGELOG.md) -
  [Commits](https://github.com/astral-sh/ruff/compare/0.11.0...0.11.2)

--- updated-dependencies: - dependency-name: ruff dependency-type: direct:development

update-type: version-update:semver-patch ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

- **deps-dev**: Bump ruff from 0.9.7 to 0.11.0
  ([#26](https://github.com/flumi3/markdown-refcheck/pull/26),
  [`da9f7a3`](https://github.com/flumi3/markdown-refcheck/commit/da9f7a3e3d71bcf078f5b51db42926e2990bc4dc))

Bumps [ruff](https://github.com/astral-sh/ruff) from 0.9.7 to 0.11.0. - [Release
  notes](https://github.com/astral-sh/ruff/releases) -
  [Changelog](https://github.com/astral-sh/ruff/blob/main/CHANGELOG.md) -
  [Commits](https://github.com/astral-sh/ruff/compare/0.9.7...0.11.0)

--- updated-dependencies: - dependency-name: ruff dependency-type: direct:development

update-type: version-update:semver-minor ...

Signed-off-by: dependabot[bot] <support@github.com>

Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>

### Features

- Add semantic release workflow ([#18](https://github.com/flumi3/markdown-refcheck/pull/18),
  [`08dd9a6`](https://github.com/flumi3/markdown-refcheck/commit/08dd9a6d96900ff38f9e17d131bc4b0be90088ef))

* feat: semantic release

* rename ci in hope of that it reflects in github

* fix formatting

- **stdout**: Beautify tool output ([#29](https://github.com/flumi3/markdown-refcheck/pull/29),
  [`3cb53db`](https://github.com/flumi3/markdown-refcheck/commit/3cb53db116ffcdf417de9436ae657c8c7bf170c1))

- replace background color for flagging references BROKEN or OK with normal color to make it look a
  bit calmer - also add skipped references to stdout with a flag SKIPPED and color yellow - add
  colored output for configuration warnings like "remote check will be skipped" - add print
  statement to a checked markdown file saying No references found. if there were no references to
  check, so you don't get the impression something went wrong for that file. - improve print output
  a bit in general

### Refactoring

- Adjust to semantic release removing pypi publishing
  ([`aca8dc5`](https://github.com/flumi3/markdown-refcheck/commit/aca8dc5dd301cdddd4aff5cbf412e39f6d3e4686))

- Ci/cd workflow ([#19](https://github.com/flumi3/markdown-refcheck/pull/19),
  [`6998ef3`](https://github.com/flumi3/markdown-refcheck/commit/6998ef3ef1f5978b371eaa8f361d15e7b908ffbe))

* add workflow template for lint and test

* add build validation workflow

* replace release and ci with ci/cd workflow

* fix: poetry not found

* fix: add code checkout

* fix: seperate job for template use

### Testing

- Add tests for header_exists and is_valid_markdown_reference
  ([#20](https://github.com/flumi3/markdown-refcheck/pull/20),
  [`8e80a13`](https://github.com/flumi3/markdown-refcheck/commit/8e80a1331431a6b96b412544690a5b55afa03695))

* make normalize_header normalize underscores

* add tests for header_exists

* add tests for is_valid_markdown_reference

* add contributing section

* remove unused import


## v0.1.5 (2025-01-22)


## v0.1.4 (2025-01-17)


## v0.1.3 (2024-11-28)

### Refactoring

- Markdown file parsing
  ([`a5625f7`](https://github.com/flumi3/markdown-refcheck/commit/a5625f7965aeb271426aca1374de63d9157abddf))


## v0.1.2 (2024-11-27)

### Bug Fixes

- Release workflow poetry install ([#5](https://github.com/flumi3/markdown-refcheck/pull/5),
  [`e08b80f`](https://github.com/flumi3/markdown-refcheck/commit/e08b80f43035c3d99ec1d31453d96d1e281d535f))

* change workflow name * fix poetry install * add tests to flake8 check and resolve issues

### Features

- Automated dependency updates with Dependabot
  ([#4](https://github.com/flumi3/markdown-refcheck/pull/4),
  [`0fa58ff`](https://github.com/flumi3/markdown-refcheck/commit/0fa58ff14dd9a872eec264554c66c5463d50b021))

- Ci workflow ([#3](https://github.com/flumi3/markdown-refcheck/pull/3),
  [`c28e893`](https://github.com/flumi3/markdown-refcheck/commit/c28e893afc6c0fc4e24212097e1fb5431a3f90e4))

* add flake8 * create ci workflow * change python version to ^3.9

- Directories and paths are now specified together
  ([`a391558`](https://github.com/flumi3/markdown-refcheck/commit/a3915586e4ed50b69ab7fd7e7e3793d21776e7d0))

- remove the -d flag - improve usage output - adjust and improve tests

- Release workflow ([#2](https://github.com/flumi3/markdown-refcheck/pull/2),
  [`09843b6`](https://github.com/flumi3/markdown-refcheck/commit/09843b676316af83ac92e5482b5ecff30864511b))
