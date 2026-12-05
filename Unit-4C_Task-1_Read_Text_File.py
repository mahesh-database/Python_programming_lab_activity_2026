# Unit-4C Task-1: Read sample.txt and display its content

filename = "sample.txt"
with open(filename, "r") as file:
    content = file.read()
print(content)
