"""
Loan Management System - Main Application
Flask Backend Server
"""

from flask import Flask, send_from_directory, jsonify
from flask_cors import CORS
import os

# Import route blueprints
from routes.auth import auth_bp
from routes.customer import customer_bp
from routes.employee import employee_bp

# Initialize Flask app
app = Flask(__name__, static_folder='static')

# Enable CORS for frontend communication
CORS(app)

# Configuration
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['JSON_SORT_KEYS'] = False

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(customer_bp, url_prefix='/api/customer')
app.register_blueprint(employee_bp, url_prefix='/api/employee')

# Serve static files (HTML, CSS, JS)
@app.route('/')
def index():
    """Serve the login page"""
    return send_from_directory('static', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    """Serve static files"""
    return send_from_directory('static', path)

# Health check endpoint
@app.route('/api/health', methods=['GET'])
def health_check():
    """Simple health check endpoint"""
    return jsonify({
        'status': 'running',
        'message': 'Loan Management System API is operational'
    }), 200


# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'success': False,
        'message': 'Resource not found'
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'success': False,
        'message': 'Internal server error'
    }), 500


if __name__ == '__main__':
    # Run the Flask development server
    print("=" * 50)
    print("Loan Management System - Starting Server")
    print("=" * 50)
    print("Server running at: http://localhost:5001")
    print("Press CTRL+C to stop the server")
    print("=" * 50)
    
    app.run(
        host='0.0.0.0',
        port=5001,
        debug=True
    )