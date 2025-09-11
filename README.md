# PostgreSQL Connection Script

This script demonstrates how to connect to a PostgreSQL database using Python and the psycopg2 library.

## Prerequisites

1. Python 3.x installed
2. psycopg2 library installed (`pip install psycopg2-binary`)
3. Access to a PostgreSQL database with valid credentials

## How to Use

1. Modify the `conn_params` dictionary in the script with your actual database credentials:
   - `dbname`: Your database name
   - `user`: Your PostgreSQL username
   - `password`: Your PostgreSQL password
   - `host`: Database server address (localhost for local installation)
   - `port`: Database port (default is 5432)

2. Run the script:
   ```
   python postgres_connection.py
   ```

## What the Script Does

1. Establishes a connection to the PostgreSQL database
2. Creates a cursor object
3. Executes a simple query to get the database version
4. Fetches and displays the result
5. Properly closes the cursor and connection

## Error Handling

The script includes basic error handling for database connection issues. If there's an error, it will be displayed in the console.