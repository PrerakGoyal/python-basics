# b) Copy Contents 

with open("example.txt", "r") as source:
    data = source.read()

with open("copy_example.txt", "w") as destination:
    destination.write(data)

print("Contents copied from example.txt to copy_example.txt successfully!")
