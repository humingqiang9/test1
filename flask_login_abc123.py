from flask import Flask, request, jsonify
import secrets

app = Flask(__name__)

# Simple user storage (in production, use a proper database)
users = {
    "admin": "password123",
    "user1": "mypassword"
}

@app.route('/login', methods=['POST'])
def login():
    """
    Simple login route that checks username and password
    Expected JSON input: {"username": "user1", "password": "mypassword"}
    Returns JSON with success status and message
    """
    data = request.get_json()
    
    if not data or 'username' not in data or 'password' not in data:
        return jsonify({"success": False, "message": "Missing username or password"}), 400
    
    username = data['username']
    password = data['password']
    
    if username in users and users[username] == password:
        # Generate a simple session token (in production, use proper session management)
        token = secrets.token_hex(16)
        return jsonify({"success": True, "message": "Login successful", "token": token}), 200
    else:
        return jsonify({"success": False, "message": "Invalid credentials"}), 401

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')