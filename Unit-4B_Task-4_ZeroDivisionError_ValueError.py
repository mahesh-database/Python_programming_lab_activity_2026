# Unit-4B Task-4: Read numerator and denominator; handle ZeroDivisionError and ValueError

try:
    num = int(input("Enter numerator: "))
    den = int(input("Enter denominator: "))
    print("Quotient:", num / den)
except ZeroDivisionError:
    print("Denominator cannot be zero.")
except ValueError:
    print("Please enter valid numbers.")
