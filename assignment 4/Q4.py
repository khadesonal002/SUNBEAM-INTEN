numbers = [12,34,23,67,89]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("The largest number in list is",largest)