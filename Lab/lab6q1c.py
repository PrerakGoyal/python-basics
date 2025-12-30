# c) Frequency of Characters 
from collections import Counter

with open("example.txt", "r") as file:
    data = file.read()

freq = Counter(data)

print("Character Frequency:")
for ch, count in freq.items():
    print(f"'{ch}': {count}")
