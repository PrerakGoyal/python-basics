# Custom Hash Collision Example

class BadHash:
    def __init__(self, val):
        self.val = val

    def __hash__(self):
        # All objects return same hash to force collision
        return 42

    def __eq__(self, other):
        return isinstance(other, BadHash) and self.val == other.val


# Create dict with colliding keys
d = {}
for i in range(10):
    obj = BadHash(i)
    d[obj] = f"Data {i}"

# Print contents
print("Dict contents:")
for k, v in d.items():
    print(f"{k.val} -> {v}")

print("\nTotal items:", len(d))
