import random
import string
from flask import Flask, request, jsonify, session

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # In production, use a strong random secret key

# Simple user database (in production, use a real database)
users = {
    "admin": "password123",
    "user1": "mypassword"
}

def generate_random_filename(length=10):
    """Generate a random filename with .py extension"""
    letters = string.ascii_lowercase + string.digits
    random_name = ''.join(random.choice(letters) for i in range(length))
    return f"{random_name}.py"

@app.route('/login', methods=['POST'])
def login():
    """
    Simple login route
    Expects JSON with 'username' and 'password'
    """
    data = request.get_json()
    
    if not data or 'username' not in data or 'password' not in data:
        return jsonify({"error": "Missing username or password"}), 400
    
    username = data['username']
    password = data['password']
    
    # Check if user exists and password matches
    if username in users and users[username] == password:
        session['username'] = username
        return jsonify({"message": "Login successful", "username": username}), 200
    else:
        return jsonify({"error": "Invalid credentials"}), 401

@app.route('/logout', methods=['POST'])
def logout():
    """Simple logout route"""
    session.pop('username', None)
    return jsonify({"message": "Logged out successfully"}), 200

@app.route('/profile', methods=['GET'])
def profile():
    """Simple profile route to check if user is logged in"""
    if 'username' in session:
        return jsonify({"message": "User is logged in", "username": session['username']}), 200
    else:
        return jsonify({"error": "User not logged in"}), 401

if __name__ == '__main__':
    # Generate a random filename
    filename = generate_random_filename()
    print(f"Saving to file: {filename}")
    
    # Save this script to the randomly named file
    with open(filename, 'w') as f:
        f.write(open(__file__).read())
    
    # Run the app
    app.run(debug=True, host='0.0.0.0')