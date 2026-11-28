# Unit-4B Task-1: Catch ZeroDivisionError when dividing 10 by 0

try:
    a = 10
    b = 0
    result = a / b
    print("Result:", result)
except ZeroDivisionError:
    print("Cannot divide by zero.")
