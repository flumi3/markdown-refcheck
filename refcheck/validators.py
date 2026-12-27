import os
import re
import logging
import threading
import requests
from concurrent.futures import Future, TimeoutError as FutureTimeoutError
from functools import lru_cache

from refcheck.settings import settings
from refcheck.parsers import Reference
from refcheck.utils import MAX_FILE_SIZE, is_special_file

logger = logging.getLogger()

REMOTE_DEADLINE = 15  # Seconds that checking one remote reference may take in total


def _no_auth(request: requests.PreparedRequest) -> requests.PreparedRequest:
    """Leave a request without credentials.

    Without an explicit auth handler, requests sends matching credentials from the user's .netrc
    file to any host that a Markdown file links to.
    """
    return request


def _send_head_request(url: str) -> requests.Response:
    """Request a remote reference without exposing the user's stored credentials."""
    if settings.insecure:
        requests.packages.urllib3.disable_warnings()  # type: ignore
    try:
        url_credentials = requests.utils.get_auth_from_url(url)  # e.g. https://user:password@host
        auth = url_credentials if any(url_credentials) else _no_auth
        return requests.head(url, timeout=5, verify=not settings.insecure, auth=auth)
    except requests.exceptions.RequestException:
        raise
    except ValueError as e:  # Some malformed URLs are not handled by requests
        raise requests.exceptions.InvalidURL(e) from e


def send_head_request(url: str) -> requests.Response:
    """Request a remote reference and give up after REMOTE_DEADLINE seconds.

    The timeout of requests only limits each single wait for data. A server that keeps sending a few
    bytes at a time could block the check for hours. A blocked request cannot be cancelled, so it
    runs in a daemon thread, which is abandoned at the deadline and does not delay the exit.
    """
    result: Future[requests.Response] = Future()

    def run() -> None:
        try:
            result.set_result(_send_head_request(url))
        except Exception as e:
            result.set_exception(e)

    threading.Thread(target=run, daemon=True).start()
    try:
        return result.result(timeout=REMOTE_DEADLINE)
    except FutureTimeoutError as e:
        raise requests.exceptions.Timeout(f"No response within {REMOTE_DEADLINE} seconds") from e


def is_valid_remote_reference(url: str) -> bool:
    """Check if online references are reachable."""
    try:
        response = send_head_request(url)
        if response.status_code >= 400:
            return False
    except Exception:
        logger.exception(f"Exception occurred while checking URL: {url}")
        return False
    else:
        return True


def _is_network_path(link: str) -> bool:
    """Check if Windows could resolve a link to a network share or device.

    Accessing such a path could send the user's login hash to a remote server. The link has to be
    checked as it was written, since shortened or joined paths can look harmless. The check does
    not depend on the platform, so that all users get the same results.
    """
    parts = link.replace("\\", "/").split("/")
    # Two leading slashes start a UNC or device path, "??" is an alternative device prefix
    return (len(parts) > 2 and parts[0] == parts[1] == "") or "??" in parts


