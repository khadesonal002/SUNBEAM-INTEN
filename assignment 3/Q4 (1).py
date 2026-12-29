def calculate_salary():
    basic_salary = float(input("Enter Basic Salary (rs):"))

    HRA = 0.20 * basic_salary
    DA = 0.10 * basic_salary

    gross_salary = basic_salary + HRA + DA

    if gross_salary > 50000:
        bonus = 0.05 * gross_salary 

    else:
        bonus = 0.02 * gross_salary 

    final_salary = gross_salary + bonus

    print(f"Basic salary:{basic_salary}")
    print(f"Gross Salary:{gross_salary}")
    print(f"Bonus : {bonus}")
    print(f"Final salary:{final_salary}")


calculate_salary()