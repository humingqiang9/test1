#!/usr/bin/env python3
"""
PostgreSQL Connection Script
This script demonstrates how to connect to a PostgreSQL database using psycopg2.
"""

import psycopg2
from psycopg2 import sql
import os
import sys

def create_connection():
    """
    Create a connection to PostgreSQL database.
    Uses environment variables for credentials or defaults for demonstration.
    """
    try:
        # Get connection parameters from environment variables or use defaults
        host = os.getenv('DB_HOST', 'localhost')
        port = os.getenv('DB_PORT', '5432')
        database = os.getenv('DB_NAME', 'postgres')
        user = os.getenv('DB_USER', 'postgres')
        password = os.getenv('DB_PASSWORD', 'postgres')
        
        # Establish connection
        connection = psycopg2.connect(
            host=host,
            port=port,
            database=database,
            user=user,
            password=password
        )
        
        print("Successfully connected to PostgreSQL database")
        return connection
        
    except psycopg2.Error as e:
        print(f"Error connecting to PostgreSQL: {e}")
        return None

def execute_sample_query(connection):
    """
    Execute a sample query to test the connection.
    """
    try:
        cursor = connection.cursor()
        
        # Execute a simple query
        cursor.execute("SELECT version();")
        db_version = cursor.fetchone()
        print(f"PostgreSQL database version: {db_version[0]}")
        
        # Close cursor
        cursor.close()
        return True
        
    except psycopg2.Error as e:
        print(f"Error executing query: {e}")
        return False

def main():
    """
    Main function to run the PostgreSQL connection example.
    """
    print("PostgreSQL Connection Example")
    print("-" * 30)
    
    # Create connection
    conn = create_connection()
    
    if conn:
        # Execute sample query
        execute_sample_query(conn)
        
        # Close connection
        conn.close()
        print("Database connection closed.")
    else:
        print("Failed to establish database connection.")
        sys.exit(1)

if __name__ == "__main__":
    main()