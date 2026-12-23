import sqlite3
from moderation import moderate_image
from datetime import datetime
from pathlib import Path
from uuid import uuid4

from flask import Flask, flash, redirect, render_template, request, url_for
from werkzeug.utils import secure_filename

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "instance" / "uploads"
DATABASE = BASE_DIR / "instance" / "moderation.db"

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp", "gif"}
MAX_FILE_SIZE = 10 * 1024 * 1024

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-local-development-key"
app.config["MAX_CONTENT_LENGTH"] = MAX_FILE_SIZE


# Database connection
def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# Create database table
def init_db():
    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS moderation_history (
            id TEXT PRIMARY KEY,
            filename TEXT NOT NULL,
            stored_name TEXT NOT NULL,
            uploaded_at TEXT NOT NULL,
            status TEXT NOT NULL,
            summary TEXT NOT NULL,
            label TEXT NOT NULL,
            confidence TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


init_db()


# Check allowed file extensions
def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


# Home page
@app.route("/")
def index():
    return render_template("index.html")


# Upload and moderate image
@app.route("/upload", methods=["POST"])
def upload():

    if "image" not in request.files:
        flash("Please choose an image first.", "error")
        return redirect(url_for("index"))

    image = request.files["image"]

    if not image or image.filename == "":
        flash("Please choose an image first.", "error")
        return redirect(url_for("index"))

    if not allowed_file(image.filename):
        flash("Unsupported file type. Use PNG, JPG, JPEG, WEBP or GIF.", "error")
        return redirect(url_for("index"))

    original_name = secure_filename(image.filename)
    extension = original_name.rsplit(".", 1)[1].lower()

    stored_name = f"{uuid4().hex}.{extension}"
    save_path = UPLOAD_DIR / stored_name

    image.save(save_path)

    # Perform AI image moderation
    analysis = moderate_image(save_path)

    record_id = uuid4().hex[:10]
    uploaded_at = datetime.now().strftime("%d %b %Y, %I:%M %p")

    result = {
        "id": record_id,
        "filename": original_name,
        "stored_name": stored_name,
        "uploaded_at": uploaded_at,
        "status": analysis["status"],
        "summary": "AI image moderation completed.",
        "labels": [
            {
                "name": f"NSFW: {analysis['nsfw_label']}",
                "confidence": f"{analysis['nsfw_confidence']}%"
            },
            {
                "name": f"Violence: {analysis['violence_label']}",
                "confidence": f"{analysis['violence_confidence']}%"
            }
        ],
    }

    # Save results in SQLite database
    connection = get_db_connection()

    connection.execute("""
        INSERT INTO moderation_history
        (id, filename, stored_name, uploaded_at,
         status, summary, label, confidence)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        record_id,
        original_name,
        stored_name,
        uploaded_at,
        analysis["status"],
        result["summary"],
        f"NSFW: {analysis['nsfw_label']}; Violence: {analysis['violence_label']}",
        f"NSFW: {analysis['nsfw_confidence']}%; Violence: {analysis['violence_confidence']}%"
    ))

    connection.commit()
    connection.close()

    return render_template("result.html", result=result)


# Display upload history
@app.route("/history")
def history():

    connection = get_db_connection()

    rows = connection.execute("""
        SELECT * FROM moderation_history
        ORDER BY rowid DESC
    """).fetchall()

    connection.close()

    records = []

    for row in rows:
        records.append({
            "id": row["id"],
            "filename": row["filename"],
            "stored_name": row["stored_name"],
            "uploaded_at": row["uploaded_at"],
            "status": row["status"],
            "summary": row["summary"],
            "labels": [
                {
                    "name": row["label"],
                    "confidence": row["confidence"]
                }
            ]
        })

    return render_template("history.html", records=records)


# Admin Dashboard
@app.route("/admin")
def admin():

    connection = get_db_connection()

    total = connection.execute(
        "SELECT COUNT(*) FROM moderation_history"
    ).fetchone()[0]

    safe = connection.execute(
        "SELECT COUNT(*) FROM moderation_history WHERE status = 'Safe'"
    ).fetchone()[0]

    unsafe = connection.execute(
        "SELECT COUNT(*) FROM moderation_history WHERE status = 'Unsafe'"
    ).fetchone()[0]

    connection.close()

    return render_template(
        "admin.html",
        total=total,
        safe=safe,
        unsafe=unsafe
    )


# Handle oversized uploads
@app.errorhandler(413)
def file_too_large(_error):
    flash("The file is too large. Maximum upload size is 10 MB.", "error")
    return redirect(url_for("index"))


# Run Flask application
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
