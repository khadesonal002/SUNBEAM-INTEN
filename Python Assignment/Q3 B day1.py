n = int(input("Emter 4 digit number:"))
a = (n // 1000) * 1000
b = ((n // 100) % 10) * 100
c = ((n // 10) % 10) * 10
d = n % 10

print(a,b,c,d)