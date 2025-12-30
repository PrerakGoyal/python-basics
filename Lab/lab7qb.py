a = ("Prerak")
t = (10, 20, 30, 20, 40)

# i) len()
print("Length:", len(a))
print("Length:", len(t))

# ii) count()
print("Count of 20:", a.count('r'))
print("Count of 20:", t.count(20))

# iii) index()
print("Index of 30:", a.index('a'))
print("Index of 30:", t.index(30))

# iv) sorted()
print("Sorted tuple:", sorted(a))
print("Sorted tuple:", sorted(t))

# v) min()
print("Minimum value:", min(t))

# vi) max()
print("Maximum value:", max(t))

# vii) cmp() alternative using comparison operators
t1 = (1, 2, 3)
t2 = (1, 2, 4)
print("Comparison (t1 < t2):", t1 < t2)

# viii) reversed()
print("Reversed tuple:", tuple(reversed(a)))
print("Reversed tuple:", tuple(reversed(t)))
