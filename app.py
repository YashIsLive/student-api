from flask import Flask, jsonify, request

app = Flask(__name__)

students = [
    {
        "id": 1,
        "name": "Yash",
        "branch": "AI&DS"
    },
    {
        "id": 2,
        "name": "Rahul",
        "branch": "CSE"
    }
]


@app.route("/")
def home():
    return "Student API is running!"


@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)


@app.route("/students/<int:id>", methods=["GET"])
def get_student(id):

    for student in students:
        if student["id"] == id:
            return jsonify(student)

    return jsonify({"error": "Student not found"}), 404


@app.route("/students", methods=["POST"])
def add_student():

    data = request.json

    new_student = {
        "id": len(students) + 1,
        "name": data["name"],
        "branch": data["branch"]
    }

    students.append(new_student)

    return jsonify(new_student), 201


if __name__ == "__main__":
    app.run(debug=True)