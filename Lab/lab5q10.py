import sys
import matplotlib.pyplot as plt

# Q10. PyDictObject Deep Dive

# Dictionary sizes to test
sizes = [10, 100, 1000, 5000]
mem = []

# Measure memory used by dictionaries of different sizes
for n in sizes:
    d = {i: i for i in range(n)}  # create dict with n key-value pairs
    mem.append(sys.getsizeof(d))

# Print results neatly
print("Dictionary Memory Usage:")
for n, m in zip(sizes, mem):
    print(f"{n:>5} keys → {m:>6} bytes")

# Plot size vs memory usage
plt.figure(figsize=(7, 4))
plt.plot(sizes, mem, marker='o', linewidth=2)
plt.title("Dictionary Size vs Memory Usage")
plt.xlabel("Number of Keys")
plt.ylabel("Memory Used (bytes)")
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()
