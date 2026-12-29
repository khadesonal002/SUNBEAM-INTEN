numbers = [12,23,34,45,56]

check = int(input("Enter the number to check the exist or not."))

if check in numbers:
    print(f"{check} exist in list")

else:
    print(f"{check} not exist in list")