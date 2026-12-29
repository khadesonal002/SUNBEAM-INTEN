def check_age(age):
    if age < 18:
        return "cannot vote."
    else:
        return "eligible for vote."


vote=int(input("Enter the age :"))
print(check_age(vote))