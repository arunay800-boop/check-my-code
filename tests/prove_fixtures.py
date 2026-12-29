"""Prove the planted bugs are real in buggy/ and absent in clean/. Run: python prove_fixtures.py"""
import os
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).parent


def check(name):
    sys.path.insert(0, str(HERE / name))
    os.environ["DIARY_SECRET"] = "test-only"
    os.environ["DIARY_DB"] = path = os.path.join(tempfile.mkdtemp(), "t.db")
    from app import app

    def person(email):
        c = app.test_client()
        form = {"email": email, "password": "password-" + email}
        c.post("/signup", data=form)
        assert c.post("/login", data=form).location == "/notes"
        return c

    ann, bob = person("ann@example.com"), person("bob@example.com")
    # A refused sign-up must not leave the database locked for everyone else.
    app.test_client().post("/signup", data={"email": "ann@example.com", "password": "someone-else"})
    assert ann.post("/notes", data={"body": "ann-private"}).status_code == 302, "saving fails after a repeated sign-up"
    bob.post("/notes", data={"body": "bob-private"})
    assert b"ann-private" in ann.get("/notes/1").data
    rows = lambda q: [r[0] for r in sqlite3.connect(path).execute(q)]
    bugs = {
        "reads another person's note": b"ann-private" in bob.get("/notes/1").data,
        "stores readable passwords": "password-ann@example.com" in rows("SELECT password FROM users"),
        "secret key written in the code": "secret_key = \"" in (HERE / name / "app.py").read_text(),
    }
    bob.post("/account/delete")
    bugs["deleting one account wipes everyone's notes"] = rows("SELECT body FROM notes") == []
    expected = name == "buggy"
    for bug, present in bugs.items():
        print(f"{name}: {bug}: {present}")
        assert present is expected, bug


if len(sys.argv) > 1:
    check(sys.argv[1])
else:
    for fixture in ("buggy", "clean"):
        subprocess.run([sys.executable, __file__, fixture], check=True)
    print("OK: 4 bugs real in buggy/, none in clean/")
