from flask import Flask, request, jsonify

app = Flask(__name__)

applications = [
    {
        "application_id": "APPLICATION-0001",
        "role": "owner",
        "status": "pending",
        "submitted_date": "2026-12-01",
        "reviewer_role": "recruiter"
    },
    {
        "application_id": "APPLICATION-0002",
        "role": "agent",
        "status": "open",
        "submitted_date": "2026-12-02",
        "reviewer_role": "viewer"
    }
]

ALLOWED_ROLES = ["owner", "agent", "requester"]
ALLOWED_STATUS = ["pending", "open", "closed"]
ALLOWED_REVIEWER_ROLES = ["recruiter", "viewer"]
REQUIRED_FIELDS = ["application_id", "role", "status", "submitted_date", "reviewer_role"]

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Recruitment Portal Application API is running"}), 200

@app.route("/applications", methods=["GET"])
def list_applications():
    return jsonify(applications), 200

@app.route("/applications", methods=["POST"])
def create_application():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body is empty"}), 400

    for field in REQUIRED_FIELDS:
        if field not in data or str(data[field]).strip() == "":
            return jsonify({"error": f"{field} is required"}), 400

    if data["role"] not in ALLOWED_ROLES:
        return jsonify({"error": "Invalid role"}), 400

    if data["status"] not in ALLOWED_STATUS:
        return jsonify({"error": "Invalid status"}), 400

    if data["reviewer_role"] not in ALLOWED_REVIEWER_ROLES:
        return jsonify({"error": "Invalid reviewer_role"}), 400

    for item in applications:
        if item["application_id"] == data["application_id"]:
            return jsonify({"error": "application_id already exists"}), 409

    applications.append(data)
    return jsonify({"message": "Application created successfully", "data": data}), 201

@app.route("/applications/<application_id>/status", methods=["PATCH"])
def update_status(application_id):
    data = request.get_json()

    if not data or "status" not in data:
        return jsonify({"error": "status is required"}), 400

    if data["status"] not in ALLOWED_STATUS:
        return jsonify({"error": "Invalid status"}), 400

    for item in applications:
        if item["application_id"] == application_id:
            item["status"] = data["status"]
            return jsonify({"message": "Status updated successfully", "data": item}), 200

    return jsonify({"error": "Application not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
S
