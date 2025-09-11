#!/usr/bin/env python3
"""
PostgreSQL Connection Script using psycopg2
This script demonstrates how to connect to a PostgreSQL database.
"""

import psycopg2
from psycopg2 import sql
import os
import sys

def create_connection():
    """
    Create a connection to PostgreSQL database.
    Uses environment variables for credentials or defaults.
    """
    try:
        # Database connection parameters
        host = os.getenv('DB_HOST', 'localhost')
        port = os.getenv('DB_PORT', '5432')
        database = os.getenv('DB_NAME', 'postgres')
        user = os.getenv('DB_USER', 'postgres')
        password = os.getenv('DB_PASSWORD', '')
        
        # Create connection
        conn = psycopg2.connect(
            host=host,
            port=port,
            database=database,
            user=user,
            password=password
        )
        
        print("Connected to PostgreSQL database successfully!")
        return conn
        
    except psycopg2.OperationalError as e:
        print(f"OperationalError: {e}")
        return None
    except psycopg2.Error as e:
        print(f"Error connecting to PostgreSQL: {e}")
        return None

def execute_query(conn, query):
    """
    Execute a SQL query and return the results.
    """
    try:
        cursor = conn.cursor()
        cursor.execute(query)
        results = cursor.fetchall()
        cursor.close()
        return results
    except psycopg2.Error as e:
        print(f"Error executing query: {e}")
        return None

def close_connection(conn):
    """
    Close the database connection.
    """
    if conn:
        conn.close()
        print("Database connection closed.")

def test_connection_params():
    """
    Test function to display connection parameters without actually connecting.
    """
    host = os.getenv('DB_HOST', 'localhost')
    port = os.getenv('DB_PORT', '5432')
    database = os.getenv('DB_NAME', 'postgres')
    user = os.getenv('DB_USER', 'postgres')
    password = os.getenv('DB_PASSWORD', '(not set)')
    
    print("Connection parameters (for testing purposes only):")
    print(f"  Host: {host}")
    print(f"  Port: {port}")
    print(f"  Database: {database}")
    print(f"  User: {user}")
    print(f"  Password: {password}")
    print()

def main():
    """
    Main function to demonstrate database connection.
    """
    print("PostgreSQL Connection Script")
    print("=" * 30)
    
    # Show connection parameters for reference
    test_connection_params()
    
    print("Attempting to connect to PostgreSQL database...")
    print("Note: This script requires a running PostgreSQL server.")
    print()
    
    # Create connection
    conn = create_connection()
    
    if conn:
        print("Success! You can now execute queries against the database.")
        # Example query (this would need to be modified based on your database schema)
        # Uncomment the following lines if you have a specific query to run
        # query = "SELECT version();"
        # results = execute_query(conn, query)
        # if results:
        #     for row in results:
        #         print(row)
        
        # Close connection
        close_connection(conn)
    else:
        print("Failed to establish database connection.")
        print("Please ensure:")
        print("1. A PostgreSQL server is running")
        print("2. Connection parameters are correct")
        print("3. Environment variables are set appropriately")
        print()
        print("To set environment variables, you can use:")
        print("  export DB_HOST=your_host")
        print("  export DB_PORT=your_port")
        print("  export DB_NAME=your_database")
        print("  export DB_USER=your_username")
        print("  export DB_PASSWORD=your_password")
        sys.exit(1)

if __name__ == "__main__":
    main()