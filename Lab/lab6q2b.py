# b) List Functions and Methods - 

nums = [10, 20, 30, 40, 20]
print("Original List:", nums)

# i) list()
print("\ni) list() :", list(("Prerak")))  

# ii) len()
print("ii) len() :", len(nums))  

# iii) count()
print("iii) count(20):", nums.count(20))  

# iv) index()
print("iv) index(30):", nums.index(30))  

# v) append()
nums.append(50)
print("v) append(50):", nums)

# vi) insert()
nums.insert(2, 15)
print("vi) insert(2,15):", nums)

# vii) extend()
nums.extend([60, 70])
print("vii) extend([60,70]):", nums)

# viii) remove()
nums.remove(20)  
print("viii) remove(20):", nums)

# ix) pop()
nums.pop() 
print("ix) pop():", nums)

# x) reverse()
nums.reverse()
print("x) reverse():", nums)

# xi) sort()
nums.sort()
print("xi) sort():", nums)

# xii) copy()
nums_copy = nums.copy()
print("xii) copy():", nums_copy)

# xiii) clear()
nums.clear()
print("xiii) clear():", nums)
