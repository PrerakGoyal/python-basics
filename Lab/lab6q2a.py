# a) Different ways to create lists

# Empty list
list1 = []
print("1. Empty List:", list1)

# List with predefined values
list2 = [10, 20, 30, 40]
print("2. List with values:", list2)

# Using list() constructor with range
list3 = list(range(5))
print("3. List from range():", list3)

# Creating list from a string
list4 = list("Prerak")
print("4. List from string:", list4)

# Creating list from another iterable (tuple)
list5 = list((1, 2, 3, 4))
print("5. List from tuple:", list5)

# Using List Comprehension
list6 = [x**3 for x in range(5)]
print("6. List Comprehension (cubes):", list6)