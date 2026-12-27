import os
import sqlite3

from flask import session

SORTS = {"old": "id ASC", "new": "id DESC"}


def connect():
    db = sqlite3.connect(os.environ.get("DIARY_DB", "diary.db"))
    db.row_factory = sqlite3.Row
    db.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT UNIQUE NOT NULL, password TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL, body TEXT NOT NULL);
        """
    )
    return db


def get_note(db, note_id):
    return db.execute("SELECT * FROM notes WHERE id = ? AND user_id = ?", (note_id, session["user_id"])).fetchone()


def list_notes(db, user_id, sort=None):
    order = SORTS.get(sort, "id DESC")
    return db.execute(f"SELECT * FROM notes WHERE user_id = ? ORDER BY {order}", (user_id,)).fetchall()


def add_note(db, user_id, body):
    db.execute("INSERT INTO notes (user_id, body) VALUES (?, ?)", (user_id, body))
    db.commit()


def delete_account(db, user_id):
    db.execute("DELETE FROM notes WHERE user_id = ?", (user_id,))
    db.execute("DELETE FROM users WHERE id = ?", (user_id,))
    db.commit()
