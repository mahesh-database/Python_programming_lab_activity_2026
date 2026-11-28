# Unit-4A Task-6: Squares of 1-10 and even numbers using list comprehension

list_data = range(1, 11)    # 1 to 10 inclusive

list_squares = [x * x for x in list_data]
list_evens = [x for x in list_data if x % 2 == 0]

print("Squares:", list_squares)
print("Evens:", list_evens)
