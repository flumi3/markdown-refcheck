"""Tests for handling Markdown files and links from untrusted sources."""

import http.server
import logging
import os
import threading
import time
from unittest import mock

import pytest

from refcheck.log_conf import SanitizingFormatter
from refcheck.main import ReferenceChecker, main
from refcheck.parsers import BASIC_REFERENCE_PATTERN, MarkdownParser, Reference
from refcheck.utils import get_markdown_files_from_dir, sanitize_output
from refcheck.validators import file_exists, is_valid_markdown_reference, send_head_request

needs_fifo = pytest.mark.skipif(not hasattr(os, "mkfifo"), reason="requires named pipes")


def make_reference(link: str, file_path: str = "docs/file.md", is_remote: bool = False):
    return Reference(
        file_path=file_path, line_number=1, syntax=f"[x]({link})", link=link, is_remote=is_remote
    )


class TestNetworkPaths:
    """On Windows, accessing a network path can send the user's credentials to a server."""

    @pytest.mark.parametrize("link", [r"\\\host\share\x.png", r"\//host/share/x.png", r"\\/host/x"])
    def test_backslash_links_do_not_access_network_paths(self, link):
        with mock.patch("os.path.exists") as mock_exists:
            assert file_exists("docs/file.md", link) is False
        mock_exists.assert_not_called()

    @pytest.mark.parametrize("link", ["//host/share/x.png", r"/\host\share\x.png"])
    def test_absolute_links_do_not_access_network_paths(self, link, mock_settings_absolute):
        with mock.patch("os.path.exists") as mock_exists:
            assert file_exists("docs/file.md", link) is False
        mock_exists.assert_not_called()

    def test_markdown_links_do_not_access_network_paths(self):
        with (
            mock.patch("os.path.exists") as mock_exists,
            mock.patch("refcheck.validators.open", create=True) as mock_open,
        ):
            ref = make_reference(r"\\\host\share\x.md#header")
            assert is_valid_markdown_reference(ref) is False
        mock_exists.assert_not_called()
        mock_open.assert_not_called()

    def test_files_on_a_network_share_can_still_be_checked(self):
        with mock.patch("os.path.exists", return_value=True) as mock_exists:
            assert file_exists(r"//server/repo/file.md", "other.md") is True
        mock_exists.assert_called_once_with(os.path.join("//server/repo", "other.md"))


class TestRemoteCredentials:
    @pytest.fixture
    def server(self, tmp_path, monkeypatch):
        """Start a local server for which the .netrc file contains credentials."""
        received = []

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_HEAD(self):
                received.append(self.headers.get("Authorization"))
                self.send_response(200)
                self.end_headers()

            def log_message(self, *args):
                pass

        netrc = tmp_path / "netrc"
        netrc.write_text("machine 127.0.0.1 login dummy password dummy\n")
        netrc.chmod(0o600)
        monkeypatch.setenv("NETRC", str(netrc))
        monkeypatch.setenv("NO_PROXY", "127.0.0.1")
        with http.server.HTTPServer(("127.0.0.1", 0), Handler) as httpd:
            threading.Thread(target=httpd.serve_forever, daemon=True).start()
            yield f"127.0.0.1:{httpd.server_port}", received
            httpd.shutdown()

    def test_netrc_credentials_are_not_sent(self, server):
        host, received = server
        assert send_head_request(f"http://{host}/").status_code == 200
        assert received == [None]

    def test_credentials_in_the_url_are_sent(self, server):
        host, received = server
        send_head_request(f"http://user:pass@{host}/")
        assert received == ["Basic dXNlcjpwYXNz"]

    def test_checker_uses_safe_request(self, server):
        host, received = server
        checker = ReferenceChecker()
        with mock.patch("refcheck.main.settings") as mock_settings:
            mock_settings.check_remote = True
            checker.check_references([make_reference(f"http://{host}/", is_remote=True)])
        assert checker.broken_references == []
        assert received == [None]

    def test_malformed_url_is_broken(self):
        checker = ReferenceChecker()
        with mock.patch("refcheck.main.settings") as mock_settings:
            mock_settings.check_remote = True
            checker.check_references([make_reference("http://[bad", is_remote=True)])
        assert len(checker.broken_references) == 1

    def test_certificate_error_mentions_insecure_flag(self, mock_http_ssl_error, caplog):
        checker = ReferenceChecker()
        with mock.patch("refcheck.main.settings") as mock_settings:
            mock_settings.check_remote = True
            checker.check_references([make_reference("https://example.com", is_remote=True)])
        assert len(checker.broken_references) == 1
        assert "--insecure" in caplog.text


