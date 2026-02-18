"""
Employee Routes
Handles employee operations: view applications, approve/reject loans, reports
"""

from flask import Blueprint, request, jsonify
from db_connection import execute_query

employee_bp = Blueprint('employee', __name__)

@employee_bp.route('/get-all-loans', methods=['GET'])
def get_all_loans():
    """
    Get all loan applications (for employee dashboard)
    Optional query parameter: status (to filter by loan status)
    """
    try:
        status = request.args.get('status', None)
        
        if status:
            query = """
                SELECT 
                    l.loan_id, l.loan_type, l.loan_amount, l.interest_rate,
                    l.tenure_months, l.loan_status, l.created_at AS application_date,
                    l.start_date AS approval_date,
                    (l.loan_amount - IFNULL((SELECT SUM(amount_paid) FROM loan_payments WHERE loan_id = l.loan_id), 0)) AS outstanding_balance,
                    c.customer_id, c.full_name, c.email, c.phone_number,
                    a.account_id, a.account_type, a.balance
                FROM loan l
                JOIN customer c ON l.customer_id = c.customer_id
                JOIN account a ON l.account_id = a.account_id
                WHERE l.loan_status = %(status)s
                ORDER BY l.created_at DESC
            """
            loans = execute_query(query, {'status': status.lower()})
        else:
            query = """
                SELECT 
                    l.loan_id, l.loan_type, l.loan_amount, l.interest_rate,
                    l.tenure_months, l.loan_status, l.created_at AS application_date,
                    l.start_date AS approval_date,
                    (l.loan_amount - IFNULL((SELECT SUM(amount_paid) FROM loan_payments WHERE loan_id = l.loan_id), 0)) AS outstanding_balance,
                    c.customer_id, c.full_name, c.email, c.phone_number,
                    a.account_id, a.account_type, a.balance
                FROM loan l
                JOIN customer c ON l.customer_id = c.customer_id
                JOIN account a ON l.account_id = a.account_id
                ORDER BY l.created_at DESC
            """
            loans = execute_query(query)
        
        return jsonify({
            'success': True,
            'loans': loans if loans else []
        }), 200
        
    except Exception as e:
        print(f"Error fetching loans: {e}")
        return jsonify({
            'success': False,
            'message': 'An error occurred while fetching loans'
        }), 500

@employee_bp.route('/approve-loan', methods=['POST'])
def approve_loan():
    """
    Approve a loan application
    
    Request JSON:
        {
            "loan_id": 1,
            "employee_id": 1
        }
    """
    try:
        data = request.get_json()
        
        if not data.get('loan_id'):
            return jsonify({
                'success': False,
                'message': 'Loan ID is required'
            }), 400
        
        loan_id = data['loan_id']
        
        # Update loan status to APPROVED
        query = """
            UPDATE loan 
            SET loan_status = 'approved',
                start_date = CURDATE(),
                approved_by = %(employee_id)s
            WHERE loan_id = %(loan_id)s
        """
        
        result = execute_query(query, {
            'loan_id': loan_id,
            'employee_id': data.get('employee_id')
        }, fetch=False)
        
        if result:
            return jsonify({
                'success': True,
                'message': 'Loan approved successfully'
            }), 200
        else:
            return jsonify({
                'success': False,
                'message': 'Failed to approve loan'
            }), 500
            
    except Exception as e:
        print(f"Error approving loan: {e}")
        return jsonify({
            'success': False,
            'message': 'An error occurred while approving loan'
        }), 500

@employee_bp.route('/reject-loan', methods=['POST'])
def reject_loan():
    """
    Reject a loan application
    
    Request JSON:
        {
            "loan_id": 1,
            "employee_id": 1
        }
    """
    try:
        data = request.get_json()
        
        if not data.get('loan_id'):
            return jsonify({
                'success': False,
                'message': 'Loan ID is required'
            }), 400
        
        loan_id = data['loan_id']
        
        # Update loan status to REJECTED
        query = """
            UPDATE loan 
            SET loan_status = 'rejected',
                approved_by = %(employee_id)s
            WHERE loan_id = %(loan_id)s
        """
        
        result = execute_query(query, {
            'loan_id': loan_id,
            'employee_id': data.get('employee_id')
        }, fetch=False)
        
        if result:
            return jsonify({
                'success': True,
                'message': 'Loan rejected'
            }), 200
        else:
            return jsonify({
                'success': False,
                'message': 'Failed to reject loan'
            }), 500
            
    except Exception as e:
        print(f"Error rejecting loan: {e}")
        return jsonify({
            'success': False,
            'message': 'An error occurred while rejecting loan'
        }), 500

