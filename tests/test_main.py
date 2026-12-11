"""Tests for the command line entry point."""

from unittest import mock

import pytest

from codingtest import __main__ as cli
from codingtest import __version__


def test_defaults_bind_to_localhost() -> None:
    args = cli.parse_args([])

    assert (args.host, args.port, args.debug) == ("127.0.0.1", 5000, False)


def test_main_runs_server_with_arguments() -> None:
    with mock.patch("flask.Flask.run") as run:
        cli.main(["--host", "0.0.0.0", "--port", "8080"])  # noqa: S104

    run.assert_called_once_with(host="0.0.0.0", port=8080, debug=None)  # noqa: S104


def test_version_flag(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as excinfo:
        cli.parse_args(["--version"])

    assert excinfo.value.code == 0
    assert capsys.readouterr().out.strip() == __version__


def test_debug_flag_enables_debugger() -> None:
    with mock.patch("flask.Flask.run") as run:
        cli.main(["--debug"])

    run.assert_called_once_with(host="127.0.0.1", port=5000, debug=True)
