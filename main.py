import argparse
import sys
from src.calculator.operations import add, subtract, multiply, divide, power, sqrt, mod

def main():
    parser = argparse.ArgumentParser(description="A simple command-line calculator.")
    parser.add_argument("operation", type=str,
                        choices=["add", "subtract", "multiply", "divide", "power", "sqrt", "mod"],
                        help="The operation to perform.")
    parser.add_argument("numbers", type=float, nargs="+",
                        help="The numbers to perform the operation on.")

    args = parser.parse_args()

    operation = args.operation
    numbers = args.numbers

    result = None
    try:
        if operation == "add":
            if len(numbers) < 2: raise ValueError("add requires at least two numbers.")
            result = sum(numbers)
        elif operation == "subtract":
            if len(numbers) < 2: raise ValueError("subtract requires at least two numbers.")
            result = numbers[0] - sum(numbers[1:])
        elif operation == "multiply":
            if len(numbers) < 2: raise ValueError("multiply requires at least two numbers.")
            result = 1
            for num in numbers:
                result *= num
        elif operation == "divide":
            if len(numbers) != 2: raise ValueError("divide requires exactly two numbers.")
            result = divide(numbers[0], numbers[1])
        elif operation == "power":
            if len(numbers) == 1:
                result = power(numbers[0]) # Defaults to exponent 2
            elif len(numbers) == 2:
                result = power(numbers[0], numbers[1])
            else:
                raise ValueError("power requires one or two numbers (base and optional exponent).")
        elif operation == "sqrt":
            if len(numbers) != 1: raise ValueError("sqrt requires exactly one number.")
            result = sqrt(numbers[0])
        elif operation == "mod":
            if len(numbers) != 2: raise ValueError("mod requires exactly two numbers.")
            result = mod(numbers[0], numbers[1])
        else:
            print(f"Unknown operation: {operation}", file=sys.stderr)
            sys.exit(1)

        print(f"Result: {result}")

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
