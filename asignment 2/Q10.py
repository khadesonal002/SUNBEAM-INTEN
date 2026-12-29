def factorial(n):
    if n < 0:
        return ("Factorial is not define for negative values.")

    result = 1
    for i in range(2, n + 1):
        result *=i

    return result

print(factorial(5))