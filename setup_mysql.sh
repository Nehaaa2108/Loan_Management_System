#!/bin/bash

# Loan Management System - Quick Setup Script for MySQL
# This script automates the MySQL setup process

set -e  # Exit on any error

echo "================================================"
echo "Loan Management System - MySQL Setup"
echo "================================================"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored messages
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}→ $1${NC}"
}

# Check if MySQL is installed
print_info "Checking MySQL installation..."
if command -v mysql &> /dev/null; then
    print_success "MySQL is installed"
else
    print_error "MySQL is not installed. Please install MySQL first:"
    echo "  Ubuntu/Debian: sudo apt install mysql-server"
    echo "  macOS: brew install mysql"
    exit 1
fi

# Check if Python is installed
print_info "Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    print_success "Python is installed: $PYTHON_VERSION"
else
    print_error "Python 3 is not installed. Please install Python 3.8+"
    exit 1
fi

# Get database credentials
echo ""
echo "================================================"
echo "Database Configuration"
echo "================================================"
read -p "Enter MySQL root password: " -s MYSQL_ROOT_PASSWORD
echo ""
read -p "Enter new database name (default: loan_management): " DB_NAME
DB_NAME=${DB_NAME:-loan_management}

read -p "Enter new database user (default: loan_admin): " DB_USER
DB_USER=${DB_USER:-loan_admin}

read -p "Enter password for database user: " -s DB_PASSWORD
echo ""

# Create database and user
print_info "Creating database and user..."
mysql -u root -p"$MYSQL_ROOT_PASSWORD" <<EOF
CREATE DATABASE IF NOT EXISTS $DB_NAME CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER IF NOT EXISTS '$DB_USER'@'localhost' IDENTIFIED BY '$DB_PASSWORD';
CREATE USER IF NOT EXISTS '$DB_USER'@'%' IDENTIFIED BY '$DB_PASSWORD';
GRANT ALL PRIVILEGES ON $DB_NAME.* TO '$DB_USER'@'localhost';
GRANT ALL PRIVILEGES ON $DB_NAME.* TO '$DB_USER'@'%';
FLUSH PRIVILEGES;
EOF

if [ $? -eq 0 ]; then
    print_success "Database and user created successfully"
else
    print_error "Failed to create database and user"
    exit 1
fi

# Load schema
print_info "Loading database schema..."
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
mysql -u "$DB_USER" -p"$DB_PASSWORD" "$DB_NAME" < "$SCRIPT_DIR/Database/database_setup.sql"

if [ $? -eq 0 ]; then
    print_success "Database schema loaded successfully"
else
    print_error "Failed to load database schema"
    exit 1
fi

# Update db_connection.py
print_info "Updating database configuration..."
cat > "$SCRIPT_DIR/backend/db_connection.py" <<EOF
"""
Database Connection Module
Handles MySQL database connectivity for Loan Management System
"""

import mysql.connector
from mysql.connector import Error
import os

# Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': '$DB_USER',
    'password': '$DB_PASSWORD',
    'database': '$DB_NAME',
    'port': 3306,
    'autocommit': False
}

def get_connection():
    """
    Creates and returns a connection to MySQL database
    Returns:
        connection object if successful, None if failed
    """
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as error:
        print(f"Database connection error: {error}")
        return None

def execute_query(query, params=None, fetch=True):
    """
    Execute a SQL query with parameters
    
    Args:
        query: SQL query string
        params: Dictionary or tuple of parameters for the query
        fetch: Boolean - whether to fetch results (SELECT) or not (INSERT/UPDATE)
    
    Returns:
        List of dictionaries for SELECT queries
        Number of affected rows for INSERT/UPDATE/DELETE
        None if error occurs
    """
    connection = get_connection()
    if not connection:
        return None
    
    cursor = None
    try:
        cursor = connection.cursor(dictionary=True)
        
        if params:
            if isinstance(params, dict):
                cursor.execute(query, params)
            else:
                cursor.execute(query, params)
        else:
            cursor.execute(query)
        
        if fetch:
            result = cursor.fetchall()
            return result
        else:
            connection.commit()
            return cursor.rowcount
            
    except Error as error:
        print(f"Query execution error: {error}")
        if connection:
            connection.rollback()
        return None
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()

def test_connection():
    """
    Test database connection
    Returns True if successful, False otherwise
    """
    connection = get_connection()
    if connection:
        connection.close()
        print("Database connection successful!")
        return True
    else:
        print("Database connection failed!")
        return False

if __name__ == "__main__":
    test_connection()
EOF

print_success "Database configuration updated"

# Install Python dependencies
print_info "Installing Python dependencies..."
cd "$SCRIPT_DIR/backend"
pip3 install -r requirements.txt > /dev/null 2>&1

if [ $? -eq 0 ]; then
    print_success "Python dependencies installed"
else
    print_error "Failed to install Python dependencies"
    exit 1
fi

# Test database connection
print_info "Testing database connection..."
cd "$SCRIPT_DIR/backend"
python3 db_connection.py

# Get IP address
print_info "Detecting IP address..."
if command -v hostname &> /dev/null; then
    IP_ADDRESS=$(hostname -I | awk '{print $1}')
    print_success "Server IP address: $IP_ADDRESS"
else
    print_info "Could not detect IP address automatically"
fi

# Final instructions
echo ""
echo "================================================"
echo "Setup Complete!"
echo "================================================"
echo ""
print_success "Database: $DB_NAME"
print_success "User: $DB_USER"
print_success "All tables created with sample data"
echo ""
echo "To start the application:"
echo "  cd $SCRIPT_DIR/backend"
echo "  python3 app.py"
echo ""
echo "Access the application:"
echo "  Local: http://localhost:5000"
if [ ! -z "$IP_ADDRESS" ]; then
echo "  Remote: http://$IP_ADDRESS:5000"
fi
echo ""
echo "Default credentials:"
echo "  Customer: customer@gmail.com / password123"
echo "  Employee: employee@gmail.com / password123"
echo ""
echo "For more information, see MYSQL_SETUP_GUIDE.md"
echo "================================================"
