# Q7. Dictionary Comprehension Example

# Make dict: even → square, odd → cube
d = {n: (n**2 if n % 2 == 0 else n**3) for n in range(1, 21)}

# Remove entries where value is divisible by 4
f = {k: v for k, v in d.items() if v % 4 != 0}

print("Final dict:", f)

# Explaination:
# Comprehension runs left to right:
# 1. Take each n from 1–20
# 2. Apply condition (even/odd)
# 3. Build key:value pair
# 4. Apply filter (v % 4 != 0)
