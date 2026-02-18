"""
Database Connection Module
Handles MySQL database connectivity for Loan Management System
"""

import mysql.connector
from mysql.connector import Error
import os

# Database Configuration
# Update these values according to your MySQL setup
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Neha#123',
    'database': 'loan_management_system',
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
            # Convert named parameters (:param) to %s for MySQL
            # MySQL uses %s for all parameter types
            if isinstance(params, dict):
                cursor.execute(query, params)
            else:
                cursor.execute(query, params)
        else:
            cursor.execute(query)
        
        if fetch:
            # For SELECT queries
            result = cursor.fetchall()
            return result
        else:
            # For INSERT/UPDATE/DELETE queries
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
    # Test the connection when running this file directly
    test_connection()