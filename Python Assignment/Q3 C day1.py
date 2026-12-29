n = int(input("Enter 4 digit number:"))
a = n // 1000
b = (n // 1000) % 10
c = (n // 10) % 10
d = n % 10

reverse = d * 1000 + c * 100 + b * 10 + a
print("reverse number",reverse)
