def sum_ofeven_numbers(numbers:list[int]) -> int:
    """Return the sum of ll even numbers in the list:"""

    return sum(num for num in numbers if num % 2 == 0)

num = [2,5,6,32,3,9]
print(sum_ofeven_numbers(num))