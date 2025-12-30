n = int(input("Enter number of rows: "))
w = (n * 2) - 1
for i in range(n, 0, -1):
    s = " ".join(["*"] * i)
    print(s.rjust(w))
