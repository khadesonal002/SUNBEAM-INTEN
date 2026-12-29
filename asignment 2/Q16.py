def find_largest(number):
    if not number:
        return None

    largest = number [0]

    for num in number:
        if num > largest:
            largest = num

    return largest

list = [12,45,2,6,9]
print(find_largest(list))