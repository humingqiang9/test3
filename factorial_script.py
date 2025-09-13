import random
import string
import os

def factorial(n):
    """
    Calculate the factorial of a number.
    
    Args:
        n (int): A non-negative integer
    
    Returns:
        int: The factorial of n
    
    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    
    if n == 0 or n == 1:
        return 1
    
    result = 1
    for i in range(2, n + 1):
        result *= i
    
    return result

def generate_random_filename():
    """Generate a random filename with .py extension."""
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.py"

def save_factorial_function_to_file():
    """Save the factorial function to a randomly named Python file."""
    filename = generate_random_filename()
    
    function_code = '''
def factorial(n):
    """
    Calculate the factorial of a number.
    
    Args:
        n (int): A non-negative integer
    
    Returns:
        int: The factorial of n
    
    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    
    if n == 0 or n == 1:
        return 1
    
    result = 1
    for i in range(2, n + 1):
        result *= i
    
    return result

# Example usage
if __name__ == "__main__":
    number = 5
    print(f"Factorial of {number} is {factorial(number)}")
'''
    
    with open(filename, 'w') as f:
        f.write(function_code)
    
    return filename

# Generate a random filename and save the function
if __name__ == "__main__":
    saved_file = save_factorial_function_to_file()
    print(f"Factorial function saved to: {saved_file}")
    
    # Test the saved function by running it
    print(f"Testing the saved function:")
    os.system(f"python {saved_file}")