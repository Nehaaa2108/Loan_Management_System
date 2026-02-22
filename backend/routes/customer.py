"""
Customer Routes
Handles customer-related operations: apply loan, view loans, make payments
"""

from flask import Blueprint, request, jsonify
from db_connection import execute_query
from datetime import datetime

customer_bp = Blueprint('customer', __name__)

@customer_bp.route('/get-customer-details/<int:customer_id>', methods=['GET'])
def get_customer_details(customer_id):
    """
    Get customer details and account information
    """
    try:
        # Get customer info
        customer_query = """
            SELECT customer_id, full_name, email, phone_number, address 
            FROM customer 
            WHERE customer_id = %(customer_id)s
        """
        customer = execute_query(customer_query, {'customer_id': customer_id})
        
        # Get account info
        account_query = """
            SELECT account_id, account_type, balance, account_status, created_at 
            FROM account 
            WHERE customer_id = %(customer_id)s
        """
        accounts = execute_query(account_query, {'customer_id': customer_id})
        
        if customer and len(customer) > 0:
            return jsonify({
                'success': True,
                'customer': customer[0],
                'accounts': accounts if accounts else []
            }), 200
        else:
            return jsonify({
                'success': False,
                'message': 'Customer not found'
            }), 404
            
    except Exception as e:
        print(f"Error fetching customer details: {e}")
        return jsonify({
            'success': False,
            'message': 'An error occurred'
        }), 500

@customer_bp.route('/apply-loan', methods=['POST'])
def apply_loan():
    """
    Apply for a new loan
    
    Request JSON:
        {
            "customer_id": 1,
            "account_id": 1,
            "loan_type": "Personal",
            "loan_amount": 50000,
            "interest_rate": 8.5,
            "tenure_months": 24
        }
    """
    try:
        data = request.get_json()
        
        # Validation
        required_fields = ['customer_id', 'account_id', 'loan_type', 'loan_amount', 'interest_rate', 'tenure_months']
        for field in required_fields:
            if field not in data:
                return jsonify({
                    'success': False,
                    'message': f'{field} is required'
                }), 400
        
        # Insert loan application (using AUTO_INCREMENT for loan_id)
        insert_query = """
            INSERT INTO loan (
                customer_id, account_id, loan_type, 
                loan_amount, interest_rate, tenure_months, 
                loan_status, created_at
            ) VALUES (
                %(customer_id)s, %(account_id)s, %(loan_type)s,
                %(loan_amount)s, %(interest_rate)s, %(tenure_months)s,
                'pending', CURRENT_TIMESTAMP
            )
        """
        
        result = execute_query(insert_query, {
            'customer_id': data['customer_id'],
            'account_id': data['account_id'],
            'loan_type': data['loan_type'],
            'loan_amount': data['loan_amount'],
            'interest_rate': data['interest_rate'],
            'tenure_months': data['tenure_months']
        }, fetch=False)
        
        if result:
            # Get the last inserted loan_id
            loan_id_query = "SELECT LAST_INSERT_ID() AS loan_id"
            loan_id_result = execute_query(loan_id_query)
            loan_id = loan_id_result[0]['loan_id'] if loan_id_result else None
            return jsonify({
                'success': True,
                'message': 'Loan application submitted successfully',
                'loan_id': loan_id
            }), 201
        else:
            return jsonify({
                'success': False,
                'message': 'Failed to submit loan application'
            }), 500
            
    except Exception as e:
        print(f"Error applying for loan: {e}")
        return jsonify({
            'success': False,
            'message': 'An error occurred while applying for loan'
        }), 500

@customer_bp.route('/get-loans/<int:customer_id>', methods=['GET'])
def get_loans(customer_id):
    """
    Get all loans for a customer
    """
    try:
        query = """
            SELECT 
            loan_id,
            customer_id,
            loan_type,
            loan_amount,
            interest_rate,
            tenure_months,
            loan_status,
            created_at,
            start_date AS application_date,
            (loan_amount - IFNULL((SELECT SUM(amount_paid) FROM loan_payments WHERE loan_id = loan.loan_id), 0)) AS outstanding_balance
            FROM loan
            WHERE customer_id = %(customer_id)s
            ORDER BY created_at DESC
            """
        
        loans = execute_query(query, {'customer_id': customer_id})
        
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

