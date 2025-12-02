# Feature Specification: Calculator Engine

**Feature Branch**: `001-calculator-engine`
**Created**: 2025-12-03
**Status**: Draft
**Author**: Gemini

---

## 1. Scope & Dependencies

### 1.1. In Scope
- Implementation of basic arithmetic operations: add, subtract, multiply, divide.
- Implementation of advanced arithmetic operations: power, square root, modulo.
- Each operation will be a "tool" with clear parameters, return types, and examples.
- Error handling for invalid operations like division by zero and square root of a negative number.

### 1.2. Out of Scope
- User Interface (UI) for the calculator.
- Handling of complex numbers.
- Trigonometric, logarithmic, or financial functions.
- Parsing of mathematical expressions from a string.

### 1.3. Dependencies
- **External Systems**: None.
- **Teams**: None.

---

## 2. User Scenarios

### 2.1. Basic Calculations
A developer needs to perform a series of basic arithmetic calculations. They use the `add`, `subtract`, `multiply`, and `divide` functions to get the results. For a division by zero, they expect a clear error.

### 2.2. Advanced Calculations
A developer needs to calculate the power of a number and the square root of another. They use the `power` function, sometimes omitting the exponent to default to squaring the number. They use the `sqrt` function and expect an error when trying to calculate the square root of a a negative number.

---

## 3. Functional Requirements

### 3.1. `add(a, b)`
- **Description**: Adds two numbers together.
- **Parameters**:
  - `a` (number, required): The first number.
  - `b` (number, required): The second number.
- **Returns**: (number) The sum of `a` and `b`.
- **Examples**:
  - `add(2, 3)` returns `5`.
  - `add(-10, 5)` returns `-5`.
- **Error Handling**: None for standard number types.

### 3.2. `subtract(a, b)`
- **Description**: Subtracts the second number from the first.
- **Parameters**:
  - `a` (number, required): The first number.
  - `b` (number, required): The second number.
- **Returns**: (number) The difference between `a` and `b`.
- **Examples**:
  - `subtract(5, 3)` returns `2`.
  - `subtract(10, 20)` returns `-10`.
- **Error Handling**: None for standard number types.

### 3.3. `multiply(a, b)`
- **Description**: Multiplies two numbers.
- **Parameters**:
  - `a` (number, required): The first number.
  - `b` (number, required): The second number.
- **Returns**: (number) The product of `a` and `b`.
- **Examples**:
  - `multiply(4, 5)` returns `20`.
  - `multiply(-2, 6)` returns `-12`.
- **Error Handling**: None for standard number types.

### 3.4. `divide(a, b)`
- **Description**: Divides the first number by the second.
- **Parameters**:
  - `a` (number, required): The numerator.
  - `b` (number, required): The denominator.
- **Returns**: (number) The quotient of `a` and `b`.
- **Error Handling**:
  - If `b` is `0`, the function must throw a "Division by zero" error.
- **Examples**:
  - `divide(10, 2)` returns `5`.
  - `divide(9, 0)` throws an error.

### 3.5. `power(base, exponent)`
- **Description**: Raises the base to the power of the exponent.
- **Parameters**:
  - `base` (number, required): The base number.
  - `exponent` (number, optional, default: 2): The exponent.
- **Returns**: (number) The result of the power operation.
- **Examples**:
  - `power(2, 3)` returns `8`.
  - `power(5)` returns `25`.
- **Error Handling**: None for standard number types.

### 3.6. `sqrt(number)`
- **Description**: Calculates the square root of a number.
- **Parameters**:
  - `number` (number, required): The number to find the square root of.
- **Returns**: (number) The square root of the number.
- **Error Handling**:
  - If `number` is negative, the function must throw a "Square root of negative number" error.
- **Examples**:
  - `sqrt(16)` returns `4`.
  - `sqrt(-4)` throws an error.

### 3.7. `mod(a, b)`
- **Description**: Calculates the remainder of a division.
- **Parameters**:
  - `a` (number, required): The dividend.
  - `b` (number, required): The divisor.
- **Returns**: (number) The remainder.
- **Error Handling**:
  - If `b` is `0`, the function must throw a "Division by zero" error.
- **Examples**:
  - `mod(10, 3)` returns `1`.
  - `mod(10, 2)` returns `0`.

---

## 4. Key Decisions & Rationale

- [This section is primarily filled during the `/sp.plan` phase, but initial thoughts can be captured here.]

---

## 5. Interfaces & API Contracts
This section is replaced by the more detailed Functional Requirements section.

---

## 6. Non-Functional Requirements (NFRs)

- **Performance**: All calculations must complete in under 10 milliseconds on a standard desktop machine.
- **Reliability**: All calculations must be accurate to at least 15 decimal places. The functions must be pure and have no side effects.
- **Security**: Inputs are assumed to be numbers. No complex input parsing is required.
- **Scalability**: Not applicable. This is a local calculation engine.

---

## 7. Data Management

- **Source of Truth**: Not applicable. The functions are stateless.
- **Data Schema (High-Level)**: Not applicable.
- **Data Retention**: Not applicable.

---
## 8. Assumptions
- The numbers passed to the functions will be within the standard range for the chosen programming language's number type.
- The user of these functions is a developer.