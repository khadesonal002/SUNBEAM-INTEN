def maximum(a,b,c):
    if a >= b and b >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
   
a = int(input("Enter firt number:"))
b = int(input("Enter second number:"))
c = int(input("Enter third number:"))

print("Maximum number is:",maximum(a,b,c))