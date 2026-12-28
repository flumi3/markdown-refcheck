"""Tests for handling Markdown files and links from untrusted sources."""

import http.server
import logging
import ntpath
import os
import socket
import subprocess
import sys
import threading
import time
from unittest import mock

import pytest
import requests

from refcheck.log_conf import SanitizingFormatter, setup_logging
from refcheck.main import ReferenceChecker, main
from refcheck.parsers import BASIC_REFERENCE_PATTERN, MarkdownParser, Reference
from refcheck.utils import (
    CHECK_IGNORE_DEFAULTS,
    get_markdown_files_from_dir,
    load_exclusion_patterns,
    sanitize_output,
)
from refcheck.validators import (
    _is_network_path,
    file_exists,
    is_valid_markdown_reference,
    send_head_request,
)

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

    @pytest.mark.parametrize("allow_absolute", [True, False])
    @pytest.mark.parametrize(
        "link",
        [
            r"\\\host\share\x.md",
            r"\\host\share\x.md",
            r"\\host\share\..\..",
            r"\/host/share/../..",
            r"\\?\UNC\host\share\x.md",
            r"\\.\UNC\host\share\x.md",
            r"\\??\UNC\host\share\x.md",
            r"\??\UNC\host\share\..\..\..\..",
            "/??/UNC/host/share/x.md",
            "/a/../??/UNC/host/share/x.md",
            "//host/share/x.md",
        ],
    )
    def test_no_path_reaches_the_file_system(self, link, allow_absolute, mock_settings_absolute):
        """Test all file access with Windows path rules, where everything seems to exist."""
        mock_settings_absolute.allow_absolute = allow_absolute
        with (
            mock.patch("refcheck.validators.os") as mock_os,
            mock.patch("refcheck.validators.is_special_file") as mock_is_special_file,
            mock.patch("refcheck.validators.open", create=True) as mock_open,
        ):
            mock_os.path.join = ntpath.join
            mock_os.path.dirname = ntpath.dirname
            mock_os.path.exists.return_value = True
            assert file_exists("docs/file.md", link) is False
            assert is_valid_markdown_reference(make_reference(link)) is False
            assert is_valid_markdown_reference(make_reference(link + "#header")) is False
        mock_os.path.exists.assert_not_called()
        mock_os.path.realpath.assert_not_called()
        mock_is_special_file.assert_not_called()
        mock_open.assert_not_called()

    @pytest.mark.parametrize(
        "link",
        [
            "a.md",
            r"\a.md",
            "/a.md",
            "../a//b.md",
            "what??.md",
            "a.md?b=??",
            "#??",
            "/",
            "",
            "a/??b",
        ],
    )
    def test_other_links_are_not_network_paths(self, link):
        assert _is_network_path(link) is False

    def test_header_is_not_part_of_the_path(self, tmp_path):
        (tmp_path / "a.md").write_text("# q/??/x")
        ref = make_reference("a.md#q/??/x", file_path=str(tmp_path / "file.md"))
        assert is_valid_markdown_reference(ref) is True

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

    @pytest.mark.parametrize(
        "url", ["http://[bad", "http://a..b/", f"http://{'a' * 70}.localhost/", "http://€:p@host/"]
    )
    def test_malformed_url_is_broken(self, url):
        checker = ReferenceChecker()
        with mock.patch("refcheck.main.settings") as mock_settings:
            mock_settings.check_remote = True
            checker.check_references([make_reference(url, is_remote=True)])
        assert len(checker.broken_references) == 1

    def test_certificate_error_mentions_insecure_flag(self, mock_http_ssl_error, caplog):
        checker = ReferenceChecker()
        with mock.patch("refcheck.main.settings") as mock_settings:
            mock_settings.check_remote = True
            checker.check_references([make_reference("https://example.com", is_remote=True)])
        assert len(checker.broken_references) == 1
        assert "--insecure" in caplog.text


class TestSlowServer:
    """A server that keeps sending data slowly never triggers the timeout of requests."""

    @pytest.fixture
    def slow_server(self, monkeypatch):
        monkeypatch.setenv("NO_PROXY", "127.0.0.1")
        stop = threading.Event()

        def drip(connection):
            with connection:
                try:
                    connection.sendall(b"HTTP/1.1 200 OK\r\nX-Slow: ")
                    while not stop.wait(0.05):
                        connection.sendall(b"a")
                except OSError:
                    pass  # The client is gone

        def serve(listener):
            while True:
                try:
                    connection, _ = listener.accept()
                except OSError:
                    return  # The listener is closed
                threading.Thread(target=drip, args=(connection,), daemon=True).start()

        with socket.create_server(("127.0.0.1", 0)) as listener:
            threading.Thread(target=serve, args=(listener,), daemon=True).start()
            yield f"http://127.0.0.1:{listener.getsockname()[1]}/"
            stop.set()

    def test_request_stops_at_the_deadline(self, slow_server, monkeypatch):
        monkeypatch.setattr("refcheck.validators.REMOTE_DEADLINE", 0.5)
        start = time.monotonic()
        with pytest.raises(requests.exceptions.Timeout):
            send_head_request(slow_server)
        assert 0.5 <= time.monotonic() - start < 4

    def test_checker_reports_slow_server_as_broken(self, slow_server, monkeypatch):
        monkeypatch.setattr("refcheck.validators.REMOTE_DEADLINE", 0.5)
        checker = ReferenceChecker()
        with mock.patch("refcheck.main.settings") as mock_settings:
            mock_settings.check_remote = True
            checker.check_references([make_reference(slow_server, is_remote=True)])
        assert [ref.link for ref in checker.broken_references] == [slow_server]

    def test_abandoned_request_does_not_delay_the_exit(self, slow_server, tmp_path):
        """Run the real command, since waiting for threads happens when the process exits."""
        file = tmp_path / "file.md"
        file.write_text(f"[x]({slow_server})")
        script = (
            "import refcheck.main, refcheck.validators\n"
            "refcheck.validators.REMOTE_DEADLINE = 0.5\n"
            "refcheck.main.main()\n"
        )
        # With these variables, pytest-cov imports pytest, and refcheck then ignores its arguments
        env = {k: v for k, v in os.environ.items() if not k.startswith("COV_CORE")}
        result = subprocess.run(
            [sys.executable, "-c", script, str(file), "--check-remote"],
            env=env,
            capture_output=True,
            timeout=20,
        )
        assert result.returncode == 1
        assert b"1 broken references found" in result.stdout


