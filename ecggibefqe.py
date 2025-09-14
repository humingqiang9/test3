#!/usr/bin/env python3
"""
A simple script to set a key-value pair in Redis.
"""

import redis
import random
import string

def generate_random_string(length=10):
    """Generate a random string of specified length."""
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def main():
    # Connect to Redis (assuming it's running on localhost:6379)
    try:
        r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
        
        # Test the connection
        r.ping()
        print("Connected to Redis successfully!")
        
        # Generate a random key and value
        key = "test_key:" + generate_random_string(5)
        value = "test_value:" + generate_random_string(8)
        
        # Set the key-value pair in Redis
        r.set(key, value)
        print(f"Set key '{key}' with value '{value}'")
        
        # Verify by getting the value back
        retrieved_value = r.get(key)
        print(f"Retrieved value for '{key}': {retrieved_value}")
        
    except redis.ConnectionError:
        print("Error: Could not connect to Redis. Please ensure Redis is running.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()