def file_exists(origin_file_path: str, ref_file_path: str) -> bool:
    """Check if local file exists."""
    logger.info(f"Checking if file exists: {ref_file_path}")

    if _is_network_path(ref_file_path):
        logger.warning("Reference points to a network path. Skipping file access.")
        return False

    file_exists = False

    if ref_file_path.startswith("\\"):
        # This seems to be an absolute windows path (e.g. \file.md) but it's actually a relative path to the
        # file where the reference was made in. (I know, strange that this is valid...)
        logger.info(
            "Seemingly absolute reference path starts with backslash. Treating as relative path ..."
        )
        relative_ref = ref_file_path[1:]  # Remove leading backslash
        logger.info(f"{ref_file_path} -> {relative_ref}")
        if os.path.exists(relative_ref):
            file_exists = True
        else:
            logger.info("File does not exist.")

    elif ref_file_path.startswith("/"):
        # This is an absolute path. Some compilers (e.g. VS Code's MD compiler) allow absolute paths. If the user
        # enables this with the flag '--allow-absolute', we have to check if
        # 1. The file exists at the absolute path, or
        # 2. as a path relative to every possible subpart of the origin file path. This is because the reference could
        #   be seen as absolute reference to the current workspace.
        logger.warning("Reference is absolute.")

        if not settings.allow_absolute:
            logger.warning(
                "Absolute references are not allowed. Use the --allow-absolute flag to allow them."
            )
            return False

        # First, test the file with the absolute path
        logger.info("Checking if the file exists as an absolute path ...")
        abs_ref_path = os.path.abspath(ref_file_path)
        logger.info(f"-> '{abs_ref_path}'")
        if os.path.exists(abs_ref_path):
            file_exists = True
        else:
            logger.info("File does not exist as an absolute path.")

            # Strip the leading slash to convert the path to a relative path
            ref = ref_file_path[1:]

            # Get the absolute path of the file where the reference was made in, e.g., C:/Users/user/repo/docs/file.md
            absolute_file_path = os.path.abspath(origin_file_path)

            # Check if the file exists relative to the file in which the reference was made in
            logger.info(
                "Checking if the path exists relative to the file in which the reference was made in ..."
            )
            abs_ref_path = os.path.join(os.path.dirname(absolute_file_path), ref)
            logger.info(f"-> '{abs_ref_path}'.")

            if os.path.exists(abs_ref_path):
                file_exists = True
            else:
                # Traverse up the directory tree and test the relative path for each directory until we either
                # find the file, or cannot go up any further.
                logger.info(
                    "File does not exists there. Moving up the directory tree to find the file ..."
                )

                starting_dir = os.path.dirname(absolute_file_path)
                while True:
                    parent_dir = os.path.dirname(starting_dir)
                    abs_ref_path = os.path.join(parent_dir, ref)
                    logger.info(f"-> {abs_ref_path}")
                    if os.path.exists(abs_ref_path):
                        file_exists = True
                        break
                    else:
                        logger.info("File does not exist. Moving up the directory tree ...")
                        if parent_dir == starting_dir:
                            logger.info("Reached the root of the repository. Stopping search.")
                            break

                        starting_dir = parent_dir
    else:
        # It is a simple relative path. Check if the file exists relative to the file in which the reference was made in
        ref_file_path = os.path.join(os.path.dirname(origin_file_path), ref_file_path)
        logger.info(f"Path to check: {ref_file_path}")
        if os.path.exists(ref_file_path):
            file_exists = True

    if file_exists:
        logger.info("File exists!")
        return True
    else:
        logger.info("File does not exist.")
        return False


def _header_exists(file_path: str, header: str) -> bool:
    """Check if Markdown header exists in the given file."""
    # Use the real path, so that different spellings of a path share the same cache entry
    return _normalize_header(header) in _get_normalized_headers(os.path.realpath(file_path))


@lru_cache(maxsize=None)
def _get_normalized_headers(file_path: str) -> frozenset[str]:
    """Read all headers of a Markdown file. Cached, so that every file is only read once."""
    if is_special_file(file_path):
        logger.error(f"Not a regular file: {file_path}")
        return frozenset()
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read(MAX_FILE_SIZE + 1)
    except FileNotFoundError:
        logger.error(f"File not found: {file_path}")
        return frozenset()
    except (OSError, UnicodeDecodeError) as e:
        logger.error(f"Could not read file {file_path}: {e}")
        return frozenset()
    if len(content) > MAX_FILE_SIZE:
        logger.error(f"File is too large to check: {file_path}")
        return frozenset()
    return frozenset(
        _normalize_header(h) for h in re.findall(r"^#{1,6}\s+(.*)", content, re.MULTILINE)
    )


def _normalize_header(header: str) -> str:
    """Normalize header to match Markdown link format."""
    return re.sub(
        r"[^a-zA-Z0-9 -]",
        "",
        header.strip().lower().replace("_", " ").replace(" ", "-"),
    )


def is_valid_markdown_reference(ref: Reference) -> bool:
    """Check if markdown references are reachable.

    Args:
        ref (Reference): Reference object containing the reference information.

    Returns:
        bool: True if the reference is valid and reachable, False otherwise.
    """
    if _is_network_path(ref.link.split("#", 1)[0]):
        logger.warning("Reference points to a network path. Skipping file access.")
        return False

    if ref.link.startswith("#"):
        logger.info("Reference is a header in the same Markdown file.")
        referenced_header = ref.link[1:]  # Remove leading `#`
        target_path = ref.file_path
    elif "#" in ref.link:
        logger.info("Reference is a header in another Markdown file.")
        referenced_file, referenced_header = ref.link.split("#", 1)
        target_path = referenced_file
    else:
        # Reference is a Markdown file
        referenced_file = ref.link
        referenced_header = None
        target_path = referenced_file

    # Check if the referenced file exists
    if not ref.link.startswith(
        "#"
    ):  # Skip if the reference is a header in the same file because the file exists
        if not file_exists(ref.file_path, target_path):
            return False
        # Resolve the absolute path for header checking
        abs_target_path = os.path.join(os.path.dirname(ref.file_path), target_path)
    else:
        # For same-file references, use the origin file path
        abs_target_path = ref.file_path

    # Check if the referenced header exists
    if referenced_header and not _header_exists(abs_target_path, referenced_header):
        logger.info(f"Referenced header does not exist in {abs_target_path}: {referenced_header}")
        return False

    return True
