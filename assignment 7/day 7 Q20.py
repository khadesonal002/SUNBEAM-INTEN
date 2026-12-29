words = ["APPLE", "cat", "BANANA", "DOG", "MANGO"]

filtered = filter(lambda x: len(x) > 3, words)

result = list(map(lambda x: x.lower(), filtered))

print("Lowercase strings:", result)