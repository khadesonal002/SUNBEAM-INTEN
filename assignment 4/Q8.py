numbers = [1,4,-5,-8,4,-9]

positive_number = 0
negative_number = 0

for num in numbers:
    if num > 0:
        positive_number += 1

    elif num < 0:
        negative_number += 1

print("Positive count in list is:",positive_number)
print("Negative count in list is:",negative_number)