from flask import Flask, jsonify, request

app = Flask(__name__)

students = [
    {"id": 1, "name": "Alice", "age": 20},
    {"id": 2, "name": "Bob", "age":22},
    {"id": 3, "name": "Charlie", "age": 23}
]

@app.route("/")
def home():
    return "welcome to the student API!"

@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)

@app.route("/students", methods=["POST"])
def add_student():
    new_student = {
        "id": len(students) + 1,
        "name": request.json.get("name"),
        "age": request.json.get("age")
    }
    students.append(new_student)
    return jsonify(new_student), 201

@app.route("/students/<int:id>", methods=["PUT"])
def update_student(id):
    student = next((s for s in students if s["id"] == id), None)
    if not student:
        return jsonify({"error": "student not found"}), 404
    data = request.json
    if "name" not in data or "age" not in data:
        return jsonify({"error":"PUT requires both 'name' and 'age'"}), 400

    #replace only with new values
    student["name"] = data["name"]
    student["age"] = data["age"]
    return jsonify(student), 200

@app.route("/students/<int:id>", methods=["DELETE"])
def delete_students(id):
    global students
    students = [s for s in students if s["id"] != id]
    return jsonify({"message": "student deleted"}), 200

@app.route("/students/<int:id>", methods=["PATCH"])
def patch_students(id):
    student = next((s for s in students if s["id"] == id), None)
    if not student:
        return jsonify({"error": "student not found"}), 404
    student.update(request.json)
    return jsonify(student), 200

if __name__ == "__main__":
    app.run(debug=True,port=5000)
    