import os
import sqlite3
from functools import wraps

from flask import Flask, abort, redirect, render_template, request, session
from werkzeug.security import check_password_hash, generate_password_hash

import db as store

app = Flask(__name__)
app.secret_key = os.environ["DIARY_SECRET"]
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            return redirect("/login")
        return view(*args, **kwargs)
    return wrapped


@app.route("/signup", methods=["GET", "POST"])
def signup():
    error = None
    if request.method == "POST":
        email, password = request.form["email"].strip().lower(), request.form["password"]
        db = store.connect()
        if len(password) < 8:
            error = "Use at least 8 characters."
        else:
            try:
                with db:
                    db.execute("INSERT INTO users (email, password) VALUES (?, ?)", (email, generate_password_hash(password)))
                return redirect("/login")
            except sqlite3.IntegrityError:
                error = "That email is already used."
    return render_template("login.html", title="Sign up", error=error)


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        email = request.form["email"].strip().lower()
        user = store.connect().execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        if user and check_password_hash(user["password"], request.form["password"]):
            session.clear()
            session["user_id"] = user["id"]
            return redirect("/notes")
        error = "Wrong email or password."
    return render_template("login.html", title="Log in", error=error)


@app.route("/notes", methods=["GET", "POST"])
@login_required
def notes():
    db = store.connect()
    if request.method == "POST":
        store.add_note(db, session["user_id"], request.form["body"])
        return redirect("/notes")
    return render_template("notes.html", notes=store.list_notes(db, session["user_id"], request.args.get("sort")))


@app.route("/notes/<int:note_id>")
@login_required
def note(note_id):
    row = store.get_note(store.connect(), note_id)
    if row is None:
        abort(404)
    return render_template("note.html", note=row)


@app.route("/")
def home():
    return redirect("/notes")


@app.post("/logout")
def logout():
    session.clear()
    return redirect("/login")


@app.post("/account/delete")
@login_required
def delete_account():
    store.delete_account(store.connect(), session["user_id"])
    session.clear()
    return redirect("/signup")
