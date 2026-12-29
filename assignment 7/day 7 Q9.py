list1 = [10,20,30,40]
list2 = [1,2,3,4]

result = list(map(lambda x,y:x*y,list1,list2))
print("First List:",list1)
print("Second List:",list2)
print("Product List:",result)