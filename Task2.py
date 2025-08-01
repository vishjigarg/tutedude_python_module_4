'''
Task 2: Using the Math Module for Calculations
 
Problem Statement: Write a Python program that:
1.   Asks the user for a number as input.
2.   Uses the math module to calculate the:
o   Square root of the number
o   Natural logarithm (log base e) of the number
o   Sine of the number (in radians)
3.   Displays the calculated results.

'''

import math


userNumber = float(input("Enter a number: "))
sqrRoot = math.sqrt(userNumber)
naturalLog = math.log(userNumber)
radians = math.radians(userNumber)
sineValue = math.sin(radians)

print(f"Square root of {userNumber} is: {sqrRoot}")
print(f"Natural logarithm of {userNumber} is: {naturalLog}")    
print(f"Sine of {userNumber} (in radians) is: {sineValue}")
# Example output for user input 25:
# Square root of 25 is: 5.0
# Natural logarithm of 25 is: 3.2188758248682006
# Sine of 25 (in radians) is: 0.4303012170000917
