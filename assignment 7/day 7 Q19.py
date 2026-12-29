numbers = [5, 12, 8, 15, 20, 7, 25]

filtered = filter(lambda x: x > 10, numbers)

result = list(map(lambda x: x * 2, filtered))

print("Doubled numbers:", result)