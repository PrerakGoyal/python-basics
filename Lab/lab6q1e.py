# e) Count Characters, Words, and Lines 

with open("example.txt", "r") as file:
    text = file.read()

num_chars = len(text)
num_words = len(text.split())
num_lines = text.count('\n') + 1

print("Characters:", num_chars)
print("Words:", num_words)
print("Lines:", num_lines)