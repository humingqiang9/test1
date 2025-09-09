import psycopg2
from psycopg2 import Error
import random
import string

def generate_random_filename():
    """Generate a random filename with .py extension"""
    random_chars = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"postgres_connection_{random_chars}.py"

def connect_to_postgresql():
    """Establish connection to PostgreSQL database"""
    try:
        # Database connection parameters - replace with your actual credentials
        connection = psycopg2.connect(
            user="your_username",
            password="your_password",
            host="localhost",  # or your database server IP
            port="5432",       # default PostgreSQL port
            database="your_database_name"
        )
        
        # Create cursor to execute database operations
        cursor = connection.cursor()
        
        # Print PostgreSQL connection properties
        print("PostgreSQL server information")
        print(connection.get_dsn_parameters(), "\n")
        
        # Execute a simple query
        cursor.execute("SELECT version();")
        
        # Fetch result
        record = cursor.fetchone()
        print("You are connected to - ", record, "\n")
        
        # Close cursor and connection
        cursor.close()
        connection.close()
        print("PostgreSQL connection is closed")
        
    except (Exception, Error) as error:
        print("Error while connecting to PostgreSQL", error)

if __name__ == "__main__":
    print("PostgreSQL Connection Script")
    connect_to_postgresql()