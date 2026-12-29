numbers = [2,34,9,5,2]

even_count = 0

for num in numbers:
    if num % 2 == 0:
        even_count += 1

print("Total even numbers:",even_count)