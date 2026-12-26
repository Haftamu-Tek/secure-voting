# Secure Online Voting System (Group 2)

Academic simulation. Use fictional data only.

## Run it (VS Code, Git Bash terminal)

Open the `secure_voting` folder in VS Code, then:

```bash
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
python init_db.py      # once: choose the super admin username and password
python app.py
```

Open http://127.0.0.1:5000. Stop the server with Ctrl+C.

If `getpass` seems to hang in Git Bash, run `winpty python init_db.py`.

## Login pages

| Who | Address |
|---|---|
| Students | http://127.0.0.1:5000/login |
| Admin and super admin | http://127.0.0.1:5000/admin/login |

## Stages of a voting

`draft -> open <-> closed -> finished -> released`

## Try it by hand

| # | Do this | Expected |
|---|---------|----------|
| 1 | `/admin/login` as super admin, create an admin | Admin listed |
| 2 | Create a voting, assign the admin | Voting opens in Manage |
| 3 | Add 2 candidates, import `sample_students.csv` | `activation_codes.csv` downloads |
| 4 | In a private window, activate a student | Can log in at `/login` |
| 5 | Open voting, student votes | Status changes to Voted |
| 6 | Student opens a candidate again | No vote button |
| 7 | Close, open again, close, finish | Each state is shown |
| 8 | Admin looks for Release | Not available |
| 9 | Super admin releases | Student sees Results |
| 10 | Student types `/admin` | 403 |
| 11 | Unassigned admin opens `/admin/voting/1` | 403 |
| 12 | Delete a student who voted | No delete button, only Disable |
| 13 | Delete the voting by typing its title | Voting removed |

A private window is needed because one browser window holds only one login.

## Automated tests

```bash
pip install pytest
python -m pytest -v
```

Take screenshots of both kinds of test for Chapter 5.

## Security controls

| Control | Why |
|---|---|
| Salted password and code hashing | A stolen database does not show passwords |
| Parameterized queries | Stops SQL injection |
| Server-side roles, and per-voting admin assignment | Least privilege |
| Separate login pages | Each page accepts only its own roles |
| CSRF token on every form | Other websites cannot act for you |
| Transaction on voting | One student, one vote per voting |
| Votes table with no voter id | Database does not link a vote to a student |
| Candidate counts hidden until finished (default) | Protects ballot secrecy |
| Lockout after 5 failures, 20 minute session | Slows guessing, protects sessions |
| Security headers, escaping, image content check | Reduces XSS, clickjacking, unsafe uploads |
| Audit log, safe error pages | Accountability, no leaked details |

## Known limitations

- Runs on HTTP locally. Real use needs HTTPS (set `HTTPS=1`) and a production server.
- With live counts switched on, or for a very small voter list, an admin may work out a choice.
- An assigned admin who imports voters receives new students' codes, so a dishonest admin could
  add fake students or activate accounts. Representatives and the audit log must be checked.
- Whoever controls the server can change the database.
- Someone who knows a student ID or admin name can lock that account for 5 minutes.
