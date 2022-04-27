"""tests for the app/"""

from flask import app


def test_health():
    """Test the health endpoint."""
    response = app.test_client().get("/health")

    assert response.status_code == 200
    assert response.data.decode("utf-8") == "Testing, Flask!"
