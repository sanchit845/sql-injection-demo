from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create database and table
def init_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        password TEXT
    )
    """)

    # Demo user
    cursor.execute("DELETE FROM users")

    cursor.execute("""
    INSERT INTO users (username, password)
    VALUES ('admin', 'password123')
    """)

    conn.commit()
    conn.close()

init_db()

@app.route("/", methods=["GET", "POST"])
def login():
    message = ""

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()

        # INTENTIONALLY VULNERABLE QUERY
        query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"

        print("Executing Query:")
        print(query)

        cursor.execute(query)

        user = cursor.fetchone()

        conn.close()

        if user:
            message = "Login Successful!"
        else:
            message = "Invalid Credentials"

    return render_template("login.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)