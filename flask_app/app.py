from flask import Flask, request, jsonify
import uuid
import os

app = Flask(__name__)

# A simple in-memory "database" for demonstration purposes
users_db = {"admin": "password123", "user1": "mypassword"}

@app.route('/login', methods=['POST'])
def login():
    """Simple login route."""
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"error": "Username and password are required"}), 400

    if users_db.get(username) == password:
        # Generate a simple session token
        token = str(uuid.uuid4())
        return jsonify({"message": "Login successful", "token": token}), 200
    else:
        return jsonify({"error": "Invalid credentials"}), 401

if __name__ == '__main__':
    # Get port from environment variable or default to 8000
    port = int(os.environ.get("PORT", 8000))
    app.run(host='0.0.0.0', port=port, debug=True)