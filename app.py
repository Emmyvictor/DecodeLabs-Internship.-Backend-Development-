from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample data
students = [
    {
        "id": 1,
        "name": "Emmanuel",
        "course": "Computer Science"
    },
    {
        "id": 2,
        "name": "David",
        "course": "Software Engineering"
    }
]

# Home Route
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to the Student REST API",
        "status": "success"
    })

# GET Route - Fetch all students
@app.route("/students", methods=["GET"])
def get_students():
    return jsonify({
        "status": "success",
        "data": students
    })

# POST Route - Add a new student
@app.route("/students", methods=["POST"])
def add_student():

    data = request.get_json()

    # Validate input
    if not data:
        return jsonify({
            "status": "error",
            "message": "No data provided"
        }), 400

    if "name" not in data or "course" not in data:
        return jsonify({
            "status": "error",
            "message": "Name and course are required"
        }), 400

    new_student = {
        "id": len(students) + 1,
        "name": data["name"],
        "course": data["course"]
    }

    students.append(new_student)

    return jsonify({
        "status": "success",
        "message": "Student added successfully",
        "student": new_student
    }), 201


if __name__ == "__main__":
    app.run(debug=True)