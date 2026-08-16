import os
from flask import Flask, render_template, request, jsonify, session

app = Flask(__name__)
app.secret_key = os.urandom(24)  # Secure dynamic session cryptographic signing

# Simulated Persistent Database Store for Dispatches & Accounts
DATABASE = {
    "requests": [],
    "mock_user": {
        "name": "John Doe",
        "email": "johndoe@jaxmail.com",
        "phone": "(904) 555-9821",
        "member_since": "2024",
        "vehicles": [{"year": "2022", "make": "Ford", "model": "F-150", "color": "Shadow Black", "plate": "FL-JAX26"}]
    }
}

@app.route('/')
def home():
    """Serves the primary cinematic frontend application shell."""
    return render_template('index.html', user_data=DATABASE["mock_user"])

@app.route('/api/request-service', methods=['POST'])
def handle_service_request():
    """Dynamic API routing to capture live roadside emergencies and GPS positions."""
    try:
        data = request.get_json()
        
        # Explicit mandatory field validation
        required_fields = ['full_name', 'phone_number', 'vehicle_year', 'vehicle_make', 'vehicle_model', 'vehicle_color', 'current_location', 'service_needed']
        for field in required_fields:
            if not data.get(field):
                return jsonify({"status": "error", "message": f"Missing critical field: {field}"}), 400
        
        # Persist submission payload internally
        DATABASE["requests"].append(data)
        
        # Dynamic response simulating instant live fleet scheduling
        return jsonify({
            "status": "success",
            "message": "First Response units have been designated. Dispatch sequence initialized.",
            "tracking_id": f"FRR-2026-{len(DATABASE['requests']):04d}"
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    # Initializing the local server without the development reloader so it can
    # remain available at http://127.0.0.1:5000/.
    app.run(host='127.0.0.1', port=5000, debug=False)
