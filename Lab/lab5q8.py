#Using setdefault() and defaultdict

text = "banana"

# 1. Using normal dict with setdefault()
f1 = {}
for ch in text:
    f1.setdefault(ch, 0)
    f1[ch] += 1

print("Using setdefault():", f1)

# 2. Using collections.defaultdict(int)
from collections import defaultdict

f2 = defaultdict(int)
for ch in text:
    f2[ch] += 1

print("Using defaultdict():", dict(f2))
