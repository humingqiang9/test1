#!/usr/bin/env python3
"""
MySQL SELECT Query Executor
This script connects to a MySQL database and executes a SELECT query.
"""

import mysql.connector
from mysql.connector import Error
import random
import string

def generate_random_string(length=8):
    """Generate a random string for table name"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def create_connection(host_name, user_name, user_password, db_name):
    """Create a database connection"""
    connection = None
    try:
        connection = mysql.connector.connect(
            host=host_name,
            user=user_name,
            passwd=user_password,
            database=db_name
        )
        print("Connection to MySQL DB successful")
    except Error as e:
        print(f"The error '{e}' occurred")
    return connection

def execute_query(connection, query):
    """Execute a SELECT query"""
    cursor = connection.cursor()
    result = None
    try:
        cursor.execute(query)
        result = cursor.fetchall()
        print("Query executed successfully")
        return result
    except Error as e:
        print(f"The error '{e}' occurred")

def main():
    # Database connection parameters
    # Note: In a production environment, these should be stored securely
    host = "localhost"
    username = "root"
    password = "password"
    database = "test_db"
    
    # Establish connection
    connection = create_connection(host, username, password, database)
    
    if connection:
        # Example SELECT query
        random_table_name = generate_random_string()
        select_query = f"SELECT * FROM {random_table_name} LIMIT 10;"
        
        print(f"Executing query: {select_query}")
        
        # Execute the query
        results = execute_query(connection, select_query)
        
        # Display results
        if results:
            for row in results:
                print(row)
        else:
            print("No results returned or query failed.")
        
        # Close connection
        connection.close()
        print("Connection closed.")

if __name__ == "__main__":
    main()