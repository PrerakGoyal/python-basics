student = {
    "name": "Prerak",
    "age": 20,
    "course": "Computer Science",
    "grade": "B"
}
# Print the number of key-value pairs
print("Number of key-value pairs:", len(student))
print()
# Print hash value, and memory address (id) of each key and value
print("Detailed dictionary analysis:\n")
for key, value in student.items():
    print(f"Key: {key}")
    print(f"    Hash Value: {hash(key)}")
    print(f"    Memory Address of Key (id): {id(key)}")
    print(f"    Memory Address of Value (id): {id(value)}\n")