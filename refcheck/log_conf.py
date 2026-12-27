import logging

from refcheck.utils import sanitize_output


class SanitizingFormatter(logging.Formatter):
    """Escape untrusted content, such as links and file names, in log messages."""

    def format(self, record: logging.LogRecord) -> str:
        lines = super().format(record).split("\n")
        # Prefix continuation lines so that none of them can start with a CI logging command.
        return "\n| ".join(sanitize_output(line) for line in lines)


def setup_logging(verbose=False):
    # Get the root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG if verbose else logging.INFO)

    # Clear any existing handlers
    if root_logger.handlers:
        for handler in root_logger.handlers:
            root_logger.removeHandler(handler)

    # Create a console handler
    console_handler = logging.StreamHandler()

    if verbose:
        console_handler.setLevel(logging.INFO)
        console_formatter = SanitizingFormatter("[%(levelname)s]  %(message)s")
    else:
        console_handler.setLevel(logging.WARNING)
        console_formatter = SanitizingFormatter("%(asctime)s - %(message)s")

    console_handler.setFormatter(console_formatter)
    root_logger.addHandler(console_handler)
