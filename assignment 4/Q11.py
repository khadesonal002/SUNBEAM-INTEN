numbers = [10,20,30,10,20]
new_list = []


for i in numbers:
    if i not in new_list:
        new_list.append(i)

print("list without duplicates:",new_list)