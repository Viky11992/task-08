import math

def add(a: float, b: float) -> float:
    """Returns the sum of two numbers."""
    return a + b

def subtract(a: float, b: float) -> float:
    """Returns the difference between two numbers."""
    return a - b

def multiply(a: float, b: float) -> float:
    """Returns the product of two numbers."""
    return a * b

def divide(a: float, b: float) -> float:
    """
    Divides the first number by the second.
    Raises ValueError if b is 0.
    """
    if b == 0:
        raise ValueError("Division by zero")
    return a / b

def power(base: float, exponent: float = 2) -> float:
    """
    Raises the base to the power of the exponent.
    Exponent defaults to 2 if not provided.
    """
    return base ** exponent

def sqrt(number: float) -> float:
    """
    Calculates the square root of a number.
    Raises ValueError if the number is negative.
    """
    if number < 0:
        raise ValueError("Square root of negative number")
    return math.sqrt(number)

def mod(a: float, b: float) -> float:
    """
    Calculates the remainder of a division.
    Raises ValueError if b is 0.
    """
    if b == 0:
        raise ValueError("Division by zero for modulo operation")
    return a % b
if __name__ == "__main__":
    ()

