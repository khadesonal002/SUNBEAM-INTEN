def sorted_ascending(lst):
    for i in range(len(lst)-1):
        if lst[i] > lst[i+1]:
            return False

    return True 


numbers = [1,2,3,5,4]
if sorted_ascending(numbers):
    print("The list sorted in ascending order.")

else:
    print("The list is not sorted in ascending order.")