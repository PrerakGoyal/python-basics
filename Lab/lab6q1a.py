#a)read and write operations
with open("example.txt", "w") as file:
    file.write("Hello, this is a file created by Prerak Goyal.\n")
    file.write("Welcome to Python File Handling!")

with open("example.txt", "r") as file:
    content = file.read()
    print("File contents:\n", content)
