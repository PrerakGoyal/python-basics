n = int(input())
w = (n * 4) - 1

for i in range(1, n + 1):
    part = ("* " * i).rstrip()
    gap = " " * (2 * (n - i) + 1)
    print((part + gap + part).center(w))
