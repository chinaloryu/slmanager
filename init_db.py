import sqlite3
import os

DATABASE = 'database.db'
SCHEMA = 'schema.sql'

def init_db():
    """Initialize the database with the schema."""
    # Check if database already exists
    if os.path.exists(DATABASE):
        print(f"Database {DATABASE} already exists.")
        return
    
    # Create database connection
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # Read and execute schema
    with open(SCHEMA, 'r') as f:
        schema = f.read()
        cursor.executescript(schema)
    
    # Commit and close
    conn.commit()
    conn.close()
    print(f"Database {DATABASE} created successfully.")

if __name__ == '__main__':
    init_db()