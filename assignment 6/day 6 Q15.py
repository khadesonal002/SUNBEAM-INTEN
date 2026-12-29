class Teacher:
    def __init__(self,name):
        self.name = name
        

class Course:
    def __init__(self,course_name,teacher):
        self.course_name = course_name
        self.teacher = teacher

    def display(self):
        print("Course Name:",self.course_name)
        print("Teacher Name:",self.teacher.name)


#Creating Teacher object
t1 = Teacher("Priyanka")

#Creating Person object
c1 = Course("python Progaramming",t1)

#Display details
c1.display()
        