class TestOutput:
    @pytest.mark.parametrize(
        "text, expected",
        [
            ("[x](a\n::error::b)", r"[x](a\n::error::b)"),
            ("a\r\x1b]0;title\x07\x9b", r"a\r\x1b]0;title\x07\x9b"),
            ("a\u202eb\u2028c", r"a\u202eb\u2028c"),
            ("##vso[task.setvariable variable=a]b", "# #vso[task.setvariable variable=a]b"),
            ("a ##[section]b", "a # #[section]b"),
            ("::error::file.md", ": :error::file.md"),
            ("docs/ünï → 日本.md:1: [a](b#c)", "docs/ünï → 日本.md:1: [a](b#c)"),
            (r"docs\new\file.md", r"docs\new\file.md"),
        ],
    )
    def test_sanitize_output(self, text, expected):
        assert sanitize_output(text) == expected

    @pytest.mark.parametrize("quiet", [True, False])
    def test_printed_references_cannot_contain_commands(self, quiet, capsys):
        checker = ReferenceChecker()
        ref = make_reference("a\n##vso[task.setvariable variable=a]b\n::error::c\x1b[2J")
        with (
            mock.patch("refcheck.main.settings") as mock_settings,
            mock.patch("refcheck.utils.settings") as mock_utils_settings,
        ):
            mock_settings.check_remote = False
            mock_settings.quiet = mock_utils_settings.quiet = quiet
            mock_utils_settings.no_color = True
            checker.check_references([ref])
            checker.print_summary()
        output = capsys.readouterr().out
        assert "task.setvariable" in output
        assert "##vso[" not in output
        assert "\n::" not in output
        assert "\x1b" not in output

    def test_log_messages_cannot_contain_commands(self):
        record = logging.LogRecord(
            "x", logging.INFO, "f", 1, "a\n::error::b ##vso[c]d\x1b", None, None
        )
        output = SanitizingFormatter("%(message)s").format(record)
        assert output == "a\n| : :error::b # #vso[c]d\\x1b"


class TestSpecialFiles:
    @needs_fifo
    def test_header_link_to_special_file_is_broken(self, tmp_path):
        os.mkfifo(tmp_path / "pipe")  # Opening it would block forever
        ref = make_reference("pipe#header", file_path=str(tmp_path / "file.md"))
        assert is_valid_markdown_reference(ref) is False

    def test_header_link_to_directory_is_broken(self, tmp_path):
        (tmp_path / "directory").mkdir()
        ref = make_reference("directory#header", file_path=str(tmp_path / "file.md"))
        assert is_valid_markdown_reference(ref) is False

    def test_header_link_to_binary_file_is_broken(self, tmp_path):
        (tmp_path / "image.png").write_bytes(b"\x89PNG\xff")
        ref = make_reference("image.png#header", file_path=str(tmp_path / "file.md"))
        assert is_valid_markdown_reference(ref) is False

    def test_header_link_to_large_file_is_broken(self, tmp_path):
        (tmp_path / "large.md").write_text("# Header\n" + "a" * 100)
        ref = make_reference("large.md#header", file_path=str(tmp_path / "file.md"))
        with mock.patch("refcheck.validators.MAX_FILE_SIZE", 50):
            assert is_valid_markdown_reference(ref) is False

    @needs_fifo
    def test_special_files_are_not_collected(self, tmp_path):
        os.mkfifo(tmp_path / "pipe.md")
        os.symlink(tmp_path / "pipe.md", tmp_path / "link.md")
        (tmp_path / "file.md").write_text("# Header")
        assert get_markdown_files_from_dir(str(tmp_path)) == [str(tmp_path / "file.md")]

    @pytest.mark.parametrize("content", [b"\xff", b"a" * 100])
    def test_unreadable_files_fail_the_check(self, tmp_path, content, capsys):
        file = tmp_path / "file.md"
        file.write_bytes(content)
        with (
            mock.patch("refcheck.main.settings") as mock_settings,
            mock.patch("refcheck.parsers.MAX_FILE_SIZE", 50),
            pytest.raises(SystemExit) as exc_info,
        ):
            mock_settings.paths = [str(file)]
            mock_settings.exclude = []
            mock_settings.verbose = False
            main()
        assert exc_info.value.code == 1
        assert "Error: " in capsys.readouterr().out


class TestParsingTime:
    @pytest.mark.parametrize(
        "content",
        [
            "<!--" * 50_000,
            "[" * 200_000,
            "[" * 200_000 + "]",
            "!" * 200_000,
            "[a](" * 50_000,
            "[a]()" * 40_000,
            "[a](b)" * 30_000,
            "`[a](b)`" * 25_000,
            "<http://" * 25_000,
            "<!-- refcheck-ignore" + " " * 200_000,
            "<!-- refcheck-ignore:" * 10_000,
            "<!-- refcheck-ignore-start -->\n" * 6_000,
            "<!-- refcheck-ignore --> a " * 7_000,
        ],
        ids=lambda content: content[:24].strip(),
    )
    def test_crafted_content_is_parsed_quickly(self, temp_markdown_file, content):
        file = temp_markdown_file(content)
        start = time.perf_counter()
        MarkdownParser().parse_markdown_file(file)
        # Takes well below a second. Quadratic matching would take up to several minutes.
        assert time.perf_counter() - start < 10

    @pytest.mark.parametrize(
        "content",
        [
            "[[a](b) ![c](d) !![e](f)[g](h)",
            "[a]() [](b) [a] (b) [a](b [c](d)",
            "[a\nb](c\nd) ][e](f) [g]](h) [i](j",
            "[a](b)](c) [d]([e](f))",
        ],
    )
    def test_basic_references_match_the_pattern(self, content):
        expected = [match.span() for match in BASIC_REFERENCE_PATTERN.finditer(content)]
        actual = [match.span() for match in MarkdownParser()._find_basic_references(content)]
        assert actual == expected