@customer_bp.route('/get-loan-details/<int:loan_id>', methods=['GET'])
def get_loan_details(loan_id):
    """
    Get detailed information about a specific loan
    """
    try:
        # Get loan details
        loan_query = """
            SELECT 
                l.loan_id, l.loan_type, l.loan_amount, l.interest_rate,
                l.tenure_months, l.loan_status, l.created_at AS application_date,l.start_date AS approval_date,
                (l.loan_amount - IFNULL((SELECT SUM(amount_paid) FROM loan_payments WHERE loan_id = l.loan_id), 0)) AS outstanding_balance,
                a.account_id, a.account_type
            FROM loan l
            JOIN account a ON l.account_id = a.account_id
            WHERE l.loan_id = %(loan_id)s
        """
        loan = execute_query(loan_query, {'loan_id': loan_id})
        
        # Get payment history
        payment_query = """
            SELECT 
                payment_id, payment_date, amount_paid AS payment_amount, 
                payment_mode AS payment_method,
                (SELECT (loan_amount - IFNULL(SUM(p2.amount_paid), 0)) 
                 FROM loan_payments p2 
                 WHERE p2.loan_id = loan_payments.loan_id 
                 AND p2.payment_date <= loan_payments.payment_date) AS remaining_balance
            FROM loan_payments
            WHERE loan_id = %(loan_id)s
            ORDER BY payment_date DESC
        """
        payments = execute_query(payment_query, {'loan_id': loan_id})
        
        if loan and len(loan) > 0:
            return jsonify({
                'success': True,
                'loan': loan[0],
                'payments': payments if payments else []
            }), 200
        else:
            return jsonify({
                'success': False,
                'message': 'Loan not found'
            }), 404
            
    except Exception as e:
        print(f"Error fetching loan details: {e}")
        return jsonify({
            'success': False,
            'message': 'An error occurred'
        }), 500

@customer_bp.route('/make-payment', methods=['POST'])
def make_payment():
    """
    Make a payment towards a loan
    
    Request JSON:
        {
            "loan_id": 1,
            "payment_amount": 5000,
            "payment_method": "Online Transfer"
        }
    """
    try:
        data = request.get_json()
        
        # Validation
        if not data.get('loan_id') or not data.get('payment_amount'):
            return jsonify({
                'success': False,
                'message': 'Loan ID and payment amount are required'
            }), 400
        
        loan_id = data['loan_id']
        payment_amount = float(data['payment_amount'])
        payment_method = data.get('payment_method', 'Online Transfer')
        
        # Get current loan amount and total paid
        loan_query = """
            SELECT 
                l.loan_amount,
                IFNULL((SELECT SUM(amount_paid) FROM loan_payments WHERE loan_id = l.loan_id), 0) AS total_paid
            FROM loan l
            WHERE l.loan_id = %(loan_id)s
        """
        loan_result = execute_query(loan_query, {'loan_id': loan_id})
        
        if not loan_result or len(loan_result) == 0:
            return jsonify({
                'success': False,
                'message': 'Loan not found'
            }), 404
        
        loan_amount = float(loan_result[0]['loan_amount'])
        total_paid = float(loan_result[0]['total_paid'])
        outstanding_balance = loan_amount - total_paid
        
        if payment_amount > outstanding_balance:
            return jsonify({
                'success': False,
                'message': f'Payment amount cannot exceed outstanding balance of {outstanding_balance}'
            }), 400
        
        # Calculate new balance
        new_balance = outstanding_balance - payment_amount
        
        # Insert payment record (using AUTO_INCREMENT)
        insert_payment_query = """
            INSERT INTO loan_payments (
                loan_id, payment_date, amount_paid,
                payment_mode, payment_status
            ) VALUES (
                %(loan_id)s, CURDATE(), %(payment_amount)s,
                %(payment_method)s, 'success'
            )
        """
        
        payment_result = execute_query(insert_payment_query, {
            'loan_id': loan_id,
            'payment_amount': payment_amount,
            'payment_method': payment_method
        }, fetch=False)
        
        # Get the last inserted payment_id
        payment_id = None
        if payment_result:
            payment_id_query = "SELECT LAST_INSERT_ID() AS payment_id"
            payment_id_result = execute_query(payment_id_query)
            payment_id = payment_id_result[0]['payment_id'] if payment_id_result else None
        
        # If balance is 0, mark loan as COMPLETED
        if new_balance == 0:
            complete_query = """
                UPDATE loan 
                SET loan_status = 'completed'
                WHERE loan_id = %(loan_id)s
            """
            execute_query(complete_query, {'loan_id': loan_id}, fetch=False)
        
        if payment_result:
            return jsonify({
                'success': True,
                'message': 'Payment processed successfully',
                'payment_id': payment_id,
                'remaining_balance': new_balance
            }), 200
        else:
            return jsonify({
                'success': False,
                'message': 'Failed to process payment'
            }), 500
            
    except Exception as e:
        print(f"Error making payment: {e}")
        return jsonify({
            'success': False,
            'message': 'An error occurred while processing payment'
        }), 500