from flask import Flask, request, redirect
import sqlite3

app = Flask(__name__)


def get_students():
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT,
            department TEXT
        )
    """)

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    connection.close()

    return students


@app.route("/")
def home():
    students = get_students()

    page = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Student Information System</title>

        <style>
            body {
                font-family: Arial;
                background-color: #f2f4f8;
                text-align: center;
                padding: 30px;
            }

            h1 {
                color: #2c3e50;
            }

            input {
                padding: 10px;
                margin: 5px;
                border: 1px solid #ccc;
                border-radius: 5px;
            }

            button {
                padding: 10px 20px;
                background-color: #3498db;
                color: white;
                border: none;
                border-radius: 5px;
                cursor: pointer;
            }

            li {
                margin: 10px;
                list-style: none;
            }
        </style>
    </head>

    <body>
        <h1>Student Information System</h1>

        <form action="/add" method="post">
            <input name="id" placeholder="Student ID" required>
            <input name="name" placeholder="Student Name" required>
            <input name="department" placeholder="Department" required>
            <button type="submit">Add Student</button>
        </form>

        <h2>Students</h2>
        <ul>
    """

    for student in students:
        page += f"<li>{student[0]} - {student[1]} - {student[2]}</li>"

    page += "</ul>"

    return page


@app.route("/add", methods=["POST"])
def add_student():
    student_id = request.form["id"]
    name = request.form["name"]
    department = request.form["department"]

    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT,
            department TEXT
        )
    """)

    cursor.execute(
        "INSERT INTO students VALUES (?, ?, ?)",
        (student_id, name, department)
    )

    connection.commit()
    connection.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)