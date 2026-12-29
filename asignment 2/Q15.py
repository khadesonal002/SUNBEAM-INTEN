def calculate(num1,num2, operator):
    if operator == '+':
        return num1+num2
    elif operator == '-':
        return num1-num2
    elif operator =='*':
        return num1*num2
    elif operator == '/':
        if num2 == 0:
            return "Error:cannot divided by zero."
        return num1/num2
    else:
        return "Error:Invalide operator."

print(calculate(10,5,'+'))