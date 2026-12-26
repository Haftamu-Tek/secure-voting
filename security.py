"""Security controls: CSRF, role checks, validation, safe uploads."""
import hmac
import re
import secrets
from functools import wraps

from flask import abort, g, redirect, request, session, url_for

USERNAME_RE = re.compile(r"^[A-Za-z0-9/_.-]{3,30}$")
MAX_FAILS = 5
LOCK_SECONDS = 300


def csrf_token():
    if "csrf" not in session:
        session["csrf"] = secrets.token_urlsafe(32)
    return session["csrf"]


def check_csrf():
    if request.method == "POST":
        sent = request.form.get("csrf_token", "")
        if not hmac.compare_digest(sent.encode(), session.get("csrf", "").encode()) or not sent:
            abort(400)


def roles_required(*roles):
    """Server-side access control. Hiding a button is not enough."""
    def decorator(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            if g.user is None:
                return redirect(url_for("admin_login" if "voter" not in roles else "login"))
            if g.user["role"] not in roles:
                abort(403)
            return view(*args, **kwargs)
        return wrapped
    return decorator


def password_problem(password, confirm):
    if password != confirm:
        return "The two passwords do not match."
    if not 8 <= len(password) <= 128:
        return "Password must be 8 to 128 characters."
    if not re.search(r"[A-Za-z]", password) or not re.search(r"\d", password):
        return "Password must contain letters and numbers."
    return None


def image_extension(data):
    """Check the real file content, not the file name the user sent."""
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return ".png"
    if data.startswith(b"\xff\xd8\xff"):
        return ".jpg"
    return None


def csv_safe(value):
    """Stop spreadsheet formula injection in exported CSV files."""
    return "'" + value if value.startswith(("=", "+", "-", "@")) else value
