import re
import logging
from bisect import bisect_right
from itertools import accumulate
from re import Pattern, Match
from dataclasses import dataclass
from typing import Iterable, Iterator

from refcheck.utils import MAX_FILE_SIZE, sanitize_output

logger = logging.getLogger()

CODE_BLOCK_PATTERN = re.compile(r"```(?P<content>[\s\S]*?)```")
INLINE_CODE_PATTERN = re.compile(r"`(?P<content>[^`\n]+)`")
HTML_COMMENT_PATTERN = re.compile(r"<!--(?P<content>[\s\S]*?)-->")

# Refcheck ignore directives — support both <!-- and <!--- (2 or 3 dashes)
# The lengths are limited to keep the matching time linear for crafted input.
_IGNORE_REASON = r"\s{0,20}(?::.{0,1000}?)?\s{0,20}-->"
REFCHECK_IGNORE_PATTERN = re.compile(r"<!---?\s*refcheck-ignore" + _IGNORE_REASON)
REFCHECK_IGNORE_START_PATTERN = re.compile(r"<!---?\s*refcheck-ignore-start" + _IGNORE_REASON)
REFCHECK_IGNORE_END_PATTERN = re.compile(r"<!---?\s*refcheck-ignore-end" + _IGNORE_REASON)


# Basic Markdown references
# Match a linked image as the label before the plain text alternative can
# mistake the image destination for the outer link. Images are checked separately.
BASIC_REFERENCE_PATTERN = re.compile(
    r"!*\[(?P<text>!\[[^(){}\[\]]*\]\([^(){}\[\]]+\)|[^\]]+)\]\((?P<link>[^)]+)\)"
)
BASIC_IMAGE_PATTERN = re.compile(r"!\[(?P<text>[^(){}\[\]]*)\]\((?P<link>[^(){}\[\]]+)\)")  # ![]()

# Inline Links - <http://example.com>
INLINE_LINK_PATTERN = re.compile(r"<(?P<link>(?:https?://|mailto:)[^>]+)>")

RAW_LINK_PATTERN = re.compile(
    r"(^| )(?:(https?://\S+))"
)  # all links that are surrounded by nothing or spaces
HTML_LINK_PATTERN = re.compile(
    r"<a\s+(?:[^>]*?\s+)?href=([\"\'])(.*?)\1"
)  # <a href="http://example.com">

# Local File References - scripts, markdown files, and local images
HTML_IMAGE_PATTERN = re.compile(
    r"<img\s+(?:[^>]*?\s+)?src=([\"\'])(.*?)\1"
)  # <img src="image.png">


@dataclass
class Reference:
    """Data class to store reference information.

    Attributes:
        file_path: Path to the file where the reference was found.
        line_number: Line number where the reference was found.
        syntax: Syntax of the reference, e.g. `[text](link)`.
        link: The link part of the reference, e.g. `link` in `[text](link)`.
        is_remote: Whether the reference is a remote reference.
    """

    file_path: str
    line_number: int
    syntax: str
    link: str
    is_remote: bool

    def __str__(self):
        """Return a user-friendly string representation of the Reference."""
        remote_status = "Remote" if self.is_remote else "Local"
        return (
            f"Reference:\n"
            f"  File Path: {self.file_path}\n"
            f"  Line Number: {self.line_number}\n"
            f"  Syntax: {self.syntax}\n"
            f"  Link: {self.link}\n"
            f"  Status: {remote_status}"
        )


@dataclass
class ReferenceMatch:
    line_number: int
    match: Match


