# Merging and Unpacking Operators in Python

# Two sample dicts
d1 = {"name": "Prerak", "age": 19}
d2 = {"city": "Kanpur", "age": 20, "country": "India"}

print("Dict 1:", d1)
print("Dict 2:", d2)

# 1. Using update()
m1 = d1.copy()       # make a copy so d1 stays the same
m1.update(d2)
print("\n1. Using update():", m1)

# 2. Using | operator (Python 3.9+)
m2 = d1 | d2
print("2. Using | operator:", m2)

# 3. Using ** unpacking
m3 = {**d1, **d2}
print("3. Using ** unpacking:", m3)
