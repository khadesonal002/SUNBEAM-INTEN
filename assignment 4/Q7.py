numbers = [23,6,9,1,24,15]

odd_count = 0


for num in numbers:
    if num % 2 != 0:
        odd_count += 1

print("Total count if odd numbers in list :",odd_count)