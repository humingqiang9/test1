import psycopg2
from psycopg2 import sql

def connect_to_postgresql():
    try:
        # Connection parameters - replace these with your actual database credentials
        conn_params = {
            'dbname': 'your_database_name',  # e.g., 'postgres' or your specific database name
            'user': 'your_username',         # e.g., 'postgres' or your username
            'password': 'your_password',     # your actual password
            'host': 'localhost',             # or your database server IP (e.g., '192.168.1.100')
            'port': '5432'                   # default PostgreSQL port
        }
        
        # Establishing the connection
        conn = psycopg2.connect(**conn_params)
        print("Connected to PostgreSQL database!")
        
        # Creating a cursor object
        cur = conn.cursor()
        
        # Executing a simple query
        cur.execute("SELECT version();")
        
        # Fetching the result
        db_version = cur.fetchone()
        print(f"PostgreSQL database version: {db_version}")
        
        # Closing the cursor and connection
        cur.close()
        conn.close()
        print("Connection closed.")
        
    except (Exception, psycopg2.DatabaseError) as error:
        print(f"Error while connecting to PostgreSQL: {error}")

if __name__ == "__main__":
    connect_to_postgresql()