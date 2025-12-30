A = {1, 2, 3}
print("Initial A:", A)

# i) add()
A.add(10)
print("After add(10) in A:", A)

# ii) update()
A.update([20, 30])
print("After update([20,30]) in A:", A)

# iii) copy()
C = A.copy()
print("Copy of A:", C)

# iv) pop()
popped = A.pop()
print("Element popped from A:", popped)
print("A after pop():", A)

# v) remove()
A.remove(2)
print("After remove(2) in A:", A)

# vi) discard()
A.discard(10)   
print("After discard(10) in A:", A)

# vii) clear()
C.clear()
print("After clear() in C:", C)

P=set("Prerak")
G=set("Goyal")
# viii) union()
print("\nUnion of A and B:", P.union(G))

# ix) intersection()
print("Intersection of A and B:", P.intersection(G))

# x) difference()
print("A - B (difference):", P.difference(G))
print("B - A (difference):", G.difference(P))