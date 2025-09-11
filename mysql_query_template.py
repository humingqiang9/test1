import mysql.connector
import random
import string

def generate_random_filename():
    """Generate a random filename with .py extension"""
    letters = string.ascii_lowercase
    random_name = ''.join(random.choice(letters) for i in range(10))
    return random_name + ".py"

def execute_select_query():
    """Execute a SELECT query on MySQL"""
    try:
        # Database connection parameters
        config = {
            'user': 'user',
            'password': 'password',
            'host': 'localhost',
            'database': 'testdb',
            'raise_on_warnings': True
        }
        
        # Establish connection
        cnx = mysql.connector.connect(**config)
        cursor = cnx.cursor()
        
        # Execute SELECT query
        query = "SELECT * FROM users"
        cursor.execute(query)
        
        # Fetch and print results
        results = cursor.fetchall()
        print("Query Results:")
        for row in results:
            print(row)
            
    except mysql.connector.Error as err:
        print(f"Error: {err}")
    finally:
        # Close connections
        if 'cursor' in locals():
            cursor.close()
        if 'cnx' in locals():
            cnx.close()

if __name__ == "__main__":
    execute_select_query()