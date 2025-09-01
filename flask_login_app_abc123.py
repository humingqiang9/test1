from flask import Flask, request, jsonify
import secrets

app = Flask(__name__)

# Simple user storage (in production, use a database)
users = {
    "admin": "password123",
    "user1": "mypassword"
}

@app.route('/login', methods=['POST'])
def login():
    """
    Simple login route that checks username and password.
    Expects JSON with 'username' and 'password' fields.
    """
    data = request.get_json()
    
    if not data or 'username' not in data or 'password' not in data:
        return jsonify({"error": "Missing username or password"}), 400
    
    username = data['username']
    password = data['password']
    
    if username in users and users[username] == password:
        # Generate a simple session token (in production, use proper session management)
        token = secrets.token_hex(16)
        return jsonify({"message": "Login successful", "token": token}), 200
    else:
        return jsonify({"error": "Invalid credentials"}), 401

if __name__ == '__main__':
    app.run(debug=True)