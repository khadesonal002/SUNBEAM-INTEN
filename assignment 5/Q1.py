student = {"Name" : "Akshata","Roll No" : 67,"Age" : 21,"Marks" : 98}



for key, values in student.items():
    print(f"{key}:{values}")

student["Marks"] = 99

student["grade"] = "A"

print("Updated Student information :")
for key,values in student.items():
    print(f"{key} = {values}")
