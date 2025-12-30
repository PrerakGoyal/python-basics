n = int(input("Enter the number: "))
w = (n * 2) + 1

for s in range(n, -1, -1):
    print(" ".join(str(i) for i in range(s, n + 1)).ljust(w))

for s in range(1, n + 1):
    print(" ".join(str(i) for i in range(s, n + 1)).ljust(w))
