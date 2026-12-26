"""Run once: creates the database and the first super admin."""
import getpass
from pathlib import Path

from werkzeug.security import generate_password_hash

import db
import security as sec
from app import create_app

app = create_app()
path = Path(app.config["DATABASE"])

if path.exists():
    raise SystemExit(f"Database already exists: {path}\nDelete it first if you want to start again.")

username = input("Super admin username: ").strip()
if not sec.USERNAME_RE.match(username):
    raise SystemExit("Use 3 to 30 letters, numbers, / _ . or -")

print("Password: at least 8 characters with letters and numbers. Typing stays invisible.")
password = getpass.getpass("Password: ")
problem = sec.password_problem(password, getpass.getpass("Repeat password: "))
if problem:
    raise SystemExit(problem)

db.create_tables(path)
con = db.connect(path)
con.execute("INSERT INTO users (username, full_name, role, password_hash) "
            "VALUES (?, 'Super Admin', 'superadmin', ?)",
            (username, generate_password_hash(password)))
con.close()
print("Done. Now run: python app.py")
