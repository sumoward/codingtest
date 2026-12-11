"""Flask application factory, routes and HTTP hardening."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from flask import Blueprint, Flask, Response, current_app, jsonify
from werkzeug.exceptions import HTTPException

from codingtest._version import __version__

ENV_PREFIX = "CODINGTEST"

SECURITY_HEADERS: Mapping[str, str] = {
    "Content-Security-Policy": "default-src 'none'; frame-ancestors 'none'",
    "Cross-Origin-Resource-Policy": "same-origin",
    "Referrer-Policy": "no-referrer",
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
}

api = Blueprint("api", __name__)


@api.get("/")
def index() -> Response:
    """Describe the service."""
    return jsonify(
        name=current_app.config["SERVICE_NAME"],
        version=current_app.config["VERSION"],
        endpoints=["/", "/health"],
    )


@api.get("/health")
def health() -> Response:
    """Report that the service is alive."""
    response = jsonify(status="ok")
    response.headers["Cache-Control"] = "no-store"
    return response


def handle_http_error(error: HTTPException) -> Response:
    """Return HTTP errors as JSON instead of Flask's HTML pages."""
    status = error.code or 500
    response = jsonify(error=error.name, message=error.description, status=status)
    response.status_code = status
    for header, value in error.get_headers():
        if header.lower() != "content-type":
            response.headers[header] = value
    return response


def add_security_headers(response: Response) -> Response:
    """Set conservative security headers on every response."""
    for header, value in SECURITY_HEADERS.items():
        response.headers.setdefault(header, value)
    return response


def create_app(config: Mapping[str, Any] | None = None) -> Flask:
    """Build and configure the Flask application.

    Settings are read, in order of precedence, from ``config``, then from
    environment variables prefixed with ``CODINGTEST_`` (for example
    ``CODINGTEST_SERVICE_NAME``), then from the defaults below.

    Args:
        config: Optional settings that override everything else, mainly for tests.

    Returns:
        The configured application.
    """
    app = Flask(__name__)
    app.config.from_mapping(
        SERVICE_NAME="codingtest",
        VERSION=__version__,
        MAX_CONTENT_LENGTH=1024 * 1024,
    )
    app.json.sort_keys = False  # type: ignore[attr-defined]
    app.config.from_prefixed_env(ENV_PREFIX)
    if config is not None:
        app.config.from_mapping(config)

    app.register_blueprint(api)
    app.register_error_handler(HTTPException, handle_http_error)
    app.after_request(add_security_headers)
    return app
