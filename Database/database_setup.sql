-- ================================================
-- LOAN MANAGEMENT SYSTEM - MySQL DATABASE SETUP
-- ================================================

-- Drop tables if they exist (MySQL syntax)
SET FOREIGN_KEY_CHECKS = 0;
DROP TABLE IF EXISTS loan_payments;
DROP TABLE IF EXISTS loan;
DROP TABLE IF EXISTS account;
DROP TABLE IF EXISTS employee;
DROP TABLE IF EXISTS customer;
SET FOREIGN_KEY_CHECKS = 1;

-- CUSTOMER TABLE
CREATE TABLE customer (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(50) NOT NULL,
    email VARCHAR(50) UNIQUE NOT NULL,
    phone_number VARCHAR(10) NOT NULL,
    password VARCHAR(50) NOT NULL,
    address TEXT,
    account_status VARCHAR(15) DEFAULT 'active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- EMPLOYEE TABLE
CREATE TABLE employee (
    employee_id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(50) NOT NULL,
    email VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(50) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ACCOUNT TABLE
CREATE TABLE account (
    account_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    account_number VARCHAR(20) UNIQUE NOT NULL,
    account_type VARCHAR(15),
    balance DECIMAL(12,2) DEFAULT 0,
    account_status VARCHAR(15) DEFAULT 'active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_account_customer
        FOREIGN KEY (customer_id) REFERENCES customer(customer_id)
        ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- LOAN TABLE
CREATE TABLE loan (
    loan_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    account_id INT NOT NULL,
    loan_type VARCHAR(20),
    loan_amount DECIMAL(12,2) NOT NULL,
    interest_rate DECIMAL(5,2) NOT NULL,
    tenure_months INT NOT NULL,
    loan_status VARCHAR(20) DEFAULT 'pending',
    approved_by INT,
    start_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_loan_customer FOREIGN KEY (customer_id) REFERENCES customer(customer_id) ON DELETE CASCADE,
    CONSTRAINT fk_loan_account FOREIGN KEY (account_id) REFERENCES account(account_id) ON DELETE CASCADE,
    CONSTRAINT fk_loan_employee FOREIGN KEY (approved_by) REFERENCES employee(employee_id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- LOAN PAYMENTS TABLE
CREATE TABLE loan_payments (
    payment_id INT AUTO_INCREMENT PRIMARY KEY,
    loan_id INT NOT NULL,
    payment_date DATE DEFAULT (CURRENT_DATE),
    amount_paid DECIMAL(12,2) NOT NULL,
    payment_mode VARCHAR(15),
    payment_status VARCHAR(15) DEFAULT 'success',
    CONSTRAINT fk_payment_loan FOREIGN KEY (loan_id) REFERENCES loan(loan_id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Insert sample data
-- Sample Customers
INSERT INTO customer (customer_id, full_name, email, phone_number, password, address, account_status, created_at) 
VALUES 
(1, 'John Doe', 'customer@gmail.com', '1234567890', 'password123', 'Mumbai, Maharashtra', 'active', CURRENT_TIMESTAMP),
(2, 'Jane Smith', 'jane@gmail.com', '9876543210', 'password123', 'Delhi, India', 'active', CURRENT_TIMESTAMP),
(3, 'Robert Johnson', 'robert@gmail.com', '5551234567', 'password123', 'Bangalore, Karnataka', 'active', CURRENT_TIMESTAMP);

-- Sample Employees
INSERT INTO employee (employee_id, full_name, email, password, created_at) 
VALUES 
(1, 'Alice Williams', 'employee@gmail.com', 'password123', CURRENT_TIMESTAMP),
(2, 'Bob Martin', 'bob@gmail.com', 'password123', CURRENT_TIMESTAMP);

-- Sample Accounts
INSERT INTO account (account_id, customer_id, account_number, account_type, balance, account_status, created_at) 
VALUES 
(1, 1, 'ACC1001', 'Savings', 50000, 'active', CURRENT_TIMESTAMP),
(2, 2, 'ACC1002', 'Current', 100000, 'active', CURRENT_TIMESTAMP),
(3, 3, 'ACC1003', 'Savings', 75000, 'active', CURRENT_TIMESTAMP);

-- Sample Loans
INSERT INTO loan (loan_id, customer_id, account_id, loan_type, loan_amount, interest_rate, tenure_months, loan_status, approved_by, start_date, created_at) 
VALUES 
(1, 1, 1, 'Personal', 100000, 10.5, 24, 'approved', 1, DATE_SUB(CURDATE(), INTERVAL 30 DAY), CURRENT_TIMESTAMP),
(2, 2, 2, 'Home', 2000000, 8.5, 240, 'pending', NULL, NULL, CURRENT_TIMESTAMP),
(3, 3, 3, 'Car', 500000, 9.0, 60, 'approved', 1, DATE_SUB(CURDATE(), INTERVAL 15 DAY), CURRENT_TIMESTAMP),
(4, 1, 1, 'Education', 300000, 7.5, 48, 'rejected', 2, NULL, CURRENT_TIMESTAMP);

-- Sample Loan Payments
INSERT INTO loan_payments (payment_id, loan_id, payment_date, amount_paid, payment_mode, payment_status) 
VALUES 
(1, 1, DATE_SUB(CURDATE(), INTERVAL 25 DAY), 5000, 'Online', 'success'),
(2, 1, DATE_SUB(CURDATE(), INTERVAL 20 DAY), 5000, 'Bank Transfer', 'success'),
(3, 3, DATE_SUB(CURDATE(), INTERVAL 10 DAY), 10000, 'Online', 'success');

COMMIT;
