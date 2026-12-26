"""SQLite helpers. Every query uses ? parameters, which prevents SQL injection."""
import sqlite3
from pathlib import Path

from flask import current_app, g

SCHEMA = Path(__file__).with_name("schema.sql")


def connect(path):
    # isolation_level=None lets us write BEGIN / COMMIT ourselves
    con = sqlite3.connect(path, isolation_level=None, timeout=10)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con


def get_db():
    if "db" not in g:
        g.db = connect(current_app.config["DATABASE"])
    return g.db


def close_db(_error=None):
    con = g.pop("db", None)
    if con is not None:
        con.close()


def create_tables(path):
    con = connect(path)
    con.executescript(SCHEMA.read_text(encoding="utf-8"))
    con.close()


def log(actor, action):
    get_db().execute("INSERT INTO audit_log (actor, action) VALUES (?, ?)", (actor, action))
