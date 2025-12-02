# Calculator Module

This module provides basic and advanced arithmetic operations.

## Installation

```bash
# Assuming this is part of a larger project, you would
# simply import it from your project structure.
# If standalone, you would install it via pip:
# pip install your-calculator-module
```

## Usage

```python
from src.calculator import add, subtract, multiply, divide, power, sqrt, mod

# Basic Operations
print(f"2 + 3 = {add(2, 3)}")            # Output: 5.0
print(f"10 - 5 = {subtract(10, 5)}")     # Output: 5.0
print(f"4 * 5 = {multiply(4, 5)}")       # Output: 20.0
print(f"10 / 2 = {divide(10, 2)}")       # Output: 5.0

try:
    divide(10, 0)
except ValueError as e:
    print(f"Error: {e}")                 # Output: Error: Division by zero

# Advanced Operations
print(f"2 ^ 3 = {power(2, 3)}")          # Output: 8.0
print(f"5 ^ 2 = {power(5)}")             # Output: 25.0 (default exponent is 2)
print(f"sqrt(16) = {sqrt(16)}")          # Output: 4.0

try:
    sqrt(-4)
except ValueError as e:
    print(f"Error: {e}")                 # Output: Error: Square root of negative number

print(f"10 % 3 = {mod(10, 3)}")          # Output: 1.0

try:
    mod(10, 0)
except ValueError as e:
    print(f"Error: {e}")                 # Output: Error: Division by zero for modulo operation
```

## CLI Usage

You can also use the calculator from the command line.

**Format:**
`python main.py <operation> <number1> [number2]`

**Operations:**
*   `add`: Adds two numbers.
*   `subtract`: Subtracts the second number from the first.
*   `multiply`: Multiplies two numbers.
*   `divide`: Divides the first number by the second.
*   `power`: Raises the first number to the power of the second.
*   `sqrt`: Calculates the square root of a single number.
*   `mod`: Calculates the modulo of the first number by the second.

**Examples:**

```bash
# Addition
python main.py add 10 5
# Expected Output: Result: 15.0

# Subtraction
python main.py subtract 10 5
# Expected Output: Result: 5.0

# Multiplication
python main.py multiply 4 7
# Expected Output: Result: 28.0

# Division
python main.py divide 20 4
# Expected Output: Result: 5.0

# Power
python main.py power 2 3
# Expected Output: Result: 8.0

# Square Root
python main.py sqrt 81
# Expected Output: Result: 9.0

# Modulo
python main.py mod 10 3
# Expected Output: Result: 1.0

# Division by zero error
python main.py divide 10 0
# Expected Output: Error: Division by zero

# Square root of a negative number error
python main.py sqrt -9
# Expected Output: Error: Square root of negative number
```