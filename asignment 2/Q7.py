def check_number(num):
    if num < 0:
        return " negative number"
    elif num == 0:
        return "zero"
    else:
        return "positive number"

number = int(input("Enter a number:"))
print(check_number(number))