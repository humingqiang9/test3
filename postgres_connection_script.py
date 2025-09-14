#!/usr/bin/env python3
"""
PostgreSQL Connection Script
This script demonstrates how to connect to a PostgreSQL database using psycopg2.
"""

import psycopg2
from psycopg2 import sql

def connect_to_postgres():
    """
    Establishes a connection to a PostgreSQL database.
    
    Returns:
        connection object or None
    """
    try:
        # Database connection parameters
        # Note: In production, these should be stored in environment variables or a config file
        conn_params = {
            'dbname': 'your_database_name',
            'user': 'your_username',
            'password': 'your_password',
            'host': 'localhost',
            'port': '5432'
        }
        
        # Establishing the connection
        conn = psycopg2.connect(**conn_params)
        print("Connected to PostgreSQL database successfully!")
        
        # Creating a cursor object
        cursor = conn.cursor()
        
        # Executing a simple query
        cursor.execute("SELECT version();")
        
        # Fetching the result
        db_version = cursor.fetchone()
        print(f"PostgreSQL database version: {db_version[0]}")
        
        # Closing the cursor and connection
        cursor.close()
        conn.close()
        print("Connection closed.")
        
        return conn
        
    except psycopg2.Error as e:
        print(f"Error connecting to PostgreSQL: {e}")
        return None

def main():
    """Main function to execute the connection"""
    print("Starting PostgreSQL connection test...")
    connect_to_postgres()

if __name__ == "__main__":
    main()