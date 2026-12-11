"""Shared pytest fixtures."""

from collections.abc import Iterator

import pytest
from flask import Flask
from flask.testing import FlaskClient
from pytest_localserver.http import WSGIServer

from codingtest import create_app


@pytest.fixture
def app() -> Flask:
    """Return an application configured for testing."""
    return create_app({"TESTING": True})


@pytest.fixture
def client(app: Flask) -> FlaskClient:
    """Return a test client for the application."""
    return app.test_client()


@pytest.fixture
def live_server(app: Flask) -> Iterator[WSGIServer]:
    """Serve the application on a real local port."""
    server = WSGIServer(application=app)
    server.start()
    yield server
    server.stop()
