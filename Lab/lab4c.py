n = int(input("Enter number of rows: "))
for i in range(n, 0, -1):
    c = chr(64 + i)
    s = " ".join([c] * (2 * i - 1))
    print(s.center((n * 4) - 3))
