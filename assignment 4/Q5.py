numbers = [34,23,1,56,93]

smallest = numbers[0]

for num in numbers:
    if num < smallest:
       smallest = num

print("The smallest number in list is:",smallest)