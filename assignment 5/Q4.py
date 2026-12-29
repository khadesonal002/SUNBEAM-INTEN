monday = {"Sonal","Shriya","Akshata","Avadhut","Abhi"}
tuesday = {"Abhi","Gouri","Avadhut","Arpita","Avishkar"}

both_days = monday & tuesday
only_monday = monday - tuesday
only_tuesday = tuesday - monday

print("Attended both days:",both_days)
print("Attended only monday:",only_monday)
print("Attend only tuesday:",only_tuesday)