import sqlite3
import hashlib
import os

DATABASE = 'database.db'

def hash_password(password):
    """Hash a password for storing."""
    salt = os.urandom(32)
    pwdhash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return salt + pwdhash

def add_admin_user(username, password):
    """Add an admin user to the database."""
    # Create database connection
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    try:
        # Hash the password
        hashed_password = hash_password(password)
        
        # Insert the user
        cursor.execute(
            'INSERT INTO users (username, password) VALUES (?, ?)',
            (username, hashed_password)
        )
        conn.commit()
        print(f"User '{username}' created successfully with ID: {cursor.lastrowid}")
        return True
    except sqlite3.IntegrityError as e:
        print(f"Error: Username '{username}' already exists or database error: {e}")
        return False
    except Exception as e:
        print(f"Error creating user: {e}")
        return False
    finally:
        conn.close()

if __name__ == '__main__':
    # Add the admin user
    add_admin_user('loryu', 'Test#202510')