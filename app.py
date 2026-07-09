"""
Sample App - Mini User Portal
Used as the subject of the CodeAlpha Task 3 secure code review.

IMPORTANT: This app was written on purpose to contain common security
mistakes so they could be identified and documented in the review report.
Do not deploy this anywhere real. See Secure_Code_Review_Report.docx for
the full write-up of what's wrong here and how to fix it.
"""

import sqlite3
from flask import Flask, request, render_template_string

app = Flask(__name__)
app.secret_key = "supersecret123"  # hardcoded secret

DB_PATH = "users.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    return conn


def init_db():
    conn = get_db()
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
    )
    conn.execute(
        "INSERT OR IGNORE INTO users (id, username, password) VALUES (1, 'admin', 'admin123')"
    )
    conn.commit()
    conn.close()


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        conn = get_db()
        # user input concatenated straight into the query
        query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
        cursor = conn.execute(query)
        user = cursor.fetchone()
        conn.close()

        if user:
            return "Login successful, welcome " + username
        else:
            return "Invalid credentials"

    return '''
        <form method="post">
            Username: <input name="username"><br>
            Password: <input name="password" type="password"><br>
            <input type="submit">
        </form>
    '''


@app.route("/greet")
def greet():
    name = request.args.get("name", "guest")
    # user input rendered directly as a template
    template = "<h1>Hello, " + name + "!</h1>"
    return render_template_string(template)


@app.route("/search")
def search():
    term = request.args.get("q", "")
    conn = get_db()
    query = f"SELECT username FROM users WHERE username LIKE '%{term}%'"
    results = conn.execute(query).fetchall()
    conn.close()
    return str(results)


if __name__ == "__main__":
    init_db()
    app.run(debug=True, host="0.0.0.0")
