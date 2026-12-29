m1 = int(input("Enter marks of subject1:"))
m2 = int(input("Enter marks of subject2:"))
m3 = int(input("Enter marks of subject3:"))
avg = (m1 + m2 + m3) / 3
print(f"Average={avg}")

if avg >= 90:
    print("Grade A")
elif avg >= 80:
    print("Grade B")
elif avg >= 70:
    print("Grade C")
elif avg >= 60:
    print("Grade D")
else:
    print("Grade F")
