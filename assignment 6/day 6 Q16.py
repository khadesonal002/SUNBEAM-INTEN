class Student:
    def __init__(self,name):
        self.name = name
        

class Classroom:
    def __init__(self):
        self.students = []
    def add_student(self,student):
        self.students.append(student)
    def display(self):
        print("Student Names:")
        for student in self.students:
         print(student.name)
         
#Creating Student object
s1 = Student("Sonal")
s2 = Student("Rushi")
s3 = Student("Shubham")


#Creating Classroom object
c1 = Classroom()

#Adding students
c1.add_student(s1)
c1.add_student(s2)
c1.add_student(s3)

#Display details
c1.display()
        