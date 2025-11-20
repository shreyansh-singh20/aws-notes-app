from flask import Flask, render_template, request, redirect, url_for, session, flash
import os, time
from werkzeug.utils import secure_filename
from db import (
    init_db,
    create_note,
    update_note,
    get_all_notes,
    get_note,
    delete_note_permanent,
    trash_note,
    restore_note,
    get_trashed_notes,
    create_user,
    verify_user,
    get_connection
)

app = Flask(__name__)
app.secret_key = "supersecretkey123"

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
ALLOWED_EXT = {"png", "jpg", "jpeg", "gif"}

init_db()

def save_file(file_storage):
    filename = secure_filename(file_storage.filename)
    if filename == "":
        return None
    ext = filename.rsplit(".", 1)[-1].lower()
    if ext not in ALLOWED_EXT:
        return None
    ts = int(time.time())
    new_name = f"{ts}_{filename}"
    path = os.path.join(app.config["UPLOAD_FOLDER"], new_name)
    file_storage.save(path)
    return path

@app.route("/register", methods=["GET", "POST"])
def register():
    error = None
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        try:
            create_user(username, password)
            flash("Account created. Please log in.", "success")
            return redirect(url_for("login"))
        except Exception:
            error = "Username already exists. Choose another."
    return render_template("register.html", error=error)

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        user = verify_user(username, password)
        if user:
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            return redirect(url_for("index"))
        else:
            error = "Invalid username or password"
    return render_template("login.html", error=error)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/")
def index():
    if "user_id" not in session:
        return redirect(url_for("login"))

    q = request.args.get("q")
    sort = request.args.get("sort", "newest")
    filter_by = request.args.get("filter")
    tag = request.args.get("tag")
    notes = get_all_notes(session["user_id"], q=q, sort=sort, filter_by=filter_by, tag=tag)
    return render_template("index.html", notes=notes, q=q, sort=sort, filter_by=filter_by, tag=tag)

@app.route("/create", methods=["GET", "POST"])
def create():
    if "user_id" not in session:
        return redirect(url_for("login"))
    if request.method == "POST":
        title = request.form["title"].strip()
        content = request.form["content"].strip()
        tags_in = request.form.get("tags", "").strip()
        tags = [t.strip() for t in tags_in.split(",")] if tags_in else None
        image = request.files.get("image")
        image_path = None
        if image and image.filename:
            saved = save_file(image)
            if saved:
                image_path = saved
        create_note(title, content, image_path, session["user_id"], tags)
        flash("Note created.", "success")
        return redirect(url_for("index"))
    return render_template("create.html")

@app.route("/note/<int:note_id>")
def view_note(note_id):
    note = get_note(note_id)
    if not note:
        return "Note not found", 404
    if note["user_id"] != session.get("user_id"):
        return "Forbidden", 403
    return render_template("view.html", note=note)

@app.route("/edit/<int:note_id>", methods=["GET", "POST"])
def edit(note_id):
    note = get_note(note_id)
    if not note or note["user_id"] != session.get("user_id"):
        return "Not found / Forbidden", 404
    if request.method == "POST":
        title = request.form["title"].strip()
        content = request.form["content"].strip()
        tags_in = request.form.get("tags", "").strip()
        tags = [t.strip() for t in tags_in.split(",")] if tags_in else None
        image = request.files.get("image")
        image_path = note["image_path"]
        if image and image.filename:
            saved = save_file(image)
            if saved:
                try:
                    if image_path and os.path.exists(image_path):
                        os.remove(image_path)
                except Exception:
                    pass
                image_path = saved
        update_note(note_id, title, content, image_path, tags)
        flash("Note updated.", "success")
        return redirect(url_for("index"))
    tags_display = note["tags"] if note["tags"] else ""
    return render_template("edit.html", note=note, tags_display=tags_display)

@app.route("/trash/<int:note_id>")
def move_to_trash(note_id):
    note = get_note(note_id)
    if not note or note["user_id"] != session.get("user_id"):
        return "Not found / Forbidden", 404
    trash_note(note_id)
    flash("Note moved to trash.", "info")
    return redirect(url_for("index"))

@app.route("/trash")
def trash():
    if "user_id" not in session:
        return redirect(url_for("login"))
    notes = get_trashed_notes(session["user_id"])
    return render_template("trash.html", notes=notes)

@app.route("/restore/<int:note_id>")
def restore(note_id):
    note = get_note(note_id)
    if not note or note["user_id"] != session.get("user_id"):
        return "Not found / Forbidden", 404
    restore_note(note_id)
    flash("Note restored.", "success")
    return redirect(url_for("trash"))

@app.route("/delete-permanent/<int:note_id>")
def delete_permanent(note_id):
    note = get_note(note_id)
    if not note or note["user_id"] != session.get("user_id"):
        return "Not found / Forbidden", 404
    try:
        if note["image_path"] and os.path.exists(note["image_path"]):
            os.remove(note["image_path"])
    except Exception:
        pass
    delete_note_permanent(note_id)
    flash("Note permanently deleted.", "danger")
    return redirect(url_for("trash"))

if __name__ == "__main__":
    app.run(debug=True)
