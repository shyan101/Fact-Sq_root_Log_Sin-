import math
import sys
number = int(input("Enter a number: "))

if number < 0:
    print("enter a positive number.")
    sys.exit()

square_root = number ** 0.5

if number > 0:
    natural_log = math.log(number)

sine_value = math.sin(number)

print("Sq root of", number, "is" ,square_root)
print(f"The natural logarithm of {number} is { natural_log }")
print(f"The sine of {number} radians is {sine_value}")