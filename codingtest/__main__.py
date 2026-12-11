"""Run the development server with ``python -m codingtest``."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from codingtest import __version__, create_app


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        prog="codingtest", description="Run the codingtest development server."
    )
    parser.add_argument(
        "--host",
        default="127.0.0.1",
        help="interface to bind (default: %(default)s)",
    )
    parser.add_argument(
        "--port", type=int, default=5000, help="port to bind (default: %(default)s)"
    )
    parser.add_argument(
        "--debug", action="store_true", help="enable the Flask debugger (local only)"
    )
    parser.add_argument("--version", action="version", version=__version__)
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> None:
    """Start the Flask development server.

    Use a WSGI server such as gunicorn in production; see the README.
    """
    args = parse_args(argv)
    create_app().run(host=args.host, port=args.port, debug=args.debug or None)


if __name__ == "__main__":
    main()
