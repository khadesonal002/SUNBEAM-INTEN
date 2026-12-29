def student_management():
    student = {
        "Akshata":90,
        "Arpita":89,
        "Anuja":78,
        "Swaranjali":86,
        "Avishkar":91,
        "Abhi":96
    }

    print("1.Add new student...",
          "2.Searech for a student...",
          "3.Update marks...",
          "4.Delete a student...",
          "5.Display a topper...",
          "6.Print all students...")

    choice = int(input("Enter your choice:"))

    match choice:
        case 1:
            s = str(input("Enter name of new student:"))
            m = int(input("Enter marks of new student:"))
            student[s] = m
            print("Successfully added..")

        case 2:
            s= str(input("Enter name to search student:"))
            if s in student:
               print(f"{s}={student[s]}")
            else:
                print("Student not found !")

        case 3:
            s=str(input("Enter name of student to update marks:"))
            m=int(input("Enter marks to update."))
            student[s] = m
            print("update Successfully ..")

        case 4:
            s=str(input("Enter name of student to remove:"))
            del student[s]
            print("Successfully remove..")

        case 5:
            top = student["Akshata"]
            for s in student:
                if student[s] > top:
                    top = student[s]

            print(f"Topper name and marks:{s}:{top}")

        case 6:
           print(f"Student dict : {student}")


student_management()

