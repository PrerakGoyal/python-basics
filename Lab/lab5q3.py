# Order Preservation in Python Dictionaries
d = {}
d['a'] = 1
d['b'] = 2
d['c'] = 3
print("Initial dictionary:", d)

# Delete an element
del d['b']
print("After deleting 'b':", d)

# Reinsert the same key
d['b'] = 20
print("After reinserting 'b':", d)

# Insert a new key
d['d'] = 4
print("After inserting 'd':", d)

# Iterate to show order
print("\nIteration order of keys:")
for key in d:
    print(key)