"""Entry point for a web host. Local use stays `python app.py`.

A host's WSGI file only needs: from wsgi import application
"""
import os
import secrets
from pathlib import Path

from app import app as application, init_db

KEY_FILE = Path(__file__).resolve().parent / "secret.key"


def load_secret_key():
    """Use TOURCOST_SECRET_KEY, or make a private key once and keep it."""
    if os.environ.get("TOURCOST_SECRET_KEY"):
        return os.environ["TOURCOST_SECRET_KEY"]
    try:
        # "x" fails if another worker got there first, so all workers share one key.
        with open(KEY_FILE, "x", opener=lambda path, flags: os.open(path, flags, 0o600)) as file:
            file.write(secrets.token_hex(32))
    except FileExistsError:
        pass
    key = KEY_FILE.read_text().strip()
    if not key:
        raise RuntimeError(f"{KEY_FILE} is empty. Delete it and reload the site.")
    return key


# Sign-in cookies travel only over https, so the site must be opened with https://
application.config.update(SECRET_KEY=load_secret_key(), SESSION_COOKIE_SECURE=True)
init_db()
