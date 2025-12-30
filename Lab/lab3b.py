number = int(input("Enter any number: "))
age=int(input("Enter any age"))
if number > 0:
    print("The number is positive.")

if age >= 0:
    print("Can vote")
else:
    print("Cannot vote")

if number==0:
    print("It is zero")
elif number%2==0:
    print("The number is divisible by 2")
else:
    print("The number is not divisible by 2")
