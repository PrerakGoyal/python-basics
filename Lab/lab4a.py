n = int(input("Enter number of rows: "))
w = (n * 2) - 1
for r in range(n):
    s = " ".join(chr(65 + i) for i in range(r + 1))
    print(s.center(w))
