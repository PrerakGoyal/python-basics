n = int(input())
end = ord('A') + n - 1
width = n * 2 - 1

for i in range(n - 1, -1, -1):
    row = " ".join(chr(j) for j in range(ord('A') + i, end + 1))
    print(row.center(width))

for i in range(1, n):
    row = " ".join(chr(j) for j in range(ord('A') + i, end + 1))
    print(row.center(width))
