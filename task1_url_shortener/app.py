import sqlite3
import random
import string
from urllib.parse import urlparse

from flask import Flask, request, redirect, jsonify, render_template

app = Flask(__name__)
DATABASE = "urls.db"


def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            short_code TEXT UNIQUE NOT NULL,
            original_url TEXT NOT NULL,
            clicks INTEGER DEFAULT 0,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    conn.commit()
    conn.close()


def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits
    conn = get_connection()
    while True:
        code = "".join(random.choices(characters, k=length))
        exists = conn.execute(
            "SELECT 1 FROM urls WHERE short_code = ?", (code,)
        ).fetchone()
        if not exists:
            conn.close()
            return code


def normalize_url(url):
    url = url.strip()
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    parsed = urlparse(url)
    if not parsed.netloc or "." not in parsed.netloc:
        return None
    return url


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/shorten", methods=["POST"])
def shorten():
    data = request.get_json(silent=True) or {}
    long_url = normalize_url(data.get("url", ""))

    if not long_url:
        return jsonify({"error": "Please provide a valid URL"}), 400

    conn = get_connection()
    existing = conn.execute(
        "SELECT short_code FROM urls WHERE original_url = ?", (long_url,)
    ).fetchone()

    if existing:
        code = existing["short_code"]
    else:
        code = generate_short_code()
        conn.execute(
            "INSERT INTO urls (short_code, original_url) VALUES (?, ?)",
            (code, long_url),
        )
        conn.commit()
    conn.close()

    return jsonify({
        "short_code": code,
        "short_url": request.host_url + code,
        "original_url": long_url,
    }), 201


@app.route("/<short_code>")
def redirect_to_url(short_code):
    conn = get_connection()
    row = conn.execute(
        "SELECT original_url FROM urls WHERE short_code = ?", (short_code,)
    ).fetchone()

    if row is None:
        conn.close()
        return jsonify({"error": "Short URL not found"}), 404

    conn.execute(
        "UPDATE urls SET clicks = clicks + 1 WHERE short_code = ?", (short_code,)
    )
    conn.commit()
    conn.close()

    return redirect(row["original_url"])


if __name__ == "__main__":
    init_db()
    app.run(debug=True)