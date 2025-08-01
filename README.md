# ASSIGNMENT 3
## Module 4: Functions & Modules in Python

This assignment demonstrates the use of functions and modules in Python through two tasks:

---

## Task 1: Calculate Factorial Using a Function (`Task1.py`)

### Functionality
- Defines a function named `factorial` that calculates the factorial of a given number using recursion.
- The function takes a single integer argument and returns its factorial.
- The program calls the function with sample numbers (5 and 7) and prints the results.

### Example Usage
- For input 5, the output is 120 (since 5! = 5 × 4 × 3 × 2 × 1).
- For input 7, the output is 5040 (since 7! = 7 × 6 × 5 × 4 × 3 × 2 × 1).

### Sample Code
```python
def factorial(n):
    if (n==1):
        return 1
    else:
        return n * factorial(n-1)

print(factorial(5))  # Output: 120
print(factorial(7))  # Output: 5040
```

---

## Task 2: Using the Math Module for Calculations (`Task2.py`)

### Functionality
- Prompts the user to enter a number.
- Uses Python's built-in `math` module to perform the following calculations:
  - Square root of the number
  - Natural logarithm (log base e) of the number
  - Sine of the number (after converting the input to radians)
- Displays all calculated results to the user.

### Example Usage
- For input 25:
  - Square root: 5.0
  - Natural logarithm: 3.2188758248682006
  - Sine (in radians): 0.4303012170000917

### Sample Code
```python
import math

userNumber = float(input("Enter a number: "))
sqrRoot = math.sqrt(userNumber)
naturalLog = math.log(userNumber)
radians = math.radians(userNumber)
sineValue = math.sin(radians)

print(f"Square root of {userNumber} is: {sqrRoot}")
print(f"Natural logarithm of {userNumber} is: {naturalLog}")    
print(f"Sine of {userNumber} (in radians) is: {sineValue}")
```

---