@employee_bp.route('/get-all-customers', methods=['GET'])
def get_all_customers():
    """
    Get all customers with their account details
    """
    try:
        query = """
            SELECT 
                c.customer_id, c.full_name, c.email, 
                c.phone_number, c.address, c.created_at,
                COUNT(DISTINCT a.account_id) AS account_count,
                COUNT(DISTINCT l.loan_id) AS loan_count
            FROM customer c
            LEFT JOIN account a ON c.customer_id = a.customer_id
            LEFT JOIN loan l ON c.customer_id = l.customer_id
            GROUP BY c.customer_id, c.full_name, c.email,
                     c.phone_number, c.address, c.created_at
            ORDER BY c.created_at DESC
        """
        
        customers = execute_query(query)
        
        return jsonify({
            'success': True,
            'customers': customers if customers else []
        }), 200
        
    except Exception as e:
        print(f"Error fetching customers: {e}")
        return jsonify({
            'success': False,
            'message': 'An error occurred while fetching customers'
        }), 500

@employee_bp.route('/get-all-employees', methods=['GET'])
def get_all_employees():
    """
    Get all employees
    """
    try:
        query = """
            SELECT 
                employee_id, full_name, email, created_at
            FROM employee
            ORDER BY created_at DESC
        """
        
        employees = execute_query(query)
        
        return jsonify({
            'success': True,
            'employees': employees if employees else []
        }), 200
        
    except Exception as e:
        print(f"Error fetching employees: {e}")
        return jsonify({
            'success': False,
            'message': 'An error occurred while fetching employees'
        }), 500

@employee_bp.route('/get-statistics', methods=['GET'])
def get_statistics():
    """
    Get dashboard statistics for employees
    """
    try:
        # Total loans
        total_loans_query = "SELECT COUNT(*) AS total FROM loan"
        total_loans = execute_query(total_loans_query)
        
        # Pending loans
        pending_loans_query = "SELECT COUNT(*) AS pending FROM loan WHERE loan_status = 'pending'"
        pending_loans = execute_query(pending_loans_query)
        
        # Approved loans
        approved_loans_query = "SELECT COUNT(*) AS approved FROM loan WHERE loan_status = 'approved'"
        approved_loans = execute_query(approved_loans_query)
        
        # Total customers
        total_customers_query = "SELECT COUNT(*) AS total FROM customer"
        total_customers = execute_query(total_customers_query)
        
        # Total loan amount disbursed
        total_amount_query = """
            SELECT IFNULL(SUM(loan_amount), 0) AS total_amount 
            FROM loan 
            WHERE loan_status IN ('approved', 'completed')
        """
        total_amount = execute_query(total_amount_query)
        
        # Outstanding amount
        outstanding_query = """
            SELECT IFNULL(SUM(l.loan_amount - IFNULL((SELECT SUM(amount_paid) FROM loan_payments WHERE loan_id = l.loan_id), 0)), 0) AS outstanding 
            FROM loan l
            WHERE l.loan_status = 'approved'
        """
        outstanding = execute_query(outstanding_query)
        
        return jsonify({
            'success': True,
            'statistics': {
                'total_loans': total_loans[0]['total'] if total_loans else 0,
                'pending_loans': pending_loans[0]['pending'] if pending_loans else 0,
                'approved_loans': approved_loans[0]['approved'] if approved_loans else 0,
                'total_customers': total_customers[0]['total'] if total_customers else 0,
                'total_amount_disbursed': float(total_amount[0]['total_amount']) if total_amount else 0,
                'outstanding_amount': float(outstanding[0]['outstanding']) if outstanding else 0
            }
        }), 200
        
    except Exception as e:
        print(f"Error fetching statistics: {e}")
        return jsonify({
            'success': False,
            'message': 'An error occurred while fetching statistics'
        }), 500