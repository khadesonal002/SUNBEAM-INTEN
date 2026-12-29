def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "c"
    else:
        return "F"
student_marks = int(input("Enter marks:"))
print("Grade:",get_grade(student_marks))