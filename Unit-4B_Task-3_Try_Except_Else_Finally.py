# Unit-4B Task-3: Convert text to an integer, print its square in else, always finish in finally

try:
    text = input("Enter a number: ")
    number = int(text)
except ValueError:
    print("That is not a valid integer.")
else:
    print("Square:", number * number)
finally:
    print("Program finished.")
