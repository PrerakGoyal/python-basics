#List Comprehensions

# 1. Squares of numbers
squares = [x**2 for x in range(6)]
print("Squares:", squares)

# 2. Even numbers from 0–10
evens = [x for x in range(11) if x % 2 == 0]
print("Even Numbers:", evens)

# 3. Convert names to uppercase
names = ["prerak", "amit", "arpit", "akshat"]
upper_names = [n.upper() for n in names]
print("Uppercase Names:", upper_names)

# 4. Filtering numbers greater than 3
nums = [1, 2, 3, 4, 5, 6]
filtered = [n for n in nums if n > 3]
print("Numbers > 3:", filtered)
