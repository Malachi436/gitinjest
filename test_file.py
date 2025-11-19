"""
A simple test file to check if the chunking functionality works.
"""

def hello_world():
    """A simple function that prints hello world."""
    print("Hello, World!")
    return "Hello, World!"

def add_numbers(a, b):
    """Add two numbers together."""
    return a + b

def multiply_numbers(x, y):
    """Multiply two numbers together."""
    return x * y

class Calculator:
    """A simple calculator class."""
    
    def __init__(self):
        """Initialize the calculator."""
        self.result = 0
    
    def add(self, value):
        """Add a value to the result."""
        self.result += value
        return self.result
    
    def multiply(self, value):
        """Multiply the result by a value."""
        self.result *= value
        return self.result
    
    def get_result(self):
        """Get the current result."""
        return self.result

if __name__ == "__main__":
    # Test the functions
    hello_world()
    print(add_numbers(5, 3))
    print(multiply_numbers(4, 7))
    
    # Test the class
    calc = Calculator()
    calc.add(10)
    calc.multiply(2)
    print(calc.get_result())