from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    return sqlite3.connect("students.db")

@app.route("/")
def index():
    db = get_db()
    total = db.execute(
        "SELECT COUNT(*) FROM students"
    ).fetchone()[0]

    return render_template("index.html", total=total)

@app.route("/students")
def students():
    db = get_db()
    data = db.execute(
        "SELECT * FROM students"
    ).fetchall()

    return render_template("students.html", students=data)

@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        course = request.form["course"]

        db = get_db()
        db.execute(
            "INSERT INTO students (name,email,course) VALUES (?,?,?)",
            (name, email, course)
        )
        db.commit()

        return redirect("/students")

    return render_template("add_student.html")

if __name__ == "__main__":
    db = get_db()
    db.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            course TEXT
        )
    """)
    db.commit()
    db.close()

    app.run(host="0.0.0.0", port=5000, debug=True)
