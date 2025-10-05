import sys
number = int(input("Enter a number: "))

if number < 0:
    print("enter a positive number.")
    sys.exit()
else:
    def factorial(n):
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

print("Factorial of", number, "is" ,factorial(number))
