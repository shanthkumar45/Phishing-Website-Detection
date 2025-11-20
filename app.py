from flask import Flask, render_template, request, redirect, url_for, session, flash
from urllib.parse import urlparse
import re
import sqlite3
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from joblib import load
from ml_utils import extract_features

app = Flask(__name__)
app.secret_key = "super-secret-key"

# -----------------------------------------------------------
# DATABASE
# -----------------------------------------------------------
DB_NAME = "phishing.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS url_checks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            url TEXT NOT NULL,
            result TEXT NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    conn.commit()
    conn.close()


init_db()


def ensure_default_admin():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username = 'admin'")
    admin_exists = cur.fetchone()

    if not admin_exists:
        print("Creating default admin user...")
        cur.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (
                "admin",
                generate_password_hash("admin123")
            )
        )
        conn.commit()

    conn.close()


ensure_default_admin()


def get_user_by_username(username):
    """Fetch a user row (id, username, password_hash) by username."""
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute(
        "SELECT id, username, password_hash FROM users WHERE username = ?",
        (username,)
    )
    row = cur.fetchone()
    conn.close()
    return row


def create_user(username, password):
    try:
        conn = sqlite3.connect(DB_NAME)
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, generate_password_hash(password))
        )
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print("Error creating user:", e)
        return False


def save_url_check(user_id, url, result):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO url_checks (user_id, url, result, created_at) VALUES (?, ?, ?, ?)",
        (user_id, url, result, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )
    conn.commit()
    conn.close()


def get_history_for_user(user_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute(
        "SELECT url, result, created_at FROM url_checks WHERE user_id = ? ORDER BY id DESC",
        (user_id,)
    )
    rows = cur.fetchall()
    conn.close()
    return rows


# -----------------------------------------------------------
# LOAD ML MODEL
# -----------------------------------------------------------
try:
    model = load("model.pkl")
    USE_ML = True
    print("Loaded ML model successfully.")
except Exception as e:
    print("Error loading ML model:", e)
    model = None
    USE_ML = False
    print("ML model not found. Falling back to rule-based detection.")


# -----------------------------------------------------------
# RULE-BASED DETECTION
# -----------------------------------------------------------
def rule_based_check(url):
    if not re.match(r'https?://', url):
        url = 'http://' + url

    parsed = urlparse(url)
    hostname = parsed.hostname or ""

    score = 0
    reasons = []

    if re.match(r'^\d{1,3}(\.\d{1,3}){3}$', hostname):
        score += 2
        reasons.append("Uses IP address instead of domain.")
    if '@' in url:
        score += 1
        reasons.append("Contains '@' symbol.")
    if '-' in hostname:
        score += 1
        reasons.append("Contains '-' in domain.")
    if len(url) > 75:
        score += 1
        reasons.append("URL is too long.")
    if any(w in url.lower() for w in ["login", "verify", "update", "secure", "account"]):
        score += 1
        reasons.append("Contains suspicious keywords.")

    label = "Phishing (Rule-Based)" if score >= 3 else "Likely Legitimate"

    return url, label, reasons


# -----------------------------------------------------------
# ML DETECTION
# -----------------------------------------------------------
def ml_check(url):
    features = extract_features(url)
    pred = model.predict([features])[0]

    label = "Phishing (ML Prediction)" if pred == 1 else "Legitimate (ML Prediction)"
    reasons = ["URL classified by machine learning model."]
    return url, label, reasons


# -----------------------------------------------------------
# ROUTES
# -----------------------------------------------------------
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"].strip()

        if username == "" or password == "":
            flash("Fields cannot be empty.", "danger")
            return redirect(url_for("register"))

        if create_user(username, password):
            flash("Registration successful!", "success")
            return redirect(url_for("login"))
        else:
            flash("Username already exists or error creating user.", "danger")

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"].strip()

        row = get_user_by_username(username)

        if row and check_password_hash(row[2], password):
            session["user_id"] = row[0]
            session["username"] = row[1]
            flash("Login successful!", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid username or password!", "danger")

    return render_template("login.html")


@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    if "user_id" not in session:
        flash("Please login first.", "warning")
        return redirect(url_for("login"))

    if request.method == "POST":
        url = request.form["url"]

        if USE_ML and model:
            original, label, reasons = ml_check(url)
        else:
            original, label, reasons = rule_based_check(url)

        save_url_check(session["user_id"], original, label)

        return render_template("result.html", url=original, label=label, reasons=reasons)

    return render_template("dashboard.html")


@app.route("/history")
def history():
    if "user_id" not in session:
        flash("Please login first.", "warning")
        return redirect(url_for("login"))

    rows = get_history_for_user(session["user_id"])
    return render_template("history.html", history=rows)


@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out successfully.", "info")
    return redirect(url_for("index"))


# -----------------------------------------------------------
# RUN SERVER
# -----------------------------------------------------------
if __name__ == "__main__":
    print("Your app is running at: http://127.0.0.1:5000")
    app.run(debug=True, host="127.0.0.1", port=5000)
