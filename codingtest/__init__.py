"""A small Flask service used as a starting point for coding tests."""

from codingtest._version import __version__
from codingtest.app import create_app

__all__ = ["__version__", "create_app"]
