def check_even_odd(numbers):
    if numbers % 2 == 0:
        return "Even"
    else:
        return "Odd"

num = int(input("Enter a number :"))
result = check_even_odd(num)
print(f"{num} is {result}")