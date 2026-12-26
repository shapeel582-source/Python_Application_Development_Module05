import sqlite3

conn = sqlite3.connect("students.db")

cursor = conn.cursor()

cursor.execute(
    "INSERT INTO students (name, course) VALUES (?, ?)",
    ("Arun", "Computer Science")
)

conn.commit()

print("Student record inserted successfully")

conn.close()
import sqlite3

conn = sqlite3.connect("students.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    course TEXT NOT NULL
)
""")

conn.commit()

print("Database and table created successfully")

conn.close()
import sqlite3

conn = sqlite3.connect("students.db")

cursor = conn.cursor()

cursor.execute(
    "UPDATE students SET course = ? WHERE id = ?",
    ("Python Development", 1)
)

conn.commit()

print("Student record updated successfully")

conn.close()
import sqlite3

conn = sqlite3.connect("students.db")

cursor = conn.cursor()

cursor.execute("SELECT * FROM students")

records = cursor.fetchall()

for student in records:
    print(student)

conn.close()
API_KEY = "student123"

def authenticate(key):
    if key == API_KEY:
        return "Authentication successful"
    else:
        return "Invalid API Key"

print(authenticate("student123"))
print(authenticate("wrongkey"))
import sqlite3

conn = sqlite3.connect("students.db")

cursor = conn.cursor()

cursor.execute(
    "DELETE FROM students WHERE id = ?",
    (1,)
)

conn.commit()

print("Student record deleted successfully")

conn.close()
import sqlite3

conn = sqlite3.connect("students.db")

cursor = conn.cursor()

cursor.execute(
    "DELETE FROM students WHERE id = ?",
    (1,)
)

conn.commit()

print("Student record deleted successfully")

conn.close()
from flask import Flask, jsonify, request

app = Flask(__name__)

students = [
    {"id": 1, "name": "Arun", "course": "Python"},
    {"id": 2, "name": "Priya", "course": "Java"}
]

@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

@app.route('/students', methods=['POST'])
def add_student():
    data = request.get_json()

    if not data or not data.get('name') or not data.get('course'):
        return jsonify({"error": "Name and course required"}), 400

    new_student = {
        "id": len(students) + 1,
        "name": data['name'],
        "course": data['course']
    }

    students.append(new_student)

    return jsonify(new_student), 201

print("REST API created successfully")
