n = int(input("Enter the starting number: "))
w = (n * 2) + 1

for e in range(n, -1, -1):
    s = " ".join(str(i) for i in range(n, e - 1, -1))
    print(s.center(w))

for e in range(1, n + 1):
    s = " ".join(str(i) for i in range(n, e - 1, -1))
    print(s.center(w))

