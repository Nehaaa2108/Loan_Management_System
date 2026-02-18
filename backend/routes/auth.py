from flask import Blueprint, request, jsonify
from db_connection import execute_query

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()

        email = data.get('email', '').strip()
        password = data.get('password', '').strip()
        role = data.get('role', '').lower()

        # Basic validation
        if not email or not password or not role:
            return jsonify({
                'success': False,
                'message': 'Email, password, and role are required'
            }), 400

        if role not in ['customer', 'employee']:
            return jsonify({
                'success': False,
                'message': 'Role must be customer or employee'
            }), 400

        # CUSTOMER LOGIN
        if role == 'customer':
            query = """
            SELECT
                customer_id,
                full_name,
                email,
                phone_number,
                address
            FROM customer
            WHERE LOWER(TRIM(email)) = LOWER(%(email)s) 
            AND TRIM(password) = %(password)s
        """

        # EMPLOYEE LOGIN
        else:
            query = """
            SELECT employee_id, full_name, email
            FROM employee
            WHERE LOWER(TRIM(email)) = LOWER(%(email)s)
            AND TRIM(password) = %(password)s
        """

        result = execute_query(query, {
            'email': email,
            'password': password
        })

        if isinstance(result, list) and len(result) > 0:
            return jsonify({
                'success': True,
                'message': 'Login successful',
                'user': result[0],
                'role': role
            }), 200
        
        return jsonify({
            'success': False,
            'message': 'Invalid email or password'
        }), 401

    except Exception as e:
        print("LOGIN ERROR FULL:", e)
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500


