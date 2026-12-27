import sys
import requests
import logging
from typing import List
from dataclasses import dataclass

from refcheck.settings import settings
from refcheck.log_conf import setup_logging
from refcheck.parsers import MarkdownParser, Reference
from refcheck.validators import file_exists, is_valid_markdown_reference, send_head_request
from refcheck.utils import (
    get_markdown_files_from_args,
    print_red,
    print_green,
    print_yellow,
    sanitize_output,
    ui_print,
)

logger = logging.getLogger()


@dataclass
class BrokenReference(Reference):
    status: str


def format_reference(ref: Reference) -> str:
    """Format a reference for printing. File names and link syntax are untrusted input."""
    return sanitize_output(f"{ref.file_path}:{ref.line_number}: {ref.syntax}")


class ReferenceChecker:
    def __init__(self) -> None:
        self.broken_references: List[BrokenReference] = []
        self.unreadable_files: List[str] = []

    def check_references(self, references: list[Reference]):
        for ref in references:
            logger.info(ref)

            if ref.is_remote and not settings.check_remote:
                logger.info("Skipping remote reference check.")
                status = print_yellow("SKIPPED")
            elif ref.is_remote and settings.check_remote:
                # Check if remote reference is reachable
                try:
                    response = send_head_request(ref.link)
                    if response.status_code < 400:
                        status = print_green("OK")
                    else:
                        logger.info(
                            f"Status code: {response.status_code}, Reason: {response.reason}"
                        )
                        status = print_red("BROKEN")
                        self.broken_references.append(
                            BrokenReference(**ref.__dict__, status=status)
                        )
                except requests.exceptions.RequestException as e:
                    logger.error(f"Error: Could not reach remote reference '{ref.link}': {e}")
                    if isinstance(e, requests.exceptions.SSLError):
                        logger.error("Use --insecure to skip TLS certificate verification.")
                    status = print_red("BROKEN")
                    self.broken_references.append(BrokenReference(**ref.__dict__, status=status))
            else:
                if ".md" in ref.link or "#" in ref.link:
                    if is_valid_markdown_reference(ref):
                        status = print_green("OK")
                    else:
                        status = print_red("BROKEN")
                        self.broken_references.append(
                            BrokenReference(**ref.__dict__, status=status)
                        )
                else:
                    if file_exists(ref.file_path, ref.link):
                        status = print_green("OK")
                    else:
                        status = print_red("BROKEN")
                        self.broken_references.append(
                            BrokenReference(**ref.__dict__, status=status)
                        )
            ui_print(f"{format_reference(ref)} - {status}")

    def print_summary(self):
        # Sort broken references by file_path and line_number
        if self.broken_references:
            self.broken_references = sorted(
                self.broken_references, key=lambda ref: (ref.file_path, ref.line_number)
            )

        if settings.quiet:
            # Quiet mode: minimal output, no decorative headers or dividers
            if self.broken_references:
                count_msg = f"[!] {len(self.broken_references)} broken references found:"
                print(print_red(count_msg))
                for broken_ref in self.broken_references:
                    print(format_reference(broken_ref))
            elif not self.unreadable_files:
                print(print_green("\U0001f389 No broken references!"))
            self._print_unreadable_files()
        else:
            # Normal mode: current behavior with headers and dividers
            print("\nReference check complete.")
            print("\n============================| Summary |=============================")

            if self.broken_references:
                count_msg = f"[!] {len(self.broken_references)} broken references found:"
                print(print_red(count_msg))
                for broken_ref in self.broken_references:
                    ui_print(format_reference(broken_ref))
            elif not self.unreadable_files:
                print(print_green("\U0001f389 No broken references!"))
            self._print_unreadable_files()

            print("====================================================================")

    def _print_unreadable_files(self):
        if self.unreadable_files:
            count_msg = f"[!] {len(self.unreadable_files)} files could not be read:"
            print(print_red(count_msg))
            for file in sorted(self.unreadable_files):
                print(sanitize_output(file))


def main() -> None:
    # On Windows the default console encoding (e.g. cp1252) cannot represent all Unicode
    # characters that may appear in markdown content.  Reconfigure stdout/stderr to UTF-8
    # so that references containing characters like '→' are printed correctly.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")

    # Check if settings configuration is valid
    if not settings.is_valid():
        sys.exit(1)

    # Setup logging based on the --verbose flag
    setup_logging(verbose=settings.verbose)

    check_remote: bool = settings.check_remote
    if not check_remote:
        ui_print(
            "[!] WARNING: Skipping remote reference check. Enable with arg --check-remote.",
            color_fn=print_yellow,
        )

    # Retrieve all markdown files specified by the user
    markdown_files = get_markdown_files_from_args(settings.paths, settings.exclude)
    if not markdown_files:
        print(print_red("[!] No Markdown files specified or found."))
        sys.exit(1)

    ui_print(f"\n[+] {len(markdown_files)} Markdown files to check.")
    for file in markdown_files:
        ui_print(sanitize_output(f"- {file}"))

    md_parser = MarkdownParser()
    checker = ReferenceChecker()

    for file in markdown_files:
        ui_print("\n" + sanitize_output(f"[+] FILE: {file}"))
        references = md_parser.parse_markdown_file(file)
        if not references:
            checker.unreadable_files.append(file)  # The parser already printed the reason
            continue

        basic_refs = references["basic_references"]
        logging.info(f"Checking {len(basic_refs)} basic references ...")
        checker.check_references(basic_refs)

        image_refs = references["basic_images"]
        logging.info(f"Checking {len(image_refs)} image references ...")
        checker.check_references(image_refs)

        inline_links = references["inline_links"]
        logging.info(f"Checking {len(inline_links)} inline links ...")
        checker.check_references(inline_links)

        if len(basic_refs) == 0 and len(image_refs) == 0 and len(inline_links) == 0:
            ui_print("No references found.")

    checker.print_summary()
    if checker.broken_references or checker.unreadable_files:
        sys.exit(1)  # Exit with failure if broken references or unreadable files found
    else:
        sys.exit(0)  # Exit with success if no broken references


if __name__ == "__main__":
    main()
