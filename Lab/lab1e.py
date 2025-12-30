a = input("enter a number")     
b = float(input("enter a decimal no"))
c = int(input("enter a number")) 

print("Original Values:")
print("a =", a, "| type:", type(a))
print("b =", b, "| type:", type(b))
print("c =", c, "| type:", type(c))
print()

aint = int(a)
print("String to Integer:", aint, "| type:", type(aint))

afloat = float(a)
print("String to Float:", afloat, "| type:", type(afloat))
cfloat = float(c)
print("Integer to Float:", cfloat, "| type:", type(cfloat))

bint = int(b)
print("Float to Integer:", bint, "| type:", type(bint))

cstr = str(c)
print("Integer to String:", cstr, "| type:", type(cstr))

bstr = str(b)
print("Float to String:", bstr, "| type:", type(bstr))


