# Unit-4C Task-3: Count lines, words and characters in a text file

filename = "lines.txt"
with open(filename, "r") as file:
    text = file.read()

line_count = len(text.split("\n"))  # or use readlines()
word_count = len(text.split())
char_count = len(text)               # includes letters, spaces and newlines

print("Lines:", line_count)
print("Words:", word_count)
print("Characters:", char_count)
