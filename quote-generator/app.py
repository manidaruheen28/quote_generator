
from flask import Flask, render_template, redirect, url_for, flash
import sqlite3
import requests
from datetime import datetime

app = Flask(__name__)
app.secret_key = "quote-generator-secret"

# Connect to SQLite database
def get_db_connection():
    conn = sqlite3.connect("quotes.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create database table
def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT UNIQUE,
            author TEXT,
            fetched_at TEXT
        )
    """)

    conn.commit()
    conn.close()

# Fetch a random quote
def fetch_quote():
    try:
        response = requests.get(
            "https://dummyjson.com/quotes/random",
            timeout=5
        )

        response.raise_for_status()
        data = response.json()

        quote = data["quote"]
        author = data["author"]

        return quote, author

    except (requests.RequestException, ValueError, KeyError):
        return None, None

# Home page
@app.route("/")
def home():
    conn = get_db_connection()

    history = conn.execute("""
        SELECT * FROM history
        ORDER BY id DESC
        LIMIT 10
    """).fetchall()

    conn.close()

    return render_template("index.html", history=history)

# Generate new quote
@app.route("/new-quote")
def new_quote():
    quote, author = fetch_quote()

    if quote and author:
        conn = get_db_connection()

        try:
            conn.execute("""
                INSERT OR IGNORE INTO history
                (text, author, fetched_at)
                VALUES (?, ?, ?)
            """, (quote, author, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))

            conn.commit()
            flash("New quote fetched successfully!", "success")

        finally:
            conn.close()

        return redirect(url_for("show_quote", quote=quote, author=author))

    flash("Sorry! Unable to fetch a quote. Please try again.", "error")
    return redirect(url_for("home"))

# Display current quote
@app.route("/show-quote")
def show_quote():
    from flask import request

    quote = request.args.get("quote")
    author = request.args.get("author")

    conn = get_db_connection()
    history = conn.execute("""
        SELECT * FROM history
        ORDER BY id DESC
        LIMIT 10
    """).fetchall()
    conn.close()

    return render_template(
        "index.html",
        quote=quote,
        author=author,
        history=history
    )

if __name__ == "__main__":
    create_table()
    app.run(debug=True)
