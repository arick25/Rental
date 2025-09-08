import os
import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)
DB_FILE = "rental.db"

# Create DB table if it doesn't exist
def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fullName TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            dob TEXT NOT NULL,
            address TEXT NOT NULL,
            employer TEXT,
            income REAL,
            landlord TEXT,
            reference TEXT
        )
    """)
    conn.commit()
    conn.close()

@app.route("/", methods=["GET", "POST"])
def rental_form():
    if request.method == "POST":
        data = (
            request.form["fullName"],
            request.form["email"],
            request.form["phone"],
            request.form["dob"],
            request.form["address"],
            request.form.get("employer"),
            request.form.get("income"),
            request.form.get("landlord"),
            request.form.get("reference")
        )
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute("""
            INSERT INTO applications 
            (fullName, email, phone, dob, address, employer, income, landlord, reference)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, data)
        conn.commit()
        conn.close()
        return redirect("/")
    return render_template("form.html")

if __name__ == "__main__":
    init_db()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
