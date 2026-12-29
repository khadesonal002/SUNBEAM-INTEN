def check_numbers(num):
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"

print(check_numbers(10))
print(check_numbers(-5))
print(check_numbers(0))