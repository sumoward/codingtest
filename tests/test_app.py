"""Tests for the HTTP endpoints."""

import pytest
import requests
from flask.testing import FlaskClient
from pytest_localserver.http import WSGIServer

from codingtest import __version__, create_app
from codingtest.app import SECURITY_HEADERS


def test_health(client: FlaskClient) -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}
    assert response.headers["Cache-Control"] == "no-store"


def test_index_describes_service(client: FlaskClient) -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.get_json() == {
        "name": "codingtest",
        "version": __version__,
        "endpoints": ["/", "/health"],
    }


def test_unknown_route_returns_json_404(client: FlaskClient) -> None:
    response = client.get("/missing")

    assert response.status_code == 404
    body = response.get_json()
    assert body["status"] == 404
    assert body["error"] == "Not Found"


def test_wrong_method_returns_json_405(client: FlaskClient) -> None:
    response = client.post("/health")

    assert response.status_code == 405
    assert response.get_json()["error"] == "Method Not Allowed"
    assert set(response.headers["Allow"].split(", ")) == {"GET", "HEAD", "OPTIONS"}


@pytest.mark.parametrize("path", ["/", "/health", "/missing"])
def test_security_headers_on_every_response(client: FlaskClient, path: str) -> None:
    response = client.get(path)

    for header, value in SECURITY_HEADERS.items():
        assert response.headers[header] == value


def test_config_from_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CODINGTEST_SERVICE_NAME", "from-env")

    response = create_app().test_client().get("/")

    assert response.get_json()["name"] == "from-env"


def test_explicit_config_overrides_environment(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("CODINGTEST_SERVICE_NAME", "from-env")

    app = create_app({"SERVICE_NAME": "explicit"})

    assert app.test_client().get("/").get_json()["name"] == "explicit"


def test_health_over_real_http(live_server: WSGIServer) -> None:
    response = requests.get(f"{live_server.url}/health", timeout=5)

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
