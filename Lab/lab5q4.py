# Dictionary View Objects

p = {"name": "Prerak", "age": 20}

# Create view objects
k = p.keys()
v = p.values()
i = p.items()

print("Original dict:", p)
print("Keys:", k)
print("Values:", v)
print("Items:", i)

# Add a new key-value pair
p["city"] = "New York"
print("\nAfter adding city:")
print("Dict:", p)
print("Keys (auto update):", k)
print("Values (auto update):", v)
print("Items (auto update):", i)

# Delete a key
del p["age"]
print("\nAfter deleting age:")
print("Dict:", p)
print("Keys (auto update):", k)
print("Values (auto update):", v)
print("Items (auto update):", i)
