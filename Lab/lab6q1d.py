# d) Reverse each line

with open("example.txt", "r") as file:
    lines = file.readlines()

print("Each line in reverse:")
for line in lines:
    print(line[::-1].strip())