class TestOutput:
    @pytest.mark.parametrize(
        "text, expected",
        [
            ("[x](a\n::error::b)", r"[x](a\n::error::b)"),
            ("a\r\x1b]0;title\x07\x9b", r"a\r\x1b]0;title\x07\x9b"),
            ("a\u202eb\u2028c\u200bd", r"a\u202eb\u2028c\u200bd"),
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

    def test_printed_file_names_cannot_contain_commands(self, tmp_path, capsys):
        directory = tmp_path / "x\n::error::a"
        try:
            directory.mkdir()
            (directory / "\n::error::b ##vso[c]d.md").write_text("text")
        except OSError:
            pytest.skip("file system does not support these names")
        with mock.patch("refcheck.main.settings") as mock_settings, pytest.raises(SystemExit):
            mock_settings.paths = [str(directory)]
            mock_settings.exclude = []
            mock_settings.verbose = False
            mock_settings.quiet = False
            main()
        output = capsys.readouterr().out
        assert "[+] FILE: " in output
        assert "[+] Searching for markdown files in " in output
        assert "\n::" not in output
        assert "##vso[" not in output

    @pytest.mark.parametrize("verbose", [True, False])
    def test_logging_uses_sanitizing_formatter(self, verbose):
        root_logger = logging.getLogger()
        handlers, level = root_logger.handlers[:], root_logger.level
        try:
            root_logger.handlers = []
            setup_logging(verbose=verbose)
            assert [type(handler.formatter) for handler in root_logger.handlers] == [
                SanitizingFormatter
            ]
        finally:
            root_logger.handlers = handlers
            root_logger.setLevel(level)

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
        output = capsys.readouterr().out
        assert "Error: " in output
        assert "1 files could not be read" in output
        assert "No broken references" not in output

    def test_files_are_only_read_once(self, tmp_path):
        (tmp_path / "target.md").write_text("# Header")
        source = str(tmp_path / "file.md")
        with mock.patch("refcheck.validators.open", create=True, side_effect=open) as mock_open:
            for prefix in ["", "./", ".//", "././", "../" + tmp_path.name + "/"]:
                ref = make_reference(prefix + "target.md#header", file_path=source)
                assert is_valid_markdown_reference(ref) is True
        mock_open.assert_called_once()


class TestIgnoreFile:
    @pytest.fixture(autouse=True)
    def working_directory(self, tmp_path, monkeypatch):
        monkeypatch.chdir(tmp_path)

    def test_symbolic_link_is_not_used(self, tmp_path, capsys):
        (tmp_path / "secret").write_text("TOKEN=dummy")
        try:
            os.symlink("secret", ".refcheckignore")
        except OSError:
            pytest.skip("symbolic links are not supported")
        assert load_exclusion_patterns() == CHECK_IGNORE_DEFAULTS
        assert "dummy" not in capsys.readouterr().out

    @pytest.mark.parametrize("content", [b"\xff", b"a" * 100])
    def test_unreadable_file_is_not_used(self, tmp_path, content):
        (tmp_path / ".refcheckignore").write_bytes(content)
        with mock.patch("refcheck.utils.MAX_FILE_SIZE", 50):
            assert load_exclusion_patterns() == CHECK_IGNORE_DEFAULTS


class TestLineNumbers:
    def test_line_numbers_after_wrapped_link(self, temp_markdown_file):
        file = temp_markdown_file("[a\nb](c\nd) [e](f)\n[g](h)\n")
        references = MarkdownParser().parse_markdown_file(file)["basic_references"]
        assert [ref.line_number for ref in references] == [1, 3, 4]

    def test_unterminated_ignore_block_includes_last_line(self, temp_markdown_file):
        file = temp_markdown_file("[a](b)\n<!-- refcheck-ignore-start -->\n[c](d)\n[e](f)")
        references = MarkdownParser().parse_markdown_file(file)["basic_references"]
        assert [ref.link for ref in references] == ["b"]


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
