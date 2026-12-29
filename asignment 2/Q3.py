def square_and_cube(num):
    square = num ** 2
    cube = num ** 3
    return square,cube

number = 4
sq, cb = square_and_cube(number)
print(f"number:{number},square:{sq},cube:{cb}")