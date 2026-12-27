import os
import re
import logging

from refcheck.settings import settings

logger = logging.getLogger()

IGNORE_FILE = ".refcheckignore"

CHECK_IGNORE_DEFAULTS = [
    ".git/",
    ".vscode/",
    ".idea/",
    "__pycache__/",
    "node_modules/",
    "venv/",
    ".venv/",
    ".pytest_cache/",
]

# Upper limit for the number of characters read from a single file
MAX_FILE_SIZE = 10 * 1024 * 1024

# Control characters (except tabs), line separators, zero-width characters and characters that
# change the text direction. Joiners are allowed, since some scripts and emojis need them.
UNSAFE_CHARACTER_PATTERN = re.compile(
    r"[\x00-\x08\x0a-\x1f\x7f-\x9f\u061c\u200b\u200e\u200f\u2028-\u202e\u2060\u2066-\u2069\ufeff]"
)
# CI logging commands that are recognized anywhere in a line, e.g. ##vso[...] or ##[...]
INLINE_CI_COMMAND_PATTERN = re.compile(r"##(?=\w*\[)")
# CI logging commands that are recognized at the start of a line, e.g. ::error::
LEADING_CI_COMMAND_PATTERN = re.compile(r"^(\s*):(?=:)")


def sanitize_output(text: str) -> str:
    """Make untrusted text safe to print on a single line of a terminal or CI log."""
    text = UNSAFE_CHARACTER_PATTERN.sub(
        lambda match: match.group(0).encode("unicode_escape").decode("ascii"), text
    )
    text = INLINE_CI_COMMAND_PATTERN.sub("# #", text)
    return LEADING_CI_COMMAND_PATTERN.sub(r"\1: ", text)


def is_special_file(path: str) -> bool:
    """Check if a path exists but is not a regular file, e.g. a device, pipe or directory."""
    return os.path.exists(path) and not os.path.isfile(path)


def _read_ignore_file() -> list[str] | None:
    """Return the lines of the .refcheckignore file, or None if there is no usable file."""
    # The exclusions are printed, so a symbolic link could reveal the content of any other file
    if os.path.islink(IGNORE_FILE):
        logger.warning(f"Not using {IGNORE_FILE}, because it is a symbolic link.")
        return None
    if not os.path.isfile(IGNORE_FILE):
        logger.info(f"Could not find {IGNORE_FILE}.")
        return None

    logger.info(f"Reading exclusions from {IGNORE_FILE}...")
    try:
        with open(IGNORE_FILE, "r", encoding="utf-8") as file:
            content = file.read(MAX_FILE_SIZE + 1)
    except (OSError, UnicodeDecodeError) as e:
        logger.warning(f"Could not read {IGNORE_FILE}: {e}")
        return None
    if len(content) > MAX_FILE_SIZE:
        logger.warning(f"Not using {IGNORE_FILE}, because it is too large.")
        return None
    return [line.strip() for line in content.split("\n") if line.strip()]


def load_exclusion_patterns() -> list[str]:
    """Read exclusions from the .refcheckignore file."""
    exclusions = _read_ignore_file()
    if exclusions is None:
        logger.info("Using default exclusions.")
        exclusions = CHECK_IGNORE_DEFAULTS

    ui_print(
        sanitize_output(f"[!] WARNING: Skipping these files and directories: {exclusions}"),
        color_fn=print_yellow,
    )
    return exclusions


def _is_path_excluded(path: str, exclude_set: set[str]) -> bool:
    """Check if a path should be excluded based on the exclude set.

    Handles both bare names (e.g. 'node_modules') that may appear anywhere in the
    path tree, and explicit relative/absolute paths (e.g. '../some/dir').
    """
    for ex in exclude_set:
        if path == ex or path.startswith(ex + os.sep):
            return True
        # Bare name with no separator: match against individual path components
        if os.sep not in ex and ex in path.split(os.sep):
            return True
    return False


def get_markdown_files_from_dir(root_dir: str, exclude: list[str] | None = None) -> list[str]:
    """Traverse the directory to get all markdown files."""
    if exclude is None:
        exclude = []
    ui_print(
        sanitize_output(f"[+] Searching for markdown files in {os.path.abspath(root_dir)} ...")
    )
    exclude_set = set(os.path.normpath(path) for path in exclude)
    markdown_files = []

    # Walk through the directory to get all markdown files
    for subdir, _, files in os.walk(root_dir):
        subdir_norm = os.path.normpath(subdir)
        if _is_path_excluded(subdir_norm, exclude_set):
            continue  # Skip excluded directories

        for file in files:
            file_path = os.path.join(subdir, file)
            file_path_norm = os.path.normpath(file_path)
            if file.endswith(".md") and file_path_norm not in exclude_set:
                if is_special_file(file_path):
                    ui_print(
                        sanitize_output(
                            f"[!] Warning: Skipping {file_path_norm}: not a regular file."
                        ),
                        color_fn=print_yellow,
                    )
                    continue
                markdown_files.append(file_path_norm)

    return markdown_files


def get_markdown_files_from_args(paths: list[str], exclude: list[str] | None = None) -> list[str]:
    """Retrieve all markdown files specified by the user."""
    # Read additional exclusions from the ignore file
    if exclude is None:
        exclude = []
    exclude += load_exclusion_patterns()

    exclude_set = set(os.path.normpath(path) for path in exclude)
    markdown_files = set()

    for path in paths:
        norm_path = os.path.normpath(path)
        if norm_path in exclude_set:
            continue
        if os.path.isdir(norm_path):
            markdown_files.update(get_markdown_files_from_dir(norm_path, exclude))
        elif os.path.isfile(norm_path):
            if norm_path.endswith(".md"):
                markdown_files.add(norm_path)
        else:
            ui_print(
                sanitize_output(f"[!] Warning: {path} is not a valid file or directory."),
                color_fn=print_yellow,
            )

    return list(markdown_files)


# ---------------------------------------------------------------------------
# UI helper – centralised printing respecting the ``--quiet`` flag
# ---------------------------------------------------------------------------
def ui_print(message: str, *, color_fn=None, end: str = "\n") -> None:
    """Print *message* only when the CLI is **not** in quiet mode.

    If *color_fn* is provided, it will be applied to the message before printing.
    Color functions (e.g., print_red, print_yellow) automatically respect the
    ``--no-color`` flag, so the message will either be colorized or plain text.

    The function defensively checks for the ``quiet`` attribute using ``getattr``
    so that unit tests which replace ``refcheck.utils.settings`` with a mock
    (which may not define ``quiet``) still behave correctly.
    """
    # Apply color function if provided
    if color_fn is not None:
        message = color_fn(message)

    # ``settings.quiet`` may be a MagicMock in tests; only suppress output when the
    # attribute is explicitly ``True``.
    if getattr(settings, "quiet", False) is not True:
        print(message, end=end)


def print_green_background(text: str) -> str:
    return text if settings.no_color else f"\033[42m{text}\033[0m"


def print_red_background(text: str) -> str:
    return text if settings.no_color else f"\033[41m{text}\033[0m"


def print_red(text: str) -> str:
    return text if settings.no_color else f"\033[31m{text}\033[0m"


def print_green(text: str) -> str:
    return text if settings.no_color else f"\033[32m{text}\033[0m"


def print_yellow(text: str) -> str:
    return text if settings.no_color else f"\033[33m{text}\033[0m"
