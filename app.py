import sqlite3
from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/student/<student_id>")
def get_student(student_id):

    connection = sqlite3.connect("students.db")

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE student_id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    connection.close()

    if student:
        return jsonify({
            "id": student[0],
            "name": student[1],
            "marks": student[2]
        })

    return jsonify({"message": "Student not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)