class MarkdownParser:
    def parse_markdown_file(self, file_path: str) -> dict[str, list[Reference]]:
        """Parse a markdown file to extract references.

        Args:
            file_path: Path to the markdown file.

        Returns:
            A dictionary containing lists of references found in the markdown file.
        """
        logger.info(f"Parsing markdown file: '{file_path}' ...")

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read(MAX_FILE_SIZE + 1)
        except FileNotFoundError:
            print(sanitize_output(f"Error: The file {file_path} was not found."))
            return {}
        except (IOError, UnicodeDecodeError) as e:
            print(
                sanitize_output(
                    f"Error: An I/O error occurred while reading the file {file_path}: {e}"
                )
            )
            return {}
        if len(content) > MAX_FILE_SIZE:
            print(sanitize_output(f"Error: The file {file_path} is too large to check."))
            return {}

        # Get all code blocks, such as ```python ... ```, or ```text``` for ensuring that found references are not part
        # of code blocks.
        logger.info("Extracting code blocks ...")
        code_blocks = self._find_matches_with_line_numbers(CODE_BLOCK_PATTERN, content)
        logger.info(f"Found {len(code_blocks)} code blocks.")

        # Get all inline code spans with backticks
        logger.info("Extracting inline code ...")
        inline_code = self._find_matches_with_line_numbers(INLINE_CODE_PATTERN, content)
        logger.info(f"Found {len(inline_code)} inline code spans.")

        # Get all HTML comments, such as <!-- ... -->
        logger.info("Extracting HTML comments ...")
        html_comments = self._find_matches_with_line_numbers(
            HTML_COMMENT_PATTERN, self._up_to_last(content, "-->")
        )
        logger.info(f"Found {len(html_comments)} HTML comments.")

        # Combine code blocks, inline code, and HTML comments for filtering
        all_code = code_blocks + inline_code + html_comments

        # Determine which lines should be ignored via refcheck-ignore directives.
        # Only filter against code blocks and inline code (not HTML comments), since
        # refcheck-ignore directives are themselves HTML comments.
        logger.info("Checking for refcheck-ignore directives ...")
        ignored_lines = self._get_ignored_lines(content, code_blocks + inline_code)

        # Get all references that look like this: [text](reference)
        logger.info("Extracting basic references ...")
        basic_reference_matches = self._add_line_numbers(
            self._find_basic_references(content), content
        )
        basic_reference_matches = [
            ref for ref in basic_reference_matches if not ref.match[0].startswith("!")
        ]
        logger.info(f"Found {len(basic_reference_matches)} basic reference matches:")
        for ref_match in basic_reference_matches:
            logger.info(ref_match.__repr__())

        basic_reference_matches = self._drop_code_references(basic_reference_matches, all_code)
        basic_reference_matches = self._drop_ignored_references(
            basic_reference_matches, ignored_lines
        )
        logger.info("Processing reference matches...")
        basic_references = self._process_basic_references(file_path, basic_reference_matches)

        # Get all image references that look like this: ![text](reference)
        logger.info("Extracting basic images ...")
        basic_image_matches = self._find_matches_with_line_numbers(BASIC_IMAGE_PATTERN, content)
        logger.info(f"Found {len(basic_image_matches)} basic images.")
        basic_image_matches = self._drop_code_references(basic_image_matches, all_code)
        basic_image_matches = self._drop_ignored_references(basic_image_matches, ignored_lines)
        basic_images = self._process_basic_references(file_path, basic_image_matches)

        logger.info("Extracting inline links ...")
        inline_link_matches = self._find_matches_with_line_numbers(
            INLINE_LINK_PATTERN, self._up_to_last(content, ">")
        )
        logger.info(f"Found {len(inline_link_matches)} inline links.")
        inline_link_matches = self._drop_code_references(inline_link_matches, all_code)
        inline_link_matches = self._drop_ignored_references(inline_link_matches, ignored_lines)
        inline_links = self._process_basic_references(file_path, inline_link_matches)

        return {
            "basic_references": basic_references,
            "basic_images": basic_images,
            "inline_links": inline_links,
        }

    def _drop_code_references(
        self, references: list[ReferenceMatch], code_sections: list[ReferenceMatch]
    ) -> list[ReferenceMatch]:
        """Drop references that are part of code blocks, inline code, or HTML comments."""
        logger.info(
            "Dropping references that are part of code blocks, inline code, or HTML comments ..."
        )

        # Filter out references whose source span is contained within a code/comment section span.
        # Position-based comparison prevents incorrectly dropping references that share the same
        # text as a commented-out or code-block reference but appear at a different location.
        filtered_references = []
        dropped_counter = 0

        # A reference is inside a section if any section that starts before it also ends after it.
        # The running maximum of the section ends allows checking this with a binary search.
        spans = sorted(section.match.span(0) for section in code_sections)
        section_starts = [start for start, _ in spans]
        furthest_ends = list(accumulate((end for _, end in spans), max))

        for ref in references:
            index = bisect_right(section_starts, ref.match.start(0)) - 1
            if index >= 0 and ref.match.end(0) <= furthest_ends[index]:
                logger.info(f"Dropping reference: {ref.match.group(0)}")
                dropped_counter += 1
            else:
                filtered_references.append(ref)

        if dropped_counter > 0:
            logger.info(f"Dropped {dropped_counter} references.")
        else:
            logger.info("No filtered references found.")

        return filtered_references

    def _is_remote_reference(self, link: str) -> bool:
        """Check if a link is a remote reference."""
        protocol_pattern = re.compile(
            r"^([a-zA-Z][a-zA-Z\d+\-.]*):.*"
        )  # matches anything that looks like a `protocol:`
        return bool(protocol_pattern.match(link))

    def _process_basic_references(
        self, file_path: str, matches: list[ReferenceMatch]
    ) -> list[Reference]:
        """Process basic references."""
        references: list[Reference] = []
        for match in matches:
            link = match.match.group("link")
            reference = Reference(
                file_path=file_path,
                line_number=match.line_number,
                syntax=match.match.group(0),
                link=link,
                is_remote=self._is_remote_reference(link),
            )
            references.append(reference)
        return references

    def _process_inline_links(
        self, file_path: str, matches: list[ReferenceMatch]
    ) -> list[Reference]:
        """Process inline links enclosed in angle brackets.

        Handles patterns like:
        - <http://example.com>
        - <a href="https://www.example.org">Example</a>
        - <img src="https://example.com/image.png" alt="Image">
        """
        references: list[Reference] = []
        for match in matches:
            link = match.match.group("link")
            reference = Reference(
                file_path=file_path,
                line_number=match.line_number,
                syntax=match.match.group(0),
                link=link,
                is_remote=self._is_remote_reference(link),
            )
            references.append(reference)
        return references

    def _get_ignored_lines(self, content: str, code_sections: list[ReferenceMatch]) -> set[int]:
        """Determine which lines should be ignored based on refcheck-ignore directives.

        Supports:
        - Single-line: ``<!-- refcheck-ignore -->`` (standalone → next line, inline → same line)
        - Block: ``<!-- refcheck-ignore-start -->`` ... ``<!-- refcheck-ignore-end -->``
        """
        ignored_lines: set[int] = set()

        # --- Single-line ignore directives ---
        ignore_matches = self._find_matches_with_line_numbers(REFCHECK_IGNORE_PATTERN, content)
        # Exclude single-line directives that also match the start/end patterns
        ignore_matches = [
            m
            for m in ignore_matches
            if not REFCHECK_IGNORE_START_PATTERN.match(m.match.group(0))
            and not REFCHECK_IGNORE_END_PATTERN.match(m.match.group(0))
        ]
        ignore_matches = self._drop_code_references(ignore_matches, code_sections)

        for m in ignore_matches:
            if self._is_standalone_comment(m.match, content):
                ignored_lines.add(m.line_number + 1)
            else:
                ignored_lines.add(m.line_number)

        # --- Block ignore directives ---
        start_matches = self._find_matches_with_line_numbers(REFCHECK_IGNORE_START_PATTERN, content)
        start_matches = self._drop_code_references(start_matches, code_sections)

        end_matches = self._find_matches_with_line_numbers(REFCHECK_IGNORE_END_PATTERN, content)
        end_matches = self._drop_code_references(end_matches, code_sections)

        total_lines = content.count("\n") + 1
        end_lines = [end.line_number for end in end_matches]
        next_line = 0  # Lines before this one were already handled by a previous block

        for start in start_matches:
            # Find the first end directive that comes after this start directive
            end_index = bisect_right(end_lines, start.line_number)
            first_line = max(start.line_number + 1, next_line)

            if end_index < len(end_lines):
                next_line = end_lines[end_index]
            else:
                logger.info(
                    f"Unmatched refcheck-ignore-start at line {start.line_number}, "
                    f"ignoring references until end of file."
                )
                next_line = total_lines + 1

            ignored_lines.update(range(first_line, next_line))

        if ignored_lines:
            logger.info(f"Ignoring references on lines: {sorted(ignored_lines)}")

        return ignored_lines

    def _is_standalone_comment(self, match: Match, content: str) -> bool:
        """Check if a comment is the only non-whitespace content on its line."""
        # Skip whitespace in both directions until the line ends or other content is found
        before = match.start(0) - 1
        while before >= 0 and content[before] != "\n" and content[before].isspace():
            before -= 1
        after = match.end(0)
        while after < len(content) and content[after] != "\n" and content[after].isspace():
            after += 1
        return (before < 0 or content[before] == "\n") and (
            after == len(content) or content[after] == "\n"
        )

    def _drop_ignored_references(
        self, references: list[ReferenceMatch], ignored_lines: set[int]
    ) -> list[ReferenceMatch]:
        """Drop references that are on ignored lines."""
        if not ignored_lines:
            return references

        filtered = []
        dropped_counter = 0

        for ref in references:
            if ref.line_number in ignored_lines:
                logger.info(f"Dropping ignored reference: {ref.match.group(0)}")
                dropped_counter += 1
            else:
                filtered.append(ref)

        if dropped_counter > 0:
            logger.info(f"Dropped {dropped_counter} ignored references.")

        return filtered

    def _find_matches_with_line_numbers(
        self, pattern: Pattern[str], text: str
    ) -> list[ReferenceMatch]:
        """Find regex matches along with their line numbers."""
        return self._add_line_numbers(re.finditer(pattern, text), text)

    def _add_line_numbers(self, matches: Iterable[Match], text: str) -> list[ReferenceMatch]:
        """Add line numbers to matches, which must be ordered by their position."""
        matches_with_line_numbers = []
        line_number = 1
        counted_until = 0
        for match in matches:
            line_number += text.count("\n", counted_until, match.start(0))
            counted_until = match.start(0)
            matches_with_line_numbers.append(ReferenceMatch(line_number=line_number, match=match))
        return matches_with_line_numbers

    def _up_to_last(self, text: str, terminator: str) -> str:
        """Cut off the text after the last terminator.

        No match can end there, but the regex engine would search all of it again for every
        unterminated opening.
        """
        index = text.rfind(terminator)
        return "" if index == -1 else text[: index + len(terminator)]

    def _find_basic_references(self, text: str) -> Iterator[Match]:
        """Yield the same matches as ``BASIC_REFERENCE_PATTERN.finditer()`` in linear time.

        Searching for ``](`` first avoids scanning the text again for every opening bracket.
        """
        end = text.rfind(")") + 1
        pos = 0
        while (close := text.find("](", pos, end)) != -1:
            # Try the opening bracket before the first ](, including for a linked image.
            segment_start = max(text.rfind("]", pos, close) + 1, pos)
            start = text.find("[", segment_start, close - 1)
            match = None
            if start != -1:
                while start > pos and text[start - 1] == "!":
                    start -= 1
                match = BASIC_REFERENCE_PATTERN.match(text, start)
            if match:
                yield match
            pos = match.end(0) if match else close + 1
