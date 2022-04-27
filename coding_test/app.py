"""The app."""
from flask import Flask

app = Flask(__name__)


@app.route("/health")
def health():
    """Check the app is alive."""
    return "it lives....!"


@app.route("/health")
def base():
    """Root."""
    return "base"


if __name__ == "__main__":
    app.run()
