import sqlite3
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

DB_NAME = "notes.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            image_path TEXT,
            tags TEXT,
            created_at TEXT NOT NULL,
            user_id INTEGER NOT NULL,
            is_trashed INTEGER DEFAULT 0,
            deleted_at TEXT,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    conn.commit()
    conn.close()

def create_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    hashed = generate_password_hash(password)
    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed))
    conn.commit()
    conn.close()

def get_user(username):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()
    conn.close()
    return user

def verify_user(username, password):
    user = get_user(username)
    if user and check_password_hash(user["password"], password):
        return user
    return None

def create_note(title, content, image_path, user_id, tags=None):
    conn = get_connection()
    cursor = conn.cursor()
    tags_str = ",".join([t.strip() for t in tags]) if tags else None
    cursor.execute("""
        INSERT INTO notes (title, content, image_path, tags, created_at, user_id)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (title, content, image_path, tags_str, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), user_id))
    conn.commit()
    conn.close()

def update_note(note_id, title, content, image_path, tags):
    conn = get_connection()
    cursor = conn.cursor()
    tags_str = ",".join([t.strip() for t in tags]) if tags else None
    cursor.execute("""
        UPDATE notes
        SET title = ?, content = ?, image_path = ?, tags = ?
        WHERE id = ?
    """, (title, content, image_path, tags_str, note_id))
    conn.commit()
    conn.close()

def get_note(note_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM notes WHERE id = ?", (note_id,))
    note = cursor.fetchone()
    conn.close()
    return note

def delete_note_permanent(note_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    conn.commit()
    conn.close()

def trash_note(note_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE notes SET is_trashed = 1, deleted_at = ? WHERE id = ?",
                   (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), note_id))
    conn.commit()
    conn.close()

def restore_note(note_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE notes SET is_trashed = 0, deleted_at = NULL WHERE id = ?", (note_id,))
    conn.commit()
    conn.close()

def get_all_notes(user_id, q=None, sort="newest", filter_by=None, tag=None):
    conn = get_connection()
    cursor = conn.cursor()

    base = "SELECT * FROM notes WHERE user_id = ? AND is_trashed = 0"
    params = [user_id]

    if q:
        base += " AND (title LIKE ? OR content LIKE ?)"
        qparam = f"%{q}%"
        params.extend([qparam, qparam])

    if tag:
        base += " AND tags LIKE ?"
        params.append(f"%{tag}%")

    if filter_by == "with-image":
        base += " AND image_path IS NOT NULL"
    if filter_by == "no-image":
        base += " AND (image_path IS NULL OR image_path = '')"

    if sort == "newest":
        base += " ORDER BY created_at DESC"
    elif sort == "oldest":
        base += " ORDER BY created_at ASC"

    cursor.execute(base, tuple(params))
    notes = cursor.fetchall()
    conn.close()
    return notes

def get_trashed_notes(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM notes WHERE user_id = ? AND is_trashed = 1 ORDER BY deleted_at DESC", (user_id,))
    notes = cursor.fetchall()
    conn.close()
    return notes
